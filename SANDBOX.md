# Codex Docker sandbox

Use this environment to let Codex edit code, run servers, and test against its
own Postgres and Redis. The sandbox is a separate local checkout of the same
GitHub repository. Its edits appear immediately in that checkout, while your
regular checkout stays independent.

## Startup shortcuts

With Docker Desktop running, use these commands from your sandbox checkout on
your Mac. They require Node.js and npm on your Mac; no shell aliases are needed.
Complete the one-time setup below before the first use.

```bash
# Start the sandbox containers.
npm run sandbox:up

# Open Codex (also starts the containers if needed).
npm run sandbox:codex

# In a second terminal: build the frontend and start the API.
npm run sandbox:api

# Stop the containers, preserving databases and Codex history.
npm run sandbox:down
```

Open [localhost:8001](http://localhost:8001) to see the app. `sandbox:api` installs
the locked frontend dependencies and builds current assets before starting the
API. Leave that terminal open; Ctrl+C stops the API. Do not run this command if
Codex already has an API running on port 8000 inside the container.

Python changes reload automatically. After frontend changes, rebuild assets with
`docker compose -f compose.codex.yaml exec codex npm run build` and refresh the
browser. Run `npm run sandbox:rebuild` after Python dependency or Dockerfile
changes; this recreates the development container, so restart Codex and the API
afterward.

## One-time setup

### 1. Install and start Docker Desktop

Install [Docker Desktop for Mac](https://docs.docker.com/desktop/setup/install/mac-install/),
open it, and wait for Docker to start. Check it from your Mac's terminal:

```bash
docker version
docker compose version
```

### 2. Create the sandbox checkout

Skip cloning if `travel_agent-codex` already exists. Otherwise:

```bash
cd /Users/caedinm/Projects
git clone git@github.com:CaedinM/travel-agent.git travel_agent-codex
```

This uses your Mac's GitHub SSH authentication. If you use HTTPS, copy the HTTPS
clone URL from GitHub instead. Cloning from GitHub connects `origin` automatically;
you do not need another GitHub repository.

```bash
cd /Users/caedinm/Projects/travel_agent-codex
git remote -v
```

If an existing sandbox checkout has no remote, connect it once:

```bash
git remote add origin git@github.com:CaedinM/travel-agent.git
git fetch origin
```

`AGENTS.md` is ignored by this repository. If it is missing from the sandbox,
copy your local project instructions:

```bash
cp /Users/caedinm/Projects/travel_agent/AGENTS.md ./AGENTS.md
```

### 3. Check the sandbox Docker files

The repository includes [Dockerfile.codex](Dockerfile.codex) and
[compose.codex.yaml](compose.codex.yaml) in its root. Use these files to build
and start the sandbox.

Keep the original `Dockerfile` and `compose.yaml` for regular development and
deployment. Always specify `-f compose.codex.yaml` when operating the sandbox.

### 4. Configure development credentials

Create this file only if you do not already have it:

```bash
cp .env.example .env.sandbox
chmod 600 .env.sandbox
```

Edit `.env.sandbox` with development credentials for the features you want to
exercise: `OPENAI_API_KEY`, `TAVILY_API_KEY`, `DUFFEL_TEST_API_KEY`, and Clerk
development-instance keys. Allow `http://localhost:8001` in your Clerk development
configuration. Deterministic tests should use mocked providers.

Compose supplies `DATABASE_URL` and `REDIS_URL`, disables tracing, and sets Duffel
live mode to false. Do not copy production credentials here. `.env.sandbox` is
excluded by the repository's `.gitignore`; never commit it.

### 5. Build and start the environment

Define a shortcut in your Mac's terminal:

```bash
dc() { docker compose -f compose.codex.yaml "$@"; }

dc config --quiet
npm run sandbox:rebuild
dc ps
```

The first build installs Python, Node, Codex CLI, and Python dependencies. Then
install the frontend dependencies and build the assets required by FastAPI:

```bash
dc exec codex npm ci
dc exec codex npm run build
```

Postgres and Redis use their own sandbox volumes. They are reachable inside the
stack at `postgres:5432` and `redis:6379`, without publishing database ports to
your Mac. The sandbox API listens on container port 8000 and is published at
[localhost:8001](http://localhost:8001); your regular API can still use host port 8000.

### 6. Sign in to Codex inside the container

```bash
dc exec codex codex --version
dc exec codex codex login --device-auth
```

Open the displayed link on your Mac and enter the one-time code. Device-code
login may need enabling in your ChatGPT account's security settings or workspace
permissions. See [Codex authentication](https://developers.openai.com/codex/auth/)
for login alternatives if your account does not allow device-code login.

The `codex_home` volume preserves this login between restarts. Codex's login
does not supply the travel app's OpenAI API key; configure that separately in
`.env.sandbox`.

### 7. Launch Codex and verify the setup

```bash
npm run sandbox:codex
```

Docker supplies the isolation boundary here. This flag disables Codex's own
sandbox and approval prompts inside the container. Codex can access the mounted
checkout, supplied credentials, and network. Keep your home directory, production
credentials, and Docker socket outside the container. See the
[Codex container guidance](https://learn.chatgpt.com/docs/agent-approvals-security#run-codex-in-dev-containers).

Give Codex these instructions:

> Work in /workspace and follow AGENTS.md. Use DATABASE_URL and REDIS_URL for
> the sandbox databases. Run the relevant tests after changes. Build frontend
> assets with npm run build before starting FastAPI. Run the API on
> 0.0.0.0:8000 when needed, manage its process, and keep logs in /tmp.
> Preserve authentication and tenant isolation. Use mocked providers for
> deterministic tests and Duffel test mode for integration checks.

From another Mac terminal in the sandbox checkout, define `dc` again and check:

```bash
dc exec postgres psql -U sandbox -d travel_agent -c 'select current_database();'
dc exec redis redis-cli ping
dc exec codex pytest
dc exec codex npm run test:frontend
```

Expect the database name `travel_agent`, a Redis `PONG`, and passing tests.

To start the API yourself, run the following in a separate terminal and leave
it open. Do not start a second API if Codex already started one on port 8000.

```bash
npm run sandbox:api
```

Open [the app](http://localhost:8001), or check it from another terminal:

```bash
curl --fail http://localhost:8001/health
```

## Daily workflow

### 1. Start Docker Desktop, then open your sandbox repo

```bash
cd /Users/caedinm/Projects/travel_agent-codex

dc() { docker compose -f compose.codex.yaml "$@"; }
```

Define that shortcut again in each new terminal.

### 2. Start a branch from the latest GitHub code

First, check for unfinished work:

```bash
git status
```

Commit or stash existing changes before proceeding. Then:

```bash
git fetch origin
git switch -c codex/my-change origin/main
```

Use a descriptive branch name for each task.

### 3. Start the sandbox and launch Codex

```bash
npm run sandbox:codex
```

Use `npm run sandbox:rebuild` on the first run or after Python dependency or
Dockerfile changes.

After `package-lock.json` changes, run `dc exec codex npm ci`. Rebuild frontend
assets with `dc exec codex npm run build` after frontend changes.

Ask Codex to make your changes, run relevant tests, and start the API when needed.
View its app at [localhost:8001](http://localhost:8001).

### 4. Review, test, and commit when ready

Exit Codex or use another terminal in the sandbox repo:

```bash
git status
git diff

dc exec codex pytest
dc exec codex npm run test:frontend

# Replace this path with the files you want to commit.
git add path/to/changed-file
git commit -m "Describe your change"
git push -u origin codex/my-change
```

Stage specific files and review the staged diff with `git diff --cached` before
committing. The Docker files and this guide can be committed in a setup PR;
credentials must stay out of Git.

Run GitHub commands on your Mac using its existing authentication. This container
includes Git, but does not configure GitHub authentication or install `gh`.
Codex can commit if its Git author name and email are configured inside the
container; pushing and opening PRs from inside requires additional setup.

### 5. Open and merge the pull request

Open GitHub, create a PR from `codex/my-change` into `main`, review the diff and checks, then merge it.

If you use GitHub CLI, create it with:

```bash
gh pr create --base main --fill
```

### 6. Update your regular repo

Once the PR is merged:

```bash
cd /Users/caedinm/Projects/travel_agent
git status
git switch main
git pull --ff-only
```

Commit or stash any local work first. If your regular Docker app needs rebuilding:

```bash
docker compose up -d --build
```

### 7. Stop the sandbox when finished

```bash
cd /Users/caedinm/Projects/travel_agent-codex
npm run sandbox:down
```

This preserves its databases and Codex login. For your next task, repeat the flow
with a new branch from `origin/main`.

To intentionally erase the sandbox databases **and saved Codex login**, run:

```bash
dc down --volumes
```

Your source files remain in the checkout. After a reset, start the stack again
and repeat Codex login.
