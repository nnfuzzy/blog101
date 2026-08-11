"""The error taxonomy: every wasp gets a species label."""

import json
from dataclasses import dataclass

import httpx


@dataclass(frozen=True)
class NetworkError:
    cause: str


@dataclass(frozen=True)
class ApiError:
    status: int


@dataclass(frozen=True)
class ParseError:
    detail: str


@dataclass(frozen=True)
class ShapeError:
    detail: str


ScrapeError = NetworkError | ApiError | ParseError | ShapeError


def classify(error: Exception) -> ScrapeError:
    match error:
        case httpx.HTTPStatusError():
            return ApiError(status=error.response.status_code)
        case httpx.HTTPError() | OSError():
            return NetworkError(cause=str(error))
        case json.JSONDecodeError():
            return ParseError(detail=str(error))
        case KeyError() | TypeError() | ValueError():
            return ShapeError(detail=repr(error))
        case _:
            return NetworkError(cause=repr(error))
