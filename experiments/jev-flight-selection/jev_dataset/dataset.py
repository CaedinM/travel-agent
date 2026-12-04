"""Offline manifest generation, case authoring, validation, and manual review."""
from __future__ import annotations

import json
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

from .models import CandidateSet, Case, Leg, Manifest, Offer, Preferences, Search, Snapshot
from .offers import consistent, normalize

ROUTES = [
    ("SFO", "LAX", "economy"), ("JFK", "LAX", "economy"), ("BOS", "MIA", "economy"),
    ("LHR", "CDG", "economy"), ("CDG", "FCO", "economy"), ("AMS", "BCN", "economy"),
    ("NRT", "ICN", "economy"), ("SYD", "MEL", "economy"), ("ORD", "DEN", "economy"),
    ("LHR", "JFK", "premium_economy"), ("SFO", "NRT", "premium_economy"), ("JFK", "CDG", "premium_economy"),
    ("JFK", "LHR", "business"), ("LAX", "SYD", "business"), ("LHR", "DXB", "first"),
]


def manifest(version: str, today: date, environment: str = "test") -> Manifest:
    counts = [1] * 9 + [2] * 4 + [3] * 2
    return Manifest(dataset_version=version, created_on=today, environment=environment, searches=[
        Search(id=f"search-{i + 1:02}", leg=Leg(origin=origin, destination=destination,
               departure_date=today + timedelta(days=21 + 14 * i)), travelers=counts[i], cabin_class=cabin)
        for i, (origin, destination, cabin) in enumerate(ROUTES)
    ])


def candidate_set(snapshot: Snapshot) -> CandidateSet:
    if snapshot.response.get("live_mode") is not (snapshot.environment == "live"):
        raise ValueError("Snapshot environment mismatch")
    source = {o["id"]: o for o in snapshot.response["offers"]}
    if len(source) != len(snapshot.response["offers"]):
        raise ValueError("Snapshot contains duplicate offer IDs")
    if len(set(snapshot.selected_offer_ids)) != len(snapshot.selected_offer_ids):
        raise ValueError("Snapshot repeats selected offer IDs")
    offers = []
    for offer_id in snapshot.selected_offer_ids:
        original = source[offer_id]
        details = snapshot.details.get(offer_id)
        if details is not None and details.get("id") != offer_id:
            raise ValueError("Snapshot detail ID mismatch")
        offers.append(normalize(
            details if details is not None else original, snapshot.search, details_ok=details is not None,
            previous_price=str(original["total_amount"]) if details is not None else None,
        ))
    value = CandidateSet(id=snapshot.search.id, environment=snapshot.environment, search=snapshot.search, captured_at=snapshot.captured_at,
                         offers=offers, content_hash="")
    value.content_hash = value.calculate_hash()
    return value


def airlines(offer: Offer) -> set[str]:
    return {s.operating_airline for s in offer.segments if s.operating_airline}


def eligible(offer: Offer, preferences: Preferences, search: Search) -> bool:
    """Check hard constraints against frozen facts, ignoring historical expiry."""
    if search.leg.prefer_nonstop is True and offer.connections > 0:
        return False
    if not consistent(offer, search):
        return False
    if preferences.cabin_class and any(p.cabin_class != preferences.cabin_class for s in offer.segments for p in s.passengers):
        return False
    if preferences.max_connections is not None and offer.connections > preferences.max_connections:
        return False
    codes = airlines(offer)
    if preferences.required_airline_iata_codes:
        if any(s.operating_airline is None for s in offer.segments) or not codes.issubset(preferences.required_airline_iata_codes):
            return False
    if codes.intersection(preferences.excluded_airline_iata_codes):
        return False
    departure = offer.segments[0].departure[11:16]
    arrival = offer.segments[-1].arrival[11:16]
    for actual, lower, upper in (
        (departure, preferences.departure_time_from, preferences.departure_time_to),
        (arrival, preferences.arrival_time_from, preferences.arrival_time_to),
    ):
        if lower and actual < lower or upper and actual > upper:
            return False
    if preferences.require_included_checked_bags:
        if any(p.checked_bags is None or p.checked_bags < preferences.checked_bags_per_traveler for s in offer.segments for p in s.passengers):
            return False
    return True


def _case(search_set: CandidateSet, index: int, specificity: str) -> Case:
    search = search_set.search
    candidates = [o for o in search_set.offers if consistent(o, search) and airlines(o)]
    if not candidates:
        raise ValueError(f"{search.id}: no offer has complete matching route, cabin, passenger, and airline facts")
    # A witness establishes feasibility only. It is never an optimal-offer label.
    nonstop = [o for o in candidates if o.connections == 0]
    witness_pool = nonstop if index % 2 == 0 and nonstop else candidates
    witness = witness_pool[index % len(witness_pool)]
    cabin = search.cabin_class.replace("_", " ")
    preferences = Preferences(cabin_class=search.cabin_class)
    tags = ["cabin", specificity]
    if specificity == "sparse":
        priorities = [
            "Keep the total fare as low as possible.", "Favor a practical departure time and a short trip.",
            "Balance price with journey duration; avoid a long detour for a tiny saving.",
            "Prefer the shortest total journey unless the fare difference is substantial.",
            "Prefer a daytime flight, with price as the tie-breaker.",
        ]
        preferences.requirements = priorities[index % len(priorities)]
        wording = f"Fly {cabin}. {preferences.requirements}"
    else:
        tags += ["airlines", "baggage", "connections"]
        codes = sorted(airlines(witness))
        names = {s.operating_airline: s.operating_airline_name for s in witness.segments}
        airline_text = ", ".join(f"{names.get(code) or code} ({code})" for code in codes)
        preferences.preferred_airline_iata_codes = codes
        preferences.max_connections = witness.connections if index % 2 == 0 else 2
        connection_text = "Nonstop only" if preferences.max_connections == 0 else f"Up to {preferences.max_connections} connection(s) are acceptable"
        bags = index % 3
        preferences.checked_bags_per_traveler = bags
        bag_text = f"I need {bags} checked bag(s) per traveler" if bags else "I will not check any bags"
        preferences.requirements = (
            "Compare the total fare for everyone. Account for requested bag charges where known; "
            "do not assume missing bag information means bags are included. "
            + ("Prioritize the lowest total cost; airline preference is only a tie-breaker."
               if index % 2 == 0 else f"I would pay up to {search_set.offers[0].currency} 75 more per traveler to shorten the trip by at least two hours; otherwise prioritize cost.")
        )
        wording = f"Fly {cabin}. {connection_text}. Prefer operating airline(s) {airline_text}. {bag_text}. {preferences.requirements}"
        if specificity == "detailed":
            tags += ["timing"]
            preferences.departure_time_from = witness.segments[0].departure[11:13] + ":00"
            preferences.arrival_time_to = witness.segments[-1].arrival[11:13] + ":59"
            preferences.requirements += " The arrival cutoff applies to the local arrival date shown in the itinerary."
            if index % 2 == 0:
                preferences.required_airline_iata_codes = codes
                preferences.preferred_airline_iata_codes = []
                wording = wording.replace("Prefer operating airline(s)", "Only use operating airline(s)")
            else:
                other = sorted(set().union(*(airlines(o) for o in candidates)) - airlines(witness))
                if other:
                    preferences.excluded_airline_iata_codes = [other[0]]
                    wording += f" Exclude operating airline {other[0]}."
            counts = [p.checked_bags for s in witness.segments for p in s.passengers]
            if counts and all(n is not None and n >= 1 for n in counts) and index % 2 == 0:
                preferences.checked_bags_per_traveler = min(2, min(counts))
                preferences.require_included_checked_bags = True
                wording = wording.replace(bag_text, f"I require {preferences.checked_bags_per_traveler} checked bag(s) included per traveler")
            wording += f" Depart no earlier than {preferences.departure_time_from}; arrive by {preferences.arrival_time_to} local time on the listed arrival date."
    preferences.summary = f"{cabin}; " + ("see normalized requirements" if specificity == "sparse" else f"maximum {preferences.max_connections} connection(s); {preferences.checked_bags_per_traveler} checked bag(s) per traveler")
    preferences = Preferences.model_validate(preferences.model_dump())
    case = Case(
        id=f"{search.id}-{specificity}", leg=search.leg, travelers=search.travelers,
        candidate_set_id=search_set.id, traveler_wording=wording, preferences=preferences,
        specificity=specificity, coverage_tags=tags, input_hash="",
    )
    if not any(eligible(o, preferences, search) for o in search_set.offers):
        raise ValueError(f"{case.id}: authored requirements have no feasible offer; replace the search")
    case.input_hash = case.calculate_hash(search_set.content_hash)
    return case


def author_cases(candidate_sets: list[CandidateSet]) -> list[Case]:
    cases = []
    for index, search_set in enumerate(candidate_sets):
        levels = ("sparse", "moderate") if index < 5 else (("sparse", "detailed") if index < 10 else ("moderate", "detailed"))
        cases.extend(_case(search_set, index, level) for level in levels)
    return cases


def load(root: Path) -> tuple[Manifest, list[CandidateSet], list[Case]]:
    plan = Manifest.model_validate_json((root / "manifest.json").read_text())
    sets = [CandidateSet.model_validate_json((root / "candidates" / f"{s.id}.json").read_text()) for s in plan.searches]
    raw_cases = json.loads((root / "cases.json").read_text())
    if raw_cases.get("schema_version") != 1:
        raise ValueError("Unsupported case schema version")
    return plan, sets, [Case.model_validate(c) for c in raw_cases["cases"]]


def validate(plan: Manifest, candidate_sets: list[CandidateSet], cases: list[Case], *, require_unlabeled: bool = False) -> dict:
    searches = {s.id: s for s in plan.searches}
    sets = {s.id: s for s in candidate_sets}
    if len(searches) != 15 or len(plan.searches) != 15 or len(sets) != 15 or len(candidate_sets) != 15 or len(cases) != 30:
        raise ValueError("Expected 15 unique searches/candidate sets and 30 cases")
    if sets.keys() != searches.keys():
        raise ValueError("Candidate sets do not match manifest")
    for candidate in candidate_sets:
        if candidate.search != searches[candidate.id] or candidate.environment != plan.environment or candidate.content_hash != candidate.calculate_hash():
            raise ValueError(f"Candidate search/hash mismatch: {candidate.id}")
        if len({o.offer_id for o in candidate.offers}) != len(candidate.offers):
            raise ValueError(f"Duplicate offers: {candidate.id}")
        if len({o.currency for o in candidate.offers}) != 1:
            raise ValueError(f"Mixed currencies: {candidate.id}")
        if any(o.traveler_count != candidate.search.travelers for o in candidate.offers):
            raise ValueError(f"Traveler count mismatch: {candidate.id}")
    if len({c.id for c in cases}) != len(cases):
        raise ValueError("Duplicate case IDs")
    if Counter(c.specificity for c in cases) != {"sparse": 10, "moderate": 10, "detailed": 10}:
        raise ValueError("Expected ten cases at each specificity")
    if Counter(c.candidate_set_id for c in cases) != {key: 2 for key in sets}:
        raise ValueError("Expected two variants per candidate set")
    for case in cases:
        candidate = sets[case.candidate_set_id]
        if case.leg.model_dump(exclude={"prefer_nonstop"}) != candidate.search.leg.model_dump(exclude={"prefer_nonstop"}) or case.travelers != candidate.search.travelers:
            raise ValueError(f"Case does not match search: {case.id}")
        if case.input_hash != case.calculate_hash(candidate.content_hash):
            raise ValueError(f"Case input hash mismatch: {case.id}")
        if case.optimal_offer_id is not None and case.optimal_offer_id not in {o.offer_id for o in candidate.offers}:
            raise ValueError(f"Label references an offer outside the candidate set: {case.id}")
        if case.optimal_offer_id is not None and case.leg.prefer_nonstop is True:
            labeled = next(o for o in candidate.offers if o.offer_id == case.optimal_offer_id)
            if labeled.connections > 0:
                raise ValueError(f"Nonstop case cannot label a connecting primary offer: {case.id}")
        if require_unlabeled and case.optimal_offer_id is not None:
            raise ValueError(f"Expected null optimal_offer_id: {case.id}")
        if not any(eligible(o, case.preferences, candidate.search.model_copy(update={"leg": case.leg})) for o in candidate.offers):
            raise ValueError(f"No demonstrably feasible offer: {case.id}")
    coverage = {
        "baggage": sum("baggage" in c.coverage_tags and (c.preferences.checked_bags_per_traveler > 0 or "not check" in c.traveler_wording) for c in cases),
        "airlines": sum(bool(c.preferences.preferred_airline_iata_codes or c.preferences.required_airline_iata_codes or c.preferences.excluded_airline_iata_codes) for c in cases),
        "connections": sum(c.leg.prefer_nonstop is not None or c.preferences.max_connections is not None for c in cases),
    }
    if any(count < 8 for count in coverage.values()):
        raise ValueError(f"Insufficient coverage: {coverage}")
    return {"candidate_sets": len(sets), "cases": len(cases), "coverage": coverage, "labels": sum(c.optimal_offer_id is not None for c in cases)}


def review(candidate_sets: list[CandidateSet], cases: list[Case]) -> str:
    sets = {s.id: s for s in candidate_sets}
    lines = ["# Frozen flight-selection dataset — manual review", "", "Edit `optimal_offer_id` and `human_label_notes` in cases.json. No optimum has been suggested. Prices are historical totals for all travelers; expired offers remain valid evaluation inputs.", "", "Operating-airline constraints apply to every segment. Bag service applicability and unknowns are explicit. Equal total information must be supplied to every future model, with each candidate appearing only once."]
    for case in cases:
        candidate = sets[case.candidate_set_id]
        lines += ["", f"## {case.id}: {case.leg.origin} → {case.leg.destination}, {case.leg.departure_date}", "", f"Travelers: {case.travelers}. Environment: {candidate.environment}. Captured: {candidate.captured_at}. Candidate hash: `{candidate.content_hash}`.", "", f"Traveler: {case.traveler_wording}", f"Connection preference: {'nonstop only' if case.leg.prefer_nonstop is True else ('connections allowed' if case.leg.prefer_nonstop is False else 'not specified in this historical case')}.", "", "Translated preferences:", "", "```json", json.dumps(case.preferences.model_dump(mode="json"), indent=2), "```", "", f"Optimal offer: {case.optimal_offer_id or 'UNLABELED'}", f"Label notes: {case.human_label_notes or 'No rationale provided.'}", ""]
        for number, offer in enumerate(candidate.offers, 1):
            lines += [f"### {number}. `{offer.offer_id}`", "", f"{offer.currency} {offer.total_amount} total for {offer.traveler_count} traveler(s); {offer.connections} connection(s); duration {offer.duration_minutes if offer.duration_minutes is not None else 'unknown'} minutes.", f"Details: {offer.details_status}; pre-detail fare: {offer.price_before_details or 'unknown'}; expiry: {offer.expires_at or 'unknown'}.", ""]
            for segment in offer.segments:
                lines += [f"- {segment.segment_ref}: {segment.origin} → {segment.destination}; {segment.departure} → {segment.arrival}; marketing {segment.marketing_airline or 'unknown'} ({segment.marketing_airline_name or 'unknown'}), operating {segment.operating_airline or 'unknown'} ({segment.operating_airline_name or 'unknown'}); segment duration {segment.duration or 'unknown'}."]
                for passenger in segment.passengers:
                    lines += [f"  - {passenger.passenger_ref}: cabin {passenger.cabin_class or 'unknown'} ({passenger.cabin_name or 'unknown'}); checked bags {passenger.checked_bags if passenger.checked_bags is not None else 'unknown'}; fare basis {passenger.fare_basis_code or 'unknown'}."]
            lines += ["", "Paid checked-bag services: " + ("not supplied/unknown" if not offer.bag_services else "" )]
            for service in offer.bag_services:
                lines += [f"- {service.service_ref}: {service.currency or 'unknown'} {service.total_amount or 'unknown'}; passengers {', '.join(service.passenger_refs) or 'unknown'}; segments {', '.join(service.segment_refs) or 'unknown'}; maximum quantity {service.maximum_quantity if service.maximum_quantity is not None else 'unknown'}; limits {json.dumps(service.metadata, sort_keys=True)}."]
            lines += ["", f"Fare conditions: {json.dumps(offer.conditions, sort_keys=True) if offer.conditions is not None else 'unknown'}", ""]
    return "\n".join(lines) + "\n"
