from datetime import date

from langchain.agents.middleware import ModelRequest
from langchain_core.language_models.fake_chat_models import FakeListChatModel

from travel_agent.agents.orchestrator import orchestrator_dynamic_prompt
from travel_agent.core.state import TripPhase


def test_prompt_refreshes_current_date_between_model_calls(monkeypatch):
    request = ModelRequest(
        model=FakeListChatModel(responses=["unused"]),
        messages=[],
        state={"phase": "intake"},
    )
    current_date = date(2026, 10, 23)

    class CurrentDate(date):
        @classmethod
        def today(cls):
            return current_date

    monkeypatch.setattr("travel_agent.agents.orchestrator.date", CurrentDate)
    first_prompt = orchestrator_dynamic_prompt.wrap_model_call(
        request, lambda updated: updated.system_message.content,
    )
    current_date = date(2026, 10, 24)
    next_prompt = orchestrator_dynamic_prompt.wrap_model_call(
        request, lambda updated: updated.system_message.content,
    )

    assert first_prompt.startswith("Current date for this turn: 2026-10-23.")
    assert next_prompt.startswith("Current date for this turn: 2026-10-24.")
    assert "2026-10-23" not in next_prompt


def test_flight_tool_is_only_exposed_in_flights_phase():
    import asyncio
    from types import SimpleNamespace
    from unittest.mock import AsyncMock

    from travel_agent.agents.orchestrator import flight_tools_for_phase

    async def exercise():
        for phase in TripPhase:
            request = SimpleNamespace(
                state={"phase": phase},
                tools=[SimpleNamespace(name="get_flights"), SimpleNamespace(name="update_trip_info")],
                override=lambda **kwargs: kwargs,
            )
            handler = AsyncMock()
            await flight_tools_for_phase.awrap_model_call(request, handler)
            names = {tool.name for tool in handler.await_args.args[0]["tools"]}
            assert ("get_flights" in names) == (phase == TripPhase.FLIGHTS)
            assert "update_trip_info" in names
    asyncio.run(exercise())
