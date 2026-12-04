"""Sandbox-only Jev evaluation using native Choice requests and frozen inputs."""
from __future__ import annotations

import math
import uuid
from datetime import datetime, timezone
from pathlib import Path
from time import perf_counter
from typing import Annotated, Any, Literal

import httpx
from pydantic import BaseModel, Field, FiniteFloat, StrictInt

from travel_agent.flights.flight_selector import (
    FLIGHT_SELECTION_SYSTEM_PROMPT,
    FlightOption,
    NoEligibleFlightOfferError,
    _best_offer,
    eligible_flight_options,
    parse_duffel_offers,
)

from .evaluation import write_results
from .models import digest
from .selection_dataset import SelectionCase, load_selection_cases

JEV_ENDPOINT = "https://api.typesafe.ai/v1/systemone"
# Preserve all decision-policy rules, adapting only the output modality and naming.
_POLICY, _SEPARATOR, _OUTPUT = FLIGHT_SELECTION_SYSTEM_PROMPT.partition("Give a factual explanation")
if not _SEPARATOR:
    raise ValueError("Inspect the shared selector prompt before adapting it for Jev")
JEV_SELECTION_INSTRUCTIONS = (
    _POLICY.replace("eligible_candidates", "the Choice options").strip()
    + " Return the best eligible offer through this Choice question; no prose explanation is requested."
)
Probability = Annotated[FiniteFloat, Field(ge=0, le=1)]
TokenCount = Annotated[StrictInt, Field(ge=0)]


class JevUsage(BaseModel):
    input_tokens: TokenCount | None = None
    output_tokens: TokenCount | None = None


class JevChoice(BaseModel):
    type: Literal["choice"]
    choice: str
    confidence: Probability
    probabilities: dict[str, Probability]


def prepare_jev_request(case: SelectionCase, model_name: str) -> tuple[dict[str, Any], list[FlightOption]]:
    """Use production parsing/eligibility; put each candidate's facts in one place."""
    if case.leg.prefer_nonstop is None:
        raise ValueError("Save prefer_nonstop on this leg before selecting flights.")
    options = parse_duffel_offers({"offers": [offer.model_dump() for offer in case.leg.flight_options]})
    eligible = eligible_flight_options(options, case.flight_preferences)
    alternatives = []
    if case.leg.prefer_nonstop:
        alternatives = [option for option in eligible if option.stops > 0]
        eligible = [option for option in eligible if option.stops == 0]
        if not eligible:
            raise NoEligibleFlightOfferError("No eligible nonstop offers exist for this leg.")
    request = {
        "model": model_name,
        "state": {
            "prefer_nonstop": case.leg.prefer_nonstop,
            "traveller_preferences": case.flight_preferences.model_dump(mode="json"),
            "connecting_alternatives": [option.state() for option in alternatives],
        },
        "questions": {"selected_flight": {
            "type": "choice",
            "instructions": JEV_SELECTION_INSTRUCTIONS,
            "criteria": {option.offer_id: option.state() for option in eligible},
        }},
    }
    return request, eligible


def _validate_choice(value: Any, options: list[FlightOption]) -> JevChoice:
    choice = JevChoice.model_validate(value)
    identifiers = {option.offer_id for option in options}
    if choice.choice not in identifiers:
        raise ValueError("Jev chose an offer outside the eligible candidate set")
    if set(choice.probabilities) != identifiers:
        raise ValueError("Jev probabilities must cover exactly the eligible candidates")
    if not math.isclose(sum(choice.probabilities.values()), 1, abs_tol=.001):
        raise ValueError("Jev probabilities must sum to approximately one")
    if choice.probabilities[choice.choice] < max(choice.probabilities.values()):
        raise ValueError("Jev choice disagrees with its highest probability")
    return choice


async def run_jev_evaluation(
    dataset_directory: Path,
    client: httpx.AsyncClient,
    *,
    model_name: str = "jev-1.14.0",
    output_root: Path,
    case_ids: list[str] | None = None,
    repeats: int = 1,
    progress: bool = True,
) -> tuple[list[dict[str, Any]], Path]:
    """One native Jev call per case, sequentially, with no retries or fallback model."""
    if isinstance(repeats, bool) or not isinstance(repeats, int) or repeats < 1:
        raise ValueError("repeats must be a positive integer")
    dataset, cases = load_selection_cases(dataset_directory.resolve())
    if case_ids is not None:
        unknown = set(case_ids) - {case.id for case in cases}
        if unknown:
            raise ValueError(f"Unknown case IDs: {sorted(unknown)}")
        cases = [case for case in cases if case.id in case_ids]
    if not cases:
        raise ValueError("Select at least one case")
    if any(case.optimal_offer_id is None for case in cases):
        raise ValueError("All evaluated cases need an optimal_offer_id")
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "_" + uuid.uuid4().hex[:8]
    directory = output_root.resolve() / run_id
    directory.mkdir(parents=True, exist_ok=False)
    metadata = {
        "run_id": run_id, "started_at": datetime.now(timezone.utc).isoformat(),
        "provider": "typesafe", "endpoint": JEV_ENDPOINT,
        "dataset_version": dataset["dataset_version"], "dataset_cases_hash": dataset["cases_hash"],
        "requested_model": model_name, "repeats": repeats, "case_ids": [case.id for case in cases],
        "selector_system_prompt": FLIGHT_SELECTION_SYSTEM_PROMPT,
        "selector_prompt_hash": digest(FLIGHT_SELECTION_SYSTEM_PROMPT),
        "jev_instructions": JEV_SELECTION_INSTRUCTIONS,
        "jev_instructions_hash": digest(JEV_SELECTION_INSTRUCTIONS),
        "model_parameters": {"question_type": "choice", "questions_per_call": 1, "max_retries": 0},
        "replay": "Native frozen dataset; production parsing and hard constraints; no Duffel calls",
        "accuracy_definition": "Exact offer-ID match over every attempted labeled call; errors count as misses",
        "explanation_available": False,
        "input_layout": "Eligible facts only in Choice criteria; preferences and connecting alternatives only in state",
    }
    rows: list[dict[str, Any]] = []
    write_results(directory, metadata, rows)
    for repeat in range(1, repeats + 1):
        for case in cases:
            row = {
                "run_id": run_id, "repeat": repeat, "case_id": case.id,
                "route": f"{case.leg.origin}-{case.leg.destination}", "departure_date": case.leg.departure_date,
                "requested_model": model_name, "response_model": None,
                "input_hash": case.input_hash, "candidate_hash": case.candidate_hash,
                "selector_input_hash": digest({"leg": case.leg.model_dump(mode="json"), "preferences": case.flight_preferences.model_dump(mode="json")}),
                "label_source": case.label_source, "status": "error",
                "latency_ms": None, "selection_latency_ms": None,
                "input_tokens": None, "output_tokens": None, "total_tokens": None,
                "selected_offer_id": None, "optimal_offer_id": case.optimal_offer_id,
                "is_match": False, "selected_offer": None, "error_type": None, "error_message": None,
                "provider": "typesafe", "confidence": None, "probabilities": None,
                "explanation_available": False, "request_hash": None,
            }
            started = perf_counter()
            try:
                request, eligible = prepare_jev_request(case, model_name)
                row["request_hash"] = digest(request)
                selection_started = perf_counter()
                try:
                    response = await client.post(JEV_ENDPOINT, json=request)
                finally:
                    row["selection_latency_ms"] = round((perf_counter() - selection_started) * 1000, 3)
                response.raise_for_status()
                payload = response.json()
                if not isinstance(payload, dict):
                    raise ValueError("Jev response must be a JSON object")
                usage = JevUsage.model_validate(payload.get("usage") or {})
                row.update(input_tokens=usage.input_tokens, output_tokens=usage.output_tokens)
                if usage.input_tokens is not None and usage.output_tokens is not None:
                    row["total_tokens"] = usage.input_tokens + usage.output_tokens
                row["response_model"] = payload.get("model")
                if not isinstance(row["response_model"], str) or not row["response_model"]:
                    raise ValueError("Jev response must identify the model used")
                choice = _validate_choice(payload["answers"]["selected_flight"], eligible)
                option = next(option for option in eligible if option.offer_id == choice.choice)
                # Keep the shared result shape, but never manufacture a model rationale.
                selected = _best_offer(option, "").model_dump(mode="json")
                selected["reasoning"] = None
                row.update(status="ok", selected_offer_id=choice.choice, selected_offer=selected,
                    is_match=choice.choice == case.optimal_offer_id,
                    confidence=choice.confidence, probabilities=choice.probabilities)
            except Exception as exc:
                row.update(error_type=type(exc).__name__, error_message=str(exc))
            row["latency_ms"] = round((perf_counter() - started) * 1000, 3)
            rows.append(row)
            write_results(directory, metadata, rows)
            if progress:
                print(f"{len(rows)}/{len(cases) * repeats}  {case.id}  {row['status']}  match={row['is_match']}  {row['latency_ms']:.0f} ms", flush=True)
    metadata["completed_at"] = datetime.now(timezone.utc).isoformat()
    write_results(directory, metadata, rows)
    return rows, directory
