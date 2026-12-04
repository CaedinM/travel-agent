import asyncio
import json
import logging
import uuid

from opentelemetry import trace
from datetime import date
from functools import cache
from time import perf_counter
from typing import Annotated, Any

from dotenv import load_dotenv
from langchain.messages import HumanMessage, SystemMessage, ToolMessage
from langchain.tools import ToolRuntime, tool
from langgraph.types import Command
from pydantic import Field
from tavily import TavilyClient

from travel_agent.core.models import (
    BestOffer,
    FlightPipelineMetric,
    FlightOffer,
    FlightSearchPreferences,
    Leg,
    LegInput,
    Resources,
)
from travel_agent.core.state import TripPhase, validate_future_date, validate_trip_dates
from travel_agent.core.llm import FLIGHT_SELECTION_MAX_INPUT_TOKENS
from travel_agent.core.workflow import (
    apply_phase_transition, legs_ready_for_flight_selection,
)
from travel_agent.flights.duffel import DuffelClient
from travel_agent.flights.background import _search_parameters, selection_measurements
from travel_agent.flights.flight_selector import (
    FLIGHT_SELECTION_SYSTEM_PROMPT, FlightSelectionDecision, NoEligibleFlightOfferError, _best_offer, _offer_is_current,
    eligible_flight_options, enrich_baggage_details, parse_duffel_offers,
)

load_dotenv()
logger = logging.getLogger(__name__)

@cache
def _tavily() -> TavilyClient:
    return TavilyClient()

@tool
def web_search(query: str) -> str:
    """Search the web for information"""
    return _tavily().search(query)


def _date_validation_error(runtime: ToolRuntime, detail: str) -> Command:
    """Reject the whole update while giving the planner a corrective tool error."""
    return Command(update={"messages": [ToolMessage(
        content=(
            f"{detail} Provide a real calendar date formatted exactly as YYYY-MM-DD, "
            "for example 2027-05-10. Store flexible wording such as 'Spring' in "
            "`season`; retry once concrete dates are chosen."
        ),
        status="error",
        tool_call_id=runtime.tool_call_id,
    )]})


@tool
def update_trip_info(
    runtime: ToolRuntime,
    origin: str | None = None,
    travelers: int | None = None,
    season: str | None = None,
    departure_date: Annotated[str | None, Field(
        description="Outbound calendar date, exactly YYYY-MM-DD and strictly after today; today and past dates are rejected. Store months or seasons in season instead."
    )] = None,
    return_date: Annotated[str | None, Field(
        description="Return calendar date, exactly YYYY-MM-DD, strictly after today and after departure_date; today and past dates are rejected. Store months or seasons in season instead."
    )] = None,
    trip_length: str | None = None,
    budget: str | None = None
    ) -> Command:
    """Save any trip details the user has provided, including traveller count.
    Pass only the fields the user mentioned this turn and leave the rest as None.

    Destinations are not saved here — use set_trip_legs for the itinerary. Dates
    must be YYYY-MM-DD values strictly after today's date, with return_date after
    departure_date. Today and past dates cause a tool error without saving any
    fields. Store flexible wording such as a month or season in `season` instead."""

    proposed_departure = departure_date if departure_date is not None else runtime.state.get("departure_date")
    proposed_return = return_date if return_date is not None else runtime.state.get("return_date")
    try:
        validate_trip_dates(proposed_departure, proposed_return)
    except ValueError as exc:
        return _date_validation_error(runtime, f"Cannot save trip dates: {exc}")

    updates = {k: v for k, v in {
        "origin": origin,
        "travelers": travelers,
        "season": season,
        "departure_date": departure_date,
        "return_date": return_date,
        "trip_length": trip_length,
        "budget": budget,
        "messages": [ToolMessage("Success", tool_call_id=runtime.tool_call_id)]
    }.items() if v is not None}

    if travelers is not None and travelers != runtime.state.get("travelers"):
        updates["legs"] = [leg.model_copy(update={
            "offer": None, "flight_options": [], "flight_search_parameters": {},
        }) for leg in runtime.state.get("legs", [])]
        updates["flights_confirmed"] = False
    return Command(update=apply_phase_transition(runtime.state, updates))


def _leg_key(leg: Leg) -> tuple[str, str, str | None]:
    return (leg.origin.upper(), leg.destination.upper(), leg.departure_date)


def _describe_legs(legs: list[Leg]) -> str:
    lines = []
    for i, leg in enumerate(legs):
        when = leg.departure_date or "date not set"
        if leg.offer is None:
            status = "no offer yet"
        elif leg.offer.price:
            status = f"offer {leg.offer.offer_id} ({leg.offer.price} {leg.offer.currency or ''})".strip()
        else:
            status = f"offer {leg.offer.offer_id}"
        lines.append(f"  [{i}] {leg.origin} -> {leg.destination} on {when} — {status}")
    return "\n".join(lines)


@tool
def set_trip_legs(runtime: ToolRuntime[Resources], legs: list[LegInput]) -> Command:
    """Set the full ordered itinerary as a list of one-way legs.

    This REPLACES the whole itinerary, so always pass every leg of the trip, not
    just the new ones. A simple return trip is two legs (out and back); a trip
    that ends at home must finish with a leg back to the origin.
    Every leg requires a future calendar departure_date formatted exactly as
    YYYY-MM-DD; store flexible months or seasons with update_trip_info instead.

    Offers and search options for unchanged legs are carried over automatically."""

    departure_dates: list[date] = []
    invalid_dates: list[str] = []
    for index, leg in enumerate(legs):
        try:
            departure_dates.append(validate_future_date(leg.departure_date, "departure_date"))
        except ValueError as exc:
            invalid_dates.append(
                f"[{index}] {leg.origin} -> {leg.destination}: {exc}"
            )
    if invalid_dates:
        return _date_validation_error(
            runtime,
            "Cannot save the itinerary until every leg has a future departure date:\n" + "\n".join(invalid_dates),
        )

    for index, (current_leg, next_leg) in enumerate(zip(legs, legs[1:])):
        current_date = departure_dates[index]
        next_date = departure_dates[index + 1]
        if next_date <= current_date:
            return _date_validation_error(
                runtime,
                "Cannot save the itinerary: each later leg must depart after the prior leg. "
                f"Leg [{index + 1}] {next_leg.origin} -> {next_leg.destination} on "
                f"{next_leg.departure_date} must be after leg [{index}] on "
                f"{current_leg.departure_date}."
            )

    existing = {_leg_key(leg): leg for leg in (runtime.state.get("legs") or [])}
    merged = []
    for leg in legs:
        previous = existing.get(_leg_key(leg))
        if previous is None:
            merged.append(Leg.model_validate(leg.model_dump()))
        elif leg.prefer_nonstop is not None and leg.prefer_nonstop != previous.prefer_nonstop:
            # Selection changed, but the broad provider search remains reusable.
            merged.append(previous.model_copy(update={"prefer_nonstop": leg.prefer_nonstop, "offer": None}))
        else:
            merged.append(previous)

    summary = f"Saved {len(merged)} leg(s):\n{_describe_legs(merged)}"

    updates = {
        "legs": merged,
        # Any itinerary replacement requires the traveller to reconfirm its offers.
        "flights_confirmed": False,
        "messages": [ToolMessage(summary, tool_call_id=runtime.tool_call_id)],
    }
    return Command(update=apply_phase_transition(runtime.state, updates))


async def search_flights(
    leg: Leg, *, client: DuffelClient, travelers: int,
    preferences: FlightSearchPreferences | None = None,
) -> Leg:
    """Populate a leg with all Duffel offers, reusing matching unexpired searches."""
    validate_future_date(leg.departure_date, "departure_date")
    if travelers < 1:
        raise ValueError("At least one traveller is required.")
    preferences = preferences or FlightSearchPreferences()
    parameters = {
        **_search_parameters(travelers, preferences),
        "origin": leg.origin, "destination": leg.destination,
        "departure_date": leg.departure_date,
    }
    if leg.flight_search_parameters == parameters and leg.flight_options and (
        any(
            _offer_is_current(option.model_extra.get("expires_at"))
            for option in leg.flight_options
        )
    ):
        return leg
    request = await client.search_one_way(
        origin=leg.origin, destination=leg.destination,
        departure_date=leg.departure_date, travelers=travelers, preferences=preferences,
    )
    options = [FlightOffer.model_validate({
        **offer, "offer_request_id": offer.get("offer_request_id") or request.get("id"),
    }) for offer in request.get("offers", [])]
    return leg.model_copy(update={
        "flight_options": options, "flight_search_parameters": parameters, "offer": None,
    })


async def select_flight(
    leg: Leg, flight_preferences: FlightSearchPreferences, *,
    client: DuffelClient | None, selector_model: Any,
    refresh_baggage: bool = True,
) -> BestOffer:
    """Select an offer; refresh_baggage=False uses saved details without provider I/O."""
    if leg.prefer_nonstop is None:
        raise ValueError("Save prefer_nonstop on this leg before selecting flights.")
    measurements = selection_measurements.get()
    metric = FlightPipelineMetric(
        pipeline="model_selection", leg_index=measurements.leg_index if measurements else 0,
        total_ms=0,
    )
    if measurements is not None:
        measurements.metrics.append(metric)
    started = perf_counter()
    with trace.get_tracer(__name__).start_as_current_span(
        "travel_agent.select_flight", record_exception=False, set_status_on_exception=False,
    ) as span:
        span.set_attribute("openinference.span.kind", "CHAIN")
        try:
            options = parse_duffel_offers({
                "offers": [offer.model_dump() for offer in leg.flight_options],
            })
            options = [option for option in options if _offer_is_current(option.expires_at)]
            if refresh_baggage and flight_preferences.checked_bags_per_traveler > 0:
                if client is None:
                    raise ValueError("A Duffel client is required to refresh baggage details.")
                baggage_started = perf_counter()
                options = await enrich_baggage_details(client, options)
                metric.baggage_enrichment_ms = round((perf_counter() - baggage_started) * 1000)
            eligible = eligible_flight_options(options, flight_preferences)
            connecting_alternatives = []
            if leg.prefer_nonstop:
                connecting_alternatives = [option for option in eligible if option.stops > 0]
                eligible = [option for option in eligible if option.stops == 0]
                if not eligible:
                    raise NoEligibleFlightOfferError(
                        "No eligible nonstop offers exist for this leg. Connecting offers remain saved as alternatives; ask the traveller before changing prefer_nonstop."
                    )
            metric.candidates = len(eligible)
            messages = [
                SystemMessage(content=FLIGHT_SELECTION_SYSTEM_PROMPT),
                HumanMessage(content=json.dumps({
                    "prefer_nonstop": leg.prefer_nonstop,
                    "traveller_preferences": flight_preferences.model_dump(mode="json"),
                    "eligible_candidates": [option.state() for option in eligible],
                    "connecting_alternatives": [option.state() for option in connecting_alternatives],
                })),
            ]
            # Leave room for instructions, schema and output without silently pruning offers.
            if selector_model.get_num_tokens_from_messages(messages) > FLIGHT_SELECTION_MAX_INPUT_TOKENS:
                raise ValueError("Flight options exceed the selection model input limit; narrow your preferences.")
            decision_model = selector_model.with_structured_output(
                FlightSelectionDecision, method="json_schema", strict=True, include_raw=True,
            )
            selection_started = perf_counter()
            result = await decision_model.ainvoke(messages)
            metric.selection_ms = round((perf_counter() - selection_started) * 1000)
            raw = result.get("raw") if isinstance(result, dict) else None
            usage = getattr(raw, "usage_metadata", None) or {}
            metric.input_tokens = usage.get("input_tokens")
            metric.output_tokens = usage.get("output_tokens")
            metric.model = (getattr(raw, "response_metadata", None) or {}).get("model_name")
            decision = result.get("parsed") if isinstance(result, dict) else result
            if not isinstance(decision, FlightSelectionDecision):
                raise ValueError("Flight selector did not return a valid structured decision.")
            option = next((option for option in eligible if option.offer_id == decision.offer_id), None)
            if option is None:
                raise ValueError("Flight selector chose an offer outside the eligible candidate set.")
            if not _offer_is_current(option.expires_at):
                raise ValueError("The selected flight expired during selection; please retry.")
            metric.selected_offer_id = option.offer_id
            return _best_offer(option, decision.tradeoff_explanation)
        except Exception:
            metric.error = "selection_failed"
            raise
        finally:
            metric.total_ms = round((perf_counter() - started) * 1000)
            for name in ("leg_index", "candidates", "total_ms", "model", "input_tokens", "output_tokens"):
                value = getattr(metric, name)
                if value is not None:
                    span.set_attribute(name, value)
            span.set_attribute("result_status", "error" if metric.error else "success")


@tool
async def get_flights(
    runtime: ToolRuntime[Resources], flight_preferences: FlightSearchPreferences | None = None,
) -> Command | str:
    """Populate every itinerary leg with its best flight and return a brief overview.

    Call after preferences are clear. Include typed constraints and all natural-language
    requirements. Omit preferences only to reuse the saved preferences.
    """
    if runtime.state.get("phase") != TripPhase.FLIGHTS:
        return "Flights can only be selected during the flights phase."
    client = runtime.context.duffel_client
    selector_model = runtime.context.flight_selector_model
    if client is None or selector_model is None:
        return "Flight services are not configured."
    legs = [Leg.model_validate(leg) for leg in runtime.state.get("legs", [])]
    travelers = runtime.state.get("travelers")
    if not legs or not isinstance(travelers, int) or travelers < 1:
        return "Save the itinerary and traveller count before getting flights."
    if not legs_ready_for_flight_selection(legs):
        return (
            "Before selecting flights, ask whether the traveller wants nonstop for each unanswered leg. "
            "Call set_trip_legs to save prefer_nonstop=true or false on every leg first."
        )
    saved = runtime.state.get("flight_preferences")
    saved = FlightSearchPreferences.model_validate(saved) if saved else None
    preferences = flight_preferences or saved or FlightSearchPreferences()
    changed = preferences != saved
    key = runtime.config["configurable"]["thread_id"]
    coordinator = runtime.context.flight_searches
    if coordinator is not None:
        results = await asyncio.shield(coordinator.start(
            key, legs=legs, client=client, travelers=travelers, preferences=preferences,
        ))
    else:
        results = legs
    notes = []
    measurements = selection_measurements.get()
    run_id = str(uuid.uuid4())
    with trace.get_tracer(__name__).start_as_current_span(
        "travel_agent.get_flights", record_exception=False, set_status_on_exception=False,
    ) as span:
        span.set_attribute("openinference.span.kind", "CHAIN")
        span.set_attribute("selection_run_id", run_id)
        span.set_attribute("thread_id", key.split(":", 1)[-1])
        trip_id = runtime.config.get("configurable", {}).get("trip_id")
        if trip_id:
            span.set_attribute("trip_id", trip_id)
        for index, leg in enumerate(legs):
            if measurements is not None:
                measurements.leg_index = index
            try:
                if isinstance(results[index], Exception):
                    raise results[index]
                # All refreshes use the same function, including expired cached results.
                searched = await search_flights(
                    results[index].model_copy(update={"prefer_nonstop": leg.prefer_nonstop}),
                    client=client, travelers=travelers, preferences=preferences,
                )
                if not changed and leg.offer and _offer_is_current(leg.offer.expires_at) and (
                    searched.flight_search_parameters == leg.flight_search_parameters
                    and (not leg.prefer_nonstop or leg.offer.stops == 0)
                ):
                    legs[index] = searched.model_copy(update={"offer": leg.offer})
                    continue
                legs[index] = searched.model_copy(update={"offer": None})
                selected = await select_flight(
                    legs[index], preferences, client=client, selector_model=selector_model,
                )
                legs[index] = legs[index].model_copy(update={"offer": selected})
            except Exception as exc:
                logger.exception("flight.leg_failed")
                legs[index] = legs[index].model_copy(update={"offer": None})
                notes.append(f"[{index}] {type(exc).__name__}: {exc}")
    if coordinator is not None:
        coordinator.forget(key)
    summary = "Flight recommendations:\n" + _describe_legs(legs)
    for index, leg in enumerate(legs):
        if leg.offer:
            summary += f"\n[{index}] {leg.offer.departure or ''} → {leg.offer.arrival or ''}. {leg.offer.reasoning}"
    summary += "\nApplied flight filters: " + preferences.applied_filter_summary()
    if notes:
        summary += "\nProblems: " + "; ".join(notes)
    updates = {
        "legs": legs, "flight_preferences": preferences, "flights_confirmed": False,
        "messages": [ToolMessage(summary, tool_call_id=runtime.tool_call_id)],
    }
    return Command(update=apply_phase_transition(runtime.state, updates))


@tool
def confirm_flights(runtime: ToolRuntime) -> Command | str:
    """Record that the traveller has accepted every saved flight offer.

    Call this only after the traveller explicitly confirms that the presented flights
    work for them. It does not accept a phase argument; the backend advances the
    workflow automatically when confirmation is valid.
    """
    legs = runtime.state.get("legs") or []
    if not legs or any(leg.offer is None for leg in legs):
        return (
            "Cannot confirm flights until every itinerary leg has a saved offer. "
            "Search any remaining legs first."
        )
    if not legs_ready_for_flight_selection(legs):
        return "Save prefer_nonstop on every leg before confirming flights."
    if any(leg.prefer_nonstop and leg.offer.stops != 0 for leg in legs):
        return "Reselect flights: a saved offer does not satisfy its leg's nonstop requirement."

    updates = {
        "flights_confirmed": True,
        "messages": [
            ToolMessage(
                "Flights confirmed. Moving on to accommodation planning.",
                tool_call_id=runtime.tool_call_id,
            )
        ],
    }
    return Command(update=apply_phase_transition(runtime.state, updates))


@tool
async def get_saved_flights_info(runtime: ToolRuntime, leg_index: int | None = None) -> str:
    """Gets detailed information about the flight offers saved on the itinerary.

    Pass a leg_index for a single leg, or omit it for every leg that has an offer."""

    legs = runtime.state.get("legs") or []
    if not legs:
        return (
            "Can not get flight offer details; there is no itinerary saved. "
            "Call set_trip_legs, then get_flights."
            )

    if leg_index is None:
        targets = [i for i, leg in enumerate(legs) if leg.offer is not None]
        if not targets:
            return (
                "Can not get flight offer details; no leg has an offer saved yet. "
                "Call the get_flights tool first."
                )
    else:
        if not 0 <= leg_index < len(legs):
            return f"No leg at index {leg_index}; the itinerary has {len(legs)} leg(s)."
        if legs[leg_index].offer is None:
            return (
                f"Leg {leg_index} has no offer saved yet. "
                f"Choose flights for that leg first."
                )
        targets = [leg_index]

    sections = []
    for i in targets:
        leg = legs[i]
        offer_id = leg.offer.offer_id
        header = f"[{i}] {leg.origin} -> {leg.destination} on {leg.departure_date}"

        try:
            client = runtime.context.duffel_client
            if not isinstance(client, DuffelClient):
                raise RuntimeError("Direct Duffel client is not configured.")
            details = json.dumps(await client.get_offer(offer_id), indent=2)
        except Exception as e:
            details = (
                f"Couldn't fetch details for offer {offer_id}: {e}."
                "The offer may have expired — consider re-running the flights search for this leg."
                )
        sections.append(f"{header}\n{details}")

    return "\n\n".join(sections)
