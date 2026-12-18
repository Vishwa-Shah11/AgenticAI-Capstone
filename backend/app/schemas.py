from __future__ import annotations

from datetime import date
from typing import Annotated

from pydantic import BaseModel, Field, field_validator, model_validator


class TripRequest(BaseModel):
    destination: Annotated[str, Field(min_length=2, max_length=100)]
    start_date: date
    end_date: date
    interests: Annotated[list[str], Field(min_length=1, max_length=5)]

    @field_validator("destination", mode="before")
    @classmethod
    def validate_destination(cls, v: str) -> str:
        if not isinstance(v, str):
            raise ValueError("destination must be a string")
        trimmed = v.strip()
        if len(trimmed) < 2:
            raise ValueError("destination must be at least 2 characters")
        if len(trimmed) > 100:
            raise ValueError("destination must be at most 100 characters")
        return trimmed

    @field_validator("interests", mode="before")
    @classmethod
    def validate_interests(cls, v: list[str]) -> list[str]:
        if not isinstance(v, list):
            raise ValueError("interests must be a list")
        if len(v) < 1 or len(v) > 5:
            raise ValueError("interests must have 1-5 items")
        trimmed = []
        for item in v:
            if not isinstance(item, str):
                raise ValueError("each interest must be a string")
            t = item.strip()
            if len(t) < 2:
                raise ValueError("each interest must be at least 2 characters")
            if len(t) > 60:
                raise ValueError("each interest must be at most 60 characters")
            trimmed.append(t)
        return trimmed

    @model_validator(mode="after")
    def validate_dates(self) -> "TripRequest":
        if self.end_date < self.start_date:
            raise ValueError("end_date must be same day or later than start_date")
        duration = (self.end_date - self.start_date).days + 1
        if duration > 7:
            raise ValueError("trip duration must be at most 7 calendar days")
        return self


class Activity(BaseModel):
    name: Annotated[str, Field(min_length=1, max_length=200)]
    reason: Annotated[str, Field(min_length=1, max_length=500)]
    practical_note: Annotated[str | None, Field(default=None, max_length=500)] = None


class DayPlan(BaseModel):
    date: date
    theme: Annotated[str, Field(min_length=1, max_length=200)]
    activities: Annotated[list[Activity], Field(min_length=2, max_length=4)]
    backup: Activity
    travel_estimate: Annotated[str, Field(min_length=1, max_length=500)]


class Itinerary(BaseModel):
    destination: str
    days: Annotated[list[DayPlan], Field(min_length=1)]
    packing_list: Annotated[list[str], Field(min_length=3, max_length=12)]

    @model_validator(mode="after")
    def validate_days_match_dates(self) -> "Itinerary":
        if not self.days:
            raise ValueError("itinerary must have at least one day")
        return self
