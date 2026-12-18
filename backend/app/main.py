from __future__ import annotations

import json
import uuid

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import ValidationError

from app.config import settings
from app.errors import ErrorDetail, ErrorResponse, InvalidModelOutputError, LLMError
from app.llm import LLMClient, LLMRequest, get_llm_client
from app.schemas import Itinerary, TripRequest

app = FastAPI(title="RoamReady")

app.mount("/static", StaticFiles(directory="app/static"), name="static")


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    errors = exc.errors()
    messages = []
    for error in errors:
        loc = " -> ".join(str(x) for x in error.get("loc", []))
        msg = error.get("msg", "invalid value")
        messages.append(f"{loc}: {msg}")

    error_response = ErrorResponse(
        error=ErrorDetail(
            code="VALIDATION_ERROR",
            message="Invalid trip request data: " + "; ".join(messages),
        )
    )
    return JSONResponse(
        status_code=400,
        content=error_response.model_dump(),
    )



@app.get("/")
async def read_index() -> FileResponse:
    return FileResponse("app/static/index.html")


@app.get("/api/health")
async def health() -> dict[str, str | bool]:
    return {
        "status": "ok",
        "model": settings.model,
        "llm_configured": bool(settings.openrouter_api_key),
    }


@app.post("/api/itinerary")
async def create_itinerary(request: Request, trip: TripRequest) -> JSONResponse:
    _request_id = str(uuid.uuid4())

    try:
        client: LLMClient = get_llm_client()

        llm_request = LLMRequest(
            messages=[
                {"role": "system", "content": "You are a travel itinerary planner."},
                {
                    "role": "user",
                    "content": json.dumps(
                        {
                            "destination": trip.destination,
                            "start_date": trip.start_date.isoformat(),
                            "end_date": trip.end_date.isoformat(),
                            "interests": trip.interests,
                        }
                    ),
                },
            ],
            response_format={
                "type": "json_schema",
                "json_schema": {
                    "name": "itinerary",
                    "strict": True,
                    "schema": Itinerary.model_json_schema(),
                },
            },
        )

        llm_response = await client.generate(llm_request)

        content = llm_response.get("content")
        if not isinstance(content, str):
            raise InvalidModelOutputError("Model returned invalid content type.")

        try:
            data = json.loads(content)
        except json.JSONDecodeError as exc:
            raise InvalidModelOutputError("Model returned invalid JSON.") from exc

        try:
            itinerary = Itinerary.model_validate(data)
        except ValidationError:
            repair_request = LLMRequest(
                messages=[
                    {"role": "system", "content": "You are a travel itinerary planner."},
                    {
                        "role": "user",
                        "content": json.dumps(
                            {
                                "destination": trip.destination,
                                "start_date": trip.start_date.isoformat(),
                                "end_date": trip.end_date.isoformat(),
                                "interests": trip.interests,
                            }
                        ),
                    },
                    {
                        "role": "assistant",
                        "content": content,
                    },
                    {
                        "role": "user",
                        "content": (
                            "The previous response did not match the required schema. "
                            "Please correct it and return valid JSON matching the itinerary schema."
                        ),
                    },
                ],

                response_format={
                    "type": "json_schema",
                    "json_schema": {
                        "name": "itinerary",
                        "strict": True,
                        "schema": Itinerary.model_json_schema(),
                    },
                },
            )

            repair_response = await client.generate(repair_request)
            repair_content = repair_response.get("content")
            if not isinstance(repair_content, str):
                raise InvalidModelOutputError("Repair response returned invalid content type.")

            try:
                repair_data = json.loads(repair_content)
            except json.JSONDecodeError as exc:
                raise InvalidModelOutputError("Repair response returned invalid JSON.") from exc

            try:
                itinerary = Itinerary.model_validate(repair_data)
            except ValidationError:
                raise InvalidModelOutputError("Model output did not match schema after retry.")

        return JSONResponse(
            status_code=200,
            content=itinerary.model_dump(mode="json"),
        )

    except ValidationError:
        error_response = ErrorResponse(
            error=ErrorDetail(
                code="VALIDATION_ERROR",
                message="Invalid trip request data.",
            )
        )
        return JSONResponse(
            status_code=400,
            content=error_response.model_dump(),
        )

    except LLMError as exc:
        status_code = 503 if exc.code in ("PROVIDER_UNAVAILABLE", "RATE_LIMITED") else 500
        error_response = ErrorResponse(
            error=ErrorDetail(
                code=exc.code,
                message=exc.message,
            )
        )
        return JSONResponse(
            status_code=status_code,
            content=error_response.model_dump(),
        )

    except Exception:
        error_response = ErrorResponse(
            error=ErrorDetail(
                code="INTERNAL_ERROR",
                message="An unexpected error occurred.",
            )
        )
        return JSONResponse(
            status_code=500,
            content=error_response.model_dump(),
        )




