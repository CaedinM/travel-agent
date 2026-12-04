from datetime import date

import pytest

from jev_dataset.dataset import candidate_set, manifest
from jev_dataset.models import Preferences
from jev_dataset.synthetic import scenario_set, synthetic_cases
from jev_dataset.labeling import permitted_label_offers
from jev_dataset.capture import capture_one
from test_dataset import FakeProvider
import asyncio


def policy_fixture(nonstop_price, connection_price, nonstop_duration=100, connection_duration=150):
    plan = manifest("test", date(2026, 10, 25))
    source = candidate_set(asyncio.run(capture_one(FakeProvider(), plan.searches[0], "test")))
    candidate = scenario_set(source, source.offers[0], 0)
    base = candidate.offers[0]
    nonstop = base.model_copy(deep=True, update={"offer_id": "nonstop", "connections": 0, "duration_minutes": nonstop_duration, "total_amount": str(nonstop_price)})
    connection = base.model_copy(deep=True, update={"offer_id": "connection", "connections": 1, "duration_minutes": connection_duration, "total_amount": str(connection_price)})
    candidate = candidate.model_copy(update={"offers": [nonstop, connection]})
    case = synthetic_cases([candidate])[0]
    case.leg = case.leg.model_copy(update={"prefer_nonstop": True})
    case.preferences = Preferences(cabin_class="economy")
    return candidate, case


@pytest.mark.parametrize("fare,duration,expected", [
    (300, 150, {"nonstop"}),
    (301, 150, {"nonstop", "connection"}),
    (301, 151, {"nonstop"}),
    (301, None, {"nonstop"}),
])
def test_connection_exception_requires_both_thresholds(fare, duration, expected):
    candidate, case = policy_fixture(fare, 100, connection_duration=duration)
    assert {offer.offer_id for offer in permitted_label_offers(candidate, case)} == expected


def test_connection_is_allowed_when_no_nonstop_is_available():
    candidate, case = policy_fixture(300, 100)
    candidate.offers = [offer for offer in candidate.offers if offer.connections]
    assert [offer.offer_id for offer in permitted_label_offers(candidate, case)] == ["connection"]


def test_connections_allowed_case_has_no_nonstop_exception_threshold():
    candidate, case = policy_fixture(100, 90, connection_duration=600)
    case.leg = case.leg.model_copy(update={"prefer_nonstop": False})
    assert len(permitted_label_offers(candidate, case)) == 2


def test_exception_compares_bag_inclusive_totals():
    candidate, case = policy_fixture(300, 100)
    case.preferences.checked_bags_per_traveler = 1
    nonstop, connection = candidate.offers
    for segment in nonstop.segments:
        for passenger in segment.passengers:
            passenger.checked_bags = 0
    for segment in connection.segments:
        for passenger in segment.passengers:
            passenger.checked_bags = 1
    assert {o.offer_id for o in permitted_label_offers(candidate, case)} == {"nonstop", "connection"}
    for segment in connection.segments:
        for passenger in segment.passengers:
            passenger.checked_bags = 0
    assert {o.offer_id for o in permitted_label_offers(candidate, case)} == {"nonstop"}
