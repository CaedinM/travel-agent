"""Native dataset replay against the real selector, with model/provider I/O mocked."""
import ast
import asyncio
import functools
import shutil
import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from travel_agent.flights.flight_selector import FlightSelectionDecision, parse_duffel_offers
from travel_agent.tools.trip import select_flight
from jev_dataset.dataset import load
from jev_dataset.evaluation import run_evaluation, summarize_results
from jev_dataset.models import digest
from jev_dataset.selection_dataset import export_selection_cases, load_selection_cases

SANDBOX = Path(__file__).resolve().parents[1]
DATASET = SANDBOX / 'data/v4'


def run_async_test(function):
    @functools.wraps(function)
    def wrapped(*args, **kwargs):
        return asyncio.run(function(*args, **kwargs))
    return wrapped


class Model:
    def __init__(self, fail_on=None, missing_usage=False):
        self.messages = []
        self.fail_on = fail_on
        self.missing_usage = missing_usage

    def get_num_tokens_from_messages(self, messages):
        return 100

    def with_structured_output(self, schema, **kwargs):
        assert schema is FlightSelectionDecision
        assert kwargs['include_raw'] is True
        return self

    async def ainvoke(self, messages):
        self.messages.append(messages)
        if len(self.messages) == self.fail_on:
            raise RuntimeError('simulated failure')
        payload = json.loads(messages[-1].content)
        return {
            'parsed': FlightSelectionDecision(
                offer_id=payload['eligible_candidates'][0]['offer_id'],
                tradeoff_explanation='A mocked decision for plumbing verification.',
            ),
            'raw': SimpleNamespace(
                usage_metadata=None if self.missing_usage else {'input_tokens': 17, 'output_tokens': 5},
                response_metadata={'model_name': 'mock-model'},
            ),
        }


@pytest.fixture(autouse=True)
def forbid_provider_io(monkeypatch):
    import httpx

    async def forbidden(*args, **kwargs):
        pytest.fail('Evaluation must not access provider HTTP')
    monkeypatch.setattr(httpx.AsyncClient, 'send', forbidden)


def test_native_dataset_preserves_facts_and_labels():
    payload, cases = load_selection_cases(DATASET)
    _, sets, source = load(DATASET)
    candidates = {candidate.id: candidate for candidate in sets}
    assert len(cases) == 30
    assert sum(case.label_source == 'human' for case in cases) == 1
    assert sum(case.label_source == 'assistant_proposed' for case in cases) == 29
    for case, original in zip(cases, source, strict=True):
        assert case.optimal_offer_id == original.optimal_offer_id
        assert case.leg.prefer_nonstop == original.leg.prefer_nonstop
        offers = candidates[case.candidate_set_id].offers
        native = [offer.model_dump(mode='json') for offer in case.leg.flight_options]
        parsed = parse_duffel_offers({'offers': native})
        assert len(parsed) == len(offers) == 6
        for raw, actual, expected in zip(native, parsed, offers, strict=True):
            assert actual.offer_id == expected.offer_id
            assert actual.price_text == expected.total_amount
            assert actual.currency == expected.currency
            assert actual.duration_minutes == expected.duration_minutes
            assert actual.stops == expected.connections
            assert raw['expires_at'] == expected.expires_at
            for segment, original_segment in zip(raw['slices'][0]['segments'], expected.segments, strict=True):
                assert segment['operating_carrier']['iata_code'] == original_segment.operating_airline
                for passenger, original_passenger in zip(segment['passengers'], original_segment.passengers, strict=True):
                    assert passenger['cabin_class'] == original_passenger.cabin_class
                    assert passenger['baggages'][0]['quantity'] == original_passenger.checked_bags
            for service, original_service in zip(raw['available_services'], expected.bag_services, strict=True):
                assert service['passenger_ids'] == original_service.passenger_refs
                assert service['segment_ids'] == original_service.segment_refs
                assert service['maximum_quantity'] == original_service.maximum_quantity
                assert service['total_amount'] == original_service.total_amount
        assert case.travelers == len(native[0]['slices'][0]['segments'][0]['passengers'])


def test_export_is_deterministic_and_preserves_source(tmp_path):
    # Exporting derived inputs must not modify authoritative labels.
    directory = tmp_path / "v4"
    shutil.copytree(DATASET, directory)
    before = (directory / 'cases.json').read_bytes()
    native_before = (DATASET / 'selection_cases.json').read_bytes()
    export_selection_cases(directory)
    assert (directory / 'cases.json').read_bytes() == before
    assert (directory / 'selection_cases.json').read_bytes() == native_before


@pytest.mark.parametrize('tamper', ['source', 'inputs', 'other_set_label'])
def test_native_validation_rejects_drift(tmp_path, tamper):
    payload = json.loads((DATASET / 'selection_cases.json').read_text())
    source = json.loads((DATASET / 'cases.json').read_text())
    if tamper == 'source':
        source['cases'][0]['optimal_offer_id'] = None
    elif tamper == 'inputs':
        payload['cases'][0]['leg']['prefer_nonstop'] = None
    else:
        payload['cases'][0]['optimal_offer_id'] = 'offer-from-another-set'
        payload['cases_hash'] = digest(payload['cases'])
    (tmp_path / 'cases.json').write_text(json.dumps(source))
    (tmp_path / 'selection_cases.json').write_text(json.dumps(payload))
    with pytest.raises(ValueError):
        load_selection_cases(tmp_path)


@run_async_test
async def test_saved_baggage_works_without_client_and_default_requires_client():
    _, cases = load_selection_cases(DATASET)
    case = next(case for case in cases if case.flight_preferences.checked_bags_per_traveler > 0)
    result = await select_flight(case.leg, case.flight_preferences, client=None, selector_model=Model(), refresh_baggage=False)
    assert result.offer_id in [offer.id for offer in case.leg.flight_options]
    with pytest.raises(ValueError, match='Duffel client is required'):
        await select_flight(case.leg, case.flight_preferences, client=None, selector_model=Model())


@run_async_test
async def test_replay_records_failures_tokens_and_sequential_repeats(tmp_path):
    _, cases = load_selection_cases(DATASET)
    model = Model(fail_on=2)
    rows, directory = await run_evaluation(DATASET, model, model_name='mock', output_root=tmp_path,
        case_ids=[case.id for case in cases[:2]], repeats=2, progress=False)
    assert [row['repeat'] for row in rows] == [1, 1, 2, 2]
    assert [row['status'] for row in rows] == ['ok', 'error', 'ok', 'ok']
    assert rows[1]['total_tokens'] is None
    assert rows[1]['is_match'] is False
    for row in [rows[0], *rows[2:]]:
        assert (row['input_tokens'], row['output_tokens'], row['total_tokens']) == (17, 5, 22)
        assert row['response_model'] == 'mock-model'
        assert row['latency_ms'] >= 0
    summary = summarize_results(rows)
    assert summary['errors'] == 1
    assert summary['total_tokens_known_total'] == 66
    assert summary['total_tokens_missing_calls'] == 1
    assert summary['accuracy'] == sum(row['is_match'] for row in rows) / 4
    assert len(json.loads((directory / 'results.json').read_text())['results']) == 4
    assert len((directory / 'results.csv').read_text().splitlines()) == 5
    for messages in model.messages:
        text = '\n'.join(message.content for message in messages)
        assert 'optimal_offer_id' not in text
        assert 'human_label_notes' not in text
        assert 'Assistant-proposed' not in text


@run_async_test
async def test_missing_usage_is_not_zero(tmp_path):
    _, cases = load_selection_cases(DATASET)
    rows, _ = await run_evaluation(DATASET, Model(missing_usage=True), model_name='mock', output_root=tmp_path,
        case_ids=[cases[0].id], progress=False)
    assert rows[0]['total_tokens'] is None
    assert summarize_results(rows)['total_tokens_known_total'] is None


@run_async_test
async def test_notebook_run_all_with_mock_model(tmp_path):
    notebook = json.loads((SANDBOX / 'notebooks' / 'flight_selection_evaluation.ipynb').read_text())
    assert notebook['nbformat'] == 4
    namespace = {'__name__': '__main__'}
    for cell in notebook['cells']:
        if cell['cell_type'] != 'code':
            continue
        source = ''.join(cell['source'])
        if source.startswith('selector_model = ChatOpenAI'):
            namespace['selector_model'] = Model()
            namespace['OUTPUT_ROOT'] = tmp_path
            continue
        compiled = compile(source, '<notebook>', 'exec', flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
        execution = eval(compiled, namespace)
        if execution is not None:
            await execution
    assert len(namespace['results']) == 30
    assert namespace['summary']['errors'] == 0
    assert namespace['summary']['input_tokens_known_total'] == 510
    assert (namespace['run_directory'] / 'summary.json').exists()
