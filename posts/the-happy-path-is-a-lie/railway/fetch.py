"""HTTP + file reading that returns boxes instead of throwing wasps."""

from pathlib import Path

import httpx
from returns.result import Failure, Result, Success, safe


def safe_get(url: str, timeout: float = 10.0) -> Result[str, Exception]:
    try:
        response = httpx.get(url, timeout=timeout, follow_redirects=True)
        response.raise_for_status()
        return Success(response.text)
    except Exception as error:
        return Failure(error)


@safe
def _read_file(path: str) -> str:
    return Path(path).read_text()


def read_source(source: str) -> Result[str, Exception]:
    """URL or local path -> raw text. Fixture paths make everything offline-safe."""
    if source.startswith("http"):
        return safe_get(source)
    return _read_file(source)
