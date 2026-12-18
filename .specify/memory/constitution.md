# RoamReady Constitution

1. **Small boundaries.** The v1 layout and interfaces follow `prd.md`: one FastAPI service, one static browser screen, no persistence, and one `LLMClient` protocol with one provider implementation. Model and validation logic stay out of UI code.
2. **Secrets and privacy.** Provider keys come from `.env` through settings, never reach the browser or logs, and are never committed. Trip inputs and generated plans are not persisted or logged.
3. **Quality gates define done.** Every implementation task adds or updates an automated test. Tests use a fake model client, run offline, and pass with Ruff before a task is considered complete. CI runs the same checks.
4. **Deliberate dependencies.** Use the dependencies listed in `prd.md`. Any addition requires a reason in the plan and must keep the app runnable from the README in under ten minutes.
5. **Scope stays in the PRD.** Build only the v1 happy path and requirements in `prd.md`; put new features in Later until scope is explicitly revised.
6. **Travel claims stay honest.** Generated venue details and travel times are suggestions and estimates. The UI must tell travelers to verify current hours, routes, accessibility, and availability; the app must not imply live data or booking capability.
