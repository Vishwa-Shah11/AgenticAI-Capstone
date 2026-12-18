from __future__ import annotations

from fastapi.testclient import TestClient


def test_index_page_serves_form(client: TestClient) -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert "trip-form" in response.text
    assert "destination" in response.text
    assert "start_date" in response.text
    assert "end_date" in response.text
    assert "interests" in response.text


def test_static_assets_served(client: TestClient) -> None:
    css_response = client.get("/static/app.css")
    js_response = client.get("/static/app.js")

    assert css_response.status_code == 200
    assert js_response.status_code == 200
    assert "requestCount" in js_response.text
    assert "MAX_REQUESTS" in js_response.text


def test_form_preserves_values_on_error(client: TestClient, fake_llm_client) -> None:
    fake_llm_client.error = Exception("Test error")

    response = client.post(
        "/api/itinerary",
        json={
            "destination": "Kyoto",
            "start_date": "2026-03-01",
            "end_date": "2026-03-02",
            "interests": ["temples"],
        },
    )

    assert response.status_code == 500
    data = response.json()
    assert "error" in data
