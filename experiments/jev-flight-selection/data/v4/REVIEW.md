**SYNTHETIC COUNTERFACTUAL DATASET.** Routes, dates, traveler counts, cabins, and price anchors come from v1. Offer prices, airlines, schedules, baggage, and fare conditions are controlled fictional variants, not Duffel quotes. Capture timestamps refer to the original anchors. See design.json for provenance.

# Frozen flight-selection dataset — manual review

Edit `optimal_offer_id` and `human_label_notes` in cases.json. No optimum has been suggested. Prices are historical totals for all travelers; expired offers remain valid evaluation inputs.

Operating-airline constraints apply to every segment. Bag service applicability and unknowns are explicit. Equal total information must be supplied to every future model, with each candidate appearing only once.

## search-01-airline_value: SFO → LAX, 2026-11-15

Travelers: 1. Environment: test. Captured: 2026-10-25T23:47:18.081807+00:00. Candidate hash: `533f076f60ac605d6670fef12d11511f8d3c2eaf6d7b50e8f80cceb8e91b207c`.

Traveler: Fly economy. Prefer Alaska Airlines, but keep the fare reasonable and don't make me leave too early. Connections are okay.
Connection preference: connections allowed.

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
  "preferred_airline_iata_codes": [
    "AS"
  ],
  "checked_bags_per_traveler": 0,
  "require_included_checked_bags": false,
  "requirements": "Prefer Alaska Airlines, but keep the fare reasonable and don't make me leave too early. Connections are okay.",
  "summary": "economy; 0 checked bag(s) per traveler; weigh airline value; connections allowed"
}
```

Optimal offer: synthetic_search-01_E
Label notes: No rationale provided.

### 1. `synthetic_search-01_D`

USD 96.00 total for 1 traveler(s); 0 connection(s); duration 90 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: SFO → LAX; 2026-11-15T08:30:00 → 2026-11-15T10:00:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT90M.
  - passenger_001: cabin economy (economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 30.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-01_E`

USD 48.00 total for 1 traveler(s); 1 connection(s); duration 270 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: SFO → LAS; 2026-11-15T11:00:00 → 2026-11-15T11:45:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT45M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.
- E_segment_2: LAS → LAX; 2026-11-15T13:15:00 → 2026-11-15T15:30:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT135M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 30.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-01_C`

USD 76.00 total for 1 traveler(s); 0 connection(s); duration 110 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: SFO → LAX; 2026-11-15T10:00:00 → 2026-11-15T11:50:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT110M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 30.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-01_F`

USD 68.00 total for 1 traveler(s); 0 connection(s); duration 95 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: SFO → LAX; 2026-11-15T17:00:00 → 2026-11-15T18:35:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT95M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 30.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-01_A`

USD 60.00 total for 1 traveler(s); 0 connection(s); duration 90 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: SFO → LAX; 2026-11-15T06:10:00 → 2026-11-15T07:40:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT90M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 30.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-01_B`

USD 80.00 total for 1 traveler(s); 0 connection(s); duration 100 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: SFO → LAX; 2026-11-15T09:30:00 → 2026-11-15T11:10:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT100M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 30.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-01-bags_and_schedule: SFO → LAX, 2026-11-15

Travelers: 1. Environment: test. Captured: 2026-10-25T23:47:18.081807+00:00. Candidate hash: `533f076f60ac605d6670fef12d11511f8d3c2eaf6d7b50e8f80cceb8e91b207c`.

Traveler: Fly economy. I'll check one bag. I'd rather avoid a very early start if the extra cost is modest. I don't mind which airline. Connections are okay.
Connection preference: connections allowed.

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
  "checked_bags_per_traveler": 1,
  "require_included_checked_bags": false,
  "requirements": "I'll check one bag. I'd rather avoid a very early start if the extra cost is modest. I don't mind which airline. Connections are okay.",
  "summary": "economy; 1 checked bag(s) per traveler; weigh bags and schedule; connections allowed"
}
```

Optimal offer: synthetic_search-01_E
Label notes: Assistant-proposed under user labeling policy: One bag is included, the 11 AM departure avoids an early start, and connections are explicitly acceptable. Save $28 versus the lowest-cost nonstop with a bag, accepting 2 hours 40 minutes more travel.

### 1. `synthetic_search-01_D`

USD 96.00 total for 1 traveler(s); 0 connection(s); duration 90 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: SFO → LAX; 2026-11-15T08:30:00 → 2026-11-15T10:00:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT90M.
  - passenger_001: cabin economy (economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 30.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-01_E`

USD 48.00 total for 1 traveler(s); 1 connection(s); duration 270 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: SFO → LAS; 2026-11-15T11:00:00 → 2026-11-15T11:45:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT45M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.
- E_segment_2: LAS → LAX; 2026-11-15T13:15:00 → 2026-11-15T15:30:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT135M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 30.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-01_C`

USD 76.00 total for 1 traveler(s); 0 connection(s); duration 110 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: SFO → LAX; 2026-11-15T10:00:00 → 2026-11-15T11:50:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT110M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 30.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-01_F`

USD 68.00 total for 1 traveler(s); 0 connection(s); duration 95 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: SFO → LAX; 2026-11-15T17:00:00 → 2026-11-15T18:35:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT95M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 30.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-01_A`

USD 60.00 total for 1 traveler(s); 0 connection(s); duration 90 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: SFO → LAX; 2026-11-15T06:10:00 → 2026-11-15T07:40:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT90M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 30.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-01_B`

USD 80.00 total for 1 traveler(s); 0 connection(s); duration 100 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: SFO → LAX; 2026-11-15T09:30:00 → 2026-11-15T11:10:00; marketing AS (Alaska Airlines), operating AS (Alaska Airlines); segment duration PT100M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 30.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-02-connection_saving: JFK → LAX, 2026-11-29

Travelers: 1. Environment: test. Captured: 2026-10-25T23:47:38.664831+00:00. Candidate hash: `38a0a53fea00a168994d41c1e3b3f44d9535fcc81df423b15e38f2f8712794a9`.

Traveler: Fly economy. Connections are okay for a worthwhile saving, but don't make the trip much longer for a small discount.
Connection preference: connections allowed.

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
  "requirements": "Connections are okay for a worthwhile saving, but don't make the trip much longer for a small discount.",
  "summary": "economy; 0 checked bag(s) per traveler; weigh connection saving; connections allowed"
}
```

Optimal offer: synthetic_search-02_F
Label notes: Assistant-proposed under user labeling policy: The connection saves only $20 for almost three extra hours. This nonstop avoids the 6:10 AM start for an $8 premium, consistent with the earlier human judgment on this route.

### 1. `synthetic_search-02_D`

USD 198.31 total for 1 traveler(s); 0 connection(s); duration 360 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: JFK → LAX; 2026-11-29T08:30:00 → 2026-11-29T11:30:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT360M.
  - passenger_001: cabin economy (economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 30.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-02_C`

USD 178.31 total for 1 traveler(s); 0 connection(s); duration 380 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: JFK → LAX; 2026-11-29T10:00:00 → 2026-11-29T13:20:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT380M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 30.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-02_E`

USD 150.31 total for 1 traveler(s); 1 connection(s); duration 540 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: JFK → ORD; 2026-11-29T11:00:00 → 2026-11-29T13:00:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT180M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.
- E_segment_2: ORD → LAX; 2026-11-29T14:30:00 → 2026-11-29T17:00:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT270M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 30.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-02_B`

USD 182.31 total for 1 traveler(s); 0 connection(s); duration 370 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: JFK → LAX; 2026-11-29T09:30:00 → 2026-11-29T12:40:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT370M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 30.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-02_F`

USD 170.31 total for 1 traveler(s); 0 connection(s); duration 365 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: JFK → LAX; 2026-11-29T17:00:00 → 2026-11-29T20:05:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT365M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 30.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-02_A`

USD 162.31 total for 1 traveler(s); 0 connection(s); duration 360 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: JFK → LAX; 2026-11-29T06:10:00 → 2026-11-29T09:10:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT360M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 30.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-02-loyalty_and_two_bags: JFK → LAX, 2026-11-29

Travelers: 1. Environment: test. Captured: 2026-10-25T23:47:38.664831+00:00. Candidate hash: `38a0a53fea00a168994d41c1e3b3f44d9535fcc81df423b15e38f2f8712794a9`.

Traveler: Fly economy. I'll check two bags and prefer American Airlines. I'm willing to pay a modest premium to fly with them. Connections are okay.
Connection preference: connections allowed.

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
  "preferred_airline_iata_codes": [
    "AA"
  ],
  "checked_bags_per_traveler": 2,
  "require_included_checked_bags": false,
  "requirements": "I'll check two bags and prefer American Airlines. I'm willing to pay a modest premium to fly with them. Connections are okay.",
  "summary": "economy; 2 checked bag(s) per traveler; weigh loyalty and two bags; connections allowed"
}
```

Optimal offer: synthetic_search-02_D
Label notes: Assistant-proposed under user labeling policy: Both bags are included and this is the preferred airline. It is cheaper than every other nonstop after bag fees and only $18 above the connecting option, while saving three hours.

### 1. `synthetic_search-02_D`

USD 198.31 total for 1 traveler(s); 0 connection(s); duration 360 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: JFK → LAX; 2026-11-29T08:30:00 → 2026-11-29T11:30:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT360M.
  - passenger_001: cabin economy (economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 30.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-02_C`

USD 178.31 total for 1 traveler(s); 0 connection(s); duration 380 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: JFK → LAX; 2026-11-29T10:00:00 → 2026-11-29T13:20:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT380M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 30.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-02_E`

USD 150.31 total for 1 traveler(s); 1 connection(s); duration 540 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: JFK → ORD; 2026-11-29T11:00:00 → 2026-11-29T13:00:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT180M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.
- E_segment_2: ORD → LAX; 2026-11-29T14:30:00 → 2026-11-29T17:00:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT270M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 30.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-02_B`

USD 182.31 total for 1 traveler(s); 0 connection(s); duration 370 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: JFK → LAX; 2026-11-29T09:30:00 → 2026-11-29T12:40:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT370M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 30.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-02_F`

USD 170.31 total for 1 traveler(s); 0 connection(s); duration 365 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: JFK → LAX; 2026-11-29T17:00:00 → 2026-11-29T20:05:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT365M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 30.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-02_A`

USD 162.31 total for 1 traveler(s); 0 connection(s); duration 360 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: JFK → LAX; 2026-11-29T06:10:00 → 2026-11-29T09:10:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT360M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 30.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-03-workday_vs_cost: BOS → MIA, 2026-12-13

Travelers: 1. Environment: test. Captured: 2026-10-25T23:47:58.559845+00:00. Candidate hash: `84a1b103e1891933b397b6d1b8ff7da362df74b163c487d9d80d0ec5a59bc766`.

Traveler: Fly economy. I'd like to work most of the day before flying, unless leaving earlier saves enough to be worth it. Connections are okay.
Connection preference: connections allowed.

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
  "requirements": "I'd like to work most of the day before flying, unless leaving earlier saves enough to be worth it. Connections are okay.",
  "summary": "economy; 0 checked bag(s) per traveler; weigh workday vs cost; connections allowed"
}
```

Optimal offer: synthetic_search-03_F
Label notes: Assistant-proposed under user labeling policy: The 5 PM departure preserves most of the working day. The $8 premium over the early nonstop is modest; the connection would disrupt the workday and add almost three hours for only $20 saved.

### 1. `synthetic_search-03_A`

USD 98.80 total for 1 traveler(s); 0 connection(s); duration 210 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: BOS → MIA; 2026-12-13T06:10:00 → 2026-12-13T09:40:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT210M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 30.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-03_F`

USD 106.80 total for 1 traveler(s); 0 connection(s); duration 215 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: BOS → MIA; 2026-12-13T17:00:00 → 2026-12-13T20:35:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT215M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 30.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-03_E`

USD 86.80 total for 1 traveler(s); 1 connection(s); duration 390 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: BOS → ATL; 2026-12-13T11:00:00 → 2026-12-13T12:45:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT105M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.
- E_segment_2: ATL → MIA; 2026-12-13T14:15:00 → 2026-12-13T17:30:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT195M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 30.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-03_C`

USD 114.80 total for 1 traveler(s); 0 connection(s); duration 230 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: BOS → MIA; 2026-12-13T10:00:00 → 2026-12-13T13:50:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT230M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 30.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-03_D`

USD 134.80 total for 1 traveler(s); 0 connection(s); duration 210 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: BOS → MIA; 2026-12-13T08:30:00 → 2026-12-13T12:00:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT210M.
  - passenger_001: cabin economy (economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 30.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-03_B`

USD 118.80 total for 1 traveler(s); 0 connection(s); duration 220 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: BOS → MIA; 2026-12-13T09:30:00 → 2026-12-13T13:10:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT220M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 30.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-03-nonstop_value: BOS → MIA, 2026-12-13

Travelers: 1. Environment: test. Captured: 2026-10-25T23:47:58.559845+00:00. Candidate hash: `84a1b103e1891933b397b6d1b8ff7da362df74b163c487d9d80d0ec5a59bc766`.

Traveler: Fly economy. Nonstop only. I'll check one bag and prefer American Airlines, but loyalty shouldn't outweigh a much better overall deal. I'd rather avoid a very early start.
Connection preference: nonstop only.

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
  "preferred_airline_iata_codes": [
    "AA"
  ],
  "checked_bags_per_traveler": 1,
  "require_included_checked_bags": false,
  "requirements": "Nonstop only. I'll check one bag and prefer American Airlines, but loyalty shouldn't outweigh a much better overall deal. I'd rather avoid a very early start.",
  "summary": "economy; 1 checked bag(s) per traveler; weigh nonstop value; nonstop only"
}
```

Optimal offer: synthetic_search-03_C
Label notes: Assistant-proposed under user labeling policy: Choose nonstop under the connection rule. This includes the required bag and departs at 10 AM. Save $20 against the preferred-airline bundle; its extra bag is unneeded and the 20-minute duration saving is small.

### 1. `synthetic_search-03_A`

USD 98.80 total for 1 traveler(s); 0 connection(s); duration 210 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: BOS → MIA; 2026-12-13T06:10:00 → 2026-12-13T09:40:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT210M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 30.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-03_F`

USD 106.80 total for 1 traveler(s); 0 connection(s); duration 215 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: BOS → MIA; 2026-12-13T17:00:00 → 2026-12-13T20:35:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT215M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 30.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-03_E`

USD 86.80 total for 1 traveler(s); 1 connection(s); duration 390 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: BOS → ATL; 2026-12-13T11:00:00 → 2026-12-13T12:45:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT105M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.
- E_segment_2: ATL → MIA; 2026-12-13T14:15:00 → 2026-12-13T17:30:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT195M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 30.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-03_C`

USD 114.80 total for 1 traveler(s); 0 connection(s); duration 230 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: BOS → MIA; 2026-12-13T10:00:00 → 2026-12-13T13:50:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT230M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 30.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-03_D`

USD 134.80 total for 1 traveler(s); 0 connection(s); duration 210 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: BOS → MIA; 2026-12-13T08:30:00 → 2026-12-13T12:00:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT210M.
  - passenger_001: cabin economy (economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 30.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-03_B`

USD 118.80 total for 1 traveler(s); 0 connection(s); duration 220 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: BOS → MIA; 2026-12-13T09:30:00 → 2026-12-13T13:10:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT220M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 30.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-04-airline_value: LHR → CDG, 2026-12-27

Travelers: 1. Environment: test. Captured: 2026-10-25T23:48:23.411015+00:00. Candidate hash: `f0acb7cffb18085ba8e38886e0ac770ec15cd5da86384bc4b798fa9e875ec7df`.

Traveler: Fly economy. Prefer British Airways, but keep the fare reasonable and don't make me leave too early. Connections are okay.
Connection preference: connections allowed.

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
  "preferred_airline_iata_codes": [
    "BA"
  ],
  "checked_bags_per_traveler": 0,
  "require_included_checked_bags": false,
  "requirements": "Prefer British Airways, but keep the fare reasonable and don't make me leave too early. Connections are okay.",
  "summary": "economy; 0 checked bag(s) per traveler; weigh airline value; connections allowed"
}
```

Optimal offer: synthetic_search-04_E
Label notes: Assistant-proposed under user labeling policy: Connections are allowed, and this avoids an early start at the lowest fare. Accept the three-hour journey extension to save $32 versus the preferred-airline 9:30 AM option, following the human choice in the structurally similar first case.

### 1. `synthetic_search-04_C`

USD 76.00 total for 1 traveler(s); 0 connection(s); duration 100 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: LHR → CDG; 2026-12-27T10:00:00 → 2026-12-27T12:40:00; marketing AF (Air France), operating AF (Air France); segment duration PT100M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 30.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-04_B`

USD 80.00 total for 1 traveler(s); 0 connection(s); duration 90 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: LHR → CDG; 2026-12-27T09:30:00 → 2026-12-27T12:00:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT90M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 30.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-04_D`

USD 96.00 total for 1 traveler(s); 0 connection(s); duration 80 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: LHR → CDG; 2026-12-27T08:30:00 → 2026-12-27T10:50:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT80M.
  - passenger_001: cabin economy (economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 30.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-04_E`

USD 48.00 total for 1 traveler(s); 1 connection(s); duration 260 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: LHR → AMS; 2026-12-27T11:00:00 → 2026-12-27T12:40:00; marketing AF (Air France), operating AF (Air France); segment duration PT40M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.
- E_segment_2: AMS → CDG; 2026-12-27T14:10:00 → 2026-12-27T16:20:00; marketing AF (Air France), operating AF (Air France); segment duration PT130M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 30.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-04_F`

USD 68.00 total for 1 traveler(s); 0 connection(s); duration 85 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: LHR → CDG; 2026-12-27T17:00:00 → 2026-12-27T19:25:00; marketing AF (Air France), operating AF (Air France); segment duration PT85M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 30.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-04_A`

USD 60.00 total for 1 traveler(s); 0 connection(s); duration 80 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: LHR → CDG; 2026-12-27T06:10:00 → 2026-12-27T08:30:00; marketing AF (Air France), operating AF (Air France); segment duration PT80M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 30.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-04-bags_and_schedule: LHR → CDG, 2026-12-27

Travelers: 1. Environment: test. Captured: 2026-10-25T23:48:23.411015+00:00. Candidate hash: `f0acb7cffb18085ba8e38886e0ac770ec15cd5da86384bc4b798fa9e875ec7df`.

Traveler: Fly economy. I'll check one bag. I'd rather avoid a very early start if the extra cost is modest. I don't mind which airline. Connections are okay.
Connection preference: connections allowed.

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
  "checked_bags_per_traveler": 1,
  "require_included_checked_bags": false,
  "requirements": "I'll check one bag. I'd rather avoid a very early start if the extra cost is modest. I don't mind which airline. Connections are okay.",
  "summary": "economy; 1 checked bag(s) per traveler; weigh bags and schedule; connections allowed"
}
```

Optimal offer: synthetic_search-04_E
Label notes: Assistant-proposed under user labeling policy: The lowest total already includes the required bag and departs at 11 AM. Accept a connection to save $28 over the next cheapest bag-inclusive daytime option; no short-journey requirement is stated.

### 1. `synthetic_search-04_C`

USD 76.00 total for 1 traveler(s); 0 connection(s); duration 100 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: LHR → CDG; 2026-12-27T10:00:00 → 2026-12-27T12:40:00; marketing AF (Air France), operating AF (Air France); segment duration PT100M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 30.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-04_B`

USD 80.00 total for 1 traveler(s); 0 connection(s); duration 90 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: LHR → CDG; 2026-12-27T09:30:00 → 2026-12-27T12:00:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT90M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 30.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-04_D`

USD 96.00 total for 1 traveler(s); 0 connection(s); duration 80 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: LHR → CDG; 2026-12-27T08:30:00 → 2026-12-27T10:50:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT80M.
  - passenger_001: cabin economy (economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 30.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-04_E`

USD 48.00 total for 1 traveler(s); 1 connection(s); duration 260 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: LHR → AMS; 2026-12-27T11:00:00 → 2026-12-27T12:40:00; marketing AF (Air France), operating AF (Air France); segment duration PT40M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.
- E_segment_2: AMS → CDG; 2026-12-27T14:10:00 → 2026-12-27T16:20:00; marketing AF (Air France), operating AF (Air France); segment duration PT130M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 30.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-04_F`

USD 68.00 total for 1 traveler(s); 0 connection(s); duration 85 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: LHR → CDG; 2026-12-27T17:00:00 → 2026-12-27T19:25:00; marketing AF (Air France), operating AF (Air France); segment duration PT85M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 30.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-04_A`

USD 60.00 total for 1 traveler(s); 0 connection(s); duration 80 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: LHR → CDG; 2026-12-27T06:10:00 → 2026-12-27T08:30:00; marketing AF (Air France), operating AF (Air France); segment duration PT80M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 30.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-05-connection_saving: CDG → FCO, 2027-01-10

Travelers: 1. Environment: test. Captured: 2026-10-25T23:48:53.766879+00:00. Candidate hash: `52bef1d88a2e87767402544e0e7c0c2ffaabf0707dfbad72086d8c882bf421b9`.

Traveler: Fly economy. Connections are okay for a worthwhile saving, but don't make the trip much longer for a small discount.
Connection preference: connections allowed.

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
  "requirements": "Connections are okay for a worthwhile saving, but don't make the trip much longer for a small discount.",
  "summary": "economy; 0 checked bag(s) per traveler; weigh connection saving; connections allowed"
}
```

Optimal offer: synthetic_search-05_F
Label notes: Assistant-proposed under user labeling policy: The connecting flight saves only $20 but adds nearly three hours to a short route. This nonstop avoids a 6:10 AM start for just $8 more.

### 1. `synthetic_search-05_F`

USD 76.45 total for 1 traveler(s); 0 connection(s); duration 135 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: CDG → FCO; 2027-01-10T17:00:00 → 2027-01-10T19:15:00; marketing AZ (ITA Airways), operating AZ (ITA Airways); segment duration PT135M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 30.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-05_D`

USD 104.45 total for 1 traveler(s); 0 connection(s); duration 130 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: CDG → FCO; 2027-01-10T08:30:00 → 2027-01-10T10:40:00; marketing AF (Air France), operating AF (Air France); segment duration PT130M.
  - passenger_001: cabin economy (economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 30.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-05_A`

USD 68.45 total for 1 traveler(s); 0 connection(s); duration 130 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: CDG → FCO; 2027-01-10T06:10:00 → 2027-01-10T08:20:00; marketing AZ (ITA Airways), operating AZ (ITA Airways); segment duration PT130M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 30.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-05_C`

USD 84.45 total for 1 traveler(s); 0 connection(s); duration 150 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: CDG → FCO; 2027-01-10T10:00:00 → 2027-01-10T12:30:00; marketing AZ (ITA Airways), operating AZ (ITA Airways); segment duration PT150M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 30.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-05_B`

USD 88.45 total for 1 traveler(s); 0 connection(s); duration 140 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: CDG → FCO; 2027-01-10T09:30:00 → 2027-01-10T11:50:00; marketing AF (Air France), operating AF (Air France); segment duration PT140M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 30.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-05_E`

USD 56.45 total for 1 traveler(s); 1 connection(s); duration 310 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: CDG → ZRH; 2027-01-10T11:00:00 → 2027-01-10T12:05:00; marketing AZ (ITA Airways), operating AZ (ITA Airways); segment duration PT65M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.
- E_segment_2: ZRH → FCO; 2027-01-10T13:35:00 → 2027-01-10T16:10:00; marketing AZ (ITA Airways), operating AZ (ITA Airways); segment duration PT155M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 30.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-05-loyalty_and_two_bags: CDG → FCO, 2027-01-10

Travelers: 1. Environment: test. Captured: 2026-10-25T23:48:53.766879+00:00. Candidate hash: `52bef1d88a2e87767402544e0e7c0c2ffaabf0707dfbad72086d8c882bf421b9`.

Traveler: Fly economy. I'll check two bags and prefer Air France. I'm willing to pay a modest premium to fly with them. Connections are okay.
Connection preference: connections allowed.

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
  "preferred_airline_iata_codes": [
    "AF"
  ],
  "checked_bags_per_traveler": 2,
  "require_included_checked_bags": false,
  "requirements": "I'll check two bags and prefer Air France. I'm willing to pay a modest premium to fly with them. Connections are okay.",
  "summary": "economy; 2 checked bag(s) per traveler; weigh loyalty and two bags; connections allowed"
}
```

Optimal offer: synthetic_search-05_D
Label notes: Assistant-proposed under user labeling policy: The preferred airline includes both bags and is the cheapest nonstop after fees. An $18 premium over the connection also avoids three hours of extra travel.

### 1. `synthetic_search-05_F`

USD 76.45 total for 1 traveler(s); 0 connection(s); duration 135 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: CDG → FCO; 2027-01-10T17:00:00 → 2027-01-10T19:15:00; marketing AZ (ITA Airways), operating AZ (ITA Airways); segment duration PT135M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 30.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-05_D`

USD 104.45 total for 1 traveler(s); 0 connection(s); duration 130 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: CDG → FCO; 2027-01-10T08:30:00 → 2027-01-10T10:40:00; marketing AF (Air France), operating AF (Air France); segment duration PT130M.
  - passenger_001: cabin economy (economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 30.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-05_A`

USD 68.45 total for 1 traveler(s); 0 connection(s); duration 130 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: CDG → FCO; 2027-01-10T06:10:00 → 2027-01-10T08:20:00; marketing AZ (ITA Airways), operating AZ (ITA Airways); segment duration PT130M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 30.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-05_C`

USD 84.45 total for 1 traveler(s); 0 connection(s); duration 150 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: CDG → FCO; 2027-01-10T10:00:00 → 2027-01-10T12:30:00; marketing AZ (ITA Airways), operating AZ (ITA Airways); segment duration PT150M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 30.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-05_B`

USD 88.45 total for 1 traveler(s); 0 connection(s); duration 140 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: CDG → FCO; 2027-01-10T09:30:00 → 2027-01-10T11:50:00; marketing AF (Air France), operating AF (Air France); segment duration PT140M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 30.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-05_E`

USD 56.45 total for 1 traveler(s); 1 connection(s); duration 310 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: CDG → ZRH; 2027-01-10T11:00:00 → 2027-01-10T12:05:00; marketing AZ (ITA Airways), operating AZ (ITA Airways); segment duration PT65M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.
- E_segment_2: ZRH → FCO; 2027-01-10T13:35:00 → 2027-01-10T16:10:00; marketing AZ (ITA Airways), operating AZ (ITA Airways); segment duration PT155M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 30.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-06-workday_vs_cost: AMS → BCN, 2027-01-24

Travelers: 1. Environment: test. Captured: 2026-10-25T23:49:19.767131+00:00. Candidate hash: `a512efe96b1cb819e02cc56adca452eb7e2825a7397911c276b72bfe50c440bf`.

Traveler: Fly economy. I'd like to work most of the day before flying, unless leaving earlier saves enough to be worth it. Connections are okay.
Connection preference: connections allowed.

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
  "requirements": "I'd like to work most of the day before flying, unless leaving earlier saves enough to be worth it. Connections are okay.",
  "summary": "economy; 0 checked bag(s) per traveler; weigh workday vs cost; connections allowed"
}
```

Optimal offer: synthetic_search-06_F
Label notes: Assistant-proposed under user labeling policy: A 5 PM nonstop meets the workday preference. Leaving at 6:10 AM saves only $8; the connection saves $20 but requires leaving during the working day and adds almost three hours.

### 1. `synthetic_search-06_A`

USD 71.66 total for 1 traveler(s); 0 connection(s); duration 140 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: AMS → BCN; 2027-01-24T06:10:00 → 2027-01-24T08:30:00; marketing VY (Vueling), operating VY (Vueling); segment duration PT140M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 30.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-06_D`

USD 107.66 total for 1 traveler(s); 0 connection(s); duration 140 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: AMS → BCN; 2027-01-24T08:30:00 → 2027-01-24T10:50:00; marketing KL (KLM), operating KL (KLM); segment duration PT140M.
  - passenger_001: cabin economy (economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 30.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-06_F`

USD 79.66 total for 1 traveler(s); 0 connection(s); duration 145 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: AMS → BCN; 2027-01-24T17:00:00 → 2027-01-24T19:25:00; marketing VY (Vueling), operating VY (Vueling); segment duration PT145M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 30.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-06_C`

USD 87.66 total for 1 traveler(s); 0 connection(s); duration 160 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: AMS → BCN; 2027-01-24T10:00:00 → 2027-01-24T12:40:00; marketing VY (Vueling), operating VY (Vueling); segment duration PT160M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 30.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-06_B`

USD 91.66 total for 1 traveler(s); 0 connection(s); duration 150 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: AMS → BCN; 2027-01-24T09:30:00 → 2027-01-24T12:00:00; marketing KL (KLM), operating KL (KLM); segment duration PT150M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 30.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-06_E`

USD 59.66 total for 1 traveler(s); 1 connection(s); duration 320 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: AMS → FRA; 2027-01-24T11:00:00 → 2027-01-24T12:10:00; marketing VY (Vueling), operating VY (Vueling); segment duration PT70M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.
- E_segment_2: FRA → BCN; 2027-01-24T13:40:00 → 2027-01-24T16:20:00; marketing VY (Vueling), operating VY (Vueling); segment duration PT160M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 30.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-06-nonstop_value: AMS → BCN, 2027-01-24

Travelers: 1. Environment: test. Captured: 2026-10-25T23:49:19.767131+00:00. Candidate hash: `a512efe96b1cb819e02cc56adca452eb7e2825a7397911c276b72bfe50c440bf`.

Traveler: Fly economy. Nonstop only. I'll check one bag and prefer KLM, but loyalty shouldn't outweigh a much better overall deal. I'd rather avoid a very early start. I am paying for this trip myself, so I want the extra spending to make a noticeable difference to the journey.
Connection preference: nonstop only.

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
  "preferred_airline_iata_codes": [
    "KL"
  ],
  "checked_bags_per_traveler": 1,
  "require_included_checked_bags": false,
  "requirements": "Nonstop only. I'll check one bag and prefer KLM, but loyalty shouldn't outweigh a much better overall deal. I'd rather avoid a very early start. I am paying for this trip myself, so I want the extra spending to make a noticeable difference to the journey.",
  "summary": "economy; 1 checked bag(s) per traveler; weigh nonstop value; nonstop only"
}
```

Optimal offer: synthetic_search-06_C
Label notes: Assistant-proposed under user labeling policy: Nonstop is required by the policy. This includes the bag and leaves at 10 AM; the $20 saving versus the preferred airline is substantial relative to this fare, for only 20 extra minutes.

### 1. `synthetic_search-06_A`

USD 71.66 total for 1 traveler(s); 0 connection(s); duration 140 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: AMS → BCN; 2027-01-24T06:10:00 → 2027-01-24T08:30:00; marketing VY (Vueling), operating VY (Vueling); segment duration PT140M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 30.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-06_D`

USD 107.66 total for 1 traveler(s); 0 connection(s); duration 140 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: AMS → BCN; 2027-01-24T08:30:00 → 2027-01-24T10:50:00; marketing KL (KLM), operating KL (KLM); segment duration PT140M.
  - passenger_001: cabin economy (economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 30.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-06_F`

USD 79.66 total for 1 traveler(s); 0 connection(s); duration 145 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: AMS → BCN; 2027-01-24T17:00:00 → 2027-01-24T19:25:00; marketing VY (Vueling), operating VY (Vueling); segment duration PT145M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 30.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-06_C`

USD 87.66 total for 1 traveler(s); 0 connection(s); duration 160 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: AMS → BCN; 2027-01-24T10:00:00 → 2027-01-24T12:40:00; marketing VY (Vueling), operating VY (Vueling); segment duration PT160M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 30.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-06_B`

USD 91.66 total for 1 traveler(s); 0 connection(s); duration 150 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: AMS → BCN; 2027-01-24T09:30:00 → 2027-01-24T12:00:00; marketing KL (KLM), operating KL (KLM); segment duration PT150M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 30.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-06_E`

USD 59.66 total for 1 traveler(s); 1 connection(s); duration 320 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: AMS → FRA; 2027-01-24T11:00:00 → 2027-01-24T12:10:00; marketing VY (Vueling), operating VY (Vueling); segment duration PT70M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.
- E_segment_2: FRA → BCN; 2027-01-24T13:40:00 → 2027-01-24T16:20:00; marketing VY (Vueling), operating VY (Vueling); segment duration PT160M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 30.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-07-airline_value: NRT → ICN, 2027-02-07

Travelers: 1. Environment: test. Captured: 2026-10-25T23:49:46.061723+00:00. Candidate hash: `06ee35c451b42ad482defb1857135b00acf349ee076f01cfd025c2275ee2daf4`.

Traveler: Fly economy. Prefer Korean Air, but keep the fare reasonable and don't make me leave too early. Connections are okay.
Connection preference: connections allowed.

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
  "preferred_airline_iata_codes": [
    "KE"
  ],
  "checked_bags_per_traveler": 0,
  "require_included_checked_bags": false,
  "requirements": "Prefer Korean Air, but keep the fare reasonable and don't make me leave too early. Connections are okay.",
  "summary": "economy; 0 checked bag(s) per traveler; weigh airline value; connections allowed"
}
```

Optimal offer: synthetic_search-07_E
Label notes: Assistant-proposed under user labeling policy: The cheapest option avoids an early start and connections are allowed. Save $32 versus the preferred-airline morning flight, accepting 2 hours 50 minutes of extra travel; consistent with the budget-led first human label.

### 1. `synthetic_search-07_B`

USD 93.00 total for 1 traveler(s); 0 connection(s); duration 175 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: NRT → ICN; 2027-02-07T09:30:00 → 2027-02-07T12:25:00; marketing KE (Korean Air), operating KE (Korean Air); segment duration PT175M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 30.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-07_F`

USD 81.00 total for 1 traveler(s); 0 connection(s); duration 170 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: NRT → ICN; 2027-02-07T17:00:00 → 2027-02-07T19:50:00; marketing 7C (Jeju Air), operating 7C (Jeju Air); segment duration PT170M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 30.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-07_E`

USD 61.00 total for 1 traveler(s); 1 connection(s); duration 345 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: NRT → KIX; 2027-02-07T11:00:00 → 2027-02-07T12:22:00; marketing 7C (Jeju Air), operating 7C (Jeju Air); segment duration PT82M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.
- E_segment_2: KIX → ICN; 2027-02-07T13:52:00 → 2027-02-07T16:45:00; marketing 7C (Jeju Air), operating 7C (Jeju Air); segment duration PT173M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 30.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-07_A`

USD 73.00 total for 1 traveler(s); 0 connection(s); duration 165 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: NRT → ICN; 2027-02-07T06:10:00 → 2027-02-07T08:55:00; marketing 7C (Jeju Air), operating 7C (Jeju Air); segment duration PT165M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 30.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-07_C`

USD 89.00 total for 1 traveler(s); 0 connection(s); duration 185 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: NRT → ICN; 2027-02-07T10:00:00 → 2027-02-07T13:05:00; marketing 7C (Jeju Air), operating 7C (Jeju Air); segment duration PT185M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 30.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-07_D`

USD 109.00 total for 1 traveler(s); 0 connection(s); duration 165 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: NRT → ICN; 2027-02-07T08:30:00 → 2027-02-07T11:15:00; marketing KE (Korean Air), operating KE (Korean Air); segment duration PT165M.
  - passenger_001: cabin economy (economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 30.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-07-bags_and_schedule: NRT → ICN, 2027-02-07

Travelers: 1. Environment: test. Captured: 2026-10-25T23:49:46.061723+00:00. Candidate hash: `06ee35c451b42ad482defb1857135b00acf349ee076f01cfd025c2275ee2daf4`.

Traveler: Fly economy. I'll check one bag. I'd rather avoid a very early start if the extra cost is modest. I don't mind which airline. I am paying for this trip myself, so I want the extra spending to make a noticeable difference to the journey. Connections are okay.
Connection preference: connections allowed.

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
  "checked_bags_per_traveler": 1,
  "require_included_checked_bags": false,
  "requirements": "I'll check one bag. I'd rather avoid a very early start if the extra cost is modest. I don't mind which airline. I am paying for this trip myself, so I want the extra spending to make a noticeable difference to the journey. Connections are okay.",
  "summary": "economy; 1 checked bag(s) per traveler; weigh bags and schedule; connections allowed"
}
```

Optimal offer: synthetic_search-07_E
Label notes: Assistant-proposed under user labeling policy: The required bag is included and departure is comfortably late morning. Save $28 versus the lowest-priced daytime nonstop, accepting 2 hours 40 minutes of extra travel.

### 1. `synthetic_search-07_B`

USD 93.00 total for 1 traveler(s); 0 connection(s); duration 175 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: NRT → ICN; 2027-02-07T09:30:00 → 2027-02-07T12:25:00; marketing KE (Korean Air), operating KE (Korean Air); segment duration PT175M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 30.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-07_F`

USD 81.00 total for 1 traveler(s); 0 connection(s); duration 170 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: NRT → ICN; 2027-02-07T17:00:00 → 2027-02-07T19:50:00; marketing 7C (Jeju Air), operating 7C (Jeju Air); segment duration PT170M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 30.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-07_E`

USD 61.00 total for 1 traveler(s); 1 connection(s); duration 345 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: NRT → KIX; 2027-02-07T11:00:00 → 2027-02-07T12:22:00; marketing 7C (Jeju Air), operating 7C (Jeju Air); segment duration PT82M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.
- E_segment_2: KIX → ICN; 2027-02-07T13:52:00 → 2027-02-07T16:45:00; marketing 7C (Jeju Air), operating 7C (Jeju Air); segment duration PT173M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 30.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-07_A`

USD 73.00 total for 1 traveler(s); 0 connection(s); duration 165 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: NRT → ICN; 2027-02-07T06:10:00 → 2027-02-07T08:55:00; marketing 7C (Jeju Air), operating 7C (Jeju Air); segment duration PT165M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 30.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-07_C`

USD 89.00 total for 1 traveler(s); 0 connection(s); duration 185 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: NRT → ICN; 2027-02-07T10:00:00 → 2027-02-07T13:05:00; marketing 7C (Jeju Air), operating 7C (Jeju Air); segment duration PT185M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 30.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-07_D`

USD 109.00 total for 1 traveler(s); 0 connection(s); duration 165 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: NRT → ICN; 2027-02-07T08:30:00 → 2027-02-07T11:15:00; marketing KE (Korean Air), operating KE (Korean Air); segment duration PT165M.
  - passenger_001: cabin economy (economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 30.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-08-connection_saving: SYD → MEL, 2027-02-21

Travelers: 1. Environment: test. Captured: 2026-10-25T23:49:47.997623+00:00. Candidate hash: `f70c22cf155e1cbea03afa1ac172fd1ee6c094f86f1cd4a48671266497e3515a`.

Traveler: Fly economy. Connections are okay for a worthwhile saving, but don't make the trip much longer for a small discount.
Connection preference: connections allowed.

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
  "requirements": "Connections are okay for a worthwhile saving, but don't make the trip much longer for a small discount.",
  "summary": "economy; 0 checked bag(s) per traveler; weigh connection saving; connections allowed"
}
```

Optimal offer: synthetic_search-08_F
Label notes: Assistant-proposed under user labeling policy: The connection saves only $20 while adding almost three hours to a short domestic trip. An $8 premium over the early nonstop avoids a 6:10 AM departure.

### 1. `synthetic_search-08_F`

USD 68.00 total for 1 traveler(s); 0 connection(s); duration 100 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: SYD → MEL; 2027-02-21T17:00:00 → 2027-02-21T18:40:00; marketing VA (Virgin Australia), operating VA (Virgin Australia); segment duration PT100M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 30.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-08_E`

USD 48.00 total for 1 traveler(s); 1 connection(s); duration 275 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: SYD → ADL; 2027-02-21T11:00:00 → 2027-02-21T11:17:00; marketing VA (Virgin Australia), operating VA (Virgin Australia); segment duration PT47M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.
- E_segment_2: ADL → MEL; 2027-02-21T12:47:00 → 2027-02-21T15:35:00; marketing VA (Virgin Australia), operating VA (Virgin Australia); segment duration PT138M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 30.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-08_C`

USD 76.00 total for 1 traveler(s); 0 connection(s); duration 115 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: SYD → MEL; 2027-02-21T10:00:00 → 2027-02-21T11:55:00; marketing VA (Virgin Australia), operating VA (Virgin Australia); segment duration PT115M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 30.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-08_D`

USD 96.00 total for 1 traveler(s); 0 connection(s); duration 95 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: SYD → MEL; 2027-02-21T08:30:00 → 2027-02-21T10:05:00; marketing QF (Qantas), operating QF (Qantas); segment duration PT95M.
  - passenger_001: cabin economy (economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 30.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-08_A`

USD 60.00 total for 1 traveler(s); 0 connection(s); duration 95 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: SYD → MEL; 2027-02-21T06:10:00 → 2027-02-21T07:45:00; marketing VA (Virgin Australia), operating VA (Virgin Australia); segment duration PT95M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 30.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-08_B`

USD 80.00 total for 1 traveler(s); 0 connection(s); duration 105 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: SYD → MEL; 2027-02-21T09:30:00 → 2027-02-21T11:15:00; marketing QF (Qantas), operating QF (Qantas); segment duration PT105M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 30.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-08-loyalty_and_two_bags: SYD → MEL, 2027-02-21

Travelers: 1. Environment: test. Captured: 2026-10-25T23:49:47.997623+00:00. Candidate hash: `f70c22cf155e1cbea03afa1ac172fd1ee6c094f86f1cd4a48671266497e3515a`.

Traveler: Fly economy. I'll check two bags and prefer Qantas. I'm willing to pay a modest premium to fly with them. I am paying for this trip myself, so I want the extra spending to make a noticeable difference to the journey. Connections are okay.
Connection preference: connections allowed.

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
  "preferred_airline_iata_codes": [
    "QF"
  ],
  "checked_bags_per_traveler": 2,
  "require_included_checked_bags": false,
  "requirements": "I'll check two bags and prefer Qantas. I'm willing to pay a modest premium to fly with them. I am paying for this trip myself, so I want the extra spending to make a noticeable difference to the journey. Connections are okay.",
  "summary": "economy; 2 checked bag(s) per traveler; weigh loyalty and two bags; connections allowed"
}
```

Optimal offer: synthetic_search-08_D
Label notes: Assistant-proposed under user labeling policy: The preferred airline includes both bags and is the cheapest nonstop after bag fees. Paying $18 more than the connection avoids three hours of extra travel.

### 1. `synthetic_search-08_F`

USD 68.00 total for 1 traveler(s); 0 connection(s); duration 100 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: SYD → MEL; 2027-02-21T17:00:00 → 2027-02-21T18:40:00; marketing VA (Virgin Australia), operating VA (Virgin Australia); segment duration PT100M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 30.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-08_E`

USD 48.00 total for 1 traveler(s); 1 connection(s); duration 275 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: SYD → ADL; 2027-02-21T11:00:00 → 2027-02-21T11:17:00; marketing VA (Virgin Australia), operating VA (Virgin Australia); segment duration PT47M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.
- E_segment_2: ADL → MEL; 2027-02-21T12:47:00 → 2027-02-21T15:35:00; marketing VA (Virgin Australia), operating VA (Virgin Australia); segment duration PT138M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 30.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-08_C`

USD 76.00 total for 1 traveler(s); 0 connection(s); duration 115 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: SYD → MEL; 2027-02-21T10:00:00 → 2027-02-21T11:55:00; marketing VA (Virgin Australia), operating VA (Virgin Australia); segment duration PT115M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 30.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-08_D`

USD 96.00 total for 1 traveler(s); 0 connection(s); duration 95 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: SYD → MEL; 2027-02-21T08:30:00 → 2027-02-21T10:05:00; marketing QF (Qantas), operating QF (Qantas); segment duration PT95M.
  - passenger_001: cabin economy (economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 30.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-08_A`

USD 60.00 total for 1 traveler(s); 0 connection(s); duration 95 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: SYD → MEL; 2027-02-21T06:10:00 → 2027-02-21T07:45:00; marketing VA (Virgin Australia), operating VA (Virgin Australia); segment duration PT95M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 30.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-08_B`

USD 80.00 total for 1 traveler(s); 0 connection(s); duration 105 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: SYD → MEL; 2027-02-21T09:30:00 → 2027-02-21T11:15:00; marketing QF (Qantas), operating QF (Qantas); segment duration PT105M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 30.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-09-workday_vs_cost: ORD → DEN, 2027-03-07

Travelers: 1. Environment: test. Captured: 2026-10-25T23:50:02.944080+00:00. Candidate hash: `3b70b7377228fb9fea35341d907bf54419dd08c9bc22139c32b09b884ea38d36`.

Traveler: Fly economy. I'd like to work most of the day before flying, unless leaving earlier saves enough to be worth it. Connections are okay.
Connection preference: connections allowed.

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
  "requirements": "I'd like to work most of the day before flying, unless leaving earlier saves enough to be worth it. Connections are okay.",
  "summary": "economy; 0 checked bag(s) per traveler; weigh workday vs cost; connections allowed"
}
```

Optimal offer: synthetic_search-09_F
Label notes: Assistant-proposed under user labeling policy: This 5 PM nonstop preserves the workday. The early flight saves only $8, and the connection saves just $20 while disrupting the day and adding almost three hours.

### 1. `synthetic_search-09_F`

USD 86.96 total for 1 traveler(s); 0 connection(s); duration 165 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: ORD → DEN; 2027-03-07T17:00:00 → 2027-03-07T18:45:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT165M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 30.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-09_A`

USD 78.96 total for 1 traveler(s); 0 connection(s); duration 160 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: ORD → DEN; 2027-03-07T06:10:00 → 2027-03-07T07:50:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT160M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 30.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-09_B`

USD 98.96 total for 1 traveler(s); 0 connection(s); duration 170 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: ORD → DEN; 2027-03-07T09:30:00 → 2027-03-07T11:20:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT170M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 30.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-09_D`

USD 114.96 total for 1 traveler(s); 0 connection(s); duration 160 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: ORD → DEN; 2027-03-07T08:30:00 → 2027-03-07T10:10:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT160M.
  - passenger_001: cabin economy (economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 30.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-09_E`

USD 66.96 total for 1 traveler(s); 1 connection(s); duration 340 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: ORD → DFW; 2027-03-07T11:00:00 → 2027-03-07T12:20:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT80M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.
- E_segment_2: DFW → DEN; 2027-03-07T13:50:00 → 2027-03-07T15:40:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT170M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 30.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-09_C`

USD 94.96 total for 1 traveler(s); 0 connection(s); duration 180 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: ORD → DEN; 2027-03-07T10:00:00 → 2027-03-07T12:00:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT180M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 30.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-09-nonstop_value: ORD → DEN, 2027-03-07

Travelers: 1. Environment: test. Captured: 2026-10-25T23:50:02.944080+00:00. Candidate hash: `3b70b7377228fb9fea35341d907bf54419dd08c9bc22139c32b09b884ea38d36`.

Traveler: Fly economy. Nonstop only. I'll check one bag and prefer United Airlines, but loyalty shouldn't outweigh a much better overall deal. I'd rather avoid a very early start. I am paying for this trip myself, so I want the extra spending to make a noticeable difference to the journey.
Connection preference: nonstop only.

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
  "preferred_airline_iata_codes": [
    "UA"
  ],
  "checked_bags_per_traveler": 1,
  "require_included_checked_bags": false,
  "requirements": "Nonstop only. I'll check one bag and prefer United Airlines, but loyalty shouldn't outweigh a much better overall deal. I'd rather avoid a very early start. I am paying for this trip myself, so I want the extra spending to make a noticeable difference to the journey.",
  "summary": "economy; 1 checked bag(s) per traveler; weigh nonstop value; nonstop only"
}
```

Optimal offer: synthetic_search-09_C
Label notes: Assistant-proposed under user labeling policy: Keep the primary choice nonstop. The bag-inclusive 10 AM flight saves $20 versus the preferred-airline bundle, a meaningful premium relative to the fare for only 20 minutes saved.

### 1. `synthetic_search-09_F`

USD 86.96 total for 1 traveler(s); 0 connection(s); duration 165 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: ORD → DEN; 2027-03-07T17:00:00 → 2027-03-07T18:45:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT165M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 30.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-09_A`

USD 78.96 total for 1 traveler(s); 0 connection(s); duration 160 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: ORD → DEN; 2027-03-07T06:10:00 → 2027-03-07T07:50:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT160M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 30.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-09_B`

USD 98.96 total for 1 traveler(s); 0 connection(s); duration 170 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: ORD → DEN; 2027-03-07T09:30:00 → 2027-03-07T11:20:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT170M.
  - passenger_001: cabin economy (economy); checked bags 0; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 30.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-09_D`

USD 114.96 total for 1 traveler(s); 0 connection(s); duration 160 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: ORD → DEN; 2027-03-07T08:30:00 → 2027-03-07T10:10:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT160M.
  - passenger_001: cabin economy (economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 30.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-09_E`

USD 66.96 total for 1 traveler(s); 1 connection(s); duration 340 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: ORD → DFW; 2027-03-07T11:00:00 → 2027-03-07T12:20:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT80M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.
- E_segment_2: DFW → DEN; 2027-03-07T13:50:00 → 2027-03-07T15:40:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT170M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 30.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-09_C`

USD 94.96 total for 1 traveler(s); 0 connection(s); duration 180 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: ORD → DEN; 2027-03-07T10:00:00 → 2027-03-07T12:00:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT180M.
  - passenger_001: cabin economy (economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 30.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-10-airline_value: LHR → JFK, 2027-03-21

Travelers: 2. Environment: test. Captured: 2026-10-25T23:50:28.886377+00:00. Candidate hash: `8b9e17b3ac7aa3e986aa5ec14101212f6a18118b1a7653aa8716384f86762318`.

Traveler: Fly premium economy. Prefer British Airways, but keep the fare reasonable and don't make me leave too early. Connections are okay.
Connection preference: connections allowed.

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
  "preferred_airline_iata_codes": [
    "BA"
  ],
  "checked_bags_per_traveler": 0,
  "require_included_checked_bags": false,
  "requirements": "Prefer British Airways, but keep the fare reasonable and don't make me leave too early. Connections are okay.",
  "summary": "premium economy; 0 checked bag(s) per traveler; weigh airline value; connections allowed"
}
```

Optimal offer: synthetic_search-10_B
Label notes: Assistant-proposed under user labeling policy: The preferred airline at 9:30 AM costs about $15.36 more per traveler than the late-afternoon nonstop, a modest premium. It avoids the early start; the connection saves about $40.95 per person but adds almost three hours.

### 1. `synthetic_search-10_E`

USD 609.05 total for 2 traveler(s); 1 connection(s); duration 660 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: LHR → DUB; 2027-03-21T11:00:00 → 2027-03-21T15:00:00; marketing VS (Virgin Atlantic), operating VS (Virgin Atlantic); segment duration PT240M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.
- E_segment_2: DUB → JFK; 2027-03-21T16:30:00 → 2027-03-21T18:00:00; marketing VS (Virgin Atlantic), operating VS (Virgin Atlantic); segment duration PT330M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 30.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- E_bag_passenger_002: USD 30.00; passengers passenger_002; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-10_D`

USD 731.89 total for 2 traveler(s); 0 connection(s); duration 480 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: LHR → JFK; 2027-03-21T08:30:00 → 2027-03-21T12:30:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT480M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 3; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 3; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 30.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- D_bag_passenger_002: USD 30.00; passengers passenger_002; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-10_A`

USD 639.76 total for 2 traveler(s); 0 connection(s); duration 480 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: LHR → JFK; 2027-03-21T06:10:00 → 2027-03-21T10:10:00; marketing VS (Virgin Atlantic), operating VS (Virgin Atlantic); segment duration PT480M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 30.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- A_bag_passenger_002: USD 30.00; passengers passenger_002; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-10_C`

USD 680.70 total for 2 traveler(s); 0 connection(s); duration 500 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: LHR → JFK; 2027-03-21T10:00:00 → 2027-03-21T14:20:00; marketing VS (Virgin Atlantic), operating VS (Virgin Atlantic); segment duration PT500M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 30.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- C_bag_passenger_002: USD 30.00; passengers passenger_002; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-10_B`

USD 690.94 total for 2 traveler(s); 0 connection(s); duration 490 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: LHR → JFK; 2027-03-21T09:30:00 → 2027-03-21T13:40:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT490M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 30.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- B_bag_passenger_002: USD 30.00; passengers passenger_002; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-10_F`

USD 660.23 total for 2 traveler(s); 0 connection(s); duration 485 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: LHR → JFK; 2027-03-21T17:00:00 → 2027-03-21T21:05:00; marketing VS (Virgin Atlantic), operating VS (Virgin Atlantic); segment duration PT485M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 30.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- F_bag_passenger_002: USD 30.00; passengers passenger_002; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-10-bags_and_schedule: LHR → JFK, 2027-03-21

Travelers: 2. Environment: test. Captured: 2026-10-25T23:50:28.886377+00:00. Candidate hash: `8b9e17b3ac7aa3e986aa5ec14101212f6a18118b1a7653aa8716384f86762318`.

Traveler: Fly premium economy. I'll check one bag. I'd rather avoid a very early start if the extra cost is modest. I don't mind which airline. I am paying for this trip myself, so I want the extra spending to make a noticeable difference to the journey. Connections are okay.
Connection preference: connections allowed.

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
  "checked_bags_per_traveler": 1,
  "require_included_checked_bags": false,
  "requirements": "I'll check one bag. I'd rather avoid a very early start if the extra cost is modest. I don't mind which airline. I am paying for this trip myself, so I want the extra spending to make a noticeable difference to the journey. Connections are okay.",
  "summary": "premium economy; 1 checked bag(s) per traveler; weigh bags and schedule; connections allowed"
}
```

Optimal offer: synthetic_search-10_F
Label notes: Assistant-proposed under user labeling policy: The required bag is included and 5 PM avoids an early start. Pay about $25.59 more per traveler than the connection to avoid nearly three extra hours; a modest premium on this long-haul fare.

### 1. `synthetic_search-10_E`

USD 609.05 total for 2 traveler(s); 1 connection(s); duration 660 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: LHR → DUB; 2027-03-21T11:00:00 → 2027-03-21T15:00:00; marketing VS (Virgin Atlantic), operating VS (Virgin Atlantic); segment duration PT240M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.
- E_segment_2: DUB → JFK; 2027-03-21T16:30:00 → 2027-03-21T18:00:00; marketing VS (Virgin Atlantic), operating VS (Virgin Atlantic); segment duration PT330M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 30.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- E_bag_passenger_002: USD 30.00; passengers passenger_002; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-10_D`

USD 731.89 total for 2 traveler(s); 0 connection(s); duration 480 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: LHR → JFK; 2027-03-21T08:30:00 → 2027-03-21T12:30:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT480M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 3; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 3; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 30.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- D_bag_passenger_002: USD 30.00; passengers passenger_002; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-10_A`

USD 639.76 total for 2 traveler(s); 0 connection(s); duration 480 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: LHR → JFK; 2027-03-21T06:10:00 → 2027-03-21T10:10:00; marketing VS (Virgin Atlantic), operating VS (Virgin Atlantic); segment duration PT480M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 30.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- A_bag_passenger_002: USD 30.00; passengers passenger_002; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-10_C`

USD 680.70 total for 2 traveler(s); 0 connection(s); duration 500 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: LHR → JFK; 2027-03-21T10:00:00 → 2027-03-21T14:20:00; marketing VS (Virgin Atlantic), operating VS (Virgin Atlantic); segment duration PT500M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 30.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- C_bag_passenger_002: USD 30.00; passengers passenger_002; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-10_B`

USD 690.94 total for 2 traveler(s); 0 connection(s); duration 490 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: LHR → JFK; 2027-03-21T09:30:00 → 2027-03-21T13:40:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT490M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 30.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- B_bag_passenger_002: USD 30.00; passengers passenger_002; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-10_F`

USD 660.23 total for 2 traveler(s); 0 connection(s); duration 485 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: LHR → JFK; 2027-03-21T17:00:00 → 2027-03-21T21:05:00; marketing VS (Virgin Atlantic), operating VS (Virgin Atlantic); segment duration PT485M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 30.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- F_bag_passenger_002: USD 30.00; passengers passenger_002; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-11-connection_saving: SFO → NRT, 2027-04-04

Travelers: 2. Environment: test. Captured: 2026-10-25T23:50:57.255527+00:00. Candidate hash: `2dc03505c75782fe916f4f850ae79a7a68a874fff38da7810cd8be1e7d0936b6`.

Traveler: Fly premium economy. A connection is fine if the savings are worthwhile, but I'd rather avoid a long travel day.
Connection preference: connections allowed.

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
  "requirements": "A connection is fine if the savings are worthwhile, but I'd rather avoid a long travel day.",
  "summary": "premium economy; 0 checked bag(s) per traveler; weigh connection saving; connections allowed"
}
```

Optimal offer: synthetic_search-11_F
Label notes: Assistant-proposed under user labeling policy: The connection saves about $37.56 per traveler but adds almost three hours to an already long journey. This nonstop avoids the 6:10 AM start for about $15.02 more per person.

### 1. `synthetic_search-11_E`

USD 893.79 total for 2 traveler(s); 1 connection(s); duration 840 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: SFO → SEA; 2027-04-04T11:00:00 → 2027-04-04T16:30:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT330M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.
- E_segment_2: SEA → NRT; 2027-04-04T18:00:00 → 2027-04-05T17:00:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT420M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 31.92; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- E_bag_passenger_002: USD 31.92; passengers passenger_002; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-11_A`

USD 938.86 total for 2 traveler(s); 0 connection(s); duration 660 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: SFO → NRT; 2027-04-04T06:10:00 → 2027-04-05T09:10:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT660M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 31.92; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- A_bag_passenger_002: USD 31.92; passengers passenger_002; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-11_D`

USD 1074.06 total for 2 traveler(s); 0 connection(s); duration 660 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: SFO → NRT; 2027-04-04T08:30:00 → 2027-04-05T11:30:00; marketing NH (ANA), operating NH (ANA); segment duration PT660M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 3; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 3; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 31.92; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- D_bag_passenger_002: USD 31.92; passengers passenger_002; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-11_C`

USD 998.95 total for 2 traveler(s); 0 connection(s); duration 680 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: SFO → NRT; 2027-04-04T10:00:00 → 2027-04-05T13:20:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT680M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 31.92; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- C_bag_passenger_002: USD 31.92; passengers passenger_002; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-11_B`

USD 1013.97 total for 2 traveler(s); 0 connection(s); duration 670 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: SFO → NRT; 2027-04-04T09:30:00 → 2027-04-05T12:40:00; marketing NH (ANA), operating NH (ANA); segment duration PT670M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 31.92; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- B_bag_passenger_002: USD 31.92; passengers passenger_002; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-11_F`

USD 968.90 total for 2 traveler(s); 0 connection(s); duration 665 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: SFO → NRT; 2027-04-04T17:00:00 → 2027-04-05T20:05:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT665M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 31.92; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- F_bag_passenger_002: USD 31.92; passengers passenger_002; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-11-loyalty_and_two_bags: SFO → NRT, 2027-04-04

Travelers: 2. Environment: test. Captured: 2026-10-25T23:50:57.255527+00:00. Candidate hash: `2dc03505c75782fe916f4f850ae79a7a68a874fff38da7810cd8be1e7d0936b6`.

Traveler: Fly premium economy. I'll check two bags and prefer ANA. I'm willing to pay a modest premium to fly with them. I am paying for this trip myself, so I want the extra spending to make a noticeable difference to the journey. Connections are okay.
Connection preference: connections allowed.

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
  "preferred_airline_iata_codes": [
    "NH"
  ],
  "checked_bags_per_traveler": 2,
  "require_included_checked_bags": false,
  "requirements": "I'll check two bags and prefer ANA. I'm willing to pay a modest premium to fly with them. I am paying for this trip myself, so I want the extra spending to make a noticeable difference to the journey. Connections are okay.",
  "summary": "premium economy; 2 checked bag(s) per traveler; weigh loyalty and two bags; connections allowed"
}
```

Optimal offer: synthetic_search-11_D
Label notes: Assistant-proposed under user labeling policy: ANA is preferred and both bags are included. Its premium over the daytime United nonstop is about $37.56 per traveler, while it is slightly cheaper and faster than the other ANA option after bag fees.

### 1. `synthetic_search-11_E`

USD 893.79 total for 2 traveler(s); 1 connection(s); duration 840 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: SFO → SEA; 2027-04-04T11:00:00 → 2027-04-04T16:30:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT330M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.
- E_segment_2: SEA → NRT; 2027-04-04T18:00:00 → 2027-04-05T17:00:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT420M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 31.92; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- E_bag_passenger_002: USD 31.92; passengers passenger_002; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-11_A`

USD 938.86 total for 2 traveler(s); 0 connection(s); duration 660 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: SFO → NRT; 2027-04-04T06:10:00 → 2027-04-05T09:10:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT660M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 31.92; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- A_bag_passenger_002: USD 31.92; passengers passenger_002; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-11_D`

USD 1074.06 total for 2 traveler(s); 0 connection(s); duration 660 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: SFO → NRT; 2027-04-04T08:30:00 → 2027-04-05T11:30:00; marketing NH (ANA), operating NH (ANA); segment duration PT660M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 3; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 3; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 31.92; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- D_bag_passenger_002: USD 31.92; passengers passenger_002; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-11_C`

USD 998.95 total for 2 traveler(s); 0 connection(s); duration 680 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: SFO → NRT; 2027-04-04T10:00:00 → 2027-04-05T13:20:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT680M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 31.92; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- C_bag_passenger_002: USD 31.92; passengers passenger_002; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-11_B`

USD 1013.97 total for 2 traveler(s); 0 connection(s); duration 670 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: SFO → NRT; 2027-04-04T09:30:00 → 2027-04-05T12:40:00; marketing NH (ANA), operating NH (ANA); segment duration PT670M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 31.92; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- B_bag_passenger_002: USD 31.92; passengers passenger_002; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-11_F`

USD 968.90 total for 2 traveler(s); 0 connection(s); duration 665 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: SFO → NRT; 2027-04-04T17:00:00 → 2027-04-05T20:05:00; marketing UA (United Airlines), operating UA (United Airlines); segment duration PT665M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 31.92; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- F_bag_passenger_002: USD 31.92; passengers passenger_002; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-12-workday_vs_cost: JFK → CDG, 2027-04-18

Travelers: 2. Environment: test. Captured: 2026-10-25T23:51:21.870165+00:00. Candidate hash: `70bfc1fea9f5490297ce98fc9c18ac8535afd8363a197dae2ec09a05f9fd54e7`.

Traveler: Fly premium economy. I'd rather finish most of my working day before heading to the airport. I can leave earlier to save a worthwhile amount, and I'd prefer a short journey. Connections are okay.
Connection preference: connections allowed.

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
  "requirements": "I'd rather finish most of my working day before heading to the airport. I can leave earlier to save a worthwhile amount, and I'd prefer a short journey. Connections are okay.",
  "summary": "premium economy; 0 checked bag(s) per traveler; weigh workday vs cost; connections allowed"
}
```

Optimal offer: synthetic_search-12_F
Label notes: Assistant-proposed under user labeling policy: The 5 PM nonstop preserves most of the workday. Savings from the early nonstop are only about $10.85 per person; the connection requires leaving at 11 AM and adds almost three hours for about $27.13 saved each.

### 1. `synthetic_search-12_D`

USD 775.93 total for 2 traveler(s); 0 connection(s); duration 440 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: JFK → CDG; 2027-04-18T08:30:00 → 2027-04-18T21:50:00; marketing AF (Air France), operating AF (Air France); segment duration PT440M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 3; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 3; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 30.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- D_bag_passenger_002: USD 30.00; passengers passenger_002; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-12_B`

USD 732.52 total for 2 traveler(s); 0 connection(s); duration 450 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: JFK → CDG; 2027-04-18T09:30:00 → 2027-04-18T23:00:00; marketing AF (Air France), operating AF (Air France); segment duration PT450M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 30.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- B_bag_passenger_002: USD 30.00; passengers passenger_002; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-12_F`

USD 699.96 total for 2 traveler(s); 0 connection(s); duration 445 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: JFK → CDG; 2027-04-18T17:00:00 → 2027-04-19T06:25:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT445M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 30.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- F_bag_passenger_002: USD 30.00; passengers passenger_002; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-12_E`

USD 645.70 total for 2 traveler(s); 1 connection(s); duration 620 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: JFK → LHR; 2027-04-18T11:00:00 → 2027-04-18T19:40:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT220M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.
- E_segment_2: LHR → CDG; 2027-04-18T21:10:00 → 2027-04-19T03:20:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT310M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 30.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- E_bag_passenger_002: USD 30.00; passengers passenger_002; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-12_A`

USD 678.26 total for 2 traveler(s); 0 connection(s); duration 440 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: JFK → CDG; 2027-04-18T06:10:00 → 2027-04-18T19:30:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT440M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 30.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- A_bag_passenger_002: USD 30.00; passengers passenger_002; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-12_C`

USD 721.67 total for 2 traveler(s); 0 connection(s); duration 460 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: JFK → CDG; 2027-04-18T10:00:00 → 2027-04-18T23:40:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT460M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 30.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- C_bag_passenger_002: USD 30.00; passengers passenger_002; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-12-nonstop_value: JFK → CDG, 2027-04-18

Travelers: 2. Environment: test. Captured: 2026-10-25T23:51:21.870165+00:00. Candidate hash: `70bfc1fea9f5490297ce98fc9c18ac8535afd8363a197dae2ec09a05f9fd54e7`.

Traveler: Fly premium economy. Nonstop only. I'll check one bag and prefer Air France, but loyalty shouldn't outweigh a much better overall deal. I'd rather avoid a very early start. I am paying for this trip myself, so I want the extra spending to make a noticeable difference to the journey.
Connection preference: nonstop only.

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
  "preferred_airline_iata_codes": [
    "AF"
  ],
  "checked_bags_per_traveler": 1,
  "require_included_checked_bags": false,
  "requirements": "Nonstop only. I'll check one bag and prefer Air France, but loyalty shouldn't outweigh a much better overall deal. I'd rather avoid a very early start. I am paying for this trip myself, so I want the extra spending to make a noticeable difference to the journey.",
  "summary": "premium economy; 1 checked bag(s) per traveler; weigh nonstop value; nonstop only"
}
```

Optimal offer: synthetic_search-12_B
Label notes: Assistant-proposed under user labeling policy: Select nonstop under the policy. The preferred airline costs about $16.28 more per traveler than the late-afternoon Delta nonstop, a modest premium, and the required bag is already included.

### 1. `synthetic_search-12_D`

USD 775.93 total for 2 traveler(s); 0 connection(s); duration 440 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: JFK → CDG; 2027-04-18T08:30:00 → 2027-04-18T21:50:00; marketing AF (Air France), operating AF (Air France); segment duration PT440M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 3; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 3; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 30.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- D_bag_passenger_002: USD 30.00; passengers passenger_002; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-12_B`

USD 732.52 total for 2 traveler(s); 0 connection(s); duration 450 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: JFK → CDG; 2027-04-18T09:30:00 → 2027-04-18T23:00:00; marketing AF (Air France), operating AF (Air France); segment duration PT450M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 30.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- B_bag_passenger_002: USD 30.00; passengers passenger_002; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-12_F`

USD 699.96 total for 2 traveler(s); 0 connection(s); duration 445 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: JFK → CDG; 2027-04-18T17:00:00 → 2027-04-19T06:25:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT445M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 30.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- F_bag_passenger_002: USD 30.00; passengers passenger_002; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-12_E`

USD 645.70 total for 2 traveler(s); 1 connection(s); duration 620 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: JFK → LHR; 2027-04-18T11:00:00 → 2027-04-18T19:40:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT220M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.
- E_segment_2: LHR → CDG; 2027-04-18T21:10:00 → 2027-04-19T03:20:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT310M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 30.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- E_bag_passenger_002: USD 30.00; passengers passenger_002; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-12_A`

USD 678.26 total for 2 traveler(s); 0 connection(s); duration 440 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: JFK → CDG; 2027-04-18T06:10:00 → 2027-04-18T19:30:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT440M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 30.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- A_bag_passenger_002: USD 30.00; passengers passenger_002; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-12_C`

USD 721.67 total for 2 traveler(s); 0 connection(s); duration 460 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: JFK → CDG; 2027-04-18T10:00:00 → 2027-04-18T23:40:00; marketing DL (Delta Air Lines), operating DL (Delta Air Lines); segment duration PT460M.
  - passenger_001: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.
  - passenger_002: cabin premium_economy (premium economy); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 30.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- C_bag_passenger_002: USD 30.00; passengers passenger_002; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-13-airline_value: JFK → LHR, 2027-05-02

Travelers: 2. Environment: test. Captured: 2026-10-25T23:51:45.331784+00:00. Candidate hash: `4a1341eaaac08994f3d3082e812a09ce1b4a7f16aaf9092a887696f3e5a863ce`.

Traveler: Fly business. I prefer British Airways because I collect their miles, but I don't want to pay a lot extra just for the airline. A reasonable departure time matters too. Connections are okay.
Connection preference: connections allowed.

Translated preferences:

```json
{
  "cabin_class": "business",
  "max_connections": null,
  "departure_time_from": null,
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": null,
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [
    "BA"
  ],
  "checked_bags_per_traveler": 0,
  "require_included_checked_bags": false,
  "requirements": "I prefer British Airways because I collect their miles, but I don't want to pay a lot extra just for the airline. A reasonable departure time matters too. Connections are okay.",
  "summary": "business; 0 checked bag(s) per traveler; weigh airline value; connections allowed"
}
```

Optimal offer: synthetic_search-13_B
Label notes: Assistant-proposed under user labeling policy: The preferred airline leaves at 9:30 AM. Its premium over the late-afternoon nonstop is about $63.40 per traveler, around 4.7 percent, which is modest for this business-class fare; the cheaper connection adds almost three hours.

### 1. `synthetic_search-13_F`

USD 2726.32 total for 2 traveler(s); 0 connection(s); duration 435 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: JFK → LHR; 2027-05-02T17:00:00 → 2027-05-03T05:15:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT435M.
  - passenger_001: cabin business (business); checked bags 1; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 89.82; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- F_bag_passenger_002: USD 89.82; passengers passenger_002; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-13_B`

USD 2853.12 total for 2 traveler(s); 0 connection(s); duration 440 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: JFK → LHR; 2027-05-02T09:30:00 → 2027-05-02T21:50:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT440M.
  - passenger_001: cabin business (business); checked bags 1; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 89.82; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- B_bag_passenger_002: USD 89.82; passengers passenger_002; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-13_A`

USD 2641.78 total for 2 traveler(s); 0 connection(s); duration 430 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: JFK → LHR; 2027-05-02T06:10:00 → 2027-05-02T18:20:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT430M.
  - passenger_001: cabin business (business); checked bags 1; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 89.82; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- A_bag_passenger_002: USD 89.82; passengers passenger_002; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-13_C`

USD 2810.85 total for 2 traveler(s); 0 connection(s); duration 450 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: JFK → LHR; 2027-05-02T10:00:00 → 2027-05-02T22:30:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT450M.
  - passenger_001: cabin business (business); checked bags 2; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 89.82; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- C_bag_passenger_002: USD 89.82; passengers passenger_002; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-13_D`

USD 3022.20 total for 2 traveler(s); 0 connection(s); duration 430 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: JFK → LHR; 2027-05-02T08:30:00 → 2027-05-02T20:40:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT430M.
  - passenger_001: cabin business (business); checked bags 3; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 3; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 89.82; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- D_bag_passenger_002: USD 89.82; passengers passenger_002; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-13_E`

USD 2514.97 total for 2 traveler(s); 1 connection(s); duration 610 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: JFK → DUB; 2027-05-02T11:00:00 → 2027-05-02T19:35:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT215M.
  - passenger_001: cabin business (business); checked bags 2; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 2; fare basis unknown.
- E_segment_2: DUB → LHR; 2027-05-02T21:05:00 → 2027-05-03T02:10:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT305M.
  - passenger_001: cabin business (business); checked bags 2; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 89.82; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- E_bag_passenger_002: USD 89.82; passengers passenger_002; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-13-bags_and_schedule: JFK → LHR, 2027-05-02

Travelers: 2. Environment: test. Captured: 2026-10-25T23:51:45.331784+00:00. Candidate hash: `4a1341eaaac08994f3d3082e812a09ce1b4a7f16aaf9092a887696f3e5a863ce`.

Traveler: Fly business. I'll check one bag. I'd rather avoid a very early start if the extra cost is modest. I don't mind which airline. I am paying for this trip myself, so I want the extra spending to make a noticeable difference to the journey. Connections are okay.
Connection preference: connections allowed.

Translated preferences:

```json
{
  "cabin_class": "business",
  "max_connections": null,
  "departure_time_from": null,
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": null,
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [],
  "checked_bags_per_traveler": 1,
  "require_included_checked_bags": false,
  "requirements": "I'll check one bag. I'd rather avoid a very early start if the extra cost is modest. I don't mind which airline. I am paying for this trip myself, so I want the extra spending to make a noticeable difference to the journey. Connections are okay.",
  "summary": "business; 1 checked bag(s) per traveler; weigh bags and schedule; connections allowed"
}
```

Optimal offer: synthetic_search-13_F
Label notes: Assistant-proposed under user labeling policy: The bag is included and 5 PM avoids an early start. Pay about $105.68 per traveler over the connection to save nearly three hours, a modest relative premium for business class; the early nonstop saves only about $42.27 each.

### 1. `synthetic_search-13_F`

USD 2726.32 total for 2 traveler(s); 0 connection(s); duration 435 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: JFK → LHR; 2027-05-02T17:00:00 → 2027-05-03T05:15:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT435M.
  - passenger_001: cabin business (business); checked bags 1; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 89.82; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- F_bag_passenger_002: USD 89.82; passengers passenger_002; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-13_B`

USD 2853.12 total for 2 traveler(s); 0 connection(s); duration 440 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: JFK → LHR; 2027-05-02T09:30:00 → 2027-05-02T21:50:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT440M.
  - passenger_001: cabin business (business); checked bags 1; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 89.82; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- B_bag_passenger_002: USD 89.82; passengers passenger_002; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-13_A`

USD 2641.78 total for 2 traveler(s); 0 connection(s); duration 430 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: JFK → LHR; 2027-05-02T06:10:00 → 2027-05-02T18:20:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT430M.
  - passenger_001: cabin business (business); checked bags 1; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 89.82; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- A_bag_passenger_002: USD 89.82; passengers passenger_002; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-13_C`

USD 2810.85 total for 2 traveler(s); 0 connection(s); duration 450 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: JFK → LHR; 2027-05-02T10:00:00 → 2027-05-02T22:30:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT450M.
  - passenger_001: cabin business (business); checked bags 2; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 89.82; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- C_bag_passenger_002: USD 89.82; passengers passenger_002; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-13_D`

USD 3022.20 total for 2 traveler(s); 0 connection(s); duration 430 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: JFK → LHR; 2027-05-02T08:30:00 → 2027-05-02T20:40:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT430M.
  - passenger_001: cabin business (business); checked bags 3; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 3; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 89.82; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- D_bag_passenger_002: USD 89.82; passengers passenger_002; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-13_E`

USD 2514.97 total for 2 traveler(s); 1 connection(s); duration 610 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: JFK → DUB; 2027-05-02T11:00:00 → 2027-05-02T19:35:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT215M.
  - passenger_001: cabin business (business); checked bags 2; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 2; fare basis unknown.
- E_segment_2: DUB → LHR; 2027-05-02T21:05:00 → 2027-05-03T02:10:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT305M.
  - passenger_001: cabin business (business); checked bags 2; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 89.82; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- E_bag_passenger_002: USD 89.82; passengers passenger_002; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-14-connection_saving: LAX → SYD, 2027-05-16

Travelers: 3. Environment: test. Captured: 2026-10-25T23:52:13.592958+00:00. Candidate hash: `02a3bf82218dc49e55c2cce913eb6ec1dfb1a138d637ba78aaac2884ace6852c`.

Traveler: Fly business. A connection is fine if the savings are worthwhile, but I'd rather avoid a long travel day.
Connection preference: connections allowed.

Translated preferences:

```json
{
  "cabin_class": "business",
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
  "requirements": "A connection is fine if the savings are worthwhile, but I'd rather avoid a long travel day.",
  "summary": "business; 0 checked bag(s) per traveler; weigh connection saving; connections allowed"
}
```

Optimal offer: synthetic_search-14_E
Label notes: Assistant-proposed under user labeling policy: Connections are explicitly acceptable for worthwhile savings. Save $678.60 total, $226.20 per traveler, against the practical-departure nonstop for 2 hours 55 minutes more travel; that is a meaningful saving on this group trip.

### 1. `synthetic_search-14_F`

USD 8753.91 total for 3 traveler(s); 0 connection(s); duration 905 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: LAX → SYD; 2027-05-16T17:00:00 → 2027-05-18T01:05:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT905M.
  - passenger_001: cabin business (business); checked bags 1; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 1; fare basis unknown.
  - passenger_003: cabin business (business); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 100.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- F_bag_passenger_002: USD 100.00; passengers passenger_002; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- F_bag_passenger_003: USD 100.00; passengers passenger_003; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-14_C`

USD 9025.35 total for 3 traveler(s); 0 connection(s); duration 920 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: LAX → SYD; 2027-05-16T10:00:00 → 2027-05-17T18:20:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT920M.
  - passenger_001: cabin business (business); checked bags 2; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 2; fare basis unknown.
  - passenger_003: cabin business (business); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 100.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- C_bag_passenger_002: USD 100.00; passengers passenger_002; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- C_bag_passenger_003: USD 100.00; passengers passenger_003; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-14_E`

USD 8075.31 total for 3 traveler(s); 1 connection(s); duration 1080 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: LAX → BNE; 2027-05-16T11:00:00 → 2027-05-17T11:30:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT450M.
  - passenger_001: cabin business (business); checked bags 2; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 2; fare basis unknown.
  - passenger_003: cabin business (business); checked bags 2; fare basis unknown.
- E_segment_2: BNE → SYD; 2027-05-17T13:00:00 → 2027-05-17T22:00:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT540M.
  - passenger_001: cabin business (business); checked bags 2; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 2; fare basis unknown.
  - passenger_003: cabin business (business); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 100.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- E_bag_passenger_002: USD 100.00; passengers passenger_002; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- E_bag_passenger_003: USD 100.00; passengers passenger_003; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-14_D`

USD 9703.95 total for 3 traveler(s); 0 connection(s); duration 900 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: LAX → SYD; 2027-05-16T08:30:00 → 2027-05-17T16:30:00; marketing QF (Qantas), operating QF (Qantas); segment duration PT900M.
  - passenger_001: cabin business (business); checked bags 3; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 3; fare basis unknown.
  - passenger_003: cabin business (business); checked bags 3; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 100.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- D_bag_passenger_002: USD 100.00; passengers passenger_002; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- D_bag_passenger_003: USD 100.00; passengers passenger_003; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-14_B`

USD 9161.07 total for 3 traveler(s); 0 connection(s); duration 910 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: LAX → SYD; 2027-05-16T09:30:00 → 2027-05-17T17:40:00; marketing QF (Qantas), operating QF (Qantas); segment duration PT910M.
  - passenger_001: cabin business (business); checked bags 1; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 1; fare basis unknown.
  - passenger_003: cabin business (business); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 100.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- B_bag_passenger_002: USD 100.00; passengers passenger_002; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- B_bag_passenger_003: USD 100.00; passengers passenger_003; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-14_A`

USD 8482.47 total for 3 traveler(s); 0 connection(s); duration 900 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: LAX → SYD; 2027-05-16T06:10:00 → 2027-05-17T14:10:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT900M.
  - passenger_001: cabin business (business); checked bags 1; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 1; fare basis unknown.
  - passenger_003: cabin business (business); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 100.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- A_bag_passenger_002: USD 100.00; passengers passenger_002; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- A_bag_passenger_003: USD 100.00; passengers passenger_003; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-14-loyalty_and_two_bags: LAX → SYD, 2027-05-16

Travelers: 3. Environment: test. Captured: 2026-10-25T23:52:13.592958+00:00. Candidate hash: `02a3bf82218dc49e55c2cce913eb6ec1dfb1a138d637ba78aaac2884ace6852c`.

Traveler: Fly business. I'll check two bags and prefer Qantas. I'm willing to pay a modest premium to fly with them. I am paying for this trip myself, so I want the extra spending to make a noticeable difference to the journey. Connections are okay.
Connection preference: connections allowed.

Translated preferences:

```json
{
  "cabin_class": "business",
  "max_connections": null,
  "departure_time_from": null,
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": null,
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [
    "QF"
  ],
  "checked_bags_per_traveler": 2,
  "require_included_checked_bags": false,
  "requirements": "I'll check two bags and prefer Qantas. I'm willing to pay a modest premium to fly with them. I am paying for this trip myself, so I want the extra spending to make a noticeable difference to the journey. Connections are okay.",
  "summary": "business; 2 checked bag(s) per traveler; weigh loyalty and two bags; connections allowed"
}
```

Optimal offer: synthetic_search-14_B
Label notes: Assistant-proposed under user labeling policy: Qantas is preferred. After adding the second bag, its premium over the daytime American nonstop is about $145.24 per traveler, around 4.8 percent. Choose it over the other Qantas option, which costs more without a needed bag benefit.

### 1. `synthetic_search-14_F`

USD 8753.91 total for 3 traveler(s); 0 connection(s); duration 905 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: LAX → SYD; 2027-05-16T17:00:00 → 2027-05-18T01:05:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT905M.
  - passenger_001: cabin business (business); checked bags 1; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 1; fare basis unknown.
  - passenger_003: cabin business (business); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 100.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- F_bag_passenger_002: USD 100.00; passengers passenger_002; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- F_bag_passenger_003: USD 100.00; passengers passenger_003; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-14_C`

USD 9025.35 total for 3 traveler(s); 0 connection(s); duration 920 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: LAX → SYD; 2027-05-16T10:00:00 → 2027-05-17T18:20:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT920M.
  - passenger_001: cabin business (business); checked bags 2; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 2; fare basis unknown.
  - passenger_003: cabin business (business); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 100.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- C_bag_passenger_002: USD 100.00; passengers passenger_002; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- C_bag_passenger_003: USD 100.00; passengers passenger_003; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-14_E`

USD 8075.31 total for 3 traveler(s); 1 connection(s); duration 1080 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: LAX → BNE; 2027-05-16T11:00:00 → 2027-05-17T11:30:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT450M.
  - passenger_001: cabin business (business); checked bags 2; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 2; fare basis unknown.
  - passenger_003: cabin business (business); checked bags 2; fare basis unknown.
- E_segment_2: BNE → SYD; 2027-05-17T13:00:00 → 2027-05-17T22:00:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT540M.
  - passenger_001: cabin business (business); checked bags 2; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 2; fare basis unknown.
  - passenger_003: cabin business (business); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 100.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- E_bag_passenger_002: USD 100.00; passengers passenger_002; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- E_bag_passenger_003: USD 100.00; passengers passenger_003; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-14_D`

USD 9703.95 total for 3 traveler(s); 0 connection(s); duration 900 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: LAX → SYD; 2027-05-16T08:30:00 → 2027-05-17T16:30:00; marketing QF (Qantas), operating QF (Qantas); segment duration PT900M.
  - passenger_001: cabin business (business); checked bags 3; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 3; fare basis unknown.
  - passenger_003: cabin business (business); checked bags 3; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 100.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- D_bag_passenger_002: USD 100.00; passengers passenger_002; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- D_bag_passenger_003: USD 100.00; passengers passenger_003; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-14_B`

USD 9161.07 total for 3 traveler(s); 0 connection(s); duration 910 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: LAX → SYD; 2027-05-16T09:30:00 → 2027-05-17T17:40:00; marketing QF (Qantas), operating QF (Qantas); segment duration PT910M.
  - passenger_001: cabin business (business); checked bags 1; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 1; fare basis unknown.
  - passenger_003: cabin business (business); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 100.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- B_bag_passenger_002: USD 100.00; passengers passenger_002; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- B_bag_passenger_003: USD 100.00; passengers passenger_003; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-14_A`

USD 8482.47 total for 3 traveler(s); 0 connection(s); duration 900 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: LAX → SYD; 2027-05-16T06:10:00 → 2027-05-17T14:10:00; marketing AA (American Airlines), operating AA (American Airlines); segment duration PT900M.
  - passenger_001: cabin business (business); checked bags 1; fare basis unknown.
  - passenger_002: cabin business (business); checked bags 1; fare basis unknown.
  - passenger_003: cabin business (business); checked bags 1; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 100.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- A_bag_passenger_002: USD 100.00; passengers passenger_002; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- A_bag_passenger_003: USD 100.00; passengers passenger_003; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-15-workday_vs_cost: LHR → DXB, 2027-05-30

Travelers: 3. Environment: test. Captured: 2026-10-25T23:52:29.307391+00:00. Candidate hash: `081aaaa8cd30982ad9d31ceccd6128515c350e3ff452f710a7460d408a904241`.

Traveler: Fly first. I'd rather finish most of my working day before heading to the airport. I can leave earlier to save a worthwhile amount, and I'd prefer a short journey. Connections are okay.
Connection preference: connections allowed.

Translated preferences:

```json
{
  "cabin_class": "first",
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
  "requirements": "I'd rather finish most of my working day before heading to the airport. I can leave earlier to save a worthwhile amount, and I'd prefer a short journey. Connections are okay.",
  "summary": "first; 0 checked bag(s) per traveler; weigh workday vs cost; connections allowed"
}
```

Optimal offer: synthetic_search-15_F
Label notes: Assistant-proposed under user labeling policy: The 5 PM nonstop preserves the workday and a short journey. The early flight saves only about $101.45 per traveler, around 3.1 percent; the connection saves more but requires leaving at 11 AM and adds almost three hours.

### 1. `synthetic_search-15_D`

USD 10880.88 total for 3 traveler(s); 0 connection(s); duration 430 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: LHR → DXB; 2027-05-30T08:30:00 → 2027-05-30T18:40:00; marketing EK (Emirates), operating EK (Emirates); segment duration PT430M.
  - passenger_001: cabin first (first); checked bags 3; fare basis unknown.
  - passenger_002: cabin first (first); checked bags 3; fare basis unknown.
  - passenger_003: cabin first (first); checked bags 3; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 100.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- D_bag_passenger_002: USD 100.00; passengers passenger_002; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- D_bag_passenger_003: USD 100.00; passengers passenger_003; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-15_C`

USD 10119.98 total for 3 traveler(s); 0 connection(s); duration 450 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: LHR → DXB; 2027-05-30T10:00:00 → 2027-05-30T20:30:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT450M.
  - passenger_001: cabin first (first); checked bags 3; fare basis unknown.
  - passenger_002: cabin first (first); checked bags 3; fare basis unknown.
  - passenger_003: cabin first (first); checked bags 3; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 100.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- C_bag_passenger_002: USD 100.00; passengers passenger_002; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- C_bag_passenger_003: USD 100.00; passengers passenger_003; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-15_B`

USD 10272.16 total for 3 traveler(s); 0 connection(s); duration 440 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: LHR → DXB; 2027-05-30T09:30:00 → 2027-05-30T19:50:00; marketing EK (Emirates), operating EK (Emirates); segment duration PT440M.
  - passenger_001: cabin first (first); checked bags 2; fare basis unknown.
  - passenger_002: cabin first (first); checked bags 2; fare basis unknown.
  - passenger_003: cabin first (first); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 100.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- B_bag_passenger_002: USD 100.00; passengers passenger_002; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- B_bag_passenger_003: USD 100.00; passengers passenger_003; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-15_F`

USD 9815.62 total for 3 traveler(s); 0 connection(s); duration 435 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: LHR → DXB; 2027-05-30T17:00:00 → 2027-05-31T03:15:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT435M.
  - passenger_001: cabin first (first); checked bags 2; fare basis unknown.
  - passenger_002: cabin first (first); checked bags 2; fare basis unknown.
  - passenger_003: cabin first (first); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 100.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- F_bag_passenger_002: USD 100.00; passengers passenger_002; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- F_bag_passenger_003: USD 100.00; passengers passenger_003; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-15_E`

USD 9054.72 total for 3 traveler(s); 1 connection(s); duration 610 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: LHR → DOH; 2027-05-30T11:00:00 → 2027-05-30T16:35:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT215M.
  - passenger_001: cabin first (first); checked bags 3; fare basis unknown.
  - passenger_002: cabin first (first); checked bags 3; fare basis unknown.
  - passenger_003: cabin first (first); checked bags 3; fare basis unknown.
- E_segment_2: DOH → DXB; 2027-05-30T18:05:00 → 2027-05-31T00:10:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT305M.
  - passenger_001: cabin first (first); checked bags 3; fare basis unknown.
  - passenger_002: cabin first (first); checked bags 3; fare basis unknown.
  - passenger_003: cabin first (first); checked bags 3; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 100.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- E_bag_passenger_002: USD 100.00; passengers passenger_002; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- E_bag_passenger_003: USD 100.00; passengers passenger_003; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-15_A`

USD 9511.26 total for 3 traveler(s); 0 connection(s); duration 430 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: LHR → DXB; 2027-05-30T06:10:00 → 2027-05-30T16:20:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT430M.
  - passenger_001: cabin first (first); checked bags 2; fare basis unknown.
  - passenger_002: cabin first (first); checked bags 2; fare basis unknown.
  - passenger_003: cabin first (first); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 100.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- A_bag_passenger_002: USD 100.00; passengers passenger_002; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- A_bag_passenger_003: USD 100.00; passengers passenger_003; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}


## search-15-nonstop_value: LHR → DXB, 2027-05-30

Travelers: 3. Environment: test. Captured: 2026-10-25T23:52:29.307391+00:00. Candidate hash: `081aaaa8cd30982ad9d31ceccd6128515c350e3ff452f710a7460d408a904241`.

Traveler: Fly first. Nonstop only. I'll check one bag and prefer Emirates, but loyalty shouldn't outweigh a much better overall deal. I'd rather avoid a very early start. I am paying for this trip myself, so I want the extra spending to make a noticeable difference to the journey.
Connection preference: nonstop only.

Translated preferences:

```json
{
  "cabin_class": "first",
  "max_connections": null,
  "departure_time_from": null,
  "departure_time_to": null,
  "arrival_time_from": null,
  "arrival_time_to": null,
  "required_airline_iata_codes": [],
  "excluded_airline_iata_codes": [],
  "preferred_airline_iata_codes": [
    "EK"
  ],
  "checked_bags_per_traveler": 1,
  "require_included_checked_bags": false,
  "requirements": "Nonstop only. I'll check one bag and prefer Emirates, but loyalty shouldn't outweigh a much better overall deal. I'd rather avoid a very early start. I am paying for this trip myself, so I want the extra spending to make a noticeable difference to the journey.",
  "summary": "first; 1 checked bag(s) per traveler; weigh nonstop value; nonstop only"
}
```

Optimal offer: synthetic_search-15_B
Label notes: Assistant-proposed under user labeling policy: Choose nonstop under the policy. The preferred Emirates flight costs about $152.18 more per traveler than the late-afternoon British Airways flight, around 4.7 percent, a modest first-class premium. Extra included bags on the costlier Emirates option are not needed.

### 1. `synthetic_search-15_D`

USD 10880.88 total for 3 traveler(s); 0 connection(s); duration 430 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- D_segment_1: LHR → DXB; 2027-05-30T08:30:00 → 2027-05-30T18:40:00; marketing EK (Emirates), operating EK (Emirates); segment duration PT430M.
  - passenger_001: cabin first (first); checked bags 3; fare basis unknown.
  - passenger_002: cabin first (first); checked bags 3; fare basis unknown.
  - passenger_003: cabin first (first); checked bags 3; fare basis unknown.

Paid checked-bag services: 
- D_bag_passenger_001: USD 100.00; passengers passenger_001; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- D_bag_passenger_002: USD 100.00; passengers passenger_002; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- D_bag_passenger_003: USD 100.00; passengers passenger_003; segments D_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 2. `synthetic_search-15_C`

USD 10119.98 total for 3 traveler(s); 0 connection(s); duration 450 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- C_segment_1: LHR → DXB; 2027-05-30T10:00:00 → 2027-05-30T20:30:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT450M.
  - passenger_001: cabin first (first); checked bags 3; fare basis unknown.
  - passenger_002: cabin first (first); checked bags 3; fare basis unknown.
  - passenger_003: cabin first (first); checked bags 3; fare basis unknown.

Paid checked-bag services: 
- C_bag_passenger_001: USD 100.00; passengers passenger_001; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- C_bag_passenger_002: USD 100.00; passengers passenger_002; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- C_bag_passenger_003: USD 100.00; passengers passenger_003; segments C_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 3. `synthetic_search-15_B`

USD 10272.16 total for 3 traveler(s); 0 connection(s); duration 440 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- B_segment_1: LHR → DXB; 2027-05-30T09:30:00 → 2027-05-30T19:50:00; marketing EK (Emirates), operating EK (Emirates); segment duration PT440M.
  - passenger_001: cabin first (first); checked bags 2; fare basis unknown.
  - passenger_002: cabin first (first); checked bags 2; fare basis unknown.
  - passenger_003: cabin first (first); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- B_bag_passenger_001: USD 100.00; passengers passenger_001; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- B_bag_passenger_002: USD 100.00; passengers passenger_002; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- B_bag_passenger_003: USD 100.00; passengers passenger_003; segments B_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 4. `synthetic_search-15_F`

USD 9815.62 total for 3 traveler(s); 0 connection(s); duration 435 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- F_segment_1: LHR → DXB; 2027-05-30T17:00:00 → 2027-05-31T03:15:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT435M.
  - passenger_001: cabin first (first); checked bags 2; fare basis unknown.
  - passenger_002: cabin first (first); checked bags 2; fare basis unknown.
  - passenger_003: cabin first (first); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- F_bag_passenger_001: USD 100.00; passengers passenger_001; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- F_bag_passenger_002: USD 100.00; passengers passenger_002; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- F_bag_passenger_003: USD 100.00; passengers passenger_003; segments F_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 5. `synthetic_search-15_E`

USD 9054.72 total for 3 traveler(s); 1 connection(s); duration 610 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- E_segment_1: LHR → DOH; 2027-05-30T11:00:00 → 2027-05-30T16:35:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT215M.
  - passenger_001: cabin first (first); checked bags 3; fare basis unknown.
  - passenger_002: cabin first (first); checked bags 3; fare basis unknown.
  - passenger_003: cabin first (first); checked bags 3; fare basis unknown.
- E_segment_2: DOH → DXB; 2027-05-30T18:05:00 → 2027-05-31T00:10:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT305M.
  - passenger_001: cabin first (first); checked bags 3; fare basis unknown.
  - passenger_002: cabin first (first); checked bags 3; fare basis unknown.
  - passenger_003: cabin first (first); checked bags 3; fare basis unknown.

Paid checked-bag services: 
- E_bag_passenger_001: USD 100.00; passengers passenger_001; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- E_bag_passenger_002: USD 100.00; passengers passenger_002; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- E_bag_passenger_003: USD 100.00; passengers passenger_003; segments E_segment_1, E_segment_2; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

### 6. `synthetic_search-15_A`

USD 9511.26 total for 3 traveler(s); 0 connection(s); duration 430 minutes.
Details: ok; pre-detail fare: unknown; expiry: unknown.

- A_segment_1: LHR → DXB; 2027-05-30T06:10:00 → 2027-05-30T16:20:00; marketing BA (British Airways), operating BA (British Airways); segment duration PT430M.
  - passenger_001: cabin first (first); checked bags 2; fare basis unknown.
  - passenger_002: cabin first (first); checked bags 2; fare basis unknown.
  - passenger_003: cabin first (first); checked bags 2; fare basis unknown.

Paid checked-bag services: 
- A_bag_passenger_001: USD 100.00; passengers passenger_001; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- A_bag_passenger_002: USD 100.00; passengers passenger_002; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.
- A_bag_passenger_003: USD 100.00; passengers passenger_003; segments A_segment_1; maximum quantity 2; limits {"maximum_weight_kg": 23, "type": "checked"}.

Fare conditions: {"change_before_departure": {"allowed": false}, "refund_before_departure": {"allowed": false}}

