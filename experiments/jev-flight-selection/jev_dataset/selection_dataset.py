"""Persist native selector inputs; evaluation loads them without a provider adapter."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from pydantic import BaseModel, ConfigDict
from travel_agent.core.models import FlightSearchPreferences, Leg

from .dataset import load, validate
from .models import Offer, digest
from .storage import write_json
from .synthetic import validate_design


class SelectionCase(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str
    leg: Leg
    flight_preferences: FlightSearchPreferences
    travelers: int
    candidate_set_id: str
    candidate_hash: str
    input_hash: str
    traveler_wording: str
    optimal_offer_id: str | None
    label_source: str
    human_label_notes: str | None


def _provider_offer(offer: Offer) -> dict[str, Any]:
    """Materialize provider-shaped records once, when exporting the dataset."""
    return {
        "id": offer.offer_id,
        "offer_request_id": offer.offer_request_id,
        "total_amount": offer.total_amount,
        "total_currency": offer.currency,
        "expires_at": offer.expires_at,
        "conditions": offer.conditions,
        "slices": [{
            "duration": f"PT{offer.duration_minutes}M" if offer.duration_minutes is not None else None,
            "segments": [{
                "id": segment.segment_ref,
                "origin": {"iata_code": segment.origin},
                "destination": {"iata_code": segment.destination},
                "departing_at": segment.departure,
                "arriving_at": segment.arrival,
                "duration": segment.duration,
                "marketing_carrier": {"iata_code": segment.marketing_airline, "name": segment.marketing_airline_name},
                "operating_carrier": {"iata_code": segment.operating_airline, "name": segment.operating_airline_name},
                "passengers": [{
                    "passenger_id": passenger.passenger_ref,
                    "cabin_class": passenger.cabin_class,
                    "cabin_class_marketing_name": passenger.cabin_name,
                    "fare_basis_code": passenger.fare_basis_code,
                    "baggages": None if passenger.checked_bags is None else [{"type": "checked", "quantity": passenger.checked_bags}],
                } for passenger in segment.passengers],
            } for segment in offer.segments],
        }],
        "available_services": [{
            "id": service.service_ref, "type": "baggage",
            "total_amount": service.total_amount, "total_currency": service.currency,
            "passenger_ids": service.passenger_refs, "segment_ids": service.segment_refs,
            "maximum_quantity": service.maximum_quantity, "metadata": service.metadata,
        } for service in offer.bag_services],
    }



def export_selection_cases(directory: Path) -> Path:
    """Rebuild a derived native dataset, leaving authoritative offers/labels untouched."""
    plan, candidates, cases = load(directory)
    validate(plan, candidates, cases)
    validate_design(directory, plan, candidates, cases)
    by_id = {candidate.id: candidate for candidate in candidates}
    audit_path = directory / "labeling_decisions.json"
    audit = json.loads(audit_path.read_text()) if audit_path.exists() else {"decisions": []}
    sources = {record["case_id"]: record["source"] for record in audit["decisions"]}
    records = []
    for case in cases:
        candidate = by_id[case.candidate_set_id]
        preferences = case.preferences.model_dump(mode="json")
        # Legacy search connection limits were superseded by Leg.prefer_nonstop.
        if preferences.pop("max_connections", None) is not None:
            raise ValueError("Resolve legacy max_connections before exporting native cases")
        leg = Leg(**case.leg.model_dump(mode="json"), flight_options=[
            _provider_offer(offer) for offer in candidate.offers
        ])
        record = SelectionCase(
            id=case.id, leg=leg,
            flight_preferences=FlightSearchPreferences.model_validate(preferences),
            travelers=case.travelers, candidate_set_id=case.candidate_set_id,
            candidate_hash=candidate.content_hash,
            input_hash=digest({"leg": leg.model_dump(mode="json"), "flight_preferences": preferences}),
            traveler_wording=case.traveler_wording, optimal_offer_id=case.optimal_offer_id,
            label_source=sources.get(case.id, "unknown"), human_label_notes=case.human_label_notes,
        )
        records.append(record.model_dump(mode="json"))
    result = {
        "schema_version": 1, "dataset_version": plan.dataset_version,
        "source_cases_hash": digest(json.loads((directory / "cases.json").read_text())),
        "cases_hash": digest(records),
        "contracts_hash": digest({"leg": Leg.model_json_schema(), "preferences": FlightSearchPreferences.model_json_schema()}),
        "price_scope": "Each offer total_amount is the fare total for all travelers, excluding optional paid services",
        "provenance": "Synthetic counterfactual fixtures; see design.json and labeling_decisions.json",
        "cases": records,
    }
    path = directory / "selection_cases.json"
    write_json(path, result)
    return path


def load_selection_cases(directory: Path) -> tuple[dict[str, Any], list[SelectionCase]]:
    """Validate frozen native records and refuse stale exports or contract drift."""
    payload = json.loads((directory / "selection_cases.json").read_text())
    if payload["schema_version"] != 1:
        raise ValueError("Unsupported native dataset schema")
    if payload["source_cases_hash"] != digest(json.loads((directory / "cases.json").read_text())):
        raise ValueError("Labels or source inputs changed; run export-selection again")
    if payload["cases_hash"] != digest(payload["cases"]):
        raise ValueError("Native dataset hash mismatch")
    contracts = {"leg": Leg.model_json_schema(), "preferences": FlightSearchPreferences.model_json_schema()}
    if payload["contracts_hash"] != digest(contracts):
        raise ValueError("Production contracts changed; inspect and re-export the dataset")
    cases = [SelectionCase.model_validate(record) for record in payload["cases"]]
    if len({case.id for case in cases}) != len(cases):
        raise ValueError("Duplicate native case IDs")
    for case in cases:
        if case.leg.prefer_nonstop is None:
            raise ValueError(f"Missing prefer_nonstop: {case.id}")
        if case.leg.offer is not None:
            raise ValueError(f"Selected answers must not be stored on input legs: {case.id}")
        ids = [offer.id for offer in case.leg.flight_options]
        if not 2 <= len(ids) <= 20 or len(set(ids)) != len(ids):
            raise ValueError(f"Invalid candidate IDs/count: {case.id}")
        if case.optimal_offer_id is not None and case.optimal_offer_id not in ids:
            raise ValueError(f"Label is outside this candidate set: {case.id}")
        expected = digest({"leg": case.leg.model_dump(mode="json"), "flight_preferences": case.flight_preferences.model_dump(mode="json")})
        if case.input_hash != expected:
            raise ValueError(f"Native input hash mismatch: {case.id}")
    return payload, cases
