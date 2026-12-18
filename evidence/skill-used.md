# Skill use evidence

Skill configured: `.github/skills/itinerary-output/SKILL.md`.

## T008 itinerary-output Skill invocation

**Skill name**: `itinerary-output`

**Invocation method**: Copilot Chat `/itinerary-output` command

**Task**: Review the itinerary system prompt and schema against the spec, and list any mismatch without editing files.

**Observed results**:

The Skill was successfully loaded and invoked. The review covered:

1. **System prompt** (`backend/app/prompts/system.md`):
   - ✅ Correctly requires JSON output matching the schema
   - ✅ Prohibits claiming live/verified opening hours, prices, availability, or routes
   - ✅ Requires travel times to be marked as approximate estimates

2. **Schema** (`backend/app/schemas.py`):
   - ✅ Enforces 2–4 activities per day
   - ✅ Enforces exactly one backup per day
   - ✅ Enforces packing list bounds (3–12 items)
   - ✅ Validates destination (2–100 chars)
   - ✅ Validates interests (1–5 items, each 2–60 chars)
   - ✅ Validates date range (1–7 days)

3. **Mismatch found**:
   - ⚠️ Schema does not enforce that the number of days matches the requested date range
   - The `Itinerary.days` field only requires `min_length=1`, but the spec requires one day per requested calendar date
   - This validation should occur in the orchestration layer (T005 retry logic) rather than the schema itself

4. **UI compliance**:
   - ✅ Model-generated label present in UI
   - ✅ Verification notice present
   - ✅ No live data claims

**Requirement IDs covered**: FR-003, FR-004, FR-006

**Tests changed**: None (review only, no edits)

