from travel_agent.core.state import TripPhase
from travel_agent.core.workflow import next_phase


def test_next_phase_only_advances_when_each_phase_prerequisite_is_complete():
    assert next_phase(
        {
            "phase": "intake",
            "origin": "SFO",
            "departure_date": "2027-05-10",
            "return_date": "2027-05-17",
        }
    ) is TripPhase.RESEARCH

    assert next_phase(
        {
            "phase": "research",
            "legs": [{"origin": "SFO", "destination": "", "departure_date": "2027-05-10"}],
        }
    ) is TripPhase.RESEARCH

    assert next_phase(
        {
            "phase": "research",
            "legs": [{"origin": "SFO", "destination": "CDG", "departure_date": "2027-05-10"}],
        }
    ) is TripPhase.FLIGHTS

    assert next_phase(
        {
            "phase": "flights",
            "flights_confirmed": True,
            "legs": [{"origin": "SFO", "destination": "CDG", "offer": {}}],
        }
    ) is TripPhase.FLIGHTS

    assert next_phase(
        {
            "phase": "flights",
            "flights_confirmed": True,
            "legs": [{"origin": "SFO", "destination": "CDG", "offer": {"offer_id": "offer-1"}, "prefer_nonstop": False}],
        }
    ) is TripPhase.ACCOMMODATIONS


def test_flights_phase_cannot_complete_without_explicit_connection_answer():
    state = {
        "phase": "flights", "flights_confirmed": True,
        "legs": [{"origin": "SFO", "destination": "LAX", "offer": {"offer_id": "offer-1", "stops": 0}}],
    }
    assert next_phase(state) is TripPhase.FLIGHTS
    assert next_phase({**state, "flight_preferences": {"max_connections": 0}}) is TripPhase.FLIGHTS
    for answer in (False, True):
        assert next_phase({**state, "legs": [{**state["legs"][0], "prefer_nonstop": answer}]}) is TripPhase.ACCOMMODATIONS


def test_phase_cannot_advance_with_a_connection_on_a_nonstop_leg():
    assert next_phase({
        "phase": "flights", "flights_confirmed": True,
        "legs": [{"prefer_nonstop": True, "offer": {"offer_id": "connection", "stops": 1}}],
    }) is TripPhase.FLIGHTS
