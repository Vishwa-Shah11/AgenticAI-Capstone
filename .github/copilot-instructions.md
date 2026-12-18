# RoamReady Copilot Instructions

- Read `prd.md`, `.specify/memory/constitution.md`, and `specs/001-travel-itinerary/` before making product changes.
- Keep v1 to one screen, one normal-path model request, no database, and no live travel integrations.
- Backend is Python/FastAPI; frontend is plain HTML, CSS, and JavaScript served by FastAPI.
- Target Python 3.15 locally and in CI. Do not silently substitute an older runtime; report dependency or runner incompatibilities.
- Keep the model behind `LLMClient`; validate model JSON with Pydantic before displaying it.
- Do not log or persist trip inputs, itinerary text, or credentials. Read credentials from `.env` only.
- Label generated plans and estimated travel times; do not claim live route, venue, price, or opening-hour data.
- Every implementation task adds or updates offline tests using a fake model client. Run pytest and Ruff before finishing.
- Do not add features outside the PRD. Put ideas in its Later section.
- Never put real passport numbers or other personal data in files, prompts, fixtures, or screenshots.
