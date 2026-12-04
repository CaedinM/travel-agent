import asyncio
import json
from types import SimpleNamespace
from unittest.mock import AsyncMock

import httpx
import pytest

from travel_agent.core.models import BestOffer, FlightOffer, FlightSearchPreferences, Leg, LegInput
from travel_agent.core.state import TripPhase, TripSnapshot
from travel_agent.flights.background import FlightSearchTasks, collect_selection_measurements
from travel_agent.tools import trip
from tests.flight_fakes import leg, offer, runtime, selector


def test_search_preserves_all_raw_offers_and_optional_filters():
    client = SimpleNamespace(search_one_way=AsyncMock(return_value={
        "id": "request-1", "offers": [offer(f"offer-{i}").model_dump() for i in range(60)],
    }))
    preferences = FlightSearchPreferences(cabin_class="business")
    result = asyncio.run(trip.search_flights(leg(), client=client, travelers=2, preferences=preferences))
    assert len(result.flight_options) == 60
    assert result.flight_options[0].model_extra["provider_extension"] == {"keep": True}
    assert result.flight_options[0].offer_request_id == "request-1"
    client.search_one_way.assert_awaited_once_with(
        origin="SFO", destination="LAX", departure_date="2027-05-10", travelers=2, preferences=preferences,
    )


def test_search_reuses_matching_options_but_refreshes_search_input_changes():
    async def exercise():
        rt = runtime()
        client = rt.context.duffel_client
        result = await trip.search_flights(leg(), client=client, travelers=2)
        assert await trip.search_flights(result, client=client, travelers=2) is result
        await trip.search_flights(result, client=client, travelers=2,
                                  preferences=FlightSearchPreferences(requirements="Prefer a short layover"))
        await trip.search_flights(result.model_copy(update={"prefer_nonstop": True}), client=client, travelers=2)
        assert client.search_one_way.await_count == 1
        await trip.search_flights(result, client=client, travelers=3)
        await trip.search_flights(result, client=client, travelers=2,
                                  preferences=FlightSearchPreferences(cabin_class="business"))
        assert client.search_one_way.await_count == 3
        expired = result.model_copy(update={"flight_options": [offer(expires_at="2000-01-01T00:00:00Z")]})
        await trip.search_flights(expired, client=client, travelers=2)
        assert client.search_one_way.await_count == 4
        await trip.search_flights(result.model_copy(update={"destination": "JFK"}), client=client, travelers=2)
        await trip.search_flights(result.model_copy(update={"departure_date": "2027-05-12"}), client=client, travelers=2)
        assert client.search_one_way.await_count == 6
    asyncio.run(exercise())


def test_selector_receives_all_eligible_offers_and_natural_language():
    model, structured = selector()
    preferences = FlightSearchPreferences(requirements="Pay up to $100 more to avoid a long layover")
    with collect_selection_measurements() as measurements:
        result = asyncio.run(trip.select_flight(
            leg(flight_options=[offer(), *[offer(str(i)) for i in range(60)]]), preferences,
            client=object(), selector_model=model,
        ))
    assert result.offer_id == "offer-1"
    payload = json.loads(structured.ainvoke.await_args.args[0][1].content)
    assert payload["traveller_preferences"]["requirements"] == preferences.requirements
    assert len(payload["eligible_candidates"]) == 61
    assert measurements.metrics[0].input_tokens == 12
    assert measurements.metrics[0].output_tokens == 4


@pytest.mark.parametrize("prefer_nonstop", [False, True])
def test_selection_respects_leg_preference_and_keeps_connecting_alternatives(prefer_nonstop):
    connection = offer("connecting").model_dump()
    connection["slices"][0]["segments"].append({
        **connection["slices"][0]["segments"][0],
        "departing_at": "2027-05-10T13:00:00", "arriving_at": "2027-05-10T15:00:00",
    })
    connection["slices"][0]["duration"] = "PT5H"
    options = [FlightOffer.model_validate(connection), offer("nonstop", total_amount="400.00")]
    model, structured = selector("nonstop" if prefer_nonstop else "connecting")
    selected = asyncio.run(trip.select_flight(
        leg(prefer_nonstop=prefer_nonstop, flight_options=options), FlightSearchPreferences(),
        client=object(), selector_model=model,
    ))
    payload = json.loads(structured.ainvoke.await_args.args[0][1].content)
    assert payload["prefer_nonstop"] is prefer_nonstop
    assert {o["offer_id"] for o in payload["eligible_candidates"]} == (
        {"nonstop"} if prefer_nonstop else {"nonstop", "connecting"}
    )
    assert [o["offer_id"] for o in payload["connecting_alternatives"]] == (["connecting"] if prefer_nonstop else [])
    assert selected.offer_id == ("nonstop" if prefer_nonstop else "connecting")


@pytest.mark.parametrize("identifier,valid", [("invented", True), ("offer-1", False)])
def test_invalid_model_results_still_account_for_tokens(identifier, valid):
    model, _ = selector(identifier, decision=valid)
    with collect_selection_measurements() as measurements, pytest.raises(ValueError):
        asyncio.run(trip.select_flight(leg(flight_options=[offer()]), FlightSearchPreferences(),
                                      client=object(), selector_model=model))
    assert measurements.metrics[0].input_tokens == 12
    assert measurements.metrics[0].error == "selection_failed"


def test_oversized_input_fails_without_truncating_or_calling_model(monkeypatch):
    model, structured = selector()
    monkeypatch.setattr(trip, "FLIGHT_SELECTION_MAX_INPUT_TOKENS", 10)
    with pytest.raises(ValueError, match="input limit"):
        asyncio.run(trip.select_flight(leg(flight_options=[offer()]), FlightSearchPreferences(),
                                      client=object(), selector_model=model))
    structured.ainvoke.assert_not_awaited()


def test_expired_offers_are_never_sent_to_model():
    model, structured = selector()
    asyncio.run(trip.select_flight(
        leg(flight_options=[offer(), offer("expired", expires_at="2000-01-01T00:00:00Z")]),
        FlightSearchPreferences(), client=object(), selector_model=model,
    ))
    payload = json.loads(structured.ainvoke.await_args.args[0][1].content)
    assert [option["offer_id"] for option in payload["eligible_candidates"]] == ["offer-1"]


def test_baggage_enrichment_uses_every_candidate():
    model, _ = selector()
    client = SimpleNamespace(get_offer=AsyncMock(return_value=offer().model_dump()))
    result = asyncio.run(trip.select_flight(
        leg(flight_options=[offer(), *[offer(str(i)) for i in range(15)]]),
        FlightSearchPreferences(checked_bags_per_traveler=1, require_included_checked_bags=True),
        client=client, selector_model=model,
    ))
    assert client.get_offer.await_count == 16
    assert result.included_checked_baggage == "1 checked bag included per passenger"


@pytest.mark.parametrize("failure", ["search", "selection", "empty"])
def test_get_flights_preserves_partial_success_and_runs_sequentially(monkeypatch, failure):
    async def exercise():
        rt = runtime(legs=[leg(), Leg(origin="LAX", destination="SFO", departure_date="2027-05-12", prefer_nonstop=False)])
        events = []
        async def search(leg, **kwargs):
            events.append("search:" + leg.origin)
            await asyncio.sleep(0)
            if leg.origin == "LAX" and failure == "search":
                raise httpx.ReadTimeout("provider unavailable")
            options = [] if leg.origin == "LAX" and failure == "empty" else [offer()]
            return leg.model_copy(update={"flight_options": options})
        original_select = trip.select_flight
        async def select(leg, preferences, **kwargs):
            events.append("select:" + leg.origin)
            if leg.origin == "LAX" and failure == "selection":
                raise ValueError("invalid selection")
            return await original_select(leg, preferences, **kwargs)
        monkeypatch.setattr(trip, "search_flights", search)
        monkeypatch.setattr(trip, "select_flight", select)
        result = await trip.get_flights.coroutine(rt)
        assert result.update["legs"][0].offer.offer_id == "offer-1"
        assert result.update["legs"][1].offer is None
        assert "Problems:" in result.update["messages"][0].content
        assert events[:3] == ["search:SFO", "select:SFO", "search:LAX"]
        assert "flight_pipeline_metrics" not in result.update
    asyncio.run(exercise())


def test_get_flights_waits_for_background_search_and_reuses_selected_legs():
    async def exercise():
        coordinator = FlightSearchTasks()
        preferences = FlightSearchPreferences()
        rt = runtime(preferences=preferences, coordinator=coordinator)
        coordinator.start("user:thread", legs=rt.state["legs"],
                          client=rt.context.duffel_client, travelers=2)
        result = await trip.get_flights.coroutine(rt)
        assert rt.context.duffel_client.search_one_way.await_count == 1
        rt.state.update(result.update)
        rt.context.flight_selector_model.with_structured_output = lambda *args, **kwargs: pytest.fail("must reuse selection")
        result = await trip.get_flights.coroutine(rt)
        assert result.update["legs"][0].offer.offer_id == "offer-1"
        assert rt.context.duffel_client.search_one_way.await_count == 1
        await coordinator.close()
    asyncio.run(exercise())


def test_get_flights_rejects_other_phases():
    rt = runtime()
    rt.state["phase"] = TripPhase.RESEARCH
    result = asyncio.run(trip.get_flights.coroutine(rt))
    assert "flights phase" in result
    rt.context.duffel_client.search_one_way.assert_not_awaited()


def test_legacy_state_and_planner_schema():
    snapshot = TripSnapshot(legs=[leg().model_dump()], flight_preferences={})
    assert snapshot.legs[0].flight_options == []
    assert snapshot.flight_preferences.requirements is None
    assert set(LegInput.model_fields) == {"origin", "destination", "departure_date", "prefer_nonstop"}
    assert "flight_options" not in json.dumps(trip.set_trip_legs.tool_call_schema.model_json_schema())
    assert "flight_pipeline_metrics" not in TripSnapshot.model_fields


def test_background_jobs_are_sequential_cancellable_and_tenant_scoped(monkeypatch):
    async def exercise():
        coordinator = FlightSearchTasks()
        gate = asyncio.Event()
        events = []
        async def search(leg, **kwargs):
            events.append(leg.destination)
            await gate.wait()
            return leg
        monkeypatch.setattr(trip, "search_flights", search)
        legs = [leg(), Leg(origin="LAX", destination="JFK", departure_date="2027-05-12")]
        first = coordinator.start("a:thread", legs=legs, client=object(), travelers=1)
        assert coordinator.start("a:thread", legs=legs, client=object(), travelers=1) is first
        other = coordinator.start("b:thread", legs=[leg()], client=object(), travelers=1)
        await asyncio.sleep(0)
        assert events == ["LAX", "LAX"]
        changed = coordinator.start("a:thread", legs=[leg()], client=object(), travelers=2)
        await asyncio.sleep(0)
        assert first.cancelled()
        gate.set()
        await changed
        await other
        assert "JFK" not in events
        assert coordinator.lock("a:thread") is not coordinator.lock("b:thread")
        await coordinator.close()
    asyncio.run(exercise())


def test_get_flights_command_updates_real_graph_without_leaking_candidate_messages():
    from langchain.messages import AIMessage, ToolMessage
    from langgraph.graph import END, START, StateGraph
    from langgraph.prebuilt import ToolNode

    from travel_agent.core.models import Resources
    from travel_agent.core.state import TripState

    async def exercise():
        coordinator = FlightSearchTasks()
        rt = runtime(coordinator=coordinator)
        graph = StateGraph(TripState, context_schema=Resources)
        graph.add_node("tools", ToolNode([trip.get_flights]))
        graph.add_edge(START, "tools")
        graph.add_edge("tools", END)
        state = {**rt.state, "messages": [AIMessage(content="", tool_calls=[{
            "name": "get_flights", "args": {"flight_preferences": {"requirements": "Avoid long layovers"}},
            "id": "test-call", "type": "tool_call",
        }])]}
        result = await graph.compile().ainvoke(state, config=rt.config, context=Resources(
            duffel_client=rt.context.duffel_client,
            flight_selector_model=rt.context.flight_selector_model, flight_searches=coordinator,
        ))
        assert result["legs"][0].offer.offer_id == "offer-1"
        assert len(result["messages"]) == 2
        assert isinstance(result["messages"][-1], ToolMessage)
        assert "provider_extension" not in result["messages"][-1].content
        assert "eligible_candidates" not in result["messages"][-1].content
        await coordinator.close()
    asyncio.run(exercise())


def test_unknown_leg_preference_blocks_tool_before_search_or_selection():
    rt = runtime(legs=[leg(prefer_nonstop=None)])
    result = asyncio.run(trip.get_flights.coroutine(rt))
    assert isinstance(result, str) and "set_trip_legs" in result
    rt.context.duffel_client.search_one_way.assert_not_awaited()


def test_low_level_selection_also_requires_saved_leg_preference():
    model, structured = selector()
    with pytest.raises(ValueError, match="prefer_nonstop"):
        asyncio.run(trip.select_flight(
            leg(prefer_nonstop=None, flight_options=[offer()]), FlightSearchPreferences(),
            client=object(), selector_model=model,
        ))
    structured.ainvoke.assert_not_awaited()


@pytest.mark.parametrize("answer", [False, True])
def test_explicit_leg_answer_allows_selection_and_is_preserved(answer):
    rt = runtime(legs=[leg(prefer_nonstop=answer)])
    result = asyncio.run(trip.get_flights.coroutine(rt))
    assert result.update["legs"][0].offer.offer_id == "offer-1"
    assert result.update["legs"][0].prefer_nonstop is answer


def test_changed_airline_preference_reuses_saved_leg_answer():
    rt = runtime(legs=[leg(prefer_nonstop=True)])
    result = asyncio.run(trip.get_flights.coroutine(
        rt, flight_preferences=FlightSearchPreferences(preferred_airline_iata_codes=["UA"]),
    ))
    assert result.update["legs"][0].prefer_nonstop is True
    assert result.update["legs"][0].offer.offer_id == "offer-1"


def test_prefetch_without_answer_is_reused_after_answer_is_saved():
    async def exercise():
        coordinator = FlightSearchTasks()
        rt = runtime(legs=[leg(prefer_nonstop=None)], coordinator=coordinator)
        await coordinator.start("user:thread", legs=rt.state["legs"], client=rt.context.duffel_client, travelers=2)
        rt.state["legs"] = [rt.state["legs"][0].model_copy(update={"prefer_nonstop": True})]
        result = await trip.get_flights.coroutine(rt)
        assert rt.context.duffel_client.search_one_way.await_count == 1
        assert result.update["legs"][0].prefer_nonstop is True
        assert result.update["legs"][0].offer is not None
        await coordinator.close()
    asyncio.run(exercise())


def test_setting_leg_preference_preserves_search_and_invalidates_only_changed_selection():
    saved = leg(prefer_nonstop=False, flight_options=[offer()], offer=BestOffer(offer_id="old", price="100", currency="USD", reasoning="old"))
    rt = runtime(legs=[saved])
    changed = trip.set_trip_legs.func(rt, [LegInput(origin="SFO", destination="LAX", departure_date="2027-05-10", prefer_nonstop=True)])
    updated = changed.update["legs"][0]
    assert updated.prefer_nonstop is True and updated.offer is None
    assert updated.flight_options == saved.flight_options
    unchanged = trip.set_trip_legs.func(rt, [LegInput(origin="SFO", destination="LAX", departure_date="2027-05-10")])
    assert unchanged.update["legs"][0] == saved


def test_nonstop_leg_with_only_connections_requires_user_revision():
    connection = offer("connecting").model_dump()
    connection["slices"][0]["segments"].append(connection["slices"][0]["segments"][0].copy())
    model, structured = selector("connecting")
    flight_leg = leg(prefer_nonstop=True, flight_options=[FlightOffer.model_validate(connection)])
    with pytest.raises(ValueError, match="No eligible nonstop"):
        asyncio.run(trip.select_flight(flight_leg, FlightSearchPreferences(), client=object(), selector_model=model))
    structured.ainvoke.assert_not_awaited()
    assert flight_leg.flight_options[0].id == "connecting"


def test_selector_cannot_return_a_connecting_alternative_for_a_nonstop_leg():
    connection = offer("connecting").model_dump()
    connection["slices"][0]["segments"].append(connection["slices"][0]["segments"][0].copy())
    model, _ = selector("connecting")
    with pytest.raises(ValueError, match="outside the eligible"):
        asyncio.run(trip.select_flight(
            leg(prefer_nonstop=True, flight_options=[FlightOffer.model_validate(connection), offer()]),
            FlightSearchPreferences(), client=object(), selector_model=model,
        ))


def test_nonstop_leg_never_reuses_a_cached_connecting_selection():
    async def exercise():
        rt = runtime(legs=[leg(prefer_nonstop=True)], preferences=FlightSearchPreferences())
        searched = await trip.search_flights(rt.state["legs"][0], client=rt.context.duffel_client, travelers=2)
        rt.state["legs"] = [searched.model_copy(update={"offer": BestOffer(
            offer_id="old-connection", price="50", currency="USD", reasoning="old", stops=1,
        )})]
        result = await trip.get_flights.coroutine(rt)
        assert result.update["legs"][0].offer.offer_id == "offer-1"
        assert rt.context.duffel_client.search_one_way.await_count == 1
    asyncio.run(exercise())


def test_orchestrator_tools_save_each_leg_answer_into_graph_state_before_selection():
    from langchain.messages import AIMessage
    from langgraph.graph import END, START, StateGraph
    from langgraph.prebuilt import ToolNode
    from travel_agent.core.models import Resources
    from travel_agent.core.state import TripState

    async def exercise():
        rt = runtime(legs=[leg(prefer_nonstop=None)])
        graph = StateGraph(TripState, context_schema=Resources)
        graph.add_node("save", ToolNode([trip.set_trip_legs]))

        def request_selection(state):
            assert state["legs"][0].prefer_nonstop is True
            return {"messages": [AIMessage(content="", tool_calls=[{
                "name": "get_flights", "args": {}, "id": "select", "type": "tool_call",
            }])]}

        graph.add_node("request_selection", request_selection)
        graph.add_node("select", ToolNode([trip.get_flights]))
        graph.add_edge(START, "save")
        graph.add_edge("save", "request_selection")
        graph.add_edge("request_selection", "select")
        graph.add_edge("select", END)
        result = await graph.compile().ainvoke({
            **rt.state, "messages": [AIMessage(content="", tool_calls=[{
                "name": "set_trip_legs", "args": {"legs": [{
                    "origin": "SFO", "destination": "LAX", "departure_date": "2027-05-10", "prefer_nonstop": True,
                }]}, "id": "save", "type": "tool_call",
            }])],
        }, config=rt.config, context=Resources(
            duffel_client=rt.context.duffel_client, flight_selector_model=rt.context.flight_selector_model,
        ))
        assert result["legs"][0].prefer_nonstop is True
        assert result["legs"][0].offer.stops == 0
    asyncio.run(exercise())
