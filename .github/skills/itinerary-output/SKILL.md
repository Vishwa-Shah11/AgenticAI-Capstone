---
name: itinerary-output
description: Shape and review RoamReady itinerary prompts and outputs against the itinerary schema, date coverage, estimate labels, and travel-information limits.
---

# RoamReady itinerary output

Use this when changing the itinerary prompt, response schema, or output rendering.

1. Read the related requirements in `prd.md` and `specs/001-travel-itinerary/spec.md`.
2. Preserve the requested destination and interests. Do not invent traveler preferences.
3. Require one output day per requested calendar date, in order; include 2–4 activities and exactly one backup per day.
4. Keep practical notes concise. Do not state current opening hours, prices, availability, or verified routes; label travel times as estimates.
5. Validate all model output with the Pydantic schema. Add or update mocked tests for valid and invalid responses.
6. Keep the UI notice that the content is model-generated and that changing details must be verified.
7. Report the requirement IDs covered and the tests changed.
