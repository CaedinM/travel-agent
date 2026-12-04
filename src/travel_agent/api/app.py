"""HTTP interface for the travel-planning agent."""

import asyncio
import logging
import os
import uuid
from types import SimpleNamespace
from contextlib import asynccontextmanager

import redis.asyncio as redis
from dotenv import load_dotenv
from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from langchain.messages import HumanMessage
from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver
from langgraph.checkpoint.serde.jsonplus import JsonPlusSerializer
from pydantic import BaseModel, Field

from travel_agent.agents.orchestrator import build_orchestrator_agent
from travel_agent.api.auth import current_user_id
from travel_agent.api.health import router as health_router
from travel_agent.api.security import client_ip, content_security_policy
from travel_agent.api.webhooks import handle_clerk_webhook
from travel_agent.core.models import BestOffer, FlightPipelineMetric, FlightSearchPreferences
from travel_agent.core.models import FlightOffer, HotelOption, Leg
from travel_agent.core.responses import DestinationSuggestion, PlannerResponse
from travel_agent.core.state import INITIAL_TRIP_PHASE, TripPhase, TripSnapshot
from travel_agent.core.workflow import legs_ready_for_flight_selection
from travel_agent.core.token_limits import (
    CHAT_TOKEN_RESERVATION,
    FLIGHT_SELECTION_TOKENS_PER_LEG,
    FREE_MONTHLY_TOKEN_LIMIT,
    PAID_MONTHLY_TOKEN_LIMIT,
)
from travel_agent.flights.duffel import DuffelClient
from travel_agent.infrastructure.database import (
    create_resumed_thread,
    create_trip_and_thread,
    initialize_database,
    list_trips,
    load_trip_state,
    save_trip_state,
    set_trip_status,
    reserve_monthly_tokens,
    settle_monthly_tokens,
    trip_for_thread,
)
from travel_agent.infrastructure.resources import open_resources, validate_chat_message_length
from travel_agent.infrastructure.phoenix import configure_runtime_tracing, runtime_chat_turn
from travel_agent.tools.trip import get_flights
from travel_agent.flights.background import FlightSearchTasks, collect_selection_measurements

load_dotenv()
redis_url = os.environ["REDIS_URL"]
logger = logging.getLogger(__name__)

class ChatRequest(BaseModel):
    """A message sent by a frontend user to the travel agent."""

    message: str = Field(min_length=1, description="The user's message to the agent.")
    thread_id: str | None = Field(
        default=None,
        description="An ID returned by a previous request to continue that conversation.",
    )
    trip_id: str | None = Field(
        default=None,
        description="An existing trip to resume in a new chat thread.",
    )


class ChatResponse(BaseModel):
    response: str
    thread_id: str
    trip_id: str
    destination_suggestions: list[DestinationSuggestion] = Field(default_factory=list)


class TripSummaryResponse(BaseModel):
    trip_id: str
    title: str
    status: str
    state_version: int
    created_at: str
    updated_at: str


class ResumeTripResponse(BaseModel):
    trip_id: str
    thread_id: str


class FlightSelectionRequest(BaseModel):
    """Typed and natural-language preferences submitted for flight selection."""

    preferences: FlightSearchPreferences = Field(
        default_factory=FlightSearchPreferences,
        description="Typed flight constraints and natural-language requirements.",
    )


class ClerkConfigResponse(BaseModel):
    """The safe-to-expose Clerk configuration needed by the browser SDK."""

    publishable_key: str


class TripProgressResponse(BaseModel):
    """The small, client-safe subset of a trip used by the planning sidebar."""

    thread_id: str
    phase: TripPhase
    origin: str | None = None
    departure_date: str | None = None
    return_date: str | None = None
    season: str | None = None
    destinations: list[str] = Field(default_factory=list)
    travelers: int | None = None
    flights_ready: bool = False
    accommodations_ready: bool = False
    direct_flight_search: bool = False
    flight_offers: list["FlightOfferCardResponse"] = Field(default_factory=list)


class FlightOfferCardResponse(BaseModel):
    """The selected offer facts needed by the chat's visual flight cards."""

    leg_index: int
    origin: str
    destination: str
    departure_date: str | None = None
    offer_id: str
    price: str
    currency: str
    departure: str | None = None
    arrival: str | None = None
    duration_minutes: int | None = None
    stops: int | None = None
    carriers: list[str] = Field(default_factory=list)
    included_checked_baggage: str | None = None
    additional_checked_baggage: list[str] = Field(default_factory=list)


class FlightMetricsResponse(BaseModel):
    """Recent runtime measurements; these are not checkpointed trip facts."""

    thread_id: str
    metrics: list[FlightPipelineMetric] = Field(default_factory=list)


def trip_progress(thread_id: str, state: dict) -> TripProgressResponse:
    """Project persisted state into the sidebar contract without exposing messages/offers."""
    origin = state.get("origin")
    legs = state.get("legs") or []

    def field(leg: object, name: str):
        return leg.get(name) if isinstance(leg, dict) else getattr(leg, name, None)

    destinations = [
        destination
        for leg in legs
        if (destination := field(leg, "destination")) and destination != origin
    ]
    flights_ready = bool(legs) and all(field(leg, "offer") is not None for leg in legs)
    offers = []
    for index, leg in enumerate(legs):
        raw_offer = field(leg, "offer")
        if raw_offer is None:
            continue
        offer = BestOffer.model_validate(raw_offer)
        offers.append(FlightOfferCardResponse(
            leg_index=index,
            origin=field(leg, "origin") or "",
            destination=field(leg, "destination") or "",
            departure_date=field(leg, "departure_date"),
            offer_id=offer.offer_id,
            price=offer.price,
            currency=offer.currency,
            departure=offer.departure,
            arrival=offer.arrival,
            duration_minutes=offer.duration_minutes,
            stops=offer.stops,
            carriers=offer.carriers,
            included_checked_baggage=offer.included_checked_baggage,
            additional_checked_baggage=offer.additional_checked_baggage,
        ))
    try:
        phase = TripPhase(state.get("phase", INITIAL_TRIP_PHASE))
    except (TypeError, ValueError):
        phase = INITIAL_TRIP_PHASE

    return TripProgressResponse(
        thread_id=thread_id,
        phase=phase,
        origin=origin,
        departure_date=state.get("departure_date"),
        return_date=state.get("return_date"),
        season=state.get("season"),
        destinations=destinations,
        travelers=state.get("travelers"),
        flights_ready=flights_ready,
        direct_flight_search=True,
        flight_offers=offers,
    )


def persisted_trip_state(state: dict) -> dict:
    """Validate and strip message/transient fields before saving a trip."""
    return TripSnapshot.model_validate(state).model_dump(mode="json")


def trip_title(state: dict) -> str:
    """Give the trip list a useful, non-LLM-generated label."""
    legs = state.get("legs") or []
    origin = state.get("origin")
    first = legs[0] if legs else None
    destination = first.get("destination") if isinstance(first, dict) else getattr(first, "destination", None)
    if origin and destination:
        return f"{origin} to {destination}"
    if destination:
        return f"Trip to {destination}"
    return "Untitled trip"


async def save_current_trip_state(request: Request, clerk_user_id: str, trip_id: str, state: dict) -> None:
    """Save the durable planning snapshot after a successful state change."""
    snapshot = persisted_trip_state(state)
    saved_version = await asyncio.to_thread(
        save_trip_state, clerk_user_id, trip_id, snapshot, trip_title(snapshot)
    )
    if saved_version is None:
        raise HTTPException(status_code=404, detail="Trip not found")


def _start_background_flights(request: Request, user_id: str, trip_id: str, config: dict, state: dict) -> None:
    """Schedule searches and safely publish results without touching selected flights."""
    resources = request.app.state.resources
    coordinator = resources.flight_searches
    key = config["configurable"]["thread_id"]
    legs = [Leg.model_validate(leg) for leg in state.get("legs", [])]
    travelers = state.get("travelers")
    if not legs or not isinstance(travelers, int) or travelers < 1 or resources.duffel_client is None:
        coordinator.forget(key)
        return
    preferences = FlightSearchPreferences.model_validate(state.get("flight_preferences") or {})

    async def publish(signature: tuple, results: list[Leg | Exception]) -> None:
        async with coordinator.lock(key):
            if not coordinator.is_current(key, search_task):
                return
            snapshot = await request.app.state.agent.aget_state(config)
            current = dict(snapshot.values or {})
            current_legs = [Leg.model_validate(leg) for leg in current.get("legs", [])]
            current_preferences = FlightSearchPreferences.model_validate(current.get("flight_preferences") or {})
            if coordinator.signature(current_legs, current.get("travelers"), current_preferences) != signature:
                return
            merged = [leg.model_copy(update={
                "flight_options": result.flight_options,
                "flight_search_parameters": result.flight_search_parameters,
            }) if isinstance(result, Leg) else leg for leg, result in zip(current_legs, results)]
            await request.app.state.agent.aupdate_state(config, {"legs": merged})
            await save_current_trip_state(request, user_id, trip_id, {**current, "legs": merged})

    search_task = coordinator.start(
        key, legs=legs, client=resources.duffel_client, travelers=travelers,
        preferences=preferences, publish=publish,
    )


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Open shared service connections once and close them at shutdown."""
    app.state.phoenix_tracing_enabled = configure_runtime_tracing()
    await asyncio.to_thread(initialize_database)
    redis_client = redis.from_url(redis_url)
    app.state.redis = redis_client
    try:
        serde = JsonPlusSerializer(
            allowed_msgpack_modules=[
                Leg,
                FlightOffer,
                BestOffer,
                FlightSearchPreferences,
                HotelOption,
                FlightPipelineMetric,
                TripPhase,
                DestinationSuggestion,
                PlannerResponse,
            ]
        )
        async with AsyncPostgresSaver.from_conn_string(
            os.environ["DATABASE_URL"], serde=serde
        ) as checkpointer:
            await checkpointer.setup()
            async with open_resources() as resources:
                app.state.resources = resources
                app.state.agent = build_orchestrator_agent(checkpointer)
                yield
    finally:
        await redis_client.aclose()


app = FastAPI(title="Travel Agent API", lifespan=lifespan)
app.include_router(health_router)
app.mount("/static", StaticFiles(directory="frontend/dist"), name="static")


@app.middleware("http")
async def apply_security_headers(request: Request, call_next):
    """Limit browser capabilities and untrusted resource origins for every response."""
    response = await call_next(request)
    response.headers.setdefault(
        "Content-Security-Policy",
        content_security_policy(os.environ.get("CLERK_PUBLISHABLE_KEY")),
    )
    response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
    response.headers.setdefault("X-Content-Type-Options", "nosniff")
    response.headers.setdefault("Permissions-Policy", "camera=(), geolocation=(), microphone=()")
    return response

LIMIT = 10
WINDOW = 60

_INCREMENT_WITH_EXPIRY = """
local count = redis.call('INCR', KEYS[1])
if count == 1 then
    redis.call('EXPIRE', KEYS[1], ARGV[1])
end
return {count, redis.call('TTL', KEYS[1])}
"""


async def rate_limit(request: Request) -> None:
    """Enforce the per-client fixed-window limit for costly API requests."""
    client_id = client_ip(request)
    key = f"rate_limit:{client_id}"

    count, ttl = await request.app.state.redis.eval(
        _INCREMENT_WITH_EXPIRY, 1, key, WINDOW
    )
    if count > LIMIT:
        raise HTTPException(
            status_code=429,
            detail=f"Rate limit exceeded. Try again in {ttl}s.",
            headers={"Retry-After": str(max(ttl, 0))},
        )


def _reported_token_count(value: object) -> int:
    """Read total provider-reported tokens from a LangChain message or metric."""
    usage = value if isinstance(value, dict) else getattr(value, "usage_metadata", None)
    if not isinstance(usage, dict):
        return 0
    total_tokens = usage.get("total_tokens")
    if isinstance(total_tokens, int) and total_tokens >= 0:
        return total_tokens
    return sum(
        token_count
        for token_count in (usage.get("input_tokens"), usage.get("output_tokens"))
        if isinstance(token_count, int) and token_count >= 0
    )


async def reserve_token_budget(clerk_user_id: str, reservation_tokens: int):
    """Hold monthly token budget before work that can invoke an OpenAI model."""
    reservation = await asyncio.to_thread(
        reserve_monthly_tokens,
        clerk_user_id,
        reservation_tokens,
        FREE_MONTHLY_TOKEN_LIMIT,
        PAID_MONTHLY_TOKEN_LIMIT,
    )
    if reservation is None:
        raise HTTPException(
            status_code=402,
            detail="Your monthly AI allowance has been used. Upgrade to continue planning.",
        )
    return reservation


async def settle_token_budget(clerk_user_id: str, reservation, actual_tokens: int) -> None:
    """Record actual reported usage and release unused reserved token budget."""
    try:
        await asyncio.to_thread(
            settle_monthly_tokens, clerk_user_id, reservation, actual_tokens
        )
    except Exception:
        logger.exception("database.token_usage_settlement_failed")


@app.get("/", include_in_schema=False)
async def chat_interface() -> FileResponse:
    """Serve the small browser client alongside the API."""
    return FileResponse("frontend/dist/index.html")


@app.get("/auth/config", response_model=ClerkConfigResponse)
async def clerk_config() -> ClerkConfigResponse:
    """Provide Clerk's publishable key without placing configuration in source."""
    publishable_key = os.environ.get("CLERK_PUBLISHABLE_KEY")
    if not publishable_key:
        raise HTTPException(status_code=503, detail="Clerk authentication is not configured.")
    return ClerkConfigResponse(publishable_key=publishable_key)


@app.post("/webhooks/clerk", status_code=200)
async def clerk_webhook(request: Request) -> dict[str, str]:
    """Accept Clerk's signed lifecycle events without session authentication."""
    return await handle_clerk_webhook(request)


@app.get("/trips", response_model=list[TripSummaryResponse])
async def get_trips(user_id: str = Depends(current_user_id)) -> list[TripSummaryResponse]:
    """List the signed-in user's saved trips for a resume picker."""
    rows = await asyncio.to_thread(list_trips, user_id)
    return [
        TripSummaryResponse(
            trip_id=str(row["trip_id"]), title=row["title"], status=row["status"],
            state_version=row["state_version"], created_at=row["created_at"].isoformat(),
            updated_at=row["updated_at"].isoformat(),
        )
        for row in rows
    ]


@app.post("/trips/{trip_id}/resume", response_model=ResumeTripResponse)
async def resume_trip(
    trip_id: str, request: Request, user_id: str = Depends(current_user_id)
) -> ResumeTripResponse:
    """Start a fresh chat thread linked to an owned saved trip."""
    thread_id = str(uuid.uuid4())
    created = await asyncio.to_thread(create_resumed_thread, user_id, trip_id, thread_id)
    if not created:
        raise HTTPException(status_code=404, detail="Trip not found")
    state = await asyncio.to_thread(load_trip_state, user_id, trip_id)
    if state is None:
        raise HTTPException(status_code=404, detail="Trip not found")
    config = {"configurable": {"thread_id": f"{user_id}:{thread_id}"}}
    # Keep nested Pydantic models intact for tools that read the graph state.
    restored_state = dict(TripSnapshot.model_validate(state))
    await request.app.state.agent.aupdate_state(config, restored_state)
    _start_background_flights(request, user_id, trip_id, config, restored_state)
    return ResumeTripResponse(trip_id=trip_id, thread_id=thread_id)


@app.post("/trips/{trip_id}/archive", status_code=204)
async def archive_trip(trip_id: str, user_id: str = Depends(current_user_id)) -> None:
    """Hide an owned trip from future resume actions without deleting its data."""
    archived = await asyncio.to_thread(set_trip_status, user_id, trip_id, "archived")
    if not archived:
        raise HTTPException(status_code=404, detail="Trip not found")


@app.get("/trips/{thread_id}/progress", response_model=TripProgressResponse)
async def get_trip_progress(
    thread_id: str, request: Request, user_id: str = Depends(current_user_id)
) -> TripProgressResponse:
    """Return the persisted planning fields for one chat thread."""
    trip_id = await asyncio.to_thread(trip_for_thread, user_id, thread_id)
    if trip_id is None:
        raise HTTPException(status_code=404, detail="Trip not found")
    config = {"configurable": {"thread_id": f"{user_id}:{thread_id}"}}
    snapshot = await request.app.state.agent.aget_state(config)
    state = dict(snapshot.values or {})
    if not state:
        raise HTTPException(status_code=404, detail="Trip not found")
    return trip_progress(thread_id, state)


@app.get("/trips/{thread_id}/flight-metrics", response_model=FlightMetricsResponse)
async def get_flight_metrics(
    thread_id: str, request: Request, user_id: str = Depends(current_user_id)
) -> FlightMetricsResponse:
    """Return per-leg timing and selection measurements for this trip."""
    trip_id = await asyncio.to_thread(trip_for_thread, user_id, thread_id)
    if trip_id is None:
        raise HTTPException(status_code=404, detail="Trip not found")
    config = {"configurable": {"thread_id": f"{user_id}:{thread_id}"}}
    snapshot = await request.app.state.agent.aget_state(config)
    state = dict(snapshot.values or {})
    if not state:
        raise HTTPException(status_code=404, detail="Trip not found")
    return FlightMetricsResponse(
        thread_id=thread_id,
        metrics=request.app.state.resources.flight_searches.metrics.get(config["configurable"]["thread_id"], []),
    )


@app.post(
    "/trips/{thread_id}/flights/select",
    response_model=ChatResponse,
    dependencies=[Depends(rate_limit)],
)
async def select_flights_from_preferences(
    thread_id: str,
    payload: FlightSelectionRequest,
    request: Request,
    user_id: str = Depends(current_user_id),
) -> ChatResponse:
    """Use the shared get_flights workflow without a preliminary chat-model turn."""
    trip_id = await asyncio.to_thread(trip_for_thread, user_id, thread_id)
    if trip_id is None:
        raise HTTPException(status_code=404, detail="Trip not found")
    config = {"configurable": {"thread_id": f"{user_id}:{thread_id}"}}
    async with request.app.state.resources.flight_searches.lock(config["configurable"]["thread_id"]):
        snapshot = await request.app.state.agent.aget_state(config)
        state = dict(snapshot.values or {})
        if not state:
            raise HTTPException(status_code=404, detail="Trip not found")
        if state.get("phase") != TripPhase.FLIGHTS:
            raise HTTPException(status_code=409, detail="Flight preferences can only be submitted in the flights phase.")
        resources = request.app.state.resources
        if not state.get("legs") or not state.get("travelers"):
            raise HTTPException(status_code=409, detail="Save the itinerary and traveler count before searching flights.")
        if resources.duffel_client is None or resources.flight_selector_model is None:
            raise HTTPException(status_code=503, detail="Flight-search services are unavailable.")
        preferences = payload.preferences
        if not legs_ready_for_flight_selection(state["legs"]):
            raise HTTPException(
                status_code=409,
                detail="Ask whether nonstop is preferred and save prefer_nonstop on every leg before selecting flights.",
            )
        token_reservation = await reserve_token_budget(
            user_id, len(state["legs"]) * FLIGHT_SELECTION_TOKENS_PER_LEG,
        )
        with collect_selection_measurements() as measurements:
            try:
                runtime = SimpleNamespace(
                    state=state, context=resources, tool_call_id=str(uuid.uuid4()),
                    config={"configurable": {**config["configurable"], "trip_id": str(trip_id)}},
                )
                command = await get_flights.coroutine(runtime, flight_preferences=preferences)
                if isinstance(command, str):
                    raise HTTPException(status_code=409, detail=command)
                await request.app.state.agent.aupdate_state(config, command.update)
                updated_snapshot = await request.app.state.agent.aget_state(config)
                await save_current_trip_state(request, user_id, str(trip_id), dict(updated_snapshot.values or {}))
            finally:
                resources.flight_searches.metrics[config["configurable"]["thread_id"]] = measurements.metrics
                await settle_token_budget(user_id, token_reservation, sum(
                    (metric.input_tokens or 0) + (metric.output_tokens or 0)
                    for metric in measurements.metrics
                ))
        return ChatResponse(
            response=command.update["messages"][0].content, thread_id=thread_id, trip_id=str(trip_id),
        )


@app.post("/chat", response_model=ChatResponse, dependencies=[Depends(rate_limit)])
async def chat(
    payload: ChatRequest,
    request: Request,
    user_id: str = Depends(current_user_id),
) -> ChatResponse:
    """Send a message to the agent and return its final reply."""
    message = payload.message.strip()
    if not message:
        raise HTTPException(status_code=422, detail="message must not be blank")
    try:
        validate_chat_message_length(message)
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error

    if payload.thread_id and payload.trip_id:
        raise HTTPException(status_code=422, detail="Send either thread_id or trip_id, not both")

    is_new_thread = payload.thread_id is None
    thread_id = payload.thread_id or str(uuid.uuid4())
    restored_state: dict | None = None
    if payload.thread_id:
        trip_uuid = await asyncio.to_thread(trip_for_thread, user_id, thread_id)
        if trip_uuid is None:
            raise HTTPException(status_code=404, detail="Trip not found")
        trip_id = str(trip_uuid)
    elif payload.trip_id:
        trip_id = payload.trip_id
        restored_state = await asyncio.to_thread(load_trip_state, user_id, trip_id)
        if restored_state is None:
            raise HTTPException(status_code=404, detail="Trip not found")

    token_reservation = await reserve_token_budget(user_id, CHAT_TOKEN_RESERVATION)
    if payload.trip_id:
        created = await asyncio.to_thread(create_resumed_thread, user_id, payload.trip_id, thread_id)
        if not created:
            await settle_token_budget(user_id, token_reservation, 0)
            raise HTTPException(status_code=404, detail="Trip not found")
    elif payload.thread_id is None:
        trip_id = str(await asyncio.to_thread(create_trip_and_thread, user_id, thread_id))

    # The browser only sees the opaque UUID. Prefixing the persisted key with the
    # Clerk user ID prevents a guessed UUID from reading another user's trip.
    config = {"configurable": {"thread_id": f"{user_id}:{thread_id}", "trip_id": trip_id}}
    async with request.app.state.resources.flight_searches.lock(config["configurable"]["thread_id"]):
        previous_snapshot = await request.app.state.agent.aget_state(config)
        previous_state = dict(previous_snapshot.values or {})
        previous_message_count = len(previous_state.get("messages") or [])
        agent_input = {"messages": [HumanMessage(content=message)]}
        if restored_state is not None:
            agent_input.update(dict(TripSnapshot.model_validate(restored_state)))
        elif is_new_thread:
            agent_input["phase"] = INITIAL_TRIP_PHASE

        result: dict = {}
        with collect_selection_measurements() as measurements, runtime_chat_turn(
            thread_id, message, turn_index=previous_message_count // 2
        ) as turn_span:
            try:
                result = await request.app.state.agent.ainvoke(
                    agent_input,
                    config=config,
                    context=request.app.state.resources,
                )
            finally:
                await settle_token_budget(
                    user_id,
                    token_reservation,
                    sum(_reported_token_count(msg) for msg in result.get("messages", [])[previous_message_count:])
                    + sum((metric.input_tokens or 0) + (metric.output_tokens or 0) for metric in measurements.metrics),
                )
            request.app.state.resources.flight_searches.metrics[config["configurable"]["thread_id"]] = measurements.metrics
            structured_response = result.get("structured_response")
            if isinstance(structured_response, PlannerResponse):
                structured_response = structured_response.for_trip_state(result)
                response = structured_response.response
                destination_suggestions = structured_response.destination_suggestions
            else:
                content = result["messages"][-1].content
                response = content if isinstance(content, str) else str(content)
                destination_suggestions = []
            if turn_span is not None:
                turn_span.set_attribute("output.value", response)
        await save_current_trip_state(request, user_id, trip_id, result)

        _start_background_flights(request, user_id, trip_id, config, result)

        return ChatResponse(response=response, thread_id=thread_id, trip_id=trip_id,
                            destination_suggestions=destination_suggestions)
