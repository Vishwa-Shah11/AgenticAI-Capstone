# RoamReady

RoamReady helps independent travelers turn a destination, trip dates, and interests into a first-draft itinerary. Enter those details on one screen; the language model creates a structured day-by-day plan with activity suggestions, one backup per day, estimated travel times, and a packing list.

**Important**: All generated itineraries are model-generated drafts. Travel times are estimates. You must verify current opening hours, routes, accessibility, and availability before traveling.

## Screenshot

*Screenshot pending — the app is functional but a genuine screenshot has not yet been captured. To capture: start the app, open http://127.0.0.1:8000, and save a screenshot to `docs/screenshot.png`.*


## Setup (Windows PowerShell)

### Prerequisites

- Python 3.15 (the project targets Python 3.15; Python 3.14 works for local development due to dependency compatibility)
- Git

### 1. Clone and navigate

```powershell
git clone <repository-url>
cd "Agentic AI Capstone"
```

### 2. Create virtual environment

```powershell
python -m venv .venv314
.\.venv314\Scripts\Activate.ps1
```

### 3. Verify Python version

```powershell
python --version
```

Expected output: `Python 3.15.x` or `Python 3.14.x`

### 4. Install dependencies

```powershell
Set-Location backend
python -m pip install -e ".[dev]"
Set-Location ..
```

### 5. Configure environment

Create a `.env` file in the project root by copying `.env.example`:

```powershell
Copy-Item .env.example .env
```

Edit `.env` and fill in:
- `OPENROUTER_API_KEY`: Your OpenRouter API key (get one from https://openrouter.ai/keys)
- `MODEL`: Your chosen OpenRouter model slug (e.g., `openai/gpt-4`, `anthropic/claude-3.5-sonnet`)

**Never commit `.env` or share your API key.**

The app starts without a key and will show a clear error when you try to generate an itinerary.

### 6. Run the app

```powershell
Set-Location backend
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000 in your browser.

## Configuration

| Variable | Description | Example |
|----------|-------------|---------|
| `OPENROUTER_API_KEY` | Your OpenRouter API key | (get from openrouter.ai/keys) |
| `MODEL` | OpenRouter model slug | `openai/gpt-4` |
| `OPENROUTER_BASE_URL` | API base URL (optional) | `https://openrouter.ai/api/v1` |
| `MAX_REQUESTS_PER_SESSION` | Max itinerary requests per session (optional) | `3` |

## Running Tests and Linting

All tests are offline and use mocked clients. No live API calls are made.

### Run tests

```powershell
Set-Location backend
python -m pytest -q tests/
```

### Run linting

```powershell
ruff check app tests
```

## Scope Limitations

RoamReady v1 is intentionally limited:

- **No persistence**: Trip data and generated itineraries are not saved
- **No accounts**: No login, collaboration, or multi-tenancy
- **No live data**: No maps, routing, opening hours, weather, or booking integrations
- **No history**: No saved trips or sharing
- **Session limit**: Maximum 3 itinerary requests per browser session
- **Model-generated only**: All content is AI-generated and requires verification

## Model-Generated Content Notice

Every generated itinerary is marked as model-generated. The app displays:

- A "Model-generated draft" label
- A reminder to verify current hours, routes, accessibility, and availability
- Travel times labeled as estimates

**You must verify all details before traveling.** The app does not claim live or verified data.

## Course Tools Evidence

This project uses GitHub Copilot Agent mode with custom hooks, Skills, and MCP servers. Evidence is captured in the `evidence/` directory:

| Tool | Evidence File | Status |
|------|---------------|--------|
| Constitution | `.specify/memory/constitution.md` | ✅ Present |
| Spec | `specs/001-travel-itinerary/spec.md` | ✅ Present |
| Plan | `specs/001-travel-itinerary/plan.md` | ✅ Present |
| Tasks | `specs/001-travel-itinerary/tasks.md` | ✅ Present |
| Skill | `evidence/skill-used.md` | ✅ Captured |
| Hooks | `evidence/hooks-firing.md` | ⚠️ Partial (2 of 4 hooks confirmed firing) |
| MCP | `evidence/mcp-proof.md` | ✅ Captured |
| CI | `.github/workflows/ci.yml` | ✅ Configured (not yet run on GitHub) |
| Demo | `docs/demo-script.md` | ⚠️ Pending |

**Note**: Hook evidence shows secret guard and passport guard firing via Copilot. Bouncer and tests-on-stop hooks are configured but were not observed firing through the Copilot system during this session.

## Troubleshooting

### App won't start

- Verify Python version: `python --version`
- Check dependencies are installed: `python -m pip list`
- Ensure you're in the `backend` directory when running uvicorn

### Tests fail

- Ensure you're using the virtual environment: `.\.venv314\Scripts\Activate.ps1`
- Run from the `backend` directory: `Set-Location backend`
- Check that all dependencies are installed: `python -m pip install -e ".[dev]"`

### Itinerary generation fails

- Verify `.env` exists and contains `OPENROUTER_API_KEY` and `MODEL`
- Check your OpenRouter account has credits
- Review the error message in the browser for specific details

## License

This project is part of an Agentic AI Capstone course assignment.
