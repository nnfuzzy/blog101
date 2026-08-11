"""The whole railway, end to end, with species-labeled wasps."""

from returns.result import Result

from railway.errors import ScrapeError, classify
from railway.fetch import read_source
from railway.parse import extract_topics, parse_json
from railway.transform import clean_topic, rank_topics


def scrape(source: str, top_n: int = 5) -> Result[list[dict], ScrapeError]:
    return (
        read_source(source)
        .bind(parse_json)
        .bind(extract_topics)
        .map(lambda ts: [clean_topic(t) for t in ts])
        .map(lambda ts: rank_topics(ts, n=top_n))
        .alt(classify)
    )
