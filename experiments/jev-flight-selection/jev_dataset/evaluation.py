"""Replay frozen fixtures through the production selector, recording each call."""
from __future__ import annotations

import csv
import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
from time import perf_counter
from typing import Any

from travel_agent.flights.background import collect_selection_measurements
from travel_agent.flights.flight_selector import FLIGHT_SELECTION_SYSTEM_PROMPT

from .models import digest
from .storage import write_json
from .selection_dataset import load_selection_cases


def write_results(directory: Path, metadata: dict[str, Any], rows: list[dict[str, Any]]) -> None:
    """Persist shared JSON/CSV results atomically after each completed attempt."""
    write_json(directory / "results.json", {"run": metadata, "results": rows})
    if rows:
        temporary = directory / "results.csv.tmp"
        with temporary.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows({
                key: json.dumps(value, ensure_ascii=False) if isinstance(value, dict) else value
                for key, value in row.items()
            } for row in rows)
        temporary.replace(directory / "results.csv")


async def run_evaluation(
    dataset_directory: Path,
    selector_model: Any,
    *,
    model_name: str,
    output_root: Path,
    case_ids: list[str] | None = None,
    repeats: int = 1,
    progress: bool = True,
) -> tuple[list[dict[str, Any]], Path]:
    """Run cases sequentially; failures count as misses and never erase prior rows."""
    from travel_agent.tools.trip import select_flight

    if isinstance(repeats, bool) or not isinstance(repeats, int) or repeats < 1:
        raise ValueError("repeats must be a positive integer")
    dataset_directory = dataset_directory.resolve()
    dataset, cases = load_selection_cases(dataset_directory)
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
        "dataset_version": dataset["dataset_version"],
        "dataset_cases_hash": dataset["cases_hash"],
        "requested_model": model_name, "repeats": repeats,
        "selector_system_prompt": FLIGHT_SELECTION_SYSTEM_PROMPT,
        "selector_prompt_hash": digest(FLIGHT_SELECTION_SYSTEM_PROMPT),
        "case_ids": [case.id for case in cases],
        "model_parameters": {key: getattr(selector_model, key, None) for key in (
            "reasoning_effort", "temperature", "max_tokens", "max_retries", "tiktoken_model_name",
        )},
        "replay": "Native Leg.flight_options; saved baggage details; no Duffel calls",
        "accuracy_definition": "Exact offer-ID match over every attempted labeled call; errors count as misses",
    }
    rows: list[dict[str, Any]] = []
    write_results(directory, metadata, rows)
    for repeat in range(1, repeats + 1):
        for case in cases:
            leg = case.leg.model_copy(deep=True)
            preferences = case.flight_preferences.model_copy(deep=True)
            row = {
                "run_id": run_id, "repeat": repeat, "case_id": case.id,
                "route": f"{case.leg.origin}-{case.leg.destination}",
                "departure_date": case.leg.departure_date,
                "requested_model": model_name, "response_model": None,
                "input_hash": case.input_hash, "candidate_hash": case.candidate_hash,
                "selector_input_hash": digest({"leg": leg.model_dump(mode="json"), "preferences": preferences.model_dump(mode="json")}),
                "label_source": case.label_source,
                "status": "error", "latency_ms": None, "selection_latency_ms": None,
                "input_tokens": None, "output_tokens": None, "total_tokens": None,
                "selected_offer_id": None, "optimal_offer_id": case.optimal_offer_id,
                "is_match": False, "selected_offer": None,
                "error_type": None, "error_message": None,
            }
            started = perf_counter()
            with collect_selection_measurements() as measurements:
                try:
                    # Production implementation, not a notebook-specific selector.
                    selected_offer = await select_flight(
                        leg, preferences, client=None, selector_model=selector_model,
                        refresh_baggage=False,
                    )
                    row.update(
                        status="ok", selected_offer_id=selected_offer.offer_id,
                        selected_offer=selected_offer.model_dump(mode="json"),
                        is_match=selected_offer.offer_id == case.optimal_offer_id,
                    )
                except Exception as exc:
                    # Evaluation keeps failed cases visible; no fallback selection or retry.
                    row.update(error_type=type(exc).__name__, error_message=str(exc))
            row["latency_ms"] = round((perf_counter() - started) * 1000, 3)
            if measurements.metrics:
                metric = measurements.metrics[-1]
                row.update(
                    selection_latency_ms=metric.selection_ms, response_model=metric.model,
                    input_tokens=metric.input_tokens, output_tokens=metric.output_tokens,
                )
                if metric.input_tokens is not None and metric.output_tokens is not None:
                    row["total_tokens"] = metric.input_tokens + metric.output_tokens
            rows.append(row)
            write_results(directory, metadata, rows)
            if progress:
                print(f"{len(rows)}/{len(cases) * repeats}  {case.id}  {row['status']}  match={row['is_match']}  {row['latency_ms']:.0f} ms", flush=True)
    metadata["completed_at"] = datetime.now(timezone.utc).isoformat()
    write_results(directory, metadata, rows)
    return rows, directory


def summarize_results(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Known token totals stay separate from missing usage, especially on failures."""
    import pandas as pd

    if not rows:
        raise ValueError("No evaluation results to summarize")
    frame = pd.DataFrame(rows)
    successes = frame["status"].eq("ok")
    matches = frame["is_match"].eq(True)
    latency = pd.to_numeric(frame["latency_ms"], errors="coerce")
    selection_latency = pd.to_numeric(frame["selection_latency_ms"], errors="coerce")
    report = {
        "attempts": len(frame), "unique_cases": int(frame["case_id"].nunique()),
        "successful_calls": int(successes.sum()), "errors": int((~successes).sum()),
        "correct": int(matches.sum()), "accuracy": float(matches.mean()),
        "accuracy_on_successful_calls": float(matches[successes].mean()) if successes.any() else None,
        "mean_latency_ms": float(latency.mean()), "median_latency_ms": float(latency.median()),
        "p95_latency_ms": float(latency.quantile(.95)), "total_latency_ms": float(latency.sum()),
        "mean_selection_latency_ms": float(selection_latency.mean()) if selection_latency.notna().any() else None,
    }
    for kind in ("input", "output", "total"):
        tokens = pd.to_numeric(frame[f"{kind}_tokens"], errors="coerce")
        report[f"{kind}_tokens_known_total"] = int(tokens.sum()) if tokens.notna().any() else None
        report[f"{kind}_tokens_mean_reported_call"] = float(tokens.mean()) if tokens.notna().any() else None
        report[f"{kind}_tokens_missing_calls"] = int(tokens.isna().sum())
    return report
