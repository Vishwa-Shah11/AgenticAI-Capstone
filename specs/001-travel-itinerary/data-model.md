# Data Model

No database is used in v1. These Pydantic models define transient API data.

## TripRequest
- `destination`: trimmed string, 2–100 characters
- `start_date`: ISO calendar date
- `end_date`: ISO calendar date; same day or later; total duration at most seven calendar days
- `interests`: 1–5 trimmed strings, each 2–60 characters

## Itinerary
- `destination`: string matching the requested destination
- `days`: ordered list with one entry per requested calendar date
- `packing_list`: 3–12 concise items

## DayPlan
- `date`: ISO date matching the requested date at this position
- `theme`: concise day summary
- `activities`: 2–4 Activity items
- `backup`: exactly one Activity
- `travel_estimate`: concise text explicitly described as approximate

## Activity
- `name`: suggested activity/place name
- `reason`: short explanation tied to an interest
- `practical_note`: optional; must not state verified current hours, price, route, or availability

## Error envelope
`{"error":{"code":"…","message":"…","request_id":"…"}}`

No fields are written to disk or included in application logs.
