# Flight-selection evaluation results

All models evaluated the same 30 cases with the same candidate facts, eligibility rules, labels, and decision policy.

| Model | Reference agreement | Mean latency | Input tokens | Output tokens | Total tokens | Estimated USD / 30 cases |
|---|---:|---:|---:|---:|---:|---:|
| gpt-6-astra | 16/30 (53.3%) | 4.423 s | 57,717 | 4,863 | 62,580 | $0.820320 |
| gpt-6.1-sol | 14/30 (46.7%) | 4.698 s | 57,717 | 5,145 | 62,862 | $0.195698 |
| gpt-6-luna | 17/30 (56.7%) | 7.170 s | 57,717 | 14,693 | 72,410 | $0.014559 |
| gpt-5.6-sol | 16/30 (53.3%) | 3.856 s | 57,717 | 5,990 | 63,707 | $0.408295 |
| gpt-5.6-terra | 15/30 (50.0%) | 2.503 s | 57,717 | 5,017 | 62,734 | $0.204452 |
| gpt-5.6-luna | 18/30 (60.0%) | 3.467 s | 57,717 | 8,120 | 65,837 | $0.024169 |
| jev-1.14.0 | 15/30 (50.0%) | 0.084 s | 75,299 | 3,025 | 78,324 | $0.003163 |

All seven runs completed without execution errors.

- One run per model; 1 human and 29 assistant-proposed reference labels.
- All OpenAI runs use medium reasoning and generated explanations. Jev uses native Choice without an explanation.
- Cost estimates use standard pricing, not reconciled invoice charges. Astra cache details are unavailable; its input is estimated as uncached.
- GPT-5.6 Sol uses the documented promotional rate available at least through November 21, 2026.

Sources: [gpt-6-astra](https://developers.openai.com/api/docs/models/gpt-6-astra), [gpt-6.1-sol](https://developers.openai.com/api/docs/models/gpt-6.1-sol), [gpt-6-luna](https://developers.openai.com/api/docs/models/gpt-6-luna), [gpt-5.6-sol](https://developers.openai.com/api/docs/models/gpt-5.6-sol), [gpt-5.6-terra](https://developers.openai.com/api/docs/models/gpt-5.6-terra), [gpt-5.6-luna](https://developers.openai.com/api/docs/models/gpt-5.6-luna), [jev-1.14.0](https://docs.typesafe.ai/models).

Full run directories, prices, calculation components, cache/reasoning counts, and settings are recorded in [evaluation_results.json](evaluation_results.json).
