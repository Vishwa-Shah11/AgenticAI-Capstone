# Research Notes

## Decisions from the course brief
- Level: Beginner; keep the app to one screen and one model call on the normal success path.
- Selected idea: #87 Travel Itinerary Planner.
- Course card asks for the city, dates, interests, a day-by-day itinerary, one backup per day, travel times, a packing list, Fetch MCP during build, and a passport-number write-blocking hook.
- Beginner build stack recommended by the guide: Python + FastAPI, plain HTML/CSS/JS, no database, one provider behind `LLMClient`.

## Deliberate scope interpretation
Travel times are estimates generated as part of the draft, not route calculations. V1 does not access live pages at runtime. The Fetch MCP server is used during development to inspect destination information or documentation and must have a saved proof transcript that names its tools.

## Open operational choice
The course lists GitHub Models as one provider option. Confirm the exact provider/model and credentials available in the build environment before implementing the provider adapter. Keep provider-specific code behind `LLMClient`.
