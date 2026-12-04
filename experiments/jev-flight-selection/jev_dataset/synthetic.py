"""V2 controlled counterfactuals for eliciting human flight-selection judgments.

These are illustrative test offers, not provider quotes. V1 captures and labels are
never edited. No recipe computes an optimal-offer label.
"""
from __future__ import annotations

from datetime import datetime, timedelta
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from zoneinfo import ZoneInfo

from .dataset import airlines, eligible, load, validate
from .models import BagService, CandidateSet, Case, Manifest, Offer, PassengerFacts, Preferences, Segment, digest
from .offers import consistent
from .storage import write_json

# Illustrative nonstop durations and airlines, not assertions of service availability.
ROUTE_FACTS = [
    (90, "America/Los_Angeles", "America/Los_Angeles", "LAS", "America/Los_Angeles", "AS", "Alaska Airlines", "UA", "United Airlines"),
    (360, "America/New_York", "America/Los_Angeles", "ORD", "America/Chicago", "AA", "American Airlines", "DL", "Delta Air Lines"),
    (210, "America/New_York", "America/New_York", "ATL", "America/New_York", "AA", "American Airlines", "DL", "Delta Air Lines"),
    (80, "Europe/London", "Europe/Paris", "AMS", "Europe/Amsterdam", "BA", "British Airways", "AF", "Air France"),
    (130, "Europe/Paris", "Europe/Rome", "ZRH", "Europe/Zurich", "AF", "Air France", "AZ", "ITA Airways"),
    (140, "Europe/Amsterdam", "Europe/Madrid", "FRA", "Europe/Berlin", "KL", "KLM", "VY", "Vueling"),
    (165, "Asia/Tokyo", "Asia/Seoul", "KIX", "Asia/Tokyo", "KE", "Korean Air", "7C", "Jeju Air"),
    (95, "Australia/Sydney", "Australia/Melbourne", "ADL", "Australia/Adelaide", "QF", "Qantas", "VA", "Virgin Australia"),
    (160, "America/Chicago", "America/Denver", "DFW", "America/Chicago", "UA", "United Airlines", "AA", "American Airlines"),
    (480, "Europe/London", "America/New_York", "DUB", "Europe/Dublin", "BA", "British Airways", "VS", "Virgin Atlantic"),
    (660, "America/Los_Angeles", "Asia/Tokyo", "SEA", "America/Los_Angeles", "NH", "ANA", "UA", "United Airlines"),
    (440, "America/New_York", "Europe/Paris", "LHR", "Europe/London", "AF", "Air France", "DL", "Delta Air Lines"),
    (430, "America/New_York", "Europe/London", "DUB", "Europe/Dublin", "BA", "British Airways", "AA", "American Airlines"),
    (900, "America/Los_Angeles", "Australia/Sydney", "BNE", "Australia/Brisbane", "QF", "Qantas", "AA", "American Airlines"),
    (430, "Europe/London", "Asia/Dubai", "DOH", "Asia/Qatar", "EK", "Emirates", "BA", "British Airways"),
]


def money(value: Decimal) -> str:
    return str(value.quantize(Decimal(".01"), rounding=ROUND_HALF_UP))


def _local(value: datetime) -> str:
    return value.replace(tzinfo=None).isoformat(timespec="seconds")


def scenario_set(source: CandidateSet, anchor: Offer, index: int) -> CandidateSet:
    duration, origin_zone, destination_zone, hub, hub_zone, preferred, preferred_name, other, other_name = ROUTE_FACTS[index]
    search = source.search
    n = search.travelers
    base = max(Decimal("60"), Decimal(anchor.total_amount) / n)
    step = max(Decimal("20"), base * Decimal(".08"))
    bag_fee = min(Decimal("100"), max(Decimal("30"), step * Decimal(".85")))
    minimum_bags = {"economy": 0, "premium_economy": 1, "business": 1, "first": 2}[search.cabin_class]
    # Each row exchanges cost for at least one real benefit. No row is an answer key.
    variants = [
        ("A", Decimal("0"), other, other_name, "06:10", minimum_bags, 0, 0),
        ("B", Decimal("1"), preferred, preferred_name, "09:30", minimum_bags, 0, 10),
        ("C", Decimal(".8"), other, other_name, "10:00", min(3, minimum_bags + 1), 0, 20),
        ("D", Decimal("1.8"), preferred, preferred_name, "08:30", min(3, minimum_bags + 2), 0, 0),
        ("E", Decimal("-.6"), other, other_name, "11:00", min(3, minimum_bags + 1), 1, 180),
        ("F", Decimal(".4"), other, other_name, "17:00", minimum_bags, 0, 5),
    ]
    offers = []
    for letter, multiplier, airline, name, departure_time, bags, connections, extra in variants:
        offer_id = f"synthetic_{search.id}_{letter}"
        departure = datetime.fromisoformat(f"{search.leg.departure_date}T{departure_time}:00").replace(tzinfo=ZoneInfo(origin_zone))
        total_duration = duration + extra
        if connections:
            first_duration = duration // 2
            second_duration = total_duration - first_duration - 90
            first_arrival = (departure.astimezone(ZoneInfo("UTC")) + timedelta(minutes=first_duration)).astimezone(ZoneInfo(hub_zone))
            second_departure = first_arrival + timedelta(minutes=90)
            final_arrival = (second_departure.astimezone(ZoneInfo("UTC")) + timedelta(minutes=second_duration)).astimezone(ZoneInfo(destination_zone))
            route = [(search.leg.origin, hub, departure, first_arrival, first_duration),
                     (hub, search.leg.destination, second_departure, final_arrival, second_duration)]
        else:
            final_arrival = (departure.astimezone(ZoneInfo("UTC")) + timedelta(minutes=total_duration)).astimezone(ZoneInfo(destination_zone))
            route = [(search.leg.origin, search.leg.destination, departure, final_arrival, total_duration)]
        segments = []
        for j, (origin, destination, start, end, elapsed) in enumerate(route, 1):
            segments.append(Segment(
                segment_ref=f"{letter}_segment_{j}", origin=origin, destination=destination,
                departure=_local(start), arrival=_local(end), duration=f"PT{elapsed}M",
                marketing_airline=airline, marketing_airline_name=name,
                operating_airline=airline, operating_airline_name=name,
                passengers=[PassengerFacts(passenger_ref=f"passenger_{p + 1:03}", cabin_class=search.cabin_class,
                                           cabin_name=search.cabin_class.replace("_", " "), checked_bags=bags,
                                           fare_basis_code=None) for p in range(n)],
            ))
        # One bag service per passenger, covering the complete itinerary exactly once.
        services = [BagService(
            service_ref=f"{letter}_bag_passenger_{p + 1:03}", total_amount=money(bag_fee), currency=anchor.currency,
            passenger_refs=[f"passenger_{p + 1:03}"], segment_refs=[s.segment_ref for s in segments],
            maximum_quantity=2, metadata={"type": "checked", "maximum_weight_kg": 23},
        ) for p in range(n)]
        offers.append(Offer(
            offer_id=offer_id, offer_request_id=None, total_amount=money((base + multiplier * step) * n),
            currency=anchor.currency, traveler_count=n, expires_at=None, duration_minutes=total_duration,
            connections=connections, segments=segments, bag_services=services,
            conditions={"refund_before_departure": {"allowed": False}, "change_before_departure": {"allowed": False}},
            details_status="ok", price_before_details=None,
        ))
    # Fixed, non-price order; future models see exactly this same ordering.
    offers.sort(key=lambda offer: digest({"set": source.id, "offer": offer.offer_id}))
    result = CandidateSet(id=source.id, environment=source.environment, search=search,
                          captured_at=source.captured_at, offers=offers, content_hash="")
    result.content_hash = result.calculate_hash()
    return result


PROFILES = [
    ("airline_value", "airlines", 0,
     "I prefer {airline} because I collect their miles, but I don't want to pay a lot extra just for the airline. A reasonable departure time matters too."),
    ("bags_and_schedule", "baggage", 1,
     "I'll check one bag. I'd rather avoid a very early start if the extra cost is modest. I don't mind which airline."),
    ("connection_saving", "connections", 0,
     "A connection is fine if the savings are worthwhile, but I'd rather avoid a long travel day."),
    ("loyalty_and_two_bags", "baggage", 2,
     "I'll check two bags and prefer {airline}. I'm willing to pay a modest premium to fly with them."),
    ("workday_vs_cost", "timing", 0,
     "I'd rather finish most of my working day before heading to the airport. I can leave earlier to save a worthwhile amount, and I'd prefer a short journey."),
    ("nonstop_value", "connections", 1,
     "Nonstop only. I'll check one bag and prefer {airline}, but loyalty shouldn't outweigh a much better overall deal. I'd rather avoid a very early start."),
]


def synthetic_cases(sets: list[CandidateSet]) -> list[Case]:
    cases = []
    for index, candidate in enumerate(sets):
        levels = ("sparse", "moderate") if index < 5 else (("sparse", "detailed") if index < 10 else ("moderate", "detailed"))
        for variant, level in enumerate(levels):
            profile_index = (index * 2 + variant) % len(PROFILES)
            name, dimension, bags, template = PROFILES[profile_index]
            preferred, airline_name = ROUTE_FACTS[index][5:7]
            preferences = Preferences(cabin_class=candidate.search.cabin_class, checked_bags_per_traveler=bags)
            text = template.format(airline=airline_name)
            if profile_index in {0, 3, 5}:
                preferences.preferred_airline_iata_codes = [preferred]
            if profile_index == 5:
                preferences.max_connections = 0
            elif profile_index == 2:
                preferences.max_connections = 1
            cabin = candidate.search.cabin_class.replace("_", " ")
            if level == "sparse":
                text = {
                    0: f"Prefer {airline_name}, but keep the fare reasonable and don't make me leave too early.",
                    1: "One checked bag; keep the final cost sensible and avoid a very early start if possible.",
                    2: "Connections are okay for a worthwhile saving, but don't make the trip much longer for a small discount.",
                    3: f"Two checked bags, preferably {airline_name}, but I still want good overall value.",
                    4: "I'd like to work most of the day before flying, unless leaving earlier saves enough to be worth it.",
                    5: f"Nonstop, one checked bag, preferably {airline_name}; sensible overall price and departure time.",
                }[profile_index]
            elif level == "detailed":
                text += " I am paying for this trip myself, so I want the extra spending to make a noticeable difference to the journey."
            preferences.requirements = text
            preferences.summary = f"{cabin}; {bags} checked bag(s) per traveler; weigh {name.replace('_', ' ')}"
            tags = ["synthetic_counterfactual", "judgment", dimension, name, level]
            if bags:
                tags.append("baggage")
            if preferences.preferred_airline_iata_codes:
                tags.append("airlines")
            case = Case(id=f"{candidate.id}-{name}", leg=candidate.search.leg, travelers=candidate.search.travelers,
                        candidate_set_id=candidate.id, traveler_wording=f"Fly {cabin}. {text}", preferences=preferences,
                        specificity=level, coverage_tags=list(dict.fromkeys(tags)), input_hash="")
            case.input_hash = case.calculate_hash(candidate.content_hash)
            cases.append(case)
    return cases


def build_counterfactuals(source_root: Path, destination: Path) -> dict:
    if destination.exists() and any(destination.iterdir()):
        raise ValueError("Counterfactual destination must be empty; existing captures and labels are preserved")
    original, source_sets, _ = load(source_root)
    plan = original.model_copy(update={"dataset_version": destination.name})
    design = {
        "schema_version": 1, "kind": "synthetic_counterfactual", "recipe": "controlled-tradeoffs-v2",
        "source_dataset": original.dataset_version,
        "notice": "Illustrative offers derived from captured route, date, passenger count, cabin, and price anchors. Airline, schedule, itinerary, baggage, ancillary prices, fare conditions, and fares are synthetic. These are not Duffel quotes. No optimal labels are generated or inherited.",
        "labeling_goal": "Elicit human tradeoff judgments; model disagreement is a review candidate, not automatically an objective error. Multiple independent raters are needed to estimate average-person agreement.",
        "challenge_dimensions": ["airline loyalty versus fare", "bag-inclusive total versus base fare", "connection savings versus journey time", "working-day convenience versus price"],
        "anchors": [],
    }
    sets = []
    for index, source in enumerate(source_sets):
        available = [o for o in source.offers if consistent(o, source.search)]
        if not available:
            raise ValueError(f"No complete source anchor: {source.id}")
        anchor = min(available, key=lambda o: (Decimal(o.total_amount), o.offer_id))
        sets.append(scenario_set(source, anchor, index))
        design["anchors"].append({"candidate_set_id": source.id, "source_candidate_hash": source.content_hash,
                                  "source_captured_at": source.captured_at, "offer": anchor.model_dump(mode="json")})
    cases = synthetic_cases(sets)
    report = validate(plan, sets, cases, require_unlabeled=True)
    validate_challenges(sets, cases)
    design["content_hash"] = digest(design)
    write_json(destination / "manifest.json", plan.model_dump(mode="json"))
    write_json(destination / "design.json", design)
    for candidate in sets:
        write_json(destination / "candidates" / f"{candidate.id}.json", candidate.model_dump(mode="json"))
    write_json(destination / "cases.json", {"schema_version": 1, "cases": [c.model_dump(mode="json") for c in cases]})
    return report


def bag_inclusive_cost(offer: Offer, count: int) -> Decimal:
    """Exact cost for these controlled fixtures, not a general ancillary optimizer."""
    total = Decimal(offer.total_amount)
    segment_refs = {segment.segment_ref for segment in offer.segments}
    passengers = {passenger.passenger_ref for passenger in offer.segments[0].passengers}
    for passenger_ref in passengers:
        allowances = [p.checked_bags for s in offer.segments for p in s.passengers if p.passenger_ref == passenger_ref]
        if any(value is None for value in allowances):
            raise ValueError("Synthetic fixture has unknown bag allowance")
        missing = max(0, count - min(allowances))
        if not missing:
            continue
        services = [s for s in offer.bag_services if s.metadata.get("type") == "checked"
                    and s.passenger_refs == [passenger_ref] and set(s.segment_refs) == segment_refs
                    and s.maximum_quantity is not None and s.maximum_quantity >= missing
                    and s.currency == offer.currency and s.total_amount is not None]
        if not services:
            raise ValueError("Synthetic bag requirement has no proven whole-itinerary service")
        total += min(Decimal(s.total_amount) for s in services) * missing
    return total


def _tradeoff_features(offer: Offer, case: Case) -> tuple:
    # Independent dimensions only: no weights, overall score, or predicted label.
    # The approximate time target is solely a redundancy check, not human truth.
    preferred = set(case.preferences.preferred_airline_iata_codes)
    clock = offer.segments[0].departure[11:16]
    hour, minute = map(int, clock.split(":"))
    target = 17 * 60 if "workday_vs_cost" in case.coverage_tags else 10 * 60
    return (bag_inclusive_cost(offer, case.preferences.checked_bags_per_traveler),
            offer.duration_minutes, offer.connections,
            int(bool(preferred) and not airlines(offer).issubset(preferred)),
            abs(hour * 60 + minute - target))


def validate_challenges(sets: list[CandidateSet], cases: list[Case]) -> None:
    by_id = {candidate.id: candidate for candidate in sets}
    for case in cases:
        candidate = by_id[case.candidate_set_id]
        contenders = [o for o in candidate.offers if eligible(o, case.preferences, candidate.search.model_copy(update={"leg": case.leg}))]
        if len(contenders) < 2:
            raise ValueError(f"Not enough plausible contenders: {case.id}")
        features = [_tradeoff_features(offer, case) for offer in contenders]
        non_dominated = [point for point in features if not any(
            all(a <= b for a, b in zip(other, point)) and any(a < b for a, b in zip(other, point))
            for other in features
        )]
        if len(set(non_dominated)) < 2:
            raise ValueError(f"A single option dominates the stated tradeoffs: {case.id}")
        prices = {Decimal(o.total_amount) for o in contenders}
        if len(prices) < 3:
            raise ValueError(f"Insufficient price tradeoffs: {case.id}")
        benefits = {(o.connections, o.duration_minutes, tuple(sorted(airlines(o))),
                     tuple(p.checked_bags for s in o.segments for p in s.passengers), o.segments[0].departure)
                    for o in contenders}
        if len(benefits) < 3:
            raise ValueError(f"Mostly interchangeable offers: {case.id}")
        if any(not o.offer_id.startswith("synthetic_") for o in candidate.offers):
            raise ValueError("Counterfactual offers must be visibly distinguished from provider IDs")


def validate_design(root: Path, plan: Manifest, sets: list[CandidateSet], cases: list[Case]) -> None:
    import json
    design = json.loads((root / "design.json").read_text())
    expected_hash = design.pop("content_hash")
    if digest(design) != expected_hash or design["recipe"] != "controlled-tradeoffs-v2":
        raise ValueError("Counterfactual design integrity failure")
    if len(design["anchors"]) != len(sets):
        raise ValueError("Missing source anchors")
    for index, (candidate, anchor_info) in enumerate(zip(sets, design["anchors"])):
        if candidate.id != anchor_info["candidate_set_id"] or candidate.captured_at != anchor_info["source_captured_at"]:
            raise ValueError("Counterfactual anchor mismatch")
        anchor = Offer.model_validate(anchor_info["offer"])
        if not consistent(anchor, candidate.search):
            raise ValueError("Source anchor does not match route/cabin/passengers")
        if scenario_set(candidate, anchor, index) != candidate:
            raise ValueError("Counterfactual offers differ from recorded recipe and source anchor")
    if "leg_preference_revision" in design and any(case.leg.prefer_nonstop is None for case in cases):
        raise ValueError("Every current case requires an explicit leg.prefer_nonstop")
    validate_challenges(sets, cases)


def revise_prompts(source_root: Path, destination: Path) -> dict:
    """Remove method coaching while preserving frozen offers and prior label evidence."""
    import json
    import shutil

    if destination.exists() and any(destination.iterdir()):
        raise ValueError("Prompt revision requires an empty destination")
    original, sets, previous_cases = load(source_root)
    validate(original, sets, previous_cases)
    validate_design(source_root, original, sets, previous_cases)
    plan = original.model_copy(update={"dataset_version": destination.name})
    cases = synthetic_cases(sets)
    previous_by_id = {case.id: case for case in previous_cases}
    audit = []
    for case in cases:
        previous = previous_by_id[case.id]
        if previous.input_hash == case.input_hash:
            case.optimal_offer_id = previous.optimal_offer_id
            case.human_label_notes = previous.human_label_notes
        elif previous.optimal_offer_id is not None:
            audit.append({
                "case_id": case.id, "previous_input_hash": previous.input_hash,
                "new_input_hash": case.input_hash, "previous_optimal_offer_id": previous.optimal_offer_id,
                "previous_human_label_notes": previous.human_label_notes,
                "status": "needs_human_reconfirmation_after_prompt_change",
            })
    report = validate(plan, sets, cases)
    validate_challenges(sets, cases)
    destination.mkdir(parents=True)
    shutil.copytree(source_root / "candidates", destination / "candidates")
    design = json.loads((source_root / "design.json").read_text())
    design.pop("content_hash")
    design["prompt_revision"] = {
        "source_dataset": original.dataset_version, "purpose": "Remove solution-method hints from traveler requests",
        "source_case_hashes": {case.id: case.input_hash for case in previous_cases},
    }
    design["content_hash"] = digest(design)
    write_json(destination / "manifest.json", plan.model_dump(mode="json"))
    write_json(destination / "design.json", design)
    write_json(destination / "cases.json", {"schema_version": 1, "cases": [case.model_dump(mode="json") for case in cases]})
    write_json(destination / "label_reconfirmation.json", {"cases": audit})
    return {**report, "labels_needing_reconfirmation": len(audit)}


def add_leg_preferences(source_root: Path, destination: Path) -> dict:
    """Author explicit per-case connection answers without changing search snapshots."""
    import json
    import shutil

    if destination.exists() and any(destination.iterdir()):
        raise ValueError("Leg preference revision requires an empty destination")
    original, sets, cases = load(source_root)
    validate(original, sets, cases)
    validate_design(source_root, original, sets, cases)
    plan = original.model_copy(update={"dataset_version": destination.name})
    source_hashes = {case.id: case.input_hash for case in cases}
    audit_path = source_root / "label_reconfirmation.json"
    prior_audit = json.loads(audit_path.read_text())["cases"] if audit_path.exists() else []
    audit = {item["case_id"]: item for item in prior_audit}
    for case in cases:
        # Explicit fixture-author choices: existing nonstop-only scenarios remain
        # nonstop; the other scenarios state that connections are acceptable.
        prefer_nonstop = "nonstop_value" in case.coverage_tags
        case.leg = case.leg.model_copy(update={"prefer_nonstop": prefer_nonstop})
        case.preferences.max_connections = None
        if not prefer_nonstop and not any(
            phrase in case.preferences.requirements.lower()
            for phrase in ("connections are okay", "a connection is fine")
        ):
            case.preferences.requirements += " Connections are okay."
            case.traveler_wording += " Connections are okay."
        case.preferences.summary += "; " + ("nonstop only" if prefer_nonstop else "connections allowed")
        previous_label, previous_notes = case.optimal_offer_id, case.human_label_notes
        case.input_hash = case.calculate_hash(next(s.content_hash for s in sets if s.id == case.candidate_set_id))
        if previous_label is not None:
            audit[case.id] = {
                "case_id": case.id, "previous_input_hash": source_hashes[case.id], "new_input_hash": case.input_hash,
                "previous_optimal_offer_id": previous_label, "previous_human_label_notes": previous_notes,
                "status": "needs_human_reconfirmation_after_leg_preference_change",
            }
        case.optimal_offer_id = None
        case.human_label_notes = None
    report = validate(plan, sets, cases, require_unlabeled=True)
    validate_challenges(sets, cases)
    design = json.loads((source_root / "design.json").read_text())
    design.pop("content_hash")
    design["leg_preference_revision"] = {
        "source_dataset": original.dataset_version,
        "policy": "leg.prefer_nonstop is mandatory for selection cases, optional for search legs. True selects only nonstop; false allows connections. Search options and source snapshots are unchanged.",
        "fixture_authoring": "Nonstop-value scenarios use true; all other scenarios explicitly allow connections. These are fixture-author choices, not inferred traveler answers.",
        "source_case_hashes": source_hashes,
    }
    design["content_hash"] = digest(design)
    destination.mkdir(parents=True)
    shutil.copytree(source_root / "candidates", destination / "candidates")
    write_json(destination / "manifest.json", plan.model_dump(mode="json"))
    write_json(destination / "design.json", design)
    write_json(destination / "cases.json", {"schema_version": 1, "cases": [case.model_dump(mode="json") for case in cases]})
    write_json(destination / "label_reconfirmation.json", {"cases": list(audit.values())})
    return {**report, "prefer_nonstop_true": sum(case.leg.prefer_nonstop for case in cases),
            "prefer_nonstop_false": sum(not case.leg.prefer_nonstop for case in cases),
            "prior_labels_preserved_for_reconfirmation": len(audit)}
