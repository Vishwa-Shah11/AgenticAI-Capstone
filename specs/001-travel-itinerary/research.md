# Research Notes

## Decisions from the course brief
- Level: Beginner; keep the app to one screen and one model call on the normal success path.
- Selected idea: #87 Travel Itinerary Planner.
- Course card asks for the city, dates, interests, a day-by-day itinerary, one backup per day, travel times, a packing list, Fetch MCP during build, and a passport-number write-blocking hook.
- Beginner build stack recommended by the guide: Python + FastAPI, plain HTML/CSS/JS, no database, one provider behind `LLMClient`.

## Deliberate scope interpretation
Travel times are estimates generated as part of the draft, not route calculations. V1 does not access live pages at runtime. The Fetch MCP server is used during development to inspect destination information or documentation and must have a saved proof transcript that names its tools.

## Provider choice
The user chose their own OpenRouter API key. Read `OPENROUTER_API_KEY`, `MODEL`, and `OPENROUTER_BASE_URL` from the user's local `.env`; never request, read aloud, log, or commit the key. `.env.example` contains a blank credential/model value and the documented OpenRouter API base URL. The user will choose the model slug in their local `.env`.

OpenRouter documents an OpenAI-compatible chat completions endpoint at `https://openrouter.ai/api/v1/chat/completions`, with a bearer API key and a model slug in the request body: [OpenRouter first request guide](https://learn.openrouter.ai/courses/first-request/make-a-request), [OpenRouter developer platform](https://openrouter.ai/developers). Recheck the current official API details with the configured Fetch MCP server during implementation.
