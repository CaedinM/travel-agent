"""Privacy-limited provider archives and loss-conscious candidate normalization."""
from __future__ import annotations

import re
from datetime import datetime
from decimal import Decimal
from typing import Any

from .models import BagService, Offer, PassengerFacts, Search, Segment


def minutes(duration: str | None) -> int | None:
    match = re.fullmatch(r"P(?:(\d+)D)?T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", duration or "")
    if not match:
        return None
    days, hours, mins, seconds = (int(x or 0) for x in match.groups())
    return days * 1440 + hours * 60 + mins + (1 if seconds else 0)


def _pick(value: dict, keys: tuple[str, ...]) -> dict:
    return {key: value[key] for key in keys if key in value}


class Archive:
    """Whitelist search facts; replace provider passenger/segment/service identifiers."""
    def __init__(self) -> None:
        self.passengers: dict[str, str] = {}
        self.segments: dict[str, str] = {}
        self.services: dict[str, str] = {}

    @staticmethod
    def ref(mapping: dict[str, str], value: str, prefix: str) -> str:
        if value not in mapping:
            mapping[value] = f"{prefix}_{len(mapping) + 1:03}"
        return mapping[value]

    def offer(self, raw: dict[str, Any]) -> dict[str, Any]:
        out = _pick(raw, ("id", "offer_request_id", "total_amount", "total_currency", "expires_at"))
        # Only fare-condition facts, never arbitrary provider/client metadata.
        out["conditions"] = {
            kind: _pick(condition, ("allowed", "penalty_amount", "penalty_currency"))
            for kind, condition in (raw.get("conditions") or {}).items()
            if kind in {"refund_before_departure", "change_before_departure"} and isinstance(condition, dict)
        } if raw.get("conditions") is not None else None
        out["slices"] = []
        for slice_ in raw.get("slices") or []:
            saved_slice = _pick(slice_, ("duration",))
            saved_slice["segments"] = []
            for segment in slice_.get("segments") or []:
                saved = _pick(segment, ("departing_at", "arriving_at", "duration", "marketing_carrier_flight_number", "operating_carrier_flight_number"))
                saved["id"] = self.ref(self.segments, segment["id"], "segment")
                for field in ("origin", "destination"):
                    saved[field] = _pick(segment.get(field) or {}, ("iata_code", "time_zone", "name"))
                for field in ("marketing_carrier", "operating_carrier"):
                    saved[field] = _pick(segment.get(field) or {}, ("iata_code", "name"))
                saved["passengers"] = []
                for passenger in segment.get("passengers") or []:
                    facts = _pick(passenger, ("cabin_class", "cabin_class_marketing_name", "fare_basis_code"))
                    facts["passenger_id"] = self.ref(self.passengers, passenger["passenger_id"], "passenger")
                    facts["baggages"] = [
                        _pick(bag, ("type", "quantity")) for bag in passenger["baggages"]
                    ] if isinstance(passenger.get("baggages"), list) else None
                    saved["passengers"].append(facts)
                saved_slice["segments"].append(saved)
            out["slices"].append(saved_slice)
        out["available_services"] = []
        for service in raw.get("available_services") or []:
            if service.get("type") != "baggage":
                continue
            saved = _pick(service, ("type", "total_amount", "total_currency", "maximum_quantity"))
            saved["id"] = self.ref(self.services, service["id"], "service")
            saved["passenger_ids"] = [self.ref(self.passengers, value, "passenger") for value in service.get("passenger_ids") or []]
            saved["segment_ids"] = [self.ref(self.segments, value, "segment") for value in service.get("segment_ids") or []]
            saved["metadata"] = _pick(service.get("metadata") or {}, (
                "maximum_weight_kg", "maximum_height_cm", "maximum_length_cm", "maximum_depth_cm", "type",
            ))
            out["available_services"].append(saved)
        return out

    def response(self, raw: dict[str, Any]) -> dict[str, Any]:
        return {
            "id": raw["id"], "live_mode": raw["live_mode"],
            "offers": [self.offer(offer) for offer in raw.get("offers") or []],
        }


def normalize(raw: dict[str, Any], search: Search, *, details_ok: bool, previous_price: str | None = None) -> Offer:
    segments = []
    slices = raw.get("slices") or []
    for slice_ in slices:
        for segment in slice_.get("segments") or []:
            passengers = []
            for passenger in segment.get("passengers") or []:
                bags = passenger.get("baggages")
                quantities = [b["quantity"] for b in bags if b.get("type") == "checked"] if isinstance(bags, list) else None
                count = sum(quantities) if quantities is not None and all(isinstance(q, int) and q >= 0 for q in quantities) else None
                passengers.append(PassengerFacts(
                    passenger_ref=passenger["passenger_id"], cabin_class=passenger.get("cabin_class"),
                    cabin_name=passenger.get("cabin_class_marketing_name"), checked_bags=count,
                    fare_basis_code=passenger.get("fare_basis_code"),
                ))
            segments.append(Segment(
                segment_ref=segment["id"], origin=(segment.get("origin") or {}).get("iata_code"),
                destination=(segment.get("destination") or {}).get("iata_code"),
                departure=segment.get("departing_at"), arrival=segment.get("arriving_at"), duration=segment.get("duration"),
                marketing_airline=(segment.get("marketing_carrier") or {}).get("iata_code"),
                marketing_airline_name=(segment.get("marketing_carrier") or {}).get("name"),
                operating_airline=(segment.get("operating_carrier") or {}).get("iata_code"),
                operating_airline_name=(segment.get("operating_carrier") or {}).get("name"), passengers=passengers,
            ))
    durations = [minutes(s.get("duration")) for s in slices]
    return Offer(
        offer_id=raw["id"], offer_request_id=raw.get("offer_request_id"),
        total_amount=str(raw["total_amount"]), currency=raw["total_currency"], traveler_count=search.travelers,
        expires_at=raw.get("expires_at"),
        duration_minutes=sum(durations) if durations and all(d is not None for d in durations) else None,
        connections=max(0, len(segments) - len(slices)), segments=segments,
        bag_services=[BagService(
            service_ref=s["id"], total_amount=str(s["total_amount"]) if s.get("total_amount") is not None else None,
            currency=s.get("total_currency"), passenger_refs=s["passenger_ids"], segment_refs=s["segment_ids"],
            maximum_quantity=s.get("maximum_quantity"), metadata=s.get("metadata") or {},
        ) for s in raw.get("available_services") or []],
        conditions=raw.get("conditions"), details_status="ok" if details_ok else "error",
        price_before_details=previous_price,
    )


def rank(offer: Offer) -> tuple:
    return Decimal(offer.total_amount), offer.duration_minutes if offer.duration_minutes is not None else float("inf"), offer.offer_id


def sample(offers: list[Offer], limit: int = 20) -> list[Offer]:
    """Keep extremes first, then representatives and evenly spaced price ranks."""
    if not offers:
        return []
    if len({o.currency for o in offers}) != 1:
        raise ValueError("Cannot compare offers in different currencies")
    if len({o.offer_id for o in offers}) != len(offers):
        raise ValueError("Duplicate provider offer IDs")
    ordered = sorted(offers, key=rank)
    if len(ordered) <= limit:
        return ordered
    chosen: dict[str, Offer] = {}
    for offer in (
        ordered[0], min(ordered, key=lambda o: (o.duration_minutes if o.duration_minutes is not None else float("inf"), rank(o))),
        min(ordered, key=lambda o: (o.connections, rank(o))),
        min(ordered, key=lambda o: (o.segments[0].departure or "9999", rank(o))),
        max(ordered, key=lambda o: (o.segments[0].departure or "", rank(o))),
    ):
        chosen[offer.offer_id] = offer
    representatives: dict[tuple, Offer] = {}
    for offer in ordered:
        carriers = tuple(sorted({s.operating_airline for s in offer.segments if s.operating_airline}))
        baggage = tuple(tuple(p.checked_bags for p in s.passengers) for s in offer.segments)
        representatives.setdefault(("airlines", carriers), offer)
        representatives.setdefault(("bags", baggage), offer)
    for offer in sorted(representatives.values(), key=rank):
        if len(chosen) >= limit:
            break
        chosen[offer.offer_id] = offer
    remaining = [o for o in ordered if o.offer_id not in chosen]
    slots = limit - len(chosen)
    if slots:
        for i in range(slots):
            offer = remaining[round(i * (len(remaining) - 1) / max(slots - 1, 1))]
            chosen[offer.offer_id] = offer
    return sorted(chosen.values(), key=rank)


def consistent(offer: Offer, search: Search) -> bool:
    """Only treat complete, matching route/cabin/passenger facts as feasible."""
    segments = offer.segments
    if segments[0].origin != search.leg.origin or segments[-1].destination != search.leg.destination:
        return False
    try:
        if datetime.fromisoformat(segments[0].departure).date() != search.leg.departure_date:
            return False
        for segment in segments:
            if not segment.departure or not segment.arrival:
                return False
            datetime.fromisoformat(segment.departure)
            datetime.fromisoformat(segment.arrival)
            if len({p.passenger_ref for p in segment.passengers}) != search.travelers:
                return False
            if any(p.cabin_class != search.cabin_class for p in segment.passengers):
                return False
        if any(a.destination != b.origin for a, b in zip(segments, segments[1:])):
            return False
    except (TypeError, ValueError):
        return False
    return offer.traveler_count == search.travelers
