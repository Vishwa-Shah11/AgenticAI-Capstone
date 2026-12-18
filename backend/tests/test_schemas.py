from __future__ import annotations

from datetime import date

import pytest
from pydantic import ValidationError

from app.schemas import Activity, DayPlan, Itinerary, TripRequest


def test_valid_trip_request() -> None:
    req = TripRequest(
        destination="Kyoto",
        start_date=date(2026, 3, 1),
        end_date=date(2026, 3, 3),
        interests=["temples", "food"],
    )
    assert req.destination == "Kyoto"
    assert len(req.interests) == 2


def test_trip_request_trims_destination() -> None:
    req = TripRequest(
        destination="  Paris  ",
        start_date=date(2026, 3, 1),
        end_date=date(2026, 3, 1),
        interests=["art"],
    )
    assert req.destination == "Paris"


def test_trip_request_trims_interests() -> None:
    req = TripRequest(
        destination="Tokyo",
        start_date=date(2026, 3, 1),
        end_date=date(2026, 3, 2),
        interests=["  museums  ", " food "],
    )
    assert req.interests == ["museums", "food"]


def test_trip_request_missing_destination() -> None:
    with pytest.raises(ValidationError):
        TripRequest(
            start_date=date(2026, 3, 1),
            end_date=date(2026, 3, 2),
            interests=["art"],
        )


def test_trip_request_blank_destination() -> None:
    with pytest.raises(ValidationError):
        TripRequest(
            destination="   ",
            start_date=date(2026, 3, 1),
            end_date=date(2026, 3, 2),
            interests=["art"],
        )


def test_trip_request_destination_too_short() -> None:
    with pytest.raises(ValidationError):
        TripRequest(
            destination="A",
            start_date=date(2026, 3, 1),
            end_date=date(2026, 3, 2),
            interests=["art"],
        )


def test_trip_request_destination_too_long() -> None:
    with pytest.raises(ValidationError):
        TripRequest(
            destination="A" * 101,
            start_date=date(2026, 3, 1),
            end_date=date(2026, 3, 2),
            interests=["art"],
        )


def test_trip_request_missing_interests() -> None:
    with pytest.raises(ValidationError):
        TripRequest(
            destination="Kyoto",
            start_date=date(2026, 3, 1),
            end_date=date(2026, 3, 2),
        )


def test_trip_request_empty_interests() -> None:
    with pytest.raises(ValidationError):
        TripRequest(
            destination="Kyoto",
            start_date=date(2026, 3, 1),
            end_date=date(2026, 3, 2),
            interests=[],
        )


def test_trip_request_too_many_interests() -> None:
    with pytest.raises(ValidationError):
        TripRequest(
            destination="Kyoto",
            start_date=date(2026, 3, 1),
            end_date=date(2026, 3, 2),
            interests=["a", "b", "c", "d", "e", "f"],
        )


def test_trip_request_blank_interest() -> None:
    with pytest.raises(ValidationError):
        TripRequest(
            destination="Kyoto",
            start_date=date(2026, 3, 1),
            end_date=date(2026, 3, 2),
            interests=["  "],
        )


def test_trip_request_interest_too_short() -> None:
    with pytest.raises(ValidationError):
        TripRequest(
            destination="Kyoto",
            start_date=date(2026, 3, 1),
            end_date=date(2026, 3, 2),
            interests=["a"],
        )


def test_trip_request_interest_too_long() -> None:
    with pytest.raises(ValidationError):
        TripRequest(
            destination="Kyoto",
            start_date=date(2026, 3, 1),
            end_date=date(2026, 3, 2),
            interests=["a" * 61],
        )


def test_trip_request_reversed_dates() -> None:
    with pytest.raises(ValidationError):
        TripRequest(
            destination="Kyoto",
            start_date=date(2026, 3, 5),
            end_date=date(2026, 3, 1),
            interests=["temples"],
        )


def test_trip_request_eight_day_trip() -> None:
    with pytest.raises(ValidationError):
        TripRequest(
            destination="Kyoto",
            start_date=date(2026, 3, 1),
            end_date=date(2026, 3, 8),
            interests=["temples"],
        )


def test_trip_request_seven_day_trip_valid() -> None:
    req = TripRequest(
        destination="Kyoto",
        start_date=date(2026, 3, 1),
        end_date=date(2026, 3, 7),
        interests=["temples"],
    )
    assert (req.end_date - req.start_date).days == 6


def test_trip_request_single_day_valid() -> None:
    req = TripRequest(
        destination="Kyoto",
        start_date=date(2026, 3, 1),
        end_date=date(2026, 3, 1),
        interests=["temples"],
    )
    assert req.start_date == req.end_date


def test_valid_activity() -> None:
    act = Activity(
        name="Fushimi Inari",
        reason="Famous for temples and fox statues",
        practical_note="Visit early morning",
    )
    assert act.name == "Fushimi Inari"


def test_activity_missing_name() -> None:
    with pytest.raises(ValidationError):
        Activity(
            reason="Some reason",
        )


def test_activity_missing_reason() -> None:
    with pytest.raises(ValidationError):
        Activity(
            name="Some place",
        )


def test_activity_blank_name() -> None:
    with pytest.raises(ValidationError):
        Activity(
            name="",
            reason="Some reason",
        )


def test_activity_blank_reason() -> None:
    with pytest.raises(ValidationError):
        Activity(
            name="Some place",
            reason="",
        )


def test_valid_day_plan() -> None:
    day = DayPlan(
        date=date(2026, 3, 1),
        theme="Temples and gardens",
        activities=[
            Activity(name="Kinkaku-ji", reason="Golden temple"),
            Activity(name="Ryoan-ji", reason="Zen garden"),
        ],
        backup=Activity(name="Nijo Castle", reason="Historic site"),
        travel_estimate="Approximately 20 minutes by bus",
    )
    assert len(day.activities) == 2


def test_day_plan_too_few_activities() -> None:
    with pytest.raises(ValidationError):
        DayPlan(
            date=date(2026, 3, 1),
            theme="Temples",
            activities=[Activity(name="Kinkaku-ji", reason="Golden temple")],
            backup=Activity(name="Nijo Castle", reason="Historic site"),
            travel_estimate="20 minutes",
        )


def test_day_plan_too_many_activities() -> None:
    with pytest.raises(ValidationError):
        DayPlan(
            date=date(2026, 3, 1),
            theme="Temples",
            activities=[
                Activity(name="A", reason="r1"),
                Activity(name="B", reason="r2"),
                Activity(name="C", reason="r3"),
                Activity(name="D", reason="r4"),
                Activity(name="E", reason="r5"),
            ],
            backup=Activity(name="F", reason="r6"),
            travel_estimate="20 minutes",
        )


def test_valid_itinerary() -> None:
    itin = Itinerary(
        destination="Kyoto",
        days=[
            DayPlan(
                date=date(2026, 3, 1),
                theme="Temples",
                activities=[
                    Activity(name="Kinkaku-ji", reason="Golden temple"),
                    Activity(name="Ryoan-ji", reason="Zen garden"),
                ],
                backup=Activity(name="Nijo Castle", reason="Historic site"),
                travel_estimate="Approximately 20 minutes",
            )
        ],
        packing_list=["Comfortable shoes", "Water bottle", "Sunscreen"],
    )
    assert itin.destination == "Kyoto"
    assert len(itin.days) == 1


def test_itinerary_missing_destination() -> None:
    with pytest.raises(ValidationError):
        Itinerary(
            days=[
                DayPlan(
                    date=date(2026, 3, 1),
                    theme="Temples",
                    activities=[
                        Activity(name="A", reason="r1"),
                        Activity(name="B", reason="r2"),
                    ],
                    backup=Activity(name="C", reason="r3"),
                    travel_estimate="20 minutes",
                )
            ],
            packing_list=["a", "b", "c"],
        )


def test_itinerary_missing_days() -> None:
    with pytest.raises(ValidationError):
        Itinerary(
            destination="Kyoto",
            packing_list=["a", "b", "c"],
        )


def test_itinerary_empty_days() -> None:
    with pytest.raises(ValidationError):
        Itinerary(
            destination="Kyoto",
            days=[],
            packing_list=["a", "b", "c"],
        )


def test_itinerary_packing_list_too_short() -> None:
    with pytest.raises(ValidationError):
        Itinerary(
            destination="Kyoto",
            days=[
                DayPlan(
                    date=date(2026, 3, 1),
                    theme="Temples",
                    activities=[
                        Activity(name="A", reason="r1"),
                        Activity(name="B", reason="r2"),
                    ],
                    backup=Activity(name="C", reason="r3"),
                    travel_estimate="20 minutes",
                )
            ],
            packing_list=["a", "b"],
        )


def test_itinerary_packing_list_too_long() -> None:
    with pytest.raises(ValidationError):
        Itinerary(
            destination="Kyoto",
            days=[
                DayPlan(
                    date=date(2026, 3, 1),
                    theme="Temples",
                    activities=[
                        Activity(name="A", reason="r1"),
                        Activity(name="B", reason="r2"),
                    ],
                    backup=Activity(name="C", reason="r3"),
                    travel_estimate="20 minutes",
                )
            ],
            packing_list=["a"] * 13,
        )
