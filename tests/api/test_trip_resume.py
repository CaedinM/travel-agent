import asyncio
import importlib
import json
from datetime import date, timedelta
from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest
from langchain_core.language_models.fake_chat_models import FakeMessagesListChatModel
from langchain_core.messages import AIMessage, BaseMessage
from pydantic import Field

from travel_agent.agents import orchestrator
from travel_agent.core.models import Resources
from travel_agent.flights.background import FlightSearchTasks


class RecordingChatModel(FakeMessagesListChatModel):
    received: list[list[BaseMessage]] = Field(default_factory=list)

    def bind_tools(self, tools, **kwargs):
        return self

    def _generate(self, messages, *args, **kwargs):
        self.received.append(messages)
        return super()._generate(messages, *args, **kwargs)


@pytest.mark.parametrize("resume_first", [True, False])
def test_resumed_trip_is_visible_to_model_and_tools(monkeypatch, resume_first):
    monkeypatch.setenv("REDIS_URL", "redis://localhost:6379/0")
    api = importlib.import_module("travel_agent.api.app")
    departure, returning = ((date.today() + timedelta(days=days)).isoformat() for days in (7, 14))
    offer = {
        "offer_id": "saved", "price": "350.00", "currency": "USD",
        "reasoning": "selector-only", "stops": 0,
    }
    saved_trip = {
        "phase": "flights",
        "origin": "SFO",
        "departure_date": departure,
        "return_date": returning,
        "travelers": 2,
        "budget": "900 USD total",
        "flight_preferences": {"requirements": "Avoid early departures"},
        "flights_confirmed": False,
        "legs": [
            {"origin": "SFO", "destination": "LHR", "departure_date": departure,
             "prefer_nonstop": True, "offer": offer, "flight_options": [{"id": "raw-duffel-offer"}]},
            {"origin": "LHR", "destination": "SFO", "departure_date": returning,
             "prefer_nonstop": False, "offer": offer},
        ],
        "messages": ["old conversation"],
    }
    model = RecordingChatModel(responses=[
        AIMessage(content="", tool_calls=[{"name": "confirm_flights", "args": {}, "id": "confirm"}]),
        AIMessage(content="Your flights are confirmed."),
    ])
    monkeypatch.setattr(orchestrator, "LLM", model)
    monkeypatch.setattr(api, "load_trip_state", lambda user, trip: saved_trip)
    monkeypatch.setattr(api, "create_resumed_thread", lambda user, trip, thread: True)
    monkeypatch.setattr(api, "trip_for_thread", lambda user, thread: "trip")
    monkeypatch.setattr(api, "reserve_token_budget", AsyncMock(return_value="reservation"))
    monkeypatch.setattr(api, "settle_token_budget", AsyncMock())
    monkeypatch.setattr(api, "save_current_trip_state", AsyncMock())

    async def exercise():
        agent = orchestrator.build_orchestrator_agent()
        resources = Resources(flight_searches=FlightSearchTasks())
        request = SimpleNamespace(app=SimpleNamespace(state=SimpleNamespace(agent=agent, resources=resources)))
        message = "I accept the flights we picked."
        if resume_first:
            resumed = await api.resume_trip("trip", request, "user")
            payload = api.ChatRequest(message=message, thread_id=resumed.thread_id)
        else:
            payload = api.ChatRequest(message=message, trip_id="trip")
        response = await api.chat(payload, request, "user")
        assert response.response == "Your flights are confirmed."
        assert response.trip_id == "trip"
        await resources.flight_searches.close()

    asyncio.run(exercise())

    first_call, next_call = model.received
    assert [msg.content for msg in first_call[1:]] == ["I accept the flights we picked."]
    first_prompt, next_prompt = first_call[0].content, next_call[0].content
    assert "## Current phase: flights" in first_prompt
    assert "## Current phase: accommodations" in next_prompt
    assert "raw-duffel-offer" not in first_prompt
    assert "selector-only" not in first_prompt
    assert "old conversation" not in first_prompt

    first_facts, next_facts = (
        json.loads(prompt.split("## Current TripState\n", 1)[1])
        for prompt in (first_prompt, next_prompt)
    )
    for field in ("origin", "departure_date", "return_date", "travelers", "budget"):
        assert first_facts[field] == saved_trip[field]
    assert first_facts["flight_preferences"]["requirements"] == "Avoid early departures"
    assert [leg["destination"] for leg in first_facts["legs"]] == ["LHR", "SFO"]
    assert [leg["prefer_nonstop"] for leg in first_facts["legs"]] == [True, False]
    assert first_facts["legs"][0]["offer"]["price"] == "350.00"
    assert first_facts["flights_confirmed"] is False
    assert next_facts["flights_confirmed"] is True
