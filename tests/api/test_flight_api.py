"""API integration tests use real workflow functions with fake providers/checkpoints."""

import asyncio
import importlib
from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest
from fastapi import HTTPException

from travel_agent.core.models import BestOffer, FlightSearchPreferences
from travel_agent.core.state import TripPhase
from travel_agent.flights.background import FlightSearchTasks
from tests.flight_fakes import leg, runtime


@pytest.fixture
def api(monkeypatch):
    monkeypatch.setenv("REDIS_URL", "redis://localhost:6379/0")
    return importlib.import_module("travel_agent.api.app")


def fake_request(rt):
    state = dict(rt.state)
    async def update(config, updates):
        assert config["configurable"]["thread_id"] == "user:thread"
        state.update(updates)
    agent = SimpleNamespace(
        aget_state=AsyncMock(side_effect=lambda config: SimpleNamespace(values=dict(state))),
        aupdate_state=AsyncMock(side_effect=update),
    )
    request = SimpleNamespace(app=SimpleNamespace(state=SimpleNamespace(agent=agent, resources=rt.context)))
    return request, state


def mock_database(api, monkeypatch):
    monkeypatch.setattr(api, "trip_for_thread", lambda user, thread: "trip" if user == "user" else None)
    monkeypatch.setattr(api, "save_current_trip_state", AsyncMock())
    monkeypatch.setattr(api, "reserve_token_budget", AsyncMock(return_value="reservation"))
    monkeypatch.setattr(api, "settle_token_budget", AsyncMock())


def test_direct_endpoint_uses_shared_workflow_and_settles_tokens(api, monkeypatch):
    mock_database(api, monkeypatch)
    async def exercise():
        coordinator = FlightSearchTasks()
        rt = runtime(coordinator=coordinator)
        request, state = fake_request(rt)
        preferences = FlightSearchPreferences(requirements="Prefer a short layover")
        response = await asyncio.wait_for(api.select_flights_from_preferences(
            "thread", api.FlightSelectionRequest(preferences=preferences), request, "user",
        ), timeout=2)
        assert response.thread_id == "thread"
        assert response.trip_id == "trip"
        assert "offer-1" in response.response
        assert state["legs"][0].offer.offer_id == "offer-1"
        assert state["flight_preferences"].requirements == preferences.requirements
        assert "flight_pipeline_metrics" not in state
        api.settle_token_budget.assert_awaited_once_with("user", "reservation", 16)
        metrics = await api.get_flight_metrics("thread", request, "user")
        assert metrics.metrics[0].input_tokens == 12
        await coordinator.close()
    asyncio.run(exercise())


@pytest.mark.parametrize("user,phase,status", [
    ("other", TripPhase.FLIGHTS, 404), ("user", TripPhase.RESEARCH, 409),
])
def test_direct_endpoint_enforces_ownership_and_phase(api, monkeypatch, user, phase, status):
    mock_database(api, monkeypatch)
    async def exercise():
        coordinator = FlightSearchTasks()
        rt = runtime(coordinator=coordinator)
        rt.state["phase"] = phase
        request, _ = fake_request(rt)
        with pytest.raises(HTTPException) as failure:
            await api.select_flights_from_preferences("thread", api.FlightSelectionRequest(), request, user)
        assert failure.value.status_code == status
        rt.context.duffel_client.search_one_way.assert_not_awaited()
        await coordinator.close()
    asyncio.run(exercise())


@pytest.mark.parametrize("changed", [False, True])
def test_background_publication_preserves_selection_and_rejects_stale_itineraries(api, monkeypatch, changed):
    mock_database(api, monkeypatch)
    async def exercise():
        coordinator = FlightSearchTasks()
        rt = runtime(coordinator=coordinator)
        request, state = fake_request(rt)
        key = "user:thread"
        config = {"configurable": {"thread_id": key}}
        async with coordinator.lock(key):
            api._start_background_flights(request, "user", "trip", config, state)
            task = coordinator._jobs[key][1]
            # Publication waits for this lock; awaiting search must still complete.
            await asyncio.wait_for(asyncio.shield(task), timeout=2)
            selected = BestOffer(offer_id="saved", price="200", currency="USD", reasoning="User selection")
            if changed:
                state["legs"] = [leg().model_copy(update={"destination": "JFK"})]
            else:
                state["legs"] = [state["legs"][0].model_copy(update={"offer": selected})]
        await asyncio.gather(*coordinator._publications)
        if changed:
            request.app.state.agent.aupdate_state.assert_not_awaited()
            assert state["legs"][0].flight_options == []
        else:
            assert state["legs"][0].offer == selected
            assert state["legs"][0].flight_options[0].id == "offer-1"
            api.save_current_trip_state.assert_awaited_once()
        await coordinator.close()
    asyncio.run(exercise())


def test_superseded_publication_with_identical_search_inputs_is_ignored(api, monkeypatch):
    mock_database(api, monkeypatch)
    async def exercise():
        coordinator = FlightSearchTasks()
        rt = runtime(coordinator=coordinator)
        request, state = fake_request(rt)
        config = {"configurable": {"thread_id": "user:thread"}}
        async with coordinator.lock("user:thread"):
            api._start_background_flights(request, "user", "trip", config, state)
            await coordinator._jobs["user:thread"][1]
            coordinator.forget("user:thread")
        await asyncio.gather(*coordinator._publications)
        request.app.state.agent.aupdate_state.assert_not_awaited()
        await coordinator.close()
    asyncio.run(exercise())


def test_direct_endpoint_rejects_unknown_connection_preference_before_spending_tokens(api, monkeypatch):
    mock_database(api, monkeypatch)
    async def exercise():
        coordinator = FlightSearchTasks()
        rt = runtime(legs=[leg(prefer_nonstop=None)], coordinator=coordinator)
        request, _ = fake_request(rt)
        with pytest.raises(HTTPException) as failure:
            await api.select_flights_from_preferences(
                "thread", api.FlightSelectionRequest(), request, "user",
            )
        assert failure.value.status_code == 409
        assert "prefer_nonstop" in failure.value.detail
        api.reserve_token_budget.assert_not_awaited()
        rt.context.duffel_client.search_one_way.assert_not_awaited()
        request.app.state.agent.aupdate_state.assert_not_awaited()
        await coordinator.close()
    asyncio.run(exercise())
