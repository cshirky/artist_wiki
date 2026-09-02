# Studio Museum Artists — Wikipedia Research

A research project, not an app: identify Studio Museum in Harlem artists
who have no Wikipedia page, and build a background-research docket for
each one (own site, social media, bio, exhibition history, press,
Wikipedia mentions-without-an-article) — evidence a future Wikipedia
article could be built from.

## Relationship to museum_flashcards

This project was split off from `../museum_flashcards`, a flashcard/quiz
app for the same collection. That project owns the web interface (static
site, GitHub Pages deploy); this one owns the data-fetching and
Wikipedia-matching logic plus the actual research output. The two share no
code — `wiki_match.py` and the `fetch_data.py`/`dedupe_artworks.py`
pipeline here are trimmed copies with all web-output generation (JS/HTML
files, per-artist page templates) removed, writing only to `data/*.json`.
If the matching logic improves here, consider porting fixes back, and vice
versa — but there's no automated sync between the two.

## Local layout

These two projects are sibling directories on disk:

    studio_museum/
    ├── museum_flashcards/   — the flashcard/quiz web app (separate repo)
    └── artist_wiki/         — this project (separate repo)

They were one repo until 2026-09-02, when this project was split out.
`ARTIST_DATA/` was *copied*, not moved, at split time — museum_flashcards
still has its own copy. The two will drift independently from here; if a
docket or match gets updated in one, it isn't reflected in the other.

## Working across machines

This project may be used from multiple machines. Conversation history and
Claude's memory notes are local to whichever machine a session runs on —
neither transfers automatically. The only thing that carries between
machines is what's actually committed to this repo (via `git push`/`pull`),
including this file. So: durable, cross-session instructions belong here in
CLAUDE.md, not left to be re-explained per machine.

## Standing instructions

- Track every `.md` file the user asks to be created in this repo (git add
  it, include it in the next commit) unless they explicitly say not to.

## Architecture

- `fetch_data.py` — full pipeline: fetches the collection from the Studio
  Museum's GraphQL API, resolves each artist to a Wikipedia article (URL +
  lead paragraph) via Wikipedia's REST API, dedupes true duplicate
  collection entries, and writes `data/artworks.json`,
  `data/artists_wiki.json`, `data/artists_index.json`. The Wikipedia lookup
  step is slow (uncached, ~630 artists, rate-limited) — a full run takes
  several minutes. Only re-run this for a real data refresh.
- `wiki_match.py` — the Wikipedia artist matcher (tiered lookup, identity
  gates, `MANUAL_WIKI_MATCHES` hand-verified overrides), imported by
  `fetch_data.py` and usable standalone: `python3 wiki_match.py "Name"
  --dates "b. 1950"` for one-off checks, `--recheck
  ARTIST_DATA/ARTIST_IMAGE_NOWIKI.md` to spot artists who have since gained
  a Wikipedia page. Hand-verified matches go in `MANUAL_WIKI_MATCHES` here.
- `dedupe_artworks.py` — one-off retroactive dedup fix for the already-
  fetched `data/*.json`, without re-hitting the API or re-running the slow
  Wikipedia lookups. `fetch_data.py` already dedupes at fetch time going
  forward; this is only needed if a stale data file needs patching.
- `data/artworks.json`, `data/artists_wiki.json`, `data/artists_index.json`
  — generated data (pretty-printed JSON). Don't hand-edit; regenerate via
  `fetch_data.py` or `dedupe_artworks.py`. `artists_index.json` is the main
  working dataset: one record per artist (name, dates, genres, artwork
  count, Wikipedia match if any) — the source for who has no Wikipedia
  page and is a docket candidate.
- `ARTIST_DATA/` — the actual research output, organized into four pools by
  image and Wikipedia status:
  - `ARTIST_IMAGE_NOWIKI.md` — in-app (flashcards) artists with no
    confident Wikipedia match, with the manual review workflow documented
    in its intro.
  - `ARTISTS_NOIMAGE_NOWIKI.md` — museum-listed artists with no artwork
    entries/images and no Wikipedia match — the background-docket pool.
  - `ARTIST_NOIMAGE_WIKI.md` — no-image artists whose Wikipedia pages the
    matcher found; proposals pending review.
  - `ARTIST_ERRATA.md` — hand-resolved matches and museum-side
    duplicate/alternate entries.
  - `DUPLICATE_CANDIDATES.md` — museum-side multiple entries suspected of
    being the same artist under different spellings/names; draft pending
    confirmation.
  - `dockets/` + `DOCKETS.md` — one background-research docket per
    no-Wikipedia artist (own site, social, bio, venues, press, Wikipedia
    mentions). Status (unreviewed/draft/verified) and a 0–5 docket quality
    score live in each docket's header; see `DOCKETS.md` for the scoring
    rubric and the full index.

## Docket workflow

1. An artist lands in a docket pool (`ARTIST_IMAGE_NOWIKI.md` or
   `ARTISTS_NOIMAGE_NOWIKI.md`) because `wiki_match.py` found no confident
   Wikipedia match.
2. A docket is scaffolded in `dockets/<slug>.md` with the standard section
   headers (Own site, Social media, Bio, Shown at, Press, Wikipedia
   mentions, Notes) and `Status: unreviewed`.
3. Research fills in each section with linked, sourced evidence. `Status`
   moves to `draft` once links are gathered (unverified), then `verified`
   after review. The docket quality score is recomputed per the rubric in
   `DOCKETS.md`.
4. If research turns up a Wikipedia article the matcher missed (wrong
   title, disambiguation, a namesake-adjacent match), add it to
   `MANUAL_WIKI_MATCHES` in `wiki_match.py`, move the artist's entry to
   `ARTIST_ERRATA.md`, and drop the now-obsolete docket.
5. If research reveals two pool entries are the same artist under
   different spellings, record it in `DUPLICATE_CANDIDATES.md` before
   consolidating.
