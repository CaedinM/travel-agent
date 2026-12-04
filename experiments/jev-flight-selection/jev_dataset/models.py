"""Dataset v1 contracts, deliberately independent of production application models."""
from __future__ import annotations

import hashlib
import json
import re
from datetime import date
from decimal import Decimal
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator, model_serializer

Cabin = Literal["economy", "premium_economy", "business", "first"]


class Model(BaseModel):
    model_config = ConfigDict(extra="forbid")


def digest(value: Any) -> str:
    if isinstance(value, BaseModel):
        value = value.model_dump(mode="json")
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()


class Preferences(Model):
    """Frozen copy of the production FlightSearchPreferences contract at v1."""
    cabin_class: Cabin | None = None
    max_connections: int | None = Field(default=None, ge=0)
    departure_time_from: str | None = Field(default=None, pattern=r"^([01]\d|2[0-3]):[0-5]\d$")
    departure_time_to: str | None = Field(default=None, pattern=r"^([01]\d|2[0-3]):[0-5]\d$")
    arrival_time_from: str | None = Field(default=None, pattern=r"^([01]\d|2[0-3]):[0-5]\d$")
    arrival_time_to: str | None = Field(default=None, pattern=r"^([01]\d|2[0-3]):[0-5]\d$")
    required_airline_iata_codes: list[str] = Field(default_factory=list)
    excluded_airline_iata_codes: list[str] = Field(default_factory=list)
    preferred_airline_iata_codes: list[str] = Field(default_factory=list)
    checked_bags_per_traveler: int = Field(default=0, ge=0)
    require_included_checked_bags: bool = False
    requirements: str | None = None
    summary: str = Field(default="No additional preferences stated.", max_length=500)

    @field_validator("required_airline_iata_codes", "excluded_airline_iata_codes", "preferred_airline_iata_codes")
    @classmethod
    def airline_codes(cls, values: list[str]) -> list[str]:
        values = list(dict.fromkeys(v.strip().upper() for v in values))
        if any(not re.fullmatch(r"[A-Z0-9]{2}", v) for v in values):
            raise ValueError("Airlines must have two-character IATA codes")
        return values

    @field_validator("arrival_time_to")
    @classmethod
    def midnight(cls, value: str | None) -> str | None:
        return "23:59" if value == "00:00" else value

    @model_validator(mode="after")
    def windows(self) -> Preferences:
        for kind in ("arrival", "departure"):
            lower, upper = getattr(self, kind + "_time_from"), getattr(self, kind + "_time_to")
            if lower and upper and lower > upper:
                raise ValueError(f"Reversed {kind} window")
        if self.require_included_checked_bags and not self.checked_bags_per_traveler:
            raise ValueError("Included bags require a positive bag count")
        return self


class Leg(Model):
    origin: str = Field(pattern=r"^[A-Z]{3}$")
    destination: str = Field(pattern=r"^[A-Z]{3}$")
    departure_date: date
    prefer_nonstop: bool | None = Field(default=None, strict=True)

    @model_serializer(mode="wrap")
    def serialize(self, handler):
        # Historical captures/cases predate this field: preserve their exact hashes.
        value = handler(self)
        if self.prefer_nonstop is None:
            value.pop("prefer_nonstop", None)
        return value

    @model_validator(mode="after")
    def distinct_airports(self) -> Leg:
        if self.origin == self.destination:
            raise ValueError("Origin and destination must differ")
        return self


class Search(Model):
    id: str
    leg: Leg
    travelers: int = Field(ge=1)
    cabin_class: Cabin
    max_connections: Literal[2] = 2


class Manifest(Model):
    schema_version: Literal[1] = 1
    dataset_version: str
    created_on: date
    environment: Literal["live", "test"] = "test"
    searches: list[Search]


class PassengerFacts(Model):
    passenger_ref: str
    cabin_class: str | None = None
    cabin_name: str | None = None
    checked_bags: int | None = Field(default=None, ge=0)
    fare_basis_code: str | None = None


class Segment(Model):
    segment_ref: str
    origin: str | None
    destination: str | None
    departure: str | None
    arrival: str | None
    duration: str | None
    marketing_airline: str | None
    marketing_airline_name: str | None
    operating_airline: str | None
    operating_airline_name: str | None
    passengers: list[PassengerFacts]


class BagService(Model):
    service_ref: str
    total_amount: str | None
    currency: str | None
    passenger_refs: list[str]
    segment_refs: list[str]
    maximum_quantity: int | None = Field(default=None, ge=0)
    metadata: dict[str, Any] = Field(default_factory=dict)


class Offer(Model):
    offer_id: str
    offer_request_id: str | None
    total_amount: str
    currency: str
    price_scope: Literal["all_travelers"] = "all_travelers"
    traveler_count: int = Field(ge=1)
    expires_at: str | None
    duration_minutes: int | None = Field(ge=0)
    connections: int = Field(ge=0)
    segments: list[Segment] = Field(min_length=1)
    bag_services: list[BagService]
    conditions: dict[str, Any] | None
    details_status: Literal["ok", "error"]
    price_before_details: str | None = None

    @field_validator("total_amount")
    @classmethod
    def valid_amount(cls, value: str) -> str:
        amount = Decimal(value)
        if not amount.is_finite() or amount < 0:
            raise ValueError("Invalid fare")
        return value


class Snapshot(Model):
    schema_version: Literal[1] = 1
    search: Search
    captured_at: str
    environment: Literal["live", "test"] = "test"
    offer_request_id: str
    response: dict[str, Any]
    details: dict[str, dict[str, Any]]
    detail_errors: dict[str, str]
    selected_offer_ids: list[str]


class CandidateSet(Model):
    schema_version: Literal[1] = 1
    environment: Literal["live", "test"]
    id: str
    search: Search
    captured_at: str
    offers: list[Offer] = Field(min_length=2, max_length=20)
    content_hash: str

    def calculate_hash(self) -> str:
        return digest(self.model_dump(mode="json", exclude={"content_hash"}))


class Case(Model):
    schema_version: Literal[1] = 1
    id: str
    leg: Leg
    travelers: int = Field(ge=1)
    candidate_set_id: str
    traveler_wording: str = Field(min_length=1)
    preferences: Preferences
    specificity: Literal["sparse", "moderate", "detailed"]
    coverage_tags: list[str]
    optimal_offer_id: str | None = None
    human_label_notes: str | None = None
    input_hash: str

    def calculate_hash(self, candidate_hash: str) -> str:
        return digest({"case": self.model_dump(mode="json", exclude={"input_hash", "optimal_offer_id", "human_label_notes"}), "candidate_hash": candidate_hash})
