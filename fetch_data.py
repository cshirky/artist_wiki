#!/usr/bin/env python3
"""
Pulls artwork data (title, artist, date, medium, image) from the Studio
Museum in Harlem's public GraphQL API and writes it out as JSON.

Also resolves each artist name to a Wikipedia article (URL + lead
paragraph) via Wikipedia's public REST API — the core signal this project
uses to identify artists with no Wikipedia page, who become candidates for
a research docket in ARTIST_DATA/. This step re-queries Wikipedia for every
artist on every run (no caching) — with ~630 artists and a rate-limiting
delay between requests, expect it to take several minutes.

Usage:
    python3 fetch_data.py
"""

import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

from wiki_match import (
    WIKI_API_BASE,
    find_wikipedia_match,
    parse_birth_death,
    parse_birth_year,
    summary_page_url,
)

API_URL = "https://admin.studiomuseum.org/api"
PAGE_SIZE = 100
REQUEST_DELAY_SECONDS = 0.3
OUTPUT_ARTWORKS_JSON = Path(__file__).parent / "data" / "artworks.json"
OUTPUT_ARTIST_WIKI_JSON = Path(__file__).parent / "data" / "artists_wiki.json"
OUTPUT_ARTISTS_INDEX_JSON = Path(__file__).parent / "data" / "artists_index.json"

ARTWORK_FIELDS = """
    id
    slug
    title
    artworkNetxDate
    artworkNetxMedium
    artworkNetxDimensions
    artworkMedia {
        url
        width
        height
    }
    artworkType {
        title
    }
    artists: artworkArtist {
        ... on allArtists_allArtists_Entry {
            id
            slug
            title
            artistDates
        }
    }
"""


def graphql(query: str) -> dict:
    body = json.dumps({"query": query}).encode("utf-8")
    req = urllib.request.Request(
        API_URL,
        data=body,
        headers={
            "Content-Type": "application/json",
            "User-Agent": "studio-museum-wikipedia-research/1.0 (personal research project)",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.loads(resp.read())
    if "errors" in payload:
        raise RuntimeError(f"GraphQL errors: {payload['errors']}")
    return payload["data"]


def fetch_total_count() -> int:
    data = graphql('query { entryCount(type: "allArtworks") }')
    return data["entryCount"]


def fetch_page(limit: int, offset: int) -> list[dict]:
    query = f"""
    query {{
        entries(type: "allArtworks", limit: {limit}, offset: {offset}) {{
            ... on allArtworks_allArtworks_Entry {{
                {ARTWORK_FIELDS}
            }}
        }}
    }}
    """
    data = graphql(query)
    return data["entries"]


# ---------- Deduplication ----------
#
# The museum's own collection database contains true duplicate entries for
# some works — e.g. Bob Thompson's "The Gambol" exists as two separate
# records with the same artist/title/date, one apparently a later
# re-photograph/re-catalog of the same physical work (a fresh imgix
# filename, a Craft-CMS-style "-2" slug). Left in, these double-count that
# work in every downstream artist aggregate (work counts, genre counts).
# Applied to raw_entries before anything else in main() derives from them.


def dedupe_key_raw(entry: dict) -> tuple:
    artists = entry.get("artists") or []
    artist_names = tuple(a["title"] for a in artists if a.get("title"))
    title = entry.get("title") or "Untitled"
    date = entry.get("artworkNetxDate") or "Date unknown"
    return (artist_names, title, date)


def dedupe_score_raw(entry: dict) -> tuple:
    """Prefer whichever duplicate normalize() would actually keep data
    from: valid media + artists first (never discard the only usable copy
    in a group), then a recorded medium, then longer/more complete
    dimensions text, then — as a last-resort tiebreak, since some
    duplicate pairs are otherwise identical — the higher/most-recently-
    added id."""
    media = entry.get("artworkMedia") or []
    has_usable = bool(media and media[0].get("url") and (entry.get("artists") or []))
    medium = entry.get("artworkNetxMedium")
    dims = entry.get("artworkNetxDimensions")
    return (has_usable, bool(medium), bool(dims), len(dims or ""), int(entry["id"]))


def dedupe_entries(raw_entries: list[dict]) -> list[dict]:
    groups: dict[tuple, list[dict]] = {}
    order: list[tuple] = []
    for entry in raw_entries:
        key = dedupe_key_raw(entry)
        if key not in groups:
            order.append(key)
        groups.setdefault(key, []).append(entry)

    deduped = []
    removed = 0
    for key in order:
        group = groups[key]
        if len(group) == 1:
            deduped.append(group[0])
            continue
        removed += len(group) - 1
        deduped.append(max(group, key=dedupe_score_raw))

    print(f"Deduplicated {removed} repeated collection entries ({len(deduped)} unique works kept).")
    return deduped


def decade_from_date(date_text: str | None) -> str | None:
    if not date_text:
        return None
    match = re.search(r"\d{4}", date_text)
    if not match:
        return None
    year = int(match.group())
    return f"{(year // 10) * 10}s"


def normalize(entry: dict) -> dict | None:
    media = entry.get("artworkMedia") or []
    artists = entry.get("artists") or []
    if not media or not media[0].get("url") or not artists:
        return None

    date = entry.get("artworkNetxDate") or "Date unknown"
    types = [t["title"] for t in (entry.get("artworkType") or []) if t.get("title")]

    return {
        "id": entry["id"],
        "slug": entry["slug"],
        "title": entry.get("title") or "Untitled",
        "artist": ", ".join(a["title"] for a in artists if a.get("title")),
        "artistSlugs": [a["slug"] for a in artists if a.get("slug")],
        "artistDates": next((a.get("artistDates") for a in artists if a.get("artistDates")), None),
        "date": date,
        "decade": decade_from_date(date),
        "types": types,
        "medium": entry.get("artworkNetxMedium") or "Medium not recorded",
        "dimensions": entry.get("artworkNetxDimensions"),
        "image": media[0]["url"],
    }


# ---------- Wikipedia artist lookup ----------
#
# The matching logic lives in wiki_match.py; see its docstring for the
# tiered strategy. Artists with no confident match are exactly the ones
# this project cares about — they're the candidate pool for ARTIST_DATA/
# research dockets.


def collect_artist_names(raw_entries: list[dict]) -> set[str]:
    names: set[str] = set()
    for entry in raw_entries:
        for a in entry.get("artists") or []:
            if a.get("title"):
                names.add(a["title"])
    return names


def collect_artist_birth_years(raw_entries: list[dict]) -> dict[str, str]:
    birth_years: dict[str, str] = {}
    for entry in raw_entries:
        for a in entry.get("artists") or []:
            name = a.get("title")
            dates = a.get("artistDates")
            if name and dates and name not in birth_years:
                birth_years[name] = dates
    return birth_years


def collect_artist_records(raw_entries: list[dict]) -> dict[str, dict]:
    """One record per artist slug, aggregated across every artwork they're
    credited on: display name, raw date string, per-genre (artwork type)
    work counts, and total artwork count. Genre counts count occurrences,
    not distinct works — a work with two types (e.g. "Work on Paper" and
    "Print") adds one to each of that artist's genre counts."""
    records: dict[str, dict] = {}
    for entry in raw_entries:
        types = [t["title"] for t in (entry.get("artworkType") or []) if t.get("title")]
        for a in entry.get("artists") or []:
            slug = a.get("slug")
            name = a.get("title")
            if not slug or not name:
                continue
            rec = records.setdefault(
                slug,
                {"name": name, "slug": slug, "artistDates": None, "genres": {}, "artworkCount": 0},
            )
            if not rec["artistDates"] and a.get("artistDates"):
                rec["artistDates"] = a.get("artistDates")
            rec["artworkCount"] += 1
            for t in types:
                rec["genres"][t] = rec["genres"].get(t, 0) + 1
    return records


def build_artist_wiki_lookup(artist_names: set[str], birth_years: dict[str, str]) -> dict[str, dict]:
    lookup: dict[str, dict] = {}
    ordered = sorted(artist_names)
    total = len(ordered)
    matched = 0

    for i, name in enumerate(ordered, start=1):
        expected_year = parse_birth_year(birth_years.get(name))
        summary = find_wikipedia_match(name, expected_year)
        if summary:
            matched += 1
            lookup[name] = {"url": summary_page_url(summary), "extract": summary.get("extract") or None}
        else:
            search_url = f"{WIKI_API_BASE}/w/index.php?search=" + urllib.parse.quote(name)
            lookup[name] = {"url": search_url, "extract": None}
        if i % 25 == 0 or i == total:
            print(f"  wikipedia lookups: {i}/{total} ({matched} matched so far)")

    print(f"Matched {matched}/{total} artists to a Wikipedia article.")
    return lookup


def build_artists_index(artist_records: dict[str, dict], artist_wiki: dict[str, dict]) -> dict[str, dict]:
    """Combines the per-artist aggregates with the already-computed
    Wikipedia lookup (keyed by name) into one slug-keyed index — the main
    working dataset for identifying no-Wikipedia artists and scoping their
    research dockets."""
    index: dict[str, dict] = {}
    for slug, rec in artist_records.items():
        birth_year, death_year = parse_birth_death(rec["artistDates"])
        wiki = artist_wiki.get(rec["name"]) or {}
        index[slug] = {
            "name": rec["name"],
            "slug": slug,
            "birthYear": birth_year,
            "deathYear": death_year,
            "genres": rec["genres"],
            "artworkCount": rec["artworkCount"],
            "wikipediaUrl": wiki.get("url"),
            "wikipediaExtract": wiki.get("extract"),
        }
    return index


def write_json(path: Path, data, sort_keys: bool = False) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=sort_keys), encoding="utf-8")


def main() -> None:
    total = fetch_total_count()
    print(f"Studio Museum collection reports {total} artworks. Fetching...")

    raw_entries: list[dict] = []
    offset = 0
    while offset < total:
        page = fetch_page(PAGE_SIZE, offset)
        raw_entries.extend(page)
        offset += PAGE_SIZE
        print(f"  fetched {min(offset, total)}/{total}")
        time.sleep(REQUEST_DELAY_SECONDS)

    raw_entries = dedupe_entries(raw_entries)

    artworks = [a for a in (normalize(e) for e in raw_entries) if a is not None]
    skipped = len(raw_entries) - len(artworks)
    print(f"Kept {len(artworks)} artworks with usable image + artist data ({skipped} skipped).")

    write_json(OUTPUT_ARTWORKS_JSON, artworks)
    print(f"Wrote {OUTPUT_ARTWORKS_JSON}")

    artist_names = collect_artist_names(raw_entries)
    birth_years = collect_artist_birth_years(raw_entries)
    print(f"Looking up {len(artist_names)} unique artists on Wikipedia (this takes a few minutes)...")
    artist_wiki = build_artist_wiki_lookup(artist_names, birth_years)

    write_json(OUTPUT_ARTIST_WIKI_JSON, artist_wiki, sort_keys=True)
    print(f"Wrote {OUTPUT_ARTIST_WIKI_JSON}")

    artist_records = collect_artist_records(raw_entries)
    artists_index = build_artists_index(artist_records, artist_wiki)

    write_json(OUTPUT_ARTISTS_INDEX_JSON, artists_index, sort_keys=True)
    print(f"Wrote {OUTPUT_ARTISTS_INDEX_JSON}")
    print(f"{len(artists_index)} artist records built.")


if __name__ == "__main__":
    main()
