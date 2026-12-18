from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Protocol

from app.config import Settings, settings
from app.errors import LLMConfigurationError
from app.providers import OpenRouterProvider


@dataclass(frozen=True)
class LLMRequest:
    messages: list[dict[str, Any]]
    response_format: dict[str, Any] | None = None
    max_tokens: int = 1800
    temperature: float = 0.2


class LLMClient(Protocol):
    async def generate(self, request: LLMRequest) -> dict[str, Any]:
        ...


class NoKeyLLMClient:
    async def generate(self, request: LLMRequest) -> dict[str, Any]:
        raise LLMConfigurationError("Model provider is not configured for this server.")


def get_llm_client(active_settings: Settings = settings) -> LLMClient:
    if not active_settings.llm_configured:
        return NoKeyLLMClient()
    return OpenRouterProvider(active_settings)
