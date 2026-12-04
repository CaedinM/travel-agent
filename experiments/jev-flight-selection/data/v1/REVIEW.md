# Frozen flight-selection dataset — manual review

Edit `optimal_offer_id` and `human_label_notes` in cases.json. No optimum has been suggested. Prices are historical totals for all travelers; expired offers remain valid evaluation inputs.

Operating-airline constraints apply to every segment. Bag service applicability and unknowns are explicit. Equal total information must be supplied to every future model, with each candidate appearing only once.

## search-01-sparse: SFO → LAX, 2026-11-15

Travelers: 1. Environment: test. Captured: 2026-10-25T23:47:18.081807+00:00. Candidate hash: `d571a969fa2f0d67701119db5539e313e8e51392b66dc4bb4f4f13cd9ee17f7d`.

Traveler: Fly economy. Keep the total fare as low as possible.

Translated preferences:

```json
{
  "cabin_class": "economy",
  "max_connections": null,
  "departure_time_from": null,
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": null,
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [],
  "checked_bags_per_traveler": 0,
  "require_included_checked_bags": false,
  "requirements": "Keep the total fare as low as possible.",
  "summary": "economy; see normalized requirements"
}
```

Optimal offer: off_034mJJRRBCGD4oKuuJ8FBg

### 1. `off_034mJJRRBCGD4oKuuJ8FBg`

USD 48.40 total for 1 traveler(s); 0 connection(s); duration 78 minutes.
Details: ok; pre-detail fare: 48.40; expiry: 2026-10-26T00:16:56.341574Z.

- segment_001: SFO → LAX; 2026-11-15T10:50:00 → 2026-11-15T12:08:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT1H18M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_001; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 2. `off_034mJJRSdqxnRAVVCwjJBI`

USD 48.48 total for 1 traveler(s); 0 connection(s); duration 78 minutes.
Details: ok; pre-detail fare: 48.48; expiry: 2026-10-26T00:16:56.356480Z.

- segment_002: SFO → LAX; 2026-11-15T10:50:00 → 2026-11-15T12:08:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT1H18M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}}

### 3. `off_034mJJRRfPpPCGORfrPK2C`

USD 48.66 total for 1 traveler(s); 0 connection(s); duration 78 minutes.
Details: ok; pre-detail fare: 48.66; expiry: 2026-10-26T00:16:56.347463Z.

- segment_003: SFO → LAX; 2026-11-15T10:50:00 → 2026-11-15T12:08:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT1H18M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_002: USD 20.00; passengers passenger_001; segments segment_003; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 4. `off_034mJJRRfPpPCGORfqxY5w`

USD 49.95 total for 1 traveler(s); 0 connection(s); duration 78 minutes.
Details: ok; pre-detail fare: 49.95; expiry: 2026-10-26T00:16:56.346519Z.

- segment_004: SFO → LAX; 2026-11-15T10:50:00 → 2026-11-15T12:08:00; marketing IB (Iberia), operating IB (Iberia); segment duration PT1H18M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}}

### 5. `off_034mJJWCjth9ZE2zwOkMZU`

USD 88.98 total for 1 traveler(s); 0 connection(s); duration 92 minutes.
Details: ok; pre-detail fare: 88.98; expiry: 2026-10-26T00:47:01.757270Z.

- segment_005: SFO → LAX; 2026-11-15T09:09:00 → 2026-11-15T10:41:00; marketing F9 (Frontier Airlines), operating F9 (Frontier Airlines); segment duration PT1H32M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis G21YXS3.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 6. `off_034mJJWCjth9ZE2zwOkMZV`

USD 98.98 total for 1 traveler(s); 0 connection(s); duration 93 minutes.
Details: ok; pre-detail fare: 98.98; expiry: 2026-10-26T00:47:02.987517Z.

- segment_006: SFO → SNA; 2026-11-15T13:37:00 → 2026-11-15T15:10:00; marketing F9 (Frontier Airlines), operating F9 (Frontier Airlines); segment duration PT1H33M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis G21YXS3.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 7. `off_034mJJWCjth9ZE2zwOkMZX`

USD 110.99 total for 1 traveler(s); 1 connection(s); duration 241 minutes.
Details: ok; pre-detail fare: 110.99; expiry: 2026-10-26T00:47:04.410715Z.

- segment_009: SFO → LAS; 2026-11-15T11:06:00 → 2026-11-15T12:50:00; marketing F9 (Frontier Airlines), operating F9 (Frontier Airlines); segment duration PT1H44M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis R21PXP4.
- segment_010: LAS → LAX; 2026-11-15T13:45:00 → 2026-11-15T15:07:00; marketing F9 (Frontier Airlines), operating F9 (Frontier Airlines); segment duration PT1H22M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis R21PXP4.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 8. `off_034mJJWCjth9ZE2zwOkMZd`

USD 128.40 total for 1 traveler(s); 0 connection(s); duration 88 minutes.
Details: ok; pre-detail fare: 128.40; expiry: 2026-10-26T00:47:05.284564Z.

- segment_016: SFO → LAX; 2026-11-15T09:43:00 → 2026-11-15T11:11:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT1H28M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH2OASBN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 9. `off_034mJJWCjth9ZE2zwOkMZn`

USD 138.40 total for 1 traveler(s); 0 connection(s); duration 93 minutes.
Details: ok; pre-detail fare: 138.40; expiry: 2026-10-26T00:47:06.282490Z.

- segment_028: SFO → SNA; 2026-11-15T17:49:00 → 2026-11-15T19:22:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT1H33M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH2OASBN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 10. `off_034mJJWCjth9ZE2zwOkMZu`

USD 163.40 total for 1 traveler(s); 0 connection(s); duration 88 minutes.
Details: ok; pre-detail fare: 163.40; expiry: 2026-10-26T00:47:07.507503Z.

- segment_035: SFO → LAX; 2026-11-15T06:40:00 → 2026-11-15T08:08:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT1H28M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH2OASMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 11. `off_034mJJWCjth9ZE2zwOkMa0`

USD 173.40 total for 1 traveler(s); 0 connection(s); duration 96 minutes.
Details: ok; pre-detail fare: 173.40; expiry: 2026-10-26T00:47:08.294512Z.

- segment_043: SFO → SNA; 2026-11-15T13:29:00 → 2026-11-15T15:05:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT1H36M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH2OASMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 12. `off_034mJJWCjth9ZE2zwOkMaF`

USD 233.40 total for 1 traveler(s); 0 connection(s); duration 88 minutes.
Details: ok; pre-detail fare: 233.40; expiry: 2026-10-26T00:47:09.185339Z.

- segment_060: SFO → LAX; 2026-11-15T09:43:00 → 2026-11-15T11:11:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT1H28M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH2OASMR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 13. `off_034mJJWCjth9ZE2zwOkMaC`

USD 233.40 total for 1 traveler(s); 0 connection(s); duration 89 minutes.
Details: ok; pre-detail fare: 233.40; expiry: 2026-10-26T00:47:10.298752Z.

- segment_057: SFO → LAX; 2026-11-15T22:06:00 → 2026-11-15T23:35:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT1H29M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH2OASMR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 14. `off_034mJJWCjth9ZE2zwOkMaK`

USD 243.40 total for 1 traveler(s); 0 connection(s); duration 96 minutes.
Details: ok; pre-detail fare: 243.40; expiry: 2026-10-26T00:47:11.370808Z.

- segment_065: SFO → SNA; 2026-11-15T13:29:00 → 2026-11-15T15:05:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT1H36M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH2OASMR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 15. `off_034mJJWCjth9ZE2zwOkMaS`

USD 351.19 total for 1 traveler(s); 1 connection(s); duration 400 minutes.
Details: ok; pre-detail fare: 351.19; expiry: 2026-10-26T00:47:12.333301Z.

- segment_075: SFO → SEA; 2026-11-15T08:33:00 → 2026-11-15T10:52:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H19M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH2OAVBN.
- segment_076: SEA → ONT; 2026-11-15T12:31:00 → 2026-11-15T15:13:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H42M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH2OASBN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 16. `off_034mJJWCjth9ZE2zwOkMad`

USD 443.20 total for 1 traveler(s); 1 connection(s); duration 479 minutes.
Details: ok; pre-detail fare: 443.20; expiry: 2026-10-26T00:47:13.547327Z.

- segment_097: SFO → SEA; 2026-11-15T06:08:00 → 2026-11-15T08:22:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H14M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VH4OASMN.
- segment_098: SEA → LGB; 2026-11-15T11:21:00 → 2026-11-15T14:07:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H46M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis OH2OAVMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 17. `off_034mJJWCjth9ZE2zwOkMaf`

USD 471.20 total for 1 traveler(s); 1 connection(s); duration 322 minutes.
Details: ok; pre-detail fare: 471.20; expiry: 2026-10-26T00:47:14.831715Z.

- segment_101: SFO → PDX; 2026-11-15T14:47:00 → 2026-11-15T16:34:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT1H47M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis OH2OASMN.
- segment_102: PDX → BUR; 2026-11-15T17:50:00 → 2026-11-15T20:09:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H19M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH4OASMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 18. `off_034mJJWCjth9ZE2zwOkMan`

USD 556.20 total for 1 traveler(s); 1 connection(s); duration 448 minutes.
Details: ok; pre-detail fare: 556.20; expiry: 2026-10-26T00:47:15.844092Z.

- segment_117: SFO → SEA; 2026-11-15T06:08:00 → 2026-11-15T08:22:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H14M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VH4OASMN.
- segment_118: SEA → BUR; 2026-11-15T10:54:00 → 2026-11-15T13:36:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H42M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH4OASMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 19. `off_034mJJWCjth9ZE2zwOkMay`

USD 631.20 total for 1 traveler(s); 1 connection(s); duration 322 minutes.
Details: ok; pre-detail fare: 631.20; expiry: 2026-10-26T00:47:16.992153Z.

- segment_139: SFO → PDX; 2026-11-15T14:47:00 → 2026-11-15T16:34:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT1H47M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis OH2OASMR.
- segment_140: PDX → BUR; 2026-11-15T17:50:00 → 2026-11-15T20:09:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H19M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH4OASMR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 20. `off_034mJJWCjth9ZE2zwOkMb6`

USD 726.20 total for 1 traveler(s); 1 connection(s); duration 448 minutes.
Details: ok; pre-detail fare: 726.20; expiry: 2026-10-26T00:47:17.978762Z.

- segment_155: SFO → SEA; 2026-11-15T06:08:00 → 2026-11-15T08:22:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H14M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VH4OASMR.
- segment_156: SEA → BUR; 2026-11-15T10:54:00 → 2026-11-15T13:36:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H42M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH4OASMR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}


## search-01-moderate: SFO → LAX, 2026-11-15

Travelers: 1. Environment: test. Captured: 2026-10-25T23:47:18.081807+00:00. Candidate hash: `d571a969fa2f0d67701119db5539e313e8e51392b66dc4bb4f4f13cd9ee17f7d`.

Traveler: Fly economy. Nonstop only. Prefer operating airline(s) Duffel Airways (ZZ). I will not check any bags. Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. Prioritize the lowest total cost; airline preference is only a tie-breaker.

Translated preferences:

```json
{
  "cabin_class": "economy",
  "max_connections": 0,
  "departure_time_from": null,
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": null,
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [
    "ZZ"
  ],
  "checked_bags_per_traveler": 0,
  "require_included_checked_bags": false,
  "requirements": "Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. Prioritize the lowest total cost; airline preference is only a tie-breaker.",
  "summary": "economy; maximum 0 connection(s); 0 checked bag(s) per traveler"
}
```

Optimal offer: off_034mJJRRBCGD4oKuuJ8FBg

### 1. `off_034mJJRRBCGD4oKuuJ8FBg`

USD 48.40 total for 1 traveler(s); 0 connection(s); duration 78 minutes.
Details: ok; pre-detail fare: 48.40; expiry: 2026-10-26T00:16:56.341574Z.

- segment_001: SFO → LAX; 2026-11-15T10:50:00 → 2026-11-15T12:08:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT1H18M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_001; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 2. `off_034mJJRSdqxnRAVVCwjJBI`

USD 48.48 total for 1 traveler(s); 0 connection(s); duration 78 minutes.
Details: ok; pre-detail fare: 48.48; expiry: 2026-10-26T00:16:56.356480Z.

- segment_002: SFO → LAX; 2026-11-15T10:50:00 → 2026-11-15T12:08:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT1H18M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}}

### 3. `off_034mJJRRfPpPCGORfrPK2C`

USD 48.66 total for 1 traveler(s); 0 connection(s); duration 78 minutes.
Details: ok; pre-detail fare: 48.66; expiry: 2026-10-26T00:16:56.347463Z.

- segment_003: SFO → LAX; 2026-11-15T10:50:00 → 2026-11-15T12:08:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT1H18M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_002: USD 20.00; passengers passenger_001; segments segment_003; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 4. `off_034mJJRRfPpPCGORfqxY5w`

USD 49.95 total for 1 traveler(s); 0 connection(s); duration 78 minutes.
Details: ok; pre-detail fare: 49.95; expiry: 2026-10-26T00:16:56.346519Z.

- segment_004: SFO → LAX; 2026-11-15T10:50:00 → 2026-11-15T12:08:00; marketing IB (Iberia), operating IB (Iberia); segment duration PT1H18M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}}

### 5. `off_034mJJWCjth9ZE2zwOkMZU`

USD 88.98 total for 1 traveler(s); 0 connection(s); duration 92 minutes.
Details: ok; pre-detail fare: 88.98; expiry: 2026-10-26T00:47:01.757270Z.

- segment_005: SFO → LAX; 2026-11-15T09:09:00 → 2026-11-15T10:41:00; marketing F9 (Frontier Airlines), operating F9 (Frontier Airlines); segment duration PT1H32M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis G21YXS3.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 6. `off_034mJJWCjth9ZE2zwOkMZV`

USD 98.98 total for 1 traveler(s); 0 connection(s); duration 93 minutes.
Details: ok; pre-detail fare: 98.98; expiry: 2026-10-26T00:47:02.987517Z.

- segment_006: SFO → SNA; 2026-11-15T13:37:00 → 2026-11-15T15:10:00; marketing F9 (Frontier Airlines), operating F9 (Frontier Airlines); segment duration PT1H33M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis G21YXS3.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 7. `off_034mJJWCjth9ZE2zwOkMZX`

USD 110.99 total for 1 traveler(s); 1 connection(s); duration 241 minutes.
Details: ok; pre-detail fare: 110.99; expiry: 2026-10-26T00:47:04.410715Z.

- segment_009: SFO → LAS; 2026-11-15T11:06:00 → 2026-11-15T12:50:00; marketing F9 (Frontier Airlines), operating F9 (Frontier Airlines); segment duration PT1H44M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis R21PXP4.
- segment_010: LAS → LAX; 2026-11-15T13:45:00 → 2026-11-15T15:07:00; marketing F9 (Frontier Airlines), operating F9 (Frontier Airlines); segment duration PT1H22M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis R21PXP4.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 8. `off_034mJJWCjth9ZE2zwOkMZd`

USD 128.40 total for 1 traveler(s); 0 connection(s); duration 88 minutes.
Details: ok; pre-detail fare: 128.40; expiry: 2026-10-26T00:47:05.284564Z.

- segment_016: SFO → LAX; 2026-11-15T09:43:00 → 2026-11-15T11:11:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT1H28M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH2OASBN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 9. `off_034mJJWCjth9ZE2zwOkMZn`

USD 138.40 total for 1 traveler(s); 0 connection(s); duration 93 minutes.
Details: ok; pre-detail fare: 138.40; expiry: 2026-10-26T00:47:06.282490Z.

- segment_028: SFO → SNA; 2026-11-15T17:49:00 → 2026-11-15T19:22:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT1H33M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH2OASBN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 10. `off_034mJJWCjth9ZE2zwOkMZu`

USD 163.40 total for 1 traveler(s); 0 connection(s); duration 88 minutes.
Details: ok; pre-detail fare: 163.40; expiry: 2026-10-26T00:47:07.507503Z.

- segment_035: SFO → LAX; 2026-11-15T06:40:00 → 2026-11-15T08:08:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT1H28M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH2OASMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 11. `off_034mJJWCjth9ZE2zwOkMa0`

USD 173.40 total for 1 traveler(s); 0 connection(s); duration 96 minutes.
Details: ok; pre-detail fare: 173.40; expiry: 2026-10-26T00:47:08.294512Z.

- segment_043: SFO → SNA; 2026-11-15T13:29:00 → 2026-11-15T15:05:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT1H36M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH2OASMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 12. `off_034mJJWCjth9ZE2zwOkMaF`

USD 233.40 total for 1 traveler(s); 0 connection(s); duration 88 minutes.
Details: ok; pre-detail fare: 233.40; expiry: 2026-10-26T00:47:09.185339Z.

- segment_060: SFO → LAX; 2026-11-15T09:43:00 → 2026-11-15T11:11:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT1H28M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH2OASMR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 13. `off_034mJJWCjth9ZE2zwOkMaC`

USD 233.40 total for 1 traveler(s); 0 connection(s); duration 89 minutes.
Details: ok; pre-detail fare: 233.40; expiry: 2026-10-26T00:47:10.298752Z.

- segment_057: SFO → LAX; 2026-11-15T22:06:00 → 2026-11-15T23:35:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT1H29M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH2OASMR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 14. `off_034mJJWCjth9ZE2zwOkMaK`

USD 243.40 total for 1 traveler(s); 0 connection(s); duration 96 minutes.
Details: ok; pre-detail fare: 243.40; expiry: 2026-10-26T00:47:11.370808Z.

- segment_065: SFO → SNA; 2026-11-15T13:29:00 → 2026-11-15T15:05:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT1H36M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH2OASMR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 15. `off_034mJJWCjth9ZE2zwOkMaS`

USD 351.19 total for 1 traveler(s); 1 connection(s); duration 400 minutes.
Details: ok; pre-detail fare: 351.19; expiry: 2026-10-26T00:47:12.333301Z.

- segment_075: SFO → SEA; 2026-11-15T08:33:00 → 2026-11-15T10:52:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H19M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH2OAVBN.
- segment_076: SEA → ONT; 2026-11-15T12:31:00 → 2026-11-15T15:13:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H42M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH2OASBN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 16. `off_034mJJWCjth9ZE2zwOkMad`

USD 443.20 total for 1 traveler(s); 1 connection(s); duration 479 minutes.
Details: ok; pre-detail fare: 443.20; expiry: 2026-10-26T00:47:13.547327Z.

- segment_097: SFO → SEA; 2026-11-15T06:08:00 → 2026-11-15T08:22:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H14M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VH4OASMN.
- segment_098: SEA → LGB; 2026-11-15T11:21:00 → 2026-11-15T14:07:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H46M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis OH2OAVMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 17. `off_034mJJWCjth9ZE2zwOkMaf`

USD 471.20 total for 1 traveler(s); 1 connection(s); duration 322 minutes.
Details: ok; pre-detail fare: 471.20; expiry: 2026-10-26T00:47:14.831715Z.

- segment_101: SFO → PDX; 2026-11-15T14:47:00 → 2026-11-15T16:34:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT1H47M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis OH2OASMN.
- segment_102: PDX → BUR; 2026-11-15T17:50:00 → 2026-11-15T20:09:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H19M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH4OASMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 18. `off_034mJJWCjth9ZE2zwOkMan`

USD 556.20 total for 1 traveler(s); 1 connection(s); duration 448 minutes.
Details: ok; pre-detail fare: 556.20; expiry: 2026-10-26T00:47:15.844092Z.

- segment_117: SFO → SEA; 2026-11-15T06:08:00 → 2026-11-15T08:22:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H14M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VH4OASMN.
- segment_118: SEA → BUR; 2026-11-15T10:54:00 → 2026-11-15T13:36:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H42M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH4OASMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 19. `off_034mJJWCjth9ZE2zwOkMay`

USD 631.20 total for 1 traveler(s); 1 connection(s); duration 322 minutes.
Details: ok; pre-detail fare: 631.20; expiry: 2026-10-26T00:47:16.992153Z.

- segment_139: SFO → PDX; 2026-11-15T14:47:00 → 2026-11-15T16:34:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT1H47M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis OH2OASMR.
- segment_140: PDX → BUR; 2026-11-15T17:50:00 → 2026-11-15T20:09:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H19M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH4OASMR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 20. `off_034mJJWCjth9ZE2zwOkMb6`

USD 726.20 total for 1 traveler(s); 1 connection(s); duration 448 minutes.
Details: ok; pre-detail fare: 726.20; expiry: 2026-10-26T00:47:17.978762Z.

- segment_155: SFO → SEA; 2026-11-15T06:08:00 → 2026-11-15T08:22:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H14M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VH4OASMR.
- segment_156: SEA → BUR; 2026-11-15T10:54:00 → 2026-11-15T13:36:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H42M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH4OASMR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}


## search-02-sparse: JFK → LAX, 2026-11-29

Travelers: 1. Environment: test. Captured: 2026-10-25T23:47:38.664831+00:00. Candidate hash: `5273ef7a14a66b4818d8312bc7095a5e42d8303f1e44d2495b584ff28b1b87c0`.

Traveler: Fly economy. Favor a practical departure time and a short trip.

Translated preferences:

```json
{
  "cabin_class": "economy",
  "max_connections": null,
  "departure_time_from": null,
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": null,
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [],
  "checked_bags_per_traveler": 0,
  "require_included_checked_bags": false,
  "requirements": "Favor a practical departure time and a short trip.",
  "summary": "economy; see normalized requirements"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJJzuKjmBL4HTVPhFZo`

USD 162.31 total for 1 traveler(s); 0 connection(s); duration 352 minutes.
Details: ok; pre-detail fare: 162.31; expiry: 2026-10-26T00:17:18.266623Z.

- segment_001: JFK → LAX; 2026-11-29T21:40:00 → 2026-11-30T00:32:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT5H52M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_001; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "30.00", "penalty_currency": "USD"}}

### 2. `off_034mJJzucrutoL7BxwLgQq`

USD 170.82 total for 1 traveler(s); 0 connection(s); duration 352 minutes.
Details: ok; pre-detail fare: 170.82; expiry: 2026-10-26T00:17:18.269108Z.

- segment_002: JFK → LAX; 2026-11-29T21:40:00 → 2026-11-30T00:32:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT5H52M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 3. `off_034mJJzuKjmBL4HTVPhnfs`

USD 175.31 total for 1 traveler(s); 0 connection(s); duration 352 minutes.
Details: ok; pre-detail fare: 175.31; expiry: 2026-10-26T00:17:18.266597Z.

- segment_003: JFK → LAX; 2026-11-29T21:40:00 → 2026-11-30T00:32:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT5H52M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_002: USD 20.00; passengers passenger_001; segments segment_003; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "30.00", "penalty_currency": "USD"}}

### 4. `off_034mJJzuQmUQA9tNev9A5Q`

USD 176.04 total for 1 traveler(s); 0 connection(s); duration 352 minutes.
Details: ok; pre-detail fare: 176.04; expiry: 2026-10-26T00:17:18.266777Z.

- segment_004: JFK → LAX; 2026-11-29T21:40:00 → 2026-11-30T00:32:00; marketing IB (Iberia), operating IB (Iberia); segment duration PT5H52M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "30.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 5. `off_034mJK2LEUKIxAhUvkhJLs`

USD 221.94 total for 1 traveler(s); 1 connection(s); duration 547 minutes.
Details: ok; pre-detail fare: 221.94; expiry: 2026-10-26T00:47:22.346428Z.

- segment_005: JFK → SFO; 2026-11-29T17:25:00 → 2026-11-29T21:06:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT6H41M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis GH2OAJMN.
- segment_006: SFO → LAX; 2026-11-29T21:58:00 → 2026-11-29T23:32:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT1H34M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis GH2OAJMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 6. `off_034mJK2LEUKIxAhUvkhJLt`

USD 238.39 total for 1 traveler(s); 1 connection(s); duration 528 minutes.
Details: ok; pre-detail fare: 238.39; expiry: 2026-10-26T00:47:23.396055Z.

- segment_007: JFK → MSP; 2026-11-29T11:32:00 → 2026-11-29T13:44:00; marketing SY (Sun Country), operating SY (Sun Country); segment duration PT3H12M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis V2DACAY.
- segment_008: MSP → LAX; 2026-11-29T15:25:00 → 2026-11-29T17:20:00; marketing SY (Sun Country), operating SY (Sun Country); segment duration PT3H55M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis W2DACAY.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 7. `off_034mJK2LEUKIxAhUvkhJLu`

USD 253.20 total for 1 traveler(s); 1 connection(s); duration 601 minutes.
Details: ok; pre-detail fare: 253.20; expiry: 2026-10-26T00:47:24.544018Z.

- segment_009: JFK → SEA; 2026-11-29T16:30:00 → 2026-11-29T19:55:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT6H25M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis OH4OAJMN.
- segment_010: SEA → ONT; 2026-11-29T20:58:00 → 2026-11-29T23:31:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H33M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis OH4OAJMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 8. `off_034mJK2LEUKIxAhUvkhJLx`

USD 439.20 total for 1 traveler(s); 1 connection(s); duration 774 minutes.
Details: ok; pre-detail fare: 439.20; expiry: 2026-10-26T00:47:25.510471Z.

- segment_015: JFK → SEA; 2026-11-29T07:00:00 → 2026-11-29T10:23:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT6H23M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH4OAJMN.
- segment_016: SEA → BUR; 2026-11-29T14:23:00 → 2026-11-29T16:54:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H31M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH4OAJMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 9. `off_034mJK2LEUKIxAhUvkhJLy`

USD 522.20 total for 1 traveler(s); 1 connection(s); duration 703 minutes.
Details: ok; pre-detail fare: 522.20; expiry: 2026-10-26T00:47:26.656056Z.

- segment_017: JFK → SEA; 2026-11-29T07:00:00 → 2026-11-29T10:23:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT6H23M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VH0OAJMN.
- segment_018: SEA → SNA; 2026-11-29T12:59:00 → 2026-11-29T15:43:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H44M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VH0OAJMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 10. `off_034mJK2LEUKIxAhUvkhJM0`

USD 523.20 total for 1 traveler(s); 1 connection(s); duration 714 minutes.
Details: ok; pre-detail fare: 523.20; expiry: 2026-10-26T00:47:27.582103Z.

- segment_021: JFK → SEA; 2026-11-29T07:00:00 → 2026-11-29T10:23:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT6H23M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VH4OAJMN.
- segment_022: SEA → LAX; 2026-11-29T13:14:00 → 2026-11-29T15:54:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H40M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VH4OAJMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 11. `off_034mJK2LEUKIxAhUvkhJM4`

USD 559.20 total for 1 traveler(s); 1 connection(s); duration 774 minutes.
Details: ok; pre-detail fare: 559.20; expiry: 2026-10-26T00:47:28.407934Z.

- segment_029: JFK → SEA; 2026-11-29T07:00:00 → 2026-11-29T10:23:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT6H23M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH4OAJMR.
- segment_030: SEA → BUR; 2026-11-29T14:23:00 → 2026-11-29T16:54:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H31M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH4OAJMR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 12. `off_034mJK2LEUKIxAhUvkhJM8`

USD 668.20 total for 1 traveler(s); 1 connection(s); duration 620 minutes.
Details: ok; pre-detail fare: 668.20; expiry: 2026-10-26T00:47:29.568124Z.

- segment_037: JFK → SEA; 2026-11-29T07:00:00 → 2026-11-29T10:23:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT6H23M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VH4OAJMR.
- segment_038: SEA → LAX; 2026-11-29T11:30:00 → 2026-11-29T14:20:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H50M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VH4OAJMR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 13. `off_034mJK2LEUKIxAhUvkhJM7`

USD 668.20 total for 1 traveler(s); 1 connection(s); duration 714 minutes.
Details: ok; pre-detail fare: 668.20; expiry: 2026-10-26T00:47:30.423317Z.

- segment_035: JFK → SEA; 2026-11-29T07:00:00 → 2026-11-29T10:23:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT6H23M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VH4OAJMR.
- segment_036: SEA → LAX; 2026-11-29T13:14:00 → 2026-11-29T15:54:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H40M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VH4OAJMR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 14. `off_034mJK1CwvruoutULZluXG`

USD 1260.17 total for 1 traveler(s); 1 connection(s); duration 814 minutes.
Details: ok; pre-detail fare: 1259.63; expiry: 2026-10-26T00:17:30.000000Z.

- segment_055: JFK → PTY; 2026-11-29T01:16:00 → 2026-11-29T06:37:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H21M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis ELA8TZ1F.
- segment_056: PTY → LAX; 2026-11-29T07:55:00 → 2026-11-29T11:50:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT6H55M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis LLA8TZ1F.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "600", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "USD"}}

### 15. `off_034mJK1CwvruoutULZluXE`

USD 1260.17 total for 1 traveler(s); 1 connection(s); duration 1016 minutes.
Details: ok; pre-detail fare: 1259.63; expiry: 2026-10-26T00:17:32.000000Z.

- segment_051: JFK → PTY; 2026-11-29T08:33:00 → 2026-11-29T14:06:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H33M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis ELA8TZ1F.
- segment_052: PTY → LAX; 2026-11-29T18:33:00 → 2026-11-29T22:29:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT6H56M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis LLA8TZ1F.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "600", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "USD"}}

### 16. `off_034mJK1CwvruoutULZluXC`

USD 1260.17 total for 1 traveler(s); 1 connection(s); duration 1389 minutes.
Details: ok; pre-detail fare: 1259.63; expiry: 2026-10-26T00:17:33.000000Z.

- segment_047: JFK → PTY; 2026-11-29T02:20:00 → 2026-11-29T07:41:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H21M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis ELA8TZ1F.
- segment_048: PTY → LAX; 2026-11-29T18:33:00 → 2026-11-29T22:29:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT6H56M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis LLA8TZ1F.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "600", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "USD"}}

### 17. `off_034mJK1CwvruoutULZluXN`

USD 1894.42 total for 1 traveler(s); 1 connection(s); duration 814 minutes.
Details: ok; pre-detail fare: 1894.42; expiry: 2026-10-26T00:17:34.000000Z.

- segment_069: JFK → PTY; 2026-11-29T01:16:00 → 2026-11-29T06:37:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H21M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis HLAAOY1N.
- segment_070: PTY → LAX; 2026-11-29T07:55:00 → 2026-11-29T11:50:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT6H55M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QLAAOY1N.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 18. `off_034mJK1CwvruoutULZluXM`

USD 1894.42 total for 1 traveler(s); 1 connection(s); duration 992 minutes.
Details: ok; pre-detail fare: 1894.42; expiry: 2026-10-26T00:17:35.000000Z.

- segment_067: JFK → PTY; 2026-11-29T02:20:00 → 2026-11-29T07:41:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H21M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis HLAAOY1N.
- segment_068: PTY → LAX; 2026-11-29T11:57:00 → 2026-11-29T15:52:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT6H55M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QLAAOY1N.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 19. `off_034mJK1CwvruoutULZluXK`

USD 1894.42 total for 1 traveler(s); 1 connection(s); duration 1056 minutes.
Details: ok; pre-detail fare: 1894.42; expiry: 2026-10-26T00:17:36.000000Z.

- segment_063: JFK → PTY; 2026-11-29T01:16:00 → 2026-11-29T06:37:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H21M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis HLAAOY1N.
- segment_064: PTY → LAX; 2026-11-29T11:57:00 → 2026-11-29T15:52:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT6H55M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QLAAOY1N.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 20. `off_034mJK1CwvruoutULZluXI`

USD 1894.42 total for 1 traveler(s); 1 connection(s); duration 1453 minutes.
Details: ok; pre-detail fare: 1894.42; expiry: 2026-10-26T00:17:37.000000Z.

- segment_059: JFK → PTY; 2026-11-29T01:16:00 → 2026-11-29T06:37:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H21M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis HLAAOY1N.
- segment_060: PTY → LAX; 2026-11-29T18:33:00 → 2026-11-29T22:29:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT6H56M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QLAAOY1N.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}


## search-02-moderate: JFK → LAX, 2026-11-29

Travelers: 1. Environment: test. Captured: 2026-10-25T23:47:38.664831+00:00. Candidate hash: `5273ef7a14a66b4818d8312bc7095a5e42d8303f1e44d2495b584ff28b1b87c0`.

Traveler: Fly economy. Up to 2 connection(s) are acceptable. Prefer operating airline(s) American Airlines (AA). I need 1 checked bag(s) per traveler. Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. I would pay up to USD 75 more per traveler to shorten the trip by at least two hours; otherwise prioritize cost.

Translated preferences:

```json
{
  "cabin_class": "economy",
  "max_connections": 2,
  "departure_time_from": null,
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": null,
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [
    "AA"
  ],
  "checked_bags_per_traveler": 1,
  "require_included_checked_bags": false,
  "requirements": "Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. I would pay up to USD 75 more per traveler to shorten the trip by at least two hours; otherwise prioritize cost.",
  "summary": "economy; maximum 2 connection(s); 1 checked bag(s) per traveler"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJJzuKjmBL4HTVPhFZo`

USD 162.31 total for 1 traveler(s); 0 connection(s); duration 352 minutes.
Details: ok; pre-detail fare: 162.31; expiry: 2026-10-26T00:17:18.266623Z.

- segment_001: JFK → LAX; 2026-11-29T21:40:00 → 2026-11-30T00:32:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT5H52M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_001; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "30.00", "penalty_currency": "USD"}}

### 2. `off_034mJJzucrutoL7BxwLgQq`

USD 170.82 total for 1 traveler(s); 0 connection(s); duration 352 minutes.
Details: ok; pre-detail fare: 170.82; expiry: 2026-10-26T00:17:18.269108Z.

- segment_002: JFK → LAX; 2026-11-29T21:40:00 → 2026-11-30T00:32:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT5H52M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 3. `off_034mJJzuKjmBL4HTVPhnfs`

USD 175.31 total for 1 traveler(s); 0 connection(s); duration 352 minutes.
Details: ok; pre-detail fare: 175.31; expiry: 2026-10-26T00:17:18.266597Z.

- segment_003: JFK → LAX; 2026-11-29T21:40:00 → 2026-11-30T00:32:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT5H52M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_002: USD 20.00; passengers passenger_001; segments segment_003; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "30.00", "penalty_currency": "USD"}}

### 4. `off_034mJJzuQmUQA9tNev9A5Q`

USD 176.04 total for 1 traveler(s); 0 connection(s); duration 352 minutes.
Details: ok; pre-detail fare: 176.04; expiry: 2026-10-26T00:17:18.266777Z.

- segment_004: JFK → LAX; 2026-11-29T21:40:00 → 2026-11-30T00:32:00; marketing IB (Iberia), operating IB (Iberia); segment duration PT5H52M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "30.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 5. `off_034mJK2LEUKIxAhUvkhJLs`

USD 221.94 total for 1 traveler(s); 1 connection(s); duration 547 minutes.
Details: ok; pre-detail fare: 221.94; expiry: 2026-10-26T00:47:22.346428Z.

- segment_005: JFK → SFO; 2026-11-29T17:25:00 → 2026-11-29T21:06:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT6H41M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis GH2OAJMN.
- segment_006: SFO → LAX; 2026-11-29T21:58:00 → 2026-11-29T23:32:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT1H34M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis GH2OAJMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 6. `off_034mJK2LEUKIxAhUvkhJLt`

USD 238.39 total for 1 traveler(s); 1 connection(s); duration 528 minutes.
Details: ok; pre-detail fare: 238.39; expiry: 2026-10-26T00:47:23.396055Z.

- segment_007: JFK → MSP; 2026-11-29T11:32:00 → 2026-11-29T13:44:00; marketing SY (Sun Country), operating SY (Sun Country); segment duration PT3H12M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis V2DACAY.
- segment_008: MSP → LAX; 2026-11-29T15:25:00 → 2026-11-29T17:20:00; marketing SY (Sun Country), operating SY (Sun Country); segment duration PT3H55M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis W2DACAY.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 7. `off_034mJK2LEUKIxAhUvkhJLu`

USD 253.20 total for 1 traveler(s); 1 connection(s); duration 601 minutes.
Details: ok; pre-detail fare: 253.20; expiry: 2026-10-26T00:47:24.544018Z.

- segment_009: JFK → SEA; 2026-11-29T16:30:00 → 2026-11-29T19:55:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT6H25M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis OH4OAJMN.
- segment_010: SEA → ONT; 2026-11-29T20:58:00 → 2026-11-29T23:31:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H33M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis OH4OAJMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 8. `off_034mJK2LEUKIxAhUvkhJLx`

USD 439.20 total for 1 traveler(s); 1 connection(s); duration 774 minutes.
Details: ok; pre-detail fare: 439.20; expiry: 2026-10-26T00:47:25.510471Z.

- segment_015: JFK → SEA; 2026-11-29T07:00:00 → 2026-11-29T10:23:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT6H23M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH4OAJMN.
- segment_016: SEA → BUR; 2026-11-29T14:23:00 → 2026-11-29T16:54:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H31M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH4OAJMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 9. `off_034mJK2LEUKIxAhUvkhJLy`

USD 522.20 total for 1 traveler(s); 1 connection(s); duration 703 minutes.
Details: ok; pre-detail fare: 522.20; expiry: 2026-10-26T00:47:26.656056Z.

- segment_017: JFK → SEA; 2026-11-29T07:00:00 → 2026-11-29T10:23:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT6H23M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VH0OAJMN.
- segment_018: SEA → SNA; 2026-11-29T12:59:00 → 2026-11-29T15:43:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H44M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VH0OAJMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 10. `off_034mJK2LEUKIxAhUvkhJM0`

USD 523.20 total for 1 traveler(s); 1 connection(s); duration 714 minutes.
Details: ok; pre-detail fare: 523.20; expiry: 2026-10-26T00:47:27.582103Z.

- segment_021: JFK → SEA; 2026-11-29T07:00:00 → 2026-11-29T10:23:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT6H23M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VH4OAJMN.
- segment_022: SEA → LAX; 2026-11-29T13:14:00 → 2026-11-29T15:54:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H40M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VH4OAJMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 11. `off_034mJK2LEUKIxAhUvkhJM4`

USD 559.20 total for 1 traveler(s); 1 connection(s); duration 774 minutes.
Details: ok; pre-detail fare: 559.20; expiry: 2026-10-26T00:47:28.407934Z.

- segment_029: JFK → SEA; 2026-11-29T07:00:00 → 2026-11-29T10:23:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT6H23M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH4OAJMR.
- segment_030: SEA → BUR; 2026-11-29T14:23:00 → 2026-11-29T16:54:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H31M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH4OAJMR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 12. `off_034mJK2LEUKIxAhUvkhJM8`

USD 668.20 total for 1 traveler(s); 1 connection(s); duration 620 minutes.
Details: ok; pre-detail fare: 668.20; expiry: 2026-10-26T00:47:29.568124Z.

- segment_037: JFK → SEA; 2026-11-29T07:00:00 → 2026-11-29T10:23:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT6H23M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VH4OAJMR.
- segment_038: SEA → LAX; 2026-11-29T11:30:00 → 2026-11-29T14:20:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H50M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VH4OAJMR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 13. `off_034mJK2LEUKIxAhUvkhJM7`

USD 668.20 total for 1 traveler(s); 1 connection(s); duration 714 minutes.
Details: ok; pre-detail fare: 668.20; expiry: 2026-10-26T00:47:30.423317Z.

- segment_035: JFK → SEA; 2026-11-29T07:00:00 → 2026-11-29T10:23:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT6H23M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VH4OAJMR.
- segment_036: SEA → LAX; 2026-11-29T13:14:00 → 2026-11-29T15:54:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H40M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VH4OAJMR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 14. `off_034mJK1CwvruoutULZluXG`

USD 1260.17 total for 1 traveler(s); 1 connection(s); duration 814 minutes.
Details: ok; pre-detail fare: 1259.63; expiry: 2026-10-26T00:17:30.000000Z.

- segment_055: JFK → PTY; 2026-11-29T01:16:00 → 2026-11-29T06:37:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H21M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis ELA8TZ1F.
- segment_056: PTY → LAX; 2026-11-29T07:55:00 → 2026-11-29T11:50:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT6H55M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis LLA8TZ1F.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "600", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "USD"}}

### 15. `off_034mJK1CwvruoutULZluXE`

USD 1260.17 total for 1 traveler(s); 1 connection(s); duration 1016 minutes.
Details: ok; pre-detail fare: 1259.63; expiry: 2026-10-26T00:17:32.000000Z.

- segment_051: JFK → PTY; 2026-11-29T08:33:00 → 2026-11-29T14:06:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H33M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis ELA8TZ1F.
- segment_052: PTY → LAX; 2026-11-29T18:33:00 → 2026-11-29T22:29:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT6H56M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis LLA8TZ1F.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "600", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "USD"}}

### 16. `off_034mJK1CwvruoutULZluXC`

USD 1260.17 total for 1 traveler(s); 1 connection(s); duration 1389 minutes.
Details: ok; pre-detail fare: 1259.63; expiry: 2026-10-26T00:17:33.000000Z.

- segment_047: JFK → PTY; 2026-11-29T02:20:00 → 2026-11-29T07:41:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H21M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis ELA8TZ1F.
- segment_048: PTY → LAX; 2026-11-29T18:33:00 → 2026-11-29T22:29:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT6H56M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis LLA8TZ1F.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "600", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "USD"}}

### 17. `off_034mJK1CwvruoutULZluXN`

USD 1894.42 total for 1 traveler(s); 1 connection(s); duration 814 minutes.
Details: ok; pre-detail fare: 1894.42; expiry: 2026-10-26T00:17:34.000000Z.

- segment_069: JFK → PTY; 2026-11-29T01:16:00 → 2026-11-29T06:37:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H21M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis HLAAOY1N.
- segment_070: PTY → LAX; 2026-11-29T07:55:00 → 2026-11-29T11:50:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT6H55M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QLAAOY1N.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 18. `off_034mJK1CwvruoutULZluXM`

USD 1894.42 total for 1 traveler(s); 1 connection(s); duration 992 minutes.
Details: ok; pre-detail fare: 1894.42; expiry: 2026-10-26T00:17:35.000000Z.

- segment_067: JFK → PTY; 2026-11-29T02:20:00 → 2026-11-29T07:41:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H21M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis HLAAOY1N.
- segment_068: PTY → LAX; 2026-11-29T11:57:00 → 2026-11-29T15:52:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT6H55M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QLAAOY1N.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 19. `off_034mJK1CwvruoutULZluXK`

USD 1894.42 total for 1 traveler(s); 1 connection(s); duration 1056 minutes.
Details: ok; pre-detail fare: 1894.42; expiry: 2026-10-26T00:17:36.000000Z.

- segment_063: JFK → PTY; 2026-11-29T01:16:00 → 2026-11-29T06:37:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H21M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis HLAAOY1N.
- segment_064: PTY → LAX; 2026-11-29T11:57:00 → 2026-11-29T15:52:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT6H55M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QLAAOY1N.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 20. `off_034mJK1CwvruoutULZluXI`

USD 1894.42 total for 1 traveler(s); 1 connection(s); duration 1453 minutes.
Details: ok; pre-detail fare: 1894.42; expiry: 2026-10-26T00:17:37.000000Z.

- segment_059: JFK → PTY; 2026-11-29T01:16:00 → 2026-11-29T06:37:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H21M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis HLAAOY1N.
- segment_060: PTY → LAX; 2026-11-29T18:33:00 → 2026-11-29T22:29:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT6H56M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QLAAOY1N.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}


## search-03-sparse: BOS → MIA, 2026-12-13

Travelers: 1. Environment: test. Captured: 2026-10-25T23:47:58.559845+00:00. Candidate hash: `d141fd4f1320c1e4afbe078f4fa4c57b85eccb491c6e14e3460487c5670b76b5`.

Traveler: Fly economy. Balance price with journey duration; avoid a long detour for a tiny saving.

Translated preferences:

```json
{
  "cabin_class": "economy",
  "max_connections": null,
  "departure_time_from": null,
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": null,
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [],
  "checked_bags_per_traveler": 0,
  "require_included_checked_bags": false,
  "requirements": "Balance price with journey duration; avoid a long detour for a tiny saving.",
  "summary": "economy; see normalized requirements"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJKWFtC1N98rL30sZ7I`

USD 98.80 total for 1 traveler(s); 0 connection(s); duration 197 minutes.
Details: ok; pre-detail fare: 98.80; expiry: 2026-10-26T00:17:38.840345Z.

- segment_001: BOS → MIA; 2026-12-13T09:17:00 → 2026-12-13T12:34:00; marketing IB (Iberia), operating IB (Iberia); segment duration PT3H17M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "20.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "20.00", "penalty_currency": "USD"}}

### 2. `off_034mJKWFV1APqmPiQyuTDc`

USD 100.90 total for 1 traveler(s); 0 connection(s); duration 197 minutes.
Details: ok; pre-detail fare: 100.90; expiry: 2026-10-26T00:17:38.836715Z.

- segment_002: BOS → MIA; 2026-12-13T09:17:00 → 2026-12-13T12:34:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT3H17M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "20.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 3. `off_034mJKWFzEjbyETFCWbnhw`

USD 104.15 total for 1 traveler(s); 0 connection(s); duration 197 minutes.
Details: ok; pre-detail fare: 104.15; expiry: 2026-10-26T00:17:38.841499Z.

- segment_003: BOS → MIA; 2026-12-13T09:17:00 → 2026-12-13T12:34:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT3H17M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 4. `off_034mJKWFh6atUxdWjzWy9o`

USD 104.39 total for 1 traveler(s); 0 connection(s); duration 197 minutes.
Details: ok; pre-detail fare: 104.39; expiry: 2026-10-26T00:17:38.837830Z.

- segment_004: BOS → MIA; 2026-12-13T09:17:00 → 2026-12-13T12:34:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT3H17M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_002: USD 20.00; passengers passenger_001; segments segment_004; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "20.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 5. `off_034mJKXaMDfeHi5Ynqu2Ak`

USD 1207.49 total for 1 traveler(s); 1 connection(s); duration 612 minutes.
Details: ok; pre-detail fare: 1207.49; expiry: 2026-10-26T00:17:41.000000Z.

- segment_009: BOS → PTY; 2026-12-13T14:43:00 → 2026-12-13T20:41:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H58M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis ELA8TZ1F.
- segment_010: PTY → MIA; 2026-12-13T21:48:00 → 2026-12-14T00:55:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis ULAAOZ1F.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "600", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "USD"}}

### 6. `off_034mJKXaMDfeHi5Ynqu2Aj`

USD 1207.49 total for 1 traveler(s); 1 connection(s); duration 693 minutes.
Details: ok; pre-detail fare: 1207.49; expiry: 2026-10-26T00:17:42.000000Z.

- segment_007: BOS → PTY; 2026-12-13T07:34:00 → 2026-12-13T13:33:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H59M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis ELA8TZ1F.
- segment_008: PTY → MIA; 2026-12-13T16:00:00 → 2026-12-13T19:07:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis ULAAOZ1F.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "600", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "USD"}}

### 7. `off_034mJKXaMDfeHi5Ynqu2Ai`

USD 1207.49 total for 1 traveler(s); 1 connection(s); duration 1041 minutes.
Details: ok; pre-detail fare: 1207.49; expiry: 2026-10-26T00:17:43.000000Z.

- segment_005: BOS → PTY; 2026-12-13T07:34:00 → 2026-12-13T13:33:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H59M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis ELA8TZ1F.
- segment_006: PTY → MIA; 2026-12-13T21:48:00 → 2026-12-14T00:55:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis ULAAOZ1F.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "600", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "USD"}}

### 8. `off_034mJKXaMDfeHi5Ynqu2Al`

USD 1238.67 total for 1 traveler(s); 1 connection(s); duration 1242 minutes.
Details: ok; pre-detail fare: 1238.67; expiry: 2026-10-26T00:17:44.000000Z.

- segment_011: BOS → PTY; 2026-12-13T14:43:00 → 2026-12-13T20:41:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H58M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis WLA2TZ1F.
- segment_012: PTY → MIA; 2026-12-14T08:16:00 → 2026-12-14T11:25:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H9M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis ULAAOZ1F.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "600", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "USD"}}

### 9. `off_034mJKXaMDfeHi5Ynqu2Ap`

USD 1352.62 total for 1 traveler(s); 1 connection(s); duration 612 minutes.
Details: ok; pre-detail fare: 1352.62; expiry: 2026-10-26T00:17:45.000000Z.

- segment_019: BOS → PTY; 2026-12-13T14:43:00 → 2026-12-13T20:41:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H58M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QLAAOY1N.
- segment_020: PTY → MIA; 2026-12-13T21:48:00 → 2026-12-14T00:55:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis ULAAOZ1N.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 10. `off_034mJKXaMDfeHi5Ynqu2Ao`

USD 1352.62 total for 1 traveler(s); 1 connection(s); duration 693 minutes.
Details: ok; pre-detail fare: 1352.62; expiry: 2026-10-26T00:17:46.000000Z.

- segment_017: BOS → PTY; 2026-12-13T07:34:00 → 2026-12-13T13:33:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H59M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QLAAOY1N.
- segment_018: PTY → MIA; 2026-12-13T16:00:00 → 2026-12-13T19:07:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis ULAAOZ1N.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 11. `off_034mJKXaMDfeHi5Ynqu2An`

USD 1352.62 total for 1 traveler(s); 1 connection(s); duration 1041 minutes.
Details: ok; pre-detail fare: 1352.62; expiry: 2026-10-26T00:17:47.000000Z.

- segment_015: BOS → PTY; 2026-12-13T07:34:00 → 2026-12-13T13:33:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H59M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QLAAOY1N.
- segment_016: PTY → MIA; 2026-12-13T21:48:00 → 2026-12-14T00:55:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis ULAAOZ1N.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 12. `off_034mJKXaMDfeHi5Ynqu2Am`

USD 1352.62 total for 1 traveler(s); 1 connection(s); duration 1242 minutes.
Details: ok; pre-detail fare: 1352.62; expiry: 2026-10-26T00:17:48.000000Z.

- segment_013: BOS → PTY; 2026-12-13T14:43:00 → 2026-12-13T20:41:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H58M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QLAAOY1N.
- segment_014: PTY → MIA; 2026-12-14T08:16:00 → 2026-12-14T11:25:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H9M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis ULAAOZ1N.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 13. `off_034mJKXaMDfeHi5Ynqu2As`

USD 1893.34 total for 1 traveler(s); 1 connection(s); duration 595 minutes.
Details: ok; pre-detail fare: 1893.34; expiry: 2026-10-26T00:17:49.000000Z.

- segment_025: BOS → PTY; 2026-12-13T14:43:00 → 2026-12-13T20:41:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H58M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis MAAAOY1N.
- segment_026: PTY → MIA; 2026-12-13T21:31:00 → 2026-12-14T00:38:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis MAAAOZ1N.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 14. `off_034mJKXaMDfeHi5Ynqu2Ar`

USD 1893.34 total for 1 traveler(s); 1 connection(s); duration 843 minutes.
Details: ok; pre-detail fare: 1893.34; expiry: 2026-10-26T00:17:51.000000Z.

- segment_023: BOS → PTY; 2026-12-13T07:34:00 → 2026-12-13T13:33:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H59M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis MAAAOY1N.
- segment_024: PTY → MIA; 2026-12-13T18:30:00 → 2026-12-13T21:37:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis MAAAOZ1N.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 15. `off_034mJKXaMDfeHi5Ynqu2Aq`

USD 1893.34 total for 1 traveler(s); 1 connection(s); duration 1024 minutes.
Details: ok; pre-detail fare: 1893.34; expiry: 2026-10-26T00:17:52.000000Z.

- segment_021: BOS → PTY; 2026-12-13T07:34:00 → 2026-12-13T13:33:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H59M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis MAAAOY1N.
- segment_022: PTY → MIA; 2026-12-13T21:31:00 → 2026-12-14T00:38:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis MAAAOZ1N.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 16. `off_034mJKXaMDfeHi5Ynqu2At`

USD 2029.86 total for 1 traveler(s); 1 connection(s); duration 828 minutes.
Details: ok; pre-detail fare: 2029.86; expiry: 2026-10-26T00:17:53.000000Z.

- segment_027: BOS → PTY; 2026-12-13T07:34:00 → 2026-12-13T13:33:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H59M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis BAAAOY1N.
- segment_028: PTY → MIA; 2026-12-13T18:15:00 → 2026-12-13T21:22:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis BAAAOZ1N.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 17. `off_034mJKXaMDfeHi5Ynqu2Aw`

USD 2085.77 total for 1 traveler(s); 1 connection(s); duration 595 minutes.
Details: ok; pre-detail fare: 2085.77; expiry: 2026-10-26T00:17:54.000000Z.

- segment_033: BOS → PTY; 2026-12-13T14:43:00 → 2026-12-13T20:41:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H58M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis MAAAOY1F.
- segment_034: PTY → MIA; 2026-12-13T21:31:00 → 2026-12-14T00:38:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis MAAAOZ1F.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "600", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "USD"}}

### 18. `off_034mJKXaMDfeHi5Ynqu2Av`

USD 2085.77 total for 1 traveler(s); 1 connection(s); duration 843 minutes.
Details: ok; pre-detail fare: 2085.77; expiry: 2026-10-26T00:17:55.000000Z.

- segment_031: BOS → PTY; 2026-12-13T07:34:00 → 2026-12-13T13:33:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H59M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis MAAAOY1F.
- segment_032: PTY → MIA; 2026-12-13T18:30:00 → 2026-12-13T21:37:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis MAAAOZ1F.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "600", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "USD"}}

### 19. `off_034mJKXaMDfeHi5Ynqu2Au`

USD 2085.77 total for 1 traveler(s); 1 connection(s); duration 1024 minutes.
Details: ok; pre-detail fare: 2085.77; expiry: 2026-10-26T00:17:56.000000Z.

- segment_029: BOS → PTY; 2026-12-13T07:34:00 → 2026-12-13T13:33:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H59M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis MAAAOY1F.
- segment_030: PTY → MIA; 2026-12-13T21:31:00 → 2026-12-14T00:38:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis MAAAOZ1F.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "600", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "USD"}}

### 20. `off_034mJKXaMDfeHi5Ynqu2Ax`

USD 2213.69 total for 1 traveler(s); 1 connection(s); duration 828 minutes.
Details: ok; pre-detail fare: 2213.69; expiry: 2026-10-26T00:17:57.000000Z.

- segment_035: BOS → PTY; 2026-12-13T07:34:00 → 2026-12-13T13:33:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H59M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis BAAAOY1F.
- segment_036: PTY → MIA; 2026-12-13T18:15:00 → 2026-12-13T21:22:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis BAAATZ1F.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "600", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "USD"}}


## search-03-moderate: BOS → MIA, 2026-12-13

Travelers: 1. Environment: test. Captured: 2026-10-25T23:47:58.559845+00:00. Candidate hash: `d141fd4f1320c1e4afbe078f4fa4c57b85eccb491c6e14e3460487c5670b76b5`.

Traveler: Fly economy. Nonstop only. Prefer operating airline(s) American Airlines (AA). I need 2 checked bag(s) per traveler. Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. Prioritize the lowest total cost; airline preference is only a tie-breaker.

Translated preferences:

```json
{
  "cabin_class": "economy",
  "max_connections": 0,
  "departure_time_from": null,
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": null,
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [
    "AA"
  ],
  "checked_bags_per_traveler": 2,
  "require_included_checked_bags": false,
  "requirements": "Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. Prioritize the lowest total cost; airline preference is only a tie-breaker.",
  "summary": "economy; maximum 0 connection(s); 2 checked bag(s) per traveler"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJKWFtC1N98rL30sZ7I`

USD 98.80 total for 1 traveler(s); 0 connection(s); duration 197 minutes.
Details: ok; pre-detail fare: 98.80; expiry: 2026-10-26T00:17:38.840345Z.

- segment_001: BOS → MIA; 2026-12-13T09:17:00 → 2026-12-13T12:34:00; marketing IB (Iberia), operating IB (Iberia); segment duration PT3H17M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "20.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "20.00", "penalty_currency": "USD"}}

### 2. `off_034mJKWFV1APqmPiQyuTDc`

USD 100.90 total for 1 traveler(s); 0 connection(s); duration 197 minutes.
Details: ok; pre-detail fare: 100.90; expiry: 2026-10-26T00:17:38.836715Z.

- segment_002: BOS → MIA; 2026-12-13T09:17:00 → 2026-12-13T12:34:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT3H17M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "20.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 3. `off_034mJKWFzEjbyETFCWbnhw`

USD 104.15 total for 1 traveler(s); 0 connection(s); duration 197 minutes.
Details: ok; pre-detail fare: 104.15; expiry: 2026-10-26T00:17:38.841499Z.

- segment_003: BOS → MIA; 2026-12-13T09:17:00 → 2026-12-13T12:34:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT3H17M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 4. `off_034mJKWFh6atUxdWjzWy9o`

USD 104.39 total for 1 traveler(s); 0 connection(s); duration 197 minutes.
Details: ok; pre-detail fare: 104.39; expiry: 2026-10-26T00:17:38.837830Z.

- segment_004: BOS → MIA; 2026-12-13T09:17:00 → 2026-12-13T12:34:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT3H17M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_002: USD 20.00; passengers passenger_001; segments segment_004; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "20.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 5. `off_034mJKXaMDfeHi5Ynqu2Ak`

USD 1207.49 total for 1 traveler(s); 1 connection(s); duration 612 minutes.
Details: ok; pre-detail fare: 1207.49; expiry: 2026-10-26T00:17:41.000000Z.

- segment_009: BOS → PTY; 2026-12-13T14:43:00 → 2026-12-13T20:41:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H58M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis ELA8TZ1F.
- segment_010: PTY → MIA; 2026-12-13T21:48:00 → 2026-12-14T00:55:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis ULAAOZ1F.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "600", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "USD"}}

### 6. `off_034mJKXaMDfeHi5Ynqu2Aj`

USD 1207.49 total for 1 traveler(s); 1 connection(s); duration 693 minutes.
Details: ok; pre-detail fare: 1207.49; expiry: 2026-10-26T00:17:42.000000Z.

- segment_007: BOS → PTY; 2026-12-13T07:34:00 → 2026-12-13T13:33:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H59M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis ELA8TZ1F.
- segment_008: PTY → MIA; 2026-12-13T16:00:00 → 2026-12-13T19:07:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis ULAAOZ1F.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "600", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "USD"}}

### 7. `off_034mJKXaMDfeHi5Ynqu2Ai`

USD 1207.49 total for 1 traveler(s); 1 connection(s); duration 1041 minutes.
Details: ok; pre-detail fare: 1207.49; expiry: 2026-10-26T00:17:43.000000Z.

- segment_005: BOS → PTY; 2026-12-13T07:34:00 → 2026-12-13T13:33:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H59M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis ELA8TZ1F.
- segment_006: PTY → MIA; 2026-12-13T21:48:00 → 2026-12-14T00:55:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis ULAAOZ1F.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "600", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "USD"}}

### 8. `off_034mJKXaMDfeHi5Ynqu2Al`

USD 1238.67 total for 1 traveler(s); 1 connection(s); duration 1242 minutes.
Details: ok; pre-detail fare: 1238.67; expiry: 2026-10-26T00:17:44.000000Z.

- segment_011: BOS → PTY; 2026-12-13T14:43:00 → 2026-12-13T20:41:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H58M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis WLA2TZ1F.
- segment_012: PTY → MIA; 2026-12-14T08:16:00 → 2026-12-14T11:25:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H9M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis ULAAOZ1F.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "600", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "USD"}}

### 9. `off_034mJKXaMDfeHi5Ynqu2Ap`

USD 1352.62 total for 1 traveler(s); 1 connection(s); duration 612 minutes.
Details: ok; pre-detail fare: 1352.62; expiry: 2026-10-26T00:17:45.000000Z.

- segment_019: BOS → PTY; 2026-12-13T14:43:00 → 2026-12-13T20:41:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H58M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QLAAOY1N.
- segment_020: PTY → MIA; 2026-12-13T21:48:00 → 2026-12-14T00:55:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis ULAAOZ1N.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 10. `off_034mJKXaMDfeHi5Ynqu2Ao`

USD 1352.62 total for 1 traveler(s); 1 connection(s); duration 693 minutes.
Details: ok; pre-detail fare: 1352.62; expiry: 2026-10-26T00:17:46.000000Z.

- segment_017: BOS → PTY; 2026-12-13T07:34:00 → 2026-12-13T13:33:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H59M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QLAAOY1N.
- segment_018: PTY → MIA; 2026-12-13T16:00:00 → 2026-12-13T19:07:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis ULAAOZ1N.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 11. `off_034mJKXaMDfeHi5Ynqu2An`

USD 1352.62 total for 1 traveler(s); 1 connection(s); duration 1041 minutes.
Details: ok; pre-detail fare: 1352.62; expiry: 2026-10-26T00:17:47.000000Z.

- segment_015: BOS → PTY; 2026-12-13T07:34:00 → 2026-12-13T13:33:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H59M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QLAAOY1N.
- segment_016: PTY → MIA; 2026-12-13T21:48:00 → 2026-12-14T00:55:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis ULAAOZ1N.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 12. `off_034mJKXaMDfeHi5Ynqu2Am`

USD 1352.62 total for 1 traveler(s); 1 connection(s); duration 1242 minutes.
Details: ok; pre-detail fare: 1352.62; expiry: 2026-10-26T00:17:48.000000Z.

- segment_013: BOS → PTY; 2026-12-13T14:43:00 → 2026-12-13T20:41:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H58M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QLAAOY1N.
- segment_014: PTY → MIA; 2026-12-14T08:16:00 → 2026-12-14T11:25:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H9M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis ULAAOZ1N.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 13. `off_034mJKXaMDfeHi5Ynqu2As`

USD 1893.34 total for 1 traveler(s); 1 connection(s); duration 595 minutes.
Details: ok; pre-detail fare: 1893.34; expiry: 2026-10-26T00:17:49.000000Z.

- segment_025: BOS → PTY; 2026-12-13T14:43:00 → 2026-12-13T20:41:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H58M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis MAAAOY1N.
- segment_026: PTY → MIA; 2026-12-13T21:31:00 → 2026-12-14T00:38:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis MAAAOZ1N.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 14. `off_034mJKXaMDfeHi5Ynqu2Ar`

USD 1893.34 total for 1 traveler(s); 1 connection(s); duration 843 minutes.
Details: ok; pre-detail fare: 1893.34; expiry: 2026-10-26T00:17:51.000000Z.

- segment_023: BOS → PTY; 2026-12-13T07:34:00 → 2026-12-13T13:33:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H59M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis MAAAOY1N.
- segment_024: PTY → MIA; 2026-12-13T18:30:00 → 2026-12-13T21:37:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis MAAAOZ1N.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 15. `off_034mJKXaMDfeHi5Ynqu2Aq`

USD 1893.34 total for 1 traveler(s); 1 connection(s); duration 1024 minutes.
Details: ok; pre-detail fare: 1893.34; expiry: 2026-10-26T00:17:52.000000Z.

- segment_021: BOS → PTY; 2026-12-13T07:34:00 → 2026-12-13T13:33:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H59M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis MAAAOY1N.
- segment_022: PTY → MIA; 2026-12-13T21:31:00 → 2026-12-14T00:38:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis MAAAOZ1N.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 16. `off_034mJKXaMDfeHi5Ynqu2At`

USD 2029.86 total for 1 traveler(s); 1 connection(s); duration 828 minutes.
Details: ok; pre-detail fare: 2029.86; expiry: 2026-10-26T00:17:53.000000Z.

- segment_027: BOS → PTY; 2026-12-13T07:34:00 → 2026-12-13T13:33:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H59M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis BAAAOY1N.
- segment_028: PTY → MIA; 2026-12-13T18:15:00 → 2026-12-13T21:22:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis BAAAOZ1N.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 17. `off_034mJKXaMDfeHi5Ynqu2Aw`

USD 2085.77 total for 1 traveler(s); 1 connection(s); duration 595 minutes.
Details: ok; pre-detail fare: 2085.77; expiry: 2026-10-26T00:17:54.000000Z.

- segment_033: BOS → PTY; 2026-12-13T14:43:00 → 2026-12-13T20:41:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H58M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis MAAAOY1F.
- segment_034: PTY → MIA; 2026-12-13T21:31:00 → 2026-12-14T00:38:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis MAAAOZ1F.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "600", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "USD"}}

### 18. `off_034mJKXaMDfeHi5Ynqu2Av`

USD 2085.77 total for 1 traveler(s); 1 connection(s); duration 843 minutes.
Details: ok; pre-detail fare: 2085.77; expiry: 2026-10-26T00:17:55.000000Z.

- segment_031: BOS → PTY; 2026-12-13T07:34:00 → 2026-12-13T13:33:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H59M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis MAAAOY1F.
- segment_032: PTY → MIA; 2026-12-13T18:30:00 → 2026-12-13T21:37:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis MAAAOZ1F.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "600", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "USD"}}

### 19. `off_034mJKXaMDfeHi5Ynqu2Au`

USD 2085.77 total for 1 traveler(s); 1 connection(s); duration 1024 minutes.
Details: ok; pre-detail fare: 2085.77; expiry: 2026-10-26T00:17:56.000000Z.

- segment_029: BOS → PTY; 2026-12-13T07:34:00 → 2026-12-13T13:33:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H59M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis MAAAOY1F.
- segment_030: PTY → MIA; 2026-12-13T21:31:00 → 2026-12-14T00:38:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis MAAAOZ1F.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "600", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "USD"}}

### 20. `off_034mJKXaMDfeHi5Ynqu2Ax`

USD 2213.69 total for 1 traveler(s); 1 connection(s); duration 828 minutes.
Details: ok; pre-detail fare: 2213.69; expiry: 2026-10-26T00:17:57.000000Z.

- segment_035: BOS → PTY; 2026-12-13T07:34:00 → 2026-12-13T13:33:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT5H59M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis BAAAOY1F.
- segment_036: PTY → MIA; 2026-12-13T18:15:00 → 2026-12-13T21:22:00; marketing CM (Copa Airlines), operating CM (Copa Airlines); segment duration PT3H7M.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis BAAATZ1F.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "600", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "USD"}}


## search-04-sparse: LHR → CDG, 2026-12-27

Travelers: 1. Environment: test. Captured: 2026-10-25T23:48:23.411015+00:00. Candidate hash: `b9e1d20324f059827df4bf7b219fd5a9e319c80a02dd02cbb963fdb430d71a0c`.

Traveler: Fly economy. Prefer the shortest total journey unless the fare difference is substantial.

Translated preferences:

```json
{
  "cabin_class": "economy",
  "max_connections": null,
  "departure_time_from": null,
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": null,
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [],
  "checked_bags_per_traveler": 0,
  "require_included_checked_bags": false,
  "requirements": "Prefer the shortest total journey unless the fare difference is substantial.",
  "summary": "economy; see normalized requirements"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJL1WZcmXf81tNFmXZo`

USD 41.83 total for 1 traveler(s); 0 connection(s); duration 62 minutes.
Details: ok; pre-detail fare: 41.83; expiry: 2026-10-26T00:17:58.728043Z.

- segment_001: LHR → CDG; 2026-12-27T20:07:00 → 2026-12-27T22:09:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT1H2M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_001; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}}

### 2. `off_034mJL1WrkvG8OrbpmhkPo`

USD 42.22 total for 1 traveler(s); 0 connection(s); duration 62 minutes.
Details: ok; pre-detail fare: 42.22; expiry: 2026-10-26T00:17:58.731549Z.

- segment_002: LHR → CDG; 2026-12-27T20:07:00 → 2026-12-27T22:09:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT1H2M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 3. `off_034mJL1WffUmUDdnWlPS2i`

USD 42.64 total for 1 traveler(s); 0 connection(s); duration 62 minutes.
Details: ok; pre-detail fare: 42.64; expiry: 2026-10-26T00:17:58.729293Z.

- segment_003: LHR → CDG; 2026-12-27T20:07:00 → 2026-12-27T22:09:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT1H2M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_002: USD 20.00; passengers passenger_001; segments segment_003; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 4. `off_034mJL2r2eQonhG785g2DI`

USD 254.81 total for 1 traveler(s); 1 connection(s); duration 235 minutes.
Details: ok; pre-detail fare: 254.81; expiry: 2026-10-26T00:18:00.000000Z.

- segment_004: LHR → FRA; 2026-12-27T13:30:00 → 2026-12-27T16:05:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis SEUNHBX0.
- segment_005: FRA → CDG; 2026-12-27T17:10:00 → 2026-12-27T18:25:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H15M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis WEUNHBX0.

Paid checked-bag services: 
- service_003: USD 45.47; passengers passenger_001; segments segment_004, segment_005; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 5. `off_034mJL2r2eQonhG785g2DL`

USD 254.81 total for 1 traveler(s); 1 connection(s); duration 250 minutes.
Details: ok; pre-detail fare: 254.81; expiry: 2026-10-26T00:18:02.000000Z.

- segment_010: LHR → FRA; 2026-12-27T08:30:00 → 2026-12-27T11:05:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H35M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis SEUNHBX0.
- segment_011: FRA → CDG; 2026-12-27T12:25:00 → 2026-12-27T13:40:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H15M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis WEUNHBX0.

Paid checked-bag services: 
- service_004: USD 45.47; passengers passenger_001; segments segment_010, segment_011; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 6. `off_034mJL2r2eQonhG785g2DM`

USD 254.81 total for 1 traveler(s); 1 connection(s); duration 310 minutes.
Details: ok; pre-detail fare: 254.81; expiry: 2026-10-26T00:18:03.000000Z.

- segment_012: LHR → FRA; 2026-12-27T07:30:00 → 2026-12-27T10:05:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis SEUNHBX0.
- segment_013: FRA → CDG; 2026-12-27T12:25:00 → 2026-12-27T13:40:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H15M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis WEUNHBX0.

Paid checked-bag services: 
- service_005: USD 45.47; passengers passenger_001; segments segment_012, segment_013; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 7. `off_034mJL2r2eQonhG785g2DJ`

USD 254.81 total for 1 traveler(s); 1 connection(s); duration 355 minutes.
Details: ok; pre-detail fare: 254.81; expiry: 2026-10-26T00:18:05.000000Z.

- segment_006: LHR → FRA; 2026-12-27T11:30:00 → 2026-12-27T14:05:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H35M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis SEUNHBX0.
- segment_007: FRA → CDG; 2026-12-27T17:10:00 → 2026-12-27T18:25:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H15M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis WEUNHBX0.

Paid checked-bag services: 
- service_006: USD 45.47; passengers passenger_001; segments segment_006, segment_007; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 8. `off_034mJL2r2eQonhG785g2DP`

USD 277.54 total for 1 traveler(s); 1 connection(s); duration 355 minutes.
Details: ok; pre-detail fare: 277.54; expiry: 2026-10-26T00:18:06.000000Z.

- segment_018: LHR → FRA; 2026-12-27T11:30:00 → 2026-12-27T14:05:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H35M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis SEULGTX0.
- segment_019: FRA → CDG; 2026-12-27T17:10:00 → 2026-12-27T18:25:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H15M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis WEULGTX0.

Paid checked-bag services: 
- service_007: USD 45.47; passengers passenger_001; segments segment_018, segment_019; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 9. `off_034mJL2r2eQonhG785g2DX`

USD 306.83 total for 1 traveler(s); 1 connection(s); duration 470 minutes.
Details: ok; pre-detail fare: 306.83; expiry: 2026-10-26T00:18:07.000000Z.

- segment_034: LHR → MUC; 2026-12-27T08:45:00 → 2026-12-27T11:35:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H50M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis T05CLSE9.
- segment_035: MUC → CDG; 2026-12-27T15:55:00 → 2026-12-27T17:35:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H40M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis T05CLSE9.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "80", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 10. `off_034mJL2r2eQonhG785g2DZ`

USD 327.96 total for 1 traveler(s); 1 connection(s); duration 235 minutes.
Details: ok; pre-detail fare: 327.96; expiry: 2026-10-26T00:18:08.000000Z.

- segment_038: LHR → FRA; 2026-12-27T13:30:00 → 2026-12-27T16:05:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis T05CLSE9.
- segment_039: FRA → CDG; 2026-12-27T17:10:00 → 2026-12-27T18:25:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H15M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis T05CLSE9.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "80", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 11. `off_034mJL2r2eQonhG785g2Df`

USD 329.56 total for 1 traveler(s); 1 connection(s); duration 470 minutes.
Details: ok; pre-detail fare: 329.24; expiry: 2026-10-26T00:18:10.000000Z.

- segment_050: LHR → MUC; 2026-12-27T08:45:00 → 2026-12-27T11:35:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H50M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis T05CLCU9.
- segment_051: MUC → CDG; 2026-12-27T15:55:00 → 2026-12-27T17:35:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H40M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis T05CLCU9.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "80", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 12. `off_034mJL2r2eQonhG785g2Di`

USD 350.69 total for 1 traveler(s); 1 connection(s); duration 475 minutes.
Details: ok; pre-detail fare: 350.37; expiry: 2026-10-26T00:18:11.000000Z.

- segment_056: LHR → FRA; 2026-12-27T09:30:00 → 2026-12-27T12:05:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis T05CLCU9.
- segment_057: FRA → CDG; 2026-12-27T17:10:00 → 2026-12-27T18:25:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H15M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis T05CLCU9.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "80", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 13. `off_034mJL2r2eQonhG785g2Dt`

USD 397.49 total for 1 traveler(s); 1 connection(s); duration 370 minutes.
Details: ok; pre-detail fare: 397.49; expiry: 2026-10-26T00:18:12.000000Z.

- segment_078: LHR → FRA; 2026-12-27T06:30:00 → 2026-12-27T09:05:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H35M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis T05FLXE9.
- segment_079: FRA → CDG; 2026-12-27T12:25:00 → 2026-12-27T13:40:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H15M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis T05FLXE9.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "150", "penalty_currency": "EUR"}}

### 14. `off_034mJL2r2eQonhG785g2Dv`

USD 483.21 total for 1 traveler(s); 1 connection(s); duration 245 minutes.
Details: ok; pre-detail fare: 483.21; expiry: 2026-10-26T00:18:14.000000Z.

- segment_082: LHR → ZRH; 2026-12-27T17:10:00 → 2026-12-27T20:00:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H50M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis SEUNHBX0.
- segment_083: ZRH → CDG; 2026-12-27T20:55:00 → 2026-12-27T22:15:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H20M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis QEUNHBX0.

Paid checked-bag services: 
- service_008: USD 45.47; passengers passenger_001; segments segment_082, segment_083; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 15. `off_034mJL2r2eQonhG785g2Dz`

USD 483.21 total for 1 traveler(s); 1 connection(s); duration 430 minutes.
Details: ok; pre-detail fare: 483.21; expiry: 2026-10-26T00:18:15.000000Z.

- segment_090: LHR → ZRH; 2026-12-27T06:00:00 → 2026-12-27T08:40:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H40M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis SEUNHBX0.
- segment_091: ZRH → CDG; 2026-12-27T12:50:00 → 2026-12-27T14:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H20M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis QEUNHBX0.

Paid checked-bag services: 
- service_009: USD 45.47; passengers passenger_001; segments segment_090, segment_091; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 16. `off_034mJL2r2eQonhG785g2E0`

USD 500.60 total for 1 traveler(s); 1 connection(s); duration 325 minutes.
Details: ok; pre-detail fare: 500.60; expiry: 2026-10-26T00:18:16.000000Z.

- segment_092: LHR → MUC; 2026-12-27T11:10:00 → 2026-12-27T14:00:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H50M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis WEUFLXP0.
- segment_093: MUC → CDG; 2026-12-27T15:55:00 → 2026-12-27T17:35:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H40M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis TEUFLXP0.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "300", "penalty_currency": "EUR"}}

### 17. `off_034mJL2r2eQonhG785g2E6`

USD 524.00 total for 1 traveler(s); 1 connection(s); duration 350 minutes.
Details: ok; pre-detail fare: 524.00; expiry: 2026-10-26T00:18:18.000000Z.

- segment_104: LHR → ZRH; 2026-12-27T12:05:00 → 2026-12-27T14:45:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H40M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis WEUNHBX0.
- segment_105: ZRH → CDG; 2026-12-27T17:40:00 → 2026-12-27T18:55:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H15M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis QEUNHBX0.

Paid checked-bag services: 
- service_010: USD 45.47; passengers passenger_001; segments segment_104, segment_105; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 18. `off_034mJL2r2eQonhG785g2E9`

USD 592.87 total for 1 traveler(s); 1 connection(s); duration 450 minutes.
Details: ok; pre-detail fare: 592.87; expiry: 2026-10-26T00:18:19.000000Z.

- segment_110: LHR → ZRH; 2026-12-27T13:45:00 → 2026-12-27T16:45:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT2H.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis SEUCLSP0.
- segment_111: ZRH → CDG; 2026-12-27T20:55:00 → 2026-12-27T22:15:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H20M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QEUCLSP0.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "160", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 19. `off_034mJL2r2eQonhG785g2EF`

USD 642.88 total for 1 traveler(s); 1 connection(s); duration 450 minutes.
Details: ok; pre-detail fare: 642.56; expiry: 2026-10-26T00:18:21.000000Z.

- segment_122: LHR → ZRH; 2026-12-27T13:45:00 → 2026-12-27T16:45:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT2H.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QETCLCU9.
- segment_123: ZRH → CDG; 2026-12-27T20:55:00 → 2026-12-27T22:15:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H20M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QETCLCU9.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "80", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 20. `off_034mJL2r2eQonhG785g2EL`

USD 688.34 total for 1 traveler(s); 1 connection(s); duration 450 minutes.
Details: ok; pre-detail fare: 688.34; expiry: 2026-10-26T00:18:22.000000Z.

- segment_134: LHR → ZRH; 2026-12-27T13:45:00 → 2026-12-27T16:45:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT2H.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QETFLXE9.
- segment_135: ZRH → CDG; 2026-12-27T20:55:00 → 2026-12-27T22:15:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H20M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QETFLXE9.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "150", "penalty_currency": "EUR"}}


## search-04-moderate: LHR → CDG, 2026-12-27

Travelers: 1. Environment: test. Captured: 2026-10-25T23:48:23.411015+00:00. Candidate hash: `b9e1d20324f059827df4bf7b219fd5a9e319c80a02dd02cbb963fdb430d71a0c`.

Traveler: Fly economy. Up to 2 connection(s) are acceptable. Prefer operating airline(s) Lufthansa (LH), City Airlines (VL). I will not check any bags. Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. I would pay up to USD 75 more per traveler to shorten the trip by at least two hours; otherwise prioritize cost.

Translated preferences:

```json
{
  "cabin_class": "economy",
  "max_connections": 2,
  "departure_time_from": null,
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": null,
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [
    "LH",
    "VL"
  ],
  "checked_bags_per_traveler": 0,
  "require_included_checked_bags": false,
  "requirements": "Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. I would pay up to USD 75 more per traveler to shorten the trip by at least two hours; otherwise prioritize cost.",
  "summary": "economy; maximum 2 connection(s); 0 checked bag(s) per traveler"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJL1WZcmXf81tNFmXZo`

USD 41.83 total for 1 traveler(s); 0 connection(s); duration 62 minutes.
Details: ok; pre-detail fare: 41.83; expiry: 2026-10-26T00:17:58.728043Z.

- segment_001: LHR → CDG; 2026-12-27T20:07:00 → 2026-12-27T22:09:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT1H2M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_001; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}}

### 2. `off_034mJL1WrkvG8OrbpmhkPo`

USD 42.22 total for 1 traveler(s); 0 connection(s); duration 62 minutes.
Details: ok; pre-detail fare: 42.22; expiry: 2026-10-26T00:17:58.731549Z.

- segment_002: LHR → CDG; 2026-12-27T20:07:00 → 2026-12-27T22:09:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT1H2M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 3. `off_034mJL1WffUmUDdnWlPS2i`

USD 42.64 total for 1 traveler(s); 0 connection(s); duration 62 minutes.
Details: ok; pre-detail fare: 42.64; expiry: 2026-10-26T00:17:58.729293Z.

- segment_003: LHR → CDG; 2026-12-27T20:07:00 → 2026-12-27T22:09:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT1H2M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_002: USD 20.00; passengers passenger_001; segments segment_003; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 4. `off_034mJL2r2eQonhG785g2DI`

USD 254.81 total for 1 traveler(s); 1 connection(s); duration 235 minutes.
Details: ok; pre-detail fare: 254.81; expiry: 2026-10-26T00:18:00.000000Z.

- segment_004: LHR → FRA; 2026-12-27T13:30:00 → 2026-12-27T16:05:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis SEUNHBX0.
- segment_005: FRA → CDG; 2026-12-27T17:10:00 → 2026-12-27T18:25:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H15M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis WEUNHBX0.

Paid checked-bag services: 
- service_003: USD 45.47; passengers passenger_001; segments segment_004, segment_005; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 5. `off_034mJL2r2eQonhG785g2DL`

USD 254.81 total for 1 traveler(s); 1 connection(s); duration 250 minutes.
Details: ok; pre-detail fare: 254.81; expiry: 2026-10-26T00:18:02.000000Z.

- segment_010: LHR → FRA; 2026-12-27T08:30:00 → 2026-12-27T11:05:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H35M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis SEUNHBX0.
- segment_011: FRA → CDG; 2026-12-27T12:25:00 → 2026-12-27T13:40:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H15M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis WEUNHBX0.

Paid checked-bag services: 
- service_004: USD 45.47; passengers passenger_001; segments segment_010, segment_011; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 6. `off_034mJL2r2eQonhG785g2DM`

USD 254.81 total for 1 traveler(s); 1 connection(s); duration 310 minutes.
Details: ok; pre-detail fare: 254.81; expiry: 2026-10-26T00:18:03.000000Z.

- segment_012: LHR → FRA; 2026-12-27T07:30:00 → 2026-12-27T10:05:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis SEUNHBX0.
- segment_013: FRA → CDG; 2026-12-27T12:25:00 → 2026-12-27T13:40:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H15M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis WEUNHBX0.

Paid checked-bag services: 
- service_005: USD 45.47; passengers passenger_001; segments segment_012, segment_013; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 7. `off_034mJL2r2eQonhG785g2DJ`

USD 254.81 total for 1 traveler(s); 1 connection(s); duration 355 minutes.
Details: ok; pre-detail fare: 254.81; expiry: 2026-10-26T00:18:05.000000Z.

- segment_006: LHR → FRA; 2026-12-27T11:30:00 → 2026-12-27T14:05:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H35M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis SEUNHBX0.
- segment_007: FRA → CDG; 2026-12-27T17:10:00 → 2026-12-27T18:25:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H15M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis WEUNHBX0.

Paid checked-bag services: 
- service_006: USD 45.47; passengers passenger_001; segments segment_006, segment_007; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 8. `off_034mJL2r2eQonhG785g2DP`

USD 277.54 total for 1 traveler(s); 1 connection(s); duration 355 minutes.
Details: ok; pre-detail fare: 277.54; expiry: 2026-10-26T00:18:06.000000Z.

- segment_018: LHR → FRA; 2026-12-27T11:30:00 → 2026-12-27T14:05:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H35M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis SEULGTX0.
- segment_019: FRA → CDG; 2026-12-27T17:10:00 → 2026-12-27T18:25:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H15M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis WEULGTX0.

Paid checked-bag services: 
- service_007: USD 45.47; passengers passenger_001; segments segment_018, segment_019; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 9. `off_034mJL2r2eQonhG785g2DX`

USD 306.83 total for 1 traveler(s); 1 connection(s); duration 470 minutes.
Details: ok; pre-detail fare: 306.83; expiry: 2026-10-26T00:18:07.000000Z.

- segment_034: LHR → MUC; 2026-12-27T08:45:00 → 2026-12-27T11:35:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H50M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis T05CLSE9.
- segment_035: MUC → CDG; 2026-12-27T15:55:00 → 2026-12-27T17:35:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H40M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis T05CLSE9.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "80", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 10. `off_034mJL2r2eQonhG785g2DZ`

USD 327.96 total for 1 traveler(s); 1 connection(s); duration 235 minutes.
Details: ok; pre-detail fare: 327.96; expiry: 2026-10-26T00:18:08.000000Z.

- segment_038: LHR → FRA; 2026-12-27T13:30:00 → 2026-12-27T16:05:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis T05CLSE9.
- segment_039: FRA → CDG; 2026-12-27T17:10:00 → 2026-12-27T18:25:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H15M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis T05CLSE9.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "80", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 11. `off_034mJL2r2eQonhG785g2Df`

USD 329.56 total for 1 traveler(s); 1 connection(s); duration 470 minutes.
Details: ok; pre-detail fare: 329.24; expiry: 2026-10-26T00:18:10.000000Z.

- segment_050: LHR → MUC; 2026-12-27T08:45:00 → 2026-12-27T11:35:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H50M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis T05CLCU9.
- segment_051: MUC → CDG; 2026-12-27T15:55:00 → 2026-12-27T17:35:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H40M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis T05CLCU9.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "80", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 12. `off_034mJL2r2eQonhG785g2Di`

USD 350.69 total for 1 traveler(s); 1 connection(s); duration 475 minutes.
Details: ok; pre-detail fare: 350.37; expiry: 2026-10-26T00:18:11.000000Z.

- segment_056: LHR → FRA; 2026-12-27T09:30:00 → 2026-12-27T12:05:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis T05CLCU9.
- segment_057: FRA → CDG; 2026-12-27T17:10:00 → 2026-12-27T18:25:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H15M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis T05CLCU9.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "80", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 13. `off_034mJL2r2eQonhG785g2Dt`

USD 397.49 total for 1 traveler(s); 1 connection(s); duration 370 minutes.
Details: ok; pre-detail fare: 397.49; expiry: 2026-10-26T00:18:12.000000Z.

- segment_078: LHR → FRA; 2026-12-27T06:30:00 → 2026-12-27T09:05:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H35M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis T05FLXE9.
- segment_079: FRA → CDG; 2026-12-27T12:25:00 → 2026-12-27T13:40:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H15M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis T05FLXE9.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "150", "penalty_currency": "EUR"}}

### 14. `off_034mJL2r2eQonhG785g2Dv`

USD 483.21 total for 1 traveler(s); 1 connection(s); duration 245 minutes.
Details: ok; pre-detail fare: 483.21; expiry: 2026-10-26T00:18:14.000000Z.

- segment_082: LHR → ZRH; 2026-12-27T17:10:00 → 2026-12-27T20:00:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H50M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis SEUNHBX0.
- segment_083: ZRH → CDG; 2026-12-27T20:55:00 → 2026-12-27T22:15:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H20M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis QEUNHBX0.

Paid checked-bag services: 
- service_008: USD 45.47; passengers passenger_001; segments segment_082, segment_083; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 15. `off_034mJL2r2eQonhG785g2Dz`

USD 483.21 total for 1 traveler(s); 1 connection(s); duration 430 minutes.
Details: ok; pre-detail fare: 483.21; expiry: 2026-10-26T00:18:15.000000Z.

- segment_090: LHR → ZRH; 2026-12-27T06:00:00 → 2026-12-27T08:40:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H40M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis SEUNHBX0.
- segment_091: ZRH → CDG; 2026-12-27T12:50:00 → 2026-12-27T14:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H20M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis QEUNHBX0.

Paid checked-bag services: 
- service_009: USD 45.47; passengers passenger_001; segments segment_090, segment_091; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 16. `off_034mJL2r2eQonhG785g2E0`

USD 500.60 total for 1 traveler(s); 1 connection(s); duration 325 minutes.
Details: ok; pre-detail fare: 500.60; expiry: 2026-10-26T00:18:16.000000Z.

- segment_092: LHR → MUC; 2026-12-27T11:10:00 → 2026-12-27T14:00:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H50M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis WEUFLXP0.
- segment_093: MUC → CDG; 2026-12-27T15:55:00 → 2026-12-27T17:35:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H40M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis TEUFLXP0.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "300", "penalty_currency": "EUR"}}

### 17. `off_034mJL2r2eQonhG785g2E6`

USD 524.00 total for 1 traveler(s); 1 connection(s); duration 350 minutes.
Details: ok; pre-detail fare: 524.00; expiry: 2026-10-26T00:18:18.000000Z.

- segment_104: LHR → ZRH; 2026-12-27T12:05:00 → 2026-12-27T14:45:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H40M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis WEUNHBX0.
- segment_105: ZRH → CDG; 2026-12-27T17:40:00 → 2026-12-27T18:55:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H15M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis QEUNHBX0.

Paid checked-bag services: 
- service_010: USD 45.47; passengers passenger_001; segments segment_104, segment_105; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 18. `off_034mJL2r2eQonhG785g2E9`

USD 592.87 total for 1 traveler(s); 1 connection(s); duration 450 minutes.
Details: ok; pre-detail fare: 592.87; expiry: 2026-10-26T00:18:19.000000Z.

- segment_110: LHR → ZRH; 2026-12-27T13:45:00 → 2026-12-27T16:45:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT2H.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis SEUCLSP0.
- segment_111: ZRH → CDG; 2026-12-27T20:55:00 → 2026-12-27T22:15:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H20M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QEUCLSP0.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "160", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 19. `off_034mJL2r2eQonhG785g2EF`

USD 642.88 total for 1 traveler(s); 1 connection(s); duration 450 minutes.
Details: ok; pre-detail fare: 642.56; expiry: 2026-10-26T00:18:21.000000Z.

- segment_122: LHR → ZRH; 2026-12-27T13:45:00 → 2026-12-27T16:45:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT2H.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QETCLCU9.
- segment_123: ZRH → CDG; 2026-12-27T20:55:00 → 2026-12-27T22:15:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H20M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QETCLCU9.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "80", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 20. `off_034mJL2r2eQonhG785g2EL`

USD 688.34 total for 1 traveler(s); 1 connection(s); duration 450 minutes.
Details: ok; pre-detail fare: 688.34; expiry: 2026-10-26T00:18:22.000000Z.

- segment_134: LHR → ZRH; 2026-12-27T13:45:00 → 2026-12-27T16:45:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT2H.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QETFLXE9.
- segment_135: ZRH → CDG; 2026-12-27T20:55:00 → 2026-12-27T22:15:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H20M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis QETFLXE9.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "150", "penalty_currency": "EUR"}}


## search-05-sparse: CDG → FCO, 2027-01-10

Travelers: 1. Environment: test. Captured: 2026-10-25T23:48:53.766879+00:00. Candidate hash: `de906d9d80fa681eb8662b6cdfad641f496d17cf73db798c73114ce3d73463bc`.

Traveler: Fly economy. Prefer a daytime flight, with price as the tie-breaker.

Translated preferences:

```json
{
  "cabin_class": "economy",
  "max_connections": null,
  "departure_time_from": null,
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": null,
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [],
  "checked_bags_per_traveler": 0,
  "require_included_checked_bags": false,
  "requirements": "Prefer a daytime flight, with price as the tie-breaker.",
  "summary": "economy; see normalized requirements"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJLebRRfJBew3W0oz7g`

USD 68.45 total for 1 traveler(s); 0 connection(s); duration 123 minutes.
Details: ok; pre-detail fare: 68.45; expiry: 2026-10-26T00:18:23.583264Z.

- segment_001: CDG → FCO; 2027-01-10T06:58:00 → 2027-01-10T09:01:00; marketing IB (Iberia), operating IB (Iberia); segment duration PT2H3M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}}

### 2. `off_034mJLebRRfJBew3W0pGAi`

USD 70.27 total for 1 traveler(s); 0 connection(s); duration 123 minutes.
Details: ok; pre-detail fare: 70.27; expiry: 2026-10-26T00:18:23.583238Z.

- segment_002: CDG → FCO; 2027-01-10T06:58:00 → 2027-01-10T09:01:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT2H3M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}}

### 3. `off_034mJLebRRfJBew3W0oR1c`

USD 70.44 total for 1 traveler(s); 0 connection(s); duration 123 minutes.
Details: ok; pre-detail fare: 70.44; expiry: 2026-10-26T00:18:23.583213Z.

- segment_003: CDG → FCO; 2027-01-10T06:58:00 → 2027-01-10T09:01:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT2H3M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_002: USD 20.00; passengers passenger_001; segments segment_003; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 4. `off_034mJLfDqgnVrJotwf7QW0`

USD 103.46 total for 1 traveler(s); 1 connection(s); duration 270 minutes.
Details: ok; pre-detail fare: 103.46; expiry: 2026-10-26T00:03:30.381514Z.

- segment_004: CDG → BCN; 2027-01-10T18:20:00 → 2027-01-10T20:10:00; marketing VY (Vueling), operating VY (Vueling); segment duration PT1H50M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis DBALCVY.
- segment_005: BCN → FCO; 2027-01-10T21:05:00 → 2027-01-10T22:50:00; marketing VY (Vueling), operating VY (Vueling); segment duration PT1H45M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis DBALCVY.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 5. `off_034mJLlN5rQcgHw5nOY0A4`

USD 131.10 total for 1 traveler(s); 1 connection(s); duration 1025 minutes.
Details: ok; pre-detail fare: 131.10; expiry: 2026-10-26T00:48:31.386330Z.

- segment_006: CDG → ARN; 2027-01-10T20:00:00 → 2027-01-10T22:30:00; marketing D8 (Norwegian Air Sweden), operating D8 (Norwegian Air Sweden); segment duration PT2H30M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QCALF.
- segment_007: ARN → FCO; 2027-01-11T10:00:00 → 2027-01-11T13:05:00; marketing D8 (Norwegian Air Sweden), operating D8 (Norwegian Air Sweden); segment duration PT3H5M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QLCALF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 6. `off_034mJLlN5rQcgHw5nOY0A5`

USD 132.39 total for 1 traveler(s); 0 connection(s); duration 125 minutes.
Details: ok; pre-detail fare: 132.16; expiry: 2026-10-26T00:18:31.000000Z.

- segment_008: CDG → FCO; 2027-01-10T06:10:00 → 2027-01-10T08:15:00; marketing AZ (ITA), operating AZ (ITA); segment duration PT2H5M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis K35LGTX9.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "100", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 7. `off_034mJLg5qw5yNSWeunSQ9x`

USD 156.06 total for 1 traveler(s); 1 connection(s); duration 245 minutes.
Details: ok; pre-detail fare: 155.83; expiry: 2026-10-26T00:18:32.000000Z.

- segment_011: CDG → ZRH; 2027-01-10T09:55:00 → 2027-01-10T11:20:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H25M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis K01NHBU9.
- segment_012: ZRH → FCO; 2027-01-10T12:25:00 → 2027-01-10T14:00:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H35M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis K01NHBU9.

Paid checked-bag services: 
- service_003: USD 45.47; passengers passenger_001; segments segment_011, segment_012; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 8. `off_034mJLg5qw5yNSWeunSQA0`

USD 157.79 total for 1 traveler(s); 1 connection(s); duration 260 minutes.
Details: ok; pre-detail fare: 158.21; expiry: 2026-10-26T00:18:34.000000Z.

- segment_017: CDG → MUC; 2027-01-10T08:55:00 → 2027-01-10T10:20:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H25M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis K01NHBU9.
- segment_018: MUC → FCO; 2027-01-10T11:45:00 → 2027-01-10T13:15:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H30M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis K01NHBU9.

Paid checked-bag services: 
- service_004: USD 45.47; passengers passenger_001; segments segment_017, segment_018; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 9. `off_034mJLg5qw5yNSWeunSQA1`

USD 166.75 total for 1 traveler(s); 1 connection(s); duration 335 minutes.
Details: ok; pre-detail fare: 167.03; expiry: 2026-10-26T00:18:36.000000Z.

- segment_019: CDG → ZRH; 2027-01-10T15:00:00 → 2027-01-10T16:15:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H15M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis K01LGTU9.
- segment_020: ZRH → FCO; 2027-01-10T19:05:00 → 2027-01-10T20:35:00; marketing LX (SWISS), operating AZ (ITA); segment duration PT1H30M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis K01LGTU9.

Paid checked-bag services: 
- service_005: USD 45.47; passengers passenger_001; segments segment_019, segment_020; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "100", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 10. `off_034mJLg5qw5yNSWeunSQA9`

USD 200.18 total for 1 traveler(s); 1 connection(s); duration 245 minutes.
Details: ok; pre-detail fare: 200.65; expiry: 2026-10-26T00:18:37.000000Z.

- segment_039: CDG → ZRH; 2027-01-10T09:55:00 → 2027-01-10T11:20:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H25M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis K01CLSU9.
- segment_040: ZRH → FCO; 2027-01-10T12:25:00 → 2027-01-10T14:00:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H35M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis K01CLSU9.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "80", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 11. `off_034mJLg5qw5yNSWeunSQAE`

USD 211.82 total for 1 traveler(s); 1 connection(s); duration 290 minutes.
Details: ok; pre-detail fare: 211.99; expiry: 2026-10-26T00:18:39.000000Z.

- segment_051: CDG → MUC; 2027-01-10T18:20:00 → 2027-01-10T19:45:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H25M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis TETNHBU9.
- segment_052: MUC → FCO; 2027-01-10T21:40:00 → 2027-01-10T23:10:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H30M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis TETNHBU9.

Paid checked-bag services: 
- service_006: USD 45.47; passengers passenger_001; segments segment_051, segment_052; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 12. `off_034mJLlN5rQcgHw5nOY0AD`

USD 224.20 total for 1 traveler(s); 1 connection(s); duration 755 minutes.
Details: ok; pre-detail fare: 224.20; expiry: 2026-10-26T00:48:41.503824Z.

- segment_059: CDG → MLA; 2027-01-10T10:00:00 → 2027-01-10T12:55:00; marketing KM (Air Malta), operating KM (Air Malta); segment duration PT2H55M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis R0001RB0.
- segment_060: MLA → FCO; 2027-01-10T21:00:00 → 2027-01-10T22:35:00; marketing KM (Air Malta), operating KM (Air Malta); segment duration PT1H35M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis R0001RB0.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 13. `off_034mJLlN5rQcgHw5nOY0AF`

USD 227.00 total for 1 traveler(s); 1 connection(s); duration 580 minutes.
Details: ok; pre-detail fare: 227.00; expiry: 2026-10-26T00:48:43.642902Z.

- segment_062: CDG → DUB; 2027-01-10T10:15:00 → 2027-01-10T11:05:00; marketing EI (Aer Lingus), operating EI (Aer Lingus); segment duration PT1H50M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis AE1LNXG4.
- segment_063: DUB → FCO; 2027-01-10T15:45:00 → 2027-01-10T19:55:00; marketing EI (Aer Lingus), operating EI (Aer Lingus); segment duration PT3H10M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis AI1LNXG4.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 14. `off_034mJLlN5rQcgHw5nOY0AM`

USD 272.00 total for 1 traveler(s); 1 connection(s); duration 895 minutes.
Details: ok; pre-detail fare: 272.00; expiry: 2026-10-26T00:48:44.946761Z.

- segment_103: CDG → CPH; 2027-01-10T20:10:00 → 2027-01-10T22:05:00; marketing SK (SAS), operating SK (SAS); segment duration PT1H55M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis LEOES.
- segment_104: CPH → FCO; 2027-01-11T08:30:00 → 2027-01-11T11:05:00; marketing SK (SAS), operating SK (SAS); segment duration PT2H35M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis LEOES.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 15. `off_034mJLlN5rQcgHw5nOY0AO`

USD 288.10 total for 1 traveler(s); 1 connection(s); duration 1025 minutes.
Details: ok; pre-detail fare: 288.10; expiry: 2026-10-26T00:48:45.813631Z.

- segment_107: CDG → ARN; 2027-01-10T20:00:00 → 2027-01-10T22:30:00; marketing D8 (Norwegian Air Sweden), operating D8 (Norwegian Air Sweden); segment duration PT2H30M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis ABX.
- segment_108: ARN → FCO; 2027-01-11T10:00:00 → 2027-01-11T13:05:00; marketing D8 (Norwegian Air Sweden), operating D8 (Norwegian Air Sweden); segment duration PT3H5M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis ALBX.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 16. `off_034mJLlN5rQcgHw5nOY0AV`

USD 346.40 total for 1 traveler(s); 1 connection(s); duration 490 minutes.
Details: ok; pre-detail fare: 346.40; expiry: 2026-10-26T00:48:47.125637Z.

- segment_122: CDG → IST; 2027-01-10T13:45:00 → 2027-01-10T19:25:00; marketing TK (Turkish Airlines), operating TK (Turkish Airlines); segment duration PT3H40M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VLYCLR.
- segment_123: IST → FCO; 2027-01-10T21:10:00 → 2027-01-10T21:55:00; marketing TK (Turkish Airlines), operating TK (Turkish Airlines); segment duration PT2H45M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis ULTCLR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 17. `off_034mJLlN5rQcgHw5nOY0AY`

USD 363.20 total for 1 traveler(s); 1 connection(s); duration 335 minutes.
Details: ok; pre-detail fare: 363.20; expiry: 2026-10-26T00:48:49.278123Z.

- segment_128: CDG → SOF; 2027-01-10T10:10:00 → 2027-01-10T13:55:00; marketing FB (Bulgaria Air), operating FB (Bulgaria Air); segment duration PT2H45M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis PLIGHTR.
- segment_129: SOF → FCO; 2027-01-10T14:50:00 → 2027-01-10T15:45:00; marketing FB (Bulgaria Air), operating FB (Bulgaria Air); segment duration PT1H55M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis PLIGHTR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 18. `off_034mJLlN5rQcgHw5nOY0AZ`

USD 366.40 total for 1 traveler(s); 1 connection(s); duration 645 minutes.
Details: ok; pre-detail fare: 366.40; expiry: 2026-10-26T00:48:50.619474Z.

- segment_130: CDG → CMN; 2027-01-10T07:00:00 → 2027-01-10T09:10:00; marketing AT (Royal Air Maroc), operating AT (Royal Air Maroc); segment duration PT2H10M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis PL0RE1FA.
- segment_131: CMN → FCO; 2027-01-10T13:35:00 → 2027-01-10T17:45:00; marketing AT (Royal Air Maroc), operating AT (Royal Air Maroc); segment duration PT4H10M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis NL0RE11A.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 19. `off_034mJLlN5rQcgHw5nOY0Ak`

USD 469.20 total for 1 traveler(s); 1 connection(s); duration 465 minutes.
Details: ok; pre-detail fare: 469.20; expiry: 2026-10-26T00:48:52.105557Z.

- segment_152: CDG → WAW; 2027-01-10T10:50:00 → 2027-01-10T13:15:00; marketing LO (LOT Polish Airlines), operating LO (LOT Polish Airlines); segment duration PT2H25M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QSAVP0.
- segment_153: WAW → FCO; 2027-01-10T16:10:00 → 2027-01-10T18:35:00; marketing LO (LOT Polish Airlines), operating LO (LOT Polish Airlines); segment duration PT2H25M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QSAVP0.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 20. `off_034mJLlN5rQcgHw5nOY0B2`

USD 1557.58 total for 1 traveler(s); 1 connection(s); duration 870 minutes.
Details: ok; pre-detail fare: 1557.58; expiry: 2026-10-26T00:48:53.627701Z.

- segment_188: CDG → CAI; 2027-01-10T22:00:00 → 2027-01-11T03:30:00; marketing MS (EgyptAir), operating MS (EgyptAir); segment duration PT4H30M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis BXRSMS.
- segment_189: CAI → FCO; 2027-01-11T09:55:00 → 2027-01-11T12:30:00; marketing MS (EgyptAir), operating MS (EgyptAir); segment duration PT3H35M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis BRSMS.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}


## search-05-moderate: CDG → FCO, 2027-01-10

Travelers: 1. Environment: test. Captured: 2026-10-25T23:48:53.766879+00:00. Candidate hash: `de906d9d80fa681eb8662b6cdfad641f496d17cf73db798c73114ce3d73463bc`.

Traveler: Fly economy. Nonstop only. Prefer operating airline(s) Iberia (IB). I need 1 checked bag(s) per traveler. Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. Prioritize the lowest total cost; airline preference is only a tie-breaker.

Translated preferences:

```json
{
  "cabin_class": "economy",
  "max_connections": 0,
  "departure_time_from": null,
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": null,
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [
    "IB"
  ],
  "checked_bags_per_traveler": 1,
  "require_included_checked_bags": false,
  "requirements": "Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. Prioritize the lowest total cost; airline preference is only a tie-breaker.",
  "summary": "economy; maximum 0 connection(s); 1 checked bag(s) per traveler"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJLebRRfJBew3W0oz7g`

USD 68.45 total for 1 traveler(s); 0 connection(s); duration 123 minutes.
Details: ok; pre-detail fare: 68.45; expiry: 2026-10-26T00:18:23.583264Z.

- segment_001: CDG → FCO; 2027-01-10T06:58:00 → 2027-01-10T09:01:00; marketing IB (Iberia), operating IB (Iberia); segment duration PT2H3M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}}

### 2. `off_034mJLebRRfJBew3W0pGAi`

USD 70.27 total for 1 traveler(s); 0 connection(s); duration 123 minutes.
Details: ok; pre-detail fare: 70.27; expiry: 2026-10-26T00:18:23.583238Z.

- segment_002: CDG → FCO; 2027-01-10T06:58:00 → 2027-01-10T09:01:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT2H3M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}}

### 3. `off_034mJLebRRfJBew3W0oR1c`

USD 70.44 total for 1 traveler(s); 0 connection(s); duration 123 minutes.
Details: ok; pre-detail fare: 70.44; expiry: 2026-10-26T00:18:23.583213Z.

- segment_003: CDG → FCO; 2027-01-10T06:58:00 → 2027-01-10T09:01:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT2H3M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_002: USD 20.00; passengers passenger_001; segments segment_003; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 4. `off_034mJLfDqgnVrJotwf7QW0`

USD 103.46 total for 1 traveler(s); 1 connection(s); duration 270 minutes.
Details: ok; pre-detail fare: 103.46; expiry: 2026-10-26T00:03:30.381514Z.

- segment_004: CDG → BCN; 2027-01-10T18:20:00 → 2027-01-10T20:10:00; marketing VY (Vueling), operating VY (Vueling); segment duration PT1H50M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis DBALCVY.
- segment_005: BCN → FCO; 2027-01-10T21:05:00 → 2027-01-10T22:50:00; marketing VY (Vueling), operating VY (Vueling); segment duration PT1H45M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis DBALCVY.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 5. `off_034mJLlN5rQcgHw5nOY0A4`

USD 131.10 total for 1 traveler(s); 1 connection(s); duration 1025 minutes.
Details: ok; pre-detail fare: 131.10; expiry: 2026-10-26T00:48:31.386330Z.

- segment_006: CDG → ARN; 2027-01-10T20:00:00 → 2027-01-10T22:30:00; marketing D8 (Norwegian Air Sweden), operating D8 (Norwegian Air Sweden); segment duration PT2H30M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QCALF.
- segment_007: ARN → FCO; 2027-01-11T10:00:00 → 2027-01-11T13:05:00; marketing D8 (Norwegian Air Sweden), operating D8 (Norwegian Air Sweden); segment duration PT3H5M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QLCALF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 6. `off_034mJLlN5rQcgHw5nOY0A5`

USD 132.39 total for 1 traveler(s); 0 connection(s); duration 125 minutes.
Details: ok; pre-detail fare: 132.16; expiry: 2026-10-26T00:18:31.000000Z.

- segment_008: CDG → FCO; 2027-01-10T06:10:00 → 2027-01-10T08:15:00; marketing AZ (ITA), operating AZ (ITA); segment duration PT2H5M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis K35LGTX9.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "100", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 7. `off_034mJLg5qw5yNSWeunSQ9x`

USD 156.06 total for 1 traveler(s); 1 connection(s); duration 245 minutes.
Details: ok; pre-detail fare: 155.83; expiry: 2026-10-26T00:18:32.000000Z.

- segment_011: CDG → ZRH; 2027-01-10T09:55:00 → 2027-01-10T11:20:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H25M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis K01NHBU9.
- segment_012: ZRH → FCO; 2027-01-10T12:25:00 → 2027-01-10T14:00:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H35M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis K01NHBU9.

Paid checked-bag services: 
- service_003: USD 45.47; passengers passenger_001; segments segment_011, segment_012; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 8. `off_034mJLg5qw5yNSWeunSQA0`

USD 157.79 total for 1 traveler(s); 1 connection(s); duration 260 minutes.
Details: ok; pre-detail fare: 158.21; expiry: 2026-10-26T00:18:34.000000Z.

- segment_017: CDG → MUC; 2027-01-10T08:55:00 → 2027-01-10T10:20:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H25M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis K01NHBU9.
- segment_018: MUC → FCO; 2027-01-10T11:45:00 → 2027-01-10T13:15:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H30M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis K01NHBU9.

Paid checked-bag services: 
- service_004: USD 45.47; passengers passenger_001; segments segment_017, segment_018; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 9. `off_034mJLg5qw5yNSWeunSQA1`

USD 166.75 total for 1 traveler(s); 1 connection(s); duration 335 minutes.
Details: ok; pre-detail fare: 167.03; expiry: 2026-10-26T00:18:36.000000Z.

- segment_019: CDG → ZRH; 2027-01-10T15:00:00 → 2027-01-10T16:15:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H15M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis K01LGTU9.
- segment_020: ZRH → FCO; 2027-01-10T19:05:00 → 2027-01-10T20:35:00; marketing LX (SWISS), operating AZ (ITA); segment duration PT1H30M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis K01LGTU9.

Paid checked-bag services: 
- service_005: USD 45.47; passengers passenger_001; segments segment_019, segment_020; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "100", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 10. `off_034mJLg5qw5yNSWeunSQA9`

USD 200.18 total for 1 traveler(s); 1 connection(s); duration 245 minutes.
Details: ok; pre-detail fare: 200.65; expiry: 2026-10-26T00:18:37.000000Z.

- segment_039: CDG → ZRH; 2027-01-10T09:55:00 → 2027-01-10T11:20:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H25M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis K01CLSU9.
- segment_040: ZRH → FCO; 2027-01-10T12:25:00 → 2027-01-10T14:00:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H35M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis K01CLSU9.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "80", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 11. `off_034mJLg5qw5yNSWeunSQAE`

USD 211.82 total for 1 traveler(s); 1 connection(s); duration 290 minutes.
Details: ok; pre-detail fare: 211.99; expiry: 2026-10-26T00:18:39.000000Z.

- segment_051: CDG → MUC; 2027-01-10T18:20:00 → 2027-01-10T19:45:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H25M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis TETNHBU9.
- segment_052: MUC → FCO; 2027-01-10T21:40:00 → 2027-01-10T23:10:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H30M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis TETNHBU9.

Paid checked-bag services: 
- service_006: USD 45.47; passengers passenger_001; segments segment_051, segment_052; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 12. `off_034mJLlN5rQcgHw5nOY0AD`

USD 224.20 total for 1 traveler(s); 1 connection(s); duration 755 minutes.
Details: ok; pre-detail fare: 224.20; expiry: 2026-10-26T00:48:41.503824Z.

- segment_059: CDG → MLA; 2027-01-10T10:00:00 → 2027-01-10T12:55:00; marketing KM (Air Malta), operating KM (Air Malta); segment duration PT2H55M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis R0001RB0.
- segment_060: MLA → FCO; 2027-01-10T21:00:00 → 2027-01-10T22:35:00; marketing KM (Air Malta), operating KM (Air Malta); segment duration PT1H35M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis R0001RB0.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 13. `off_034mJLlN5rQcgHw5nOY0AF`

USD 227.00 total for 1 traveler(s); 1 connection(s); duration 580 minutes.
Details: ok; pre-detail fare: 227.00; expiry: 2026-10-26T00:48:43.642902Z.

- segment_062: CDG → DUB; 2027-01-10T10:15:00 → 2027-01-10T11:05:00; marketing EI (Aer Lingus), operating EI (Aer Lingus); segment duration PT1H50M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis AE1LNXG4.
- segment_063: DUB → FCO; 2027-01-10T15:45:00 → 2027-01-10T19:55:00; marketing EI (Aer Lingus), operating EI (Aer Lingus); segment duration PT3H10M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis AI1LNXG4.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 14. `off_034mJLlN5rQcgHw5nOY0AM`

USD 272.00 total for 1 traveler(s); 1 connection(s); duration 895 minutes.
Details: ok; pre-detail fare: 272.00; expiry: 2026-10-26T00:48:44.946761Z.

- segment_103: CDG → CPH; 2027-01-10T20:10:00 → 2027-01-10T22:05:00; marketing SK (SAS), operating SK (SAS); segment duration PT1H55M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis LEOES.
- segment_104: CPH → FCO; 2027-01-11T08:30:00 → 2027-01-11T11:05:00; marketing SK (SAS), operating SK (SAS); segment duration PT2H35M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis LEOES.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 15. `off_034mJLlN5rQcgHw5nOY0AO`

USD 288.10 total for 1 traveler(s); 1 connection(s); duration 1025 minutes.
Details: ok; pre-detail fare: 288.10; expiry: 2026-10-26T00:48:45.813631Z.

- segment_107: CDG → ARN; 2027-01-10T20:00:00 → 2027-01-10T22:30:00; marketing D8 (Norwegian Air Sweden), operating D8 (Norwegian Air Sweden); segment duration PT2H30M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis ABX.
- segment_108: ARN → FCO; 2027-01-11T10:00:00 → 2027-01-11T13:05:00; marketing D8 (Norwegian Air Sweden), operating D8 (Norwegian Air Sweden); segment duration PT3H5M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis ALBX.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 16. `off_034mJLlN5rQcgHw5nOY0AV`

USD 346.40 total for 1 traveler(s); 1 connection(s); duration 490 minutes.
Details: ok; pre-detail fare: 346.40; expiry: 2026-10-26T00:48:47.125637Z.

- segment_122: CDG → IST; 2027-01-10T13:45:00 → 2027-01-10T19:25:00; marketing TK (Turkish Airlines), operating TK (Turkish Airlines); segment duration PT3H40M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VLYCLR.
- segment_123: IST → FCO; 2027-01-10T21:10:00 → 2027-01-10T21:55:00; marketing TK (Turkish Airlines), operating TK (Turkish Airlines); segment duration PT2H45M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis ULTCLR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 17. `off_034mJLlN5rQcgHw5nOY0AY`

USD 363.20 total for 1 traveler(s); 1 connection(s); duration 335 minutes.
Details: ok; pre-detail fare: 363.20; expiry: 2026-10-26T00:48:49.278123Z.

- segment_128: CDG → SOF; 2027-01-10T10:10:00 → 2027-01-10T13:55:00; marketing FB (Bulgaria Air), operating FB (Bulgaria Air); segment duration PT2H45M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis PLIGHTR.
- segment_129: SOF → FCO; 2027-01-10T14:50:00 → 2027-01-10T15:45:00; marketing FB (Bulgaria Air), operating FB (Bulgaria Air); segment duration PT1H55M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis PLIGHTR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 18. `off_034mJLlN5rQcgHw5nOY0AZ`

USD 366.40 total for 1 traveler(s); 1 connection(s); duration 645 minutes.
Details: ok; pre-detail fare: 366.40; expiry: 2026-10-26T00:48:50.619474Z.

- segment_130: CDG → CMN; 2027-01-10T07:00:00 → 2027-01-10T09:10:00; marketing AT (Royal Air Maroc), operating AT (Royal Air Maroc); segment duration PT2H10M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis PL0RE1FA.
- segment_131: CMN → FCO; 2027-01-10T13:35:00 → 2027-01-10T17:45:00; marketing AT (Royal Air Maroc), operating AT (Royal Air Maroc); segment duration PT4H10M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis NL0RE11A.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 19. `off_034mJLlN5rQcgHw5nOY0Ak`

USD 469.20 total for 1 traveler(s); 1 connection(s); duration 465 minutes.
Details: ok; pre-detail fare: 469.20; expiry: 2026-10-26T00:48:52.105557Z.

- segment_152: CDG → WAW; 2027-01-10T10:50:00 → 2027-01-10T13:15:00; marketing LO (LOT Polish Airlines), operating LO (LOT Polish Airlines); segment duration PT2H25M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QSAVP0.
- segment_153: WAW → FCO; 2027-01-10T16:10:00 → 2027-01-10T18:35:00; marketing LO (LOT Polish Airlines), operating LO (LOT Polish Airlines); segment duration PT2H25M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QSAVP0.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 20. `off_034mJLlN5rQcgHw5nOY0B2`

USD 1557.58 total for 1 traveler(s); 1 connection(s); duration 870 minutes.
Details: ok; pre-detail fare: 1557.58; expiry: 2026-10-26T00:48:53.627701Z.

- segment_188: CDG → CAI; 2027-01-10T22:00:00 → 2027-01-11T03:30:00; marketing MS (EgyptAir), operating MS (EgyptAir); segment duration PT4H30M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis BXRSMS.
- segment_189: CAI → FCO; 2027-01-11T09:55:00 → 2027-01-11T12:30:00; marketing MS (EgyptAir), operating MS (EgyptAir); segment duration PT3H35M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis BRSMS.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}


## search-06-sparse: AMS → BCN, 2027-01-24

Travelers: 1. Environment: test. Captured: 2026-10-25T23:49:19.767131+00:00. Candidate hash: `438271fdb8dc6e3e0b9f1335ce80ce46e8a0ed9fcd40c4aea00549c24b79a61a`.

Traveler: Fly economy. Keep the total fare as low as possible.

Translated preferences:

```json
{
  "cabin_class": "economy",
  "max_connections": null,
  "departure_time_from": null,
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": null,
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [],
  "checked_bags_per_traveler": 0,
  "require_included_checked_bags": false,
  "requirements": "Keep the total fare as low as possible.",
  "summary": "economy; see normalized requirements"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJMQL1fm0e2dSxFnyQy`

USD 71.66 total for 1 traveler(s); 0 connection(s); duration 134 minutes.
Details: ok; pre-detail fare: 71.66; expiry: 2026-10-26T00:18:53.943510Z.

- segment_001: AMS → BCN; 2027-01-24T17:48:00 → 2027-01-24T20:02:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT2H14M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_001; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 2. `off_034mJMQL1fm0e2dSxFtCMa`

USD 74.02 total for 1 traveler(s); 0 connection(s); duration 134 minutes.
Details: ok; pre-detail fare: 74.02; expiry: 2026-10-26T00:18:53.944296Z.

- segment_002: AMS → BCN; 2027-01-24T17:48:00 → 2027-01-24T20:02:00; marketing IB (Iberia), operating IB (Iberia); segment duration PT2H14M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}}

### 3. `off_034mJMQL1fm0e2dSxFuIYi`

USD 74.14 total for 1 traveler(s); 0 connection(s); duration 134 minutes.
Details: ok; pre-detail fare: 74.14; expiry: 2026-10-26T00:18:53.944490Z.

- segment_003: AMS → BCN; 2027-01-24T17:48:00 → 2027-01-24T20:02:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT2H14M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_002: USD 20.00; passengers passenger_001; segments segment_003; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 4. `off_034mJMQg57tedah65FxiO8`

USD 75.94 total for 1 traveler(s); 0 connection(s); duration 135 minutes.
Details: ok; pre-detail fare: 75.94; expiry: 2026-10-26T00:48:59.077109Z.

- segment_004: AMS → BCN; 2027-01-24T11:45:00 → 2027-01-24T14:00:00; marketing HV (Transavia Holland), operating HV (Transavia Holland); segment duration PT2H15M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis ABAHV.

Paid checked-bag services: 
- service_003: USD 28.01; passengers passenger_001; segments segment_004; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": null, "type": "carry_on"}.
- service_004: USD 35.85; passengers passenger_001; segments segment_004; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 15, "type": "checked"}.
- service_005: USD 41.46; passengers passenger_001; segments segment_004; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 20, "type": "checked"}.
- service_006: USD 43.70; passengers passenger_001; segments segment_004; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 25, "type": "checked"}.
- service_007: USD 67.14; passengers passenger_001; segments segment_004; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 30, "type": "checked"}.
- service_008: USD 75.08; passengers passenger_001; segments segment_004; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 40, "type": "checked"}.
- service_009: USD 101.98; passengers passenger_001; segments segment_004; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 50, "type": "checked"}.

Fare conditions: {}

### 5. `off_034mJMQzs0kBuxnxDdXujo`

USD 90.66 total for 1 traveler(s); 0 connection(s); duration 139 minutes.
Details: ok; pre-detail fare: 90.66; expiry: 2026-10-26T00:04:00.740592Z.

- segment_005: AMS → BCN; 2027-01-24T21:40:00 → 2027-01-24T23:59:00; marketing VY (Vueling), operating VY (Vueling); segment duration PT2H19M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis DBALCVY.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 6. `off_034mJMQzs0kBuxnxDdXujt`

USD 90.66 total for 1 traveler(s); 0 connection(s); duration 140 minutes.
Details: ok; pre-detail fare: 90.66; expiry: 2026-10-26T00:04:01.788508Z.

- segment_010: AMS → BCN; 2027-01-24T07:00:00 → 2027-01-24T09:20:00; marketing VY (Vueling), operating VY (Vueling); segment duration PT2H20M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis DBALCVY.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 7. `off_034mJMVPCjUcWk7XHc68TB`

USD 151.00 total for 1 traveler(s); 1 connection(s); duration 320 minutes.
Details: ok; pre-detail fare: 151.00; expiry: 2026-10-26T00:49:02.730473Z.

- segment_014: AMS → CPH; 2027-01-24T14:40:00 → 2027-01-24T16:00:00; marketing D8 (Norwegian Air Sweden), operating D8 (Norwegian Air Sweden); segment duration PT1H20M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QCALF.
- segment_015: CPH → BCN; 2027-01-24T17:10:00 → 2027-01-24T20:00:00; marketing D8 (Norwegian Air Sweden), operating D8 (Norwegian Air Sweden); segment duration PT2H50M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QLCALF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 8. `off_034mJMVPCjUcWk7XHc68TC`

USD 181.06 total for 1 traveler(s); 1 connection(s); duration 320 minutes.
Details: ok; pre-detail fare: 180.93; expiry: 2026-10-26T00:19:03.000000Z.

- segment_017: AMS → FCO; 2027-01-24T17:55:00 → 2027-01-24T20:10:00; marketing AZ (ITA), operating AZ (ITA); segment duration PT2H15M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis K07LGTU9.
- segment_018: FCO → BCN; 2027-01-24T21:25:00 → 2027-01-24T23:15:00; marketing AZ (ITA), operating AZ (ITA); segment duration PT1H50M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis K07LGTU9.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "100", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 9. `off_034mJMSSinl1vJc4AGtFa4`

USD 192.99 total for 1 traveler(s); 1 connection(s); duration 425 minutes.
Details: error; pre-detail fare: unknown; expiry: 2026-10-26T00:18:54.000000Z.

- segment_021: AMS → ZRH; 2027-01-24T07:00:00 → 2027-01-24T08:25:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H25M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis K01NHBU9.
- segment_022: ZRH → BCN; 2027-01-24T12:20:00 → 2027-01-24T14:05:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H45M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis K01NHBU9.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 10. `off_034mJMVPCjUcWk7XHc68TE`

USD 222.52 total for 1 traveler(s); 1 connection(s); duration 320 minutes.
Details: ok; pre-detail fare: 222.40; expiry: 2026-10-26T00:19:05.000000Z.

- segment_026: AMS → FCO; 2027-01-24T17:55:00 → 2027-01-24T20:10:00; marketing AZ (ITA), operating AZ (ITA); segment duration PT2H15M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis K07CLSE9.
- segment_027: FCO → BCN; 2027-01-24T21:25:00 → 2027-01-24T23:15:00; marketing AZ (ITA), operating AZ (ITA); segment duration PT1H50M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis K07CLSE9.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "80", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 11. `off_034mJMVPCjUcWk7XHc68TJ`

USD 224.00 total for 1 traveler(s); 1 connection(s); duration 400 minutes.
Details: ok; pre-detail fare: 224.00; expiry: 2026-10-26T00:49:08.119980Z.

- segment_036: AMS → LIS; 2027-01-24T13:40:00 → 2027-01-24T15:50:00; marketing TP (TAP Air Portugal), operating TP (TAP Air Portugal); segment duration PT3H10M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis UF0DSC00.
- segment_037: LIS → BCN; 2027-01-24T17:25:00 → 2027-01-24T20:20:00; marketing TP (TAP Air Portugal), operating TP (TAP Air Portugal); segment duration PT1H55M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis UF0DSC00.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 12. `off_034mJMSSinl1vJc4AGtFa6`

USD 233.75 total for 1 traveler(s); 2 connection(s); duration 420 minutes.
Details: ok; pre-detail fare: 233.94; expiry: 2026-10-26T00:19:08.000000Z.

- segment_038: AMS → MUC; 2027-01-24T08:55:00 → 2027-01-24T10:20:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H25M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis KETLGTU0.
- segment_039: MUC → FCO; 2027-01-24T11:45:00 → 2027-01-24T13:15:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H30M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis KETLGTU0.
- segment_040: FCO → BCN; 2027-01-24T14:05:00 → 2027-01-24T15:55:00; marketing AZ (ITA), operating AZ (ITA); segment duration PT1H50M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis LEULGTX0.

Paid checked-bag services: 
- service_010: USD 38.78; passengers passenger_001; segments segment_038, segment_039, segment_040; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 13. `off_034mJMSSinl1vJc4AGtFa8`

USD 252.60 total for 1 traveler(s); 1 connection(s); duration 320 minutes.
Details: ok; pre-detail fare: 252.52; expiry: 2026-10-26T00:19:09.000000Z.

- segment_055: AMS → MUC; 2027-01-24T17:45:00 → 2027-01-24T19:10:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H25M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis TETNHBU9.
- segment_056: MUC → BCN; 2027-01-24T20:55:00 → 2027-01-24T23:05:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT2H10M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis TETNHBU9.

Paid checked-bag services: 
- service_011: USD 38.78; passengers passenger_001; segments segment_055, segment_056; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 14. `off_034mJMVPCjUcWk7XHc68TQ`

USD 255.00 total for 1 traveler(s); 1 connection(s); duration 455 minutes.
Details: ok; pre-detail fare: 255.00; expiry: 2026-10-26T00:49:12.022326Z.

- segment_059: AMS → ATH; 2027-01-24T14:10:00 → 2027-01-24T18:20:00; marketing GQ (Sky Express), operating GQ (Sky Express); segment duration PT3H10M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VILJOW.
- segment_060: ATH → BCN; 2027-01-24T19:30:00 → 2027-01-24T21:45:00; marketing GQ (Sky Express), operating GQ (Sky Express); segment duration PT3H15M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VILJOW.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 15. `off_034mJMSSinl1vJc4AGtFaB`

USD 260.23 total for 1 traveler(s); 1 connection(s); duration 790 minutes.
Details: ok; pre-detail fare: 260.61; expiry: 2026-10-26T00:19:12.000000Z.

- segment_063: AMS → VIE; 2027-01-24T20:00:00 → 2027-01-24T21:50:00; marketing OS (Austrian), operating OS (Austrian); segment duration PT1H50M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis TETNHBU9.
- segment_064: VIE → BCN; 2027-01-25T06:50:00 → 2027-01-25T09:10:00; marketing OS (Austrian), operating OS (Austrian); segment duration PT2H20M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis TETNHBU9.

Paid checked-bag services: 
- service_012: USD 38.78; passengers passenger_001; segments segment_063, segment_064; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 16. `off_034mJMSSinl1vJc4AGtFaF`

USD 262.23 total for 1 traveler(s); 1 connection(s); duration 465 minutes.
Details: ok; pre-detail fare: 262.15; expiry: 2026-10-26T00:19:13.000000Z.

- segment_071: AMS → FRA; 2027-01-24T08:45:00 → 2027-01-24T09:50:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H5M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis TETNHBU9.
- segment_072: FRA → BCN; 2027-01-24T14:30:00 → 2027-01-24T16:30:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT2H.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis TETNHBU9.

Paid checked-bag services: 
- service_013: USD 38.78; passengers passenger_001; segments segment_071, segment_072; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 17. `off_034mJMVPCjUcWk7XHc68TR`

USD 282.70 total for 1 traveler(s); 1 connection(s); duration 470 minutes.
Details: ok; pre-detail fare: 282.70; expiry: 2026-10-26T00:49:15.852446Z.

- segment_094: AMS → CPH; 2027-01-24T10:30:00 → 2027-01-24T11:50:00; marketing SK (SAS), operating SK (SAS); segment duration PT1H20M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis TEOES.
- segment_095: CPH → BCN; 2027-01-24T15:30:00 → 2027-01-24T18:20:00; marketing SK (SAS), operating SK (SAS); segment duration PT2H50M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis TEOES.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 18. `off_034mJMSSinl1vJc4AGtFad`

USD 308.63 total for 1 traveler(s); 2 connection(s); duration 420 minutes.
Details: ok; pre-detail fare: 309.04; expiry: 2026-10-26T00:19:16.000000Z.

- segment_139: AMS → MUC; 2027-01-24T08:55:00 → 2027-01-24T10:20:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H25M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis KETCLSE0.
- segment_140: MUC → FCO; 2027-01-24T11:45:00 → 2027-01-24T13:15:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H30M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis KETCLSE0.
- segment_141: FCO → BCN; 2027-01-24T14:05:00 → 2027-01-24T15:55:00; marketing AZ (ITA), operating AZ (ITA); segment duration PT1H50M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis LEUCLSP0.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "160", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 19. `off_034mJMVPCjUcWk7XHc68Tc`

USD 353.00 total for 1 traveler(s); 1 connection(s); duration 320 minutes.
Details: ok; pre-detail fare: 353.00; expiry: 2026-10-26T00:49:18.418435Z.

- segment_211: AMS → CPH; 2027-01-24T14:40:00 → 2027-01-24T16:00:00; marketing D8 (Norwegian Air Sweden), operating D8 (Norwegian Air Sweden); segment duration PT1H20M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis ABX.
- segment_212: CPH → BCN; 2027-01-24T17:10:00 → 2027-01-24T20:00:00; marketing D8 (Norwegian Air Sweden), operating D8 (Norwegian Air Sweden); segment duration PT2H50M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis ALBX.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 20. `off_034mJMVPCjUcWk7XHc68U8`

USD 666.60 total for 1 traveler(s); 1 connection(s); duration 745 minutes.
Details: ok; pre-detail fare: 666.60; expiry: 2026-10-26T00:49:19.648702Z.

- segment_307: AMS → IST; 2027-01-24T22:30:00 → 2027-01-25T03:50:00; marketing TK (Turkish Airlines), operating TK (Turkish Airlines); segment duration PT3H20M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis QYFLR.
- segment_308: IST → BCN; 2027-01-25T09:10:00 → 2027-01-25T10:55:00; marketing TK (Turkish Airlines), operating TK (Turkish Airlines); segment duration PT3H45M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis LLTFLR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}


## search-06-detailed: AMS → BCN, 2027-01-24

Travelers: 1. Environment: test. Captured: 2026-10-25T23:49:19.767131+00:00. Candidate hash: `438271fdb8dc6e3e0b9f1335ce80ce46e8a0ed9fcd40c4aea00549c24b79a61a`.

Traveler: Fly economy. Up to 2 connection(s) are acceptable. Prefer operating airline(s) Vueling (VY). I need 2 checked bag(s) per traveler. Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. I would pay up to USD 75 more per traveler to shorten the trip by at least two hours; otherwise prioritize cost. Exclude operating airline AZ. Depart no earlier than 07:00; arrive by 09:59 local time on the listed arrival date.

Translated preferences:

```json
{
  "cabin_class": "economy",
  "max_connections": 2,
  "departure_time_from": "07:00",
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": "09:59",
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [
    "AZ"
  ],
  "preferred_airline_iata_codes": [
    "VY"
  ],
  "checked_bags_per_traveler": 2,
  "require_included_checked_bags": false,
  "requirements": "Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. I would pay up to USD 75 more per traveler to shorten the trip by at least two hours; otherwise prioritize cost. The arrival cutoff applies to the local arrival date shown in the itinerary.",
  "summary": "economy; maximum 2 connection(s); 2 checked bag(s) per traveler"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJMQL1fm0e2dSxFnyQy`

USD 71.66 total for 1 traveler(s); 0 connection(s); duration 134 minutes.
Details: ok; pre-detail fare: 71.66; expiry: 2026-10-26T00:18:53.943510Z.

- segment_001: AMS → BCN; 2027-01-24T17:48:00 → 2027-01-24T20:02:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT2H14M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_001; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 2. `off_034mJMQL1fm0e2dSxFtCMa`

USD 74.02 total for 1 traveler(s); 0 connection(s); duration 134 minutes.
Details: ok; pre-detail fare: 74.02; expiry: 2026-10-26T00:18:53.944296Z.

- segment_002: AMS → BCN; 2027-01-24T17:48:00 → 2027-01-24T20:02:00; marketing IB (Iberia), operating IB (Iberia); segment duration PT2H14M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}}

### 3. `off_034mJMQL1fm0e2dSxFuIYi`

USD 74.14 total for 1 traveler(s); 0 connection(s); duration 134 minutes.
Details: ok; pre-detail fare: 74.14; expiry: 2026-10-26T00:18:53.944490Z.

- segment_003: AMS → BCN; 2027-01-24T17:48:00 → 2027-01-24T20:02:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT2H14M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_002: USD 20.00; passengers passenger_001; segments segment_003; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 4. `off_034mJMQg57tedah65FxiO8`

USD 75.94 total for 1 traveler(s); 0 connection(s); duration 135 minutes.
Details: ok; pre-detail fare: 75.94; expiry: 2026-10-26T00:48:59.077109Z.

- segment_004: AMS → BCN; 2027-01-24T11:45:00 → 2027-01-24T14:00:00; marketing HV (Transavia Holland), operating HV (Transavia Holland); segment duration PT2H15M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis ABAHV.

Paid checked-bag services: 
- service_003: USD 28.01; passengers passenger_001; segments segment_004; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": null, "type": "carry_on"}.
- service_004: USD 35.85; passengers passenger_001; segments segment_004; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 15, "type": "checked"}.
- service_005: USD 41.46; passengers passenger_001; segments segment_004; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 20, "type": "checked"}.
- service_006: USD 43.70; passengers passenger_001; segments segment_004; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 25, "type": "checked"}.
- service_007: USD 67.14; passengers passenger_001; segments segment_004; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 30, "type": "checked"}.
- service_008: USD 75.08; passengers passenger_001; segments segment_004; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 40, "type": "checked"}.
- service_009: USD 101.98; passengers passenger_001; segments segment_004; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 50, "type": "checked"}.

Fare conditions: {}

### 5. `off_034mJMQzs0kBuxnxDdXujo`

USD 90.66 total for 1 traveler(s); 0 connection(s); duration 139 minutes.
Details: ok; pre-detail fare: 90.66; expiry: 2026-10-26T00:04:00.740592Z.

- segment_005: AMS → BCN; 2027-01-24T21:40:00 → 2027-01-24T23:59:00; marketing VY (Vueling), operating VY (Vueling); segment duration PT2H19M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis DBALCVY.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 6. `off_034mJMQzs0kBuxnxDdXujt`

USD 90.66 total for 1 traveler(s); 0 connection(s); duration 140 minutes.
Details: ok; pre-detail fare: 90.66; expiry: 2026-10-26T00:04:01.788508Z.

- segment_010: AMS → BCN; 2027-01-24T07:00:00 → 2027-01-24T09:20:00; marketing VY (Vueling), operating VY (Vueling); segment duration PT2H20M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis DBALCVY.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 7. `off_034mJMVPCjUcWk7XHc68TB`

USD 151.00 total for 1 traveler(s); 1 connection(s); duration 320 minutes.
Details: ok; pre-detail fare: 151.00; expiry: 2026-10-26T00:49:02.730473Z.

- segment_014: AMS → CPH; 2027-01-24T14:40:00 → 2027-01-24T16:00:00; marketing D8 (Norwegian Air Sweden), operating D8 (Norwegian Air Sweden); segment duration PT1H20M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QCALF.
- segment_015: CPH → BCN; 2027-01-24T17:10:00 → 2027-01-24T20:00:00; marketing D8 (Norwegian Air Sweden), operating D8 (Norwegian Air Sweden); segment duration PT2H50M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QLCALF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 8. `off_034mJMVPCjUcWk7XHc68TC`

USD 181.06 total for 1 traveler(s); 1 connection(s); duration 320 minutes.
Details: ok; pre-detail fare: 180.93; expiry: 2026-10-26T00:19:03.000000Z.

- segment_017: AMS → FCO; 2027-01-24T17:55:00 → 2027-01-24T20:10:00; marketing AZ (ITA), operating AZ (ITA); segment duration PT2H15M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis K07LGTU9.
- segment_018: FCO → BCN; 2027-01-24T21:25:00 → 2027-01-24T23:15:00; marketing AZ (ITA), operating AZ (ITA); segment duration PT1H50M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis K07LGTU9.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "100", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 9. `off_034mJMSSinl1vJc4AGtFa4`

USD 192.99 total for 1 traveler(s); 1 connection(s); duration 425 minutes.
Details: error; pre-detail fare: unknown; expiry: 2026-10-26T00:18:54.000000Z.

- segment_021: AMS → ZRH; 2027-01-24T07:00:00 → 2027-01-24T08:25:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H25M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis K01NHBU9.
- segment_022: ZRH → BCN; 2027-01-24T12:20:00 → 2027-01-24T14:05:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H45M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis K01NHBU9.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 10. `off_034mJMVPCjUcWk7XHc68TE`

USD 222.52 total for 1 traveler(s); 1 connection(s); duration 320 minutes.
Details: ok; pre-detail fare: 222.40; expiry: 2026-10-26T00:19:05.000000Z.

- segment_026: AMS → FCO; 2027-01-24T17:55:00 → 2027-01-24T20:10:00; marketing AZ (ITA), operating AZ (ITA); segment duration PT2H15M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis K07CLSE9.
- segment_027: FCO → BCN; 2027-01-24T21:25:00 → 2027-01-24T23:15:00; marketing AZ (ITA), operating AZ (ITA); segment duration PT1H50M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis K07CLSE9.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "80", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 11. `off_034mJMVPCjUcWk7XHc68TJ`

USD 224.00 total for 1 traveler(s); 1 connection(s); duration 400 minutes.
Details: ok; pre-detail fare: 224.00; expiry: 2026-10-26T00:49:08.119980Z.

- segment_036: AMS → LIS; 2027-01-24T13:40:00 → 2027-01-24T15:50:00; marketing TP (TAP Air Portugal), operating TP (TAP Air Portugal); segment duration PT3H10M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis UF0DSC00.
- segment_037: LIS → BCN; 2027-01-24T17:25:00 → 2027-01-24T20:20:00; marketing TP (TAP Air Portugal), operating TP (TAP Air Portugal); segment duration PT1H55M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis UF0DSC00.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 12. `off_034mJMSSinl1vJc4AGtFa6`

USD 233.75 total for 1 traveler(s); 2 connection(s); duration 420 minutes.
Details: ok; pre-detail fare: 233.94; expiry: 2026-10-26T00:19:08.000000Z.

- segment_038: AMS → MUC; 2027-01-24T08:55:00 → 2027-01-24T10:20:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H25M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis KETLGTU0.
- segment_039: MUC → FCO; 2027-01-24T11:45:00 → 2027-01-24T13:15:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H30M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis KETLGTU0.
- segment_040: FCO → BCN; 2027-01-24T14:05:00 → 2027-01-24T15:55:00; marketing AZ (ITA), operating AZ (ITA); segment duration PT1H50M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis LEULGTX0.

Paid checked-bag services: 
- service_010: USD 38.78; passengers passenger_001; segments segment_038, segment_039, segment_040; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 13. `off_034mJMSSinl1vJc4AGtFa8`

USD 252.60 total for 1 traveler(s); 1 connection(s); duration 320 minutes.
Details: ok; pre-detail fare: 252.52; expiry: 2026-10-26T00:19:09.000000Z.

- segment_055: AMS → MUC; 2027-01-24T17:45:00 → 2027-01-24T19:10:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H25M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis TETNHBU9.
- segment_056: MUC → BCN; 2027-01-24T20:55:00 → 2027-01-24T23:05:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT2H10M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis TETNHBU9.

Paid checked-bag services: 
- service_011: USD 38.78; passengers passenger_001; segments segment_055, segment_056; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 14. `off_034mJMVPCjUcWk7XHc68TQ`

USD 255.00 total for 1 traveler(s); 1 connection(s); duration 455 minutes.
Details: ok; pre-detail fare: 255.00; expiry: 2026-10-26T00:49:12.022326Z.

- segment_059: AMS → ATH; 2027-01-24T14:10:00 → 2027-01-24T18:20:00; marketing GQ (Sky Express), operating GQ (Sky Express); segment duration PT3H10M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VILJOW.
- segment_060: ATH → BCN; 2027-01-24T19:30:00 → 2027-01-24T21:45:00; marketing GQ (Sky Express), operating GQ (Sky Express); segment duration PT3H15M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis VILJOW.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 15. `off_034mJMSSinl1vJc4AGtFaB`

USD 260.23 total for 1 traveler(s); 1 connection(s); duration 790 minutes.
Details: ok; pre-detail fare: 260.61; expiry: 2026-10-26T00:19:12.000000Z.

- segment_063: AMS → VIE; 2027-01-24T20:00:00 → 2027-01-24T21:50:00; marketing OS (Austrian), operating OS (Austrian); segment duration PT1H50M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis TETNHBU9.
- segment_064: VIE → BCN; 2027-01-25T06:50:00 → 2027-01-25T09:10:00; marketing OS (Austrian), operating OS (Austrian); segment duration PT2H20M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis TETNHBU9.

Paid checked-bag services: 
- service_012: USD 38.78; passengers passenger_001; segments segment_063, segment_064; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 16. `off_034mJMSSinl1vJc4AGtFaF`

USD 262.23 total for 1 traveler(s); 1 connection(s); duration 465 minutes.
Details: ok; pre-detail fare: 262.15; expiry: 2026-10-26T00:19:13.000000Z.

- segment_071: AMS → FRA; 2027-01-24T08:45:00 → 2027-01-24T09:50:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H5M.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis TETNHBU9.
- segment_072: FRA → BCN; 2027-01-24T14:30:00 → 2027-01-24T16:30:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT2H.
  - passenger_001: cabin economy (ECONOMY); checked bags 0; fare basis TETNHBU9.

Paid checked-bag services: 
- service_013: USD 38.78; passengers passenger_001; segments segment_071, segment_072; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 17. `off_034mJMVPCjUcWk7XHc68TR`

USD 282.70 total for 1 traveler(s); 1 connection(s); duration 470 minutes.
Details: ok; pre-detail fare: 282.70; expiry: 2026-10-26T00:49:15.852446Z.

- segment_094: AMS → CPH; 2027-01-24T10:30:00 → 2027-01-24T11:50:00; marketing SK (SAS), operating SK (SAS); segment duration PT1H20M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis TEOES.
- segment_095: CPH → BCN; 2027-01-24T15:30:00 → 2027-01-24T18:20:00; marketing SK (SAS), operating SK (SAS); segment duration PT2H50M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis TEOES.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 18. `off_034mJMSSinl1vJc4AGtFad`

USD 308.63 total for 1 traveler(s); 2 connection(s); duration 420 minutes.
Details: ok; pre-detail fare: 309.04; expiry: 2026-10-26T00:19:16.000000Z.

- segment_139: AMS → MUC; 2027-01-24T08:55:00 → 2027-01-24T10:20:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H25M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis KETCLSE0.
- segment_140: MUC → FCO; 2027-01-24T11:45:00 → 2027-01-24T13:15:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H30M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis KETCLSE0.
- segment_141: FCO → BCN; 2027-01-24T14:05:00 → 2027-01-24T15:55:00; marketing AZ (ITA), operating AZ (ITA); segment duration PT1H50M.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis LEUCLSP0.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "160", "penalty_currency": "EUR"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 19. `off_034mJMVPCjUcWk7XHc68Tc`

USD 353.00 total for 1 traveler(s); 1 connection(s); duration 320 minutes.
Details: ok; pre-detail fare: 353.00; expiry: 2026-10-26T00:49:18.418435Z.

- segment_211: AMS → CPH; 2027-01-24T14:40:00 → 2027-01-24T16:00:00; marketing D8 (Norwegian Air Sweden), operating D8 (Norwegian Air Sweden); segment duration PT1H20M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis ABX.
- segment_212: CPH → BCN; 2027-01-24T17:10:00 → 2027-01-24T20:00:00; marketing D8 (Norwegian Air Sweden), operating D8 (Norwegian Air Sweden); segment duration PT2H50M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis ALBX.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 20. `off_034mJMVPCjUcWk7XHc68U8`

USD 666.60 total for 1 traveler(s); 1 connection(s); duration 745 minutes.
Details: ok; pre-detail fare: 666.60; expiry: 2026-10-26T00:49:19.648702Z.

- segment_307: AMS → IST; 2027-01-24T22:30:00 → 2027-01-25T03:50:00; marketing TK (Turkish Airlines), operating TK (Turkish Airlines); segment duration PT3H20M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis QYFLR.
- segment_308: IST → BCN; 2027-01-25T09:10:00 → 2027-01-25T10:55:00; marketing TK (Turkish Airlines), operating TK (Turkish Airlines); segment duration PT3H45M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis LLTFLR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}


## search-07-sparse: NRT → ICN, 2027-02-07

Travelers: 1. Environment: test. Captured: 2026-10-25T23:49:46.061723+00:00. Candidate hash: `26ec171f4039f4e9c9a760fe11fcf143b9dc0fd35b2eed909f7a4ab1cc46b373`.

Traveler: Fly economy. Favor a practical departure time and a short trip.

Translated preferences:

```json
{
  "cabin_class": "economy",
  "max_connections": null,
  "departure_time_from": null,
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": null,
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [],
  "checked_bags_per_traveler": 0,
  "require_included_checked_bags": false,
  "requirements": "Favor a practical departure time and a short trip.",
  "summary": "economy; see normalized requirements"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJN5IBhu1FXv84Z0zOC`

USD 73.00 total for 1 traveler(s); 0 connection(s); duration 135 minutes.
Details: ok; pre-detail fare: 73.00; expiry: 2026-10-26T00:19:19.992553Z.

- segment_001: NRT → ICN; 2027-02-07T04:38:00 → 2027-02-07T06:53:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT2H15M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_001; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 2. `off_034mJN8PgaGcyCVwWSCrWH`

USD 134.40 total for 1 traveler(s); 0 connection(s); duration 170 minutes.
Details: ok; pre-detail fare: 134.40; expiry: 2026-10-26T00:49:22.779075Z.

- segment_007: NRT → ICN; 2027-02-07T10:40:00 → 2027-02-07T13:30:00; marketing 7C (Jeju Air), operating 7C (Jeju Air); segment duration PT2H50M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis HV3OJP.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 3. `off_034mJN8PgaGcyCVwWSCrWG`

USD 134.40 total for 1 traveler(s); 0 connection(s); duration 175 minutes.
Details: ok; pre-detail fare: 134.40; expiry: 2026-10-26T00:49:23.667591Z.

- segment_006: NRT → ICN; 2027-02-07T11:35:00 → 2027-02-07T14:30:00; marketing 7C (Jeju Air), operating 7C (Jeju Air); segment duration PT2H55M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis HV3OJP.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 4. `off_034mJN8PgaGcyCVwWSCrWC`

USD 134.40 total for 1 traveler(s); 0 connection(s); duration 185 minutes.
Details: ok; pre-detail fare: 134.40; expiry: 2026-10-26T00:49:24.430587Z.

- segment_002: NRT → ICN; 2027-02-07T14:00:00 → 2027-02-07T17:05:00; marketing 7C (Jeju Air), operating 7C (Jeju Air); segment duration PT3H5M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis HV3OJP.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 5. `off_034mJN8PgaGcyCVwWSCrWI`

USD 148.50 total for 1 traveler(s); 0 connection(s); duration 170 minutes.
Details: ok; pre-detail fare: 148.50; expiry: 2026-10-26T00:49:25.324164Z.

- segment_008: NRT → ICN; 2027-02-07T12:30:00 → 2027-02-07T15:20:00; marketing YP (Air Premia), operating YP (Air Premia); segment duration PT2H50M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis VOYS2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 6. `off_034mJN8PgaGcyCVwWSCrWL`

USD 261.40 total for 1 traveler(s); 0 connection(s); duration 150 minutes.
Details: ok; pre-detail fare: 261.40; expiry: 2026-10-26T00:49:26.644505Z.

- segment_011: NRT → ICN; 2027-02-07T08:30:00 → 2027-02-07T11:00:00; marketing OZ (Asiana Airlines), operating OZ (Asiana Airlines); segment duration PT2H30M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis VKWOJK.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 7. `off_034mJN8PgaGcyCVwWSCrWO`

USD 495.40 total for 1 traveler(s); 1 connection(s); duration 465 minutes.
Details: error; pre-detail fare: unknown; expiry: 2026-10-26T00:49:21.948323Z.

- segment_015: NRT → PVG; 2027-02-07T13:00:00 → 2027-02-07T16:00:00; marketing MU (China Eastern Airlines), operating MU (China Eastern Airlines); segment duration PT4H.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis TKE0WCS5.
- segment_016: PVG → ICN; 2027-02-07T17:45:00 → 2027-02-07T20:45:00; marketing MU (China Eastern Airlines), operating MU (China Eastern Airlines); segment duration PT2H.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis SSE0WCS7.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 8. `off_034mJN8PgaGcyCVwWSCrWS`

USD 509.30 total for 1 traveler(s); 0 connection(s); duration 160 minutes.
Details: ok; pre-detail fare: 509.00; expiry: 2026-10-26T00:49:28.680044Z.

- segment_020: NRT → ICN; 2027-02-07T14:00:00 → 2027-02-07T16:40:00; marketing KE (Korean Air), operating KE (Korean Air); segment duration PT2H40M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis MNW00RJN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 9. `off_034mJN8PgaGcyCVwWSCrWQ`

USD 509.30 total for 1 traveler(s); 0 connection(s); duration 165 minutes.
Details: ok; pre-detail fare: 509.00; expiry: 2026-10-26T00:49:29.867195Z.

- segment_018: NRT → ICN; 2027-02-07T17:10:00 → 2027-02-07T19:55:00; marketing KE (Korean Air), operating KE (Korean Air); segment duration PT2H45M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis MNW00RJN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 10. `off_034mJN8PgaGcyCVwWSCrWT`

USD 520.10 total for 1 traveler(s); 0 connection(s); duration 145 minutes.
Details: ok; pre-detail fare: 520.10; expiry: 2026-10-26T00:49:31.047287Z.

- segment_021: NRT → ICN; 2027-02-07T20:30:00 → 2027-02-07T22:55:00; marketing ET (Ethiopian Airlines), operating ET (Ethiopian Airlines); segment duration PT2H25M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis SOWJP.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 11. `off_034mJN8PgaGcyCVwWSCrWU`

USD 536.40 total for 1 traveler(s); 1 connection(s); duration 590 minutes.
Details: error; pre-detail fare: unknown; expiry: 2026-10-26T00:49:21.949210Z.

- segment_022: NRT → PVG; 2027-02-07T10:55:00 → 2027-02-07T13:45:00; marketing MU (China Eastern Airlines), operating MU (China Eastern Airlines); segment duration PT3H50M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis TKE5WDF5.
- segment_023: PVG → ICN; 2027-02-07T17:45:00 → 2027-02-07T20:45:00; marketing MU (China Eastern Airlines), operating MU (China Eastern Airlines); segment duration PT2H.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis SSE0WDF7.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 12. `off_034mJN8PgaGcyCVwWSCrWd`

USD 827.10 total for 1 traveler(s); 0 connection(s); duration 160 minutes.
Details: ok; pre-detail fare: 827.10; expiry: 2026-10-26T00:49:33.194501Z.

- segment_033: NRT → ICN; 2027-02-07T14:00:00 → 2027-02-07T16:40:00; marketing JL (JAL), operating KE (Korean Air); segment duration PT2H40M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis KNN3OVCD.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 13. `off_034mJN8PgaGcyCVwWSCrWe`

USD 832.20 total for 1 traveler(s); 1 connection(s); duration 515 minutes.
Details: error; pre-detail fare: unknown; expiry: 2026-10-26T00:49:21.943421Z.

- segment_034: NRT → DLC; 2027-02-07T13:20:00 → 2027-02-07T15:50:00; marketing CZ (China Southern Airlines), operating CZ (China Southern Airlines); segment duration PT3H30M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis L2LSFSJP.
- segment_035: DLC → ICN; 2027-02-07T19:30:00 → 2027-02-07T21:55:00; marketing CZ (China Southern Airlines), operating CZ (China Southern Airlines); segment duration PT1H25M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis Y2AFFSQK.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 14. `off_034mJN8PgaGcyCVwWSCrWh`

USD 892.20 total for 1 traveler(s); 1 connection(s); duration 420 minutes.
Details: error; pre-detail fare: unknown; expiry: 2026-10-26T00:49:21.943573Z.

- segment_040: NRT → SHE; 2027-02-07T13:50:00 → 2027-02-07T16:30:00; marketing CZ (China Southern Airlines), operating CZ (China Southern Airlines); segment duration PT3H40M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis L2LSFSJP.
- segment_041: SHE → ICN; 2027-02-07T18:00:00 → 2027-02-07T20:50:00; marketing CZ (China Southern Airlines), operating CZ (China Southern Airlines); segment duration PT1H50M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis Y2AFFSQK.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 15. `off_034mJN8PgaGcyCVwWSCrWj`

USD 1034.40 total for 1 traveler(s); 1 connection(s); duration 670 minutes.
Details: error; pre-detail fare: unknown; expiry: 2026-10-26T00:49:21.944246Z.

- segment_044: NRT → PVG; 2027-02-07T09:35:00 → 2027-02-07T12:20:00; marketing MU (China Eastern Airlines), operating JL (JAL); segment duration PT3H45M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis HSJ0WDN5.
- segment_045: PVG → ICN; 2027-02-07T17:45:00 → 2027-02-07T20:45:00; marketing MU (China Eastern Airlines), operating MU (China Eastern Airlines); segment duration PT2H.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis SSE0WCS7.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 16. `off_034mJN8PgaGcyCVwWSCrWk`

USD 1064.40 total for 1 traveler(s); 1 connection(s); duration 670 minutes.
Details: error; pre-detail fare: unknown; expiry: 2026-10-26T00:49:21.944448Z.

- segment_046: NRT → PVG; 2027-02-07T09:35:00 → 2027-02-07T12:20:00; marketing MU (China Eastern Airlines), operating JL (JAL); segment duration PT3H45M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis HSJ0WDN5.
- segment_047: PVG → ICN; 2027-02-07T17:45:00 → 2027-02-07T20:45:00; marketing MU (China Eastern Airlines), operating MU (China Eastern Airlines); segment duration PT2H.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis SSE0WDF7.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 17. `off_034mJN8PgaGcyCVwWSCrWl`

USD 1106.10 total for 1 traveler(s); 0 connection(s); duration 175 minutes.
Details: ok; pre-detail fare: 1106.10; expiry: 2026-10-26T00:49:42.061472Z.

- segment_048: NRT → ICN; 2027-02-07T20:40:00 → 2027-02-07T23:35:00; marketing JL (JAL), operating KE (Korean Air); segment duration PT2H55M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis YNN0OABA.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 18. `off_034mJN8PgaGcyCVwWSCrWs`

USD 1112.10 total for 1 traveler(s); 1 connection(s); duration 320 minutes.
Details: ok; pre-detail fare: 1112.10; expiry: 2026-10-26T00:49:43.406921Z.

- segment_058: NRT → NGO; 2027-02-07T10:30:00 → 2027-02-07T11:40:00; marketing JL (JAL), operating JL (JAL); segment duration PT1H10M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis YNN0OABA.
- segment_059: NGO → ICN; 2027-02-07T13:40:00 → 2027-02-07T15:50:00; marketing JL (JAL), operating KE (Korean Air); segment duration PT2H10M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis YNN0OABA.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 19. `off_034mJN8PgaGcyCVwWSCrWq`

USD 1112.10 total for 1 traveler(s); 1 connection(s); duration 1275 minutes.
Details: ok; pre-detail fare: 1112.10; expiry: 2026-10-26T00:49:44.510141Z.

- segment_054: NRT → NGO; 2027-02-07T18:35:00 → 2027-02-07T19:50:00; marketing JL (JAL), operating JL (JAL); segment duration PT1H15M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis YNN0OABA.
- segment_055: NGO → ICN; 2027-02-08T13:40:00 → 2027-02-08T15:50:00; marketing JL (JAL), operating KE (Korean Air); segment duration PT2H10M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis YNN0OABA.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 20. `off_034mJN8PgaGcyCVwWSCrWu`

USD 2723.40 total for 1 traveler(s); 1 connection(s); duration 590 minutes.
Details: ok; pre-detail fare: 2604.40; expiry: 2026-10-26T00:49:45.943710Z.

- segment_062: NRT → PVG; 2027-02-07T10:55:00 → 2027-02-07T13:45:00; marketing MU (China Eastern Airlines), operating MU (China Eastern Airlines); segment duration PT3H50M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis YSE0WDN5.
- segment_063: PVG → ICN; 2027-02-07T17:45:00 → 2027-02-07T20:45:00; marketing MU (China Eastern Airlines), operating MU (China Eastern Airlines); segment duration PT2H.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis YSE0WCN7.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}


## search-07-detailed: NRT → ICN, 2027-02-07

Travelers: 1. Environment: test. Captured: 2026-10-25T23:49:46.061723+00:00. Candidate hash: `26ec171f4039f4e9c9a760fe11fcf143b9dc0fd35b2eed909f7a4ab1cc46b373`.

Traveler: Fly economy. Nonstop only. Only use operating airline(s) Korean Air (KE). I require 1 checked bag(s) included per traveler. Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. Prioritize the lowest total cost; airline preference is only a tie-breaker. Depart no earlier than 14:00; arrive by 16:59 local time on the listed arrival date.

Translated preferences:

```json
{
  "cabin_class": "economy",
  "max_connections": 0,
  "departure_time_from": "14:00",
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": "16:59",
  "required_airline_iata_codes": [
    "KE"
  ],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [],
  "checked_bags_per_traveler": 1,
  "require_included_checked_bags": true,
  "requirements": "Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. Prioritize the lowest total cost; airline preference is only a tie-breaker. The arrival cutoff applies to the local arrival date shown in the itinerary.",
  "summary": "economy; maximum 0 connection(s); 1 checked bag(s) per traveler"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJN5IBhu1FXv84Z0zOC`

USD 73.00 total for 1 traveler(s); 0 connection(s); duration 135 minutes.
Details: ok; pre-detail fare: 73.00; expiry: 2026-10-26T00:19:19.992553Z.

- segment_001: NRT → ICN; 2027-02-07T04:38:00 → 2027-02-07T06:53:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT2H15M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_001; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 2. `off_034mJN8PgaGcyCVwWSCrWH`

USD 134.40 total for 1 traveler(s); 0 connection(s); duration 170 minutes.
Details: ok; pre-detail fare: 134.40; expiry: 2026-10-26T00:49:22.779075Z.

- segment_007: NRT → ICN; 2027-02-07T10:40:00 → 2027-02-07T13:30:00; marketing 7C (Jeju Air), operating 7C (Jeju Air); segment duration PT2H50M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis HV3OJP.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 3. `off_034mJN8PgaGcyCVwWSCrWG`

USD 134.40 total for 1 traveler(s); 0 connection(s); duration 175 minutes.
Details: ok; pre-detail fare: 134.40; expiry: 2026-10-26T00:49:23.667591Z.

- segment_006: NRT → ICN; 2027-02-07T11:35:00 → 2027-02-07T14:30:00; marketing 7C (Jeju Air), operating 7C (Jeju Air); segment duration PT2H55M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis HV3OJP.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 4. `off_034mJN8PgaGcyCVwWSCrWC`

USD 134.40 total for 1 traveler(s); 0 connection(s); duration 185 minutes.
Details: ok; pre-detail fare: 134.40; expiry: 2026-10-26T00:49:24.430587Z.

- segment_002: NRT → ICN; 2027-02-07T14:00:00 → 2027-02-07T17:05:00; marketing 7C (Jeju Air), operating 7C (Jeju Air); segment duration PT3H5M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis HV3OJP.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 5. `off_034mJN8PgaGcyCVwWSCrWI`

USD 148.50 total for 1 traveler(s); 0 connection(s); duration 170 minutes.
Details: ok; pre-detail fare: 148.50; expiry: 2026-10-26T00:49:25.324164Z.

- segment_008: NRT → ICN; 2027-02-07T12:30:00 → 2027-02-07T15:20:00; marketing YP (Air Premia), operating YP (Air Premia); segment duration PT2H50M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis VOYS2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 6. `off_034mJN8PgaGcyCVwWSCrWL`

USD 261.40 total for 1 traveler(s); 0 connection(s); duration 150 minutes.
Details: ok; pre-detail fare: 261.40; expiry: 2026-10-26T00:49:26.644505Z.

- segment_011: NRT → ICN; 2027-02-07T08:30:00 → 2027-02-07T11:00:00; marketing OZ (Asiana Airlines), operating OZ (Asiana Airlines); segment duration PT2H30M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis VKWOJK.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 7. `off_034mJN8PgaGcyCVwWSCrWO`

USD 495.40 total for 1 traveler(s); 1 connection(s); duration 465 minutes.
Details: error; pre-detail fare: unknown; expiry: 2026-10-26T00:49:21.948323Z.

- segment_015: NRT → PVG; 2027-02-07T13:00:00 → 2027-02-07T16:00:00; marketing MU (China Eastern Airlines), operating MU (China Eastern Airlines); segment duration PT4H.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis TKE0WCS5.
- segment_016: PVG → ICN; 2027-02-07T17:45:00 → 2027-02-07T20:45:00; marketing MU (China Eastern Airlines), operating MU (China Eastern Airlines); segment duration PT2H.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis SSE0WCS7.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 8. `off_034mJN8PgaGcyCVwWSCrWS`

USD 509.30 total for 1 traveler(s); 0 connection(s); duration 160 minutes.
Details: ok; pre-detail fare: 509.00; expiry: 2026-10-26T00:49:28.680044Z.

- segment_020: NRT → ICN; 2027-02-07T14:00:00 → 2027-02-07T16:40:00; marketing KE (Korean Air), operating KE (Korean Air); segment duration PT2H40M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis MNW00RJN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 9. `off_034mJN8PgaGcyCVwWSCrWQ`

USD 509.30 total for 1 traveler(s); 0 connection(s); duration 165 minutes.
Details: ok; pre-detail fare: 509.00; expiry: 2026-10-26T00:49:29.867195Z.

- segment_018: NRT → ICN; 2027-02-07T17:10:00 → 2027-02-07T19:55:00; marketing KE (Korean Air), operating KE (Korean Air); segment duration PT2H45M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis MNW00RJN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 10. `off_034mJN8PgaGcyCVwWSCrWT`

USD 520.10 total for 1 traveler(s); 0 connection(s); duration 145 minutes.
Details: ok; pre-detail fare: 520.10; expiry: 2026-10-26T00:49:31.047287Z.

- segment_021: NRT → ICN; 2027-02-07T20:30:00 → 2027-02-07T22:55:00; marketing ET (Ethiopian Airlines), operating ET (Ethiopian Airlines); segment duration PT2H25M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis SOWJP.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 11. `off_034mJN8PgaGcyCVwWSCrWU`

USD 536.40 total for 1 traveler(s); 1 connection(s); duration 590 minutes.
Details: error; pre-detail fare: unknown; expiry: 2026-10-26T00:49:21.949210Z.

- segment_022: NRT → PVG; 2027-02-07T10:55:00 → 2027-02-07T13:45:00; marketing MU (China Eastern Airlines), operating MU (China Eastern Airlines); segment duration PT3H50M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis TKE5WDF5.
- segment_023: PVG → ICN; 2027-02-07T17:45:00 → 2027-02-07T20:45:00; marketing MU (China Eastern Airlines), operating MU (China Eastern Airlines); segment duration PT2H.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis SSE0WDF7.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 12. `off_034mJN8PgaGcyCVwWSCrWd`

USD 827.10 total for 1 traveler(s); 0 connection(s); duration 160 minutes.
Details: ok; pre-detail fare: 827.10; expiry: 2026-10-26T00:49:33.194501Z.

- segment_033: NRT → ICN; 2027-02-07T14:00:00 → 2027-02-07T16:40:00; marketing JL (JAL), operating KE (Korean Air); segment duration PT2H40M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis KNN3OVCD.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 13. `off_034mJN8PgaGcyCVwWSCrWe`

USD 832.20 total for 1 traveler(s); 1 connection(s); duration 515 minutes.
Details: error; pre-detail fare: unknown; expiry: 2026-10-26T00:49:21.943421Z.

- segment_034: NRT → DLC; 2027-02-07T13:20:00 → 2027-02-07T15:50:00; marketing CZ (China Southern Airlines), operating CZ (China Southern Airlines); segment duration PT3H30M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis L2LSFSJP.
- segment_035: DLC → ICN; 2027-02-07T19:30:00 → 2027-02-07T21:55:00; marketing CZ (China Southern Airlines), operating CZ (China Southern Airlines); segment duration PT1H25M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis Y2AFFSQK.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 14. `off_034mJN8PgaGcyCVwWSCrWh`

USD 892.20 total for 1 traveler(s); 1 connection(s); duration 420 minutes.
Details: error; pre-detail fare: unknown; expiry: 2026-10-26T00:49:21.943573Z.

- segment_040: NRT → SHE; 2027-02-07T13:50:00 → 2027-02-07T16:30:00; marketing CZ (China Southern Airlines), operating CZ (China Southern Airlines); segment duration PT3H40M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis L2LSFSJP.
- segment_041: SHE → ICN; 2027-02-07T18:00:00 → 2027-02-07T20:50:00; marketing CZ (China Southern Airlines), operating CZ (China Southern Airlines); segment duration PT1H50M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis Y2AFFSQK.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 15. `off_034mJN8PgaGcyCVwWSCrWj`

USD 1034.40 total for 1 traveler(s); 1 connection(s); duration 670 minutes.
Details: error; pre-detail fare: unknown; expiry: 2026-10-26T00:49:21.944246Z.

- segment_044: NRT → PVG; 2027-02-07T09:35:00 → 2027-02-07T12:20:00; marketing MU (China Eastern Airlines), operating JL (JAL); segment duration PT3H45M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis HSJ0WDN5.
- segment_045: PVG → ICN; 2027-02-07T17:45:00 → 2027-02-07T20:45:00; marketing MU (China Eastern Airlines), operating MU (China Eastern Airlines); segment duration PT2H.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis SSE0WCS7.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 16. `off_034mJN8PgaGcyCVwWSCrWk`

USD 1064.40 total for 1 traveler(s); 1 connection(s); duration 670 minutes.
Details: error; pre-detail fare: unknown; expiry: 2026-10-26T00:49:21.944448Z.

- segment_046: NRT → PVG; 2027-02-07T09:35:00 → 2027-02-07T12:20:00; marketing MU (China Eastern Airlines), operating JL (JAL); segment duration PT3H45M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis HSJ0WDN5.
- segment_047: PVG → ICN; 2027-02-07T17:45:00 → 2027-02-07T20:45:00; marketing MU (China Eastern Airlines), operating MU (China Eastern Airlines); segment duration PT2H.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis SSE0WDF7.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 17. `off_034mJN8PgaGcyCVwWSCrWl`

USD 1106.10 total for 1 traveler(s); 0 connection(s); duration 175 minutes.
Details: ok; pre-detail fare: 1106.10; expiry: 2026-10-26T00:49:42.061472Z.

- segment_048: NRT → ICN; 2027-02-07T20:40:00 → 2027-02-07T23:35:00; marketing JL (JAL), operating KE (Korean Air); segment duration PT2H55M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis YNN0OABA.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 18. `off_034mJN8PgaGcyCVwWSCrWs`

USD 1112.10 total for 1 traveler(s); 1 connection(s); duration 320 minutes.
Details: ok; pre-detail fare: 1112.10; expiry: 2026-10-26T00:49:43.406921Z.

- segment_058: NRT → NGO; 2027-02-07T10:30:00 → 2027-02-07T11:40:00; marketing JL (JAL), operating JL (JAL); segment duration PT1H10M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis YNN0OABA.
- segment_059: NGO → ICN; 2027-02-07T13:40:00 → 2027-02-07T15:50:00; marketing JL (JAL), operating KE (Korean Air); segment duration PT2H10M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis YNN0OABA.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 19. `off_034mJN8PgaGcyCVwWSCrWq`

USD 1112.10 total for 1 traveler(s); 1 connection(s); duration 1275 minutes.
Details: ok; pre-detail fare: 1112.10; expiry: 2026-10-26T00:49:44.510141Z.

- segment_054: NRT → NGO; 2027-02-07T18:35:00 → 2027-02-07T19:50:00; marketing JL (JAL), operating JL (JAL); segment duration PT1H15M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis YNN0OABA.
- segment_055: NGO → ICN; 2027-02-08T13:40:00 → 2027-02-08T15:50:00; marketing JL (JAL), operating KE (Korean Air); segment duration PT2H10M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis YNN0OABA.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 20. `off_034mJN8PgaGcyCVwWSCrWu`

USD 2723.40 total for 1 traveler(s); 1 connection(s); duration 590 minutes.
Details: ok; pre-detail fare: 2604.40; expiry: 2026-10-26T00:49:45.943710Z.

- segment_062: NRT → PVG; 2027-02-07T10:55:00 → 2027-02-07T13:45:00; marketing MU (China Eastern Airlines), operating MU (China Eastern Airlines); segment duration PT3H50M.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis YSE0WDN5.
- segment_063: PVG → ICN; 2027-02-07T17:45:00 → 2027-02-07T20:45:00; marketing MU (China Eastern Airlines), operating MU (China Eastern Airlines); segment duration PT2H.
  - passenger_001: cabin economy (Economy); checked bags 2; fare basis YSE0WCN7.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}


## search-08-sparse: SYD → MEL, 2027-02-21

Travelers: 1. Environment: test. Captured: 2026-10-25T23:49:47.997623+00:00. Candidate hash: `32cffa441f6656f047ea03fb1f39bed4d03760dc82bbf4942499e83105a953ef`.

Traveler: Fly economy. Balance price with journey duration; avoid a long detour for a tiny saving.

Translated preferences:

```json
{
  "cabin_class": "economy",
  "max_connections": null,
  "departure_time_from": null,
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": null,
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [],
  "checked_bags_per_traveler": 0,
  "require_included_checked_bags": false,
  "requirements": "Balance price with journey duration; avoid a long detour for a tiny saving.",
  "summary": "economy; see normalized requirements"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJNkXyfoEToSJffR9ZA`

USD 53.61 total for 1 traveler(s); 0 connection(s); duration 91 minutes.
Details: ok; pre-detail fare: 53.61; expiry: 2026-10-26T00:19:46.231181Z.

- segment_001: SYD → MEL; 2027-02-21T15:29:00 → 2027-02-21T17:00:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT1H31M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 2. `off_034mJNkXgXfW0XcbD8r7Ue`

USD 54.04 total for 1 traveler(s); 0 connection(s); duration 91 minutes.
Details: ok; pre-detail fare: 54.04; expiry: 2026-10-26T00:19:46.228656Z.

- segment_002: SYD → MEL; 2027-02-21T15:29:00 → 2027-02-21T17:00:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT1H31M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 3. `off_034mJNkXaUxHBS0h3d9G9A`

USD 54.30 total for 1 traveler(s); 0 connection(s); duration 91 minutes.
Details: ok; pre-detail fare: 54.30; expiry: 2026-10-26T00:19:46.227339Z.

- segment_003: SYD → MEL; 2027-02-21T15:29:00 → 2027-02-21T17:00:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT1H31M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_002: USD 20.00; passengers passenger_001; segments segment_003; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}


## search-08-detailed: SYD → MEL, 2027-02-21

Travelers: 1. Environment: test. Captured: 2026-10-25T23:49:47.997623+00:00. Candidate hash: `32cffa441f6656f047ea03fb1f39bed4d03760dc82bbf4942499e83105a953ef`.

Traveler: Fly economy. Up to 2 connection(s) are acceptable. Prefer operating airline(s) British Airways (BA). I need 1 checked bag(s) per traveler. Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. I would pay up to USD 75 more per traveler to shorten the trip by at least two hours; otherwise prioritize cost. Exclude operating airline AA. Depart no earlier than 15:00; arrive by 17:59 local time on the listed arrival date.

Translated preferences:

```json
{
  "cabin_class": "economy",
  "max_connections": 2,
  "departure_time_from": "15:00",
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": "17:59",
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [
    "AA"
  ],
  "preferred_airline_iata_codes": [
    "BA"
  ],
  "checked_bags_per_traveler": 1,
  "require_included_checked_bags": false,
  "requirements": "Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. I would pay up to USD 75 more per traveler to shorten the trip by at least two hours; otherwise prioritize cost. The arrival cutoff applies to the local arrival date shown in the itinerary.",
  "summary": "economy; maximum 2 connection(s); 1 checked bag(s) per traveler"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJNkXyfoEToSJffR9ZA`

USD 53.61 total for 1 traveler(s); 0 connection(s); duration 91 minutes.
Details: ok; pre-detail fare: 53.61; expiry: 2026-10-26T00:19:46.231181Z.

- segment_001: SYD → MEL; 2027-02-21T15:29:00 → 2027-02-21T17:00:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT1H31M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 2. `off_034mJNkXgXfW0XcbD8r7Ue`

USD 54.04 total for 1 traveler(s); 0 connection(s); duration 91 minutes.
Details: ok; pre-detail fare: 54.04; expiry: 2026-10-26T00:19:46.228656Z.

- segment_002: SYD → MEL; 2027-02-21T15:29:00 → 2027-02-21T17:00:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT1H31M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 3. `off_034mJNkXaUxHBS0h3d9G9A`

USD 54.30 total for 1 traveler(s); 0 connection(s); duration 91 minutes.
Details: ok; pre-detail fare: 54.30; expiry: 2026-10-26T00:19:46.227339Z.

- segment_003: SYD → MEL; 2027-02-21T15:29:00 → 2027-02-21T17:00:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT1H31M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_002: USD 20.00; passengers passenger_001; segments segment_003; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}


## search-09-sparse: ORD → DEN, 2027-03-07

Travelers: 1. Environment: test. Captured: 2026-10-25T23:50:02.944080+00:00. Candidate hash: `e893a830a22742ddcf4c0573f2dcbb3eb6ea4ce14ae5b2a232a538d20a40c503`.

Traveler: Fly economy. Prefer the shortest total journey unless the fare difference is substantial.

Translated preferences:

```json
{
  "cabin_class": "economy",
  "max_connections": null,
  "departure_time_from": null,
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": null,
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [],
  "checked_bags_per_traveler": 0,
  "require_included_checked_bags": false,
  "requirements": "Prefer the shortest total journey unless the fare difference is substantial.",
  "summary": "economy; see normalized requirements"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJNnZ25aWa1DooQPtdQ`

USD 78.96 total for 1 traveler(s); 0 connection(s); duration 149 minutes.
Details: ok; pre-detail fare: 78.96; expiry: 2026-10-26T00:19:48.150264Z.

- segment_001: ORD → DEN; 2027-03-07T04:38:00 → 2027-03-07T06:07:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT2H29M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}}

### 2. `off_034mJNnYjxRo6kO6LtYXTs`

USD 79.47 total for 1 traveler(s); 0 connection(s); duration 149 minutes.
Details: ok; pre-detail fare: 79.47; expiry: 2026-10-26T00:19:48.147216Z.

- segment_002: ORD → DEN; 2027-03-07T04:38:00 → 2027-03-07T06:07:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT2H29M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 3. `off_034mJNnYdujZHemCCO3KNs`

USD 80.80 total for 1 traveler(s); 0 connection(s); duration 149 minutes.
Details: ok; pre-detail fare: 80.80; expiry: 2026-10-26T00:19:48.146319Z.

- segment_003: ORD → DEN; 2027-03-07T04:38:00 → 2027-03-07T06:07:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT2H29M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_002: USD 20.00; passengers passenger_001; segments segment_003; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 4. `off_034mJNnYq0A2vq00VPBAtk`

USD 81.22 total for 1 traveler(s); 0 connection(s); duration 149 minutes.
Details: ok; pre-detail fare: 81.22; expiry: 2026-10-26T00:19:48.148207Z.

- segment_004: ORD → DEN; 2027-03-07T04:38:00 → 2027-03-07T06:07:00; marketing IB (Iberia), operating IB (Iberia); segment duration PT2H29M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}}

### 5. `off_034mJNpmBfWw0MR8bxUO48`

USD 337.20 total for 1 traveler(s); 1 connection(s); duration 597 minutes.
Details: ok; pre-detail fare: 337.20; expiry: 2026-10-26T00:49:51.403171Z.

- segment_005: ORD → SAN; 2027-03-07T14:54:00 → 2027-03-07T17:19:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT4H25M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH5OAVBN.
- segment_006: SAN → DEN; 2027-03-07T20:29:00 → 2027-03-07T23:51:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H22M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH2OASBN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 6. `off_034mJNpmBfWw0MR8bxUO4B`

USD 378.20 total for 1 traveler(s); 1 connection(s); duration 496 minutes.
Details: ok; pre-detail fare: 378.20; expiry: 2026-10-26T00:49:52.360609Z.

- segment_011: ORD → SEA; 2027-03-07T08:00:00 → 2027-03-07T10:40:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT4H40M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH5OAVBN.
- segment_012: SEA → DEN; 2027-03-07T11:30:00 → 2027-03-07T15:16:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H46M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH2OAVBN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 7. `off_034mJNpmBfWw0MR8bxUO4A`

USD 378.20 total for 1 traveler(s); 1 connection(s); duration 511 minutes.
Details: ok; pre-detail fare: 378.20; expiry: 2026-10-26T00:49:53.313076Z.

- segment_009: ORD → SEA; 2027-03-07T15:09:00 → 2027-03-07T17:51:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT4H42M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH5OAVBN.
- segment_010: SEA → DEN; 2027-03-07T18:50:00 → 2027-03-07T22:40:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H50M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH2OAVBN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 8. `off_034mJNpmBfWw0MR8bxUO49`

USD 378.20 total for 1 traveler(s); 1 connection(s); duration 616 minutes.
Details: ok; pre-detail fare: 378.20; expiry: 2026-10-26T00:49:54.154197Z.

- segment_007: ORD → SEA; 2027-03-07T06:00:00 → 2027-03-07T08:39:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT4H39M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH5OAVBN.
- segment_008: SEA → DEN; 2027-03-07T11:30:00 → 2027-03-07T15:16:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H46M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH2OAVBN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 9. `off_034mJNpmBfWw0MR8bxUO4C`

USD 422.20 total for 1 traveler(s); 1 connection(s); duration 597 minutes.
Details: ok; pre-detail fare: 422.20; expiry: 2026-10-26T00:49:55.060178Z.

- segment_013: ORD → SAN; 2027-03-07T14:54:00 → 2027-03-07T17:19:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT4H25M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH5OAVMN.
- segment_014: SAN → DEN; 2027-03-07T20:29:00 → 2027-03-07T23:51:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H22M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH2OASMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 10. `off_034mJNpmBfWw0MR8bxUO4F`

USD 473.21 total for 1 traveler(s); 1 connection(s); duration 496 minutes.
Details: ok; pre-detail fare: 473.21; expiry: 2026-10-26T00:49:56.436940Z.

- segment_019: ORD → SEA; 2027-03-07T08:00:00 → 2027-03-07T10:40:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT4H40M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH5OAVMN.
- segment_020: SEA → DEN; 2027-03-07T11:30:00 → 2027-03-07T15:16:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H46M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH2OAVMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 11. `off_034mJNpmBfWw0MR8bxUO4E`

USD 473.21 total for 1 traveler(s); 1 connection(s); duration 511 minutes.
Details: ok; pre-detail fare: 473.21; expiry: 2026-10-26T00:49:57.300445Z.

- segment_017: ORD → SEA; 2027-03-07T15:09:00 → 2027-03-07T17:51:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT4H42M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH5OAVMN.
- segment_018: SEA → DEN; 2027-03-07T18:50:00 → 2027-03-07T22:40:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H50M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH2OAVMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 12. `off_034mJNpmBfWw0MR8bxUO4D`

USD 473.21 total for 1 traveler(s); 1 connection(s); duration 616 minutes.
Details: ok; pre-detail fare: 473.21; expiry: 2026-10-26T00:49:58.161745Z.

- segment_015: ORD → SEA; 2027-03-07T06:00:00 → 2027-03-07T08:39:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT4H39M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH5OAVMN.
- segment_016: SEA → DEN; 2027-03-07T11:30:00 → 2027-03-07T15:16:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H46M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH2OAVMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 13. `off_034mJNpmBfWw0MR8bxUO4G`

USD 577.20 total for 1 traveler(s); 1 connection(s); duration 597 minutes.
Details: ok; pre-detail fare: 577.20; expiry: 2026-10-26T00:49:59.307521Z.

- segment_021: ORD → SAN; 2027-03-07T14:54:00 → 2027-03-07T17:19:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT4H25M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH5OAVMR.
- segment_022: SAN → DEN; 2027-03-07T20:29:00 → 2027-03-07T23:51:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H22M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH2OASMR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 14. `off_034mJNpmBfWw0MR8bxUO4J`

USD 633.20 total for 1 traveler(s); 1 connection(s); duration 496 minutes.
Details: ok; pre-detail fare: 633.20; expiry: 2026-10-26T00:50:00.641344Z.

- segment_027: ORD → SEA; 2027-03-07T08:00:00 → 2027-03-07T10:40:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT4H40M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH5OAVMR.
- segment_028: SEA → DEN; 2027-03-07T11:30:00 → 2027-03-07T15:16:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H46M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH2OAVMR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 15. `off_034mJNpmBfWw0MR8bxUO4I`

USD 633.20 total for 1 traveler(s); 1 connection(s); duration 511 minutes.
Details: ok; pre-detail fare: 633.20; expiry: 2026-10-26T00:50:01.873163Z.

- segment_025: ORD → SEA; 2027-03-07T15:09:00 → 2027-03-07T17:51:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT4H42M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH5OAVMR.
- segment_026: SEA → DEN; 2027-03-07T18:50:00 → 2027-03-07T22:40:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H50M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH2OAVMR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 16. `off_034mJNpmBfWw0MR8bxUO4H`

USD 633.20 total for 1 traveler(s); 1 connection(s); duration 616 minutes.
Details: ok; pre-detail fare: 633.20; expiry: 2026-10-26T00:50:02.822278Z.

- segment_023: ORD → SEA; 2027-03-07T06:00:00 → 2027-03-07T08:39:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT4H39M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH5OAVMR.
- segment_024: SEA → DEN; 2027-03-07T11:30:00 → 2027-03-07T15:16:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H46M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH2OAVMR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}


## search-09-detailed: ORD → DEN, 2027-03-07

Travelers: 1. Environment: test. Captured: 2026-10-25T23:50:02.944080+00:00. Candidate hash: `e893a830a22742ddcf4c0573f2dcbb3eb6ea4ce14ae5b2a232a538d20a40c503`.

Traveler: Fly economy. Nonstop only. Only use operating airline(s) American Airlines (AA). I require 1 checked bag(s) included per traveler. Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. Prioritize the lowest total cost; airline preference is only a tie-breaker. Depart no earlier than 04:00; arrive by 06:59 local time on the listed arrival date.

Translated preferences:

```json
{
  "cabin_class": "economy",
  "max_connections": 0,
  "departure_time_from": "04:00",
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": "06:59",
  "required_airline_iata_codes": [
    "AA"
  ],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [],
  "checked_bags_per_traveler": 1,
  "require_included_checked_bags": true,
  "requirements": "Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. Prioritize the lowest total cost; airline preference is only a tie-breaker. The arrival cutoff applies to the local arrival date shown in the itinerary.",
  "summary": "economy; maximum 0 connection(s); 1 checked bag(s) per traveler"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJNnZ25aWa1DooQPtdQ`

USD 78.96 total for 1 traveler(s); 0 connection(s); duration 149 minutes.
Details: ok; pre-detail fare: 78.96; expiry: 2026-10-26T00:19:48.150264Z.

- segment_001: ORD → DEN; 2027-03-07T04:38:00 → 2027-03-07T06:07:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT2H29M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}}

### 2. `off_034mJNnYjxRo6kO6LtYXTs`

USD 79.47 total for 1 traveler(s); 0 connection(s); duration 149 minutes.
Details: ok; pre-detail fare: 79.47; expiry: 2026-10-26T00:19:48.147216Z.

- segment_002: ORD → DEN; 2027-03-07T04:38:00 → 2027-03-07T06:07:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT2H29M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 3. `off_034mJNnYdujZHemCCO3KNs`

USD 80.80 total for 1 traveler(s); 0 connection(s); duration 149 minutes.
Details: ok; pre-detail fare: 80.80; expiry: 2026-10-26T00:19:48.146319Z.

- segment_003: ORD → DEN; 2027-03-07T04:38:00 → 2027-03-07T06:07:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT2H29M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: 
- service_002: USD 20.00; passengers passenger_001; segments segment_003; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 4. `off_034mJNnYq0A2vq00VPBAtk`

USD 81.22 total for 1 traveler(s); 0 connection(s); duration 149 minutes.
Details: ok; pre-detail fare: 81.22; expiry: 2026-10-26T00:19:48.148207Z.

- segment_004: ORD → DEN; 2027-03-07T04:38:00 → 2027-03-07T06:07:00; marketing IB (Iberia), operating IB (Iberia); segment duration PT2H29M.
  - passenger_001: cabin economy (Economy); checked bags 1; fare basis Y20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "10.00", "penalty_currency": "USD"}}

### 5. `off_034mJNpmBfWw0MR8bxUO48`

USD 337.20 total for 1 traveler(s); 1 connection(s); duration 597 minutes.
Details: ok; pre-detail fare: 337.20; expiry: 2026-10-26T00:49:51.403171Z.

- segment_005: ORD → SAN; 2027-03-07T14:54:00 → 2027-03-07T17:19:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT4H25M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH5OAVBN.
- segment_006: SAN → DEN; 2027-03-07T20:29:00 → 2027-03-07T23:51:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H22M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH2OASBN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 6. `off_034mJNpmBfWw0MR8bxUO4B`

USD 378.20 total for 1 traveler(s); 1 connection(s); duration 496 minutes.
Details: ok; pre-detail fare: 378.20; expiry: 2026-10-26T00:49:52.360609Z.

- segment_011: ORD → SEA; 2027-03-07T08:00:00 → 2027-03-07T10:40:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT4H40M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH5OAVBN.
- segment_012: SEA → DEN; 2027-03-07T11:30:00 → 2027-03-07T15:16:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H46M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH2OAVBN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 7. `off_034mJNpmBfWw0MR8bxUO4A`

USD 378.20 total for 1 traveler(s); 1 connection(s); duration 511 minutes.
Details: ok; pre-detail fare: 378.20; expiry: 2026-10-26T00:49:53.313076Z.

- segment_009: ORD → SEA; 2027-03-07T15:09:00 → 2027-03-07T17:51:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT4H42M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH5OAVBN.
- segment_010: SEA → DEN; 2027-03-07T18:50:00 → 2027-03-07T22:40:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H50M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH2OAVBN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 8. `off_034mJNpmBfWw0MR8bxUO49`

USD 378.20 total for 1 traveler(s); 1 connection(s); duration 616 minutes.
Details: ok; pre-detail fare: 378.20; expiry: 2026-10-26T00:49:54.154197Z.

- segment_007: ORD → SEA; 2027-03-07T06:00:00 → 2027-03-07T08:39:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT4H39M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH5OAVBN.
- segment_008: SEA → DEN; 2027-03-07T11:30:00 → 2027-03-07T15:16:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H46M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH2OAVBN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 9. `off_034mJNpmBfWw0MR8bxUO4C`

USD 422.20 total for 1 traveler(s); 1 connection(s); duration 597 minutes.
Details: ok; pre-detail fare: 422.20; expiry: 2026-10-26T00:49:55.060178Z.

- segment_013: ORD → SAN; 2027-03-07T14:54:00 → 2027-03-07T17:19:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT4H25M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH5OAVMN.
- segment_014: SAN → DEN; 2027-03-07T20:29:00 → 2027-03-07T23:51:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H22M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH2OASMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 10. `off_034mJNpmBfWw0MR8bxUO4F`

USD 473.21 total for 1 traveler(s); 1 connection(s); duration 496 minutes.
Details: ok; pre-detail fare: 473.21; expiry: 2026-10-26T00:49:56.436940Z.

- segment_019: ORD → SEA; 2027-03-07T08:00:00 → 2027-03-07T10:40:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT4H40M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH5OAVMN.
- segment_020: SEA → DEN; 2027-03-07T11:30:00 → 2027-03-07T15:16:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H46M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH2OAVMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 11. `off_034mJNpmBfWw0MR8bxUO4E`

USD 473.21 total for 1 traveler(s); 1 connection(s); duration 511 minutes.
Details: ok; pre-detail fare: 473.21; expiry: 2026-10-26T00:49:57.300445Z.

- segment_017: ORD → SEA; 2027-03-07T15:09:00 → 2027-03-07T17:51:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT4H42M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH5OAVMN.
- segment_018: SEA → DEN; 2027-03-07T18:50:00 → 2027-03-07T22:40:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H50M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH2OAVMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 12. `off_034mJNpmBfWw0MR8bxUO4D`

USD 473.21 total for 1 traveler(s); 1 connection(s); duration 616 minutes.
Details: ok; pre-detail fare: 473.21; expiry: 2026-10-26T00:49:58.161745Z.

- segment_015: ORD → SEA; 2027-03-07T06:00:00 → 2027-03-07T08:39:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT4H39M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH5OAVMN.
- segment_016: SEA → DEN; 2027-03-07T11:30:00 → 2027-03-07T15:16:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H46M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH2OAVMN.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 13. `off_034mJNpmBfWw0MR8bxUO4G`

USD 577.20 total for 1 traveler(s); 1 connection(s); duration 597 minutes.
Details: ok; pre-detail fare: 577.20; expiry: 2026-10-26T00:49:59.307521Z.

- segment_021: ORD → SAN; 2027-03-07T14:54:00 → 2027-03-07T17:19:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT4H25M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH5OAVMR.
- segment_022: SAN → DEN; 2027-03-07T20:29:00 → 2027-03-07T23:51:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H22M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH2OASMR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 14. `off_034mJNpmBfWw0MR8bxUO4J`

USD 633.20 total for 1 traveler(s); 1 connection(s); duration 496 minutes.
Details: ok; pre-detail fare: 633.20; expiry: 2026-10-26T00:50:00.641344Z.

- segment_027: ORD → SEA; 2027-03-07T08:00:00 → 2027-03-07T10:40:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT4H40M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH5OAVMR.
- segment_028: SEA → DEN; 2027-03-07T11:30:00 → 2027-03-07T15:16:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H46M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH2OAVMR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 15. `off_034mJNpmBfWw0MR8bxUO4I`

USD 633.20 total for 1 traveler(s); 1 connection(s); duration 511 minutes.
Details: ok; pre-detail fare: 633.20; expiry: 2026-10-26T00:50:01.873163Z.

- segment_025: ORD → SEA; 2027-03-07T15:09:00 → 2027-03-07T17:51:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT4H42M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH5OAVMR.
- segment_026: SEA → DEN; 2027-03-07T18:50:00 → 2027-03-07T22:40:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H50M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH2OAVMR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 16. `off_034mJNpmBfWw0MR8bxUO4H`

USD 633.20 total for 1 traveler(s); 1 connection(s); duration 616 minutes.
Details: ok; pre-detail fare: 633.20; expiry: 2026-10-26T00:50:02.822278Z.

- segment_023: ORD → SEA; 2027-03-07T06:00:00 → 2027-03-07T08:39:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT4H39M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis QH5OAVMR.
- segment_024: SEA → DEN; 2027-03-07T11:30:00 → 2027-03-07T15:16:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT2H46M.
  - passenger_001: cabin economy (Economy); checked bags 0; fare basis SH2OAVMR.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}


## search-10-sparse: LHR → JFK, 2027-03-21

Travelers: 2. Environment: test. Captured: 2026-10-25T23:50:28.886377+00:00. Candidate hash: `e2b55c9ea4430cc9058d9fc72e8260b1ec21a338c3f6824a961f5115fe82e4a3`.

Traveler: Fly premium economy. Prefer a daytime flight, with price as the tie-breaker.

Translated preferences:

```json
{
  "cabin_class": "premium_economy",
  "max_connections": null,
  "departure_time_from": null,
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": null,
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [],
  "checked_bags_per_traveler": 0,
  "require_included_checked_bags": false,
  "requirements": "Prefer a daytime flight, with price as the tie-breaker.",
  "summary": "premium economy; see normalized requirements"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJOB4eX3kSMDkERvE6i`

USD 639.76 total for 2 traveler(s); 0 connection(s); duration 478 minutes.
Details: ok; pre-detail fare: 639.76; expiry: 2026-10-26T00:20:03.103679Z.

- segment_001: LHR → JFK; 2027-03-21T15:29:00 → 2027-03-21T19:27:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT7H58M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_001; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_002: USD 20.00; passengers passenger_002; segments segment_001; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 2. `off_034mJOB4eX3kSMDkERuOxc`

USD 651.90 total for 2 traveler(s); 0 connection(s); duration 478 minutes.
Details: ok; pre-detail fare: 651.90; expiry: 2026-10-26T00:20:03.103700Z.

- segment_002: LHR → JFK; 2027-03-21T15:29:00 → 2027-03-21T19:27:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT7H58M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.

Paid checked-bag services: 
- service_003: USD 20.00; passengers passenger_001; segments segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_004: USD 20.00; passengers passenger_002; segments segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 3. `off_034mJOB58kcwZoHGzzd6h6`

USD 667.24 total for 2 traveler(s); 0 connection(s); duration 478 minutes.
Details: ok; pre-detail fare: 667.24; expiry: 2026-10-26T00:20:03.108221Z.

- segment_003: LHR → JFK; 2027-03-21T15:29:00 → 2027-03-21T19:27:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT7H58M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "110.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 4. `off_034mJOB4qcUE6XRYXSpsH2`

USD 682.88 total for 2 traveler(s); 0 connection(s); duration 478 minutes.
Details: ok; pre-detail fare: 682.88; expiry: 2026-10-26T00:20:03.104811Z.

- segment_004: LHR → JFK; 2027-03-21T15:29:00 → 2027-03-21T19:27:00; marketing IB (Iberia), operating IB (Iberia); segment duration PT7H58M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "120.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 5. `off_034mJOCMgSs2zfAK9YFnVo`

USD 3249.36 total for 2 traveler(s); 1 connection(s); duration 715 minutes.
Details: ok; pre-detail fare: 3249.36; expiry: 2026-10-26T00:20:06.000000Z.

- segment_005: LHR → MUC; 2027-03-21T08:45:00 → 2027-03-21T11:35:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H50M.
  - passenger_002: cabin economy (ECONOMY); checked bags 1; fare basis NKOVKYBO.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis NKOVKYBO.
- segment_006: MUC → JFK; 2027-03-21T12:45:00 → 2027-03-21T16:40:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H55M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis NKOVKYBO.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis NKOVKYBO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "800", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 6. `off_034mJOCMgSs2zfAK9YFnVp`

USD 3249.36 total for 2 traveler(s); 1 connection(s); duration 780 minutes.
Details: ok; pre-detail fare: 3249.36; expiry: 2026-10-26T00:20:07.000000Z.

- segment_007: LHR → MUC; 2027-03-21T07:40:00 → 2027-03-21T10:30:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H50M.
  - passenger_002: cabin economy (ECONOMY); checked bags 1; fare basis NKOVKYBO.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis NKOVKYBO.
- segment_008: MUC → JFK; 2027-03-21T12:45:00 → 2027-03-21T16:40:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H55M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis NKOVKYBO.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis NKOVKYBO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "800", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 7. `off_034mJOCMgSs2zfAK9YFnVq`

USD 3254.17 total for 2 traveler(s); 1 connection(s); duration 690 minutes.
Details: ok; pre-detail fare: 3254.17; expiry: 2026-10-26T00:20:08.000000Z.

- segment_009: LHR → BRU; 2027-03-21T06:50:00 → 2027-03-21T08:50:00; marketing SN (Brussels Airlines), operating SN (Brussels Airlines); segment duration PT1H.
  - passenger_002: cabin economy (ECONOMY); checked bags 1; fare basis NKOVKYBO.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis NKOVKYBO.
- segment_010: BRU → JFK; 2027-03-21T10:35:00 → 2027-03-21T14:20:00; marketing SN (Brussels Airlines), operating SN (Brussels Airlines); segment duration PT8H45M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis NKOVKYBO.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis NKOVKYBO.

Paid checked-bag services: 
- service_005: USD 179.19; passengers passenger_001; segments segment_009, segment_010; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_006: USD 179.19; passengers passenger_002; segments segment_009, segment_010; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "800", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 8. `off_034mJOCMgSs2zfAK9YFnVs`

USD 3490.06 total for 2 traveler(s); 1 connection(s); duration 715 minutes.
Details: ok; pre-detail fare: 3490.06; expiry: 2026-10-26T00:20:10.000000Z.

- segment_013: LHR → MUC; 2027-03-21T08:45:00 → 2027-03-21T11:35:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H50M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis NKOVKENC.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis NKOVKENC.
- segment_014: MUC → JFK; 2027-03-21T12:45:00 → 2027-03-21T16:40:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H55M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NKOVKENC.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NKOVKENC.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "500", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 9. `off_034mJOCMgSs2zfAK9YFnVu`

USD 3494.88 total for 2 traveler(s); 1 connection(s); duration 690 minutes.
Details: ok; pre-detail fare: 3494.88; expiry: 2026-10-26T00:20:11.000000Z.

- segment_017: LHR → BRU; 2027-03-21T06:50:00 → 2027-03-21T08:50:00; marketing SN (Brussels Airlines), operating SN (Brussels Airlines); segment duration PT1H.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis NKOVKENC.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis NKOVKENC.
- segment_018: BRU → JFK; 2027-03-21T10:35:00 → 2027-03-21T14:20:00; marketing SN (Brussels Airlines), operating SN (Brussels Airlines); segment duration PT8H45M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NKOVKENC.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NKOVKENC.

Paid checked-bag services: 
- service_007: USD 179.19; passengers passenger_001; segments segment_017, segment_018; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_008: USD 179.19; passengers passenger_002; segments segment_017, segment_018; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "500", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 10. `off_034mJOCMgSs2zfAK9YFnVw`

USD 3730.77 total for 2 traveler(s); 1 connection(s); duration 715 minutes.
Details: ok; pre-detail fare: 3730.77; expiry: 2026-10-26T00:20:12.000000Z.

- segment_021: LHR → MUC; 2027-03-21T08:45:00 → 2027-03-21T11:35:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H50M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis NKOVKERC.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis NKOVKERC.
- segment_022: MUC → JFK; 2027-03-21T12:45:00 → 2027-03-21T16:40:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H55M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NKOVKERC.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NKOVKERC.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "400", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "500", "penalty_currency": "GBP"}}

### 11. `off_034mJOCMgSs2zfAK9YFnVz`

USD 3825.71 total for 2 traveler(s); 1 connection(s); duration 665 minutes.
Details: ok; pre-detail fare: 3825.71; expiry: 2026-10-26T00:20:14.000000Z.

- segment_027: LHR → FRA; 2027-03-21T07:30:00 → 2027-03-21T10:05:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_002: cabin economy (ECONOMY); checked bags 1; fare basis EKOVKYBO.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis EKOVKYBO.
- segment_028: FRA → JFK; 2027-03-21T11:00:00 → 2027-03-21T14:35:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H35M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis EKOVKYBO.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis EKOVKYBO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "800", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 12. `off_034mJOCMgSs2zfAK9YFnW0`

USD 3825.71 total for 2 traveler(s); 1 connection(s); duration 725 minutes.
Details: ok; pre-detail fare: 3825.71; expiry: 2026-10-26T00:20:15.000000Z.

- segment_029: LHR → FRA; 2027-03-21T06:30:00 → 2027-03-21T09:05:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H35M.
  - passenger_002: cabin economy (ECONOMY); checked bags 1; fare basis EKOVKYBO.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis EKOVKYBO.
- segment_030: FRA → JFK; 2027-03-21T11:00:00 → 2027-03-21T14:35:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H35M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis EKOVKYBO.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis EKOVKYBO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "800", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 13. `off_034mJOCMgSs2zfAK9YFnW1`

USD 3843.09 total for 2 traveler(s); 1 connection(s); duration 715 minutes.
Details: ok; pre-detail fare: 3843.09; expiry: 2026-10-26T00:20:17.000000Z.

- segment_031: LHR → MUC; 2027-03-21T08:45:00 → 2027-03-21T11:35:00; marketing VL (City Airlines), operating VL (City Airlines); segment duration PT1H50M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis NKOVKHRF.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis NKOVKHRF.
- segment_032: MUC → JFK; 2027-03-21T12:45:00 → 2027-03-21T16:40:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H55M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NKOVKHRF.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NKOVKHRF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "500", "penalty_currency": "GBP"}}

### 14. `off_034mJOCMgSs2zfAK9YFnW4`

USD 3847.91 total for 2 traveler(s); 1 connection(s); duration 690 minutes.
Details: ok; pre-detail fare: 3847.91; expiry: 2026-10-26T00:20:18.000000Z.

- segment_037: LHR → BRU; 2027-03-21T06:50:00 → 2027-03-21T08:50:00; marketing SN (Brussels Airlines), operating SN (Brussels Airlines); segment duration PT1H.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis NKOVKHRF.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis NKOVKHRF.
- segment_038: BRU → JFK; 2027-03-21T10:35:00 → 2027-03-21T14:20:00; marketing SN (Brussels Airlines), operating SN (Brussels Airlines); segment duration PT8H45M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NKOVKHRF.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NKOVKHRF.

Paid checked-bag services: 
- service_009: USD 179.19; passengers passenger_001; segments segment_037, segment_038; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_010: USD 179.19; passengers passenger_002; segments segment_037, segment_038; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "500", "penalty_currency": "GBP"}}

### 15. `off_034mJOCMgSs2zfAK9YFnW7`

USD 3992.86 total for 2 traveler(s); 1 connection(s); duration 780 minutes.
Details: ok; pre-detail fare: 3992.86; expiry: 2026-10-26T00:20:19.000000Z.

- segment_043: LHR → MUC; 2027-03-21T07:40:00 → 2027-03-21T10:30:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H50M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis NKOVKWFF.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis NKOVKWFF.
- segment_044: MUC → JFK; 2027-03-21T12:45:00 → 2027-03-21T16:40:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H55M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NKOVKWFF.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NKOVKWFF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}}

### 16. `off_034mJOCMgSs2zfAK9YFnW9`

USD 4066.41 total for 2 traveler(s); 1 connection(s); duration 665 minutes.
Details: ok; pre-detail fare: 4066.41; expiry: 2026-10-26T00:20:21.000000Z.

- segment_047: LHR → FRA; 2027-03-21T07:30:00 → 2027-03-21T10:05:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis EKOVKENC.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis EKOVKENC.
- segment_048: FRA → JFK; 2027-03-21T11:00:00 → 2027-03-21T14:35:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H35M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EKOVKENC.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EKOVKENC.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "500", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 17. `off_034mJOCMgSs2zfAK9YFnWC`

USD 4307.12 total for 2 traveler(s); 1 connection(s); duration 665 minutes.
Details: ok; pre-detail fare: 4307.12; expiry: 2026-10-26T00:20:23.000000Z.

- segment_053: LHR → FRA; 2027-03-21T07:30:00 → 2027-03-21T10:05:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis EKOVKERC.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis EKOVKERC.
- segment_054: FRA → JFK; 2027-03-21T11:00:00 → 2027-03-21T14:35:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H35M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EKOVKERC.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EKOVKERC.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "400", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "500", "penalty_currency": "GBP"}}

### 18. `off_034mJOCMgSs2zfAK9YFnWF`

USD 4419.44 total for 2 traveler(s); 1 connection(s); duration 665 minutes.
Details: ok; pre-detail fare: 4419.44; expiry: 2026-10-26T00:20:24.000000Z.

- segment_059: LHR → FRA; 2027-03-21T07:30:00 → 2027-03-21T10:05:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis EKOVKHRF.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis EKOVKHRF.
- segment_060: FRA → JFK; 2027-03-21T11:00:00 → 2027-03-21T14:35:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H35M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EKOVKHRF.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EKOVKHRF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "500", "penalty_currency": "GBP"}}

### 19. `off_034mJOCMgSs2zfAK9YFnWH`

USD 4419.44 total for 2 traveler(s); 1 connection(s); duration 725 minutes.
Details: ok; pre-detail fare: 4419.44; expiry: 2026-10-26T00:20:26.000000Z.

- segment_063: LHR → FRA; 2027-03-21T06:30:00 → 2027-03-21T09:05:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H35M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis EKOVKHRF.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis EKOVKHRF.
- segment_064: FRA → JFK; 2027-03-21T11:00:00 → 2027-03-21T14:35:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H35M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EKOVKHRF.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EKOVKHRF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "500", "penalty_currency": "GBP"}}

### 20. `off_034mJOCMgSs2zfAK9YFnWK`

USD 4569.21 total for 2 traveler(s); 1 connection(s); duration 725 minutes.
Details: ok; pre-detail fare: 4569.21; expiry: 2026-10-26T00:20:27.000000Z.

- segment_069: LHR → FRA; 2027-03-21T06:30:00 → 2027-03-21T09:05:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H35M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis EKOVKWFF.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis EKOVKWFF.
- segment_070: FRA → JFK; 2027-03-21T11:00:00 → 2027-03-21T14:35:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H35M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EKOVKWFF.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EKOVKWFF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}}


## search-10-detailed: LHR → JFK, 2027-03-21

Travelers: 2. Environment: test. Captured: 2026-10-25T23:50:28.886377+00:00. Candidate hash: `e2b55c9ea4430cc9058d9fc72e8260b1ec21a338c3f6824a961f5115fe82e4a3`.

Traveler: Fly premium economy. Up to 2 connection(s) are acceptable. Prefer operating airline(s) Duffel Airways (ZZ). I will not check any bags. Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. I would pay up to USD 75 more per traveler to shorten the trip by at least two hours; otherwise prioritize cost. Exclude operating airline AA. Depart no earlier than 15:00; arrive by 19:59 local time on the listed arrival date.

Translated preferences:

```json
{
  "cabin_class": "premium_economy",
  "max_connections": 2,
  "departure_time_from": "15:00",
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": "19:59",
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [
    "AA"
  ],
  "preferred_airline_iata_codes": [
    "ZZ"
  ],
  "checked_bags_per_traveler": 0,
  "require_included_checked_bags": false,
  "requirements": "Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. I would pay up to USD 75 more per traveler to shorten the trip by at least two hours; otherwise prioritize cost. The arrival cutoff applies to the local arrival date shown in the itinerary.",
  "summary": "premium economy; maximum 2 connection(s); 0 checked bag(s) per traveler"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJOB4eX3kSMDkERvE6i`

USD 639.76 total for 2 traveler(s); 0 connection(s); duration 478 minutes.
Details: ok; pre-detail fare: 639.76; expiry: 2026-10-26T00:20:03.103679Z.

- segment_001: LHR → JFK; 2027-03-21T15:29:00 → 2027-03-21T19:27:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT7H58M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_001; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_002: USD 20.00; passengers passenger_002; segments segment_001; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 2. `off_034mJOB4eX3kSMDkERuOxc`

USD 651.90 total for 2 traveler(s); 0 connection(s); duration 478 minutes.
Details: ok; pre-detail fare: 651.90; expiry: 2026-10-26T00:20:03.103700Z.

- segment_002: LHR → JFK; 2027-03-21T15:29:00 → 2027-03-21T19:27:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT7H58M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.

Paid checked-bag services: 
- service_003: USD 20.00; passengers passenger_001; segments segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_004: USD 20.00; passengers passenger_002; segments segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 3. `off_034mJOB58kcwZoHGzzd6h6`

USD 667.24 total for 2 traveler(s); 0 connection(s); duration 478 minutes.
Details: ok; pre-detail fare: 667.24; expiry: 2026-10-26T00:20:03.108221Z.

- segment_003: LHR → JFK; 2027-03-21T15:29:00 → 2027-03-21T19:27:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT7H58M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "110.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 4. `off_034mJOB4qcUE6XRYXSpsH2`

USD 682.88 total for 2 traveler(s); 0 connection(s); duration 478 minutes.
Details: ok; pre-detail fare: 682.88; expiry: 2026-10-26T00:20:03.104811Z.

- segment_004: LHR → JFK; 2027-03-21T15:29:00 → 2027-03-21T19:27:00; marketing IB (Iberia), operating IB (Iberia); segment duration PT7H58M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "120.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 5. `off_034mJOCMgSs2zfAK9YFnVo`

USD 3249.36 total for 2 traveler(s); 1 connection(s); duration 715 minutes.
Details: ok; pre-detail fare: 3249.36; expiry: 2026-10-26T00:20:06.000000Z.

- segment_005: LHR → MUC; 2027-03-21T08:45:00 → 2027-03-21T11:35:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H50M.
  - passenger_002: cabin economy (ECONOMY); checked bags 1; fare basis NKOVKYBO.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis NKOVKYBO.
- segment_006: MUC → JFK; 2027-03-21T12:45:00 → 2027-03-21T16:40:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H55M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis NKOVKYBO.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis NKOVKYBO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "800", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 6. `off_034mJOCMgSs2zfAK9YFnVp`

USD 3249.36 total for 2 traveler(s); 1 connection(s); duration 780 minutes.
Details: ok; pre-detail fare: 3249.36; expiry: 2026-10-26T00:20:07.000000Z.

- segment_007: LHR → MUC; 2027-03-21T07:40:00 → 2027-03-21T10:30:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H50M.
  - passenger_002: cabin economy (ECONOMY); checked bags 1; fare basis NKOVKYBO.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis NKOVKYBO.
- segment_008: MUC → JFK; 2027-03-21T12:45:00 → 2027-03-21T16:40:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H55M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis NKOVKYBO.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis NKOVKYBO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "800", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 7. `off_034mJOCMgSs2zfAK9YFnVq`

USD 3254.17 total for 2 traveler(s); 1 connection(s); duration 690 minutes.
Details: ok; pre-detail fare: 3254.17; expiry: 2026-10-26T00:20:08.000000Z.

- segment_009: LHR → BRU; 2027-03-21T06:50:00 → 2027-03-21T08:50:00; marketing SN (Brussels Airlines), operating SN (Brussels Airlines); segment duration PT1H.
  - passenger_002: cabin economy (ECONOMY); checked bags 1; fare basis NKOVKYBO.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis NKOVKYBO.
- segment_010: BRU → JFK; 2027-03-21T10:35:00 → 2027-03-21T14:20:00; marketing SN (Brussels Airlines), operating SN (Brussels Airlines); segment duration PT8H45M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis NKOVKYBO.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis NKOVKYBO.

Paid checked-bag services: 
- service_005: USD 179.19; passengers passenger_001; segments segment_009, segment_010; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_006: USD 179.19; passengers passenger_002; segments segment_009, segment_010; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "800", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 8. `off_034mJOCMgSs2zfAK9YFnVs`

USD 3490.06 total for 2 traveler(s); 1 connection(s); duration 715 minutes.
Details: ok; pre-detail fare: 3490.06; expiry: 2026-10-26T00:20:10.000000Z.

- segment_013: LHR → MUC; 2027-03-21T08:45:00 → 2027-03-21T11:35:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H50M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis NKOVKENC.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis NKOVKENC.
- segment_014: MUC → JFK; 2027-03-21T12:45:00 → 2027-03-21T16:40:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H55M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NKOVKENC.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NKOVKENC.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "500", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 9. `off_034mJOCMgSs2zfAK9YFnVu`

USD 3494.88 total for 2 traveler(s); 1 connection(s); duration 690 minutes.
Details: ok; pre-detail fare: 3494.88; expiry: 2026-10-26T00:20:11.000000Z.

- segment_017: LHR → BRU; 2027-03-21T06:50:00 → 2027-03-21T08:50:00; marketing SN (Brussels Airlines), operating SN (Brussels Airlines); segment duration PT1H.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis NKOVKENC.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis NKOVKENC.
- segment_018: BRU → JFK; 2027-03-21T10:35:00 → 2027-03-21T14:20:00; marketing SN (Brussels Airlines), operating SN (Brussels Airlines); segment duration PT8H45M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NKOVKENC.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NKOVKENC.

Paid checked-bag services: 
- service_007: USD 179.19; passengers passenger_001; segments segment_017, segment_018; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_008: USD 179.19; passengers passenger_002; segments segment_017, segment_018; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "500", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 10. `off_034mJOCMgSs2zfAK9YFnVw`

USD 3730.77 total for 2 traveler(s); 1 connection(s); duration 715 minutes.
Details: ok; pre-detail fare: 3730.77; expiry: 2026-10-26T00:20:12.000000Z.

- segment_021: LHR → MUC; 2027-03-21T08:45:00 → 2027-03-21T11:35:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H50M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis NKOVKERC.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis NKOVKERC.
- segment_022: MUC → JFK; 2027-03-21T12:45:00 → 2027-03-21T16:40:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H55M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NKOVKERC.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NKOVKERC.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "400", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "500", "penalty_currency": "GBP"}}

### 11. `off_034mJOCMgSs2zfAK9YFnVz`

USD 3825.71 total for 2 traveler(s); 1 connection(s); duration 665 minutes.
Details: ok; pre-detail fare: 3825.71; expiry: 2026-10-26T00:20:14.000000Z.

- segment_027: LHR → FRA; 2027-03-21T07:30:00 → 2027-03-21T10:05:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_002: cabin economy (ECONOMY); checked bags 1; fare basis EKOVKYBO.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis EKOVKYBO.
- segment_028: FRA → JFK; 2027-03-21T11:00:00 → 2027-03-21T14:35:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H35M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis EKOVKYBO.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis EKOVKYBO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "800", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 12. `off_034mJOCMgSs2zfAK9YFnW0`

USD 3825.71 total for 2 traveler(s); 1 connection(s); duration 725 minutes.
Details: ok; pre-detail fare: 3825.71; expiry: 2026-10-26T00:20:15.000000Z.

- segment_029: LHR → FRA; 2027-03-21T06:30:00 → 2027-03-21T09:05:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H35M.
  - passenger_002: cabin economy (ECONOMY); checked bags 1; fare basis EKOVKYBO.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis EKOVKYBO.
- segment_030: FRA → JFK; 2027-03-21T11:00:00 → 2027-03-21T14:35:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H35M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis EKOVKYBO.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis EKOVKYBO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "800", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 13. `off_034mJOCMgSs2zfAK9YFnW1`

USD 3843.09 total for 2 traveler(s); 1 connection(s); duration 715 minutes.
Details: ok; pre-detail fare: 3843.09; expiry: 2026-10-26T00:20:17.000000Z.

- segment_031: LHR → MUC; 2027-03-21T08:45:00 → 2027-03-21T11:35:00; marketing VL (City Airlines), operating VL (City Airlines); segment duration PT1H50M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis NKOVKHRF.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis NKOVKHRF.
- segment_032: MUC → JFK; 2027-03-21T12:45:00 → 2027-03-21T16:40:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H55M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NKOVKHRF.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NKOVKHRF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "500", "penalty_currency": "GBP"}}

### 14. `off_034mJOCMgSs2zfAK9YFnW4`

USD 3847.91 total for 2 traveler(s); 1 connection(s); duration 690 minutes.
Details: ok; pre-detail fare: 3847.91; expiry: 2026-10-26T00:20:18.000000Z.

- segment_037: LHR → BRU; 2027-03-21T06:50:00 → 2027-03-21T08:50:00; marketing SN (Brussels Airlines), operating SN (Brussels Airlines); segment duration PT1H.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis NKOVKHRF.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis NKOVKHRF.
- segment_038: BRU → JFK; 2027-03-21T10:35:00 → 2027-03-21T14:20:00; marketing SN (Brussels Airlines), operating SN (Brussels Airlines); segment duration PT8H45M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NKOVKHRF.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NKOVKHRF.

Paid checked-bag services: 
- service_009: USD 179.19; passengers passenger_001; segments segment_037, segment_038; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_010: USD 179.19; passengers passenger_002; segments segment_037, segment_038; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "500", "penalty_currency": "GBP"}}

### 15. `off_034mJOCMgSs2zfAK9YFnW7`

USD 3992.86 total for 2 traveler(s); 1 connection(s); duration 780 minutes.
Details: ok; pre-detail fare: 3992.86; expiry: 2026-10-26T00:20:19.000000Z.

- segment_043: LHR → MUC; 2027-03-21T07:40:00 → 2027-03-21T10:30:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H50M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis NKOVKWFF.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis NKOVKWFF.
- segment_044: MUC → JFK; 2027-03-21T12:45:00 → 2027-03-21T16:40:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H55M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NKOVKWFF.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NKOVKWFF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}}

### 16. `off_034mJOCMgSs2zfAK9YFnW9`

USD 4066.41 total for 2 traveler(s); 1 connection(s); duration 665 minutes.
Details: ok; pre-detail fare: 4066.41; expiry: 2026-10-26T00:20:21.000000Z.

- segment_047: LHR → FRA; 2027-03-21T07:30:00 → 2027-03-21T10:05:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis EKOVKENC.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis EKOVKENC.
- segment_048: FRA → JFK; 2027-03-21T11:00:00 → 2027-03-21T14:35:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H35M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EKOVKENC.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EKOVKENC.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "500", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 17. `off_034mJOCMgSs2zfAK9YFnWC`

USD 4307.12 total for 2 traveler(s); 1 connection(s); duration 665 minutes.
Details: ok; pre-detail fare: 4307.12; expiry: 2026-10-26T00:20:23.000000Z.

- segment_053: LHR → FRA; 2027-03-21T07:30:00 → 2027-03-21T10:05:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis EKOVKERC.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis EKOVKERC.
- segment_054: FRA → JFK; 2027-03-21T11:00:00 → 2027-03-21T14:35:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H35M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EKOVKERC.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EKOVKERC.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "400", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "500", "penalty_currency": "GBP"}}

### 18. `off_034mJOCMgSs2zfAK9YFnWF`

USD 4419.44 total for 2 traveler(s); 1 connection(s); duration 665 minutes.
Details: ok; pre-detail fare: 4419.44; expiry: 2026-10-26T00:20:24.000000Z.

- segment_059: LHR → FRA; 2027-03-21T07:30:00 → 2027-03-21T10:05:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis EKOVKHRF.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis EKOVKHRF.
- segment_060: FRA → JFK; 2027-03-21T11:00:00 → 2027-03-21T14:35:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H35M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EKOVKHRF.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EKOVKHRF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "500", "penalty_currency": "GBP"}}

### 19. `off_034mJOCMgSs2zfAK9YFnWH`

USD 4419.44 total for 2 traveler(s); 1 connection(s); duration 725 minutes.
Details: ok; pre-detail fare: 4419.44; expiry: 2026-10-26T00:20:26.000000Z.

- segment_063: LHR → FRA; 2027-03-21T06:30:00 → 2027-03-21T09:05:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H35M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis EKOVKHRF.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis EKOVKHRF.
- segment_064: FRA → JFK; 2027-03-21T11:00:00 → 2027-03-21T14:35:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H35M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EKOVKHRF.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EKOVKHRF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "500", "penalty_currency": "GBP"}}

### 20. `off_034mJOCMgSs2zfAK9YFnWK`

USD 4569.21 total for 2 traveler(s); 1 connection(s); duration 725 minutes.
Details: ok; pre-detail fare: 4569.21; expiry: 2026-10-26T00:20:27.000000Z.

- segment_069: LHR → FRA; 2027-03-21T06:30:00 → 2027-03-21T09:05:00; marketing LH (Lufthansa), operating VL (City Airlines); segment duration PT1H35M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis EKOVKWFF.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis EKOVKWFF.
- segment_070: FRA → JFK; 2027-03-21T11:00:00 → 2027-03-21T14:35:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT8H35M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EKOVKWFF.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EKOVKWFF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}}


## search-11-moderate: SFO → NRT, 2027-04-04

Travelers: 2. Environment: test. Captured: 2026-10-25T23:50:57.255527+00:00. Candidate hash: `33b02c800c3809c083e5528b36952d1eac327566480e38bf5704f82174490172`.

Traveler: Fly premium economy. Nonstop only. Prefer operating airline(s) ANA (NH). I need 1 checked bag(s) per traveler. Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. Prioritize the lowest total cost; airline preference is only a tie-breaker.

Translated preferences:

```json
{
  "cabin_class": "premium_economy",
  "max_connections": 0,
  "departure_time_from": null,
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": null,
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [
    "NH"
  ],
  "checked_bags_per_traveler": 1,
  "require_included_checked_bags": false,
  "requirements": "Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. Prioritize the lowest total cost; airline preference is only a tie-breaker.",
  "summary": "premium economy; maximum 0 connection(s); 1 checked bag(s) per traveler"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJOpsGqkrXT4BVMyj3o`

USD 938.86 total for 2 traveler(s); 0 connection(s); duration 693 minutes.
Details: ok; pre-detail fare: 938.86; expiry: 2026-10-26T00:20:29.052911Z.

- segment_001: SFO → NRT; 2027-04-04T02:19:00 → 2027-04-05T05:52:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT11H33M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_001; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_002: USD 20.00; passengers passenger_002; segments segment_001; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "160.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "160.00", "penalty_currency": "USD"}}

### 2. `off_034mJOpsSwBLBeHzoOFvEm`

USD 940.96 total for 2 traveler(s); 0 connection(s); duration 693 minutes.
Details: ok; pre-detail fare: 940.96; expiry: 2026-10-26T00:20:29.055740Z.

- segment_002: SFO → NRT; 2027-04-04T02:19:00 → 2027-04-05T05:52:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT11H33M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "160.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 3. `off_034mJOpsGqkrXT4BVN5bHc`

USD 974.84 total for 2 traveler(s); 0 connection(s); duration 693 minutes.
Details: ok; pre-detail fare: 974.84; expiry: 2026-10-26T00:20:29.053606Z.

- segment_003: SFO → NRT; 2027-04-04T02:19:00 → 2027-04-05T05:52:00; marketing IB (Iberia), operating IB (Iberia); segment duration PT11H33M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 4. `off_034mJOpsGqkrXT4BVMzYCu`

USD 1007.88 total for 2 traveler(s); 0 connection(s); duration 693 minutes.
Details: ok; pre-detail fare: 1007.88; expiry: 2026-10-26T00:20:29.053107Z.

- segment_004: SFO → NRT; 2027-04-04T02:19:00 → 2027-04-05T05:52:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT11H33M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.

Paid checked-bag services: 
- service_003: USD 20.00; passengers passenger_001; segments segment_004; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_004: USD 20.00; passengers passenger_002; segments segment_004; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "170.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "170.00", "penalty_currency": "USD"}}

### 5. `off_034mJOuhjIjMzVEUfpRaFM`

USD 2052.80 total for 2 traveler(s); 1 connection(s); duration 1580 minutes.
Details: ok; pre-detail fare: 2052.80; expiry: 2026-10-26T00:50:34.190109Z.

- segment_005: SFO → ICN; 2027-04-04T17:00:00 → 2027-04-05T21:40:00; marketing YP (Air Premia), operating YP (Air Premia); segment duration PT12H40M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLCNT1.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLCNT1.
- segment_006: ICN → NRT; 2027-04-06T08:50:00 → 2027-04-06T11:20:00; marketing YP (Air Premia), operating YP (Air Premia); segment duration PT2H30M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLCNT1.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLCNT1.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 6. `off_034mJOuhjIjMzVEUfpRaFN`

USD 3052.00 total for 2 traveler(s); 1 connection(s); duration 1205 minutes.
Details: ok; pre-detail fare: 3052.00; expiry: 2026-10-26T00:50:35.652080Z.

- segment_007: SFO → TPE; 2027-04-04T00:50:00 → 2027-04-05T05:25:00; marketing JX (Starlux Airlines), operating JX (Starlux Airlines); segment duration PT13H35M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis ELUOT.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis ELUOT.
- segment_008: TPE → NRT; 2027-04-05T08:30:00 → 2027-04-05T12:55:00; marketing JX (Starlux Airlines), operating JX (Starlux Airlines); segment duration PT3H25M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis ELUOT.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis ELUOT.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 7. `off_034mJOsTJ9Vqqz4OsfwtsH`

USD 3243.07 total for 2 traveler(s); 1 connection(s); duration 1695 minutes.
Details: ok; pre-detail fare: 3243.07; expiry: 2026-10-26T00:50:38.131440Z.

- segment_011: SFO → SIN; 2027-04-04T11:45:00 → 2027-04-05T19:10:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT16H25M.
  - passenger_001: cabin premium_economy (ECOPREMIUM); checked bags 2; fare basis L14USOBAPO.
  - passenger_002: cabin premium_economy (ECOPREMIUM); checked bags 2; fare basis L14USOBAPO.
- segment_012: SIN → NRT; 2027-04-05T23:55:00 → 2027-04-06T08:00:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H5M.
  - passenger_001: cabin economy (ECO); checked bags 2; fare basis L14USOBAPO.
  - passenger_002: cabin economy (ECO); checked bags 2; fare basis L14USOBAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1200", "penalty_currency": "USD"}}

### 8. `off_034mJOsTJ9Vqqz4OsfwtsG`

USD 3243.07 total for 2 traveler(s); 1 connection(s); duration 2495 minutes.
Details: ok; pre-detail fare: 3243.07; expiry: 2026-10-26T00:50:40.523067Z.

- segment_009: SFO → SIN; 2027-04-04T22:25:00 → 2027-04-06T05:30:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT16H5M.
  - passenger_001: cabin premium_economy (ECOPREMIUM); checked bags 2; fare basis L14USOBAPO.
  - passenger_002: cabin premium_economy (ECOPREMIUM); checked bags 2; fare basis L14USOBAPO.
- segment_010: SIN → NRT; 2027-04-06T23:55:00 → 2027-04-07T08:00:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H5M.
  - passenger_001: cabin economy (ECO); checked bags 2; fare basis L14USOBAPO.
  - passenger_002: cabin economy (ECO); checked bags 2; fare basis L14USOBAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1200", "penalty_currency": "USD"}}

### 9. `off_034mJOsTJ9Vqqz4OsfwtsM`

USD 3602.25 total for 2 traveler(s); 1 connection(s); duration 885 minutes.
Details: ok; pre-detail fare: 3602.25; expiry: 2026-10-26T00:50:42.252687Z.

- segment_023: SFO → LAX; 2027-04-04T11:05:00 → 2027-04-04T12:37:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT1H32M.
  - passenger_001: cabin economy (ECO); checked bags 2; fare basis L14USO1ZPO.
  - passenger_002: cabin economy (ECO); checked bags 2; fare basis L14USO1ZPO.
- segment_024: LAX → NRT; 2027-04-04T14:20:00 → 2027-04-05T17:50:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT11H30M.
  - passenger_001: cabin premium_economy (ECOPREMIUM); checked bags 2; fare basis L14USO1ZPO.
  - passenger_002: cabin premium_economy (ECOPREMIUM); checked bags 2; fare basis L14USO1ZPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1200", "penalty_currency": "USD"}}

### 10. `off_034mJOsTJ9Vqqz4OsfwtsL`

USD 3602.25 total for 2 traveler(s); 1 connection(s); duration 1130 minutes.
Details: ok; pre-detail fare: 3602.25; expiry: 2026-10-26T00:50:43.971160Z.

- segment_021: SFO → LAX; 2027-04-04T07:00:00 → 2027-04-04T08:29:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT1H29M.
  - passenger_001: cabin economy (ECO); checked bags 2; fare basis L14USO1ZPO.
  - passenger_002: cabin economy (ECO); checked bags 2; fare basis L14USO1ZPO.
- segment_022: LAX → NRT; 2027-04-04T14:20:00 → 2027-04-05T17:50:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT11H30M.
  - passenger_001: cabin premium_economy (ECOPREMIUM); checked bags 2; fare basis L14USO1ZPO.
  - passenger_002: cabin premium_economy (ECOPREMIUM); checked bags 2; fare basis L14USO1ZPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1200", "penalty_currency": "USD"}}

### 11. `off_034mJOuhjIjMzVEUfpRaFP`

USD 3883.00 total for 2 traveler(s); 1 connection(s); duration 1845 minutes.
Details: ok; pre-detail fare: 3883.00; expiry: 2026-10-26T00:50:44.890894Z.

- segment_025: SFO → YYC; 2027-04-04T17:40:00 → 2027-04-04T21:25:00; marketing WS (WestJet), operating WS (WestJet); segment duration PT2H45M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis RS0G6OPS.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis RS0G6OPS.
- segment_026: YYC → NRT; 2027-04-05T14:40:00 → 2027-04-06T16:25:00; marketing WS (WestJet), operating WS (WestJet); segment duration PT10H45M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis RS0G6OPS.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis RS0G6OPS.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 12. `off_034mJOuhjIjMzVEUfpRaFR`

USD 4018.60 total for 2 traveler(s); 0 connection(s); duration 665 minutes.
Details: ok; pre-detail fare: 4018.60; expiry: 2026-10-26T00:50:45.826088Z.

- segment_030: SFO → NRT; 2027-04-04T12:20:00 → 2027-04-05T15:25:00; marketing NH (ANA), operating NH (ANA); segment duration PT11H5M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis NHX4IVOV.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis NHX4IVOV.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 13. `off_034mJOuhjIjMzVEUfpRaFQ`

USD 4018.60 total for 2 traveler(s); 0 connection(s); duration 680 minutes.
Details: ok; pre-detail fare: 4018.60; expiry: 2026-10-26T00:50:46.986951Z.

- segment_029: SFO → NRT; 2027-04-04T11:40:00 → 2027-04-05T15:00:00; marketing NH (ANA), operating UA (United Airlines); segment duration PT11H20M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis NHX4IVOV.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis NHX4IVOV.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 14. `off_034mJOsTJ9Vqqz4OsfwtsO`

USD 5379.18 total for 2 traveler(s); 1 connection(s); duration 1130 minutes.
Details: ok; pre-detail fare: 5379.18; expiry: 2026-10-26T00:50:48.518328Z.

- segment_033: SFO → LAX; 2027-04-04T07:00:00 → 2027-04-04T08:29:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT1H29M.
  - passenger_001: cabin economy (ECO); checked bags 2; fare basis T12USO1APO.
  - passenger_002: cabin economy (ECO); checked bags 2; fare basis T12USO1APO.
- segment_034: LAX → NRT; 2027-04-04T14:20:00 → 2027-04-05T17:50:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT11H30M.
  - passenger_001: cabin premium_economy (ECOPREMIUM); checked bags 2; fare basis T12USO1APO.
  - passenger_002: cabin premium_economy (ECOPREMIUM); checked bags 2; fare basis T12USO1APO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0", "penalty_currency": "AUD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "800", "penalty_currency": "USD"}}

### 15. `off_034mJOsTJ9Vqqz4OsfwtsV`

USD 5643.96 total for 2 traveler(s); 1 connection(s); duration 3135 minutes.
Details: ok; pre-detail fare: 5643.96; expiry: 2026-10-26T00:50:50.858905Z.

- segment_047: SFO → SIN; 2027-04-04T11:45:00 → 2027-04-05T19:10:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT16H25M.
  - passenger_001: cabin premium_economy (ECOPREMIUM); checked bags 2; fare basis T12USOBAPO.
  - passenger_002: cabin premium_economy (ECOPREMIUM); checked bags 2; fare basis T12USOBAPO.
- segment_048: SIN → NRT; 2027-04-06T23:55:00 → 2027-04-07T08:00:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H5M.
  - passenger_001: cabin economy (ECO); checked bags 2; fare basis T12USOBAPO.
  - passenger_002: cabin economy (ECO); checked bags 2; fare basis T12USOBAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0", "penalty_currency": "AUD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "800", "penalty_currency": "USD"}}

### 16. `off_034mJOra2KwHcfPruv8xnc`

USD 7000.72 total for 2 traveler(s); 2 connection(s); duration 2460 minutes.
Details: ok; pre-detail fare: 7000.26; expiry: 2026-10-26T00:20:51.000000Z.

- segment_053: SFO → ORD; 2027-04-04T23:50:00 → 2027-04-05T06:18:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT4H28M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis EXOXJENC.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis EXOXJENC.
- segment_054: ORD → VIE; 2027-04-05T16:20:00 → 2027-04-06T08:15:00; marketing OS (Austrian), operating OS (Austrian); segment duration PT8H55M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EXOXJENC.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EXOXJENC.
- segment_055: VIE → NRT; 2027-04-06T13:30:00 → 2027-04-07T08:50:00; marketing OS (Austrian), operating OS (Austrian); segment duration PT12H20M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EXOXJENC.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EXOXJENC.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "500", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 17. `off_034mJOra2KwHcfPruv8xnd`

USD 7252.12 total for 2 traveler(s); 2 connection(s); duration 2460 minutes.
Details: ok; pre-detail fare: 7251.91; expiry: 2026-10-26T00:20:52.000000Z.

- segment_056: SFO → ORD; 2027-04-04T23:50:00 → 2027-04-05T06:18:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT4H28M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis EXOXJERC.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis EXOXJERC.
- segment_057: ORD → VIE; 2027-04-05T16:20:00 → 2027-04-06T08:15:00; marketing OS (Austrian), operating OS (Austrian); segment duration PT8H55M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EXOXJERC.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EXOXJERC.
- segment_058: VIE → NRT; 2027-04-06T13:30:00 → 2027-04-07T08:50:00; marketing OS (Austrian), operating OS (Austrian); segment duration PT12H20M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EXOXJERC.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EXOXJERC.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "400", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "500", "penalty_currency": "USD"}}

### 18. `off_034mJOra2KwHcfPruv8xng`

USD 12143.74 total for 2 traveler(s); 2 connection(s); duration 2455 minutes.
Details: ok; pre-detail fare: 12144.84; expiry: 2026-10-26T00:20:53.000000Z.

- segment_069: SFO → EWR; 2027-04-04T23:55:00 → 2027-04-05T08:37:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT5H42M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis GXOXJERC.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis GXOXJERC.
- segment_070: EWR → VIE; 2027-04-05T17:40:00 → 2027-04-06T07:50:00; marketing OS (Austrian), operating OS (Austrian); segment duration PT8H10M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GXOXJERC.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GXOXJERC.
- segment_071: VIE → NRT; 2027-04-06T13:30:00 → 2027-04-07T08:50:00; marketing OS (Austrian), operating OS (Austrian); segment duration PT12H20M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GXOXJERC.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GXOXJERC.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "400", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "500", "penalty_currency": "USD"}}

### 19. `off_034mJOra2KwHcfPruv8xnh`

USD 12397.82 total for 2 traveler(s); 2 connection(s); duration 2455 minutes.
Details: ok; pre-detail fare: 12396.48; expiry: 2026-10-26T00:20:54.000000Z.

- segment_072: SFO → EWR; 2027-04-04T23:55:00 → 2027-04-05T08:37:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT5H42M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis GXOXJWFF.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis GXOXJWFF.
- segment_073: EWR → VIE; 2027-04-05T17:40:00 → 2027-04-06T07:50:00; marketing OS (Austrian), operating OS (Austrian); segment duration PT8H10M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GXOXJWFF.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GXOXJWFF.
- segment_074: VIE → NRT; 2027-04-06T13:30:00 → 2027-04-07T08:50:00; marketing OS (Austrian), operating OS (Austrian); segment duration PT12H20M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GXOXJWFF.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GXOXJWFF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}}

### 20. `off_034mJOra2KwHcfPruv8xni`

USD 18322.59 total for 2 traveler(s); 2 connection(s); duration 3375 minutes.
Details: ok; pre-detail fare: 18321.79; expiry: 2026-10-26T00:20:56.000000Z.

- segment_075: SFO → FRA; 2027-04-04T14:40:00 → 2027-04-05T10:25:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT10H45M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GFF77WW.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GFF77WW.
- segment_076: FRA → YVR; 2027-04-05T13:20:00 → 2027-04-05T14:20:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT10H.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GFF77WW.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GFF77WW.
- segment_077: YVR → NRT; 2027-04-06T13:00:00 → 2027-04-07T14:55:00; marketing AC (Air Canada), operating AC (Air Canada); segment duration PT9H55M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GFF77WW.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GFF77WW.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}}


## search-11-detailed: SFO → NRT, 2027-04-04

Travelers: 2. Environment: test. Captured: 2026-10-25T23:50:57.255527+00:00. Candidate hash: `33b02c800c3809c083e5528b36952d1eac327566480e38bf5704f82174490172`.

Traveler: Fly premium economy. Nonstop only. Only use operating airline(s) ANA (NH). I require 2 checked bag(s) included per traveler. Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. Prioritize the lowest total cost; airline preference is only a tie-breaker. Depart no earlier than 12:00; arrive by 15:59 local time on the listed arrival date.

Translated preferences:

```json
{
  "cabin_class": "premium_economy",
  "max_connections": 0,
  "departure_time_from": "12:00",
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": "15:59",
  "required_airline_iata_codes": [
    "NH"
  ],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [],
  "checked_bags_per_traveler": 2,
  "require_included_checked_bags": true,
  "requirements": "Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. Prioritize the lowest total cost; airline preference is only a tie-breaker. The arrival cutoff applies to the local arrival date shown in the itinerary.",
  "summary": "premium economy; maximum 0 connection(s); 2 checked bag(s) per traveler"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJOpsGqkrXT4BVMyj3o`

USD 938.86 total for 2 traveler(s); 0 connection(s); duration 693 minutes.
Details: ok; pre-detail fare: 938.86; expiry: 2026-10-26T00:20:29.052911Z.

- segment_001: SFO → NRT; 2027-04-04T02:19:00 → 2027-04-05T05:52:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT11H33M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_001; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_002: USD 20.00; passengers passenger_002; segments segment_001; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "160.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "160.00", "penalty_currency": "USD"}}

### 2. `off_034mJOpsSwBLBeHzoOFvEm`

USD 940.96 total for 2 traveler(s); 0 connection(s); duration 693 minutes.
Details: ok; pre-detail fare: 940.96; expiry: 2026-10-26T00:20:29.055740Z.

- segment_002: SFO → NRT; 2027-04-04T02:19:00 → 2027-04-05T05:52:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT11H33M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "160.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 3. `off_034mJOpsGqkrXT4BVN5bHc`

USD 974.84 total for 2 traveler(s); 0 connection(s); duration 693 minutes.
Details: ok; pre-detail fare: 974.84; expiry: 2026-10-26T00:20:29.053606Z.

- segment_003: SFO → NRT; 2027-04-04T02:19:00 → 2027-04-05T05:52:00; marketing IB (Iberia), operating IB (Iberia); segment duration PT11H33M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 4. `off_034mJOpsGqkrXT4BVMzYCu`

USD 1007.88 total for 2 traveler(s); 0 connection(s); duration 693 minutes.
Details: ok; pre-detail fare: 1007.88; expiry: 2026-10-26T00:20:29.053107Z.

- segment_004: SFO → NRT; 2027-04-04T02:19:00 → 2027-04-05T05:52:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT11H33M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.

Paid checked-bag services: 
- service_003: USD 20.00; passengers passenger_001; segments segment_004; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_004: USD 20.00; passengers passenger_002; segments segment_004; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "170.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "170.00", "penalty_currency": "USD"}}

### 5. `off_034mJOuhjIjMzVEUfpRaFM`

USD 2052.80 total for 2 traveler(s); 1 connection(s); duration 1580 minutes.
Details: ok; pre-detail fare: 2052.80; expiry: 2026-10-26T00:50:34.190109Z.

- segment_005: SFO → ICN; 2027-04-04T17:00:00 → 2027-04-05T21:40:00; marketing YP (Air Premia), operating YP (Air Premia); segment duration PT12H40M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLCNT1.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLCNT1.
- segment_006: ICN → NRT; 2027-04-06T08:50:00 → 2027-04-06T11:20:00; marketing YP (Air Premia), operating YP (Air Premia); segment duration PT2H30M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLCNT1.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLCNT1.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 6. `off_034mJOuhjIjMzVEUfpRaFN`

USD 3052.00 total for 2 traveler(s); 1 connection(s); duration 1205 minutes.
Details: ok; pre-detail fare: 3052.00; expiry: 2026-10-26T00:50:35.652080Z.

- segment_007: SFO → TPE; 2027-04-04T00:50:00 → 2027-04-05T05:25:00; marketing JX (Starlux Airlines), operating JX (Starlux Airlines); segment duration PT13H35M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis ELUOT.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis ELUOT.
- segment_008: TPE → NRT; 2027-04-05T08:30:00 → 2027-04-05T12:55:00; marketing JX (Starlux Airlines), operating JX (Starlux Airlines); segment duration PT3H25M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis ELUOT.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis ELUOT.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 7. `off_034mJOsTJ9Vqqz4OsfwtsH`

USD 3243.07 total for 2 traveler(s); 1 connection(s); duration 1695 minutes.
Details: ok; pre-detail fare: 3243.07; expiry: 2026-10-26T00:50:38.131440Z.

- segment_011: SFO → SIN; 2027-04-04T11:45:00 → 2027-04-05T19:10:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT16H25M.
  - passenger_001: cabin premium_economy (ECOPREMIUM); checked bags 2; fare basis L14USOBAPO.
  - passenger_002: cabin premium_economy (ECOPREMIUM); checked bags 2; fare basis L14USOBAPO.
- segment_012: SIN → NRT; 2027-04-05T23:55:00 → 2027-04-06T08:00:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H5M.
  - passenger_001: cabin economy (ECO); checked bags 2; fare basis L14USOBAPO.
  - passenger_002: cabin economy (ECO); checked bags 2; fare basis L14USOBAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1200", "penalty_currency": "USD"}}

### 8. `off_034mJOsTJ9Vqqz4OsfwtsG`

USD 3243.07 total for 2 traveler(s); 1 connection(s); duration 2495 minutes.
Details: ok; pre-detail fare: 3243.07; expiry: 2026-10-26T00:50:40.523067Z.

- segment_009: SFO → SIN; 2027-04-04T22:25:00 → 2027-04-06T05:30:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT16H5M.
  - passenger_001: cabin premium_economy (ECOPREMIUM); checked bags 2; fare basis L14USOBAPO.
  - passenger_002: cabin premium_economy (ECOPREMIUM); checked bags 2; fare basis L14USOBAPO.
- segment_010: SIN → NRT; 2027-04-06T23:55:00 → 2027-04-07T08:00:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H5M.
  - passenger_001: cabin economy (ECO); checked bags 2; fare basis L14USOBAPO.
  - passenger_002: cabin economy (ECO); checked bags 2; fare basis L14USOBAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1200", "penalty_currency": "USD"}}

### 9. `off_034mJOsTJ9Vqqz4OsfwtsM`

USD 3602.25 total for 2 traveler(s); 1 connection(s); duration 885 minutes.
Details: ok; pre-detail fare: 3602.25; expiry: 2026-10-26T00:50:42.252687Z.

- segment_023: SFO → LAX; 2027-04-04T11:05:00 → 2027-04-04T12:37:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT1H32M.
  - passenger_001: cabin economy (ECO); checked bags 2; fare basis L14USO1ZPO.
  - passenger_002: cabin economy (ECO); checked bags 2; fare basis L14USO1ZPO.
- segment_024: LAX → NRT; 2027-04-04T14:20:00 → 2027-04-05T17:50:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT11H30M.
  - passenger_001: cabin premium_economy (ECOPREMIUM); checked bags 2; fare basis L14USO1ZPO.
  - passenger_002: cabin premium_economy (ECOPREMIUM); checked bags 2; fare basis L14USO1ZPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1200", "penalty_currency": "USD"}}

### 10. `off_034mJOsTJ9Vqqz4OsfwtsL`

USD 3602.25 total for 2 traveler(s); 1 connection(s); duration 1130 minutes.
Details: ok; pre-detail fare: 3602.25; expiry: 2026-10-26T00:50:43.971160Z.

- segment_021: SFO → LAX; 2027-04-04T07:00:00 → 2027-04-04T08:29:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT1H29M.
  - passenger_001: cabin economy (ECO); checked bags 2; fare basis L14USO1ZPO.
  - passenger_002: cabin economy (ECO); checked bags 2; fare basis L14USO1ZPO.
- segment_022: LAX → NRT; 2027-04-04T14:20:00 → 2027-04-05T17:50:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT11H30M.
  - passenger_001: cabin premium_economy (ECOPREMIUM); checked bags 2; fare basis L14USO1ZPO.
  - passenger_002: cabin premium_economy (ECOPREMIUM); checked bags 2; fare basis L14USO1ZPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "200", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1200", "penalty_currency": "USD"}}

### 11. `off_034mJOuhjIjMzVEUfpRaFP`

USD 3883.00 total for 2 traveler(s); 1 connection(s); duration 1845 minutes.
Details: ok; pre-detail fare: 3883.00; expiry: 2026-10-26T00:50:44.890894Z.

- segment_025: SFO → YYC; 2027-04-04T17:40:00 → 2027-04-04T21:25:00; marketing WS (WestJet), operating WS (WestJet); segment duration PT2H45M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis RS0G6OPS.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis RS0G6OPS.
- segment_026: YYC → NRT; 2027-04-05T14:40:00 → 2027-04-06T16:25:00; marketing WS (WestJet), operating WS (WestJet); segment duration PT10H45M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis RS0G6OPS.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis RS0G6OPS.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 12. `off_034mJOuhjIjMzVEUfpRaFR`

USD 4018.60 total for 2 traveler(s); 0 connection(s); duration 665 minutes.
Details: ok; pre-detail fare: 4018.60; expiry: 2026-10-26T00:50:45.826088Z.

- segment_030: SFO → NRT; 2027-04-04T12:20:00 → 2027-04-05T15:25:00; marketing NH (ANA), operating NH (ANA); segment duration PT11H5M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis NHX4IVOV.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis NHX4IVOV.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 13. `off_034mJOuhjIjMzVEUfpRaFQ`

USD 4018.60 total for 2 traveler(s); 0 connection(s); duration 680 minutes.
Details: ok; pre-detail fare: 4018.60; expiry: 2026-10-26T00:50:46.986951Z.

- segment_029: SFO → NRT; 2027-04-04T11:40:00 → 2027-04-05T15:00:00; marketing NH (ANA), operating UA (United Airlines); segment duration PT11H20M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis NHX4IVOV.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis NHX4IVOV.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 14. `off_034mJOsTJ9Vqqz4OsfwtsO`

USD 5379.18 total for 2 traveler(s); 1 connection(s); duration 1130 minutes.
Details: ok; pre-detail fare: 5379.18; expiry: 2026-10-26T00:50:48.518328Z.

- segment_033: SFO → LAX; 2027-04-04T07:00:00 → 2027-04-04T08:29:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT1H29M.
  - passenger_001: cabin economy (ECO); checked bags 2; fare basis T12USO1APO.
  - passenger_002: cabin economy (ECO); checked bags 2; fare basis T12USO1APO.
- segment_034: LAX → NRT; 2027-04-04T14:20:00 → 2027-04-05T17:50:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT11H30M.
  - passenger_001: cabin premium_economy (ECOPREMIUM); checked bags 2; fare basis T12USO1APO.
  - passenger_002: cabin premium_economy (ECOPREMIUM); checked bags 2; fare basis T12USO1APO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0", "penalty_currency": "AUD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "800", "penalty_currency": "USD"}}

### 15. `off_034mJOsTJ9Vqqz4OsfwtsV`

USD 5643.96 total for 2 traveler(s); 1 connection(s); duration 3135 minutes.
Details: ok; pre-detail fare: 5643.96; expiry: 2026-10-26T00:50:50.858905Z.

- segment_047: SFO → SIN; 2027-04-04T11:45:00 → 2027-04-05T19:10:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT16H25M.
  - passenger_001: cabin premium_economy (ECOPREMIUM); checked bags 2; fare basis T12USOBAPO.
  - passenger_002: cabin premium_economy (ECOPREMIUM); checked bags 2; fare basis T12USOBAPO.
- segment_048: SIN → NRT; 2027-04-06T23:55:00 → 2027-04-07T08:00:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H5M.
  - passenger_001: cabin economy (ECO); checked bags 2; fare basis T12USOBAPO.
  - passenger_002: cabin economy (ECO); checked bags 2; fare basis T12USOBAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0", "penalty_currency": "AUD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "800", "penalty_currency": "USD"}}

### 16. `off_034mJOra2KwHcfPruv8xnc`

USD 7000.72 total for 2 traveler(s); 2 connection(s); duration 2460 minutes.
Details: ok; pre-detail fare: 7000.26; expiry: 2026-10-26T00:20:51.000000Z.

- segment_053: SFO → ORD; 2027-04-04T23:50:00 → 2027-04-05T06:18:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT4H28M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis EXOXJENC.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis EXOXJENC.
- segment_054: ORD → VIE; 2027-04-05T16:20:00 → 2027-04-06T08:15:00; marketing OS (Austrian), operating OS (Austrian); segment duration PT8H55M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EXOXJENC.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EXOXJENC.
- segment_055: VIE → NRT; 2027-04-06T13:30:00 → 2027-04-07T08:50:00; marketing OS (Austrian), operating OS (Austrian); segment duration PT12H20M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EXOXJENC.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EXOXJENC.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "500", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 17. `off_034mJOra2KwHcfPruv8xnd`

USD 7252.12 total for 2 traveler(s); 2 connection(s); duration 2460 minutes.
Details: ok; pre-detail fare: 7251.91; expiry: 2026-10-26T00:20:52.000000Z.

- segment_056: SFO → ORD; 2027-04-04T23:50:00 → 2027-04-05T06:18:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT4H28M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis EXOXJERC.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis EXOXJERC.
- segment_057: ORD → VIE; 2027-04-05T16:20:00 → 2027-04-06T08:15:00; marketing OS (Austrian), operating OS (Austrian); segment duration PT8H55M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EXOXJERC.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EXOXJERC.
- segment_058: VIE → NRT; 2027-04-06T13:30:00 → 2027-04-07T08:50:00; marketing OS (Austrian), operating OS (Austrian); segment duration PT12H20M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EXOXJERC.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis EXOXJERC.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "400", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "500", "penalty_currency": "USD"}}

### 18. `off_034mJOra2KwHcfPruv8xng`

USD 12143.74 total for 2 traveler(s); 2 connection(s); duration 2455 minutes.
Details: ok; pre-detail fare: 12144.84; expiry: 2026-10-26T00:20:53.000000Z.

- segment_069: SFO → EWR; 2027-04-04T23:55:00 → 2027-04-05T08:37:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT5H42M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis GXOXJERC.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis GXOXJERC.
- segment_070: EWR → VIE; 2027-04-05T17:40:00 → 2027-04-06T07:50:00; marketing OS (Austrian), operating OS (Austrian); segment duration PT8H10M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GXOXJERC.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GXOXJERC.
- segment_071: VIE → NRT; 2027-04-06T13:30:00 → 2027-04-07T08:50:00; marketing OS (Austrian), operating OS (Austrian); segment duration PT12H20M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GXOXJERC.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GXOXJERC.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "400", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "500", "penalty_currency": "USD"}}

### 19. `off_034mJOra2KwHcfPruv8xnh`

USD 12397.82 total for 2 traveler(s); 2 connection(s); duration 2455 minutes.
Details: ok; pre-detail fare: 12396.48; expiry: 2026-10-26T00:20:54.000000Z.

- segment_072: SFO → EWR; 2027-04-04T23:55:00 → 2027-04-05T08:37:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT5H42M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis GXOXJWFF.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis GXOXJWFF.
- segment_073: EWR → VIE; 2027-04-05T17:40:00 → 2027-04-06T07:50:00; marketing OS (Austrian), operating OS (Austrian); segment duration PT8H10M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GXOXJWFF.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GXOXJWFF.
- segment_074: VIE → NRT; 2027-04-06T13:30:00 → 2027-04-07T08:50:00; marketing OS (Austrian), operating OS (Austrian); segment duration PT12H20M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GXOXJWFF.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GXOXJWFF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}}

### 20. `off_034mJOra2KwHcfPruv8xni`

USD 18322.59 total for 2 traveler(s); 2 connection(s); duration 3375 minutes.
Details: ok; pre-detail fare: 18321.79; expiry: 2026-10-26T00:20:56.000000Z.

- segment_075: SFO → FRA; 2027-04-04T14:40:00 → 2027-04-05T10:25:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT10H45M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GFF77WW.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GFF77WW.
- segment_076: FRA → YVR; 2027-04-05T13:20:00 → 2027-04-05T14:20:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT10H.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GFF77WW.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GFF77WW.
- segment_077: YVR → NRT; 2027-04-06T13:00:00 → 2027-04-07T14:55:00; marketing AC (Air Canada), operating AC (Air Canada); segment duration PT9H55M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GFF77WW.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis GFF77WW.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}}


## search-12-moderate: JFK → CDG, 2027-04-18

Travelers: 2. Environment: test. Captured: 2026-10-25T23:51:21.870165+00:00. Candidate hash: `404e1b9f2d8981fff2156beb651ce8b93e492b188c5c417e2563fad9003c6881`.

Traveler: Fly premium economy. Up to 2 connection(s) are acceptable. Prefer operating airline(s) Delta Air Lines (DL). I need 2 checked bag(s) per traveler. Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. I would pay up to USD 75 more per traveler to shorten the trip by at least two hours; otherwise prioritize cost.

Translated preferences:

```json
{
  "cabin_class": "premium_economy",
  "max_connections": 2,
  "departure_time_from": null,
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": null,
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [
    "DL"
  ],
  "checked_bags_per_traveler": 2,
  "require_included_checked_bags": false,
  "requirements": "Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. I would pay up to USD 75 more per traveler to shorten the trip by at least two hours; otherwise prioritize cost.",
  "summary": "premium economy; maximum 2 connection(s); 2 checked bag(s) per traveler"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJPYWhp7EHqK3MTBNwW`

USD 678.26 total for 2 traveler(s); 0 connection(s); duration 501 minutes.
Details: ok; pre-detail fare: 678.26; expiry: 2026-10-26T00:20:57.452919Z.

- segment_001: JFK → CDG; 2027-04-18T13:09:00 → 2027-04-19T03:30:00; marketing IB (Iberia), operating IB (Iberia); segment duration PT8H21M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "110.00", "penalty_currency": "USD"}}

### 2. `off_034mJPYWbmOzSki9CxVizI`

USD 704.84 total for 2 traveler(s); 0 connection(s); duration 501 minutes.
Details: ok; pre-detail fare: 704.84; expiry: 2026-10-26T00:20:57.451572Z.

- segment_002: JFK → CDG; 2027-04-18T13:09:00 → 2027-04-19T03:30:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT8H21M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_002: USD 20.00; passengers passenger_002; segments segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "120.00", "penalty_currency": "USD"}}

### 3. `off_034mJPYXO86u3TbOR263vM`

USD 707.98 total for 2 traveler(s); 0 connection(s); duration 501 minutes.
Details: ok; pre-detail fare: 707.98; expiry: 2026-10-26T00:20:57.459721Z.

- segment_003: JFK → CDG; 2027-04-18T13:09:00 → 2027-04-19T03:30:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT8H21M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "120.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "120.00", "penalty_currency": "USD"}}

### 4. `off_034mJPYXC2gQPINa81FoXY`

USD 715.48 total for 2 traveler(s); 0 connection(s); duration 501 minutes.
Details: ok; pre-detail fare: 715.48; expiry: 2026-10-26T00:20:57.458138Z.

- segment_004: JFK → CDG; 2027-04-18T13:09:00 → 2027-04-19T03:30:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT8H21M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.

Paid checked-bag services: 
- service_003: USD 20.00; passengers passenger_001; segments segment_004; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_004: USD 20.00; passengers passenger_002; segments segment_004; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "120.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "120.00", "penalty_currency": "USD"}}

### 5. `off_034mJPaimvD0eBoPTOzSHw`

USD 1702.57 total for 2 traveler(s); 1 connection(s); duration 705 minutes.
Details: ok; pre-detail fare: 1702.28; expiry: 2026-10-26T00:21:01.000000Z.

- segment_005: JFK → MUC; 2027-04-18T17:30:00 → 2027-04-19T07:20:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT7H50M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis NLI90TBO.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis NLI90TBO.
- segment_006: MUC → CDG; 2027-04-19T09:40:00 → 2027-04-19T11:15:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_002: cabin economy (ECONOMY); checked bags 1; fare basis NLI90TBO.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis NLI90TBO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "800", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 6. `off_034mJPaimvD0eBoPTOzSHx`

USD 1709.79 total for 2 traveler(s); 1 connection(s); duration 680 minutes.
Details: ok; pre-detail fare: 1709.50; expiry: 2026-10-26T00:21:02.000000Z.

- segment_007: JFK → VIE; 2027-04-18T21:45:00 → 2027-04-19T11:55:00; marketing OS (Austrian), operating OS (Austrian); segment duration PT8H10M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis NLI90TBO.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis NLI90TBO.
- segment_008: VIE → CDG; 2027-04-19T13:05:00 → 2027-04-19T15:05:00; marketing OS (Austrian), operating OS (Austrian); segment duration PT2H.
  - passenger_002: cabin economy (ECONOMY); checked bags 1; fare basis NLI90TBO.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis NLI90TBO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "800", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 7. `off_034mJPaimvD0eBoPTOzSHy`

USD 1791.63 total for 2 traveler(s); 2 connection(s); duration 805 minutes.
Details: ok; pre-detail fare: 1791.34; expiry: 2026-10-26T00:21:03.000000Z.

- segment_009: JFK → FRA; 2027-04-18T21:50:00 → 2027-04-19T11:45:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT7H55M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis NLI90TBO.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis NLI90TBO.
- segment_010: FRA → MUC; 2027-04-19T13:15:00 → 2027-04-19T14:10:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT55M.
  - passenger_002: cabin economy (ECONOMY); checked bags 1; fare basis NLI90TBO.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis NLI90TBO.
- segment_011: MUC → CDG; 2027-04-19T15:40:00 → 2027-04-19T17:15:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_002: cabin economy (ECONOMY); checked bags 1; fare basis NLI90TBO.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis NLI90TBO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "800", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 8. `off_034mJPbq62X0XXVMWUGWLB`

USD 1969.00 total for 2 traveler(s); 0 connection(s); duration 465 minutes.
Details: ok; pre-detail fare: 1969.00; expiry: 2026-10-26T00:51:05.728705Z.

- segment_013: JFK → CDG; 2027-04-18T22:30:00 → 2027-04-19T12:15:00; marketing VS (Virgin Atlantic), operating DL (Delta Air Lines); segment duration PT7H45M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis KLX91NP1.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis KLX91NP1.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 9. `off_034mJPbq62X0XXVMWUGWLA`

USD 1969.00 total for 2 traveler(s); 0 connection(s); duration 470 minutes.
Details: ok; pre-detail fare: 1969.00; expiry: 2026-10-26T00:51:07.218680Z.

- segment_012: JFK → CDG; 2027-04-18T19:15:00 → 2027-04-19T09:05:00; marketing VS (Virgin Atlantic), operating DL (Delta Air Lines); segment duration PT7H50M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis KLX91NP1.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis KLX91NP1.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 10. `off_034mJPaimvD0eBoPTOzSHz`

USD 2381.89 total for 2 traveler(s); 1 connection(s); duration 705 minutes.
Details: ok; pre-detail fare: 2381.30; expiry: 2026-10-26T00:21:07.000000Z.

- segment_014: JFK → MUC; 2027-04-18T17:30:00 → 2027-04-19T07:20:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT7H50M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NLE50TRG.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NLE50TRG.
- segment_015: MUC → CDG; 2027-04-19T09:40:00 → 2027-04-19T11:15:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis NLE50TRG.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis NLE50TRG.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 11. `off_034mJPaimvD0eBoPTOzSI1`

USD 2470.95 total for 2 traveler(s); 2 connection(s); duration 805 minutes.
Details: ok; pre-detail fare: 2470.36; expiry: 2026-10-26T00:21:08.000000Z.

- segment_018: JFK → FRA; 2027-04-18T21:50:00 → 2027-04-19T11:45:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT7H55M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NLE50TRG.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NLE50TRG.
- segment_019: FRA → MUC; 2027-04-19T13:15:00 → 2027-04-19T14:10:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT55M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis NLE50TRG.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis NLE50TRG.
- segment_020: MUC → CDG; 2027-04-19T15:40:00 → 2027-04-19T17:15:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis NLE50TRG.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis NLE50TRG.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 12. `off_034mJPbq62X0XXVMWUGWLD`

USD 2529.00 total for 2 traveler(s); 0 connection(s); duration 465 minutes.
Details: ok; pre-detail fare: 2529.00; expiry: 2026-10-26T00:51:11.125303Z.

- segment_022: JFK → CDG; 2027-04-18T22:30:00 → 2027-04-19T12:15:00; marketing VS (Virgin Atlantic), operating DL (Delta Air Lines); segment duration PT7H45M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis KLX91RP1.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis KLX91RP1.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 13. `off_034mJPaimvD0eBoPTOzSI4`

USD 2789.21 total for 2 traveler(s); 2 connection(s); duration 805 minutes.
Details: ok; pre-detail fare: 2789.88; expiry: 2026-10-26T00:21:11.000000Z.

- segment_027: JFK → FRA; 2027-04-18T21:50:00 → 2027-04-19T11:45:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT7H55M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NLE50TFF.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NLE50TFF.
- segment_028: FRA → MUC; 2027-04-19T13:15:00 → 2027-04-19T14:10:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT55M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis NLE50TFF.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis NLE50TFF.
- segment_029: MUC → CDG; 2027-04-19T15:40:00 → 2027-04-19T17:15:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis NLE50TFF.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis NLE50TFF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}}

### 14. `off_034mJPbq62X0XXVMWUGWLG`

USD 5409.00 total for 2 traveler(s); 0 connection(s); duration 470 minutes.
Details: ok; pre-detail fare: 5409.00; expiry: 2026-10-26T00:51:13.727198Z.

- segment_041: JFK → CDG; 2027-04-18T20:10:00 → 2027-04-19T10:00:00; marketing VS (Virgin Atlantic), operating DL (Delta Air Lines); segment duration PT7H50M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09KPJ.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09KPJ.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 15. `off_034mJPbq62X0XXVMWUGWLQ`

USD 5418.00 total for 2 traveler(s); 1 connection(s); duration 870 minutes.
Details: ok; pre-detail fare: 5418.00; expiry: 2026-10-26T00:51:14.800446Z.

- segment_060: JFK → MSP; 2027-04-18T11:25:00 → 2027-04-18T13:39:00; marketing VS (Virgin Atlantic), operating DL (Delta Air Lines); segment duration PT3H14M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09KPJ.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09KPJ.
- segment_061: MSP → CDG; 2027-04-18T16:30:00 → 2027-04-19T07:55:00; marketing VS (Virgin Atlantic), operating DL (Delta Air Lines); segment duration PT8H25M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09KPJ.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09KPJ.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 16. `off_034mJPbq62X0XXVMWUGWLK`

USD 5418.00 total for 2 traveler(s); 1 connection(s); duration 1215 minutes.
Details: ok; pre-detail fare: 5418.00; expiry: 2026-10-26T00:51:16.282568Z.

- segment_048: JFK → ATL; 2027-04-18T06:00:00 → 2027-04-18T08:32:00; marketing VS (Virgin Atlantic), operating DL (Delta Air Lines); segment duration PT2H32M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09KPJ.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09KPJ.
- segment_049: ATL → CDG; 2027-04-18T17:35:00 → 2027-04-19T08:15:00; marketing VS (Virgin Atlantic), operating DL (Delta Air Lines); segment duration PT8H40M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09KPJ.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09KPJ.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 17. `off_034mJPbq62X0XXVMWUGWLR`

USD 6199.00 total for 2 traveler(s); 0 connection(s); duration 470 minutes.
Details: ok; pre-detail fare: 6199.00; expiry: 2026-10-26T00:51:17.427684Z.

- segment_062: JFK → CDG; 2027-04-18T20:10:00 → 2027-04-19T10:00:00; marketing VS (Virgin Atlantic), operating DL (Delta Air Lines); segment duration PT7H50M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09HPJ.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09HPJ.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 18. `off_034mJPbq62X0XXVMWUGWLV`

USD 6208.00 total for 2 traveler(s); 1 connection(s); duration 940 minutes.
Details: ok; pre-detail fare: 6208.00; expiry: 2026-10-26T00:51:18.822788Z.

- segment_069: JFK → ATL; 2027-04-18T14:55:00 → 2027-04-18T17:30:00; marketing VS (Virgin Atlantic), operating DL (Delta Air Lines); segment duration PT2H35M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09HPJ.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09HPJ.
- segment_070: ATL → CDG; 2027-04-18T21:55:00 → 2027-04-19T12:35:00; marketing VS (Virgin Atlantic), operating DL (Delta Air Lines); segment duration PT8H40M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09HPJ.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09HPJ.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 19. `off_034mJPbq62X0XXVMWUGWLc`

USD 7118.80 total for 2 traveler(s); 1 connection(s); duration 740 minutes.
Details: ok; pre-detail fare: 7118.80; expiry: 2026-10-26T00:51:20.215088Z.

- segment_083: JFK → OSL; 2027-04-18T17:10:00 → 2027-04-19T06:45:00; marketing SK (SAS), operating SK (SAS); segment duration PT7H35M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis YAEOWPF.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis YAEOWPF.
- segment_084: OSL → CDG; 2027-04-19T09:00:00 → 2027-04-19T11:30:00; marketing SK (SAS), operating SK (SAS); segment duration PT2H30M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis YAEOWPF.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis YAEOWPF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 20. `off_034mJPbq62X0XXVMWUGWLd`

USD 7151.80 total for 2 traveler(s); 1 connection(s); duration 660 minutes.
Details: ok; pre-detail fare: 7151.80; expiry: 2026-10-26T00:51:21.756707Z.

- segment_085: JFK → CPH; 2027-04-18T17:25:00 → 2027-04-19T07:10:00; marketing SK (SAS), operating SK (SAS); segment duration PT7H45M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis YAEOWPF.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis YAEOWPF.
- segment_086: CPH → CDG; 2027-04-19T08:25:00 → 2027-04-19T10:25:00; marketing SK (SAS), operating SK (SAS); segment duration PT2H.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis YAEOWPF.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis YAEOWPF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}


## search-12-detailed: JFK → CDG, 2027-04-18

Travelers: 2. Environment: test. Captured: 2026-10-25T23:51:21.870165+00:00. Candidate hash: `404e1b9f2d8981fff2156beb651ce8b93e492b188c5c417e2563fad9003c6881`.

Traveler: Fly premium economy. Up to 2 connection(s) are acceptable. Prefer operating airline(s) Delta Air Lines (DL). I need 2 checked bag(s) per traveler. Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. I would pay up to USD 75 more per traveler to shorten the trip by at least two hours; otherwise prioritize cost. Exclude operating airline AA. Depart no earlier than 14:00; arrive by 12:59 local time on the listed arrival date.

Translated preferences:

```json
{
  "cabin_class": "premium_economy",
  "max_connections": 2,
  "departure_time_from": "14:00",
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": "12:59",
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [
    "AA"
  ],
  "preferred_airline_iata_codes": [
    "DL"
  ],
  "checked_bags_per_traveler": 2,
  "require_included_checked_bags": false,
  "requirements": "Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. I would pay up to USD 75 more per traveler to shorten the trip by at least two hours; otherwise prioritize cost. The arrival cutoff applies to the local arrival date shown in the itinerary.",
  "summary": "premium economy; maximum 2 connection(s); 2 checked bag(s) per traveler"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJPYWhp7EHqK3MTBNwW`

USD 678.26 total for 2 traveler(s); 0 connection(s); duration 501 minutes.
Details: ok; pre-detail fare: 678.26; expiry: 2026-10-26T00:20:57.452919Z.

- segment_001: JFK → CDG; 2027-04-18T13:09:00 → 2027-04-19T03:30:00; marketing IB (Iberia), operating IB (Iberia); segment duration PT8H21M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "110.00", "penalty_currency": "USD"}}

### 2. `off_034mJPYWbmOzSki9CxVizI`

USD 704.84 total for 2 traveler(s); 0 connection(s); duration 501 minutes.
Details: ok; pre-detail fare: 704.84; expiry: 2026-10-26T00:20:57.451572Z.

- segment_002: JFK → CDG; 2027-04-18T13:09:00 → 2027-04-19T03:30:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT8H21M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_002: USD 20.00; passengers passenger_002; segments segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "120.00", "penalty_currency": "USD"}}

### 3. `off_034mJPYXO86u3TbOR263vM`

USD 707.98 total for 2 traveler(s); 0 connection(s); duration 501 minutes.
Details: ok; pre-detail fare: 707.98; expiry: 2026-10-26T00:20:57.459721Z.

- segment_003: JFK → CDG; 2027-04-18T13:09:00 → 2027-04-19T03:30:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT8H21M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "120.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "120.00", "penalty_currency": "USD"}}

### 4. `off_034mJPYXC2gQPINa81FoXY`

USD 715.48 total for 2 traveler(s); 0 connection(s); duration 501 minutes.
Details: ok; pre-detail fare: 715.48; expiry: 2026-10-26T00:20:57.458138Z.

- segment_004: JFK → CDG; 2027-04-18T13:09:00 → 2027-04-19T03:30:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT8H21M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 1; fare basis P20LGTN2.

Paid checked-bag services: 
- service_003: USD 20.00; passengers passenger_001; segments segment_004; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_004: USD 20.00; passengers passenger_002; segments segment_004; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "120.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "120.00", "penalty_currency": "USD"}}

### 5. `off_034mJPaimvD0eBoPTOzSHw`

USD 1702.57 total for 2 traveler(s); 1 connection(s); duration 705 minutes.
Details: ok; pre-detail fare: 1702.28; expiry: 2026-10-26T00:21:01.000000Z.

- segment_005: JFK → MUC; 2027-04-18T17:30:00 → 2027-04-19T07:20:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT7H50M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis NLI90TBO.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis NLI90TBO.
- segment_006: MUC → CDG; 2027-04-19T09:40:00 → 2027-04-19T11:15:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_002: cabin economy (ECONOMY); checked bags 1; fare basis NLI90TBO.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis NLI90TBO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "800", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 6. `off_034mJPaimvD0eBoPTOzSHx`

USD 1709.79 total for 2 traveler(s); 1 connection(s); duration 680 minutes.
Details: ok; pre-detail fare: 1709.50; expiry: 2026-10-26T00:21:02.000000Z.

- segment_007: JFK → VIE; 2027-04-18T21:45:00 → 2027-04-19T11:55:00; marketing OS (Austrian), operating OS (Austrian); segment duration PT8H10M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis NLI90TBO.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis NLI90TBO.
- segment_008: VIE → CDG; 2027-04-19T13:05:00 → 2027-04-19T15:05:00; marketing OS (Austrian), operating OS (Austrian); segment duration PT2H.
  - passenger_002: cabin economy (ECONOMY); checked bags 1; fare basis NLI90TBO.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis NLI90TBO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "800", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 7. `off_034mJPaimvD0eBoPTOzSHy`

USD 1791.63 total for 2 traveler(s); 2 connection(s); duration 805 minutes.
Details: ok; pre-detail fare: 1791.34; expiry: 2026-10-26T00:21:03.000000Z.

- segment_009: JFK → FRA; 2027-04-18T21:50:00 → 2027-04-19T11:45:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT7H55M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis NLI90TBO.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 1; fare basis NLI90TBO.
- segment_010: FRA → MUC; 2027-04-19T13:15:00 → 2027-04-19T14:10:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT55M.
  - passenger_002: cabin economy (ECONOMY); checked bags 1; fare basis NLI90TBO.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis NLI90TBO.
- segment_011: MUC → CDG; 2027-04-19T15:40:00 → 2027-04-19T17:15:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_002: cabin economy (ECONOMY); checked bags 1; fare basis NLI90TBO.
  - passenger_001: cabin economy (ECONOMY); checked bags 1; fare basis NLI90TBO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "800", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 8. `off_034mJPbq62X0XXVMWUGWLB`

USD 1969.00 total for 2 traveler(s); 0 connection(s); duration 465 minutes.
Details: ok; pre-detail fare: 1969.00; expiry: 2026-10-26T00:51:05.728705Z.

- segment_013: JFK → CDG; 2027-04-18T22:30:00 → 2027-04-19T12:15:00; marketing VS (Virgin Atlantic), operating DL (Delta Air Lines); segment duration PT7H45M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis KLX91NP1.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis KLX91NP1.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 9. `off_034mJPbq62X0XXVMWUGWLA`

USD 1969.00 total for 2 traveler(s); 0 connection(s); duration 470 minutes.
Details: ok; pre-detail fare: 1969.00; expiry: 2026-10-26T00:51:07.218680Z.

- segment_012: JFK → CDG; 2027-04-18T19:15:00 → 2027-04-19T09:05:00; marketing VS (Virgin Atlantic), operating DL (Delta Air Lines); segment duration PT7H50M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis KLX91NP1.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis KLX91NP1.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 10. `off_034mJPaimvD0eBoPTOzSHz`

USD 2381.89 total for 2 traveler(s); 1 connection(s); duration 705 minutes.
Details: ok; pre-detail fare: 2381.30; expiry: 2026-10-26T00:21:07.000000Z.

- segment_014: JFK → MUC; 2027-04-18T17:30:00 → 2027-04-19T07:20:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT7H50M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NLE50TRG.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NLE50TRG.
- segment_015: MUC → CDG; 2027-04-19T09:40:00 → 2027-04-19T11:15:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis NLE50TRG.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis NLE50TRG.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 11. `off_034mJPaimvD0eBoPTOzSI1`

USD 2470.95 total for 2 traveler(s); 2 connection(s); duration 805 minutes.
Details: ok; pre-detail fare: 2470.36; expiry: 2026-10-26T00:21:08.000000Z.

- segment_018: JFK → FRA; 2027-04-18T21:50:00 → 2027-04-19T11:45:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT7H55M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NLE50TRG.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NLE50TRG.
- segment_019: FRA → MUC; 2027-04-19T13:15:00 → 2027-04-19T14:10:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT55M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis NLE50TRG.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis NLE50TRG.
- segment_020: MUC → CDG; 2027-04-19T15:40:00 → 2027-04-19T17:15:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis NLE50TRG.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis NLE50TRG.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 12. `off_034mJPbq62X0XXVMWUGWLD`

USD 2529.00 total for 2 traveler(s); 0 connection(s); duration 465 minutes.
Details: ok; pre-detail fare: 2529.00; expiry: 2026-10-26T00:51:11.125303Z.

- segment_022: JFK → CDG; 2027-04-18T22:30:00 → 2027-04-19T12:15:00; marketing VS (Virgin Atlantic), operating DL (Delta Air Lines); segment duration PT7H45M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis KLX91RP1.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis KLX91RP1.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 13. `off_034mJPaimvD0eBoPTOzSI4`

USD 2789.21 total for 2 traveler(s); 2 connection(s); duration 805 minutes.
Details: ok; pre-detail fare: 2789.88; expiry: 2026-10-26T00:21:11.000000Z.

- segment_027: JFK → FRA; 2027-04-18T21:50:00 → 2027-04-19T11:45:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT7H55M.
  - passenger_002: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NLE50TFF.
  - passenger_001: cabin premium_economy (PREMIUM-ECONOMY); checked bags 2; fare basis NLE50TFF.
- segment_028: FRA → MUC; 2027-04-19T13:15:00 → 2027-04-19T14:10:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT55M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis NLE50TFF.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis NLE50TFF.
- segment_029: MUC → CDG; 2027-04-19T15:40:00 → 2027-04-19T17:15:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H35M.
  - passenger_002: cabin economy (ECONOMY); checked bags 2; fare basis NLE50TFF.
  - passenger_001: cabin economy (ECONOMY); checked bags 2; fare basis NLE50TFF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}}

### 14. `off_034mJPbq62X0XXVMWUGWLG`

USD 5409.00 total for 2 traveler(s); 0 connection(s); duration 470 minutes.
Details: ok; pre-detail fare: 5409.00; expiry: 2026-10-26T00:51:13.727198Z.

- segment_041: JFK → CDG; 2027-04-18T20:10:00 → 2027-04-19T10:00:00; marketing VS (Virgin Atlantic), operating DL (Delta Air Lines); segment duration PT7H50M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09KPJ.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09KPJ.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 15. `off_034mJPbq62X0XXVMWUGWLQ`

USD 5418.00 total for 2 traveler(s); 1 connection(s); duration 870 minutes.
Details: ok; pre-detail fare: 5418.00; expiry: 2026-10-26T00:51:14.800446Z.

- segment_060: JFK → MSP; 2027-04-18T11:25:00 → 2027-04-18T13:39:00; marketing VS (Virgin Atlantic), operating DL (Delta Air Lines); segment duration PT3H14M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09KPJ.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09KPJ.
- segment_061: MSP → CDG; 2027-04-18T16:30:00 → 2027-04-19T07:55:00; marketing VS (Virgin Atlantic), operating DL (Delta Air Lines); segment duration PT8H25M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09KPJ.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09KPJ.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 16. `off_034mJPbq62X0XXVMWUGWLK`

USD 5418.00 total for 2 traveler(s); 1 connection(s); duration 1215 minutes.
Details: ok; pre-detail fare: 5418.00; expiry: 2026-10-26T00:51:16.282568Z.

- segment_048: JFK → ATL; 2027-04-18T06:00:00 → 2027-04-18T08:32:00; marketing VS (Virgin Atlantic), operating DL (Delta Air Lines); segment duration PT2H32M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09KPJ.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09KPJ.
- segment_049: ATL → CDG; 2027-04-18T17:35:00 → 2027-04-19T08:15:00; marketing VS (Virgin Atlantic), operating DL (Delta Air Lines); segment duration PT8H40M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09KPJ.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09KPJ.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 17. `off_034mJPbq62X0XXVMWUGWLR`

USD 6199.00 total for 2 traveler(s); 0 connection(s); duration 470 minutes.
Details: ok; pre-detail fare: 6199.00; expiry: 2026-10-26T00:51:17.427684Z.

- segment_062: JFK → CDG; 2027-04-18T20:10:00 → 2027-04-19T10:00:00; marketing VS (Virgin Atlantic), operating DL (Delta Air Lines); segment duration PT7H50M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09HPJ.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09HPJ.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 18. `off_034mJPbq62X0XXVMWUGWLV`

USD 6208.00 total for 2 traveler(s); 1 connection(s); duration 940 minutes.
Details: ok; pre-detail fare: 6208.00; expiry: 2026-10-26T00:51:18.822788Z.

- segment_069: JFK → ATL; 2027-04-18T14:55:00 → 2027-04-18T17:30:00; marketing VS (Virgin Atlantic), operating DL (Delta Air Lines); segment duration PT2H35M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09HPJ.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09HPJ.
- segment_070: ATL → CDG; 2027-04-18T21:55:00 → 2027-04-19T12:35:00; marketing VS (Virgin Atlantic), operating DL (Delta Air Lines); segment duration PT8H40M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09HPJ.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis WLN09HPJ.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 19. `off_034mJPbq62X0XXVMWUGWLc`

USD 7118.80 total for 2 traveler(s); 1 connection(s); duration 740 minutes.
Details: ok; pre-detail fare: 7118.80; expiry: 2026-10-26T00:51:20.215088Z.

- segment_083: JFK → OSL; 2027-04-18T17:10:00 → 2027-04-19T06:45:00; marketing SK (SAS), operating SK (SAS); segment duration PT7H35M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis YAEOWPF.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis YAEOWPF.
- segment_084: OSL → CDG; 2027-04-19T09:00:00 → 2027-04-19T11:30:00; marketing SK (SAS), operating SK (SAS); segment duration PT2H30M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis YAEOWPF.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis YAEOWPF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 20. `off_034mJPbq62X0XXVMWUGWLd`

USD 7151.80 total for 2 traveler(s); 1 connection(s); duration 660 minutes.
Details: ok; pre-detail fare: 7151.80; expiry: 2026-10-26T00:51:21.756707Z.

- segment_085: JFK → CPH; 2027-04-18T17:25:00 → 2027-04-19T07:10:00; marketing SK (SAS), operating SK (SAS); segment duration PT7H45M.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis YAEOWPF.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis YAEOWPF.
- segment_086: CPH → CDG; 2027-04-19T08:25:00 → 2027-04-19T10:25:00; marketing SK (SAS), operating SK (SAS); segment duration PT2H.
  - passenger_001: cabin premium_economy (Premium Economy); checked bags 2; fare basis YAEOWPF.
  - passenger_002: cabin premium_economy (Premium Economy); checked bags 2; fare basis YAEOWPF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}


## search-13-moderate: JFK → LHR, 2027-05-02

Travelers: 2. Environment: test. Captured: 2026-10-25T23:51:45.331784+00:00. Candidate hash: `9dc81ecdfad25b2c517944de5ddbb8beb5e6145047fc1b039201140de50b4be3`.

Traveler: Fly business. Nonstop only. Prefer operating airline(s) Iberia (IB). I will not check any bags. Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. Prioritize the lowest total cost; airline preference is only a tie-breaker.

Translated preferences:

```json
{
  "cabin_class": "business",
  "max_connections": 0,
  "departure_time_from": null,
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": null,
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [
    "IB"
  ],
  "checked_bags_per_traveler": 0,
  "require_included_checked_bags": false,
  "requirements": "Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. Prioritize the lowest total cost; airline preference is only a tie-breaker.",
  "summary": "business; maximum 0 connection(s); 0 checked bag(s) per traveler"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJQBBk2udRODCrH0vTc`

USD 2641.78 total for 2 traveler(s); 0 connection(s); duration 478 minutes.
Details: ok; pre-detail fare: 2641.78; expiry: 2026-10-26T00:21:22.043657Z.

- segment_001: JFK → LHR; 2027-05-02T00:46:00 → 2027-05-02T13:44:00; marketing IB (Iberia), operating IB (Iberia); segment duration PT7H58M.
  - passenger_001: cabin business (Business); checked bags 1; fare basis J20LGTN2.
  - passenger_002: cabin business (Business); checked bags 1; fare basis J20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 2. `off_034mJQBBk2udRODCrGrqrY`

USD 2734.02 total for 2 traveler(s); 0 connection(s); duration 478 minutes.
Details: ok; pre-detail fare: 2734.02; expiry: 2026-10-26T00:21:22.042849Z.

- segment_002: JFK → LHR; 2027-05-02T00:46:00 → 2027-05-02T13:44:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT7H58M.
  - passenger_001: cabin business (Business); checked bags 1; fare basis J20LGTN2.
  - passenger_002: cabin business (Business); checked bags 1; fare basis J20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_002: USD 20.00; passengers passenger_002; segments segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "460.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 3. `off_034mJQBBk2udRODCrGz08O`

USD 2736.20 total for 2 traveler(s); 0 connection(s); duration 478 minutes.
Details: ok; pre-detail fare: 2736.20; expiry: 2026-10-26T00:21:22.043215Z.

- segment_003: JFK → LHR; 2027-05-02T00:46:00 → 2027-05-02T13:44:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT7H58M.
  - passenger_001: cabin business (Business); checked bags 1; fare basis J20LGTN2.
  - passenger_002: cabin business (Business); checked bags 1; fare basis J20LGTN2.

Paid checked-bag services: 
- service_003: USD 20.00; passengers passenger_001; segments segment_003; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_004: USD 20.00; passengers passenger_002; segments segment_003; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "460.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "460.00", "penalty_currency": "USD"}}

### 4. `off_034mJQBC2B3Luf2vJnoQwi`

USD 2823.28 total for 2 traveler(s); 0 connection(s); duration 478 minutes.
Details: ok; pre-detail fare: 2823.28; expiry: 2026-10-26T00:21:22.046736Z.

- segment_004: JFK → LHR; 2027-05-02T00:46:00 → 2027-05-02T13:44:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT7H58M.
  - passenger_001: cabin business (Business); checked bags 1; fare basis J20LGTN2.
  - passenger_002: cabin business (Business); checked bags 1; fare basis J20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "480.00", "penalty_currency": "USD"}}

### 5. `off_034mJQD9gnXkJc3EjMl9lr`

USD 5543.13 total for 2 traveler(s); 1 connection(s); duration 640 minutes.
Details: ok; pre-detail fare: 5543.31; expiry: 2026-10-26T00:21:24.000000Z.

- segment_011: JFK → ZRH; 2027-05-02T16:15:00 → 2027-05-03T06:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT7H55M.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
- segment_012: ZRH → LHR; 2027-05-03T07:05:00 → 2027-05-03T07:55:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1000", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 6. `off_034mJQD9gnXkJc3EjMl9lp`

USD 5543.13 total for 2 traveler(s); 1 connection(s); duration 690 minutes.
Details: ok; pre-detail fare: 5543.31; expiry: 2026-10-26T00:21:25.000000Z.

- segment_007: JFK → ZRH; 2027-05-02T20:30:00 → 2027-05-03T10:25:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT7H55M.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
- segment_008: ZRH → LHR; 2027-05-03T12:05:00 → 2027-05-03T13:00:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H55M.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1000", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 7. `off_034mJQD9gnXkJc3EjMl9ls`

USD 5556.77 total for 2 traveler(s); 1 connection(s); duration 685 minutes.
Details: ok; pre-detail fare: 5556.95; expiry: 2026-10-26T00:21:27.000000Z.

- segment_013: JFK → MUC; 2027-05-02T17:30:00 → 2027-05-03T07:20:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT7H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
- segment_014: MUC → LHR; 2027-05-03T08:50:00 → 2027-05-03T09:55:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT2H5M.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1000", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 8. `off_034mJQD9gnXkJc3EjMl9lt`

USD 5561.58 total for 2 traveler(s); 1 connection(s); duration 665 minutes.
Details: ok; pre-detail fare: 5561.77; expiry: 2026-10-26T00:21:28.000000Z.

- segment_015: JFK → BRU; 2027-05-02T18:10:00 → 2027-05-03T07:40:00; marketing SN (Brussels Airlines), operating SN (Brussels Airlines); segment duration PT7H30M.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
- segment_016: BRU → LHR; 2027-05-03T09:55:00 → 2027-05-03T10:15:00; marketing SN (Brussels Airlines), operating SN (Brussels Airlines); segment duration PT1H20M.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.

Paid checked-bag services: 
- service_005: USD 189.89; passengers passenger_001; segments segment_015, segment_016; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_006: USD 189.89; passengers passenger_002; segments segment_015, segment_016; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1000", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 9. `off_034mJQD9gnXkJc3EjMl9lv`

USD 5598.22 total for 2 traveler(s); 1 connection(s); duration 710 minutes.
Details: ok; pre-detail fare: 5598.41; expiry: 2026-10-26T00:21:29.000000Z.

- segment_019: JFK → FRA; 2027-05-02T21:50:00 → 2027-05-03T11:45:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT7H55M.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
- segment_020: FRA → LHR; 2027-05-03T14:00:00 → 2027-05-03T14:40:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H40M.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1000", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 10. `off_034mJQD9gnXkJc3EjMl9lw`

USD 5609.72 total for 2 traveler(s); 2 connection(s); duration 960 minutes.
Details: ok; pre-detail fare: 5609.91; expiry: 2026-10-26T00:21:30.000000Z.

- segment_021: JFK → GVA; 2027-05-02T19:25:00 → 2027-05-03T09:15:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT7H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
- segment_022: GVA → ZRH; 2027-05-03T11:00:00 → 2027-05-03T12:00:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
- segment_023: ZRH → LHR; 2027-05-03T15:35:00 → 2027-05-03T16:25:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1000", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 11. `off_034mJQD9gnXkJc3EjMl9m0`

USD 6201.05 total for 2 traveler(s); 1 connection(s); duration 640 minutes.
Details: ok; pre-detail fare: 6202.36; expiry: 2026-10-26T00:21:31.000000Z.

- segment_030: JFK → ZRH; 2027-05-02T16:15:00 → 2027-05-03T06:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT7H55M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
- segment_031: ZRH → LHR; 2027-05-03T07:05:00 → 2027-05-03T07:55:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 12. `off_034mJQD9gnXkJc3EjMl9lx`

USD 6201.05 total for 2 traveler(s); 1 connection(s); duration 895 minutes.
Details: ok; pre-detail fare: 6202.36; expiry: 2026-10-26T00:21:33.000000Z.

- segment_024: JFK → ZRH; 2027-05-02T20:30:00 → 2027-05-03T10:25:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT7H55M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
- segment_025: ZRH → LHR; 2027-05-03T15:35:00 → 2027-05-03T16:25:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 13. `off_034mJQD9gnXkJc3EjMl9m3`

USD 6233.68 total for 2 traveler(s); 1 connection(s); duration 795 minutes.
Details: ok; pre-detail fare: 6234.99; expiry: 2026-10-26T00:21:34.000000Z.

- segment_036: JFK → GVA; 2027-05-02T19:25:00 → 2027-05-03T09:15:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT7H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
- segment_037: GVA → LHR; 2027-05-03T12:55:00 → 2027-05-03T13:40:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H45M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 14. `off_034mJQD9gnXkJc3EjMl9m5`

USD 6267.64 total for 2 traveler(s); 2 connection(s); duration 960 minutes.
Details: ok; pre-detail fare: 6268.95; expiry: 2026-10-26T00:21:35.000000Z.

- segment_040: JFK → GVA; 2027-05-02T19:25:00 → 2027-05-03T09:15:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT7H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
- segment_041: GVA → ZRH; 2027-05-03T11:00:00 → 2027-05-03T12:00:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
- segment_042: ZRH → LHR; 2027-05-03T15:35:00 → 2027-05-03T16:25:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 15. `off_034mJQD9gnXkJc3EjMl9m8`

USD 6441.75 total for 2 traveler(s); 1 connection(s); duration 845 minutes.
Details: ok; pre-detail fare: 6442.02; expiry: 2026-10-26T00:21:36.000000Z.

- segment_047: JFK → ZRH; 2027-05-02T16:15:00 → 2027-05-03T06:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT7H55M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO50TFF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO50TFF.
- segment_048: ZRH → LHR; 2027-05-03T10:30:00 → 2027-05-03T11:20:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO50TFF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO50TFF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}}

### 16. `off_034mJQD9gnXkJc3EjMl9mC`

USD 6474.38 total for 2 traveler(s); 1 connection(s); duration 795 minutes.
Details: ok; pre-detail fare: 6474.65; expiry: 2026-10-26T00:21:37.000000Z.

- segment_055: JFK → GVA; 2027-05-02T19:25:00 → 2027-05-03T09:15:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT7H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO50TFF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO50TFF.
- segment_056: GVA → LHR; 2027-05-03T12:55:00 → 2027-05-03T13:40:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H45M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO50TFF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO50TFF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}}

### 17. `off_034mJQD9gnXkJc3EjMl9mI`

USD 9038.67 total for 2 traveler(s); 1 connection(s); duration 640 minutes.
Details: ok; pre-detail fare: 9038.27; expiry: 2026-10-26T00:21:39.000000Z.

- segment_068: JFK → ZRH; 2027-05-02T16:15:00 → 2027-05-03T06:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT7H55M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
- segment_069: ZRH → LHR; 2027-05-03T07:05:00 → 2027-05-03T07:55:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 18. `off_034mJQD9gnXkJc3EjMl9mF`

USD 9038.67 total for 2 traveler(s); 1 connection(s); duration 895 minutes.
Details: ok; pre-detail fare: 9038.27; expiry: 2026-10-26T00:21:41.000000Z.

- segment_062: JFK → ZRH; 2027-05-02T20:30:00 → 2027-05-03T10:25:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT7H55M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
- segment_063: ZRH → LHR; 2027-05-03T15:35:00 → 2027-05-03T16:25:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 19. `off_034mJQD9gnXkJc3EjMl9mM`

USD 9093.77 total for 2 traveler(s); 1 connection(s); duration 710 minutes.
Details: ok; pre-detail fare: 9093.36; expiry: 2026-10-26T00:21:42.000000Z.

- segment_076: JFK → FRA; 2027-05-02T21:50:00 → 2027-05-03T11:45:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT7H55M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
- segment_077: FRA → LHR; 2027-05-03T14:00:00 → 2027-05-03T14:40:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H40M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 20. `off_034mJQD9gnXkJc3EjMl9mN`

USD 9105.27 total for 2 traveler(s); 2 connection(s); duration 960 minutes.
Details: ok; pre-detail fare: 9104.87; expiry: 2026-10-26T00:21:44.000000Z.

- segment_078: JFK → GVA; 2027-05-02T19:25:00 → 2027-05-03T09:15:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT7H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
- segment_079: GVA → ZRH; 2027-05-03T11:00:00 → 2027-05-03T12:00:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
- segment_080: ZRH → LHR; 2027-05-03T15:35:00 → 2027-05-03T16:25:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}


## search-13-detailed: JFK → LHR, 2027-05-02

Travelers: 2. Environment: test. Captured: 2026-10-25T23:51:45.331784+00:00. Candidate hash: `9dc81ecdfad25b2c517944de5ddbb8beb5e6145047fc1b039201140de50b4be3`.

Traveler: Fly business. Nonstop only. Only use operating airline(s) Iberia (IB). I require 1 checked bag(s) included per traveler. Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. Prioritize the lowest total cost; airline preference is only a tie-breaker. Depart no earlier than 00:00; arrive by 13:59 local time on the listed arrival date.

Translated preferences:

```json
{
  "cabin_class": "business",
  "max_connections": 0,
  "departure_time_from": "00:00",
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": "13:59",
  "required_airline_iata_codes": [
    "IB"
  ],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [],
  "checked_bags_per_traveler": 1,
  "require_included_checked_bags": true,
  "requirements": "Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. Prioritize the lowest total cost; airline preference is only a tie-breaker. The arrival cutoff applies to the local arrival date shown in the itinerary.",
  "summary": "business; maximum 0 connection(s); 1 checked bag(s) per traveler"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJQBBk2udRODCrH0vTc`

USD 2641.78 total for 2 traveler(s); 0 connection(s); duration 478 minutes.
Details: ok; pre-detail fare: 2641.78; expiry: 2026-10-26T00:21:22.043657Z.

- segment_001: JFK → LHR; 2027-05-02T00:46:00 → 2027-05-02T13:44:00; marketing IB (Iberia), operating IB (Iberia); segment duration PT7H58M.
  - passenger_001: cabin business (Business); checked bags 1; fare basis J20LGTN2.
  - passenger_002: cabin business (Business); checked bags 1; fare basis J20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 2. `off_034mJQBBk2udRODCrGrqrY`

USD 2734.02 total for 2 traveler(s); 0 connection(s); duration 478 minutes.
Details: ok; pre-detail fare: 2734.02; expiry: 2026-10-26T00:21:22.042849Z.

- segment_002: JFK → LHR; 2027-05-02T00:46:00 → 2027-05-02T13:44:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT7H58M.
  - passenger_001: cabin business (Business); checked bags 1; fare basis J20LGTN2.
  - passenger_002: cabin business (Business); checked bags 1; fare basis J20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_002: USD 20.00; passengers passenger_002; segments segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "460.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 3. `off_034mJQBBk2udRODCrGz08O`

USD 2736.20 total for 2 traveler(s); 0 connection(s); duration 478 minutes.
Details: ok; pre-detail fare: 2736.20; expiry: 2026-10-26T00:21:22.043215Z.

- segment_003: JFK → LHR; 2027-05-02T00:46:00 → 2027-05-02T13:44:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT7H58M.
  - passenger_001: cabin business (Business); checked bags 1; fare basis J20LGTN2.
  - passenger_002: cabin business (Business); checked bags 1; fare basis J20LGTN2.

Paid checked-bag services: 
- service_003: USD 20.00; passengers passenger_001; segments segment_003; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_004: USD 20.00; passengers passenger_002; segments segment_003; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "460.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "460.00", "penalty_currency": "USD"}}

### 4. `off_034mJQBC2B3Luf2vJnoQwi`

USD 2823.28 total for 2 traveler(s); 0 connection(s); duration 478 minutes.
Details: ok; pre-detail fare: 2823.28; expiry: 2026-10-26T00:21:22.046736Z.

- segment_004: JFK → LHR; 2027-05-02T00:46:00 → 2027-05-02T13:44:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT7H58M.
  - passenger_001: cabin business (Business); checked bags 1; fare basis J20LGTN2.
  - passenger_002: cabin business (Business); checked bags 1; fare basis J20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "480.00", "penalty_currency": "USD"}}

### 5. `off_034mJQD9gnXkJc3EjMl9lr`

USD 5543.13 total for 2 traveler(s); 1 connection(s); duration 640 minutes.
Details: ok; pre-detail fare: 5543.31; expiry: 2026-10-26T00:21:24.000000Z.

- segment_011: JFK → ZRH; 2027-05-02T16:15:00 → 2027-05-03T06:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT7H55M.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
- segment_012: ZRH → LHR; 2027-05-03T07:05:00 → 2027-05-03T07:55:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1000", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 6. `off_034mJQD9gnXkJc3EjMl9lp`

USD 5543.13 total for 2 traveler(s); 1 connection(s); duration 690 minutes.
Details: ok; pre-detail fare: 5543.31; expiry: 2026-10-26T00:21:25.000000Z.

- segment_007: JFK → ZRH; 2027-05-02T20:30:00 → 2027-05-03T10:25:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT7H55M.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
- segment_008: ZRH → LHR; 2027-05-03T12:05:00 → 2027-05-03T13:00:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H55M.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1000", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 7. `off_034mJQD9gnXkJc3EjMl9ls`

USD 5556.77 total for 2 traveler(s); 1 connection(s); duration 685 minutes.
Details: ok; pre-detail fare: 5556.95; expiry: 2026-10-26T00:21:27.000000Z.

- segment_013: JFK → MUC; 2027-05-02T17:30:00 → 2027-05-03T07:20:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT7H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
- segment_014: MUC → LHR; 2027-05-03T08:50:00 → 2027-05-03T09:55:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT2H5M.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1000", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 8. `off_034mJQD9gnXkJc3EjMl9lt`

USD 5561.58 total for 2 traveler(s); 1 connection(s); duration 665 minutes.
Details: ok; pre-detail fare: 5561.77; expiry: 2026-10-26T00:21:28.000000Z.

- segment_015: JFK → BRU; 2027-05-02T18:10:00 → 2027-05-03T07:40:00; marketing SN (Brussels Airlines), operating SN (Brussels Airlines); segment duration PT7H30M.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
- segment_016: BRU → LHR; 2027-05-03T09:55:00 → 2027-05-03T10:15:00; marketing SN (Brussels Airlines), operating SN (Brussels Airlines); segment duration PT1H20M.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.

Paid checked-bag services: 
- service_005: USD 189.89; passengers passenger_001; segments segment_015, segment_016; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_006: USD 189.89; passengers passenger_002; segments segment_015, segment_016; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1000", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 9. `off_034mJQD9gnXkJc3EjMl9lv`

USD 5598.22 total for 2 traveler(s); 1 connection(s); duration 710 minutes.
Details: ok; pre-detail fare: 5598.41; expiry: 2026-10-26T00:21:29.000000Z.

- segment_019: JFK → FRA; 2027-05-02T21:50:00 → 2027-05-03T11:45:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT7H55M.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
- segment_020: FRA → LHR; 2027-05-03T14:00:00 → 2027-05-03T14:40:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H40M.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1000", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 10. `off_034mJQD9gnXkJc3EjMl9lw`

USD 5609.72 total for 2 traveler(s); 2 connection(s); duration 960 minutes.
Details: ok; pre-detail fare: 5609.91; expiry: 2026-10-26T00:21:30.000000Z.

- segment_021: JFK → GVA; 2027-05-02T19:25:00 → 2027-05-03T09:15:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT7H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
- segment_022: GVA → ZRH; 2027-05-03T11:00:00 → 2027-05-03T12:00:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
- segment_023: ZRH → LHR; 2027-05-03T15:35:00 → 2027-05-03T16:25:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.
  - passenger_001: cabin business (BUSINESS); checked bags 1; fare basis PLO50TBZ.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1000", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 11. `off_034mJQD9gnXkJc3EjMl9m0`

USD 6201.05 total for 2 traveler(s); 1 connection(s); duration 640 minutes.
Details: ok; pre-detail fare: 6202.36; expiry: 2026-10-26T00:21:31.000000Z.

- segment_030: JFK → ZRH; 2027-05-02T16:15:00 → 2027-05-03T06:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT7H55M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
- segment_031: ZRH → LHR; 2027-05-03T07:05:00 → 2027-05-03T07:55:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 12. `off_034mJQD9gnXkJc3EjMl9lx`

USD 6201.05 total for 2 traveler(s); 1 connection(s); duration 895 minutes.
Details: ok; pre-detail fare: 6202.36; expiry: 2026-10-26T00:21:33.000000Z.

- segment_024: JFK → ZRH; 2027-05-02T20:30:00 → 2027-05-03T10:25:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT7H55M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
- segment_025: ZRH → LHR; 2027-05-03T15:35:00 → 2027-05-03T16:25:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 13. `off_034mJQD9gnXkJc3EjMl9m3`

USD 6233.68 total for 2 traveler(s); 1 connection(s); duration 795 minutes.
Details: ok; pre-detail fare: 6234.99; expiry: 2026-10-26T00:21:34.000000Z.

- segment_036: JFK → GVA; 2027-05-02T19:25:00 → 2027-05-03T09:15:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT7H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
- segment_037: GVA → LHR; 2027-05-03T12:55:00 → 2027-05-03T13:40:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H45M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 14. `off_034mJQD9gnXkJc3EjMl9m5`

USD 6267.64 total for 2 traveler(s); 2 connection(s); duration 960 minutes.
Details: ok; pre-detail fare: 6268.95; expiry: 2026-10-26T00:21:35.000000Z.

- segment_040: JFK → GVA; 2027-05-02T19:25:00 → 2027-05-03T09:15:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT7H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
- segment_041: GVA → ZRH; 2027-05-03T11:00:00 → 2027-05-03T12:00:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
- segment_042: ZRH → LHR; 2027-05-03T15:35:00 → 2027-05-03T16:25:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO5RGOW.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 15. `off_034mJQD9gnXkJc3EjMl9m8`

USD 6441.75 total for 2 traveler(s); 1 connection(s); duration 845 minutes.
Details: ok; pre-detail fare: 6442.02; expiry: 2026-10-26T00:21:36.000000Z.

- segment_047: JFK → ZRH; 2027-05-02T16:15:00 → 2027-05-03T06:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT7H55M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO50TFF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO50TFF.
- segment_048: ZRH → LHR; 2027-05-03T10:30:00 → 2027-05-03T11:20:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO50TFF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO50TFF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}}

### 16. `off_034mJQD9gnXkJc3EjMl9mC`

USD 6474.38 total for 2 traveler(s); 1 connection(s); duration 795 minutes.
Details: ok; pre-detail fare: 6474.65; expiry: 2026-10-26T00:21:37.000000Z.

- segment_055: JFK → GVA; 2027-05-02T19:25:00 → 2027-05-03T09:15:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT7H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO50TFF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO50TFF.
- segment_056: GVA → LHR; 2027-05-03T12:55:00 → 2027-05-03T13:40:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H45M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis PLO50TFF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis PLO50TFF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}}

### 17. `off_034mJQD9gnXkJc3EjMl9mI`

USD 9038.67 total for 2 traveler(s); 1 connection(s); duration 640 minutes.
Details: ok; pre-detail fare: 9038.27; expiry: 2026-10-26T00:21:39.000000Z.

- segment_068: JFK → ZRH; 2027-05-02T16:15:00 → 2027-05-03T06:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT7H55M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
- segment_069: ZRH → LHR; 2027-05-03T07:05:00 → 2027-05-03T07:55:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 18. `off_034mJQD9gnXkJc3EjMl9mF`

USD 9038.67 total for 2 traveler(s); 1 connection(s); duration 895 minutes.
Details: ok; pre-detail fare: 9038.27; expiry: 2026-10-26T00:21:41.000000Z.

- segment_062: JFK → ZRH; 2027-05-02T20:30:00 → 2027-05-03T10:25:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT7H55M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
- segment_063: ZRH → LHR; 2027-05-03T15:35:00 → 2027-05-03T16:25:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 19. `off_034mJQD9gnXkJc3EjMl9mM`

USD 9093.77 total for 2 traveler(s); 1 connection(s); duration 710 minutes.
Details: ok; pre-detail fare: 9093.36; expiry: 2026-10-26T00:21:42.000000Z.

- segment_076: JFK → FRA; 2027-05-02T21:50:00 → 2027-05-03T11:45:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT7H55M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
- segment_077: FRA → LHR; 2027-05-03T14:00:00 → 2027-05-03T14:40:00; marketing LH (Lufthansa), operating LH (Lufthansa); segment duration PT1H40M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 20. `off_034mJQD9gnXkJc3EjMl9mN`

USD 9105.27 total for 2 traveler(s); 2 connection(s); duration 960 minutes.
Details: ok; pre-detail fare: 9104.87; expiry: 2026-10-26T00:21:44.000000Z.

- segment_078: JFK → GVA; 2027-05-02T19:25:00 → 2027-05-03T09:15:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT7H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
- segment_079: GVA → ZRH; 2027-05-03T11:00:00 → 2027-05-03T12:00:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
- segment_080: ZRH → LHR; 2027-05-03T15:35:00 → 2027-05-03T16:25:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H50M.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis DLO80TNF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}


## search-14-moderate: LAX → SYD, 2027-05-16

Travelers: 3. Environment: test. Captured: 2026-10-25T23:52:13.592958+00:00. Candidate hash: `e6b4b18369773edcda13deb69f62a3a0166956500e9e4762ed6001e9962258b3`.

Traveler: Fly business. Up to 2 connection(s) are acceptable. Prefer operating airline(s) Singapore Airlines (SQ). I need 1 checked bag(s) per traveler. Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. I would pay up to USD 75 more per traveler to shorten the trip by at least two hours; otherwise prioritize cost.

Translated preferences:

```json
{
  "cabin_class": "business",
  "max_connections": 2,
  "departure_time_from": null,
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": null,
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [
    "SQ"
  ],
  "checked_bags_per_traveler": 1,
  "require_included_checked_bags": false,
  "requirements": "Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. I would pay up to USD 75 more per traveler to shorten the trip by at least two hours; otherwise prioritize cost.",
  "summary": "business; maximum 2 connection(s); 1 checked bag(s) per traveler"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJQm5VCq0qTk4QCBEZc`

USD 8482.47 total for 3 traveler(s); 0 connection(s); duration 999 minutes.
Details: ok; pre-detail fare: 8482.47; expiry: 2026-10-26T00:21:45.512062Z.

- segment_001: LAX → SYD; 2027-05-16T11:36:00 → 2027-05-17T21:15:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT16H39M.
  - passenger_001: cabin business (Business); checked bags 1; fare basis J20LGTN2.
  - passenger_002: cabin business (Business); checked bags 1; fare basis J20LGTN2.
  - passenger_003: cabin business (Business); checked bags 1; fare basis J20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_001; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_002: USD 20.00; passengers passenger_002; segments segment_001; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_003: USD 20.00; passengers passenger_003; segments segment_001; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "1440.00", "penalty_currency": "USD"}}

### 2. `off_034mJQm5nKyjJkZmsiwGbQ`

USD 8487.93 total for 3 traveler(s); 0 connection(s); duration 999 minutes.
Details: ok; pre-detail fare: 8487.93; expiry: 2026-10-26T00:21:45.515277Z.

- segment_002: LAX → SYD; 2027-05-16T11:36:00 → 2027-05-17T21:15:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT16H39M.
  - passenger_001: cabin business (Business); checked bags 1; fare basis J20LGTN2.
  - passenger_002: cabin business (Business); checked bags 1; fare basis J20LGTN2.
  - passenger_003: cabin business (Business); checked bags 1; fare basis J20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1440.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 3. `off_034mJQm5VCq0qTk4QC4MLo`

USD 9203.70 total for 3 traveler(s); 0 connection(s); duration 999 minutes.
Details: ok; pre-detail fare: 9203.70; expiry: 2026-10-26T00:21:45.510985Z.

- segment_003: LAX → SYD; 2027-05-16T11:36:00 → 2027-05-17T21:15:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT16H39M.
  - passenger_001: cabin business (Business); checked bags 1; fare basis J20LGTN2.
  - passenger_002: cabin business (Business); checked bags 1; fare basis J20LGTN2.
  - passenger_003: cabin business (Business); checked bags 1; fare basis J20LGTN2.

Paid checked-bag services: 
- service_004: USD 20.00; passengers passenger_001; segments segment_003; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_005: USD 20.00; passengers passenger_002; segments segment_003; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_006: USD 20.00; passengers passenger_003; segments segment_003; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 4. `off_034mJQpwQTi2ZJEwLOWSsS`

USD 11555.94 total for 3 traveler(s); 1 connection(s); duration 2445 minutes.
Details: ok; pre-detail fare: 11555.94; expiry: 2026-10-26T00:51:49.935601Z.

- segment_004: LGB → HNL; 2027-05-16T09:05:00 → 2027-05-16T12:10:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT6H5M.
  - passenger_001: cabin first (First); checked bags 2; fare basis CCFUODJA.
  - passenger_002: cabin first (First); checked bags 2; fare basis CCFUODJA.
  - passenger_003: cabin first (First); checked bags 2; fare basis CCFUODJA.
- segment_005: HNL → SYD; 2027-05-17T12:10:00 → 2027-05-18T18:50:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT10H40M.
  - passenger_001: cabin business (Business); checked bags 2; fare basis CCFUODJA.
  - passenger_002: cabin business (Business); checked bags 2; fare basis CCFUODJA.
  - passenger_003: cabin business (Business); checked bags 2; fare basis CCFUODJA.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 5. `off_034mJQoR2Y8z8bXHPWJv0L`

USD 22637.48 total for 3 traveler(s); 1 connection(s); duration 1725 minutes.
Details: ok; pre-detail fare: 22637.48; expiry: 2026-10-26T00:51:51.997722Z.

- segment_008: LAX → SIN; 2027-05-16T23:30:00 → 2027-05-18T07:40:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT17H10M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
- segment_009: SIN → WSI; 2027-05-18T11:35:00 → 2027-05-18T21:15:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H40M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "900", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "2100", "penalty_currency": "USD"}}

### 6. `off_034mJQoR2Y8z8bXHPWJv0K`

USD 22637.48 total for 3 traveler(s); 1 connection(s); duration 1880 minutes.
Details: ok; pre-detail fare: 22637.48; expiry: 2026-10-26T00:51:53.880609Z.

- segment_006: LAX → SIN; 2027-05-16T20:55:00 → 2027-05-18T05:15:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT17H20M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
- segment_007: SIN → WSI; 2027-05-18T11:35:00 → 2027-05-18T21:15:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H40M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "900", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "2100", "penalty_currency": "USD"}}

### 7. `off_034mJQoR2Y8z8bXHPWJv0S`

USD 22647.00 total for 3 traveler(s); 1 connection(s); duration 1610 minutes.
Details: ok; pre-detail fare: 22647.00; expiry: 2026-10-26T00:51:56.214183Z.

- segment_022: LAX → SIN; 2027-05-16T20:55:00 → 2027-05-18T05:15:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT17H20M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
- segment_023: SIN → SYD; 2027-05-18T07:15:00 → 2027-05-18T16:45:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H30M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "900", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "2100", "penalty_currency": "USD"}}

### 8. `off_034mJQoR2Y8z8bXHPWJv0Q`

USD 22647.00 total for 3 traveler(s); 1 connection(s); duration 2255 minutes.
Details: ok; pre-detail fare: 22647.00; expiry: 2026-10-26T00:51:57.972189Z.

- segment_018: LAX → SIN; 2027-05-16T23:30:00 → 2027-05-18T07:40:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT17H10M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
- segment_019: SIN → SYD; 2027-05-18T20:25:00 → 2027-05-19T06:05:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H40M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "900", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "2100", "penalty_currency": "USD"}}

### 9. `off_034mJQoR2Y8z8bXHPWJv0O`

USD 22647.00 total for 3 traveler(s); 1 connection(s); duration 2515 minutes.
Details: ok; pre-detail fare: 22647.00; expiry: 2026-10-26T00:51:59.162307Z.

- segment_014: LAX → SIN; 2027-05-16T23:30:00 → 2027-05-18T07:40:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT17H10M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
- segment_015: SIN → SYD; 2027-05-19T00:45:00 → 2027-05-19T10:25:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H40M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "900", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "2100", "penalty_currency": "USD"}}

### 10. `off_034mJQoR2Y8z8bXHPWJv0M`

USD 22647.00 total for 3 traveler(s); 1 connection(s); duration 2895 minutes.
Details: ok; pre-detail fare: 22647.00; expiry: 2026-10-26T00:52:01.300853Z.

- segment_010: LAX → SIN; 2027-05-16T23:30:00 → 2027-05-18T07:40:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT17H10M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
- segment_011: SIN → SYD; 2027-05-19T07:15:00 → 2027-05-19T16:45:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H30M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "900", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "2100", "penalty_currency": "USD"}}

### 11. `off_034mJQoR2Y8z8bXHPWJv0X`

USD 22684.14 total for 3 traveler(s); 1 connection(s); duration 2005 minutes.
Details: ok; pre-detail fare: 22684.14; expiry: 2026-10-26T00:52:02.506085Z.

- segment_032: LAX → SIN; 2027-05-16T14:20:00 → 2027-05-18T00:55:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT19H35M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USO1APO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USO1APO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USO1APO.
- segment_033: SIN → SYD; 2027-05-18T07:15:00 → 2027-05-18T16:45:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H30M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USO1APO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USO1APO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USO1APO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "900", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "2100", "penalty_currency": "USD"}}

### 12. `off_034mJQoR2Y8z8bXHPWJv0V`

USD 22684.14 total for 3 traveler(s); 1 connection(s); duration 2805 minutes.
Details: ok; pre-detail fare: 22684.14; expiry: 2026-10-26T00:52:03.656396Z.

- segment_028: LAX → SIN; 2027-05-16T14:20:00 → 2027-05-18T00:55:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT19H35M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USO1APO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USO1APO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USO1APO.
- segment_029: SIN → SYD; 2027-05-18T20:25:00 → 2027-05-19T06:05:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H40M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USO1APO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USO1APO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USO1APO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "900", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "2100", "penalty_currency": "USD"}}

### 13. `off_034mJQoR2Y8z8bXHPWJv0h`

USD 27950.35 total for 3 traveler(s); 1 connection(s); duration 1605 minutes.
Details: ok; pre-detail fare: 27950.35; expiry: 2026-10-26T00:52:04.841228Z.

- segment_052: LAX → SIN; 2027-05-16T23:30:00 → 2027-05-18T07:40:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT17H10M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
- segment_053: SIN → SYD; 2027-05-18T09:35:00 → 2027-05-18T19:15:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H40M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0", "penalty_currency": "AUD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "USD"}}

### 14. `off_034mJQoR2Y8z8bXHPWJv0f`

USD 27950.35 total for 3 traveler(s); 1 connection(s); duration 1760 minutes.
Details: ok; pre-detail fare: 27950.35; expiry: 2026-10-26T00:52:06.064005Z.

- segment_048: LAX → SIN; 2027-05-16T20:55:00 → 2027-05-18T05:15:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT17H20M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
- segment_049: SIN → SYD; 2027-05-18T09:35:00 → 2027-05-18T19:15:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H40M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0", "penalty_currency": "AUD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "USD"}}

### 15. `off_034mJQoR2Y8z8bXHPWJv0d`

USD 27950.35 total for 3 traveler(s); 1 connection(s); duration 2410 minutes.
Details: ok; pre-detail fare: 27950.35; expiry: 2026-10-26T00:52:07.395304Z.

- segment_044: LAX → SIN; 2027-05-16T20:55:00 → 2027-05-18T05:15:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT17H20M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
- segment_045: SIN → SYD; 2027-05-18T20:25:00 → 2027-05-19T06:05:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H40M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0", "penalty_currency": "AUD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "USD"}}

### 16. `off_034mJQoR2Y8z8bXHPWJv0b`

USD 27950.35 total for 3 traveler(s); 1 connection(s); duration 2670 minutes.
Details: ok; pre-detail fare: 27950.35; expiry: 2026-10-26T00:52:08.635370Z.

- segment_040: LAX → SIN; 2027-05-16T20:55:00 → 2027-05-18T05:15:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT17H20M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
- segment_041: SIN → SYD; 2027-05-19T00:45:00 → 2027-05-19T10:25:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H40M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0", "penalty_currency": "AUD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "USD"}}

### 17. `off_034mJQoR2Y8z8bXHPWJv0a`

USD 27950.35 total for 3 traveler(s); 1 connection(s); duration 2895 minutes.
Details: ok; pre-detail fare: 27950.35; expiry: 2026-10-26T00:52:09.816275Z.

- segment_038: LAX → SIN; 2027-05-16T23:30:00 → 2027-05-18T07:40:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT17H10M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
- segment_039: SIN → SYD; 2027-05-19T07:15:00 → 2027-05-19T16:45:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H30M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0", "penalty_currency": "AUD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "USD"}}

### 18. `off_034mJQoR2Y8z8bXHPWJv0l`

USD 27987.49 total for 3 traveler(s); 1 connection(s); duration 2005 minutes.
Details: ok; pre-detail fare: 27987.49; expiry: 2026-10-26T00:52:11.119427Z.

- segment_060: LAX → SIN; 2027-05-16T14:20:00 → 2027-05-18T00:55:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT19H35M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USO1APO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USO1APO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USO1APO.
- segment_061: SIN → SYD; 2027-05-18T07:15:00 → 2027-05-18T16:45:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H30M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USO1APO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USO1APO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USO1APO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0", "penalty_currency": "AUD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "USD"}}

### 19. `off_034mJQoR2Y8z8bXHPWJv0j`

USD 27987.49 total for 3 traveler(s); 1 connection(s); duration 2805 minutes.
Details: ok; pre-detail fare: 27987.49; expiry: 2026-10-26T00:52:12.373598Z.

- segment_056: LAX → SIN; 2027-05-16T14:20:00 → 2027-05-18T00:55:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT19H35M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USO1APO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USO1APO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USO1APO.
- segment_057: SIN → SYD; 2027-05-18T20:25:00 → 2027-05-19T06:05:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H40M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USO1APO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USO1APO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USO1APO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0", "penalty_currency": "AUD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "USD"}}

### 20. `off_034mJQpwQTi2ZJEwLOWSsT`

USD 37096.50 total for 3 traveler(s); 0 connection(s); duration 910 minutes.
Details: ok; pre-detail fare: 37096.50; expiry: 2026-10-26T00:52:13.482382Z.

- segment_062: LAX → SYD; 2027-05-16T22:55:00 → 2027-05-18T07:05:00; marketing AS (Alaska Airlines), operating AA (American Airlines); segment duration PT15H10M.
  - passenger_001: cabin business (Business); checked bags 2; fare basis CNX0OVN5.
  - passenger_002: cabin business (Business); checked bags 2; fare basis CNX0OVN5.
  - passenger_003: cabin business (Business); checked bags 2; fare basis CNX0OVN5.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}


## search-14-detailed: LAX → SYD, 2027-05-16

Travelers: 3. Environment: test. Captured: 2026-10-25T23:52:13.592958+00:00. Candidate hash: `e6b4b18369773edcda13deb69f62a3a0166956500e9e4762ed6001e9962258b3`.

Traveler: Fly business. Up to 2 connection(s) are acceptable. Prefer operating airline(s) Singapore Airlines (SQ). I need 1 checked bag(s) per traveler. Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. I would pay up to USD 75 more per traveler to shorten the trip by at least two hours; otherwise prioritize cost. Exclude operating airline AA. Depart no earlier than 23:00; arrive by 16:59 local time on the listed arrival date.

Translated preferences:

```json
{
  "cabin_class": "business",
  "max_connections": 2,
  "departure_time_from": "23:00",
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": "16:59",
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [
    "AA"
  ],
  "preferred_airline_iata_codes": [
    "SQ"
  ],
  "checked_bags_per_traveler": 1,
  "require_included_checked_bags": false,
  "requirements": "Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. I would pay up to USD 75 more per traveler to shorten the trip by at least two hours; otherwise prioritize cost. The arrival cutoff applies to the local arrival date shown in the itinerary.",
  "summary": "business; maximum 2 connection(s); 1 checked bag(s) per traveler"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJQm5VCq0qTk4QCBEZc`

USD 8482.47 total for 3 traveler(s); 0 connection(s); duration 999 minutes.
Details: ok; pre-detail fare: 8482.47; expiry: 2026-10-26T00:21:45.512062Z.

- segment_001: LAX → SYD; 2027-05-16T11:36:00 → 2027-05-17T21:15:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT16H39M.
  - passenger_001: cabin business (Business); checked bags 1; fare basis J20LGTN2.
  - passenger_002: cabin business (Business); checked bags 1; fare basis J20LGTN2.
  - passenger_003: cabin business (Business); checked bags 1; fare basis J20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_001; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_002: USD 20.00; passengers passenger_002; segments segment_001; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_003: USD 20.00; passengers passenger_003; segments segment_001; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "1440.00", "penalty_currency": "USD"}}

### 2. `off_034mJQm5nKyjJkZmsiwGbQ`

USD 8487.93 total for 3 traveler(s); 0 connection(s); duration 999 minutes.
Details: ok; pre-detail fare: 8487.93; expiry: 2026-10-26T00:21:45.515277Z.

- segment_002: LAX → SYD; 2027-05-16T11:36:00 → 2027-05-17T21:15:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT16H39M.
  - passenger_001: cabin business (Business); checked bags 1; fare basis J20LGTN2.
  - passenger_002: cabin business (Business); checked bags 1; fare basis J20LGTN2.
  - passenger_003: cabin business (Business); checked bags 1; fare basis J20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1440.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 3. `off_034mJQm5VCq0qTk4QC4MLo`

USD 9203.70 total for 3 traveler(s); 0 connection(s); duration 999 minutes.
Details: ok; pre-detail fare: 9203.70; expiry: 2026-10-26T00:21:45.510985Z.

- segment_003: LAX → SYD; 2027-05-16T11:36:00 → 2027-05-17T21:15:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT16H39M.
  - passenger_001: cabin business (Business); checked bags 1; fare basis J20LGTN2.
  - passenger_002: cabin business (Business); checked bags 1; fare basis J20LGTN2.
  - passenger_003: cabin business (Business); checked bags 1; fare basis J20LGTN2.

Paid checked-bag services: 
- service_004: USD 20.00; passengers passenger_001; segments segment_003; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_005: USD 20.00; passengers passenger_002; segments segment_003; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_006: USD 20.00; passengers passenger_003; segments segment_003; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 4. `off_034mJQpwQTi2ZJEwLOWSsS`

USD 11555.94 total for 3 traveler(s); 1 connection(s); duration 2445 minutes.
Details: ok; pre-detail fare: 11555.94; expiry: 2026-10-26T00:51:49.935601Z.

- segment_004: LGB → HNL; 2027-05-16T09:05:00 → 2027-05-16T12:10:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT6H5M.
  - passenger_001: cabin first (First); checked bags 2; fare basis CCFUODJA.
  - passenger_002: cabin first (First); checked bags 2; fare basis CCFUODJA.
  - passenger_003: cabin first (First); checked bags 2; fare basis CCFUODJA.
- segment_005: HNL → SYD; 2027-05-17T12:10:00 → 2027-05-18T18:50:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT10H40M.
  - passenger_001: cabin business (Business); checked bags 2; fare basis CCFUODJA.
  - passenger_002: cabin business (Business); checked bags 2; fare basis CCFUODJA.
  - passenger_003: cabin business (Business); checked bags 2; fare basis CCFUODJA.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}

### 5. `off_034mJQoR2Y8z8bXHPWJv0L`

USD 22637.48 total for 3 traveler(s); 1 connection(s); duration 1725 minutes.
Details: ok; pre-detail fare: 22637.48; expiry: 2026-10-26T00:51:51.997722Z.

- segment_008: LAX → SIN; 2027-05-16T23:30:00 → 2027-05-18T07:40:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT17H10M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
- segment_009: SIN → WSI; 2027-05-18T11:35:00 → 2027-05-18T21:15:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H40M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "900", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "2100", "penalty_currency": "USD"}}

### 6. `off_034mJQoR2Y8z8bXHPWJv0K`

USD 22637.48 total for 3 traveler(s); 1 connection(s); duration 1880 minutes.
Details: ok; pre-detail fare: 22637.48; expiry: 2026-10-26T00:51:53.880609Z.

- segment_006: LAX → SIN; 2027-05-16T20:55:00 → 2027-05-18T05:15:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT17H20M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
- segment_007: SIN → WSI; 2027-05-18T11:35:00 → 2027-05-18T21:15:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H40M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "900", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "2100", "penalty_currency": "USD"}}

### 7. `off_034mJQoR2Y8z8bXHPWJv0S`

USD 22647.00 total for 3 traveler(s); 1 connection(s); duration 1610 minutes.
Details: ok; pre-detail fare: 22647.00; expiry: 2026-10-26T00:51:56.214183Z.

- segment_022: LAX → SIN; 2027-05-16T20:55:00 → 2027-05-18T05:15:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT17H20M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
- segment_023: SIN → SYD; 2027-05-18T07:15:00 → 2027-05-18T16:45:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H30M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "900", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "2100", "penalty_currency": "USD"}}

### 8. `off_034mJQoR2Y8z8bXHPWJv0Q`

USD 22647.00 total for 3 traveler(s); 1 connection(s); duration 2255 minutes.
Details: ok; pre-detail fare: 22647.00; expiry: 2026-10-26T00:51:57.972189Z.

- segment_018: LAX → SIN; 2027-05-16T23:30:00 → 2027-05-18T07:40:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT17H10M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
- segment_019: SIN → SYD; 2027-05-18T20:25:00 → 2027-05-19T06:05:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H40M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "900", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "2100", "penalty_currency": "USD"}}

### 9. `off_034mJQoR2Y8z8bXHPWJv0O`

USD 22647.00 total for 3 traveler(s); 1 connection(s); duration 2515 minutes.
Details: ok; pre-detail fare: 22647.00; expiry: 2026-10-26T00:51:59.162307Z.

- segment_014: LAX → SIN; 2027-05-16T23:30:00 → 2027-05-18T07:40:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT17H10M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
- segment_015: SIN → SYD; 2027-05-19T00:45:00 → 2027-05-19T10:25:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H40M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "900", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "2100", "penalty_currency": "USD"}}

### 10. `off_034mJQoR2Y8z8bXHPWJv0M`

USD 22647.00 total for 3 traveler(s); 1 connection(s); duration 2895 minutes.
Details: ok; pre-detail fare: 22647.00; expiry: 2026-10-26T00:52:01.300853Z.

- segment_010: LAX → SIN; 2027-05-16T23:30:00 → 2027-05-18T07:40:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT17H10M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
- segment_011: SIN → SYD; 2027-05-19T07:15:00 → 2027-05-19T16:45:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H30M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USOAAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "900", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "2100", "penalty_currency": "USD"}}

### 11. `off_034mJQoR2Y8z8bXHPWJv0X`

USD 22684.14 total for 3 traveler(s); 1 connection(s); duration 2005 minutes.
Details: ok; pre-detail fare: 22684.14; expiry: 2026-10-26T00:52:02.506085Z.

- segment_032: LAX → SIN; 2027-05-16T14:20:00 → 2027-05-18T00:55:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT19H35M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USO1APO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USO1APO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USO1APO.
- segment_033: SIN → SYD; 2027-05-18T07:15:00 → 2027-05-18T16:45:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H30M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USO1APO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USO1APO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USO1APO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "900", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "2100", "penalty_currency": "USD"}}

### 12. `off_034mJQoR2Y8z8bXHPWJv0V`

USD 22684.14 total for 3 traveler(s); 1 connection(s); duration 2805 minutes.
Details: ok; pre-detail fare: 22684.14; expiry: 2026-10-26T00:52:03.656396Z.

- segment_028: LAX → SIN; 2027-05-16T14:20:00 → 2027-05-18T00:55:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT19H35M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USO1APO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USO1APO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USO1APO.
- segment_029: SIN → SYD; 2027-05-18T20:25:00 → 2027-05-19T06:05:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H40M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis U14USO1APO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis U14USO1APO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis U14USO1APO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "900", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "2100", "penalty_currency": "USD"}}

### 13. `off_034mJQoR2Y8z8bXHPWJv0h`

USD 27950.35 total for 3 traveler(s); 1 connection(s); duration 1605 minutes.
Details: ok; pre-detail fare: 27950.35; expiry: 2026-10-26T00:52:04.841228Z.

- segment_052: LAX → SIN; 2027-05-16T23:30:00 → 2027-05-18T07:40:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT17H10M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
- segment_053: SIN → SYD; 2027-05-18T09:35:00 → 2027-05-18T19:15:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H40M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0", "penalty_currency": "AUD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "USD"}}

### 14. `off_034mJQoR2Y8z8bXHPWJv0f`

USD 27950.35 total for 3 traveler(s); 1 connection(s); duration 1760 minutes.
Details: ok; pre-detail fare: 27950.35; expiry: 2026-10-26T00:52:06.064005Z.

- segment_048: LAX → SIN; 2027-05-16T20:55:00 → 2027-05-18T05:15:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT17H20M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
- segment_049: SIN → SYD; 2027-05-18T09:35:00 → 2027-05-18T19:15:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H40M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0", "penalty_currency": "AUD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "USD"}}

### 15. `off_034mJQoR2Y8z8bXHPWJv0d`

USD 27950.35 total for 3 traveler(s); 1 connection(s); duration 2410 minutes.
Details: ok; pre-detail fare: 27950.35; expiry: 2026-10-26T00:52:07.395304Z.

- segment_044: LAX → SIN; 2027-05-16T20:55:00 → 2027-05-18T05:15:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT17H20M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
- segment_045: SIN → SYD; 2027-05-18T20:25:00 → 2027-05-19T06:05:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H40M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0", "penalty_currency": "AUD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "USD"}}

### 16. `off_034mJQoR2Y8z8bXHPWJv0b`

USD 27950.35 total for 3 traveler(s); 1 connection(s); duration 2670 minutes.
Details: ok; pre-detail fare: 27950.35; expiry: 2026-10-26T00:52:08.635370Z.

- segment_040: LAX → SIN; 2027-05-16T20:55:00 → 2027-05-18T05:15:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT17H20M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
- segment_041: SIN → SYD; 2027-05-19T00:45:00 → 2027-05-19T10:25:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H40M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0", "penalty_currency": "AUD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "USD"}}

### 17. `off_034mJQoR2Y8z8bXHPWJv0a`

USD 27950.35 total for 3 traveler(s); 1 connection(s); duration 2895 minutes.
Details: ok; pre-detail fare: 27950.35; expiry: 2026-10-26T00:52:09.816275Z.

- segment_038: LAX → SIN; 2027-05-16T23:30:00 → 2027-05-18T07:40:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT17H10M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
- segment_039: SIN → SYD; 2027-05-19T07:15:00 → 2027-05-19T16:45:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H30M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USOAAPO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0", "penalty_currency": "AUD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "USD"}}

### 18. `off_034mJQoR2Y8z8bXHPWJv0l`

USD 27987.49 total for 3 traveler(s); 1 connection(s); duration 2005 minutes.
Details: ok; pre-detail fare: 27987.49; expiry: 2026-10-26T00:52:11.119427Z.

- segment_060: LAX → SIN; 2027-05-16T14:20:00 → 2027-05-18T00:55:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT19H35M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USO1APO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USO1APO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USO1APO.
- segment_061: SIN → SYD; 2027-05-18T07:15:00 → 2027-05-18T16:45:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H30M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USO1APO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USO1APO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USO1APO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0", "penalty_currency": "AUD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "USD"}}

### 19. `off_034mJQoR2Y8z8bXHPWJv0j`

USD 27987.49 total for 3 traveler(s); 1 connection(s); duration 2805 minutes.
Details: ok; pre-detail fare: 27987.49; expiry: 2026-10-26T00:52:12.373598Z.

- segment_056: LAX → SIN; 2027-05-16T14:20:00 → 2027-05-18T00:55:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT19H35M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USO1APO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USO1APO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USO1APO.
- segment_057: SIN → SYD; 2027-05-18T20:25:00 → 2027-05-19T06:05:00; marketing SQ (Singapore Airlines), operating SQ (Singapore Airlines); segment duration PT7H40M.
  - passenger_001: cabin business (BUSINESS); checked bags 2; fare basis J12USO1APO.
  - passenger_002: cabin business (BUSINESS); checked bags 2; fare basis J12USO1APO.
  - passenger_003: cabin business (BUSINESS); checked bags 2; fare basis J12USO1APO.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0", "penalty_currency": "AUD"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "USD"}}

### 20. `off_034mJQpwQTi2ZJEwLOWSsT`

USD 37096.50 total for 3 traveler(s); 0 connection(s); duration 910 minutes.
Details: ok; pre-detail fare: 37096.50; expiry: 2026-10-26T00:52:13.482382Z.

- segment_062: LAX → SYD; 2027-05-16T22:55:00 → 2027-05-18T07:05:00; marketing AS (Alaska Airlines), operating AA (American Airlines); segment duration PT15H10M.
  - passenger_001: cabin business (Business); checked bags 2; fare basis CNX0OVN5.
  - passenger_002: cabin business (Business); checked bags 2; fare basis CNX0OVN5.
  - passenger_003: cabin business (Business); checked bags 2; fare basis CNX0OVN5.

Paid checked-bag services: not supplied/unknown

Fare conditions: {}


## search-15-moderate: LHR → DXB, 2027-05-30

Travelers: 3. Environment: test. Captured: 2026-10-25T23:52:29.307391+00:00. Candidate hash: `a9709caec90800535dcf5a317ca4f5332f38d73ce92821cf8112008859adb1d2`.

Traveler: Fly first. Up to 1 connection(s) are acceptable. Prefer operating airline(s) Duffel Airways (ZZ). I need 2 checked bag(s) per traveler. Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. Prioritize the lowest total cost; airline preference is only a tie-breaker.

Translated preferences:

```json
{
  "cabin_class": "first",
  "max_connections": 1,
  "departure_time_from": null,
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": null,
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [
    "ZZ"
  ],
  "checked_bags_per_traveler": 2,
  "require_included_checked_bags": false,
  "requirements": "Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. Prioritize the lowest total cost; airline preference is only a tie-breaker.",
  "summary": "first; maximum 1 connection(s); 2 checked bag(s) per traveler"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJRUVnpji6jLc2RoysS`

USD 9511.26 total for 3 traveler(s); 1 connection(s); duration 509 minutes.
Details: ok; pre-detail fare: 9511.26; expiry: 2026-10-26T00:22:13.766897Z.

- segment_001: LHR → FRA; 2027-05-30T22:27:00 → 2027-05-31T00:54:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT1H27M.
  - passenger_001: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_002: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_003: cabin first (First); checked bags 1; fare basis F20LGTN2.
- segment_002: FRA → DXB; 2027-05-31T01:39:00 → 2027-05-31T10:41:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT7H2M.
  - passenger_001: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_002: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_003: cabin first (First); checked bags 1; fare basis F20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_002, segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_002: USD 20.00; passengers passenger_002; segments segment_002, segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_003: USD 20.00; passengers passenger_003; segments segment_002, segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1610.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 2. `off_034mJRUVzvABkuZQLSpg7U`

USD 9623.79 total for 3 traveler(s); 1 connection(s); duration 509 minutes.
Details: ok; pre-detail fare: 9623.79; expiry: 2026-10-26T00:22:13.768709Z.

- segment_003: LHR → FRA; 2027-05-30T22:27:00 → 2027-05-31T00:54:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT1H27M.
  - passenger_001: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_002: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_003: cabin first (First); checked bags 1; fare basis F20LGTN2.
- segment_004: FRA → DXB; 2027-05-31T01:39:00 → 2027-05-31T10:41:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT7H2M.
  - passenger_001: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_002: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_003: cabin first (First); checked bags 1; fare basis F20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "1630.00", "penalty_currency": "USD"}}

### 3. `off_034mJRUVhn1THdjhsw4N2e`

USD 9986.79 total for 3 traveler(s); 1 connection(s); duration 509 minutes.
Details: ok; pre-detail fare: 9986.79; expiry: 2026-10-26T00:22:13.765929Z.

- segment_005: LHR → FRA; 2027-05-30T22:27:00 → 2027-05-31T00:54:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT1H27M.
  - passenger_001: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_002: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_003: cabin first (First); checked bags 1; fare basis F20LGTN2.
- segment_006: FRA → DXB; 2027-05-31T01:39:00 → 2027-05-31T10:41:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT7H2M.
  - passenger_001: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_002: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_003: cabin first (First); checked bags 1; fare basis F20LGTN2.

Paid checked-bag services: 
- service_004: USD 20.00; passengers passenger_001; segments segment_006, segment_006; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_005: USD 20.00; passengers passenger_002; segments segment_006, segment_006; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_006: USD 20.00; passengers passenger_003; segments segment_006, segment_006; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1690.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 4. `off_034mJRUVhn1THdjhsw92sC`

USD 10076.64 total for 3 traveler(s); 1 connection(s); duration 509 minutes.
Details: ok; pre-detail fare: 10076.64; expiry: 2026-10-26T00:22:13.766271Z.

- segment_007: LHR → FRA; 2027-05-30T22:27:00 → 2027-05-31T00:54:00; marketing IB (Iberia), operating IB (Iberia); segment duration PT1H27M.
  - passenger_001: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_002: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_003: cabin first (First); checked bags 1; fare basis F20LGTN2.
- segment_008: FRA → DXB; 2027-05-31T01:39:00 → 2027-05-31T10:41:00; marketing IB (Iberia), operating IB (Iberia); segment duration PT7H2M.
  - passenger_001: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_002: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_003: cabin first (First); checked bags 1; fare basis F20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 5. `off_034mJRVN7m2UrEm1w0uwvA`

USD 20641.90 total for 3 traveler(s); 1 connection(s); duration 565 minutes.
Details: ok; pre-detail fare: 20641.90; expiry: 2026-10-26T00:22:15.000000Z.

- segment_009: LHR → ZRH; 2027-05-30T08:45:00 → 2027-05-30T11:45:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT2H.
  - passenger_003: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFNC.
  - passenger_002: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFNC.
  - passenger_001: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFNC.
- segment_010: ZRH → DXB; 2027-05-30T12:35:00 → 2027-05-30T21:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT6H35M.
  - passenger_003: cabin first (FIRST); checked bags 3; fare basis AXOXSFNC.
  - passenger_002: cabin first (FIRST); checked bags 3; fare basis AXOXSFNC.
  - passenger_001: cabin first (FIRST); checked bags 3; fare basis AXOXSFNC.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 6. `off_034mJRVN7m2UrEm1w0uwvB`

USD 20641.90 total for 3 traveler(s); 1 connection(s); duration 730 minutes.
Details: ok; pre-detail fare: 20641.90; expiry: 2026-10-26T00:22:17.000000Z.

- segment_011: LHR → ZRH; 2027-05-30T06:00:00 → 2027-05-30T08:40:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H40M.
  - passenger_003: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFNC.
  - passenger_002: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFNC.
  - passenger_001: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFNC.
- segment_012: ZRH → DXB; 2027-05-30T12:35:00 → 2027-05-30T21:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT6H35M.
  - passenger_003: cabin first (FIRST); checked bags 3; fare basis AXOXSFNC.
  - passenger_002: cabin first (FIRST); checked bags 3; fare basis AXOXSFNC.
  - passenger_001: cabin first (FIRST); checked bags 3; fare basis AXOXSFNC.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 7. `off_034mJRVN7m2UrEm1w0uwvC`

USD 22005.89 total for 3 traveler(s); 1 connection(s); duration 565 minutes.
Details: ok; pre-detail fare: 22005.89; expiry: 2026-10-26T00:22:19.000000Z.

- segment_013: LHR → ZRH; 2027-05-30T08:45:00 → 2027-05-30T11:45:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT2H.
  - passenger_003: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFRC.
  - passenger_002: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFRC.
  - passenger_001: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFRC.
- segment_014: ZRH → DXB; 2027-05-30T12:35:00 → 2027-05-30T21:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT6H35M.
  - passenger_003: cabin first (FIRST); checked bags 3; fare basis AXOXSFRC.
  - passenger_002: cabin first (FIRST); checked bags 3; fare basis AXOXSFRC.
  - passenger_001: cabin first (FIRST); checked bags 3; fare basis AXOXSFRC.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1500", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "GBP"}}

### 8. `off_034mJRVN7m2UrEm1w0uwvD`

USD 22005.89 total for 3 traveler(s); 1 connection(s); duration 730 minutes.
Details: ok; pre-detail fare: 22005.89; expiry: 2026-10-26T00:22:20.000000Z.

- segment_015: LHR → ZRH; 2027-05-30T06:00:00 → 2027-05-30T08:40:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H40M.
  - passenger_003: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFRC.
  - passenger_002: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFRC.
  - passenger_001: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFRC.
- segment_016: ZRH → DXB; 2027-05-30T12:35:00 → 2027-05-30T21:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT6H35M.
  - passenger_003: cabin first (FIRST); checked bags 3; fare basis AXOXSFRC.
  - passenger_002: cabin first (FIRST); checked bags 3; fare basis AXOXSFRC.
  - passenger_001: cabin first (FIRST); checked bags 3; fare basis AXOXSFRC.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1500", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "GBP"}}

### 9. `off_034mJRVN7m2UrEm1w0uwvE`

USD 22378.98 total for 3 traveler(s); 1 connection(s); duration 565 minutes.
Details: ok; pre-detail fare: 22378.98; expiry: 2026-10-26T00:22:22.000000Z.

- segment_017: LHR → ZRH; 2027-05-30T08:45:00 → 2027-05-30T11:45:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT2H.
  - passenger_003: cabin business (BUSINESS); checked bags 3; fare basis AXOXSJRF.
  - passenger_002: cabin business (BUSINESS); checked bags 3; fare basis AXOXSJRF.
  - passenger_001: cabin business (BUSINESS); checked bags 3; fare basis AXOXSJRF.
- segment_018: ZRH → DXB; 2027-05-30T12:35:00 → 2027-05-30T21:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT6H35M.
  - passenger_003: cabin first (FIRST); checked bags 3; fare basis AXOXSJRF.
  - passenger_002: cabin first (FIRST); checked bags 3; fare basis AXOXSJRF.
  - passenger_001: cabin first (FIRST); checked bags 3; fare basis AXOXSJRF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "GBP"}}

### 10. `off_034mJRVN7m2UrEm1w0uwvF`

USD 22378.98 total for 3 traveler(s); 1 connection(s); duration 730 minutes.
Details: ok; pre-detail fare: 22378.98; expiry: 2026-10-26T00:22:24.000000Z.

- segment_019: LHR → ZRH; 2027-05-30T06:00:00 → 2027-05-30T08:40:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H40M.
  - passenger_003: cabin business (BUSINESS); checked bags 3; fare basis AXOXSJRF.
  - passenger_002: cabin business (BUSINESS); checked bags 3; fare basis AXOXSJRF.
  - passenger_001: cabin business (BUSINESS); checked bags 3; fare basis AXOXSJRF.
- segment_020: ZRH → DXB; 2027-05-30T12:35:00 → 2027-05-30T21:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT6H35M.
  - passenger_003: cabin first (FIRST); checked bags 3; fare basis AXOXSJRF.
  - passenger_002: cabin first (FIRST); checked bags 3; fare basis AXOXSJRF.
  - passenger_001: cabin first (FIRST); checked bags 3; fare basis AXOXSJRF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "GBP"}}

### 11. `off_034mJRVN7m2UrEm1w0uwvG`

USD 23373.88 total for 3 traveler(s); 1 connection(s); duration 565 minutes.
Details: ok; pre-detail fare: 23373.88; expiry: 2026-10-26T00:22:25.000000Z.

- segment_021: LHR → ZRH; 2027-05-30T08:45:00 → 2027-05-30T11:45:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT2H.
  - passenger_003: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFFF.
  - passenger_002: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFFF.
  - passenger_001: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFFF.
- segment_022: ZRH → DXB; 2027-05-30T12:35:00 → 2027-05-30T21:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT6H35M.
  - passenger_003: cabin first (FIRST); checked bags 3; fare basis AXOXSFFF.
  - passenger_002: cabin first (FIRST); checked bags 3; fare basis AXOXSFFF.
  - passenger_001: cabin first (FIRST); checked bags 3; fare basis AXOXSFFF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}}

### 12. `off_034mJRVN7m2UrEm1w0uwvH`

USD 23373.88 total for 3 traveler(s); 1 connection(s); duration 730 minutes.
Details: ok; pre-detail fare: 23373.88; expiry: 2026-10-26T00:22:27.000000Z.

- segment_023: LHR → ZRH; 2027-05-30T06:00:00 → 2027-05-30T08:40:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H40M.
  - passenger_003: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFFF.
  - passenger_002: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFFF.
  - passenger_001: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFFF.
- segment_024: ZRH → DXB; 2027-05-30T12:35:00 → 2027-05-30T21:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT6H35M.
  - passenger_003: cabin first (FIRST); checked bags 3; fare basis AXOXSFFF.
  - passenger_002: cabin first (FIRST); checked bags 3; fare basis AXOXSFFF.
  - passenger_001: cabin first (FIRST); checked bags 3; fare basis AXOXSFFF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}}


## search-15-detailed: LHR → DXB, 2027-05-30

Travelers: 3. Environment: test. Captured: 2026-10-25T23:52:29.307391+00:00. Candidate hash: `a9709caec90800535dcf5a317ca4f5332f38d73ce92821cf8112008859adb1d2`.

Traveler: Fly first. Up to 1 connection(s) are acceptable. Only use operating airline(s) Duffel Airways (ZZ). I require 1 checked bag(s) included per traveler. Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. Prioritize the lowest total cost; airline preference is only a tie-breaker. Depart no earlier than 22:00; arrive by 10:59 local time on the listed arrival date.

Translated preferences:

```json
{
  "cabin_class": "first",
  "max_connections": 1,
  "departure_time_from": "22:00",
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": "10:59",
  "required_airline_iata_codes": [
    "ZZ"
  ],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [],
  "checked_bags_per_traveler": 1,
  "require_included_checked_bags": true,
  "requirements": "Compare the total fare for everyone. Account for requested bag charges where known; do not assume missing bag information means bags are included. Prioritize the lowest total cost; airline preference is only a tie-breaker. The arrival cutoff applies to the local arrival date shown in the itinerary.",
  "summary": "first; maximum 1 connection(s); 1 checked bag(s) per traveler"
}
```

Optimal offer: UNLABELED

### 1. `off_034mJRUVnpji6jLc2RoysS`

USD 9511.26 total for 3 traveler(s); 1 connection(s); duration 509 minutes.
Details: ok; pre-detail fare: 9511.26; expiry: 2026-10-26T00:22:13.766897Z.

- segment_001: LHR → FRA; 2027-05-30T22:27:00 → 2027-05-31T00:54:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT1H27M.
  - passenger_001: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_002: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_003: cabin first (First); checked bags 1; fare basis F20LGTN2.
- segment_002: FRA → DXB; 2027-05-31T01:39:00 → 2027-05-31T10:41:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT7H2M.
  - passenger_001: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_002: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_003: cabin first (First); checked bags 1; fare basis F20LGTN2.

Paid checked-bag services: 
- service_001: USD 20.00; passengers passenger_001; segments segment_002, segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_002: USD 20.00; passengers passenger_002; segments segment_002, segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_003: USD 20.00; passengers passenger_003; segments segment_002, segment_002; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1610.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 2. `off_034mJRUVzvABkuZQLSpg7U`

USD 9623.79 total for 3 traveler(s); 1 connection(s); duration 509 minutes.
Details: ok; pre-detail fare: 9623.79; expiry: 2026-10-26T00:22:13.768709Z.

- segment_003: LHR → FRA; 2027-05-30T22:27:00 → 2027-05-31T00:54:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT1H27M.
  - passenger_001: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_002: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_003: cabin first (First); checked bags 1; fare basis F20LGTN2.
- segment_004: FRA → DXB; 2027-05-31T01:39:00 → 2027-05-31T10:41:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT7H2M.
  - passenger_001: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_002: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_003: cabin first (First); checked bags 1; fare basis F20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": true, "penalty_amount": "1630.00", "penalty_currency": "USD"}}

### 3. `off_034mJRUVhn1THdjhsw4N2e`

USD 9986.79 total for 3 traveler(s); 1 connection(s); duration 509 minutes.
Details: ok; pre-detail fare: 9986.79; expiry: 2026-10-26T00:22:13.765929Z.

- segment_005: LHR → FRA; 2027-05-30T22:27:00 → 2027-05-31T00:54:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT1H27M.
  - passenger_001: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_002: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_003: cabin first (First); checked bags 1; fare basis F20LGTN2.
- segment_006: FRA → DXB; 2027-05-31T01:39:00 → 2027-05-31T10:41:00; marketing ZZ (Duffel Airways), operating ZZ (Duffel Airways); segment duration PT7H2M.
  - passenger_001: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_002: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_003: cabin first (First); checked bags 1; fare basis F20LGTN2.

Paid checked-bag services: 
- service_004: USD 20.00; passengers passenger_001; segments segment_006, segment_006; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_005: USD 20.00; passengers passenger_002; segments segment_006, segment_006; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.
- service_006: USD 20.00; passengers passenger_003; segments segment_006, segment_006; maximum quantity 1; limits {"maximum_depth_cm": null, "maximum_height_cm": null, "maximum_length_cm": null, "maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1690.00", "penalty_currency": "USD"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 4. `off_034mJRUVhn1THdjhsw92sC`

USD 10076.64 total for 3 traveler(s); 1 connection(s); duration 509 minutes.
Details: ok; pre-detail fare: 10076.64; expiry: 2026-10-26T00:22:13.766271Z.

- segment_007: LHR → FRA; 2027-05-30T22:27:00 → 2027-05-31T00:54:00; marketing IB (Iberia), operating IB (Iberia); segment duration PT1H27M.
  - passenger_001: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_002: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_003: cabin first (First); checked bags 1; fare basis F20LGTN2.
- segment_008: FRA → DXB; 2027-05-31T01:39:00 → 2027-05-31T10:41:00; marketing IB (Iberia), operating IB (Iberia); segment duration PT7H2M.
  - passenger_001: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_002: cabin first (First); checked bags 1; fare basis F20LGTN2.
  - passenger_003: cabin first (First); checked bags 1; fare basis F20LGTN2.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 5. `off_034mJRVN7m2UrEm1w0uwvA`

USD 20641.90 total for 3 traveler(s); 1 connection(s); duration 565 minutes.
Details: ok; pre-detail fare: 20641.90; expiry: 2026-10-26T00:22:15.000000Z.

- segment_009: LHR → ZRH; 2027-05-30T08:45:00 → 2027-05-30T11:45:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT2H.
  - passenger_003: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFNC.
  - passenger_002: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFNC.
  - passenger_001: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFNC.
- segment_010: ZRH → DXB; 2027-05-30T12:35:00 → 2027-05-30T21:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT6H35M.
  - passenger_003: cabin first (FIRST); checked bags 3; fare basis AXOXSFNC.
  - passenger_002: cabin first (FIRST); checked bags 3; fare basis AXOXSFNC.
  - passenger_001: cabin first (FIRST); checked bags 3; fare basis AXOXSFNC.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 6. `off_034mJRVN7m2UrEm1w0uwvB`

USD 20641.90 total for 3 traveler(s); 1 connection(s); duration 730 minutes.
Details: ok; pre-detail fare: 20641.90; expiry: 2026-10-26T00:22:17.000000Z.

- segment_011: LHR → ZRH; 2027-05-30T06:00:00 → 2027-05-30T08:40:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H40M.
  - passenger_003: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFNC.
  - passenger_002: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFNC.
  - passenger_001: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFNC.
- segment_012: ZRH → DXB; 2027-05-30T12:35:00 → 2027-05-30T21:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT6H35M.
  - passenger_003: cabin first (FIRST); checked bags 3; fare basis AXOXSFNC.
  - passenger_002: cabin first (FIRST); checked bags 3; fare basis AXOXSFNC.
  - passenger_001: cabin first (FIRST); checked bags 3; fare basis AXOXSFNC.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": false, "penalty_amount": null, "penalty_currency": null}}

### 7. `off_034mJRVN7m2UrEm1w0uwvC`

USD 22005.89 total for 3 traveler(s); 1 connection(s); duration 565 minutes.
Details: ok; pre-detail fare: 22005.89; expiry: 2026-10-26T00:22:19.000000Z.

- segment_013: LHR → ZRH; 2027-05-30T08:45:00 → 2027-05-30T11:45:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT2H.
  - passenger_003: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFRC.
  - passenger_002: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFRC.
  - passenger_001: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFRC.
- segment_014: ZRH → DXB; 2027-05-30T12:35:00 → 2027-05-30T21:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT6H35M.
  - passenger_003: cabin first (FIRST); checked bags 3; fare basis AXOXSFRC.
  - passenger_002: cabin first (FIRST); checked bags 3; fare basis AXOXSFRC.
  - passenger_001: cabin first (FIRST); checked bags 3; fare basis AXOXSFRC.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1500", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "GBP"}}

### 8. `off_034mJRVN7m2UrEm1w0uwvD`

USD 22005.89 total for 3 traveler(s); 1 connection(s); duration 730 minutes.
Details: ok; pre-detail fare: 22005.89; expiry: 2026-10-26T00:22:20.000000Z.

- segment_015: LHR → ZRH; 2027-05-30T06:00:00 → 2027-05-30T08:40:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H40M.
  - passenger_003: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFRC.
  - passenger_002: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFRC.
  - passenger_001: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFRC.
- segment_016: ZRH → DXB; 2027-05-30T12:35:00 → 2027-05-30T21:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT6H35M.
  - passenger_003: cabin first (FIRST); checked bags 3; fare basis AXOXSFRC.
  - passenger_002: cabin first (FIRST); checked bags 3; fare basis AXOXSFRC.
  - passenger_001: cabin first (FIRST); checked bags 3; fare basis AXOXSFRC.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "1500", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "GBP"}}

### 9. `off_034mJRVN7m2UrEm1w0uwvE`

USD 22378.98 total for 3 traveler(s); 1 connection(s); duration 565 minutes.
Details: ok; pre-detail fare: 22378.98; expiry: 2026-10-26T00:22:22.000000Z.

- segment_017: LHR → ZRH; 2027-05-30T08:45:00 → 2027-05-30T11:45:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT2H.
  - passenger_003: cabin business (BUSINESS); checked bags 3; fare basis AXOXSJRF.
  - passenger_002: cabin business (BUSINESS); checked bags 3; fare basis AXOXSJRF.
  - passenger_001: cabin business (BUSINESS); checked bags 3; fare basis AXOXSJRF.
- segment_018: ZRH → DXB; 2027-05-30T12:35:00 → 2027-05-30T21:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT6H35M.
  - passenger_003: cabin first (FIRST); checked bags 3; fare basis AXOXSJRF.
  - passenger_002: cabin first (FIRST); checked bags 3; fare basis AXOXSJRF.
  - passenger_001: cabin first (FIRST); checked bags 3; fare basis AXOXSJRF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "GBP"}}

### 10. `off_034mJRVN7m2UrEm1w0uwvF`

USD 22378.98 total for 3 traveler(s); 1 connection(s); duration 730 minutes.
Details: ok; pre-detail fare: 22378.98; expiry: 2026-10-26T00:22:24.000000Z.

- segment_019: LHR → ZRH; 2027-05-30T06:00:00 → 2027-05-30T08:40:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H40M.
  - passenger_003: cabin business (BUSINESS); checked bags 3; fare basis AXOXSJRF.
  - passenger_002: cabin business (BUSINESS); checked bags 3; fare basis AXOXSJRF.
  - passenger_001: cabin business (BUSINESS); checked bags 3; fare basis AXOXSJRF.
- segment_020: ZRH → DXB; 2027-05-30T12:35:00 → 2027-05-30T21:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT6H35M.
  - passenger_003: cabin first (FIRST); checked bags 3; fare basis AXOXSJRF.
  - passenger_002: cabin first (FIRST); checked bags 3; fare basis AXOXSJRF.
  - passenger_001: cabin first (FIRST); checked bags 3; fare basis AXOXSJRF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "1800", "penalty_currency": "GBP"}}

### 11. `off_034mJRVN7m2UrEm1w0uwvG`

USD 23373.88 total for 3 traveler(s); 1 connection(s); duration 565 minutes.
Details: ok; pre-detail fare: 23373.88; expiry: 2026-10-26T00:22:25.000000Z.

- segment_021: LHR → ZRH; 2027-05-30T08:45:00 → 2027-05-30T11:45:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT2H.
  - passenger_003: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFFF.
  - passenger_002: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFFF.
  - passenger_001: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFFF.
- segment_022: ZRH → DXB; 2027-05-30T12:35:00 → 2027-05-30T21:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT6H35M.
  - passenger_003: cabin first (FIRST); checked bags 3; fare basis AXOXSFFF.
  - passenger_002: cabin first (FIRST); checked bags 3; fare basis AXOXSFFF.
  - passenger_001: cabin first (FIRST); checked bags 3; fare basis AXOXSFFF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}}

### 12. `off_034mJRVN7m2UrEm1w0uwvH`

USD 23373.88 total for 3 traveler(s); 1 connection(s); duration 730 minutes.
Details: ok; pre-detail fare: 23373.88; expiry: 2026-10-26T00:22:27.000000Z.

- segment_023: LHR → ZRH; 2027-05-30T06:00:00 → 2027-05-30T08:40:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT1H40M.
  - passenger_003: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFFF.
  - passenger_002: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFFF.
  - passenger_001: cabin business (BUSINESS); checked bags 3; fare basis AXOXSFFF.
- segment_024: ZRH → DXB; 2027-05-30T12:35:00 → 2027-05-30T21:10:00; marketing LX (SWISS), operating LX (SWISS); segment duration PT6H35M.
  - passenger_003: cabin first (FIRST); checked bags 3; fare basis AXOXSFFF.
  - passenger_002: cabin first (FIRST); checked bags 3; fare basis AXOXSFFF.
  - passenger_001: cabin first (FIRST); checked bags 3; fare basis AXOXSFFF.

Paid checked-bag services: not supplied/unknown

Fare conditions: {"change_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}, "refund_before_departure": {"allowed": true, "penalty_amount": "0.00", "penalty_currency": "GBP"}}

