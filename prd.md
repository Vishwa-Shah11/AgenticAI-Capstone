# RoamReady — PRD

## 1. One paragraph
RoamReady helps independent travelers turn a destination, trip dates, and interests into a first-draft itinerary. They enter those details on one screen; the language model creates a structured day-by-day plan with activity suggestions, one backup per day, estimated travel times, and a packing list. The first release is done when a traveler can submit valid trip details and receive a readable, schema-validated plan, or a clear error while keeping their inputs.

## 2. User
An independent traveler planning a short leisure trip who wants a useful starting plan and can review suggestions before relying on them.

## 3. Happy path (this is the demo)
1. The traveler enters a city, date range, and a few interests.
2. RoamReady validates the dates and sends the trip details in one request to the model.
3. The model returns a structured plan with daily activities, one backup, estimated travel times, and a packing list.
4. RoamReady validates and displays the plan, labeling travel times as estimates and reminding the traveler to verify current details.

## 4. Out of scope for this release
- User accounts, login, collaboration, or multi-tenancy
- Booking, payments, calendar integrations, maps, routing, live opening hours, weather, or other external travel data
- Saving trip details or generated plans; there is no database in v1
- Multiple model calls, agents, background jobs, adaptive recommendations, or image input
- Guarantees about venue availability, safety, accessibility, prices, or travel times

## 5. Architecture and layout
- Backend: FastAPI, folder `backend/app/`
- Frontend: plain HTML, CSS, and JavaScript served by FastAPI
- Storage: none; trip data is held for the request only
- The model sits behind `LLMClient` with one provider implementation
- Structured model output is validated with Pydantic before it reaches the browser

## 6. Functional requirements
- FR-1 The user can enter a destination, start date, end date, and one or more interests on a single screen.
- FR-2 The app rejects missing fields, invalid dates, and trips longer than seven days with an actionable message.
- FR-3 The app sends the valid trip details to the model once and requests the defined itinerary JSON schema.
- FR-4 The app validates model output and displays each day, its activities, one backup activity, estimates, and the packing list.
- FR-5 The app retries one invalid model response once, then shows a clear error without discarding the user's inputs.
- FR-6 The app shows distinct messages for missing configuration, provider rate limiting, and provider unavailability.
- FR-7 Every generated plan is marked as model-generated; estimated travel times and current details are clearly identified as requiring verification.
- FR-8 The app does not persist or log trip inputs or generated plans.
- FR-9 The app limits each session to three plan-generation requests and applies a configured maximum output-token limit.

## 7. API
- `GET /api/health` → `{ "status": "ok", "model": "…", "llm_configured": true }`
- `POST /api/itinerary` accepts `{ "destination": "…", "start_date": "YYYY-MM-DD", "end_date": "YYYY-MM-DD", "interests": ["…"] }` and returns a validated itinerary.
- Errors use `{ "error": { "code": "…", "message": "…", "request_id": "…" } }`; codes include `VALIDATION_ERROR`, `RATE_LIMITED`, `LLM_NOT_CONFIGURED`, `PROVIDER_UNAVAILABLE`, `INVALID_MODEL_OUTPUT`, and `INTERNAL_ERROR`.

## 8. Data and personal data
- Data stored: none. Trip input and results are transient in memory for the request and browser session.
- Never logged: destination, dates, interests, prompt text, generated text, or provider credentials.
- Audit history: none. Roles: one (the traveler). Multi-tenancy: none.

## 9. The model
- Provider: OpenRouter, behind `LLMClient` so it can be replaced.
- Model name: OpenRouter model slug configured by `MODEL` in the local `.env` file.
- Credential: `OPENROUTER_API_KEY` loaded server-side from `.env`; it is never sent to the browser or logs.
- System prompt: `backend/app/prompts/system.md`.
- Output: JSON validated by Pydantic; one retry for malformed output.
- Maximum output: 1,800 tokens per call; maximum three generate requests per browser session.

## 10. Quality gates and dependencies
Automated tests use a fake `LLMClient` and make no live provider calls. Pytest and Ruff run in CI. Keep dependencies to FastAPI, Pydantic, provider SDK, Uvicorn, pytest, and Ruff unless the implementation plan justifies a change.

## 11. Run modes
Development and demo use `uvicorn app.main:app --reload` from `backend/`; the app serves the UI and API at `http://127.0.0.1:8000`.

## 12. Acceptance walkthrough
1. Open the local app and enter “Kyoto”, a three-day date range, and “temples, food, gardens”.
2. Submit once. The app displays three day sections, one backup per day, approximate travel-time notes, and a packing list.
3. Confirm the model-generated notice and verification reminder are visible.
4. Disconnect or omit the model key and submit again. The app shows a specific setup/provider error and leaves the trip fields intact.

## 13. Later
Live maps, accurate route times, opening-hour checks, weather, saved trips, sharing, itinerary editing, calendar export, and multiple languages.
