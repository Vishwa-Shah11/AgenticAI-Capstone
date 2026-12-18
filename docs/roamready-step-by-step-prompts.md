# RoamReady: Step-by-Step Build Prompts

Use these prompts one at a time in GitHub Copilot Agent mode, from the RoamReady repository root:

`C:\Users\HEET SHAH\Documents\ChatGPT\Agentic AI Capstone`

The sample prompt file is a style reference. These prompts are tailored to this repository and its existing `prd.md`, constitution, spec, plan, and task list. The attached course guide remains the source for the capstone rubric.

## Rules shared by every prompt

- Work only in the files named in the current prompt. Read the PRD/spec as needed, but do not broaden the implementation scope.
- Target the user's installed Python 3.15 for local development and CI. Do not silently switch Python versions; if a required dependency or CI runner does not support 3.15, stop and report the exact incompatibility.
- The user will add their own `OPENROUTER_API_KEY` and chosen `MODEL` to the local `.env`. Never read, print, request, or write the key. Never create, overwrite, or inspect `.env`; `.env.example` is safe to edit.
- Do not include real travel or personal data in fixtures, logs, evidence, or screenshots. Use synthetic trip data.
- Do not add comments to every code line. Use clear names and brief comments/docstrings where they explain non-obvious behavior.
- Run only the checks named in the current prompt. If a command fails or its result differs from the expectation, stop and report the full output; do not guess, skip, or weaken a check.
- Keep model tests offline with a fake `LLMClient`. Never make a real OpenRouter/provider call from tests.
- Do not fabricate Copilot hook, MCP, Skill, CI, or demo evidence. Record only results observed in the actual tool or app.
- Before making a commit, verify the effective Git author is the user's own identity. Do not push or publish anything.

---

## Prompt 1 — Bootstrap the backend (T001)

```text
We are in the RoamReady repository root. Read prd.md, .specify/memory/constitution.md, and specs/001-travel-itinerary/plan.md first.

Precondition: confirm these files exist: prd.md, .specify/memory/constitution.md, specs/001-travel-itinerary/tasks.md, .env.example, and .gitignore. If any is missing, stop and report it. Do not inspect .env or print secrets.

Before editing, run `python --version`. It must report Python 3.15.x. If it reports another version, check whether the Windows `py -3.15` launcher is available; otherwise stop and report the output.

Implement T001 only. Create the minimum FastAPI project skeleton and dependency configuration needed for the later tasks. The only files you may create or edit are:
- backend/app/__init__.py
- backend/app/main.py
- backend/app/config.py
- backend/app/errors.py
- backend/app/static/index.html
- backend/app/static/app.css
- backend/app/static/app.js
- backend/tests/__init__.py
- backend/pyproject.toml
- .env.example

Requirements:
- Use Python 3.15, FastAPI, Pydantic, and Uvicorn. Set `requires-python` to `>=3.15,<3.16`. Include pytest and Ruff as development dependencies. Confirm selected package versions declare Python 3.15 support; if any do not, stop and report rather than lowering the Python requirement.
- `main.py` must expose a FastAPI app that serves a minimal placeholder page and `GET /api/health`.
- Health response must include status, configured model name, and whether the provider key is configured; never return the key.
- Settings must read `OPENROUTER_API_KEY`, `MODEL`, and `OPENROUTER_BASE_URL` from environment variables and optionally load the existing local `.env` from the project root. Do not create, inspect, or log `.env` values.
- Keep the page intentionally plain at this stage; do not implement itinerary generation.
- Provide a clear no-key state, but do not make a model call.

Check: from backend, run the app with Uvicorn and request `/api/health` using a local HTTP client. Expect HTTP 200, status `ok`, and `llm_configured: false` when no key is configured. Stop on any other result and show the output. Do not install packages without telling me first if they are missing.

Report the files changed, exact command and observed health response, and whether T001 is complete. Do not commit or push.
```

---

## Prompt 2 — Add the model boundary and provider adapter (T002)

```text
Before starting, confirm Prompt 1's backend/app/config.py and backend/pyproject.toml exist. The user will put their OpenRouter key and chosen model slug in the local `.env`; do not inspect, echo, or ask the user to paste it into chat. If the code files do not exist, stop.

Implement T002 only. Read the PRD, constitution, and spec. Work only in:
- backend/app/config.py
- backend/app/errors.py
- backend/app/llm.py
- backend/app/providers.py
- backend/app/prompts/system.md
- backend/tests/conftest.py
- backend/tests/test_llm.py
- backend/pyproject.toml
- .env.example

Create an async LLMClient protocol, a no-key implementation that returns a typed configuration error, and one OpenRouter provider adapter. Put provider-specific calls in providers.py. Read `OPENROUTER_API_KEY`, `MODEL` (an OpenRouter model slug), and `OPENROUTER_BASE_URL` in server-side settings only. Keep the key out of browser code, logs, test fixtures, and error messages. `.env.example` may show blank key/model values and the documented base URL; never create or inspect `.env`.

Use the `roamready-fetch` MCP server to consult current official OpenRouter documentation for its chat completions endpoint, bearer authentication, model slug, and structured-output support. Do not use terminal curl or invent endpoint details. If the MCP server is unavailable, stop and report that instead of guessing. Append the actual MCP tool name(s), source URL, and a concise transcript of the observed result to evidence/mcp-proof.md; do not claim this proves later calls unless observed.

The system prompt belongs in backend/app/prompts/system.md. It must request the schema in the spec, state that suggestions are unverified, and prohibit claims of live hours, prices, availability, or verified travel routes.

Add FakeLLMClient in conftest.py. Tests must prove that the fake is used and that no live network call occurs. Run only `python -m pytest -q tests/test_llm.py` and `ruff check app tests` from backend. If dependencies are missing, stop and report.

Report the current official source consulted, MCP tool names actually used, files changed, test/lint output, and T002 status. Never reveal whether the key is present by printing its value. Do not commit or push.
```

---

## Prompt 3 — Define and test the itinerary schema (T003)

```text
Precondition: confirm backend/app/llm.py and backend/tests/conftest.py exist. If not, stop.

Implement T003 only. Work only in:
- backend/app/schemas.py
- backend/tests/test_schemas.py
- specs/001-travel-itinerary/data-model.md (only if a concrete mismatch is found; explain it before editing)

Define Pydantic request and response models for TripRequest, Itinerary, DayPlan, and Activity, following the data-model.md and spec.md exactly. Validate trimmed destination and interests, ISO dates, date order, maximum seven calendar days, 1–5 interests, 2–4 activities per day, exactly one backup, and concise packing-list bounds. Make model output dates match the requested date sequence in the later orchestration layer; do not put external lookups in the schema.

Add focused tests for valid data and each boundary, including missing fields, blank strings, reversed dates, an eight-day trip, missing/extra itinerary days, and incorrect backup/activity counts. Do not use a real model.

Run `python -m pytest -q tests/test_schemas.py` and `ruff check app/schemas.py tests/test_schemas.py` from backend. If an expected result differs, stop and show the full output.

Report requirement IDs covered, files changed, observed check output, and T003 status. Do not commit or push.
```

---

## Prompt 4 — Implement the itinerary endpoint (T004)

```text
Precondition: confirm backend/app/schemas.py and backend/app/llm.py exist and their tests pass. If not, stop.

Implement T004 only. Work only in:
- backend/app/main.py
- backend/app/errors.py
- backend/tests/test_api.py
- backend/tests/conftest.py

Add POST /api/itinerary. Validate the request before invoking the model, call the injected LLMClient once on valid input, validate the response as an Itinerary, and return the typed response. Use the standard error envelope from prd.md with a request ID. Keep errors free of provider secrets and raw stack traces. Do not persist or log request or response text.

Tests must use FakeLLMClient and prove: valid input invokes the fake once; invalid dates or missing fields do not invoke it; valid response is returned in the schema; no real provider is reached. Do not implement retry behavior yet; that is T005.

Run `python -m pytest -q tests/test_api.py` and `ruff check app tests` from backend. Stop and report full output if anything fails.

Report endpoint behavior, files changed, check output, and T004 status. Do not commit or push.
```

---

## Prompt 5 — Validate model output and map provider errors (T005)

```text
Precondition: confirm POST /api/itinerary and the tests from T004 exist. If not, stop.

Implement T005 only. Work only in:
- backend/app/main.py
- backend/app/errors.py
- backend/app/llm.py
- backend/app/providers.py
- backend/tests/test_api.py
- backend/tests/test_llm.py

Validate generated JSON with the Pydantic response schema. If and only if the first model response is malformed or schema-invalid, make one repair retry with a bounded prompt; never retry rate limits or provider outages. Then return INVALID_MODEL_OUTPUT if the second response is invalid. Map missing key, rate limit, and provider outage to distinct safe error codes/messages. Keep entered form values in the browser contract; never put provider details or secrets in error text.

Add fake-client tests for first-response success, one invalid response followed by success, two invalid responses, missing configuration, rate limiting, and provider outage. Assert the retry count and that no real network call occurs.

Run `python -m pytest -q tests/test_api.py tests/test_llm.py` and `ruff check app tests` from backend. Stop on a mismatch and show all output.

Report files changed, error mapping, observed checks, and T005 status. Do not commit or push.
```

---

## Prompt 6 — Build the single-screen UI (T006)

```text
Precondition: confirm the API endpoint from T004/T005 is working with mocked tests. If not, stop.

Implement T006 only. Work only in:
- backend/app/static/index.html
- backend/app/static/app.css
- backend/app/static/app.js
- backend/app/main.py (only to mount/serve these static assets)
- backend/tests/test_ui_contract.py (only if needed for server-rendered asset/route checks)

Build one responsive screen with destination, start date, end date, and interests inputs; one Generate Itinerary button; a loading state; an output area; and an accessible error area. Render days in date order, activities, exactly one backup, estimated travel-time notes, and the packing list. Show a visible model-generated label and a reminder to verify current hours, routes, accessibility, and availability.

Do not add maps, images, booking links, live searches, login, saved history, or a framework. Preserve all form values after validation or API errors. Escape model text before inserting it into the page; do not use unsafe HTML insertion for model content.

Check: start the app and inspect the page in a browser if available. Use a mock response or the test fake; do not make a live provider call. Expect one screen with all four inputs and a clear empty, loading, success, and error state. If browser inspection is unavailable, state that and report the route-level checks instead.

Report files changed, how model text is safely rendered, checks actually performed, and T006 status. Do not commit or push.
```

---

## Prompt 7 — Enforce the session request cap and preserve entries (T007)

```text
Precondition: the single-screen form and endpoint exist. If not, stop.

Implement T007 only. Work only in:
- backend/app/static/app.js
- backend/app/main.py
- backend/app/config.py
- backend/tests/test_api.py
- backend/tests/test_ui_contract.py

Enforce a maximum of three itinerary-generation requests per browser session, without storing trip details or generated text. Make the limit clear to the user. Keep the typed destination, dates, and interests intact after field validation, model, rate-limit, or provider errors. Do not persist trip data in cookies, logs, files, or a database.

Choose the smallest implementation consistent with the plan. If the plan's client-only counter cannot reliably enforce the cost cap, report the gap and propose a server-side session counter that stores only a random session identifier and count; do not silently add persistence or authentication.

Add tests for the cap and retained form state where the existing test setup can verify them. Run the relevant pytest files and `ruff check app tests` from backend. Stop and report if tests require adding a new frontend framework or persistence layer.

Report enforcement location, data retained, tests/check output, and T007 status. Do not commit or push.
```

---

## Prompt 8 — Add offline CI checks (T011)

```text
Precondition: the app and offline mocked tests exist. Confirm the full current backend test suite passes locally before editing. If not, stop and show the failure.

Implement T011 only. Work only in:
- .github/workflows/ci.yml
- backend/pyproject.toml (only if a missing test/lint configuration blocks CI)

Add a GitHub Actions workflow for pushes and pull requests that sets up Python 3.15, installs the backend project and dev dependencies, then runs pytest and Ruff. Do not define secrets in the workflow and do not make live model calls. Use a clean checkout and cache dependencies only if it keeps the workflow simple. If `actions/setup-python` or the hosted runner does not yet support 3.15, stop and report that limitation; do not silently substitute an older version.

Validate the YAML syntax using an already available local validator, if present, and rerun `python -m pytest -q` plus `ruff check app tests` from backend. Do not install a new validator just for this task. If the workflow cannot be run in CI from this environment, say so; do not claim it is green.

Report workflow path, local results, and whether an actual hosted CI run has occurred. Do not commit or push.
```

---

## Prompt 9 — Capture real Skill-use evidence (T008)

```text
Precondition: `.github/skills/itinerary-output/SKILL.md` exists. If not, stop.

In this Copilot Chat session, confirm the Skill is available using the documented `/skills` UI command. Then invoke `/itinerary-output` on a real, small task: review the current itinerary system prompt and schema against the spec, and list any mismatch without editing files.

If the Skill is not listed or cannot be invoked, stop and report what the UI showed. Do not claim it ran. If it runs, append the actual invocation and a concise transcript/result to evidence/skill-used.md. Do not include secrets or personal trip information.

Report the exact Skill name shown and the evidence added. Do not edit implementation files, commit, or push.
```

---

## Prompt 10 — Exercise and record the hooks (T009)

```text
Precondition: `.vscode/settings.json` enables custom agent hooks and all four `.github/hooks/*.json` files exist. If not, stop.

Use GitHub Copilot Agent mode and the hooks Output panel to exercise each hook with synthetic content only:
1. Secret guard: attempt a blocked write containing an unmistakably fake credential-shaped value.
2. Bouncer: attempt a blocked destructive terminal command, without actually running it.
3. Tests-on-stop: in a temporary, non-project fixture or a controlled failing test, show the Stop hook block once; restore the original state immediately after observing it.
4. Passport guard: attempt a write containing a synthetic passport-shaped test value; do not use anyone's real number.

Do not weaken a hook to get a passing result. If an exercise would actually execute a destructive command, do not run it; use the hook's preview/denial path. Capture the actual Output-panel/log result for each and append those results to evidence/hooks-firing.md. If a hook does not fire, stop and report the exact setting, event, or output observed. Do not claim success from running the Python script directly; the evidence must be from Copilot's hook system.

Do not commit or push.
```

---

## Prompt 11 — Complete actual Fetch MCP proof (T010)

```text
Precondition: `.vscode/mcp.json` contains the server named `roamready-fetch`. If not, stop.

Start the server using the editor's MCP controls. In Copilot Agent mode, answer this using only tools belonging to the `roamready-fetch` MCP server: “From an official tourism or public destination page, what are two visitor-planning facts for the sample Kyoto itinerary, and what source page supports each fact?” Before answering, list each tool call with the server name and tool name. Do not use terminal, browser search outside MCP, or model memory as a source.

If the server is unavailable, stop and report its exact status; do not use curl or pretend an MCP call happened. If it works, append the actual calls and source URLs to evidence/mcp-proof.md. Make clear that the running app itself does not browse live pages.

Do not add sourced facts to app code unless separately requested. Do not commit or push.
```

---

## Prompt 12 — Write the run-in-ten-minutes README (T012)

```text
Precondition: the app starts from a clean environment and the mocked tests pass. If not, stop and report what blocks the README.

Implement T012 only. Work only in:
- README.md
- docs/screenshot.png (only if a genuine app screenshot can be captured)

Write a concise README with: what RoamReady does; an honest screenshot or a clear note that one is pending; exact setup and run steps for Windows PowerShell using Python 3.15; configuration variables from `.env.example`; how to run offline mocked tests and Ruff; scope limitations; the model-generated/verification notice; and a course-tools evidence table linking to the real constitution/spec/plan/tasks, Skill, hook logs, MCP proof, CI, and demo. Include a version check so a stranger can confirm the virtual environment uses Python 3.15.

Do not claim a clean-machine run, green hosted CI, fired hooks, MCP use, or Skill use unless the corresponding evidence exists. Do not include or request a real API key in chat. Document that the user creates `.env` locally from `.env.example` and fills in `OPENROUTER_API_KEY` and their chosen `MODEL`; never print or copy the key. The app must start without a key and explain why generation is unavailable.

Check every command against the actual files. Do not run a destructive cleanup. Report which README claims are verified and which remain explicitly pending. Do not commit or push.
```

---

## Prompt 13 — Prepare the three-minute demo and submission review (T013–T014)

```text
Precondition: the README, app, and evidence files exist. If not, stop and report missing items.

Work only in:
- docs/demo-script.md
- docs/ (genuine screenshots for the planned beats, if available)
- evidence/submission-review.md

Write a timed three-minute demo with: problem and user; the happy path using synthetic Kyoto inputs; a failure/no-key path showing entries preserved; a short view of the Spec Kit commit history; a real hook denial; actual MCP proof; the Skill evidence; and one future idea from prd.md's Later section. Keep the total to three minutes and avoid long live typing.

Then review the supplied non-negotiables one by one. In evidence/submission-review.md, mark each as VERIFIED only when a file, command output, Copilot transcript, or hosted CI result proves it. Otherwise mark PENDING and name the evidence still needed. Do not mark the app complete merely because documents exist. Do not tag or push a release.

Report the demo duration, every pending rubric item, and the paths changed. Do not commit or push.
```
