"""Dataset commands; only capture imports credentials or makes provider calls."""
from __future__ import annotations

import argparse
import asyncio
import json
import os
from datetime import date
from pathlib import Path

from .dataset import author_cases, candidate_set, load, manifest, review, validate
from .models import CandidateSet, Manifest, Snapshot

SANDBOX = Path(__file__).resolve().parents[1]
REPO = SANDBOX.parents[1]


def _write(path: Path, value: dict) -> None:
    from .storage import write_json
    write_json(path, value)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", type=Path, default=SANDBOX / "data" / "v4")
    sub = parser.add_subparsers(dest="command", required=True)
    create = sub.add_parser("manifest", help="Create immutable concrete search dates and parameters")
    create.add_argument("--as-of", type=date.fromisoformat, default=date.today())
    create.add_argument("--environment", choices=["live", "test"], default="test")
    capture = sub.add_parser("capture", help="Capture using only the manifest's explicit environment key")
    capture.add_argument("--search-id")
    sub.add_parser("build", help="Normalize snapshots and author feasible, unlabeled cases offline")
    check = sub.add_parser("validate", help="Validate all references, hashes, coverage, and feasibility offline")
    check.add_argument("--require-unlabeled", action="store_true")
    sub.add_parser("export-selection", help="Persist native Leg/FlightSearchPreferences inputs for the notebook")
    sub.add_parser("review", help="Export the dataset for manual labeling offline")
    curate = sub.add_parser("curate", help="Build explicitly synthetic v2 tradeoff scenarios from frozen v1 anchors")
    curate.add_argument("--source", type=Path, default=SANDBOX / "data" / "v1")
    revision = sub.add_parser("revise-prompts", help="Remove traveler-prompt coaching, preserving original fixtures and label evidence")
    revision.add_argument("--source", type=Path, default=SANDBOX / "data" / "v2")
    leg_revision = sub.add_parser("leg-preferences", help="Add an explicit prefer_nonstop to every selection case leg")
    leg_revision.add_argument("--source", type=Path, default=SANDBOX / "data" / "v3")
    args = parser.parse_args()
    root = args.dataset.resolve()
    try:
        if args.command == "export-selection":
            from .selection_dataset import export_selection_cases, load_selection_cases
            path = export_selection_cases(root)
            _, native_cases = load_selection_cases(root)
            print(f"Saved {len(native_cases)} native cases to {path}")
        elif args.command == "leg-preferences":
            from .synthetic import add_leg_preferences
            print(json.dumps(add_leg_preferences(args.source.resolve(), root), indent=2))
        elif args.command == "revise-prompts":
            from .synthetic import revise_prompts
            print(json.dumps(revise_prompts(args.source.resolve(), root), indent=2))
        elif args.command == "curate":
            from .synthetic import build_counterfactuals
            print(json.dumps(build_counterfactuals(args.source.resolve(), root), indent=2))
        elif args.command == "manifest":
            if root.exists() and any(root.iterdir()):
                raise ValueError("Dataset directory is not empty; use a new version to refresh")
            plan = manifest(root.name, args.as_of, args.environment)
            _write(root / "manifest.json", plan.model_dump(mode="json"))
            print(f"Created {len(plan.searches)} {plan.environment} searches in {root}")
        elif args.command == "capture":
            if (root / "design.json").exists():
                raise ValueError("Synthetic scenarios are offline fixtures; capture into a separate provider dataset")
            from dotenv import load_dotenv
            from .capture import DuffelCaptureClient, capture_all
            plan = Manifest.model_validate_json((root / "manifest.json").read_text())
            load_dotenv(REPO / ".env")
            key = f"DUFFEL_{plan.environment.upper()}_API_KEY"
            token = os.environ.get(key)
            if not token:
                raise ValueError(f"{key} is required; environment fallback is disabled")

            async def run() -> dict:
                provider = DuffelCaptureClient(token)
                try:
                    return await capture_all(provider, plan, root, args.search_id)
                finally:
                    await provider.aclose()

            failures = asyncio.run(run())
            if failures:
                raise ValueError(f"Capture failed for: {', '.join(failures)}; see capture_errors/")
        elif args.command == "build":
            if (root / "cases.json").exists():
                raise ValueError("cases.json exists; preserve human labels and create a new dataset version to rebuild")
            plan = Manifest.model_validate_json((root / "manifest.json").read_text())
            sets, problems = [], []
            for search in plan.searches:
                try:
                    snapshot = Snapshot.model_validate_json((root / "snapshots" / f"{search.id}.json").read_text())
                    if snapshot.search != search or snapshot.environment != plan.environment:
                        raise ValueError("Snapshot differs from manifest")
                    candidate = candidate_set(snapshot)
                    path = root / "candidates" / f"{search.id}.json"
                    if path.exists():
                        if CandidateSet.model_validate_json(path.read_text()) != candidate:
                            raise ValueError("Frozen candidate set differs from snapshot; use a new dataset version")
                    else:
                        _write(path, candidate.model_dump(mode="json"))
                    sets.append(candidate)
                except (OSError, ValueError, KeyError, TypeError) as exc:
                    problems.append(f"{search.id}: {exc}")
            if problems:
                raise ValueError("Searches need capture or targeted replacement:\n" + "\n".join(problems))
            cases = author_cases(sets)
            report = validate(plan, sets, cases, require_unlabeled=True)
            _write(root / "cases.json", {"schema_version": 1, "cases": [c.model_dump(mode="json") for c in cases]})
            print(json.dumps(report, indent=2))
        else:
            plan, sets, cases = load(root)
            report = validate(plan, sets, cases, require_unlabeled=getattr(args, "require_unlabeled", False))
            synthetic = (root / "design.json").exists()
            if synthetic:
                from .synthetic import validate_design
                validate_design(root, plan, sets, cases)
            else:
                # Detect archive or normalization drift as well as input-file changes.
                for candidate in sets:
                    snapshot = Snapshot.model_validate_json((root / "snapshots" / f"{candidate.id}.json").read_text())
                    if snapshot.environment != plan.environment or candidate_set(snapshot) != candidate:
                        raise ValueError(f"Candidate set differs from archive: {candidate.id}")
            if args.command == "review":
                notice = (
                    "**SYNTHETIC COUNTERFACTUAL DATASET.** Routes, dates, traveler counts, cabins, "
                    "and price anchors come from v1. Offer prices, airlines, schedules, baggage, and "
                    "fare conditions are controlled fictional variants, not Duffel quotes. Capture "
                    "timestamps refer to the original anchors. See design.json for provenance.\n\n"
                ) if synthetic else ""
                (root / "REVIEW.md").write_text(notice + review(sets, cases), encoding="utf-8")
                print(f"Saved {root / 'REVIEW.md'}")
            else:
                print(json.dumps(report, indent=2))
    except (ValueError, OSError, KeyError, TypeError) as exc:
        parser.exit(1, f"{exc}\n")
