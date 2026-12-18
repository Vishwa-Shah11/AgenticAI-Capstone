from __future__ import annotations

from typing import Any

import httpx

from app.config import Settings
from app.errors import InvalidModelOutputError, ProviderUnavailableError, RateLimitedError


class OpenRouterProvider:
    def __init__(self, settings: Settings):
        self._settings = settings

    async def generate(self, request: Any) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "model": self._settings.model,
            "messages": request.messages,
            "max_tokens": request.max_tokens,
            "temperature": request.temperature,
        }
        if request.response_format is not None:
            payload["response_format"] = request.response_format

        headers = {
            "Authorization": f"Bearer {self._settings.openrouter_api_key}",
            "Content-Type": "application/json",
        }

        endpoint = f"{self._settings.openrouter_base_url.rstrip('/')}/chat/completions"

        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(endpoint, headers=headers, json=payload)
        except httpx.HTTPError as exc:
            raise ProviderUnavailableError("Model provider is unavailable.") from exc

        if response.status_code == 429:
            raise RateLimitedError("Model provider rate limit reached.")
        if response.status_code >= 500:
            raise ProviderUnavailableError("Model provider is unavailable.")
        if response.status_code >= 400:
            # Try to get error details from response
            try:
                error_data = response.json()
                error_msg = error_data.get("error", {}).get("message", "Unknown error")
            except Exception:
                error_msg = f"HTTP {response.status_code}"
            raise ProviderUnavailableError(f"Model provider request failed: {error_msg}")


        data = response.json()
        choices = data.get("choices")
        if not choices:
            raise InvalidModelOutputError("Model provider returned no choices.")

        message = choices[0].get("message")
        content = message.get("content") if isinstance(message, dict) else None
        if not isinstance(content, str):
            raise InvalidModelOutputError("Model provider returned invalid content.")

        return {
            "content": content,
            "model": data.get("model", self._settings.model),
        }
