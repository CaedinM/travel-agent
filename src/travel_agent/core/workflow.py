"""Backend-owned trip workflow transitions."""

from collections.abc import Mapping
from typing import Any

from travel_agent.core.state import INITIAL_TRIP_PHASE, TripPhase


def _field(value: object, name: str) -> Any:
    """Read a field from either a Pydantic state model or a serialized mapping."""
    if isinstance(value, Mapping):
        return value.get(name)
    return getattr(value, name, None)


def _is_iata_code(value: object) -> bool:
    return isinstance(value, str) and len(value) == 3 and value.isalpha()


def legs_ready_for_flight_selection(legs: list[object]) -> bool:
    """Every leg needs an explicit connection answer before flight selection."""
    return bool(legs) and all(isinstance(_field(leg, "prefer_nonstop"), bool) for leg in legs)


def _has_complete_itinerary(legs: list[object]) -> bool:
    """Return whether every leg has the minimum data needed for flight search."""
    return bool(legs) and all(
        _is_iata_code(_field(leg, "origin"))
        and _is_iata_code(_field(leg, "destination"))
        and bool(_field(leg, "departure_date"))
        for leg in legs
    )


def next_phase(state: Mapping[str, Any]) -> TripPhase:
    """Return the next valid phase for a fully merged TripState.

    This only advances the workflow. Handling changes that invalidate already-planned
    work (for example, new travel dates) will be added as explicit regression rules.
    """
    try:
        phase = TripPhase(state.get("phase", INITIAL_TRIP_PHASE))
    except (TypeError, ValueError):
        phase = INITIAL_TRIP_PHASE

    if phase is TripPhase.INTAKE:
        has_exact_dates = all(
            state.get(field)
            for field in ("origin", "departure_date", "return_date")
        )
        has_flexible_dates = all(
            state.get(field)
            for field in ("origin", "season", "trip_length")
        )
        if has_exact_dates or has_flexible_dates:
            return TripPhase.RESEARCH

    if phase is TripPhase.RESEARCH:
        legs = state.get("legs") or []
        if _has_complete_itinerary(legs):
            return TripPhase.FLIGHTS

    if phase is TripPhase.FLIGHTS:
        legs = state.get("legs") or []
        every_leg_has_offer = bool(legs) and all(
            _field(leg, "offer")
            and (not _field(leg, "prefer_nonstop") or _field(_field(leg, "offer"), "stops") == 0)
            for leg in legs
        )
        if (
            state.get("flights_confirmed") and every_leg_has_offer
            and legs_ready_for_flight_selection(legs)
        ):
            return TripPhase.ACCOMMODATIONS

    return phase


def apply_phase_transition(
    current_state: Mapping[str, Any], updates: Mapping[str, Any]
) -> dict[str, Any]:
    """Merge a tool update with state and append the backend-computed phase."""
    updated = dict(updates)
    updated["phase"] = next_phase({**current_state, **updated})
    return updated
