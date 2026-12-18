# Implementation Plan: Travel Itinerary Generation

## Summary
Build a beginner-sized, single-page travel itinerary generator. FastAPI serves a static HTML/CSS/JavaScript UI and a JSON endpoint. A provider-independent `LLMClient` requests a Pydantic-validated itinerary. No data is stored. All model behavior is covered with a fake client in offline tests.

## Technical context
- Language: Python 3.15 (the user's installed version); project metadata and CI target 3.15
- Backend: FastAPI + Pydantic
- Frontend: plain HTML, CSS, and JavaScript served by FastAPI
- Storage: none
- Model boundary: `LLMClient` protocol; OpenRouter API key, model slug, and base URL from settings loaded from the user's local `.env`
- Tests and lint: pytest, Ruff
- MCP: named Fetch server in `.vscode/mcp.json`, used during build for research only; capture a transcript in `evidence/mcp-proof.md`

## Proposed layout
```text
backend/
  app/
    main.py
    config.py
    errors.py
    schemas.py
    llm.py
    providers.py
    prompts/system.md
    static/index.html
    static/app.css
    static/app.js
  tests/
  pyproject.toml
.github/
  copilot-instructions.md
  prompts/
  skills/itinerary-output/SKILL.md
  hooks/
    scripts/
  workflows/ci.yml
.specify/memory/constitution.md
specs/001-travel-itinerary/{spec.md,plan.md,tasks.md,data-model.md,research.md}
.vscode/{settings.json,mcp.json}
evidence/{hooks-firing.md,mcp-proof.md,skill-used.md}
docs/
prd.md
README.md
```

## Design decisions
- Validate user input and trip length in application code before model invocation.
- Calculate the requested dates in code; require exactly one output day per requested date.
- Ask the model for JSON, validate it with Pydantic, and retry once on schema failure.
- Keep user values in the page on all errors; do not log request or response content.
- Keep geographic claims modest: model suggestions only, no live verification, route lookup, prices, or opening hours.
- Use browser session storage only for the request counter; do not store destination, dates, interests, or results.
- Use OpenRouter's OpenAI-compatible chat completions API through the `openai` Python SDK or a small HTTP adapter, after confirming current details with official docs. Never put the key in frontend code.
- Use provider error mapping to translate rate limits and outages into distinct API error codes.

## Risks and mitigations
- **Invented venues or routes**: state output is a draft; require verification notice; avoid claiming live facts.
- **Malformed model output**: schema validation, one repair retry, clear terminal error, tests for both cases.
- **Provider key/setup friction**: `.env.example`, startup without a key, useful UI error, README quick start.
- **Overgrown scope**: exclude maps, live APIs, persistence, accounts, and multiple model stages.

## Verification strategy
Every requirement has an offline pytest case using a fake `LLMClient`; tests cover input validation, schema validation, retry, provider error mapping, and request preservation contract. Ruff and pytest run in CI. Hook, Skill, and MCP evidence are captured from actual Copilot runs and are never represented by fabricated transcripts.
