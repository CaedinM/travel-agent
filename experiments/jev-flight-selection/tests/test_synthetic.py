from __future__ import annotations

import json
from datetime import date
from decimal import Decimal

import pytest

from jev_dataset.dataset import load, manifest, validate
from jev_dataset.models import Preferences
from jev_dataset.storage import write_json
from jev_dataset.synthetic import (
    bag_inclusive_cost, build_counterfactuals, scenario_set, synthetic_cases,
    validate_challenges, validate_design,
)
from jev_dataset.models import CandidateSet, Offer

# Share provider fixtures without making network requests.
from test_dataset import FakeProvider
from jev_dataset.capture import capture_one
from jev_dataset.dataset import author_cases, candidate_set
import asyncio


@pytest.fixture
def source(tmp_path):
    root = tmp_path / "v1"
    plan = manifest("v1", date(2026, 10, 25))
    sets = [candidate_set(asyncio.run(capture_one(FakeProvider(), s, "test"))) for s in plan.searches]
    cases = author_cases(sets)
    cases[0].optimal_offer_id = sets[0].offers[0].offer_id
    write_json(root / "manifest.json", plan.model_dump(mode="json"))
    for candidate in sets:
        write_json(root / "candidates" / f"{candidate.id}.json", candidate.model_dump(mode="json"))
    write_json(root / "cases.json", {"schema_version": 1, "cases": [c.model_dump(mode="json") for c in cases]})
    return root


def test_counterfactuals_are_unlabeled_reproducible_and_preserve_source(source, tmp_path):
    before = (source / "cases.json").read_bytes()
    root = tmp_path / "v2"
    report = build_counterfactuals(source, root)
    assert report["cases"] == 30 and report["labels"] == 0
    assert (source / "cases.json").read_bytes() == before
    plan, sets, cases = load(root)
    assert all(len(candidate.offers) == 6 for candidate in sets)
    validate(plan, sets, cases, require_unlabeled=True)
    validate_design(root, plan, sets, cases)
    assert all(c.optimal_offer_id is None for c in cases)
    with pytest.raises(ValueError, match="empty"):
        build_counterfactuals(source, root)


def test_bag_cost_is_charged_per_passenger_and_not_per_segment(source, tmp_path):
    root = tmp_path / "v2"
    build_counterfactuals(source, root)
    _, sets, _ = load(root)
    candidate = sets[9]  # two travelers in premium economy
    offer = next(o for o in candidate.offers if o.offer_id.endswith("_E"))
    assert len(offer.segments) == 2
    base = Decimal(offer.total_amount)
    included = offer.segments[0].passengers[0].checked_bags
    fee = Decimal(offer.bag_services[0].total_amount)
    assert bag_inclusive_cost(offer, included + 1) == base + fee * 2
    assert bag_inclusive_cost(offer, included) == base


def test_overnight_local_arrivals_are_consistent_with_elapsed_time(source, tmp_path):
    from datetime import datetime
    from zoneinfo import ZoneInfo
    from jev_dataset.synthetic import ROUTE_FACTS
    root = tmp_path / "v2"
    build_counterfactuals(source, root)
    _, sets, _ = load(root)
    for index, candidate in enumerate(sets):
        for offer in candidate.offers:
            departure = datetime.fromisoformat(offer.segments[0].departure).replace(tzinfo=ZoneInfo(ROUTE_FACTS[index][1]))
            arrival = datetime.fromisoformat(offer.segments[-1].arrival).replace(tzinfo=ZoneInfo(ROUTE_FACTS[index][2]))
            assert (arrival.astimezone(ZoneInfo("UTC")) - departure.astimezone(ZoneInfo("UTC"))).total_seconds() / 60 == offer.duration_minutes
    assert any(o.segments[-1].arrival[:10] > o.segments[0].departure[:10] for o in sets[10].offers)


def test_case_with_one_dominating_option_is_rejected(source, tmp_path):
    root = tmp_path / "v2"
    build_counterfactuals(source, root)
    _, sets, cases = load(root)
    candidate = sets[0]
    case = cases[0].model_copy(deep=True)
    case.preferences = Preferences(cabin_class="economy")
    base = candidate.offers[0]
    offers = []
    for index in range(3):
        offer = base.model_copy(deep=True)
        offer.offer_id = f"synthetic_{index}"
        offer.total_amount = str(100 + index * 20)
        offer.duration_minutes = 100 + index * 20
        offer.connections = 0
        offer.segments[0].departure = f"2026-11-15T{10 + index:02}:00:00"
        offers.append(offer)
    candidate = candidate.model_copy(update={"offers": offers})
    with pytest.raises(ValueError, match="dominates"):
        validate_challenges([candidate], [case])


def test_synthetic_provenance_tampering_is_rejected(source, tmp_path):
    root = tmp_path / "v2"
    build_counterfactuals(source, root)
    plan, sets, cases = load(root)
    sets[0].offers[0].total_amount = "999"
    sets[0].content_hash = sets[0].calculate_hash()
    with pytest.raises(ValueError, match="recipe"):
        validate_design(root, plan, sets, cases)
    design = json.loads((root / "design.json").read_text())
    design["notice"] = "Invented provider quote"
    write_json(root / "design.json", design)
    with pytest.raises(ValueError, match="integrity"):
        validate_design(root, plan, sets, cases)


def test_prompt_revision_keeps_offers_and_requires_changed_labels_to_be_reconfirmed(source, tmp_path):
    from jev_dataset.synthetic import revise_prompts
    first = tmp_path / "v2"
    build_counterfactuals(source, first)
    plan, sets, cases = load(first)
    cases[0].optimal_offer_id = sets[0].offers[0].offer_id
    cases[0].human_label_notes = "Original human judgment"
    cases[1].preferences.requirements = (
        "I'll check one bag. Compare what I'll actually pay including the bag."
    )
    cases[1].traveler_wording = "Fly economy. " + cases[1].preferences.requirements
    cases[1].input_hash = cases[1].calculate_hash(sets[0].content_hash)
    cases[1].optimal_offer_id = sets[0].offers[1].offer_id
    cases[1].human_label_notes = "Prior bag judgment"
    write_json(first / "cases.json", {"schema_version": 1, "cases": [c.model_dump(mode="json") for c in cases]})
    original_bytes = (first / "cases.json").read_bytes()

    revised = tmp_path / "v3"
    report = revise_prompts(first, revised)
    new_plan, new_sets, new_cases = load(revised)

    assert new_sets == sets
    assert (first / "cases.json").read_bytes() == original_bytes
    assert new_cases[0].optimal_offer_id == cases[0].optimal_offer_id
    assert new_cases[1].optimal_offer_id is None
    assert report["labels_needing_reconfirmation"] == 1
    audit = json.loads((revised / "label_reconfirmation.json").read_text())["cases"]
    assert audit[0]["previous_optimal_offer_id"] == cases[1].optimal_offer_id
    assert audit[0]["previous_human_label_notes"] == "Prior bag judgment"
    assert all("compare" not in c.preferences.requirements.lower() for c in new_cases)
    validate(new_plan, new_sets, new_cases)
    validate_design(revised, new_plan, new_sets, new_cases)


def test_per_leg_case_revision_preserves_searches_and_freezes_explicit_answers(source, tmp_path):
    from jev_dataset.synthetic import add_leg_preferences
    previous = tmp_path / "v3"
    build_counterfactuals(source, previous)
    old_plan, old_sets, old_cases = load(previous)
    old_cases[0].optimal_offer_id = old_sets[0].offers[0].offer_id
    old_cases[0].human_label_notes = "Prior human judgment"
    write_json(previous / "cases.json", {"schema_version": 1, "cases": [c.model_dump(mode="json") for c in old_cases]})
    before = (previous / "cases.json").read_bytes()
    revised = tmp_path / "v4"
    report = add_leg_preferences(previous, revised)
    plan, sets, cases = load(revised)
    assert report["prefer_nonstop_true"] == 5
    assert report["prefer_nonstop_false"] == 25
    assert all(isinstance(case.leg.prefer_nonstop, bool) for case in cases)
    assert all(case.optimal_offer_id is None for case in cases)
    assert sets == old_sets
    assert all(search.leg.prefer_nonstop is None for search in plan.searches)
    assert all("prefer_nonstop" not in search.leg.model_dump() for search in plan.searches)
    assert (previous / "cases.json").read_bytes() == before
    audit = json.loads((revised / "label_reconfirmation.json").read_text())["cases"]
    assert audit[0]["previous_optimal_offer_id"] == old_cases[0].optimal_offer_id
    validate(plan, sets, cases, require_unlabeled=True)
    validate_design(revised, plan, sets, cases)
    cases[0].leg.prefer_nonstop = None
    with pytest.raises(ValueError, match="prefer_nonstop"):
        validate_design(revised, plan, sets, cases)


def test_nonstop_case_cannot_label_a_connecting_alternative(source, tmp_path):
    from jev_dataset.synthetic import add_leg_preferences
    previous = tmp_path / "v3"
    build_counterfactuals(source, previous)
    current = tmp_path / "v4"
    add_leg_preferences(previous, current)
    plan, sets, cases = load(current)
    case = next(case for case in cases if case.leg.prefer_nonstop is True)
    candidate = next(candidate for candidate in sets if candidate.id == case.candidate_set_id)
    case.optimal_offer_id = next(o.offer_id for o in candidate.offers if o.connections > 0)
    with pytest.raises(ValueError, match="connecting primary"):
        validate(plan, sets, cases)
