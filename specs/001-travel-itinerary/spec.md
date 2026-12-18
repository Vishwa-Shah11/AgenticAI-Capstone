# Feature Specification: Travel Itinerary Generation

**Feature branch**: `001-travel-itinerary`  
**Input**: `prd.md`  
**Status**: Draft

## User scenarios and testing

### User Story 1 — Generate a short itinerary (Priority: P1)

As an independent traveler, I want to enter a destination, dates, and interests and receive a day-by-day draft so I can start planning without assembling a blank itinerary myself.

**Why this priority**: This is the complete core value and the capstone demo path.

**Independent test**: Submit valid trip details using a fake model that returns a valid itinerary. Verify the request data, number of days, displayed activity suggestions, backups, estimates, and packing list.

**Acceptance scenarios**:
1. **Given** a destination, valid dates no more than seven days apart, and at least one interest, **when** the traveler generates a plan, **then** the app displays one itinerary day per trip day, activities, exactly one backup per day, estimated travel-time notes, and a packing list.
2. **Given** a generated plan, **when** the traveler reads it, **then** the app marks it as model-generated and says current venue and route details must be verified.

### User Story 2 — Recover from invalid input or model failure (Priority: P2)

As a traveler, I want clear validation and provider error messages while my entries remain on screen so I can correct the issue or try again.

**Independent test**: Exercise invalid dates, missing fields, missing API configuration, rate limit, provider outage, and invalid model JSON with a fake client/provider adapter.

**Acceptance scenarios**:
1. **Given** a missing destination or invalid/overlong date range, **when** the traveler submits, **then** the app explains the field issue and does not call the model.
2. **Given** a provider outage or malformed model response, **when** generation fails, **then** the app shows a specific, nontechnical message and preserves all entered fields.
3. **Given** no model key, **when** the traveler submits, **then** the app explains how to configure the key without exposing or requesting it in the browser.

## Requirements

### Functional requirements
- **FR-001**: The app MUST present destination, start date, end date, and interests on one screen.
- **FR-002**: The app MUST accept trips from one through seven calendar days and reject invalid ranges before calling the model.
- **FR-003**: The app MUST issue one model request for a valid submission and require structured JSON matching the itinerary schema.
- **FR-004**: The schema MUST include a day for each trip date, at least two activities per day, exactly one backup activity per day, estimated travel-time notes, and a packing list.
- **FR-005**: The app MUST validate model output, retry once if invalid, then return a clear error.
- **FR-006**: The UI MUST label output as model-generated and all travel times as estimates; it MUST instruct users to verify changing details.
- **FR-007**: The app MUST distinguish missing model configuration, rate limiting, provider unavailability, and invalid output.
- **FR-008**: The app MUST preserve user-entered values when validation or generation fails.
- **FR-009**: The app MUST NOT persist or log trip data, generated itinerary text, or secrets.
- **FR-010**: The app MUST enforce a maximum output size and a three-generation session limit.

### Key entities
- **TripRequest**: destination, start date, end date, and interests; transient request data.
- **Itinerary**: destination, ordered daily plans, and packing list; validated model response, not persisted.
- **DayPlan**: date, concise theme, activities, one backup activity, and estimate notes.
- **Activity**: name, short reason it fits an interest, and optional practical note. No asserted live opening hours, prices, or availability.

## Assumptions and constraints
- The first release uses one model request per valid submission, with one bounded retry only when the response fails schema validation.
- No maps, live travel feed, or external data source is integrated at runtime.
- Users verify itinerary details before traveling.
- The Fetch MCP server is a build-time course tool. Its use must be proven separately; it does not imply runtime browsing by the app.
- The app has no accounts, database, history, or real personal data.

## Out of scope
Bookings, live routes, weather, opening hours, accommodation recommendations, accounts, saved trips, collaboration, calendar sync, image input, and multi-agent planning.
