"""Fake flight offers, providers, and tool runtime shared by flight and API tests."""

from types import SimpleNamespace
from unittest.mock import AsyncMock

from travel_agent.core.models import FlightOffer, FlightSearchPreferences, Leg
from travel_agent.core.state import TripPhase
from travel_agent.flights.flight_selector import FlightSelectionDecision


def offer(identifier="offer-1", **changes):
    return FlightOffer.model_validate({
        "id": identifier, "offer_request_id": "request-1", "total_amount": "100.00",
        "total_currency": "USD", "provider_extension": {"keep": True},
        "slices": [{"duration": "PT2H", "segments": [{
            "departing_at": "2027-05-10T10:00:00", "arriving_at": "2027-05-10T12:00:00",
            "operating_carrier": {"name": "Test Air", "iata_code": "UA"},
            "passengers": [{"cabin_class": "economy", "baggages": [{"type": "checked", "quantity": 1}]}],
        }]}], **changes,
    })


def leg(**changes):
    return Leg(**{"origin": "SFO", "destination": "LAX", "departure_date": "2027-05-10", "prefer_nonstop": False, **changes})


def selector(identifier="offer-1", decision=True):
    raw = SimpleNamespace(
        usage_metadata={"input_tokens": 12, "output_tokens": 4},
        response_metadata={"model_name": "test-selector"},
    )
    structured = SimpleNamespace(ainvoke=AsyncMock(return_value={
        "parsed": FlightSelectionDecision(offer_id=identifier, tradeoff_explanation="Best match") if decision else None,
        "raw": raw,
    }))
    model = SimpleNamespace(
        with_structured_output=lambda *args, **kwargs: structured,
        get_num_tokens_from_messages=lambda messages: 100,
    )
    return model, structured


def runtime(legs=None, preferences=None, coordinator=None):
    model, _ = selector()
    return SimpleNamespace(
        state={"phase": TripPhase.FLIGHTS, "legs": legs or [leg()], "travelers": 2,
               "flight_preferences": preferences if preferences is not None else FlightSearchPreferences()},
        context=SimpleNamespace(
            duffel_client=SimpleNamespace(search_one_way=AsyncMock(return_value={
                "id": "request-1", "offers": [offer().model_dump()],
            })), flight_selector_model=model, flight_searches=coordinator,
        ),
        config={"configurable": {"thread_id": "user:thread", "trip_id": "trip"}},
        tool_call_id="test-call",
    )
