"""The vendored copy must behave exactly like the book's package."""

import sys
from pathlib import Path

import pytest
from returns.pipeline import is_successful

POST = Path(__file__).parent.parent / "posts" / "the-happy-path-is-a-lie"
sys.path.insert(0, str(POST))

from railway.errors import ParseError, ShapeError  # noqa: E402
from railway.pipeline import scrape  # noqa: E402

FIXTURES = POST / "fixtures"


def test_scrape_ranks_topics_by_likes():
    result = scrape(str(FIXTURES / "topics.json"), top_n=2)
    assert is_successful(result)
    assert [t["id"] for t in result.unwrap()] == [2, 1]


def test_scrape_keeps_only_whitelisted_fields():
    result = scrape(str(FIXTURES / "topics.json"), top_n=1)
    assert set(result.unwrap()[0]) == {
        "id", "title", "posts_count", "views", "like_count", "created_at",
    }


def test_truncated_json_becomes_a_parse_error():
    result = scrape(str(FIXTURES / "broken.json"))
    assert not is_successful(result)
    assert isinstance(result.failure(), ParseError)


def test_wrong_shape_becomes_a_shape_error():
    result = scrape(str(FIXTURES / "wrong-shape.json"))
    assert not is_successful(result)
    assert isinstance(result.failure(), ShapeError)


def test_no_real_person_data_in_fixtures():
    """Guards the public-repo constraint: no vendored Discourse user dump."""
    for path in FIXTURES.glob("*.json"):
        text = path.read_text()
        assert "avatar_template" not in text
        assert "username" not in text
