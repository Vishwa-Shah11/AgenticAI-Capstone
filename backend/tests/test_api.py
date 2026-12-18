from __future__ import annotations

import json

from fastapi.testclient import TestClient


def test_valid_itinerary_request(client: TestClient, fake_llm_client) -> None:
    fake_llm_client.response = {
        "content": json.dumps(
            {
                "destination": "Kyoto",
                "days": [
                    {
                        "date": "2026-03-01",
                        "theme": "Temples",
                        "activities": [
                            {"name": "Kinkaku-ji", "reason": "Golden temple"},
                            {"name": "Ryoan-ji", "reason": "Zen garden"},
                        ],
                        "backup": {"name": "Nijo Castle", "reason": "Historic site"},
                        "travel_estimate": "Approximately 20 minutes",
                    }
                ],
                "packing_list": ["Shoes", "Water", "Sunscreen"],
            }
        ),
        "model": "fake/model",
    }

    response = client.post(
        "/api/itinerary",
        json={
            "destination": "Kyoto",
            "start_date": "2026-03-01",
            "end_date": "2026-03-01",
            "interests": ["temples"],
        },
    )

    assert response.status_code == 200
    data = response.json()
    assert data["destination"] == "Kyoto"
    assert len(data["days"]) == 1
    assert fake_llm_client.called == 1


def test_invalid_dates_do_not_invoke_model(client: TestClient, fake_llm_client) -> None:
    response = client.post(
        "/api/itinerary",
        json={
            "destination": "Kyoto",
            "start_date": "2026-03-05",
            "end_date": "2026-03-01",
            "interests": ["temples"],
        },
    )

    assert response.status_code == 400
    data = response.json()
    assert data["error"]["code"] == "VALIDATION_ERROR"
    assert fake_llm_client.called == 0


def test_missing_fields_do_not_invoke_model(client: TestClient, fake_llm_client) -> None:
    response = client.post(
        "/api/itinerary",
        json={
            "start_date": "2026-03-01",
            "end_date": "2026-03-02",
            "interests": ["temples"],
        },
    )

    assert response.status_code == 400
    data = response.json()
    assert data["error"]["code"] == "VALIDATION_ERROR"
    assert fake_llm_client.called == 0


def test_blank_destination_does_not_invoke_model(client: TestClient, fake_llm_client) -> None:
    response = client.post(
        "/api/itinerary",
        json={
            "destination": "   ",
            "start_date": "2026-03-01",
            "end_date": "2026-03-02",
            "interests": ["temples"],
        },
    )

    assert response.status_code == 400
    data = response.json()
    assert data["error"]["code"] == "VALIDATION_ERROR"
    assert fake_llm_client.called == 0


def test_eight_day_trip_does_not_invoke_model(client: TestClient, fake_llm_client) -> None:
    response = client.post(
        "/api/itinerary",
        json={
            "destination": "Kyoto",
            "start_date": "2026-03-01",
            "end_date": "2026-03-08",
            "interests": ["temples"],
        },
    )

    assert response.status_code == 400
    data = response.json()
    assert data["error"]["code"] == "VALIDATION_ERROR"
    assert fake_llm_client.called == 0


def test_valid_response_returned_in_schema(client: TestClient, fake_llm_client) -> None:
    fake_llm_client.response = {
        "content": json.dumps(
            {
                "destination": "Tokyo",
                "days": [
                    {
                        "date": "2026-03-01",
                        "theme": "Museums",
                        "activities": [
                            {"name": "Tokyo National Museum", "reason": "Art and history"},
                            {"name": "Edo-Tokyo Museum", "reason": "Cultural heritage"},
                        ],
                        "backup": {"name": "Ueno Park", "reason": "Museums and zoo"},
                        "travel_estimate": "Approximately 15 minutes by train",
                    }
                ],
                "packing_list": ["Comfortable shoes", "Water bottle", "Map"],
            }
        ),
        "model": "fake/model",
    }

    response = client.post(
        "/api/itinerary",
        json={
            "destination": "Tokyo",
            "start_date": "2026-03-01",
            "end_date": "2026-03-01",
            "interests": ["museums"],
        },
    )

    assert response.status_code == 200
    data = response.json()
    assert data["destination"] == "Tokyo"
    assert len(data["days"]) == 1
    assert len(data["days"][0]["activities"]) == 2
    assert "backup" in data["days"][0]
    assert len(data["packing_list"]) == 3


def test_no_real_provider_reached(client: TestClient, fake_llm_client) -> None:
    fake_llm_client.response = {
        "content": json.dumps(
            {
                "destination": "Osaka",
                "days": [
                    {
                        "date": "2026-03-01",
                        "theme": "Food",
                        "activities": [
                            {"name": "Street food tour", "reason": "Local cuisine"},
                            {"name": "Market visit", "reason": "Fresh ingredients"},
                        ],
                        "backup": {"name": "Cooking class", "reason": "Learn local dishes"},
                        "travel_estimate": "Approximately 10 minutes",
                    }
                ],
                "packing_list": ["Appetite", "Cash", "Comfortable shoes"],
            }
        ),
        "model": "fake/model",
    }

    response = client.post(
        "/api/itinerary",
        json={
            "destination": "Osaka",
            "start_date": "2026-03-01",
            "end_date": "2026-03-01",
            "interests": ["food"],
        },
    )

    assert response.status_code == 200
    assert fake_llm_client.called == 1
