# Top 10 Wikipedia-notability candidates (no article yet)

Generated 2026-12-02 from `ARTIST_DATA/dockets.html` (284 dockets). Ranking is a
judgment call informed by the docket contents, not a formula; the reasoning for
each artist is below so it can be argued with.

## How the ranking was done

For each docket I looked at four things, in roughly this order of weight:

1. **Shows, with bonus points** for solo shows, major commercial galleries
   (White Cube, David Zwirner, Pace, Jack Shainman, Marianne Boesky, Maureen
   Paley, Timothy Taylor...), and major institutional/biennial credits (Venice,
   Whitney Biennial, documenta, Guggenheim Fellowship, Public Art Fund...).
2. **Amount of independent writing online** (reviews, interviews, features in
   Artforum, Frieze, ARTnews, Hyperallergic, NYT, etc., rather than gallery pages).
3. **Existing Wikipedia mentions** in other articles (counted in each docket's
   "Wikipedia mentions" section), which show the person is already treated as a
   notable name by editors and give citable hooks.
4. Identity confidence (docket's dates confirmed against sources).

**Excluded:** artists whose dockets say they *already have* an article that the
automated matcher missed: Curtis "Talwst" Santiago (Curtis Santiago), Vincent
Smith (Vincent D. Smith), Rozeal (Iona Rozeal Brown), James "Son Ford" Thomas
(James Thomas (blues musician)), James H. Karales (James Karales), John Dowell
(John E. Dowell Jr.), A.J. Smith, William Keith (Bill Keith (artist)), Joe Lewis,
T.J. Dedeaux-Norris (Tameka Norris), Paul Farwell Keene (Paul F. Keene Jr.),
Njena Surae Jarvis, plus the unresolved Janet E. Taylor. Several of these would
otherwise have ranked at the very top, so they are worth actioning in
`MANUAL_WIKI_MATCHES` first.

"Living" below means the docket gives a birth year and no death date, and
nothing found in the research contradicts it. It is not independently verified.

## The ten

| # | Artist | Living? | Key credentials (from docket) | Wikipedia mentions |
|---|--------|---------|-------------------------------|--------------------|
| 1 | **Tunji Adeniyi-Jones** (b. 1992) | Yes | White Cube solos in London 2021, Paris 2022, Hong Kong 2023, Seoul 2025; solos at Nicelle Beauchene (2022) and Morán Morán (LA 2021, Mexico City 2023); Venice Biennale 2024 (Nigeria pavilion); Zeitz MOCAA, Dakar Biennale | 3 |
| 2 | **Michael Queenland** (b. 1970) | Yes | 2008 Whitney Biennial; Hammer Museum "Made in L.A. 2018"; ICA LA solo (2012); Rome Prize 2016-17; Berlin Prize fellow 2009; Maureen Paley, London | 5 |
| 3 | **Serge Alain Nitegeka** (b. 1983) | Yes | Venice Biennale 2015 (South African pavilion); Marianne Boesky Gallery, fifth solo show there (2025); Wits Art Museum solo "Black Subjects" | 5 |
| 4 | **Kayode Ojo** (b. 1990) | Yes | David Zwirner (52 Walker) solo "EDEN" 2023; Maureen Paley solo 2025; Sweetwater Berlin solo 2024; Nicola Vassell; MOCA artist page | 3 |
| 5 | **Paul Anthony Smith** (b. 1988) | Yes | Jack Shainman, Timothy Taylor and Nicola Vassell; Public Art Fund; Blaffer Art Museum; NYT profile and ARTnews feature (both already cited on Wikipedia) | 5 |
| 6 | **Kay Hassan** (b. 1956) | Yes | Jack Shainman (ARTnews 2014 feature); Venice Biennale 2013 (South African pavilion); Kunsthalle Bern; Johannesburg Art Gallery "Urbanation" (2008); Third Text essay on him (2001); co-editor of *Staffrider* | 5 |
| 7 | **Tony Lewis** (b. 1986) | Yes | 2014 Whitney Biennial; Pace Gallery; Massimo De Carlo, Milan; Olney Gleason first NY solo; ICA Philadelphia "Speech/Acts" (2017) | 2 |
| 8 | **Dawit L. Petros** (b. 1972) | Yes | 2025 Scotiabank Photography Award; Liverpool Biennial 2025; The Power Plant solo (2020); Remai Modern; Art Gallery of Ontario | 5 |
| 9 | **Georges Liautaud** (1899-1991) | No (d. 1991) | Founder of the Haitian cut-metal sculpture movement; *Magiciens de la terre* (Centre Pompidou, 1989); in MoMA and Milwaukee Art Museum collections (per Haitian Art Society); a museum in Croix-des-Bouquets is named for him | 5 |
| 10 | **Lamar Peterson** (b. 1974) | Yes | 2024 Guggenheim Fellow; Studio Museum in Harlem solo (2005); SITE Santa Fe; 2022 McKnight Fellow; Fredericks & Freiser | 3 |

## Notes on each

1. **Tunji Adeniyi-Jones.** The strongest docket in the whole file (quality 4/5, the
   only one). Represented by White Cube with a run of solo shows in four cities,
   plus reviews/interviews in Artforum (Critics' Pick, 2017), Hyperallergic,
   ArtAsiaPacific, Studio International and Art UK. Three existing articles
   already name him, including the Venice 2024 pavilion lists. This is the
   closest thing to a ready-to-write article. Two press links (Artforum,
   Hyperallergic) are cited from a university research guide and still need
   direct URLs.
2. **Michael Queenland.** Weakest online press on this list (docket found nothing
   beyond gallery and institutional pages) but the credentials are the kind
   Wikipedia's artist guideline looks for: Whitney Biennial, a solo at a major
   LA institution, Rome Prize. Already on "List of Whitney Biennial artists" and
   "Berlin Prize". Needs press/catalogue sources found.
3. **Serge Alain Nitegeka.** Venice pavilion plus a long gallery relationship.
   Press found is thin (ART AFRICA Magazine). Caveat: the docket's b. 1983 is
   "not independently corroborated in this pass".
4. **Kayode Ojo.** Young, but a Zwirner solo and Maureen Paley show are strong
   signals; Frieze piece found. Not in `artists_wiki.json` at all (that data file
   predates him), so the matcher has never searched for him; worth a manual
   check.
5. **Paul Anthony Smith.** Three major galleries and two good independent
   profiles (NYT, ARTnews) that Wikipedia editors have already cited in gallery
   articles. The docket has no direct press links in its Press section, so those
   two pieces should be moved there when drafting.
6. **Kay Hassan.** Long career (b. 1956), a Venice credit and a scholarly essay
   in *Third Text*. Press found online is thin (OkayAfrica), so sourcing would
   lean on print: *Third Text*, ARTnews 2014, exhibition catalogues.
7. **Tony Lewis.** Whitney Biennial 2014 and Pace make him a strong candidate, but
   the docket has no press section entries beyond gallery pages. Note: the
   "List of Whitney Biennial artists" entry for him **wikilinks to the wrong
   person (a Welsh cricketer)**, a fix that would also help any new article.
8. **Dawit L. Petros.** Strong and recent (2025 award, Liverpool Biennial). Two
   flags: the docket slug is `dawit-l-petros-2`, which suggests a duplicate
   museum entry to check against `DUPLICATE_CANDIDATES.md` (it isn't listed
   there yet); and the matcher keyed him as "Dawit L Petros" (no period), so
   check the match didn't miss him.
9. **Georges Liautaud.** Almost certainly notable on historical grounds, and the
   docket itself says an English article "likely should exist". Ranked below the
   living artists only because online writing is thin ("most literature is in
   exhibition catalogs and books"). Needs library research, not web search. The
   MoMA and Milwaukee holdings are from a secondary source and not yet
   confirmed against the museums' own pages.
10. **Lamar Peterson.** A Guggenheim Fellowship (already on the 2024 fellows
    list) and a Studio Museum solo meet common notability benchmarks. Docket has
    no press entries yet, so this is the one most in need of source-gathering.

## Next in line

- **William Majors** (1930-1982, deceased): member of Spiral with Romare Bearden;
  MoMA-published portfolio *Etchings from Ecclesiastes*; 1974 Guggenheim Fellow;
  5 Wikipedia mentions. Strong on notability, thin on online press.
- **Touhami Ennadre** (b. 1953, living): documenta 11, Tate Liverpool *Vital*
  (1995), Chevalier des Arts et des Lettres; may well have a French Wikipedia
  article worth checking before an English one.
- **Lauren Kelley** (b. 1975, living): Creative Capital 2015, New Museum, solo at
  The Kitchen, and former executive director of Sugar Hill Children's Museum.
- **Jeffrey Meris** (b. 1991, living): François Ghebaly, The Shed, 2025 Vilcek
  Prize.
- **Turiya Adkins** (b. 1998, living): Hannah Traore Gallery solo, Frieze Cork
  Street, two interviews; but only one Wikipedia mention (as Terry Adkins's
  daughter), so early.

## Caveats

- Dockets were built by web search with a per-batch search budget, and
  gallery/press lists typically stop around five items, so counts understate
  artists with long careers and are not comparable to a true tally of shows.
- "Wikipedia mentions" count how often other articles name the artist; some are
  weak (album credits, group-show lists) and I weighted them accordingly.
- Several press entries in the dockets are gallery pages rather than independent
  coverage, which doesn't count toward notability. Wikipedia needs independent,
  reliable sources, so every candidate here still needs that checked before
  drafting.
- I read the full dockets for about 30 artists and ranked the rest from parsed
  counts, so a strong artist with a sparse docket could have been missed.
