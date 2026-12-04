# Frozen flight-selection dataset

The benchmark keeps runnable notebooks in `notebooks/`, consolidated results in `reports/`, versioned fixtures in `data/`, and individual run outputs in `runs/`. The run paths recorded in the consolidated exports are relative to this experiment directory.

## Consolidated evaluation results

The current seven-model table is in [EVALUATION_RESULTS.md](reports/EVALUATION_RESULTS.md). Full metrics, run references, model settings, pricing sources, cache/reasoning counts, and estimated USD calculation components are saved in `reports/evaluation_results.json`, with a compact `reports/evaluation_results.csv` for analysis.

GPT-5.6 Sol, Terra, and Luna have separate executed notebooks named `notebooks/gpt_5_6_<model>_flight_selection_evaluation.ipynb`. Their per-case JSON/CSV, summaries, usage details, and archived notebook copies are under `runs/gpt-5.6-<model>/<run_id>/`. All three use the same v4 dataset, shared selector prompt and schema, medium reasoning, 4,096-token output budget, and zero retries as the other OpenAI models. All 90 new calls completed without errors. Dataset, input, candidate, reference-label, and policy hashes were checked against Astra; callback token totals were checked against per-case totals.

Estimated USD costs include recorded cache-read/cache-write usage where available. Astra remains an uncached-input estimate because its detailed cache usage was not saved. These are standard-rate estimates, not confirmed invoice charges. Each model has a single 30-case run against one human and 29 assistant-proposed labels.

## Jev evaluation notebook

Open `notebooks/jev_flight_selection_evaluation.ipynb` and Run All using the same Python 3.12 environment. Model, request timeout, case subset, and repeats are configurable at the top. The default is pinned to `jev-1.14.0`. Set `TYPESAFE_API_KEY` in the environment or project `.env`; no OpenAI key, new dependency, TypeSafe SDK, or Duffel connection is needed. Requests use the documented native HTTP API through the existing `httpx` dependency, with no automatic retries.

The notebook evaluates the same `data/v4/selection_cases.json`, imports production offer parsing and hard eligibility filters, and retains strict per-leg nonstop selection. Tests compare the candidate facts and eligible/alternative partitions with the production selector for every case. The shared policy is adapted only to remove prose-output instructions and refer to Choice options. Every eligible offer occurs once in Choice criteria; preferences and nonselectable connections occur once in state. There is one Choice question per call, with no scoring formula, extra model, or fallback selection.

Shared result columns and summary definitions match the OpenAI notebook: exact reference agreement, full selection latency, API-call latency, input/output/total tokens, selected/reference IDs, input/candidate hashes, reference provenance, and errors. Errors count as misses; unreported usage stays null. Usage from invalid successful-HTTP responses is retained before validating their choices. Jev adds `confidence`, `probabilities`, and a request hash. `selected_offer.reasoning` is null and `explanation_available` is false because Jev does not generate a rationale. API token counts are recorded directly; no OpenAI tokenizer estimate is used for Jev.

Runs are saved incrementally under ignored `runs/jev/<run_id>/` as JSON/CSV and a summary. Provider-native layouts and tokenizers differ, so equal facts and decision guidelines do not imply equal token counts. TypeSafe currently bills input tokens only; the notebook still reports output tokens, without estimating dollars. The model-list endpoint exposed only aliases in this account, but the actual pinned requests succeeded and all responses identified `jev-1.14.0`.

The first measured run is `runs/jev/20261026T025724Z_90685c8b/`: all 30 cases completed without errors, 15/30 reference matches (50%), mean latency 84 ms, and 75,299 input + 3,025 output = 78,324 total tokens. The executed notebook is saved with outputs. Dataset, source policy, and per-case input hashes match the OpenAI runs; `comparison.json` records all three summaries. These are single runs against mostly provisional reference labels, not a statistical quality comparison. The existing OpenAI notebook and its outputs are preserved.

Sources: [Choice](https://docs.typesafe.ai/primitives/choice), [System One API](https://docs.typesafe.ai/api/system-one), [Models](https://docs.typesafe.ai/models).

## Evaluation notebook

The notebook is currently configured for OpenAI `gpt-6-astra` with medium reasoning and a 4,096-token output budget, including reasoning tokens. The preceding `gpt-5-mini` comparison used minimal reasoning and 180 output tokens; quality, latency, and usage comparisons therefore include different reasoning settings. The frozen inputs and shared selection prompt stay identical. Because the installed LangChain version cannot estimate GPT-6 chat tokens, `tiktoken_model_name="gpt-5"` is used only for the preflight size estimate. Reported benchmark usage is always taken from actual API responses.

Open `notebooks/flight_selection_evaluation.ipynb` with the project's Python 3.12 environment. Change `MODEL_NAME` and model-specific `MODEL_KWARGS` in the first code cell, then Run All. `CASE_IDS` selects a subset; `REPEATS` defaults to one. Running calls the selected model and requires its API credential. No Duffel credential or calls are required.

`data/v4/selection_cases.json` stores all 30 cases in native application format: each `leg` includes its complete Duffel-shaped `flight_options`, alongside `flight_preferences` matching `FlightSearchPreferences`. The notebook loads these directly and calls production `select_flight`; there is no provider adapter or runtime offer conversion. The explicit `refresh_baggage=False` argument uses stored bag services; production retains its default refresh behavior. Synthetic offers have no live expiry, and their original prices, dates, candidate ordering, passenger/segment references, and labels are preserved.

This native file is a derived dataset. Continue editing labels in the authoritative `data/v4/cases.json`, then regenerate it offline:

```bash
PYTHONPATH=src .venv/bin/python experiments/jev-flight-selection/dataset.py export-selection
```

Exports do not alter source offers or labels. Native records have input and content hashes and a production-contract fingerprint; the runner refuses stale source labels, corrupted records, and contract drift rather than silently changing inputs. General future dataset versions with live expiries need an explicit historical-replay policy before using this notebook; the exporter preserves expiry values rather than hiding them.

Runs are sequential and saved incrementally to ignored `runs/<timestamp>_<id>/results.json` and `results.csv`. Each row includes requested/response model, case/input hashes, selected and optimal IDs, exact-match result, full selector latency, model-call latency, input/output/total tokens, reference provenance, and errors. Errors count as misses; unavailable usage remains missing. The bottom cells show accuracy, mean/median/p95 latency, reported token sums/averages, and accuracy by reference provenance. `summary.json` saves the aggregate report. Token usage is reported in tokens, not monetary estimates. Disable automatic model retries to avoid hiding extra attempts in timing or token accounting.

The 29 assistant-proposed labels remain provisional; agreement is not independently measured human accuracy.

The shared selector prompt now spells out total-party cost with only required bags, no value for unused baggage, soft airline preferences, explicit schedule priorities, and price-versus-journey-time tradeoffs. It prohibits invented comfort benefits and unstated early-departure restrictions. Nonstop selection remains enforced; the 3x cost / 1.5x duration rule identifies exceptional connecting alternatives for reconsideration rather than bypassing that guard. The prompt is stored in `src/travel_agent/flights/flight_selector.py` as `FLIGHT_SELECTION_SYSTEM_PROMPT`, and each new run records its text and hash.

A second real `gpt-5-mini` run with the revised prompt is saved in `runs/20261026T021618Z_28844a9a/` and in the notebook outputs. Reference agreement increased from 13/30 (43.3%) to 16/30 (53.3%), with zero execution errors in both runs. Three previously mismatched cases matched and none of the previous matches regressed. This is one run per prompt, not a statistical comparison; factual mistakes in explanations and reference disagreements remain. Updated usage: 57,717 input and 2,695 output tokens; mean selector latency 1,353 ms.
 The notebook was also executed with real `gpt-5-mini` responses on 2026-10-25 (local date). All 30 cases completed without errors and with reported usage. The executed outputs are saved in the notebook; detailed JSON/CSV and summary are in `runs/20261026T015834Z_929372bb/`. Reference agreement was 13/30 (43.3%); mean latency was 1,465 ms. Usage totaled 41,877 input and 2,320 output tokens. Mocked tests additionally cover failures and missing usage.

## Current human-labeling dataset: v4

The default is `data/v4`. Every selection case now has an explicit boolean at `leg.prefer_nonstop`: true permits only a nonstop primary selection; false permits connections. The search manifests and all frozen offers are unchanged, and their leg preference remains unspecified because searching/prefetching does not require it.

As fixture-author choices, the five existing nonstop-value cases use true; the other 25 explicitly allow connections in the traveler wording. `design.json` records this policy. Connecting offers remain visible in every set as alternatives. Earlier versions and all three historical judgments are preserved; changed case inputs have null labels and their prior selections/reasons are listed in `label_reconfirmation.json`.

```bash
.venv/bin/python experiments/jev-flight-selection/dataset.py validate
.venv/bin/python experiments/jev-flight-selection/dataset.py review
# Reproduce without changing previous fixtures:
.venv/bin/python experiments/jev-flight-selection/dataset.py --dataset /tmp/jev-leg-revision leg-preferences
```

### Assisted labels

V4 now contains 30 labels: one retained human selection and 29 assistant-proposed selections. `labeling_decisions.json` records source, rationale, and confidence so proposed labels are not mistaken for independent human judgments. The input prompts, candidate offers, and input hashes are unchanged by labeling.

The user-specified rule is recorded in `labeling_policy.json`: for nonstop-only cases, select nonstop unless none exists, or the cheapest nonstop costs strictly more than 3 times the cheapest connection and the connection is at most 1.5 times as long. Costs include requested bags for all travelers; durations include layovers. After that gate, apply the case's subjective preferences. The remaining judgments are provisional and should be reviewed before treating them as human ground truth.

No current nonstop-only fixture triggers the exception or lacks a nonstop option. Boundary tests exercise the policy, but future benchmark cases are needed to cover those situations with model runs. This labeling policy does not change the production app's strict nonstop selection behavior.

## Previous human-labeling dataset: v3

The previous prompt-only revision is `data/v3`. V3 retains the exact v2 flight options but removes solution-method hints from traveler requests (such as explicitly telling the selector to add bag fees). Traveler prompts state needs, priorities, and willingness to pay; general reasoning instructions belong in the shared selector system prompt.

V2 and its three labels remain unchanged. V3 carries forward the two labels whose inputs are identical. The earlier one-bag case changed wording, so its prior selection and reason are archived in `label_reconfirmation.json` for human reconfirmation rather than silently reused against a different prompt. All other changed cases remain unlabeled.

```bash
.venv/bin/python experiments/jev-flight-selection/dataset.py validate
.venv/bin/python experiments/jev-flight-selection/dataset.py review
# Reproduce the revision into an empty directory:
.venv/bin/python experiments/jev-flight-selection/dataset.py --dataset /tmp/jev-prompt-revision revise-prompts
```

## Previous human-labeling dataset: v2

The current dataset is `data/v2`: **30 unlabeled subjective-judgment cases, with six controlled flight options each**. It replaces v1 as the labeling target. V1 captures and its two human labels remain unchanged.

V2 is explicitly **synthetic counterfactual data**, authorized to create meaningful decisions. Route/date/passenger/cabin facts and baseline price anchors come from the v1 captures. Airline, departure/arrival schedules, connection itineraries, prices, included bags, purchasable bag services, and fare conditions are illustrative variants, not actual Duffel quotes. IDs begin with `synthetic_`; `design.json` preserves anchors and recipe provenance.

The cases target plausible interpretation gaps: paying too much for loyalty, ignoring bag-inclusive totals, accepting poor departure times for small savings, rejecting useful connections categorically, or overvaluing tiny fare differences. Requirements use ordinary traveler language and soft priorities. They do not supply scoring weights or an answer key. Airline premiums, baggage, connection savings, and working-day convenience compete within the same candidate set.

```bash
# The current default is v3; use --dataset .../data/v2 for historical v2.
.venv/bin/python experiments/jev-flight-selection/dataset.py validate --require-unlabeled
.venv/bin/python experiments/jev-flight-selection/dataset.py review

# Reproduce in a NEW empty destination from immutable v1 anchors, without API access:
.venv/bin/python experiments/jev-flight-selection/dataset.py --dataset /tmp/jev-reproduction curate
```

Each scenario has varied fares and at least two non-dominated contenders across cost including required bags, duration, connections, airline preference, and approximate departure-time convenience. This is a redundancy screen only: it neither assigns weights nor predicts a human's best choice. Time convenience varies by the workday scenario; it is not a universal preference model. All bag-service prices and their passenger/segment scope are explicit. First-class cases retain at least two included checked bags rather than inventing bare-bones first-class fares.

Label only `optimal_offer_id` and optional `human_label_notes` in `data/v2/cases.json`. Initial labels are null and are not copied from v1. Human/model disagreement should trigger review, not automatically be declared an objective failure. Labels initially represent one person's judgment; average-person claims require independent raters and agreement analysis. Model execution and scoring remain deferred.

## Original provider-capture dataset: v1

This sandbox captures Duffel offers once and creates 30 manually labelable selection cases from 15 searches. It does not call Jev or another selector, score predictions, or change production behavior.

The original captured dataset uses **Duffel test mode**, as requested. Test inventory can contain synthetic airlines, fares, and schedules; it is not a record of live airline availability. Both test and live captures are supported, but a dataset has exactly one explicit environment. There is no credential or environment fallback.

## Commands

Run these from the repository root with its Python 3.12 environment and existing requirements:

```bash
.venv/bin/python experiments/jev-flight-selection/dataset.py --dataset experiments/jev-flight-selection/data/v1 manifest --as-of 2026-10-25 --environment test
.venv/bin/python experiments/jev-flight-selection/dataset.py --dataset experiments/jev-flight-selection/data/v1 capture
.venv/bin/python experiments/jev-flight-selection/dataset.py --dataset experiments/jev-flight-selection/data/v1 build
.venv/bin/python experiments/jev-flight-selection/dataset.py --dataset experiments/jev-flight-selection/data/v1 validate
.venv/bin/python experiments/jev-flight-selection/dataset.py --dataset experiments/jev-flight-selection/data/v1 review
.venv/bin/pytest -q experiments/jev-flight-selection/tests
```

The committed v1 manifest already exists; skip `manifest` for this dataset. Commands can also be invoked with an absolute path from any directory. Only `capture` reads the repository `.env` or makes network requests. Set `DUFFEL_TEST_API_KEY` for test capture or `DUFFEL_LIVE_API_KEY` for live capture. Never put keys in fixtures or command-line arguments.

Capture resumes missing searches, saves each search atomically, and reports failures under `capture_errors/`. Retry an individual missing search with `capture --search-id search-03`. Requests are sequential; transient timeouts, rate limits, and server failures get at most three attempts. Offer-detail failures remain explicit within the immutable snapshot, with original search facts retained and no invented baggage data.

To refresh inventory, choose a **new dataset directory** before the command:

```bash
.venv/bin/python experiments/jev-flight-selection/dataset.py --dataset experiments/jev-flight-selection/data/v3 manifest --environment test
.venv/bin/python experiments/jev-flight-selection/dataset.py --dataset experiments/jev-flight-selection/data/v3 capture
```

No command overwrites a successful snapshot, candidate set, or existing cases file. A different route/date/cabin can be configured in a new manifest before capture if an original search has fewer than two usable options. Capture failures or inadequate inventory are reported, never replaced with fabricated offers or relaxed requirements.

## Files and contracts

Each dataset directory contains:

- `manifest.json`: version, environment, capture-date anchor, and 15 concrete one-way searches.
- `snapshots/search-NN.json`: requested parameters, capture time, original offer-request ID, every returned offer, selected IDs, sanitized detail responses, and lookup failures.
- `candidates/search-NN.json`: up to 20 normalized offers, final captured price, original price before detail refresh, explicit passenger-price scope, and SHA-256 content hash.
- `cases.json`: two requirement variants per candidate set, original traveler wording, a fixed orchestrator-style translation, tags, specificity, and input hash.
- `REVIEW.md`: offline review export, regenerated after label changes.

`jev_dataset/models.py` is the v1 schema. It deliberately does not import production `Leg` or `FlightSearchPreferences`; the local preference contract mirrors the application at dataset creation. Changes require an explicit schema/dataset version rather than silently changing an evaluation input.

Provider archives are privacy-limited projections, not unredacted HTTP dumps. They retain the captured flight/fare/ancillary facts needed for normalization and review. Client keys, arbitrary metadata, top-level passenger records, and unnecessary identity fields are omitted. Passenger, segment, and ancillary-service IDs become consistent local references. Original offer and offer-request IDs remain intact.

## Candidate selection and prices

All returned offers are archived. Sampling never merges offers merely because schedules match. It retains up to 20 using:

1. Cheapest, shortest, fewest connections, earliest departure, and latest departure.
2. Cheapest representatives of each operating-airline combination and per-segment/per-passenger checked-bag pattern; excess representatives use price, duration, and offer-ID order.
3. Evenly spaced remaining price ranks to fill unused slots.

The final frozen order is price, duration, and offer ID. Sampling uses search-response facts; every selected offer then receives a detail lookup with `return_available_services=true`. Candidate records use the final detail response when available, and record pre-detail prices. Price changes do not trigger resampling or a second search. All future models receive the same frozen set in the same order.

Fares are **totals for everyone in the search**, not per-person amounts. Paid bag prices retain their exact passenger/segment scope and maximum quantity; do not sum them naively or assume an ancillary covers the whole journey. Missing information remains unknown. Expiry is historical metadata and is never an offline eligibility filter.

## Requirements and manual labeling

The offline authoring command inspects each candidate set and produces 10 sparse, 10 moderate, and 10 detailed cases. It varies price/convenience emphasis, cabin, airline preferences and constraints, bag counts, connections, and local time windows. Each pair shares the same broad options, including options that may violate that case's requirements. Airline requirements apply to operating carriers on every segment; preferred airlines remain soft tie-breakers.

The author uses a feasibility witness to avoid impossible hard requirements. This witness is **not** saved as an optimum and is not a ranking judgment. Unknown baggage cannot prove an included-baggage requirement. Feasibility checks do not infer missing cabin or passenger facts. The dataset still needs human review for realistic preference interpretation and the best tradeoff.

Open `data/v1/REVIEW.md`, compare options, then edit only these fields in `cases.json`:

```json
{
  "optimal_offer_id": "exact ID from this case's candidate set",
  "human_label_notes": "Your reason for choosing this option"
}
```

All labels start null. Label edits do not alter case-input hashes. Run `validate` and `review` after labeling. The `--require-unlabeled` option is only for verifying the initial handoff. No model-generated or heuristic labels are supplied.

A full validation requires 15 candidate sets of 2–20 offers, 30 unique cases, two variants per set, ten of each specificity, and at least eight cases each covering baggage, airlines, and connections. It verifies content/input hashes, manifest references, archive-to-candidate consistency, hard-constraint feasibility, and label membership. Offline commands need neither credentials nor current offer availability.

Model adapters, quality scoring, token accounting, and latency comparisons are deliberately deferred. Future evaluation should serialize every candidate once, record the exact input, and separate Duffel capture costs and timings from selection costs and timings.

## Frontier-model run

The same 30 inputs and selector prompt were run with OpenAI `gpt-6-astra` (medium reasoning, 4,096 output-token budget) on 2026-10-25 local time. Outputs are saved in the notebook and `runs/20261026T021952Z_4405a3d6/`, including `comparison.json` against the preceding mini run. All cases completed with valid selections, full usage, and no execution errors.

Both Astra and `gpt-5-mini` matched 16/30 reference labels (53.3%), with different per-case results. Astra averaged 4,423 ms versus mini's 1,353 ms. Astra reported 57,717 input and 4,863 output tokens (62,580 total), versus mini's 57,717 input and 2,695 output (60,412 total). Dataset, prompt, and per-case input hashes were verified equal. This single comparison does not establish a quality advantage, especially with provisional reference labels and different reasoning settings.

## Sol and Luna runs

Separate, executed notebooks are saved as `notebooks/sol_flight_selection_evaluation.ipynb` (`gpt-6.1-sol`) and `notebooks/luna_flight_selection_evaluation.ipynb` (`gpt-6-luna`). Both use the existing production selector, all 30 v4 cases, the same prompt and explanation schema, medium reasoning, a 4,096-token output budget, and zero retries. The earlier Astra and Jev notebooks remain available.

Sol results are in `runs/sol/20261026T031325Z_53f18d4d/`; Luna results are in `runs/luna/20261026T031549Z_adf51c78/`. Each contains per-case `results.json`/`results.csv`, `summary.json`, a copy of the executed notebook, and `usage_details.json` from LangChain's built-in usage callback, retaining API-reported cached-input/cache-creation and reasoning-token details. Aggregate callback counts were checked against all per-case totals. The callback does not change the selection prompt or schema.

Both completed without errors. Sol matched 14/30 references (46.7%), averaged 4.70 seconds per case, and used 57,717 input + 5,145 output = 62,862 tokens. Luna matched 17/30 (56.7%), averaged 7.17 seconds, and used 57,717 input + 14,693 output = 72,410 tokens. Source dataset, candidate, case-input, and prompt hashes match the Astra run. `runs/sol-luna-comparison-20261026.json` saves both reports and settings. These are one run each against mostly assistant-proposed labels; they do not establish a statistically reliable ranking.
