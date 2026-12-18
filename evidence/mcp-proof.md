# MCP proof

Server configured: `roamready-fetch` (Fetch MCP, build-time use only).

## T002 OpenRouter docs lookup (observed)

Tool names used:
- `roamready-fetch.fetch`

Sources queried:
- `https://openrouter.ai/docs/api-reference/chat-completion`
- `https://openrouter.ai/docs/.well-known/search?q=authentication%20bearer%20chat%20completions`
- `https://openrouter.ai/docs/.well-known/search?q=structured%20outputs%20chat%20completions%20json_schema`
- `https://openrouter.ai/docs/.well-known/search?q=model%20slug%20chat%20completion%20model%20parameter`
- `https://openrouter.ai/docs/quickstart`

Concise transcript of observed results:
- Chat completions reference shows REST endpoint `POST /chat/completions` on server base `https://openrouter.ai/api/v1`.
- Quickstart examples and snippets show Bearer authentication via `Authorization: Bearer <OPENROUTER_API_KEY>`.
- Structured outputs docs show Chat Completions supports `response_format` with `type: json_schema` and schema payload.
- Docs indicate model is specified as a string slug in the `model` field (examples such as `openai/gpt-4` and `openai/gpt-5.2`).

## T008 Skill invocation (observed)

Skill name: `itinerary-output`

Invocation: Skill loaded via Copilot Chat `/itinerary-output` command on the current session.

Task: Review the itinerary system prompt and schema against the spec.

Concise transcript of observed results:
- System prompt (`backend/app/prompts/system.md`) correctly requires JSON output matching the schema.
- System prompt prohibits claiming live/verified opening hours, prices, availability, or routes.
- System prompt requires travel times to be marked as approximate estimates.
- Schema (`backend/app/schemas.py`) enforces 2–4 activities per day, exactly one backup, and packing list bounds (3–12 items).
- Schema validates destination (2–100 chars), interests (1–5 items, each 2–60 chars), and date range (1–7 days).
- **Mismatch found**: Schema does not enforce that the number of days matches the requested date range. The `Itinerary.days` field only requires `min_length=1`, but the spec requires one day per requested calendar date. This validation should occur in the orchestration layer (T005 retry logic) rather than the schema itself.
- All other requirements align: model-generated label present in UI, verification notice present, no live data claims.

## T010 Fetch MCP server — Kyoto visitor-planning facts (observed)

**Server**: `roamready-fetch` (configured in `.vscode/mcp.json`)

**Tool used**: `roamready-fetch.fetch`

**Task**: From an official tourism or public destination page, identify two visitor-planning facts for the sample Kyoto itinerary, and what source page supports each fact.

**Tool calls made**:
1. `roamready-fetch.fetch` → `https://www.japan-guide.com/e/e3901.html` (Kiyomizudera Temple)
2. `roamready-fetch.fetch` → `https://www.japan-guide.com/e/e2158.html` (Kyoto overview)

**Observed results**:

### Fact 1: Kiyomizudera Temple opening hours and admission
**Source**: `https://www.japan-guide.com/e/e3901.html`
**Facts**:
- Hours: 6:00 to 18:00 (until 18:30 in July and August)
- Admission: 500 yen
- No closing days
- Typical visit duration: 30-60 minutes

### Fact 2: Kyoto as a historic destination
**Source**: `https://www.japan-guide.com/e/e2158.html`
**Facts**:
- Kyoto served as Japan's capital from 794 until 1868
- The city was dropped from the list of target cities for the atomic bomb and escaped destruction during World War II
- Countless temples, shrines and other historically priceless structures survive in the city today

**Important note**: The running RoamReady app itself does not browse live pages. The Fetch MCP server is a build-time course tool used during development to research and verify information. At runtime, the app makes no live travel data calls; all itinerary content is model-generated and labeled as unverified suggestions requiring user verification.


