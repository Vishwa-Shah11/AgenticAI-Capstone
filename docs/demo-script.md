# RoamReady Three-Minute Demo Script

**Total duration**: 3:00  
**Format**: Timed beats with pre-prepared inputs to avoid long live typing

---

## Beat 1: Problem and User (0:00–0:20)

**Say**: "RoamReady helps independent travelers turn a destination, dates, and interests into a first-draft itinerary. The user is an independent traveler planning a short leisure trip who wants a useful starting plan without assembling a blank itinerary themselves."

**Show**: README.md first paragraph (pre-opened)

---

## Beat 2: Happy Path — Kyoto Itinerary (0:20–1:10)

**Pre-prepared inputs** (have ready to paste):
- Destination: `Kyoto`
- Start Date: `2026-03-01`
- End Date: `2026-03-03`
- Interests: `temples, food, gardens`

**Say**: "Let me generate a three-day Kyoto itinerary focused on temples, food, and gardens."

**Action**: 
1. Paste inputs into form
2. Click "Generate Itinerary"
3. Wait for response (or show pre-captured screenshot if no API key configured)

**Show**: 
- Form with inputs
- Loading state
- Generated itinerary with:
  - Day sections in date order
  - Activities with reasons
  - One backup per day
  - Travel estimates labeled as approximate
  - Packing list
  - "Model-generated draft" label
  - Verification reminder

**Say**: "Notice the model-generated label and the reminder to verify current hours, routes, accessibility, and availability. Travel times are estimates."

---

## Beat 3: Failure Path — No API Key (1:10–1:40)

**Say**: "What happens if the API key is missing or invalid?"

**Action**: 
1. Clear the form (or use a new browser tab)
2. Enter the same Kyoto inputs
3. Click "Generate Itinerary"
4. Show the error message

**Show**: 
- Error message displayed
- **All form values preserved** (destination, dates, interests still visible)

**Say**: "The user's entries are preserved. They can fix the configuration and try again without re-entering everything."

---

## Beat 4: Spec Kit Commit History (1:40–2:00)

**Say**: "This project follows a spec-driven development approach using GitHub Spec Kit."

**Action**: Show `git log --oneline -10` output (pre-captured or run quickly)

**Show**: Commit messages showing:
- T001: Project structure
- T002: LLM client and provider
- T003: Schema validation
- T004: API endpoint
- T005: Retry logic
- T006: UI
- T007: Session limit
- T011: CI
- T012: README

**Say**: "Each task was implemented incrementally with tests and evidence captured."

---

## Beat 5: Real Hook Denial (2:00–2:20)

**Say**: "The project uses custom Copilot hooks for safety. Here's a real example."

**Show**: Pre-captured screenshot or terminal output showing:
```
Denied by preToolUse hook: SECRET GUARD: this write resembles a credential. Read secrets from .env through settings; do not write the value into a file.
```

**Say**: "The secret guard hook blocked an attempt to write a credential-shaped value to a file. This prevents accidental secret leakage."

---

## Beat 6: MCP Proof (2:20–2:40)

**Say**: "The project uses the Fetch MCP server for build-time research. Here's the evidence."

**Show**: `evidence/mcp-proof.md` (pre-opened)

**Highlight**:
- Tool name: `roamready-fetch.fetch`
- Source URLs: `https://www.japan-guide.com/e/e3901.html`
- Facts retrieved: Kiyomizudera hours, admission, Kyoto history

**Say**: "The MCP server was used to verify visitor-planning facts from official tourism sources. The running app itself makes no live calls."

---

## Beat 7: Skill Evidence (2:40–2:50)

**Say**: "The itinerary-output Skill was invoked to review the prompt and schema against the spec."

**Show**: `evidence/skill-used.md` (pre-opened)

**Highlight**:
- Skill name: `itinerary-output`
- Task: Review system prompt and schema
- Finding: Schema doesn't enforce day count matching date range (noted for orchestration layer)

**Say**: "The Skill provided a real review and identified a potential mismatch."

---

## Beat 8: Future Idea (2:50–3:00)

**Say**: "Looking ahead, the PRD's Later section includes live maps, accurate route times, opening-hour checks, weather, saved trips, sharing, itinerary editing, calendar export, and multiple languages. These would require additional integrations and persistence beyond the current v1 scope."

**Show**: README.md "Scope Limitations" section briefly

**End**: "Thank you."

---

## Preparation Checklist

- [ ] App running at http://127.0.0.1:8000
- [ ] Form inputs pre-typed or ready to paste
- [ ] README.md open
- [ ] `git log --oneline -10` output captured
- [ ] Hook denial screenshot or terminal output captured
- [ ] `evidence/mcp-proof.md` open
- [ ] `evidence/skill-used.md` open
- [ ] Backup screenshots available if live demo fails

---

## Notes

- **Avoid long live typing**: Use pre-prepared inputs
- **Have backups**: Screenshots for each beat in case of network/API issues
- **Time each beat**: Practice to stay within 3:00 total
- **Be honest**: If something fails, acknowledge it and move on
