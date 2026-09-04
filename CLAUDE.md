# Studio Museum Artists — Wikipedia Research

A research project, not an app: identify Studio Museum in Harlem artists
who have no Wikipedia page, and build a background-research docket for
each one (own site, social media, bio, exhibition history, press,
Wikipedia mentions-without-an-article) — evidence a future Wikipedia
article could be built from.

## Current status — resume point (2026-09-03)

**`ARTIST_DATA/dockets.html` is now the canonical, hand/programmatically-
edited record.** The `ARTIST_IMAGE_NOWIKI.md`/`ARTIST_NOIMAGE_NOWIKI.md`
pools, `DOCKETS.md`, and the individual `dockets/*.md` files are no longer
updated — they're legacy inputs, slated for deletion once this migration
is done. `build_dockets_page.py` (the old .md → HTML generator) is
likewise obsolete; don't run it, it would overwrite the hand-edits below.

**Gallery/press research** (find real exhibition venues and press
mentions for each artist, write them into the "Shown at" / "Press"
sections of `dockets.html`) is **complete for all 287 artists** in the old
`DOCKETS.md` table, as of `research_batch_08.py` on 2026-09-03. Findings
through batch 6 are written up in `MENTIONS.md` (date conflicts flagged,
likely duplicate-name pairs, a probable Wikipedia match the automated
matcher missed, etc) — batches 7 and 8's findings are NOT yet folded into
that report; worth doing before treating MENTIONS.md as the complete
picture. Notable items from batches 7-8, not yet in MENTIONS.md:
- Possible missed Wikipedia matches (a Wikidata item exists but no linked
  article found): Patricia Satterwhite, Alfred J. Smith, Adolfo Nadal
  Walcot, Henderson Day "Bo" Walker.
- Namesake risks flagged and deliberately NOT used to fill in a docket
  (kept `unreviewed`, not promoted to `draft`): `fabian-williams` (vs. the
  well-known Atlanta muralist Fabian "Occasional Superstar" Williams) and
  `wendy-wilson` (multiple unrelated artists share the name, none tied to
  this docket's Print/Work-on-Paper record).
- `stephanie-weaver` and `allan-zion` were confirmed against a same-named
  but clearly different person (a Huntsville, AL animal-portrait painter;
  and the unrelated painter Ben-Zion, respectively) — noted in each
  docket so the distinction isn't re-litigated later.

Every batch script (`research_batch_01.py` through `_08.py`) ran the same
full-file verification snippet — checks quality-score arithmetic and that
the "Shown at"/"Press" `<summary>` counts match the `g`/`p` numbers in the
quality line — before being considered done; all 287 articles currently
pass it.

**Known bug, fixed once (2026-09-03):** `research_batch_07.py` (written
by an agent that got cut off by a rate limit before it could verify its
own work) passed `wiki_count=0` to every one of its 86 `apply_research`
calls regardless of what a docket's "Wikipedia mentions" section actually
already held — silently zeroing the `w` component of the quality score
for 35 already-researched articles, even though the mentions themselves
were untouched and still correct (a display bug, not data loss).
`christopher-wynter` had one further case where a stale `w` value was
carried forward unchanged. A follow-up pass recomputed `w` for all 81
articles touched by batches 7-8 directly from each docket's actual
"Wikipedia mentions" `<li><a>` count and patched the 36 that were wrong.
**If a future batch script reuses an existing docket's `wiki_count`
(rather than "None found" territory), read the true value from the
docket's current "Wikipedia mentions" section — don't assume the
existing quality line is correct, and never hardcode 0** as a default
unless the mentions section is genuinely empty.

That same recompute pass also found 12 further pre-existing mismatches
elsewhere in the file, unrelated to batches 7-8 (each off by exactly 1: a
"flag for human review / not counted" mention bullet had mistakenly been
included in `w`). **Fixed 2026-09-03** along with a round of viewer
cleanups requested directly against `dockets.html`:
`charles-abramson`, `charles-r-burwell`, `c-daniel-dawson`,
`t-j-dedeaux-norris`, `fred-holland`, `james-h-karales`, `lauren-kelley`,
`shaun-el-c-leonardo`, `kayode-ojo`, `lamar-peterson`, `murray-de-pillars`,
`larry-potter`.

**Viewer/data cleanups (2026-09-03), all applied directly to
`dockets.html` and to `docket_html_utils.py` so future batches stay
consistent:**
- Quality line now uses correct singular/plural ("1 gallery link" /
  "1 wikipedia mention", not "1 gallery links"). `replace_quality()` in
  `docket_html_utils.py` generates this correctly going forward.
- A `meta-row anchor` line that used to start "—; ..." (no dates known)
  now reads "Bio info missing on Studio site; ..." instead.
- The dates badge gets a `nodeath` class (styled yellow, `--nodeath` CSS
  var) when it's "b. YYYY" — birth known, no death date — so it's
  visually distinct from a full "YYYY–YYYY" range or an all-unknown "—".
- The has-images/no-images pool badge is gone (the meta-row anchor text
  already says whether the museum lists any artworks, so the badge was
  redundant).
- The unreviewed/draft/verified status badge is gone from the visible
  page, but **the status itself is preserved** as a `data-status`
  attribute on each `<article>` tag (not rendered) — `set_status_draft()`
  now flips that attribute instead of swapping a badge span. Any future
  code reading status should read `data-status`, not look for a badge.
- `pre-internet` → `pre-web` in the two dockets that used that phrasing
  (Own site / Social media sections for artists who died before the web
  existed): `charles-abramson`, `georges-liautaud`.

**Next phase (not started):** fill in Own Site, Social Media, and Bio for
every artist that lacks them — since only Shown at/Press/Searches/Notes
have been touched so far, that's nearly all 287. No `research_batch_09.py`
pattern exists yet for this phase; it'll need its own approach (these
fields are more open-ended than gallery/press citations).

Once both phases are done and reviewed, retire `ARTIST_IMAGE_NOWIKI.md`,
`ARTIST_NOIMAGE_NOWIKI.md`, `DOCKETS.md`, and `dockets/*.md`, and remove
this section along with the now-inapplicable parts of "Docket workflow"
and "Architecture" below.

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
  - `ARTIST_NOIMAGE_NOWIKI.md` — museum-listed artists with no artwork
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
   `ARTIST_NOIMAGE_NOWIKI.md`) because `wiki_match.py` found no confident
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
