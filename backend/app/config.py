import os
from pathlib import Path

from pydantic import BaseModel, Field

_PROJECT_ROOT = Path(__file__).resolve().parents[2]
_DOTENV_PATH = _PROJECT_ROOT / ".env"


def _load_local_dotenv() -> None:
    if not _DOTENV_PATH.exists():
        return

    for line in _DOTENV_PATH.read_text(encoding="utf-8").splitlines():
        text = line.strip()
        if not text or text.startswith("#") or "=" not in text:
            continue

        key, value = text.split("=", 1)
        key = key.strip()
        if not key or key in os.environ:
            continue

        os.environ[key] = value.strip().strip('"').strip("'")


class Settings(BaseModel):
    openrouter_api_key: str = Field(default="", alias="OPENROUTER_API_KEY")
    model: str = Field(default="", alias="MODEL")
    openrouter_base_url: str = Field(
        default="https://openrouter.ai/api/v1",
        alias="OPENROUTER_BASE_URL",
    )
    max_requests_per_session: int = Field(default=3, alias="MAX_REQUESTS_PER_SESSION")

    @property
    def llm_configured(self) -> bool:
        return bool(self.openrouter_api_key.strip() and self.model.strip())

    @classmethod
    def from_environment(cls) -> "Settings":
        _load_local_dotenv()
        return cls(
            OPENROUTER_API_KEY=os.getenv("OPENROUTER_API_KEY", ""),
            MODEL=os.getenv("MODEL", ""),
            OPENROUTER_BASE_URL=os.getenv(
                "OPENROUTER_BASE_URL",
                "https://openrouter.ai/api/v1",
            ),
            MAX_REQUESTS_PER_SESSION=os.getenv("MAX_REQUESTS_PER_SESSION", "3"),
        )


settings = Settings.from_environment()
