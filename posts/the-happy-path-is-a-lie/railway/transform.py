"""Pure transforms - the assembly line that rides inside .map()."""

from funcy import group_by, lmap, project, rcompose

KEEP = ("id", "title", "posts_count", "views", "like_count", "created_at")
_DEFAULTS = {"posts_count": 0, "views": 0, "like_count": 0}


def clean_topic(topic: dict) -> dict:
    return {**_DEFAULTS, **project(topic, KEEP)}


def rank_topics(topics: list[dict], n: int = 5) -> list[dict]:
    return sorted(topics, key=lambda t: -t.get("like_count", 0))[:n]


def by_month(topics: list[dict]) -> dict[str, list[dict]]:
    return dict(group_by(lambda t: t.get("created_at", "")[:7], topics))


pipeline = rcompose(lambda ts: lmap(clean_topic, ts), rank_topics)
