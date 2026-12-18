from __future__ import annotations

import asyncio
import socket

import pytest

from app.config import Settings
from app.errors import LLMConfigurationError
from app.llm import LLMRequest, NoKeyLLMClient, get_llm_client


def test_no_key_client_returns_typed_configuration_error() -> None:
    client = NoKeyLLMClient()

    with pytest.raises(LLMConfigurationError):
        asyncio.run(client.generate(LLMRequest(messages=[{"role": "user", "content": "test"}])))


def test_get_llm_client_returns_no_key_without_configuration() -> None:
    client = get_llm_client(
        Settings(OPENROUTER_API_KEY="", MODEL="", OPENROUTER_BASE_URL="https://openrouter.ai/api/v1")
    )

    assert isinstance(client, NoKeyLLMClient)


def test_fake_llm_client_is_used_without_network(fake_llm_client, monkeypatch) -> None:
    fake_llm_client.response = {"content": "{\"ok\": true}", "model": "fake/model"}

    def deny_network(*args, **kwargs):
        raise AssertionError("network call attempted")

    monkeypatch.setattr(socket, "create_connection", deny_network)

    response = asyncio.run(
        fake_llm_client.generate(LLMRequest(messages=[{"role": "user", "content": "return json"}]))
    )

    assert response["content"] == "{\"ok\": true}"
    assert response["model"] == "fake/model"
    assert fake_llm_client.called == 1
