from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import pytest
from fastapi.testclient import TestClient

from app.llm import LLMClient, LLMRequest


@dataclass
class FakeLLMClient(LLMClient):
    response: dict[str, Any] | None = None
    error: Exception | None = None
    called: int = 0

    async def generate(self, request: LLMRequest) -> dict[str, Any]:
        self.called += 1
        if self.error is not None:
            raise self.error
        if self.response is None:
            return {"content": "{}", "model": "fake/model"}
        return self.response


@pytest.fixture
def fake_llm_client() -> FakeLLMClient:
    return FakeLLMClient()


@pytest.fixture
def client(fake_llm_client: FakeLLMClient, monkeypatch: pytest.MonkeyPatch) -> TestClient:
    import app.main

    monkeypatch.setattr(app.main, "get_llm_client", lambda: fake_llm_client)
    return TestClient(app.main.app)



