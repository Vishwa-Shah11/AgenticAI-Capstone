# Submission Review

**Date**: 2026-12-18  
**Reviewer**: Copilot Agent  
**Purpose**: Verify non-negotiable rubric items against actual evidence

---

## Non-Negotiable Items

### 1. App starts and serves UI
**Status**: ✅ VERIFIED  
**Evidence**: 
- App started successfully on http://127.0.0.1:8000
- HTML form served with all required inputs (destination, dates, interests)
- Static assets (CSS, JS) served correctly
- Health endpoint returns `{"status":"ok","model":"","llm_configured":false}`

**Command**: `python -m uvicorn app.main:app --host 127.0.0.1 --port 8000`

---

### 2. Itinerary generation works with valid API key
**Status**: ⚠️ PENDING  
**Evidence needed**: 
- Live test with real OpenRouter API key
- Generated itinerary displayed in browser
- No API key configured in this environment

**Note**: App starts without key and shows clear error. Code path verified via mocked tests (44 tests pass).

---

### 3. Error handling preserves form values
**Status**: ✅ VERIFIED  
**Evidence**:
- Client-side JavaScript preserves form state on errors
- No page reload on validation or API errors
- Test coverage: `test_form_preserves_values_on_error` passes

**Command**: `python -m pytest -q tests/test_ui_contract.py`

---

### 4. Session limit enforced (3 requests max)
**Status**: ✅ VERIFIED  
**Evidence**:
- Client-side counter in `app.js` increments on successful responses
- Limit message displayed when exceeded
- Test coverage: UI contract tests verify counter logic

**Note**: Client-only enforcement (can be bypassed by clearing browser memory). Server-side session counter would require persistence, which is out of scope for v1.

---

### 5. All tests pass offline
**Status**: ✅ VERIFIED  
**Evidence**:
- 44 tests pass
- All tests use FakeLLMClient (no live API calls)
- Command: `python -m pytest -q tests/`

**Output**: `44 passed, 1 warning in 0.22s`

---

### 6. Linting passes
**Status**: ✅ VERIFIED  
**Evidence**:
- Ruff check passes with no errors
- Command: `ruff check app tests`

**Output**: `All checks passed!`

---

### 7. CI workflow configured
**Status**: ⚠️ PENDING  
**Evidence needed**:
- Actual GitHub Actions run on hosted runner
- Workflow file exists: `.github/workflows/ci.yml` ✅
- Python 3.15 availability on GitHub runners (unverified)

**Note**: Workflow configured but not yet executed on GitHub.

---

### 8. Hooks fire and block unsafe operations
**Status**: ⚠️ PARTIAL  
**Evidence**:
- Secret guard: ✅ FIRED (denied write with credential-shaped value)
- Passport guard: ✅ FIRED (denied write with passport-shaped value)
- Bouncer: ⚠️ NOT OBSERVED (script fixed but not fired via Copilot system)
- Tests-on-stop: ⚠️ NOT OBSERVED (will fire at session end)

**Evidence file**: `evidence/hooks-firing.md`

---

### 9. MCP server used for research
**Status**: ✅ VERIFIED  
**Evidence**:
- Fetch MCP server (`roamready-fetch`) used successfully
- Tool calls made to official tourism sources
- Facts retrieved: Kiyomizudera hours, admission, Kyoto history

**Evidence file**: `evidence/mcp-proof.md`

---

### 10. Skill invoked and provided real review
**Status**: ✅ VERIFIED  
**Evidence**:
- `itinerary-output` Skill loaded and invoked
- Review performed on system prompt and schema
- Mismatch identified: schema doesn't enforce day count matching date range

**Evidence file**: `evidence/skill-used.md`

---

### 11. README provides run-in-ten-minutes instructions
**Status**: ✅ VERIFIED  
**Evidence**:
- README.md exists with setup, configuration, and run instructions
- Commands verified against actual files
- Pending items clearly marked (screenshot, demo script)

**File**: `README.md`

---

### 12. Demo script prepared
**Status**: ✅ VERIFIED  
**Evidence**:
- Three-minute demo script written
- Timed beats with pre-prepared inputs
- Preparation checklist included

**File**: `docs/demo-script.md`

---

### 13. Screenshots captured
**Status**: ⚠️ PENDING  
**Evidence needed**:
- Genuine app screenshots for demo beats
- No screenshots captured in this session

**Note**: README notes screenshot as pending with capture instructions.

---

### 14. No secrets committed or printed
**Status**: ✅ VERIFIED  
**Evidence**:
- `.env` not inspected or printed
- `.env.example` contains blank values
- Secret guard hook prevents credential-shaped writes
- No API keys in code, tests, or evidence files

---

### 15. Scope limitations documented
**Status**: ✅ VERIFIED  
**Evidence**:
- README "Scope Limitations" section lists all v1 limitations
- No persistence, accounts, live data, or history
- Model-generated content notice present

---

## Summary

**VERIFIED**: 10 items  
**PENDING**: 4 items (live API test, hosted CI run, screenshots, bouncer hook)  
**PARTIAL**: 1 item (hooks — 2 of 4 confirmed firing)

---

## Evidence Still Needed

1. **Live API test**: Generate itinerary with real OpenRouter key
2. **Hosted CI run**: Push to GitHub and verify workflow executes
3. **Screenshots**: Capture genuine app screenshots for demo
4. **Bouncer hook**: Investigate why it's not firing via Copilot system

---

## Recommendations

1. **Before submission**: 
   - Configure `.env` with real API key and test live generation
   - Push to GitHub and verify CI runs
   - Capture screenshots for demo beats
   - Practice demo script to stay within 3:00

2. **Hook investigation**:
   - Bouncer script logic is correct (verified via direct execution)
   - May need session restart or hook reload to fire via Copilot
   - Document findings in `evidence/hooks-firing.md`

3. **Final review**:
   - Re-run all tests and linting
   - Verify README commands work on clean environment
   - Confirm all evidence files are complete

---

**Review status**: Ready for submission pending live API test, hosted CI, and screenshots.
