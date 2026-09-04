# Gallery/Press Research — Findings Report

Status as of this session: **205 of 287 artists researched** (positions 1–199 plus
191–199 and 201–206 in the alphabetical DOCKETS.md order; position 200, Derriann
Pharr, and everything from 207 onward — 82 artists — still needs research).
Progress stopped mid-batch because this session hit its WebSearch call budget
(200 calls), not because the work was finished.

- **157 artists** now have confirmed gallery/press content, moved to `draft` status.
- **~48 artists** were researched and turned up nothing confident — recorded as
  explicit "None found" text (not a placeholder), so it's clear they were checked.
- **88 artists** remain completely untouched.

All of this lives directly in `ARTIST_DATA/dockets.html` (the canonical record —
see `docket_html_utils.py` and `research_batch_01.py` through `research_batch_06.py`
for exactly what was added and sourced from where). This file is a summary of the
things worth a human's attention, pulled out of six batches of docket notes.

## Likely Wikipedia match the automated matcher missed

**Joseph ("Joe") S. Lewis III** (`joseph-joe-s-lewis-iii`) appears to already have
a Wikipedia article, under the shortened name **"Joe Lewis (artist)"**
(https://en.wikipedia.org/wiki/Joe_Lewis_(artist)). The bio matches exactly: b.
1953 NYC, co-founding director of Fashion Moda, dean of UC Irvine's Claire Trevor
School of the Arts, president of the Noah Purifoy Foundation. The matcher likely
missed it because the docket's full name doesn't match the article title. This is
the kind of case CLAUDE.md's docket workflow step 4 describes — worth adding to
`MANUAL_WIKI_MATCHES` in `wiki_match.py` and moving the entry to `ARTIST_ERRATA.md`
rather than continuing to treat it as a no-Wikipedia docket.

## Likely duplicate-name pairs (same person, two docket entries)

- **Brett Cook** / **Brett Cook-Dizney** — near-identical biography (tagger →
  piecer → muralist; the "Reflection & Action" show at YBCA appears in both).
  Cook-Dizney was confirmed as a Studio Museum in Harlem AIR (1997–98); Cook may
  be the same person under a later, shortened name.
- **Russell Hamilton** / **Russell M. Hamilton** — two different real people were
  tentatively split by medium (an MFA sculptor and Studio Museum AIR vs. a
  deceased Tamarind Institute master printmaker, matching the "M." docket's
  Work on Paper medium), but neither docket has enough dates to confirm the
  split is right. Worth a closer look.

Both pairs are cross-linked in their Notes sections in dockets.html.

## Birth/death-year conflicts flagged (not resolved)

In each case below, the docket's date (from the museum) disagrees with an
otherwise strongly-matching independent source. Recorded as a Note rather than
silently corrected:

| Artist | Docket date | Other source | Everything else matches on |
|---|---|---|---|
| Albert Artwell | 1942–2014 | 1942–2018 (Nat'l Gallery of Jamaica obituary) | Jamaican intuitive painter, Catadupa-born |
| Robert St. Brice | 1898–1973 | 1893–1973 (Haitian Art Society) | Pétion-Ville Vodou priest turned painter |
| Derrick Alexis Coard | b. 1961 | b. 1981 (multiple galleries) | bearded-Black-men portraiture, schizoaffective disorder |
| Buraimoh Gbadamosi | 1925–2014 | "born 1936" (Nat'l Gallery of Art Nigeria) | Osun-Osogbo shrine artist; museum holds his exact piece |
| Robert LaVigne | 1929–2014 | 1928–2014 (multiple bios) | Beat Generation portraitist |
| Manuel Hughes | b. 1940 | "born 1938" (a few bios) | matches on everything else |
| Antoine Obin | 1929–1990 | 1929–1992 (Haitian Art Society, Nader Gallery) | Cap-Haïtien painter, son of Philomé Obin |

## Near-matches recorded in Notes only (not confirmed, no Shown-at/Press added)

These turned up a plausible candidate but with a real reason for doubt (wrong
birth year, no cross-checkable detail, or a name too generic to isolate):
Raúl Acero, BK Adams, John Bankston, Lotte Andersen, Sheila Batiste, Mel Ettrick
(possible nickname match to "Michelle Ettrick"), William Joseph, Michael S.
Kendall, Martin W. Kane, William Keith (confirmed as a *different* person from
the famous 19th-century landscape painter, but no exhibition record found),
Reginald Jackson, Oliver Johnson, Francisco Mora (two candidates, unclear which).

## Genuinely unresearchable

- **Unidentified Artist** — literal museum-record placeholder, not a real name.
- **B.K.** — recorded only as initials; no full name to search on.
- **James Payne** — three different real "James Payne" artists exist; none
  confirmed against this docket's (dateless) listing.

## What's left

Positions 200 and 207–287 of DOCKETS.md (82 artists, alphabetically from
Derriann Pharr / Simonette Quamina onward through the end of the S's, T's, U's,
V's, W's, and Y's) have not been researched yet. Re-run
`research_batch_07.py` (not yet written) to continue, following the same
pattern as `research_batch_06.py`.

## Next phase (not started)

Per your request, the next step is adding Own Site, Social Media, and Bio
content for artists that don't have them — which, at this point, is nearly
every one of the 287 dockets, since this project's research so far has only
touched Shown at, Press, Searches, and Notes. That phase hasn't begun.
