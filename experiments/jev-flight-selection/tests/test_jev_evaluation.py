"""Native Jev protocol, shared filter parity, metrics, and notebook execution."""
import ast
import asyncio
import functools
import json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import AsyncMock

import httpx
import pytest

from travel_agent.flights.flight_selector import FlightSelectionDecision
from travel_agent.tools.trip import select_flight
from jev_dataset.evaluation import summarize_results
from jev_dataset.jev_evaluation import JEV_ENDPOINT, prepare_jev_request, run_jev_evaluation
from jev_dataset.models import digest
from jev_dataset.selection_dataset import load_selection_cases

SANDBOX = Path(__file__).resolve().parents[1]
DATASET = SANDBOX / 'data/v4'


def async_test(function):
    @functools.wraps(function)
    def wrapped(*args, **kwargs):
        return asyncio.run(function(*args, **kwargs))
    return wrapped


def response_payload(request):
    identifiers = list(request['questions']['selected_flight']['criteria'])
    return {
        'model': 'jev-1.14.0',
        'answers': {'selected_flight': {
            'type': 'choice', 'choice': identifiers[0], 'confidence': .9,
            'probabilities': {identifier: float(index == 0) for index, identifier in enumerate(identifiers)},
        }},
        'usage': {'input_tokens': 101, 'output_tokens': 11},
    }


@async_test
async def test_all_cases_match_production_eligibility_and_have_no_duplicate_candidates():
    _, cases = load_selection_cases(DATASET)
    for case in cases:
        request, eligible = prepare_jev_request(case, 'jev-1.14.0')
        structured = SimpleNamespace(ainvoke=AsyncMock(return_value={
            'parsed': FlightSelectionDecision(offer_id=eligible[0].offer_id, tradeoff_explanation='Mocked.'),
        }))
        model = SimpleNamespace(get_num_tokens_from_messages=lambda messages: 100,
            with_structured_output=lambda *args, **kwargs: structured)
        await select_flight(case.leg, case.flight_preferences, client=None, selector_model=model, refresh_baggage=False)
        production = json.loads(structured.ainvoke.await_args.args[0][1].content)
        assert list(request['questions']) == ['selected_flight']
        assert list(request['questions']['selected_flight']['criteria'].values()) == production['eligible_candidates']
        assert request['state']['connecting_alternatives'] == production['connecting_alternatives']
        assert request['state']['traveller_preferences'] == production['traveller_preferences']
        # Candidate facts live in criteria, never duplicated in state or instructions.
        assert 'eligible_candidates' not in request['state']
        assert len(request['questions']['selected_flight']['criteria']) == len(eligible)
        encoded = json.dumps(request)
        assert 'optimal_offer_id' not in encoded and 'human_label_notes' not in encoded
        assert 'Assistant-proposed' not in encoded
        for facts in request['questions']['selected_flight']['criteria'].values():
            assert encoded.count(json.dumps(facts)) == 1


@async_test
async def test_sequential_repeats_incremental_failure_and_usage(tmp_path):
    _, cases = load_selection_cases(DATASET)
    requests = []
    async def handler(request):
        assert str(request.url) == JEV_ENDPOINT
        requests.append(json.loads(request.content))
        if len(requests) > 1:
            files = list(tmp_path.glob('*/results.json'))
            assert len(json.loads(files[0].read_text())['results']) == len(requests) - 1
        if len(requests) == 2:
            return httpx.Response(429, json={'detail': 'Rate limited'})
        return httpx.Response(200, json=response_payload(requests[-1]))
    async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
        rows, directory = await run_jev_evaluation(DATASET, client, output_root=tmp_path,
            case_ids=[case.id for case in cases[:2]], repeats=2, progress=False)
    assert len(requests) == len(rows) == 4  # No hidden retries.
    assert [row['repeat'] for row in rows] == [1, 1, 2, 2]
    assert [row['status'] for row in rows] == ['ok', 'error', 'ok', 'ok']
    assert rows[1]['input_tokens'] is None and rows[1]['is_match'] is False
    for row in (rows[0], rows[2], rows[3]):
        assert (row['input_tokens'], row['output_tokens'], row['total_tokens']) == (101, 11, 112)
        assert row['selected_offer']['reasoning'] is None
        assert row['confidence'] == .9
        assert row['selection_latency_ms'] >= 0
    summary = summarize_results(rows)
    assert summary['total_tokens_known_total'] == 336
    assert summary['total_tokens_missing_calls'] == 1
    assert summary['accuracy'] == sum(row['is_match'] for row in rows) / 4
    saved = json.loads((directory / 'results.json').read_text())
    assert saved['run']['jev_instructions_hash'] == digest(requests[0]['questions']['selected_flight']['instructions'])
    assert len(saved['results']) == 4


@pytest.mark.parametrize('problem', ['foreign_id', 'bad_sum', 'nan', 'bad_model', 'missing_usage', 'malformed_json', 'timeout'])
@async_test
async def test_invalid_response_is_visible_and_retains_reported_usage(tmp_path, problem):
    _, cases = load_selection_cases(DATASET)
    async def handler(request):
        payload = response_payload(json.loads(request.content))
        if problem == 'timeout':
            raise httpx.ReadTimeout('Simulated timeout', request=request)
        if problem == 'malformed_json':
            return httpx.Response(200, text='not JSON')
        if problem == 'foreign_id':
            payload['answers']['selected_flight']['choice'] = 'offer-from-another-set'
        if problem == 'bad_sum':
            payload['answers']['selected_flight']['probabilities'] = dict.fromkeys(payload['answers']['selected_flight']['probabilities'], 0.0)
        if problem == 'nan':
            payload['answers']['selected_flight']['confidence'] = 'NaN'
        if problem == 'bad_model':
            payload['model'] = None
        if problem == 'missing_usage':
            del payload['usage']
        return httpx.Response(200, json=payload)
    async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
        rows, _ = await run_jev_evaluation(DATASET, client, output_root=tmp_path, case_ids=[cases[0].id], progress=False)
    row = rows[0]
    if problem == 'missing_usage':
        assert row['status'] == 'ok' and row['total_tokens'] is None
        assert summarize_results(rows)['total_tokens_known_total'] is None
    else:
        assert row['status'] == 'error' and row['is_match'] is False
        assert row['error_type']
        if problem not in ('malformed_json', 'timeout'):
            assert row['total_tokens'] == 112


@async_test
async def test_nonstop_with_only_connections_fails_before_http(tmp_path):
    _, cases = load_selection_cases(DATASET)
    case = next(case for case in cases if case.leg.prefer_nonstop)
    request, _ = prepare_jev_request(case, 'jev-1.14.0')
    connections = {option['offer_id'] for option in request['state']['connecting_alternatives']}
    case.leg.flight_options = [offer for offer in case.leg.flight_options if offer.id in connections]
    with pytest.raises(ValueError, match='No eligible nonstop'):
        prepare_jev_request(case, 'jev-1.14.0')


@async_test
async def test_notebook_all_cells_with_mock_transport(tmp_path, monkeypatch):
    monkeypatch.setenv('TYPESAFE_API_KEY', 'mock-credential')
    original_client = httpx.AsyncClient
    calls = []
    def handler(request):
        assert request.headers['Authorization'] == 'Bearer mock-credential'
        assert str(request.url) == JEV_ENDPOINT
        calls.append(json.loads(request.content))
        return httpx.Response(200, json=response_payload(calls[-1]))
    monkeypatch.setattr(httpx, 'AsyncClient', lambda **kwargs: original_client(transport=httpx.MockTransport(handler), **kwargs))
    notebook = json.loads((SANDBOX / 'notebooks' / 'jev_flight_selection_evaluation.ipynb').read_text())
    namespace = {'__name__': '__main__'}
    for cell in notebook['cells']:
        if cell['cell_type'] != 'code':
            continue
        source = ''.join(cell['source'])
        code = compile(source, '<jev-notebook>', 'exec', flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
        execution = eval(code, namespace)
        if execution is not None:
            await execution
        if cell['id'] == 'cell-03':
            namespace['OUTPUT_ROOT'] = tmp_path
    assert len(calls) == len(namespace['results']) == 30
    assert namespace['summary']['errors'] == 0
    assert namespace['summary']['total_tokens_known_total'] == 3360
    assert (namespace['run_directory'] / 'summary.json').exists()
