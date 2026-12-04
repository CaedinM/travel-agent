import pytest

from travel_agent.core.models import FlightSearchPreferences, Leg
from travel_agent.flights.flight_selector import (
    FlightOption,
    NoEligibleFlightOfferError,
    eligible_flight_options,
)


def option(
    identifier: str,
    *,
    price: float,
    duration: int,
    stops: int,
    departure: str,
    carrier_codes: tuple[str, ...] = (),
    included_checked_baggage: str = "Unknown (not returned by airline)",
) -> FlightOption:
    return FlightOption(
        offer_id=identifier,
        offer_request_id="orq_test",
        price=price,
        price_text=str(price),
        currency="USD",
        departure=departure,
        arrival="2027-05-01T20:00:00",
        duration="PT1H",
        duration_minutes=duration,
        stops=stops,
        carriers=("Test Air",),
        expires_at=None,
        carrier_iata_codes=carrier_codes,
        cabin_classes=("economy",),
        included_checked_baggage=included_checked_baggage,
    )


def test_eligibility_applies_hard_constraints():
    candidates = [
        option(
            "cheap-connection", price=100, duration=180, stops=1,
            departure="2027-05-01T09:00:00", carrier_codes=("UA",),
        ),
        option(
            "wrong-airline", price=120, duration=90, stops=0,
            departure="2027-05-01T09:30:00", carrier_codes=("AS",),
        ),
        option(
            "eligible", price=150, duration=120, stops=0,
            departure="2027-05-01T10:00:00", carrier_codes=("UA",),
            included_checked_baggage="1 checked bag included per passenger",
        ),
    ]
    preferences = FlightSearchPreferences(
        cabin_class="economy",
        departure_time_from="09:00",
        required_airline_iata_codes=["UA"],
        checked_bags_per_traveler=1,
        require_included_checked_bags=True,
    )

    selected = eligible_flight_options(
        candidates=candidates, preferences=preferences
    )

    assert [option.offer_id for option in selected] == ["eligible"]


def test_eligibility_never_relaxes_hard_constraints():
    candidates = [
        option("one-stop", price=100, duration=90, stops=1, departure="2027-05-01T09:00:00"),
    ]

    with pytest.raises(NoEligibleFlightOfferError, match="no constraints were relaxed"):
        eligible_flight_options(
            candidates=candidates,
            preferences=FlightSearchPreferences(cabin_class="business"),
        )


@pytest.mark.parametrize("stops", [1, 2])
def test_eligibility_keeps_connecting_alternatives_before_leg_policy(stops):
    connection = option(
        "connection", price=100, duration=300, stops=stops,
        departure="2027-05-01T09:00:00",
    )
    nonstop = option(
        "nonstop", price=400, duration=120, stops=0,
        departure="2027-05-01T10:00:00",
    )
    preferences = FlightSearchPreferences()

    assert eligible_flight_options([nonstop, connection], preferences) == [nonstop, connection]
    assert eligible_flight_options([connection], preferences) == [connection]


def test_leg_connection_preference_is_optional_and_strict():
    leg = Leg(origin="SFO", destination="LAX")
    assert leg.prefer_nonstop is None
    for answer in (False, True):
        assert Leg(origin="SFO", destination="LAX", prefer_nonstop=answer).prefer_nonstop is answer
    with pytest.raises(ValueError):
        Leg(origin="SFO", destination="LAX", prefer_nonstop="yes")


def test_typed_preferences_reject_invalid_duffel_values():
    with pytest.raises(ValueError, match="cabin_class"):
        FlightSearchPreferences(cabin_class="premium economy")
    with pytest.raises(ValueError, match="departure_time_from"):
        FlightSearchPreferences(
            departure_time_from="18:00", departure_time_to="09:00"
        )
    with pytest.raises(ValueError, match="IATA"):
        FlightSearchPreferences(required_airline_iata_codes=["United"])


def test_midnight_latest_arrival_is_normalized_to_end_of_day():
    preferences = FlightSearchPreferences(arrival_time_to="00:00")

    assert preferences.arrival_time_to == "23:59"


def test_applied_filter_summary_discloses_fuzzy_timing_assumption():
    preferences = FlightSearchPreferences(
        departure_time_from="08:00",
        arrival_time_to="20:00",
        summary=(
            "Interpreted 'not too early or late' as departing after 08:00 "
            "and arriving by 20:00."
        ),
    )

    assert preferences.applied_filter_summary() == (
        "departure 08:00–end of day; arrival start of day–20:00. "
        "Assumption/summary: Interpreted 'not too early or late' as departing "
        "after 08:00 and arriving by 20:00."
    )
