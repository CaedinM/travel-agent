"""Explicit environment-specific capture. Offline dataset code never imports this module."""
from __future__ import annotations

import asyncio
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Protocol

import httpx

from .models import Manifest, Search, Snapshot
from .offers import Archive, normalize, sample
from .storage import write_json


class Provider(Protocol):
    async def search(self, search: Search) -> dict[str, Any]: ...
    async def details(self, offer_id: str) -> dict[str, Any]: ...


class DuffelCaptureClient:
    def __init__(self, token: str) -> None:
        if not token.strip():
            raise ValueError("The explicitly selected Duffel environment key is required")
        self.client = httpx.AsyncClient(
            base_url="https://api.duffel.com", timeout=30,
            headers={"Authorization": f"Bearer {token}", "Duffel-Version": "v2", "Accept": "application/json"},
        )

    async def search(self, search: Search) -> dict[str, Any]:
        response = await self.client.post("/air/offer_requests", params={"return_offers": "true", "supplier_timeout": "10000"}, json={"data": {
            "slices": [search.leg.model_dump(mode="json")],
            "passengers": [{"type": "adult"} for _ in range(search.travelers)],
            "cabin_class": search.cabin_class, "max_connections": search.max_connections,
        }})
        response.raise_for_status()
        return response.json()["data"]

    async def details(self, offer_id: str) -> dict[str, Any]:
        response = await self.client.get(f"/air/offers/{offer_id}", params={"return_available_services": "true"})
        response.raise_for_status()
        return response.json()["data"]

    async def aclose(self) -> None:
        await self.client.aclose()


def error_summary(exc: Exception) -> str:
    # Never persist response bodies, request headers, or URLs containing credentials.
    if isinstance(exc, httpx.HTTPStatusError):
        return f"Duffel HTTP {exc.response.status_code}"
    if isinstance(exc, httpx.TimeoutException):
        return "Duffel request timed out"
    if isinstance(exc, httpx.HTTPError):
        return "Duffel transport error"
    return f"Invalid provider response ({type(exc).__name__})"


async def capture_one(provider: Provider, search: Search, environment: str) -> Snapshot:
    raw = await provider.search(search)
    if raw.get("live_mode") is not (environment == "live"):
        raise ValueError(f"Rejected response: live_mode does not match {environment}")
    archive = Archive()
    response = archive.response(raw)
    initial = [normalize(o, search, details_ok=False) for o in response["offers"]]
    selected = sample(initial)
    details, errors = {}, {}
    for offer in selected:
        try:
            detail = await provider.details(offer.offer_id)
            if detail.get("id") != offer.offer_id:
                raise ValueError("Offer detail ID mismatch")
            if "live_mode" in detail and detail["live_mode"] is not (environment == "live"):
                raise ValueError("Rejected mismatched offer-detail environment")
            details[offer.offer_id] = archive.offer(detail)
        except (httpx.HTTPError, ValueError, KeyError, TypeError) as exc:
            errors[offer.offer_id] = error_summary(exc)
    return Snapshot(
        search=search, captured_at=datetime.now(timezone.utc).isoformat(), environment=environment,
        offer_request_id=response["id"], response=response, details=details,
        detail_errors=errors, selected_offer_ids=[o.offer_id for o in selected],
    )


async def capture_all(provider: Provider, manifest: Manifest, root: Path, only: str | None = None) -> dict[str, str]:
    """Resume missing searches; existing successful snapshots are immutable."""
    failures = {}
    searches = [s for s in manifest.searches if only is None or s.id == only]
    if not searches:
        raise ValueError(f"Unknown search: {only}")
    for search in searches:
        path = root / "snapshots" / f"{search.id}.json"
        if path.exists():
            snapshot = Snapshot.model_validate_json(path.read_text())
            if snapshot.search != search or snapshot.environment != manifest.environment:
                raise ValueError(f"Existing snapshot differs from manifest: {search.id}")
            print(f"{search.id}: using frozen snapshot", flush=True)
            continue
        print(f"{search.id}: capturing offers", flush=True)
        for attempt in range(3):
            try:
                snapshot = await capture_one(provider, search, manifest.environment)
                write_json(path, snapshot.model_dump(mode="json"))
                failure_path = root / "capture_errors" / f"{search.id}.json"
                failure_path.unlink(missing_ok=True)
                print(f"{search.id}: archived {len(snapshot.response['offers'])} offers; selected {len(snapshot.selected_offer_ids)}", flush=True)
                break
            except (httpx.HTTPError, ValueError, KeyError, TypeError) as exc:
                if isinstance(exc, httpx.HTTPStatusError) and exc.response.status_code in {429, 500, 502, 503, 504} and attempt < 2:
                    await asyncio.sleep(attempt + 1)
                    continue
                if isinstance(exc, (httpx.TimeoutException, httpx.TransportError)) and attempt < 2:
                    await asyncio.sleep(attempt + 1)
                    continue
                failures[search.id] = error_summary(exc)
                write_json(root / "capture_errors" / f"{search.id}.json", {
                    "search_id": search.id, "error": failures[search.id],
                    "live_mode_rejected": isinstance(exc, ValueError) and "live_mode" in str(exc),
                })
                print(f"{search.id}: capture failed ({failures[search.id]})", flush=True)
                break
    return failures
