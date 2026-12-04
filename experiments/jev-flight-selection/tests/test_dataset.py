from __future__ import annotations

import asyncio
import copy
import json
from datetime import date
from decimal import Decimal

import httpx
import pytest

from jev_dataset.capture import Archive, DuffelCaptureClient, capture_all, capture_one, write_json
from jev_dataset.dataset import author_cases, candidate_set, eligible, manifest, review, validate
from jev_dataset.models import Preferences, Snapshot
from jev_dataset.offers import consistent, normalize, sample


def raw_offer(search, index=0, *, bags=2, connections=0, cabin=None):
    segments = []
    for j in range(connections + 1):
        origin = search.leg.origin if j == 0 else "XXX"
        destination = search.leg.destination if j == connections else "XXX"
        segments.append({
            "id": f"seg-secret-{index}-{j}", "origin": {"iata_code": origin}, "destination": {"iata_code": destination},
            "departing_at": f"{search.leg.departure_date}T{8 + index % 8 + j:02}:00:00",
            "arriving_at": f"{search.leg.departure_date}T{9 + index % 8 + j:02}:30:00", "duration": "PT1H30M",
            "marketing_carrier": {"iata_code": "AA", "name": "Air A", "logo_symbol_url": "not-needed"},
            "operating_carrier": {"iata_code": "AA" if index % 2 == 0 else "BA", "name": "Air A"},
            "passengers": [{"passenger_id": f"pas-secret-{p}", "cabin_class": cabin or search.cabin_class,
                            "baggages": [{"type": "checked", "quantity": bags}]} for p in range(search.travelers)],
        })
    return {
        "id": f"off_{index}", "offer_request_id": "orq_1", "live_mode": False,
        "total_amount": str(100 + index), "total_currency": "USD", "expires_at": "2000-01-01T00:00:00Z",
        "slices": [{"duration": f"PT{2 + connections}H", "segments": segments}],
        "conditions": {"refund_before_departure": {"allowed": index % 2 == 0}},
        "passengers": [{"id": "secret", "given_name": "PRIVATE"}], "client_key": "PRIVATE",
        "available_services": [{"id": f"srv-secret-{index}", "type": "baggage", "total_amount": "35.00", "total_currency": "USD",
                                "maximum_quantity": 2, "passenger_ids": ["pas-secret-0"], "segment_ids": [segments[0]["id"]],
                                "metadata": {"maximum_weight_kg": 23, "private": "PRIVATE"}}],
    }


class FakeProvider:
    def __init__(self, *, wrong_environment=False, bad_details=False, fail_search=False):
        self.calls = 0
        self.wrong_environment = wrong_environment
        self.bad_details = bad_details
        self.fail_search = fail_search
        self.offers = {}

    async def search(self, search):
        self.calls += 1
        if self.fail_search:
            raise httpx.ReadTimeout("PRIVATE")
        raw = [raw_offer(search, i, connections=i % 2) for i in range(4)]
        self.offers = {o["id"]: o for o in raw}
        return {"id": "orq_1", "live_mode": self.wrong_environment, "client_key": "PRIVATE", "offers": raw}

    async def details(self, offer_id):
        if self.bad_details and offer_id == "off_0":
            raise httpx.ReadTimeout("PRIVATE")
        value = copy.deepcopy(self.offers[offer_id])
        value["total_amount"] = str(Decimal(value["total_amount"]) + 1)
        return value


@pytest.fixture
def plan():
    return manifest("v1", date(2026, 10, 25))


@pytest.fixture
def complete(plan):
    sets = [candidate_set(asyncio.run(capture_one(FakeProvider(), search, "test"))) for search in plan.searches]
    return sets, author_cases(sets)


def test_manifest_dates_counts_and_no_dynamic_replay(plan):
    assert len(plan.searches) == 15
    assert plan.searches[0].leg.departure_date == date(2026, 11, 15)
    assert plan.searches[-1].leg.departure_date == date(2027, 5, 30)
    assert [s.travelers for s in plan.searches] == [1] * 9 + [2] * 4 + [3] * 2
    assert [s.cabin_class for s in plan.searches].count("premium_economy") == 3


def test_archive_removes_sensitive_fields_and_maps_ancillary_scope(plan):
    search = plan.searches[-1]
    archive = Archive()
    saved = archive.offer(raw_offer(search))
    encoded = json.dumps(saved)
    assert "PRIVATE" not in encoded and "secret" not in encoded and "client_key" not in encoded
    offer = normalize(saved, search, details_ok=True)
    assert offer.total_amount == "100" and offer.price_scope == "all_travelers" and offer.traveler_count == 3
    assert offer.bag_services[0].passenger_refs == [offer.segments[0].passengers[0].passenger_ref]
    assert offer.bag_services[0].segment_refs == [offer.segments[0].segment_ref]
    assert offer.bag_services[0].maximum_quantity == 2
    assert offer.bag_services[0].metadata == {"maximum_weight_kg": 23}


def test_unknown_bags_and_mixed_cabins_are_not_silently_eligible(plan):
    search = plan.searches[0]
    raw = raw_offer(search, connections=1)
    raw["slices"][0]["segments"][0]["passengers"][0].pop("baggages")
    raw["slices"][0]["segments"][1]["passengers"][0]["cabin_class"] = "business"
    offer = normalize(Archive().offer(raw), search, details_ok=True)
    assert offer.segments[0].passengers[0].checked_bags is None
    assert offer.segments[1].passengers[0].cabin_class == "business"
    assert not consistent(offer, search)
    assert not eligible(offer, Preferences(cabin_class="economy"), search)


def test_deterministic_sampling_preserves_extremes_and_fare_variants(plan):
    search = plan.searches[0]
    archive = Archive()
    offers = [normalize(archive.offer(raw_offer(search, i, bags=i % 3, connections=i % 2)), search, details_ok=False) for i in range(45)]
    offers[-1] = offers[-1].model_copy(update={"duration_minutes": 1})
    selection = sample(offers)
    assert selection == sample(list(reversed(offers)))
    assert len(selection) == 20
    assert offers[0] in selection and offers[-1] in selection
    variant = offers[0].model_copy(update={"offer_id": "different-fare", "conditions": {"refund_before_departure": {"allowed": True}}})
    assert len(sample([offers[0], variant])) == 2


def test_mixed_currency_and_duplicate_ids_are_rejected(plan):
    search = plan.searches[0]
    offer = normalize(Archive().offer(raw_offer(search)), search, details_ok=True)
    with pytest.raises(ValueError, match="currencies"):
        sample([offer, offer.model_copy(update={"offer_id": "other", "currency": "EUR"})])
    with pytest.raises(ValueError, match="Duplicate"):
        sample([offer, offer])


def test_capture_checks_environment_and_keeps_partial_detail_failure(plan):
    search = plan.searches[0]
    with pytest.raises(ValueError, match="live_mode"):
        asyncio.run(capture_one(FakeProvider(wrong_environment=True), search, "test"))
    with pytest.raises(ValueError, match="live_mode"):
        asyncio.run(capture_one(FakeProvider(), search, "live"))
    snapshot = asyncio.run(capture_one(FakeProvider(bad_details=True), search, "test"))
    assert snapshot.detail_errors == {"off_0": "Duffel request timed out"}
    offers = candidate_set(snapshot).offers
    assert offers[0].details_status == "error" and offers[0].price_before_details is None
    assert offers[1].details_status == "ok" and offers[1].total_amount == "102" and offers[1].price_before_details == "101"


def test_resume_does_not_call_provider_for_frozen_success(plan, tmp_path):
    provider = FakeProvider()
    one = plan.model_copy(update={"searches": plan.searches[:1]})
    assert asyncio.run(capture_all(provider, one, tmp_path)) == {}
    path = tmp_path / "snapshots" / "search-01.json"
    before = path.read_bytes()
    assert asyncio.run(capture_all(provider, one, tmp_path)) == {}
    assert provider.calls == 1 and path.read_bytes() == before


def test_partial_search_failure_preserves_earlier_success(plan, tmp_path):
    one = plan.model_copy(update={"searches": plan.searches[:1]})
    asyncio.run(capture_all(FakeProvider(), one, tmp_path))
    two = plan.model_copy(update={"searches": plan.searches[:2]})
    failed = asyncio.run(capture_all(FakeProvider(fail_search=True), two, tmp_path))
    assert list(failed) == ["search-02"]
    assert (tmp_path / "snapshots" / "search-01.json").exists()
    assert "PRIVATE" not in (tmp_path / "capture_errors" / "search-02.json").read_text()


def test_full_dataset_is_unlabeled_feasible_and_replays_expired_offers(plan, complete):
    sets, cases = complete
    report = validate(plan, sets, cases, require_unlabeled=True)
    assert report["cases"] == 30 and report["labels"] == 0
    assert all(count >= 8 for count in report["coverage"].values())
    assert all(c.optimal_offer_id is None for c in cases)
    assert "UNLABELED" in review(sets, cases)
    assert "passenger_001" in review(sets, cases)


def test_hash_and_label_validation(plan, complete):
    sets, cases = complete
    cases[0].optimal_offer_id = sets[0].offers[0].offer_id
    cases[0].human_label_notes = "Human rationale"
    validate(plan, sets, cases)
    with pytest.raises(ValueError, match="null"):
        validate(plan, sets, cases, require_unlabeled=True)
    cases[0].optimal_offer_id = "off-outside-this-set"
    with pytest.raises(ValueError, match="outside"):
        validate(plan, sets, cases)
    cases[0].optimal_offer_id = None
    cases[0].preferences.requirements = "Changed input"
    with pytest.raises(ValueError, match="hash"):
        validate(plan, sets, cases)


def test_candidate_tampering_and_infeasible_requirements_fail(plan, complete):
    sets, cases = complete
    sets[0].offers[0].total_amount = "999"
    with pytest.raises(ValueError, match="hash"):
        validate(plan, sets, cases)
    sets[0].content_hash = sets[0].calculate_hash()
    for case in cases:
        if case.candidate_set_id == sets[0].id:
            case.preferences.required_airline_iata_codes = ["ZZ"]
            case.input_hash = case.calculate_hash(sets[0].content_hash)
    with pytest.raises(ValueError, match="feasible"):
        validate(plan, sets, cases)


def test_one_offer_is_flagged_for_replacement(plan):
    search = plan.searches[0]
    raw = raw_offer(search)
    archive = Archive()
    snapshot = Snapshot(search=search, captured_at="2026-10-25T00:00:00Z", offer_request_id="orq_1",
                        response={"live_mode": False, "offers": [archive.offer(raw)]}, details={}, detail_errors={}, selected_offer_ids=[raw["id"]])
    with pytest.raises(ValueError):
        candidate_set(snapshot)


def test_http_capture_uses_broad_search_and_requested_detail_services(plan):
    seen = []

    async def run():
        def respond(request):
            seen.append(request)
            return httpx.Response(200, json={"data": {"id": "orq_1", "live_mode": False, "offers": []}})
        provider = DuffelCaptureClient("fake-test-key")
        await provider.aclose()
        provider.client = httpx.AsyncClient(base_url="https://api.duffel.com", transport=httpx.MockTransport(respond))
        try:
            await provider.search(plan.searches[0])
            await provider.details("off_1")
        finally:
            await provider.aclose()
    asyncio.run(run())
    body = json.loads(seen[0].content)["data"]
    assert body["max_connections"] == 2 and body["cabin_class"] == "economy"
    assert set(body["slices"][0]) == {"origin", "destination", "departure_date"}
    assert seen[1].url.params["return_available_services"] == "true"


def test_cli_build_validate_and_review_are_offline_and_preserve_labels(plan, tmp_path, monkeypatch):
    from jev_dataset.cli import main
    write_json(tmp_path / "manifest.json", plan.model_dump(mode="json"))
    for search in plan.searches:
        snapshot = asyncio.run(capture_one(FakeProvider(), search, "test"))
        write_json(tmp_path / "snapshots" / f"{search.id}.json", snapshot.model_dump(mode="json"))

    def no_network(*args, **kwargs):
        raise AssertionError("Offline operation attempted provider access")

    monkeypatch.setattr(httpx.AsyncClient, "send", no_network)
    monkeypatch.delenv("DUFFEL_TEST_API_KEY", raising=False)
    monkeypatch.delenv("DUFFEL_LIVE_API_KEY", raising=False)
    for command in ("build", "validate", "review"):
        monkeypatch.setattr("sys.argv", ["dataset.py", "--dataset", str(tmp_path), command])
        main()
    path = tmp_path / "cases.json"
    payload = json.loads(path.read_text())
    payload["cases"][0]["optimal_offer_id"] = "off_0"
    write_json(path, payload)
    before = path.read_bytes()
    monkeypatch.setattr("sys.argv", ["dataset.py", "--dataset", str(tmp_path), "build"])
    with pytest.raises(SystemExit) as exc:
        main()
    assert exc.value.code == 1
    assert before == path.read_bytes()
    assert (tmp_path / "REVIEW.md").exists()


def test_cli_requires_selected_environment_key_without_fallback(plan, tmp_path, monkeypatch):
    from jev_dataset.cli import main
    import dotenv
    write_json(tmp_path / "manifest.json", plan.model_copy(update={"environment": "live"}).model_dump(mode="json"))
    monkeypatch.setattr(dotenv, "load_dotenv", lambda *args, **kwargs: None)
    monkeypatch.setenv("DUFFEL_TEST_API_KEY", "fake-test")
    monkeypatch.delenv("DUFFEL_LIVE_API_KEY", raising=False)
    monkeypatch.setattr("sys.argv", ["dataset.py", "--dataset", str(tmp_path), "capture"])
    with pytest.raises(SystemExit) as exc:
        main()
    assert exc.value.code == 1
    assert not (tmp_path / "snapshots").exists()
