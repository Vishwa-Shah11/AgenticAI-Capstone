# Tasks: Travel Itinerary Generation

Each implementation task must add or update an automated test. Complete one task at a time and keep the suite green.

## Setup and project guardrails
- [ ] T001 Create the FastAPI project structure, dependency configuration, settings, and `.env.example`; verify startup without a model key.
- [ ] T002 Add the `LLMClient` protocol, typed provider errors, provider adapter, and system prompt; add mocked tests for configured and unconfigured clients.
- [ ] T003 Define request, itinerary, day, and activity schemas; add tests for valid data and all validation boundaries.
- [ ] T004 Add `GET /api/health` and `POST /api/itinerary`; add tests proving invalid input never calls the fake model.
- [ ] T005 Add model JSON parsing, Pydantic validation, one invalid-output retry, and provider error mapping; add fake-client tests.

## User interface
- [ ] T006 Build the single-screen trip form and output display with loading, error, model-generated, estimates, and verification states.
- [ ] T007 Preserve entered fields on validation/provider errors and enforce the three-request session limit; add relevant tests.

## Course tooling and evidence
- [ ] T008 Add Copilot instructions, a reusable prompt, and the repo-specific `itinerary-output` Skill; record a real Skill invocation in `evidence/skill-used.md`.
- [ ] T009 Configure the secret guard, command bouncer, tests-on-stop, and passport-number write guard; record actual firing evidence in `evidence/hooks-firing.md`.
- [ ] T010 Configure a distinctly named Fetch MCP server and use its MCP tools during the build; record the real tool transcript in `evidence/mcp-proof.md`.
- [ ] T011 Add CI to run pytest and Ruff offline with the model mocked; verify the workflow configuration and record its result.

## Ship
- [ ] T012 Write the run-in-ten-minutes README, configuration table, scope limits, and course-tool evidence table.
- [ ] T013 Write the timed three-minute demo script and capture demo screenshots.
- [ ] T014 Complete the submission checklist; confirm all required artifacts and evidence are present before tagging the release.
