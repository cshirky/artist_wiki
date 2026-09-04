# Studio Museum Artists — Wikipedia Research

A research project, not an app: identify Studio Museum in Harlem artists
who have no Wikipedia page, and build a background-research docket for
each one (own site, social media, bio, exhibition history, press,
Wikipedia mentions-without-an-article) — evidence a future Wikipedia
article could be built from.

## Current status — resume point (2026-09-04)

**`ARTIST_DATA/dockets.html` is the canonical, hand/programmatically-
edited record.** The old `.md`-based pipeline it replaced — the
`ARTIST_IMAGE_NOWIKI.md`/`ARTIST_NOIMAGE_NOWIKI.md` pools, `DOCKETS.md`,
the individual `dockets/*.md` files, `build_dockets_page.py` (the old
.md → HTML generator), and `merge_nowiki_into_dockets.py` (the one-off
migration script that folded the pools into the dockets) — has been
deleted (2026-09-04) now that the migration is complete. Don't recreate
any of it; all research happens directly in `dockets.html` via
`docket_html_utils.py` helpers (`apply_research`, `apply_bio_research`,
etc.), invoked from one-off `research_batch_NN.py`/`bio_batch_NN.py`
scripts.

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

**Bio phase — COMPLETE (2026-09-04):** filled in Own Site, Social Media,
and Bio for every one of the 287 dockets. Used its own pattern,
`bio_batch_NN.py` (distinct from `research_batch_NN.py`), and its own
helper in `docket_html_utils.py`: `apply_bio_research(text, slug,
own_site=[...], social_media=[...], bio=[...], note=...)` — these three
sections carry no "(N)" count in their `<summary>` and aren't part of the
gallery/press docket quality score, so nothing here is auto-derived; pass
exactly the `li(...)` lists you want rendered.

Ran as eight batches: `bio_batch_01.py` (16, Raúl Acero–Kajahl Benes),
`bio_batch_02.py` (25 + 2 quick placeholders — "Unidentified Artist" and
"B.K." aren't real, searchable names — Paul Stephen Benjamin–Brett
Cook-Dizney), `bio_batch_03.py` (50, Hervé Cortinat–Fred Holland),
`bio_batch_04.py` (20, Jacqui Holmes–A.K. Jenkins — cut short by a
session WebSearch cap of 200 calls), `bio_batch_05.py` (20, Genesis
Jerez–D. Lammie-Hanson), `bio_batch_06.py` (44, Robert LaVigne–Chinedu
Felix Osuchukwu), `bio_batch_07.py` (50, Hayward Oubre–Yarrow Slaps),
and `bio_batch_08.py` (50, A.J. Smith–Yéanzi). All 287 articles verified
against the standard quality-score/count snippet after every batch.

**Outstanding flags left by this phase, not yet actioned — the next
concrete work here is resolving these, not more research:**

- *Probable missed Wikipedia matches* (candidates for
  `MANUAL_WIKI_MATCHES` in `wiki_match.py`, moving the docket to
  `ARTIST_ERRATA.md`): `aj-smith` (b. 1952 Jonestown MS — exact match to
  "A.J. Smith (artist)"), `william-keith` (1929–2004 — exact match to
  "Bill Keith (artist)"), `rozeal` (Iona Rozeal Brown — has her own
  article), `vincent-smith` (1929–2003 — exact match to "Vincent D.
  Smith"), `james-son-ford-thomas` (1926–1993 — same person as "James
  Thomas (blues musician)"), `john-dowell` (exact match to "John E.
  Dowell Jr."), `joseph-joe-s-lewis-iii` (probable match to "Joe Lewis
  (artist)"). `janet-e-taylor` is a softer case — Janet Taylor Pickett
  (b. 1948) matches the docket's dates but the name itself doesn't
  literally match, so it needs direct confirmation before treating as
  the same person.
- *Unresolved date/identity conflicts* (flagged in each docket's Notes,
  none picked): `sanou-oumar` (b. 1986 vs. sources' b. 1980),
  `essie-bendolph-pettway` (b. 1942 vs. Souls Grown Deep's b. 1956),
  `shaun-el-c-leonardo` (b. 1976 vs. every source's b. 1979),
  `albert-artwell` (d. 2014 vs. NGJ's own memorial notice's d. 2018),
  `antoine-obin` (d. 1990 vs. every source's d. 1992).
- *Namesake/duplicate risks, deliberately not merged*: `fabian-williams`
  (vs. the Atlanta muralist), `wendy-wilson` (multiple unrelated
  artists), `wesley-clark` (a different living artist keeps surfacing),
  `brett-cook`/`brett-cook-dizney` (probable duplicate pair),
  `justin-georges`/`justine-georges` (probable duplicate/misspelling
  pair).
- *Oddities worth a second look*: `george-mingo`'s only substantive
  source is a 1975 portrait *of* him by Lloyd Stevens in the museum's
  own collection — worth checking whether this docket conflates sitter
  and artist; `terrell-richard-avedon-studio`'s museum credit (a
  "Portrait of Elizabeth Catlett," gift of Lowery Stokes Sims, 2002) is
  still unresolved as a name vs. a garbled/misattributed credit.
- `feburary-james`'s docket carries the museum's own misspelling — her
  actual name is February James (already reflected in the docket, no
  action needed elsewhere).
- **Slug encoding gotcha:** most accented-name article `id`s in
  `dockets.html` are percent-encoded (`ra%C3%BAl-acero`, `y%C3%A9anzi`),
  but at least one isn't — `shaunté-gates` uses the raw Unicode character
  in its `id`. `get_article_span()` raises loudly if a slug guess is
  wrong (it doesn't silently no-op), so this is self-correcting, but
  don't assume percent-encoding — grep the actual `id="..."` in
  `dockets.html` for any name with a non-ASCII character before writing
  the `apply_bio_research()` call.
- **WebSearch budget note:** batch 4 hit a hard session cap of exactly
  200 WebSearch calls (not the usual gradual rate-limit warning) partway
  through — a session doing this work should expect to run out well
  before 100 artists if earlier batches in the same session already used
  some of that budget. Plan batch sizes accordingly, or expect to stop
  and resume mid-batch as this one did.
- This phase is large (~164 artists remaining) and will take many
  sessions, same as the gallery/press phase did across 8 batches.

The legacy pool/docket files named above have been deleted (2026-09-04);
"Architecture" and "Docket workflow" below now describe the current
`dockets.html`-based process. The outstanding-flags items above (missed
Wikipedia matches, date conflicts, namesake risks) are still open — that's
the next concrete work here, not this section itself.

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
  --dates "b. 1950"` for one-off checks. `--recheck FILE` re-runs the
  matcher over a markdown file's `"## N. Artist Name"`/`"- Dates:"` entries
  to spot artists who've since gained a Wikipedia page — it has no current
  input file since the old NOWIKI pools it was built for were retired; point
  it at a hand-crafted file in the same convention if needed. Hand-verified
  matches go in `MANUAL_WIKI_MATCHES` here.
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
- `ARTIST_DATA/` — the actual research output:
  - `dockets.html` — the canonical record: one `<article>` per no-Wikipedia
    artist (own site, social media, bio, shown-at venues, press, Wikipedia
    mentions, notes), covering all 287 artists that were once split across
    the old NOWIKI pools. Status (unreviewed/draft/verified) lives in each
    article's `data-status` attribute (not rendered); a 0–5 docket quality
    score is derived from the gallery/press/Wikipedia-mention counts. Edit
    it via the `docket_html_utils.py` helpers, not by hand-crafting HTML.
  - `ARTIST_NOIMAGE_WIKI.md` — no-image artists whose Wikipedia pages the
    matcher found; proposals pending review.
  - `ARTIST_ERRATA.md` — hand-resolved matches and museum-side
    duplicate/alternate entries.
  - `DUPLICATE_CANDIDATES.md` — museum-side multiple entries suspected of
    being the same artist under different spellings/names; draft pending
    confirmation.
- `docket_html_utils.py` — helpers for editing `dockets.html`
  programmatically: `apply_research(...)` (Shown at/Press/Wikipedia
  mentions, drives the quality score), `apply_bio_research(...)` (Own
  site/Social media/Bio, uncounted), `replace_quality()`,
  `set_status_draft()`, `get_article_span()`. Used from one-off
  `research_batch_NN.py`/`bio_batch_NN.py` scripts, each covering a slice
  of the 287 artists — see git history for what each batch covered.

## Docket workflow

1. An artist has an `<article>` in `dockets.html` because `wiki_match.py`
   found no confident Wikipedia match for them.
2. Research fills in each section (Own site, Social media, Bio, Shown at,
   Press, Wikipedia mentions, Notes) with linked, sourced evidence, via
   `docket_html_utils.py`'s `apply_research`/`apply_bio_research` helpers.
   `data-status` moves from `unreviewed` to `draft` once links are gathered
   (unverified), then `verified` after review. The docket quality score is
   recomputed automatically by `apply_research`/`replace_quality()` from
   the Shown-at/Press/Wikipedia-mention counts.
3. If research turns up a Wikipedia article the matcher missed (wrong
   title, disambiguation, a namesake-adjacent match), add it to
   `MANUAL_WIKI_MATCHES` in `wiki_match.py` and move the artist's entry to
   `ARTIST_ERRATA.md` (drop or flag the now-obsolete `dockets.html` entry).
4. If research reveals two entries are the same artist under different
   spellings, record it in `DUPLICATE_CANDIDATES.md` before consolidating.
