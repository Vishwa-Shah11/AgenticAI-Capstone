from pydantic import BaseModel


class ErrorDetail(BaseModel):
    code: str
    message: str


class ErrorResponse(BaseModel):
    error: ErrorDetail


class LLMError(Exception):
    code = "INTERNAL_ERROR"

    def __init__(self, message: str):
        super().__init__(message)
        self.message = message


class LLMConfigurationError(LLMError):
    code = "LLM_NOT_CONFIGURED"


class ProviderUnavailableError(LLMError):
    code = "PROVIDER_UNAVAILABLE"


class RateLimitedError(LLMError):
    code = "RATE_LIMITED"


class InvalidModelOutputError(LLMError):
    code = "INVALID_MODEL_OUTPUT"
