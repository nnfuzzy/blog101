"""Parsing: from raw text to topics, one switch at a time."""

import json

from returns.result import Failure, Result, Success, safe

parse_json = safe(json.loads)


def extract_topics(data: dict) -> Result[list[dict], Exception]:
    try:
        topics = data["topic_list"]["topics"]
    except (KeyError, TypeError) as error:
        return Failure(error)
    if not topics:
        return Failure(ValueError("no topics - empty forum?"))
    return Success(topics)

