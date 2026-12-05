# Travel Agentic
- The expertise and convenience of a travel agent right on your device.  
- Plan and book your next trip using natural language in one tab.


**Visit the deployed site** [**here**](https://travel-agent-production-5d9b.up.railway.app/) 
  
*Application is in test mode and does not currently recommend or book live flights*



### Context Engineering

- Dynamic prompting and state-dependent tool binding keeps the agent on-track through the conversation.
- Agent avoids hallucinations by saving important details in TripState, a custom extension of LangGraph's built-in AgentState class


## Stack

- Frontend: React 18.3.1
- Backend: Python FastAPI, LangChain/LangGraph SDK
- DBs: Postgres, Redis
- Auth: Clerk
- Sandbox: Docker

- Models: OpenAI (`gpt-5` / `gpt-5-mini`)
- Web Search: Tavily API
- Flights: Duffel MCP


## Repo layout

| Path | Purpose |
|---|---|
| `src/travel_agent/api/` | FastAPI server, authentication, and HTTP contracts |
| `src/travel_agent/agents/` | Planning orchestrator and phase-specific prompts |
| `src/travel_agent/tools/` | Agent tools and flight-search workflows |
| `src/travel_agent/core/` | Itinerary models, conversation state, workflow, and LLM configuration |
| `src/travel_agent/flights/` | Duffel client plus flight parsing and selection; [flight workflow guide](src/travel_agent/flights/README.md) |
| `src/travel_agent/infrastructure/` | Database ownership and shared runtime resource wiring |
| `frontend/src/` | React chat interface, browser cache, and styles |
| `frontend/tests/` | Browser-side unit tests |
| `tests/` | Python tests grouped by API, planning, flights, infrastructure, and evaluations |
| `evals/` | Application evaluation tools and separate conversation and turn fixtures; [evaluation guide](evals/README.md) |
| `experiments/jev-flight-selection/` | Jev benchmark with its own notebooks, reports, data, and tests |
| `docs/` | [Railway deployment guide](docs/railway.md) |


## Local development

Docker Compose runs the local environment: the API, PostgreSQL,
Redis, and Phoenix.

Build the development API image:

```bash
docker compose build api
```

Start the local stack (or rebuild and start after changes):

```bash
docker compose up
docker compose up --build
```

### Docker Commands

```bash
docker compose exec api pytest
```

Stop the local stack with:

```bash
docker compose down
```

The database and Redis volumes are retained between runs. Use the following
only when you intentionally want to delete all local database and cache data:

```bash
docker compose down -v
```

### Docker Sandbox

Use a separate checkout to give Codex a controlled environment where it can edit the project, run commands, start the app, and test against its own Postgres and Redis.

Follow the instructions in [SANDBOX.md](SANDBOX.md) to merge a change.

### Running the agent CLI

Exercise the local planning agent directly.  
No FastAPI authentication, trip persistence, or Clerk

```bash
docker compose exec api python -m travel_agent.cli
```


## Evals

See the [evaluation guide](evals/README.md) for synthetic workflow scenarios,
deterministic checks, advisory conversation-quality judges, and commands for
running and calibrating them.
