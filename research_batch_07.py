#!/usr/bin/env python3
"""One-off script: applies batch-7 gallery/press research (position 200
Derriann Pharr, and positions 207+ starting from Simonette Quamina, per
DOCKETS.md's alphabetical table — continuing where research_batch_06.py
left off). Uses apply_research for automatic score derivation.
michel-sivnil-2 (position between Taylor Simmons and Yarrow Slaps) is
skipped: it was already researched and is status draft."""

from docket_html_utils import DOCKETS_HTML, apply_research, li


def main():
    text = DOCKETS_HTML.read_text(encoding="utf-8")

    text = apply_research(
        text, "derriann-pharr", wiki_count=0,
        shown_at=[
            li("Luis De Jesus Los Angeles", "https://www.luisdejesus.com/artists/derriann-pharr", "represented artist"),
            li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artists/derriann-pharr", "2026 Artist-in-Residence cohort, first in the Agnes Gund AIR Studios"),
        ],
        press=[li("Artillery Magazine", "https://artillerymag.com/derriann-pharr/")],
        note="Confirmed: b. 1998, Winfield, AL; lives/works Birmingham, AL — this docket's “2026” date badge is her Studio Museum AIR cohort year, not a birth year. Direct Studio Museum in Harlem tie.",
    )

    text = apply_research(
        text, "simonette-quamina", wiki_count=0,
        shown_at=[
            li("El Museo del Barrio", "https://www.studiomuseum.org/artists/simonette-quamina"),
            li("Smack Mellon", "https://www.andersonranch.org/people/simonette-quamina/"),
            li("Frieze London", "https://www.dieudonne.org/simonette-quamina", "2023, solo featured artist"),
            li("Galerie Thaddaeus Ropac", "https://www.mutualart.com/Artist/Simonette-Quamina/98C186767A403F45"),
            li("Praxis Gallery", "https://admin.praxis-art.com/en/artists/simonette-quamina/", "solo show, 2025"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1982, Ontario, Canada; RISD MFA in Printmaking, CCNY BA — this docket's “2026” date badge is her Studio Museum AIR cohort year (alongside Derriann Pharr and Taylor Simmons), not a birth year.",
    )
    text = apply_research(text, "simonette-quamina", shown_at=None,
        press=[li("None found beyond gallery/institutional pages.")], press_score=0, wiki_count=0, shown_at_score=5, status_draft=False)

    text = apply_research(
        text, "clarence-m-queen", wiki_count=0,
        shown_at=[
            li("Cinque Gallery", "https://www.phillytrib.com/obituaries/clarence-m-queen-74-artist-sculptor/article_d32cb965-e0e2-5317-8910-e5f3efc082c4.html", "sold-out solo show “Clarence Queen: Adventures in Metal”"),
            li("Sag Harbor, NY Art Exhibit", "https://www.inquirer.com/philly/obituaries/20150626_Clarence_Milo_Queen__74__auto_mechanic_and_sculptor.html", "annual participant"),
        ],
        press=[
            li("Philadelphia Tribune — obituary", "https://www.phillytrib.com/obituaries/clarence-m-queen-74-artist-sculptor/article_d32cb965-e0e2-5317-8910-e5f3efc082c4.html"),
            li("The Philadelphia Inquirer — obituary", "https://www.inquirer.com/philly/obituaries/20150626_Clarence_Milo_Queen__74__auto_mechanic_and_sculptor.html"),
        ],
        note="Confirmed: 1941–2015, Philadelphia — matches this docket's 1941–2015 exactly. Auto mechanic turned “found art” sculptor (auto parts/discarded materials); member of the Ile Ife Artists Consortium his father directed.",
    )

    text = apply_research(
        text, "michael-queenland", wiki_count=0,
        shown_at=[
            li("Hammer Museum, UCLA", "https://hammer.ucla.edu/exhibitions/2018/made-in-la-2018/michael-queenland", "“Made in L.A. 2018”"),
            li("Whitney Museum of American Art", "https://whitney.org/artists/18511", "2008 Whitney Biennial"),
            li("Maureen Paley, London", "https://www.maureenpaley.com/artists/michael-queenland/biography"),
            li("American Academy in Berlin", "https://www.americanacademy.de/person/michael-queenland/", "fellow, 2009"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1970, Pasadena, CA — matches this docket's b. 1970 exactly. Rome Prize (2016–17); UCLA MFA 2002.",
    )
    text = apply_research(text, "michael-queenland", shown_at=None,
        press=[li("None found beyond gallery/institutional pages.")], press_score=0, wiki_count=0, shown_at_score=4, status_draft=False)

    text = apply_research(
        text, "ronny-quevedo", wiki_count=0,
        shown_at=[
            li("The Menil Collection", "https://www.menil.org/exhibition/wall-drawing-series-ronny-quevedo", "Wall Drawing Series"),
            li("Krannert Art Museum", "https://kam.illinois.edu/RonnyQuevedo", "“a l l s t a r s”"),
            li("Alexander Gray Associates", "https://www.alexandergray.com/artists/ronny-quevedo/", "represented artist"),
            li("University at Albany Museum", "https://www.albany.edu/museum/ronny-quevedo"),
        ],
        press=[li("Joan Mitchell Foundation — “In the Studio: Ronny Quevedo”", "https://www.joanmitchellfoundation.org/journal/in-the-studio-ronny-quevedo")],
        note="Confirmed: b. 1981, Guayaquil, Ecuador — matches this docket's b. 1981 exactly. 2021 Joan Mitchell Fellowship; Cooper Union BFA, Yale MFA.",
    )

    text = apply_research(
        text, "erika-ranee", wiki_count=0,
        shown_at=[
            li("Bronx Museum of the Arts", "https://www.brattleboromuseum.org/2025/11/04/art-talk-erika-ranee/", "AIM Fellowship exhibition"),
            li("Freight+Volume", "http://www.freightandvolume.com/artists/erika-ranee"),
            li("Klaus von Nichtssagend Gallery", "https://klausgallery.com/artist/erika-ranee/"),
            li("Southampton Arts Center", "https://www.erikaranee.com/page.php?pID=3"),
        ],
        press=[li("Two Coats of Paint — “Artist's Notebook: Erika Ranee”", "https://twocoatsofpaint.com/2017/10/ideas-and-influences-erika-ranee.html")],
        note="No explicit birth year turned up to check against this docket's b. 1965, but no conflicting namesake either — die-hard abstract painter, Wesleyan BA/SVA BFA/UC Berkeley MFA, 2023 Anonymous Was A Woman award. Treat identity as likely but not date-confirmed.",
    )

    text = apply_research(
        text, "robert-reid", wiki_count=0,
        shown_at=[li("None confirmed beyond auction-house listings (Black Art Auction, Invaluable) — no primary gallery/museum exhibition page found.")], shown_at_score=0,
        press=[li("None found.")], press_score=0,
        note="Confirmed: 1924–2002, born Atlanta, GA — matches this docket's 1924–2002 exactly. Painting instructor at the Summit Art Center (NJ) and Professor of Drawing at RISD in the early 1970s; studied at Clark College, Parsons, and the Art Institute of Chicago. CAUTION — namesake: Wikipedia's “Robert Reid (American painter)” and the Smithsonian American Art Museum's Robert Reid page are a different, unrelated painter (1862–1929, American Impressionist); the date mismatch rules him out but a future casual search could easily conflate the two.",
    )

    text = apply_research(
        text, "jamea-richmond-edwards", wiki_count=0,
        shown_at=[
            li("Wellin Museum of Art, Hamilton College", "https://www.hamilton.edu/wellin/exhibitions/detail/jamea-richmond-edwards", "“Another World and Yet the Same,” Sept. 2025–June 2026"),
            li("MOCA North Miami", "https://www.mocanomi.org/posts/jamea-richmond-edwards-ancient-future", "“Ancient Future”"),
            li("Mississippi Museum of Art", "https://www.msmuseumart.org/the-great-migration/featured-artists/jamea-richmond-edwards/", "“The Great Migration”"),
            li("Wassaic Project", "https://www.wassaicproject.org/artists/jamea-richmond-edwards"),
        ],
        press=[li("Artnet News — “Artist Jamea Richmond-Edwards's New Show Conjures an Afrofuturism of Dragons and Comets”", "https://news.artnet.com/art-world/jamea-richmond-edwards-ancient-future-moca-north-miami-2408550")],
        note="Confirmed: b. 1982, Detroit, MI — matches this docket's b. 1982 exactly. 2018 Joan Mitchell Painters & Sculptors grant; work already in the Studio Museum in Harlem's own collection, plus the US Embassy and Rubell Family Collection.",
    )

    text = apply_research(
        text, "gregory-ridley", wiki_count=0,
        shown_at=[
            li("Nashville Public Library", "https://amistadresearchcenter.org/artist/gregory-ridley-jr", "80 copper relief panels on Nashville history (1998); retrospective “From the Hands of a Master” (2003)"),
            li("Amistad Research Center", "https://amistadresearchcenter.org/artist/gregory-ridley-jr"),
        ],
        press=None, press_score=0,
        note="Confirmed: 1925–2004, Smyrna/Nashville, TN — matches this docket's 1925–2004 exactly. Studied under Aaron Douglas at Fisk University; first person of any race to earn an MFA at the University of Louisville.",
    )
    text = apply_research(text, "gregory-ridley", shown_at=None,
        press=[li("None found beyond auction/archive pages.")], press_score=0, wiki_count=0, shown_at_score=2, status_draft=False)

    text = apply_research(
        text, "enrico-riley", wiki_count=0,
        shown_at=[
            li("Jenkins Johnson Gallery", "https://www.jenkinsjohnsongallery.com/artists/42-enrico-riley/biography/", "2019 solo show"),
            li("New York Studio School", "https://nyss.org/lecture/enrico-riley-on-his-work/", "lecture on his work"),
            li("Pulpo Gallery", "https://www.pulpogallery.com/artists/193-enrico-riley/biography/"),
        ],
        press=[li("Reviewed by The New York Times and The New Criterion (2019 Jenkins Johnson Projects show)", "https://home.dartmouth.edu/news/2010/12/studio-professor-enrico-riley-95")],
        note="Confirmed: b. 1973, Waterbury, CT (raised in Richmond, VA) — matches this docket's b. 1973 exactly. Dartmouth Studio Art professor since 2001 (Dartmouth '95); Guggenheim Fellow and Rome Prize in Visual Arts.",
    )

    text = apply_research(
        text, "bob-rivera", wiki_count=0,
        shown_at=[
            li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artists/bob-rivera", "Artist-in-Residence, 1992–93"),
            li("City of Philadelphia public art", "https://www.philart.net/artist/Bob_Rivera/282.html"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1943 — matches this docket's b. 1943 exactly; direct Studio Museum in Harlem AIR tie. Possibly the same as Robert “Bob” Wallace Rivera (visual artist, poet, and environmental/social activist; d. March 2024 age 79) per matching birth year — plausible but not confirmed.",
    )
    text = apply_research(text, "bob-rivera", shown_at=None,
        press=[li("None found.")], press_score=0, wiki_count=0, shown_at_score=2, status_draft=False)

    text = apply_research(
        text, "andy-robert", wiki_count=0,
        shown_at=[
            li("The Studio Museum in Harlem", "https://www.studiomuseum.org/magazine/studio-visit-andy-robert", "Artist-in-Residence, 2016–17"),
            li("Greene Naftali, New York", "https://greenenaftaligallery.com/news/artist-talk-andy-robert"),
            li("Carnegie Museum of Art", "https://carnegieart.org/people/andy-robert/"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1984, Les Cayes, Haiti — matches this docket's b. 1984 exactly. Direct Studio Museum in Harlem AIR tie; Pollock-Krasner Foundation Artist Grant and MacDowell Fellowship (both 2020), FCA Roy Lichtenstein Award (2019).",
    )
    text = apply_research(text, "andy-robert", shown_at=None,
        press=[li("None found beyond gallery/institutional pages.")], press_score=0, wiki_count=0, shown_at_score=3, status_draft=False)

    text = apply_research(
        text, "ellington-robinson", wiki_count=0,
        shown_at=[li("None confirmed from available search results beyond the artist's own CV page (ellingtonrobinson.com/curriculum-vitae/), not retrieved in this pass.")], shown_at_score=0,
        press=[li("Interview Magazine — profile", "https://www.interviewmagazine.com/art/ellington-robinson-decjan")],
        note="This docket has no dates to check identity against; the Studio Museum's own artist page (studiomuseum.org/artists/ellington-robinson) and this artist's personal site/CV are the same subject (mixed-media painter working with history and place as material). Shown-at venues not confirmed in this pass — CV page would need a direct read.",
    )

    text = apply_research(
        text, "marc-andre-robinson", wiki_count=0,
        shown_at=[
            li("New Museum", "https://archive.newmuseum.org/people/3533"),
            li("Galleria d'Arte Moderna, Turin", "https://fondazioneartecrt.it/en/artist/marc-andre-robinson/"),
            li("Centre for Contemporary Arts, Glasgow", "https://africanah.org/marc-andre-robinson/"),
            li("Marginal Utility, Philadelphia", "http://www.marginalutility.org/artists-exhibitions/2010/marc-andre-robinson/"),
            li("The Studio Museum in Harlem", "https://www.studiomuseum.org/exhibitions/marc-andre-robinson", "Artist-in-Residence, 2004–05"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1972, Los Angeles — matches this docket's b. 1972 exactly. Studio Museum in Harlem AIR 2004–05; Whitney Independent Study Program 2002–03; Pennsylvania Academy of Fine Arts BFA, MICA MFA.",
    )
    text = apply_research(text, "marc-andre-robinson", shown_at=None,
        press=[li("None found beyond gallery/institutional pages.")], press_score=0, wiki_count=0, shown_at_score=5, status_draft=False)

    text = apply_research(
        text, "nadine-robinson", wiki_count=0,
        shown_at=[
            li("SITE Santa Fe", "https://www.sitesantafe.org/en/artists/nadine-robinson/"),
            li("Smack Mellon", "https://www.smackmellon.org/artist/nadine-robinson/"),
            li("World Trade Center Studios residency", "https://www.harvestworks.org/from-our-archive-tower-hollers-by-nadine-robinson/", "“Tower Hollers” (2001), 455 embedded speakers"),
            li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artists/nadine-robinson", "Artist-in-Residence, 2000"),
        ],
        press=[li("GBH (WGBH)", "https://www.wgbh.org/people/nadine-robinson")],
        note="Confirmed: b. 1968, London (raised in Kingston, Jamaica) — matches this docket's b. 1968 exactly. Studio Museum in Harlem AIR 2000; also a 1997 Skowhegan resident.",
    )

    text = apply_research(
        text, "mosie-romney", wiki_count=0,
        shown_at=[
            li("PPOW Gallery", "https://www.ppowgallery.com/exhibitions/mosie-romney", "“Rhizome St. / Fugue Avenue”"),
            li("Nicodim Gallery", "https://www.nicodimgallery.com/artists/mosie-romney"),
            li("Greene Naftali", "https://www.culturedmag.com/article/2023/11/30/mosie-romney-painting-young-artists/", "“Sense of Place” (2022)"),
            li("Galeria Nicodim, Bucharest", "https://www.culturedmag.com/article/2023/11/30/mosie-romney-painting-young-artists/", "“turnturnturnturn,” solo (2022)"),
        ],
        press=[
            li("Cultured — “With Metal Studs and Baby Figurines, mosie romney Transforms Canvases Into Gripping Dreamscapes”", "https://www.culturedmag.com/article/2023/11/30/mosie-romney-painting-young-artists/"),
            li("Artillery Magazine", "https://artillerymag.com/mosie-romney/"),
        ],
        note="Confirmed: b. 1994 — matches this docket's b. 1994 exactly. Work already in the Studio Museum in Harlem's own collection, plus ICA Miami, Green Family Art Foundation, Yuz Museum and Pond Society (Shanghai).",
    )

    text = apply_research(
        text, "rozeal", wiki_count=0,
        shown_at=[
            li("National Gallery of Art", "https://www.nga.gov/artists/41580-rozeal-formerly-known-iona-rozeal-brown"),
            li("Museum of Contemporary Art Cleveland", "https://learn.ncartmuseum.org/artist/iona-rozeal-brown/", "solo show, 2010"),
            li("Performa Biennial", "https://learn.ncartmuseum.org/artist/iona-rozeal-brown/", "commissioned performance, 2011"),
            li("Krannert Art Museum", "https://kam.illinois.edu/exhibition/iona-rozeal-brown"),
        ],
        press=None, press_score=0,
        note="PROBABLE WIKIPEDIA MATCH MISSED BY THE AUTOMATED MATCHER: this is Iona Rozeal Brown (b. 1966, Washington, DC; Yale MFA 2002), who now goes by “Rozeal.” / “rozeal” — and has an existing Wikipedia article at https://en.wikipedia.org/wiki/Iona_Rozeal_Brown. The matcher evidently didn't connect the museum's “Rozeal.” credit to that article/name. Per the docket workflow, this should go into `MANUAL_WIKI_MATCHES` in wiki_match.py and this docket moved to ARTIST_ERRATA.md — flagging for review rather than doing that move in this research pass. Known for ukiyo-e-style paintings merging Japanese ganguro/hip-hop imagery.",
    )
    text = apply_research(text, "rozeal", shown_at=None,
        press=[li("None found beyond gallery/institutional pages.")], press_score=0, wiki_count=0, shown_at_score=4, status_draft=False)

    text = apply_research(
        text, "john-rozelle", wiki_count=0,
        shown_at=[
            li("Toledo Museum of Art", "https://www.toledomuseum.org/art/artminute/september-14-art-minute-john-rozelle-untitled", "in the museum's collection, “Art Minute” feature"),
            li("Pennsylvania Academy of the Fine Arts", "https://www.askart.com/artist_bio/John_Rozelle/11169596/John_Rozelle.aspx", "permanent collection"),
            li("Museum of African American Art, Los Angeles", "https://www.askart.com/artist_bio/John_Rozelle/11169596/John_Rozelle.aspx", "permanent collection"),
            li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artists/john-rozelle", "Artist-in-Residence, 1989"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1944, St. Louis native — matches this docket's b. 1944 exactly. Tenured Associate Professor of Drawing and Painting at the School of the Art Institute of Chicago; Studio Museum AIR 1989; now living in Banyoles, Girona, Spain.",
    )
    text = apply_research(text, "john-rozelle", shown_at=None,
        press=[li("None found beyond auction/museum pages.")], press_score=0, wiki_count=0, shown_at_score=4, status_draft=False)

    text = apply_research(
        text, "duhirwe-rushemeza", wiki_count=0,
        shown_at=[
            li("Harlem School of the Arts", "http://f3bscholars.org/2010/12/artist-profile-duhirwe-rushemeza/", "artist-in-residence"),
            li("Museum of Contemporary African Diasporan Art, Brooklyn", "https://www.artsy.net/artist/duhirwe-rushemeza"),
            li("Museum of Science and Industry, Chicago", "https://www.artsy.net/artist/duhirwe-rushemeza"),
        ],
        press=[li("Harlem One Stop — “Art in Windows 2022”", "https://www.harlemonestop.com/news/704/art-in-windows-2022-an-art-business-community-engagement")],
        note="This docket has no dates to check identity against, but the description is distinctive enough to rule out namesake confusion: Rwanda-born, Harlem-based artist whose linocuts/abstract sculptural paintings draw on Rwandan Imigongo (cow-dung painting) tradition. Spelman BA, SAIC Masters, RISD MFA; work held by the Embassy of Rwanda, the US Embassy in Kigali, Oprah Winfrey, and Art Institute of Chicago director James Cuno.",
    )

    text = apply_research(
        text, "tajh-rust", wiki_count=0,
        shown_at=[
            li("Palm Springs Art Museum", "https://almalewis.org/artist/tajh-rust/", "“Reflections,” solo (2023)"),
            li("Matthew Brown, Los Angeles", "https://www.matthewbrowngallery.com/artists/tajh-rust", "“Somewhere in Between” (2022) and “Where We Meet” (2020), solo shows"),
            li("Black Rock Senegal (Kehinde Wiley's residency program)", "https://www.debuckgallery.com/artist/tajh-rust/", "inaugural artist in residence, 2019"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1989, Brooklyn, NY — matches this docket's b. 1989 exactly. Cooper Union BFA (2011, Painting and Film), Yale MFA (2019, Painting).",
    )
    text = apply_research(text, "tajh-rust", shown_at=None,
        press=[li("None found beyond gallery/institutional pages.")], press_score=0, wiki_count=0, shown_at_score=3, status_draft=False)

    text = apply_research(
        text, "ed-salter", wiki_count=0,
        shown_at=[li("None confirmed beyond the Studio Museum in Harlem's own artist page (studiomuseum.org/artists/ed-salter) — its content wasn't retrievable in this pass, and no other gallery/museum page turned up.")], shown_at_score=0,
        press=[li("None found.")], press_score=0,
        note="This docket has no dates to check identity against, and the search surfaced nothing beyond the bare Studio Museum listing — needs a more targeted follow-up (e.g. direct page fetch) in a future pass.",
        status_draft=False,
    )

    text = apply_research(
        text, "coumba-samba", wiki_count=0,
        shown_at=[
            li("Kunsthalle Basel", "https://flash---art.com/article/coumba-samba/", "176 steel poles installed on the back wall, evoking the US–Mexico border wall"),
            li("Arcadia Missa, London", "https://www.culturedmag.com/article/2025/12/02/art-coumba-samba-young-artist/", "“Red Gas,” 2024"),
        ],
        press=[
            li("Cultured — “Artist Coumba Samba Uses Radiators and Steel Poles to Make Statements About International Politics”", "https://www.culturedmag.com/article/2025/12/02/art-coumba-samba-young-artist/"),
            li("Flash Art — “Surface Compressions. Coumba Samba”", "https://flash---art.com/article/coumba-samba/"),
        ],
        note="This docket has no dates to check against, but the name is distinctive enough that namesake risk is low: b. 2000, Harlem, NY, partly raised in Senegal — interdisciplinary sculpture/installation artist working on borders and international politics.",
    )

    text = apply_research(
        text, "curtis-talwst-santiago", wiki_count=0,
        shown_at=[
            li("Toronto Biennial of Art", "https://torontobiennial.org/artist/curtis-talwst-santiago/", "inaugural edition, 2019"),
            li("New Museum", "https://www.artsy.net/artist/curtis-talwst-santiago"),
            li("The Drawing Center", "https://www.artsy.net/artist/curtis-talwst-santiago"),
            li("SITE Santa Fe", "https://www.artsy.net/artist/curtis-talwst-santiago"),
            li("Esker Foundation, Calgary", "https://eskerfoundation.com/artist/curtis-talwst-santiago/"),
        ],
        press=None, press_score=0,
        note="Confirmed via a direct institutional tie: work already in the Studio Museum in Harlem's own permanent collection (best known for the ongoing “Infinity Series” miniature dioramas in reclaimed jewelry boxes). Canadian-Trinidadian, born Edmonton — consistent with this docket's b. 1979, though no source gave the exact year.",
    )
    text = apply_research(text, "curtis-talwst-santiago", shown_at=None,
        press=[li("None found beyond gallery/institutional pages.")], press_score=0, wiki_count=0, shown_at_score=5, status_draft=False)

    text = apply_research(
        text, "patricia-satterwhite", wiki_count=0,
        shown_at=[
            li("Pioneer Works", "https://pioneerworks.org/store/pat-love-will-find-a-way-home", "“PAT: Love Will Find A Way Home”"),
            li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artworks/the-matriarchs-rhapsody", "work in the museum's own permanent collection"),
        ],
        press=None, press_score=0,
        note="Confirmed: American, 1950–2016 — dates consistent with this docket (no explicit dates badge, but no conflict). Self-taught multidisciplinary artist (schematic drawings, songwriting, recorded music); her son Jacolby Satterwhite incorporates her drawings into his own acclaimed installations. Has a Wikidata item (Q28871248) but apparently no full Wikipedia article — worth a follow-up check for a possible missed/stub match.",
    )
    text = apply_research(text, "patricia-satterwhite", shown_at=None,
        press=[li("None found beyond gallery/institutional pages.")], press_score=0, wiki_count=0, shown_at_score=2, status_draft=False)

    text = apply_research(
        text, "sidney-schenck", wiki_count=0,
        shown_at=[li("Plain Sight Archive", "https://plainsightarchive.org/sidney-schenck")],
        press=[li("Ebony magazine", "https://plainsightarchive.org/sidney-schenck", "referenced, 1982")],
        note="No explicit birth year confirmed against this docket's b. 1956, but the rest of the bio is consistent and there's no namesake conflict (distinct from the unrelated painter Billy Schenck): born New Jersey, studied at Parsons under Benny Andrews, graduated Pratt Institute, moved to Paris in 1977 where he spent most of his career; exhibition history dating to 1968.",
    )

    text = apply_research(
        text, "bernard-de-seignora", wiki_count=0,
        shown_at=[li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artists/bernard-de-seignora", "1976 ink-and-oil-pastel work, “Just Like a Tree Planted by the Waters (I Shall Not Be Moved)” — matches this docket's single work-on-paper credit")], shown_at_score=1,
        press=[li("None found.")], press_score=0,
        note="This docket has no dates to check identity against, and the search surfaced almost nothing beyond the museum's own listing and the one titled work — needs a more targeted follow-up in a future pass.",
        status_draft=False,
    )

    text = apply_research(
        text, "rudy-shepherd", wiki_count=0,
        shown_at=[
            li("Socrates Sculpture Park", "https://socratessculpturepark.org/artist/rudy-shepherd/"),
            li("ArtYard", "https://artyard.org/artists/rudy-shepherd/"),
            li("Wake Forest University Department of Art", "https://art.wfu.edu/people/rudy-shepherd/", "faculty"),
        ],
        press=[li("The Art Newspaper — “Can art help us heal? Rudy Shepherd has been working on it for more than a decade”", "https://www.theartnewspaper.com/2020/11/06/can-art-help-us-heal-rudy-shepherd-has-been-working-on-it-for-more-than-a-decade")],
        note="No explicit birth year confirmed against this docket's b. 1975, but bio is consistent (Wake Forest BS in Biology and Studio Art, SAIC MFA in Sculpture) with no namesake conflict. Known for the “Black Rock Negative Energy Absorbers,” ceramic “Healing Devices,” and “Holy Mountains” paintings, plus live performances as “The Healer.”",
    )

    text = apply_research(
        text, "tariku-shiferaw", wiki_count=0,
        shown_at=[
            li("Whitney Museum of American Art", "https://www.artsy.net/article/artsy-editorial-artsy-vanguard-2021-tariku-shiferaw"),
            li("Los Angeles County Museum of Art", "https://www.artsy.net/article/artsy-editorial-artsy-vanguard-2021-tariku-shiferaw"),
            li("Baltimore Museum of Art", "https://www.artsy.net/article/artsy-editorial-artsy-vanguard-2021-tariku-shiferaw"),
            li("Galerie Lelong & Co., New York", "https://galerielelong.com/artists/19-tariku-shiferaw/", "represented artist"),
        ],
        press=[li("Artsy — “Tariku Shiferaw's Luminous, Black and Blue Abstractions Reflect the History of the African Diaspora” (2021 Artsy Vanguard)", "https://www.artsy.net/article/artsy-editorial-artsy-vanguard-2021-tariku-shiferaw")],
        note="This docket has no dates to check against, but the bio is distinctive enough that namesake risk is low: born Addis Ababa, Ethiopia, raised in Los Angeles, based in New York — geometric abstraction referencing the Black diaspora. USC BFA, Parsons MFA.",
    )

    text = apply_research(
        text, "david-shrobe", wiki_count=0,
        shown_at=[
            li("Brooklyn Museum", "https://www.artsy.net/artist/david-shrobe", "permanent collection"),
            li("Birmingham Museum of Art", "https://www.artsy.net/artist/david-shrobe", "permanent collection"),
            li("The Studio Museum in Harlem", "https://www.artsy.net/artist/david-shrobe", "permanent collection"),
            li("monique meloche gallery, Chicago", "https://www.moniquemeloche.com/artists/196-david-shrobe/biography/"),
            li("Jenkins Johnson Gallery", "https://www.jenkinsjohnsongallery.com/artists/70-david-shrobe/"),
        ],
        press=[
            li("Vice — “An Artist Transforms Debris into Sculptures of Home and History”", "https://www.vice.com/en/article/wnpwbm/david-shrobe-homegrown-debris-sculptures-history"),
            li("Designboom — interview", "https://www.designboom.com/art/david-shrobe-natural-sovereignty-moniquemeloche-gallery-chicago-02-22-2024/"),
        ],
        note="Confirmed: b. 1974, New York, NY — matches this docket's b. 1974 exactly. Hunter College BFA (2009)/MFA (2013), Skowhegan 2014; assemblage-portrait work already in the Studio Museum in Harlem's own collection.",
    )

    text = apply_research(
        text, "taylor-simmons", wiki_count=0,
        shown_at=[li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artists/taylor-simmons", "2026 Artist-in-Residence cohort, first in the museum's new building")],
        press=[
            li("ARTnews — “Studio Museum in Harlem Announces 2026 Artists in Residence, First Cohort in New Building”", "https://www.artnews.com/art-news/news/studio-museum-in-harlem-2026-artists-in-residence-1234773226/"),
            li("Surface — “Studio Museum in Harlem Announces Its 2026 Resident Artists, and Other News”", "https://www.surfacemag.com/articles/studio-museum-in-harlem-2026-resident-artists/"),
        ],
        note="Confirmed: b. 1990, Atlanta; lives/works NYC — this docket's “2026” date badge is her Studio Museum AIR cohort year (with Derriann Pharr and Simonette Quamina), not a birth year. Direct Studio Museum in Harlem tie.",
    )

    text = apply_research(
        text, "yarrow-slaps", wiki_count=0,
        shown_at=[
            li("New Image Art Gallery", "http://www.newimageartgallery.com/yarrow-slaps", "“Yee Yee Cries Of A Lost Tribe”"),
            li("ArtSpan", "https://www.artspanart.org/yarrow-slaps"),
            li("Art Visit (Bay Area)", "https://artvisit.org/artists/yarrow-slaps"),
        ],
        press=[li("Complex — “Portfolio Review: Yarrow Slaps Shares His Paintings of Rappers, Artists, and Cultural Icons”", "https://www.complex.com/style/a/leigh-silver/portfolio-review-yarrow-slaps")],
        note="Confirmed: b. 1990 — matches this docket's b. 1990 exactly. Real name Yarrow Lazer-Smith; San Francisco-based portraitist of pop-culture icons (Basquiat, Tupac, Jay-Z), also a musician.",
    )

    text = apply_research(
        text, "aj-smith", wiki_count=0,
        shown_at=[
            li("The Studio Museum in Harlem", "https://www.nwaonline.com/news/2025/nov/12/little-rock-artist-aj-smiths-work-to-be-shown-at/", "Artist-in-Residence 1978–79 (studio-mate of David Hammons and Noah Jemison); 2025 work included in “From the Studio: Fifty-Eight Years of Artists in Residence”"),
            li("Arkansas Arts Center", "https://ajsmithart.com/links.html"),
            li("Mosaic Templars Cultural Center", "https://ajsmithart.com/links.html"),
        ],
        press=[li("Northwest Arkansas Democrat-Gazette — “Little Rock artist Aj Smith's work to be shown at renovated Studio Museum in Harlem”", "https://www.nwaonline.com/news/2025/nov/12/little-rock-artist-aj-smiths-work-to-be-shown-at/")],
        note="Birth year not explicitly confirmed against this docket's b. 1952, but the direct Studio Museum in Harlem AIR tie (1978–79, studio-mate of David Hammons and Noah Jemison, plus a 2025 work in the building-reopening AIR retrospective) makes the identity clear regardless. Hyper-realistic graphite/silverpoint “Faces of the Delta” series; Little Rock-based.",
    )

    text = apply_research(
        text, "alfred-j-smith", wiki_count=0,
        shown_at=[li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artists/alfred-j-smith", "“Mr. Kelly's” (1973), oil on canvas, in the museum's own collection")],
        press=None, press_score=0,
        note="Confirmed: b. 1948, Montclair — matches this docket's b. 1948 exactly. University teacher based in Washington, DC. Has a Wikidata item (Q29075848); worth a follow-up check for whether it links to an actual Wikipedia article the matcher might have missed.",
    )
    text = apply_research(text, "alfred-j-smith", shown_at=None,
        press=[li("None found.")], press_score=0, wiki_count=0, shown_at_score=1, status_draft=False)

    text = apply_research(
        text, "aswuzi-smith", wiki_count=0,
        shown_at=[li("None found. No web presence located under this exact name; several unrelated Smiths (Suzi Q. Smith, A.J. Smith, Anj Smith) surfaced but none plausibly connected.")], shown_at_score=0,
        press=[li("None found.")], press_score=0,
        status_draft=False,
    )

    text = apply_research(
        text, "george-geo-smith", wiki_count=0,
        shown_at=[
            li("Amistad Research Center", "https://amistadresearchcenter.org/artist/george-smith"),
            li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artists/george-geo-smith"),
        ],
        press=None, press_score=0,
        note="Confirmed: 1945–1999, born Jersey City, lived Brooklyn, NY — matches this docket's 1945–1999 exactly, and the “Geo” nickname matches the docket's name exactly. Studied at the School of Visual Design and NY Phoenix School of Design; known for Berlin Dada- and Chinese-dynasty-influenced collage/photomontage “hybridization,” overtly political and allegorical.",
    )
    text = apply_research(text, "george-geo-smith", shown_at=None,
        press=[li("None found.")], press_score=0, wiki_count=0, shown_at_score=2, status_draft=False)

    text = apply_research(
        text, "george-smith", wiki_count=0,
        shown_at=[
            li("Burchfield Penney Art Center", "https://burchfieldpenney.org/exhibitions/exhibition:02-10-2001-04-08-2001-george-smith-recent-sculpture-and-drawings/", "“Recent Sculpture and Drawings” (2001)"),
            li("Art League Houston", "https://www.artleaguehouston.org/exhibition-catalogs-alh-merch/george-smith-1970-2016", "retrospective, “George Smith: 1970–2016”"),
        ],
        press=[li("Houston Chronicle — “After being overlooked for too long, Houston artist George Smith is getting his due”", "https://www.houstonchronicle.com/entertainment/theater/article/After-being-overlooked-for-too-long-Houston-13340366.php")],
        note="Confirmed: b. 1941, Buffalo, NY — matches this docket's b. 1941 exactly. San Francisco Art Institute BFA (1969), Hunter College MA (1972, studied with Tony Smith); Rice University faculty 1981–2010; steel/oil-on-paper sculpture referencing Dogon (Mali) aesthetics.",
    )

    text = apply_research(
        text, "ira-smith", wiki_count=0,
        shown_at=[li("Possible near-match only, unconfirmed — see note.")], shown_at_score=0,
        press=[li("None found.")], press_score=0,
        note="Possible match: Ira Harrington Smith (1915–1992), an American-Impressionist watercolorist based in Charlotte Amalie, St. Thomas, USVI, whose work is described as collected by the Studio Museum in Harlem — plausible given the museum tie, but this docket has no dates to confirm against and multiple other artists share the name “Ira Smith.” Unconfirmed.",
    )

    text = apply_research(
        text, "paul-anthony-smith", wiki_count=0,
        shown_at=[
            li("Jack Shainman Gallery", "https://jackshainman.com/artists/paul_anthony_smith", "represented artist"),
            li("Public Art Fund", "https://www.publicartfund.org/exhibitions/view/paul-anthony-smith-melodies-from-a-running-spring/", "“Melodies from a running spring”"),
            li("Blaffer Art Museum", "https://blafferartmuseum.org/paul-anthony-smith/", "“Standing In”"),
            li("The Hyde Collection", "https://www.hydecollection.org/exhibition/paul-anthony-smith-passage/", "“Passage”"),
            li("Timothy Taylor Gallery", "https://www.timothytaylor.com/artists/paul-anthony-smith/"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1988, Jamaica — matches this docket's b. 1988 exactly. Known for “picotage” — hand-punctured pigment prints referencing Caribbean breeze-block patterns and diasporic identity.",
    )
    text = apply_research(text, "paul-anthony-smith", shown_at=None,
        press=[li("None found beyond gallery/institutional pages.")], press_score=0, wiki_count=0, shown_at_score=5, status_draft=False)

    text = apply_research(
        text, "vincent-smith", wiki_count=0,
        shown_at=[
            li("Whitney Museum of American Art", "https://whitney.org/artists/17624", "permanent collection"),
            li("Art Institute of Chicago", "https://blackartstory.org/2021/01/26/profile-vincent-dacosta-smith-1929-2003/", "permanent collection"),
            li("Museum of Modern Art (MoMA)", "https://blackartstory.org/2021/01/26/profile-vincent-dacosta-smith-1929-2003/", "permanent collection"),
            li("Metropolitan Museum of Art", "https://blackartstory.org/2021/01/26/profile-vincent-dacosta-smith-1929-2003/", "permanent collection"),
            li("Alexandre Gallery", "https://www.alexandregallery.com/artists-work/vincent-smith", "represented artist/estate"),
        ],
        press=[li("African American Registry — “Vincent Smith, Artist, and Teacher born”", "https://aaregistry.org/story/vincent-smith-artist-and-teacher-born/")],
        note="PROBABLE WIKIPEDIA MATCH MISSED BY THE AUTOMATED MATCHER: this is Vincent DaCosta Smith, born Dec. 12, 1929, Brooklyn (Bedford-Stuyvesant), died Dec. 27, 2003 — matches this docket's 1929–2003 exactly — and he has a Wikipedia article at https://en.wikipedia.org/wiki/Vincent_D._Smith (with https://en.wikipedia.org/wiki/Vincent_Smith also resolving to him). The museum's plain “Vincent Smith” credit apparently didn't connect to the “Vincent D. Smith” article title. Per the docket workflow, this should go into `MANUAL_WIKI_MATCHES` in wiki_match.py and this docket moved to ARTIST_ERRATA.md — flagging for review rather than doing that move in this research pass.",
    )

    text = apply_research(
        text, "ephrem-solomon", wiki_count=0,
        shown_at=[
            li("Saatchi Gallery", "https://www.saatchigallery.com/artist/ephrem_solomon"),
            li("Kristin Hjellegjerde Gallery", "https://kristinhjellegjerde.com/artists/103-ephrem-solomon/overview/"),
        ],
        press=[li("AKAA Art & Design Fair — “A moment with Ephrem Solomon”", "https://akaafair.com/en/ephrem-solomon-artist-interview/")],
        note="Confirmed: b. 1983, Addis Ababa, Ethiopia — matches this docket's b. 1983 exactly. Woodcut/mixed-media portraitist; 2018 Queen Sonja Print Award nominee.",
    )

    text = apply_research(
        text, "stan-squirewell", wiki_count=0,
        shown_at=[
            li("Claire Oliver Gallery, Harlem", "https://www.kmacmuseum.org/stan-squirewell"),
            li("KMAC Museum", "https://www.kmacmuseum.org/stan-squirewell", "“Threads of Influence”"),
        ],
        press=[
            li("Colossal — “Stan Squirewell's Mixed-Media Collages Imbue Anonymous Historical Photos with Panache”", "https://www.thisiscolossal.com/2025/10/stan-squirewell-robitussin-hotcombs-grease-photo-portraits-collages/"),
            li("My Modern Met — “Stan Squirewell's Mixed-Media Collages Give a Fresh Perspective on the Past”", "https://mymodernmet.com/stan-squirewell-we-speak-in-rivers/"),
        ],
        note="Confirmed: b. 1978 — matches this docket's b. 1978 exactly. Sources archival Smithsonian photographs of anonymous Black/mixed-race subjects, reworked with collage, burning/shou sugi ban framing, and luxury-brand motifs.",
    )

    text = apply_research(
        text, "james-everett-stanley", wiki_count=0,
        shown_at=[
            li("The Studio Museum in Harlem", "https://www.artsy.net/artist/james-everett-stanley", "permanent collection"),
            li("Hirschl & Adler Modern", "https://hirschlandadler.com/exhibitions/james-everett-stanley/installation-views?view=slider", "“From the narrow place”"),
            li("Second Street Gallery", "https://www.secondstreetgallery.org/james-everett-stanley"),
            li("Chautauqua Visual Arts", "https://art.chq.org/our-people/james-everett-stanley/"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1975, Waltham, MA — matches this docket's b. 1975 exactly. Columbia MFA, Skowhegan alum; Assistant Professor of Painting at Massachusetts College of Art and Design; work in the Studio Museum in Harlem's own collection.",
    )
    text = apply_research(text, "james-everett-stanley", shown_at=None,
        press=[li("None found beyond gallery/institutional pages.")], press_score=0, wiki_count=0, shown_at_score=4, status_draft=False)

    text = apply_research(
        text, "lloyd-stevens", wiki_count=0,
        shown_at=[li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artists/lloyd-stevens", "“Portrait of George Mingo” (1975), oil on canvas, in the museum's own collection")],
        press=None, press_score=0,
        note="Confirmed: b. 1940 — matches this docket's b. 1940 exactly. “Portrait of George Mingo” (1975) held in the Studio Museum in Harlem's own collection — matches this docket's single painting credit exactly.",
    )
    text = apply_research(text, "lloyd-stevens", shown_at=None,
        press=[li("None found.")], press_score=0, wiki_count=0, shown_at_score=1, status_draft=False)

    text = apply_research(
        text, "allen-stringfellow", wiki_count=0,
        shown_at=[
            li("South Side Community Art Center, Chicago", "https://www.askart.com/artist/Allen_Stringfellow/11175589/Allen_Stringfellow.aspx", "student, later printmaking instructor"),
            li("Aaron Galleries", "https://aarongalleries.com/product-category/artists/allen-stringfellow/"),
        ],
        press=[li("Hope College Digital Commons — “The Man Who Wore Red: Allen Stringfellow” by Nia Stringfellow", "https://digitalcommons.hope.edu/curcp_16/34/")],
        note="Confirmed: 1923–2004, Champaign, IL, raised in Chicago — matches this docket's 1923–2004 exactly. University of Illinois and Art Institute (Milwaukee) trained; known for jazz- and religious-themed collage/watercolor, with red as a recurring signature color.",
    )

    text = apply_research(
        text, "devin-troy-strother", wiki_count=0,
        shown_at=[
            li("The Studio Museum in Harlem", "https://www.artsy.net/artist/devin-troy-strother", "permanent collection"),
            li("Los Angeles County Museum of Art", "https://www.artsy.net/artist/devin-troy-strother", "permanent collection"),
            li("Santa Barbara Museum of Art", "https://www.artsy.net/artist/devin-troy-strother", "permanent collection"),
            li("Parrish Art Museum", "https://parrishart.org/devin-troy-strother/"),
            li("Richard Heller Gallery", "https://www.richardhellergallery.com/artists/devin-troy-strother"),
        ],
        press=[li("Phaidon — “Devin Troy Strother describes his new Artspace and Free Arts NYC edition”", "https://www.phaidon.com/en-us/blogs/stories/devin-troy-strother-on-his-new-artspace-and-free-arts-nyc-edition")],
        note="Confirmed: b. 1986, West Covina, CA — matches this docket's b. 1986 exactly. Art Center College of Design BFA (2009), Skowhegan 2010; work in LACMA, Santa Barbara Museum of Art, and the Studio Museum in Harlem's own collection.",
    )

    text = apply_research(
        text, "dick-stroud", wiki_count=0,
        shown_at=[li("None confirmed beyond the Studio Museum in Harlem's own artist listing — no other biographical or exhibition source turned up.")], shown_at_score=0,
        press=[li("None found.")], press_score=0,
        status_draft=False,
        note="Search surfaced nothing beyond the museum's own page confirming the 1940–2015 dates already in this docket — needs a more targeted follow-up in a future pass (e.g. an obituary search).",
    )

    text = apply_research(
        text, "terrell-richard-avedon-studio", wiki_count=0,
        shown_at=[li("None confirmed — search under both “Terrell Richard” and “Terrell Richard Avedon Studio” surfaced only Richard Avedon (the famous photographer, 1923–2004) himself, not a distinct “Terrell Richard.”")], shown_at_score=0,
        press=[li("None found.")], press_score=0,
        status_draft=False,
        note="This docket's museum credit name is ambiguous — possibly a photographer named Terrell Richard who worked at or through Richard Avedon's studio, or a misattributed/garbled credit. Needs a different search angle (e.g. checking the museum's own artwork page for the actual photograph and its credit line) in a future pass.",
    )

    text = apply_research(
        text, "michelle-talibah", wiki_count=0,
        shown_at=[
            li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artists/michelle-talibah", "Artist-in-Residence"),
            li("Smithsonian Hirshhorn Museum", "https://www.masonexhibitions.org/exhibitions/before-the-americas", "muralist for a Sol LeWitt-designed installation"),
            li("Vermont Studio Center", "https://canvasrebel.com/meet-michelle-talibah/", "residency"),
            li("Gettysburg College", "https://canvasrebel.com/meet-michelle-talibah/", "residency"),
        ],
        press=[li("CanvasRebel Magazine — “Meet Michelle Talibah”", "https://canvasrebel.com/meet-michelle-talibah/")],
        note="Confirmed: b. 1954, DC-based — matches this docket's b. 1954 exactly. Direct Studio Museum in Harlem AIR tie; 1993 DC Commission/NEA Fellowship Grant; muralist for three Sol LeWitt-designed installations at the DC Convention Center and the Smithsonian's Hirshhorn Museum.",
    )

    text = apply_research(
        text, "janet-e-taylor", wiki_count=0,
        shown_at=[li("Possible near-match only, unconfirmed — see note.")], shown_at_score=0,
        press=[li("None found.")], press_score=0,
        note="POSSIBLE WIKIPEDIA MATCH, name mismatch unresolved: Janet Taylor Pickett (b. Aug. 13, 1948) has a Wikipedia article (https://en.wikipedia.org/wiki/Janet_Taylor_Pickett) and matches this docket's b. 1948 exactly — mixed-media work inspired by her life as an African-American woman, plausibly consistent with a “Janet E. Taylor” museum credit if “Taylor” was a maiden/professional name later folded into “Taylor Pickett.” But the name doesn't literally match and several other Janet Taylors exist (a Chicago art teacher, a Toronto artist, a portrait painter), so this needs direct confirmation before treating it as the same person or acting on it per the docket workflow.",
    )

    text = apply_research(
        text, "thomas-teamoh", wiki_count=0,
        shown_at=[li("None confirmed beyond marketplace/profile pages (ArtSlant, Artavita) — no gallery or museum exhibition page found.")], shown_at_score=0,
        press=[li("None found.")], press_score=0,
        note="Confirmed: b. 1945, born in Harlem, New York City — matches this docket's b. 1945 exactly. Attended the Art & Design High School (architectural design and photography); Air Force veteran; full-time multi-medium abstract expressionist painter.",
    )

    text = apply_research(
        text, "felandus-thames", wiki_count=0,
        shown_at=[li("The Aldrich Contemporary Art Museum", "https://www.artnews.com/art-news/artists/felandus-thames-profile-aldrich-decennial-1234792073/", "Decennial")],
        press=[
            li("Colossal — “Vibrant, Beaded Portraits by Felandus Thames Honor Memories and the Black Diaspora”", "https://www.thisiscolossal.com/2025/11/felandus-thames-beaded-portraits/"),
            li("My Modern Met — “Vibrant Portraits Woven From Colorful Hair Beads Honor History, Identity, and Resilience”", "https://mymodernmet.com/falendus-thames-beaded-portraits/"),
            li("ARTnews — “In His Beaded Portraits of Black Luminaries, Felandus Thames Wants to Spark Curiosity”", "https://www.artnews.com/art-news/artists/felandus-thames-profile-aldrich-decennial-1234792073/"),
        ],
        note="No explicit birth year confirmed against this docket's b. 1974, but the bio is consistent (Mississippi-born, Yale MFA in Painting and Printmaking 2010, now Connecticut-based) with no namesake conflict. Known for intricate portraits of Black historical figures made from thousands of hair beads.",
    )

    text = apply_research(
        text, "chiffon-thomas", wiki_count=0,
        shown_at=[
            li("Hammer Museum, Los Angeles", "https://gladwellprojects.com/artists/chiffon-thomas", "permanent collection"),
            li("The Studio Museum in Harlem", "https://gladwellprojects.com/artists/chiffon-thomas", "permanent collection"),
            li("ICA Miami / Pérez Art Museum, Miami", "https://gladwellprojects.com/artists/chiffon-thomas", "permanent collections"),
            li("Perrotin", "https://www.perrotin.com/artists/chiffon_thomas/955", "represented artist"),
            li("PPOW", "https://www.ppowgallery.com/exhibitions/chiffon-thomas", "“Staircase to the Rose Window”"),
        ],
        press=[li("The Creative Independent — “Visual artist Chiffon Thomas on learning about yourself through making work”", "https://thecreativeindependent.com/people/visual-artist-chiffon-thomas-on-learning-about-yourself-and-the-world-through-making-work/")],
        note="Confirmed: b. 1991, Chicago, IL — matches this docket's b. 1991 exactly. Yale MFA, SAIC BFA; uses salvaged material from demolished/abandoned homes; work already in the Studio Museum in Harlem's own collection, plus the Hammer Museum, ICA Miami, and Pérez Art Museum Miami.",
    )

    text = apply_research(
        text, "james-son-ford-thomas", wiki_count=0,
        shown_at=[
            li("Corcoran Gallery of Art", "https://www.soulsgrowndeep.org/artist/james-son-ford-thomas", "“Black Folk Art in America, 1930–1980” (1981), national breakthrough exhibition"),
            li("Souls Grown Deep Foundation", "https://www.soulsgrowndeep.org/artist/james-son-ford-thomas"),
            li("80WSE Gallery, NYU", "https://80wse.org/exhibitions/james-son-ford-thomas"),
        ],
        press=[
            li("Art in America / ARTnews — “James 'Son Ford' Thomas”", "https://www.artnews.com/art-in-america/features/james-son-ford-thomas-57146/"),
            li("Burnaway — “Like Pulling Teeth: The Mythology of James 'Son Ford' Thomas”", "https://burnaway.org/magazine/james-son-ford-thomas/"),
        ],
        note="PROBABLE WIKIPEDIA MATCH MISSED BY THE AUTOMATED MATCHER: this is the same figure documented at https://en.wikipedia.org/wiki/James_Thomas_(blues_musician) — born Oct. 14, 1926, Yazoo County, MS, matching this docket's 1926–1993 exactly. He was both a Delta blues musician and a self-taught clay sculptor (skull/head vessels); the museum's sculpture credit and the Wikipedia blues-musician article are the same person, just filed under different aspects of his career. Per the docket workflow, this should go into `MANUAL_WIKI_MATCHES` in wiki_match.py and this docket moved to ARTIST_ERRATA.md — flagging for review rather than doing that move in this research pass.",
    )

    text = apply_research(
        text, "philip-thomas", wiki_count=0,
        shown_at=[
            li("National Gallery of Jamaica", "https://www.art-jamaica.org/artists/artist-philip-thomas.html", "National Biennial"),
            li("RJD Gallery", "https://rjdgallery.com/artist/phillip-thomas/"),
            li("Great Banyan Art", "https://greatbanyanart.com/collections/phillip-thomas"),
        ],
        press=None, press_score=0,
        note="Confirmed via birth date: born Feb. 20, 1980, Kingston, Jamaica — matches this docket's b. 1980 exactly, though most sources spell the name “Phillip Thomas” (double L) rather than this docket's “Philip Thomas” — almost certainly the same person under a spelling variant. Edna Manley College BFA (2003, Albert Huie Prize); NYAA MFA under Eric Fischl; 2008 Jamaica National Biennale Aaron Matalon award.",
    )
    text = apply_research(text, "philip-thomas", shown_at=None,
        press=[li("None found beyond gallery/institutional pages.")], press_score=0, wiki_count=0, shown_at_score=3, status_draft=False)

    text = apply_research(
        text, "justin-randolph-thompson", wiki_count=0,
        shown_at=[
            li("Whitney Museum of American Art", "https://www.bowdoin.edu/art-museum/news/2021/justin-randolph-thompson.html"),
            li("Museo Reina Sofía", "https://www.bowdoin.edu/art-museum/news/2021/justin-randolph-thompson.html"),
            li("American Academy in Rome", "https://www.bowdoin.edu/art-museum/news/2021/justin-randolph-thompson.html"),
            li("Murate Art District, Florence", "https://www.murateartdistrict.it/en/contenuto/justin-randolph-thompson-bio/"),
        ],
        press=[li("NYU — “Faculty Spotlight: Justin Randolph Thompson”", "https://wp.nyu.edu/global_dimensions/2023/02/22/faculty-spotlight-justin-randolph-thompson/")],
        note="Confirmed: b. 1979, Peekskill, NY — matches this docket's b. 1979 exactly. NYU Florence lecturer; co-founder/director of Black History Month Florence (now “The Recovery Plan”); Louis Comfort Tiffany Foundation and Franklin Furnace Fund awardee.",
    )

    text = apply_research(
        text, "renee-townsend", wiki_count=0,
        shown_at=[li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artists/renee-townsend", "“Tommy” (c. 1987), mixed-media resin body cast, in the museum's own collection (Estate of Tom Miller bequest, 2000) — matches this docket's single sculpture credit")], shown_at_score=1,
        press=[li("None found.")], press_score=0,
        note="This docket has no dates to check against, but the identity is confirmed directly via the specific accessioned work (“Tommy,” c. 1987) matching this docket's single sculpture credit exactly.",
    )

    text = apply_research(
        text, "brad-trent", wiki_count=0,
        shown_at=[li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artists/brad-trent", "solo exhibition “Black Cowboy,” Nov. 17, 2016–Apr. 2, 2017")],
        press=None, press_score=0,
        note="Confirmed: b. 1959 — matches this docket's b. 1959 exactly. Canadian-born, NYC-based advertising/editorial portrait photographer; solo “Black Cowboy” exhibition at the Studio Museum in Harlem is a direct major institutional tie.",
    )
    text = apply_research(text, "brad-trent", shown_at=None,
        press=[li("None found beyond gallery/institutional pages.")], press_score=0, wiki_count=0, shown_at_score=1, status_draft=False)

    text = apply_research(
        text, "pierre-joseph-valcin", wiki_count=0,
        shown_at=[
            li("Musée d'Art Haïtien", "https://haitianartsociety.org/valcin-pierre-joseph-1925-2000", "permanent collection"),
            li("Davenport Museum of Art, Iowa", "https://haitianartsociety.org/valcin-pierre-joseph-1925-2000", "permanent collection"),
            li("New Orleans Museum of Art", "https://haitianartsociety.org/valcin-pierre-joseph-1925-2000", "permanent collection"),
        ],
        press=None, press_score=0,
        note="Confirmed: 1926–2000, Port-au-Prince — matches this docket's 1926–2000 (one source gives an alternate 1925 birth year). Half-brother of painter Gerard Valcin, who introduced him to the Centre d'Art in 1959; studied there under Gerard Valcin and Préfète Duffaut.",
    )
    text = apply_research(text, "pierre-joseph-valcin", shown_at=None,
        press=[li("None found beyond gallery/museum pages.")], press_score=0, wiki_count=0, shown_at_score=3, status_draft=False)

    text = apply_research(
        text, "julio-valdez", wiki_count=0,
        shown_at=[
            li("El Museo del Barrio", "https://davidrichardgallery.com/artist/1414-julio-valdez/cv", "permanent collection"),
            li("LACMA", "https://davidrichardgallery.com/artist/1414-julio-valdez/cv", "permanent collection"),
            li("Library of Congress", "https://davidrichardgallery.com/artist/1414-julio-valdez/cv", "permanent collection"),
            li("Hamiltonian Artists", "https://hamiltonianartists.org/resident-artists/julio-valdez/"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1969, Santo Domingo, Dominican Republic — matches this docket's b. 1969 exactly. Represented the Dominican Republic at the 58th Venice Biennale (2019); founder of Julio Valdez Studio (non-toxic contemporary printmaking).",
    )
    text = apply_research(text, "julio-valdez", shown_at=None,
        press=[li("None found beyond gallery/institutional pages.")], press_score=0, wiki_count=0, shown_at_score=4, status_draft=False)

    text = apply_research(
        text, "adolfo-nadal-walcot", wiki_count=0,
        shown_at=[
            li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artists/adolfo-nadal-walcot", "permanent collection"),
            li("Allen Memorial Art Museum, Oberlin", "https://allenartcollection.oberlin.edu/people/12158/adolfo-nadal-walcot/objects", "permanent collection"),
        ],
        press=[li("Ojalá — “Muere Nadal Walcot, pintor de los cocolos y guloyas”", "https://ojala.do/cultura/muere-nadal-walcot-el-pintor-de-los-cocolos-y-guloyas")],
        note="Confirmed: b. 1945 (d. June 18, 2021), San Pedro de Macorís, Dominican Republic — matches this docket's b. 1945 exactly. Naive-style pen-and-ink painter of cocolo/guloya culture and sugar-plantation (batey) life; work already in the Studio Museum in Harlem's own collection. Has a Wikidata item (Q28871393); worth a follow-up check for a linked article.",
    )

    text = apply_research(
        text, "henderson-day-bo-walker", wiki_count=0,
        shown_at=[li("None confirmed beyond the Studio Museum in Harlem's own artist listing.")], shown_at_score=0,
        press=[li("Brooklyn College Vanguard — “The Monumental Bo Walker”", "https://vanguard.blog.brooklyn.edu/2020/01/the-monumental-bo-walker/")],
        note="Confirmed: 1951–1986, Charlottesville, VA — matches this docket's 1951–1986 exactly. Little was written about him in his lifetime; most biographical detail is passed down orally by family and friends. Has a Wikidata item (Q100208171); worth a follow-up check for a linked article.",
    )

    text = apply_research(
        text, "autumn-wallace", wiki_count=0,
        shown_at=[
            li("MASS MoCA", "https://www.moadsf.org/event/in-the-artists-studio-autumn-wallace", "residency"),
            li("Josh Lilley Gallery", "https://joshlilleygallery.com/artists/autumn-wallace"),
            li("Gaa Gallery", "https://www.gaa-gallery.com/exhibitions/autumn-wallace-drawing-blood", "“Drawing Blood”"),
            li("Museum of the African Diaspora, San Francisco", "https://www.moadsf.org/event/in-the-artists-studio-autumn-wallace", "“In the Artist's Studio”"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1996, Philadelphia, PA — matches this docket's b. 1996 exactly. Tyler School of Art (Temple) BFA 2018; work acquired by the Studio Museum in Harlem in 2021 — direct institutional tie.",
    )
    text = apply_research(text, "autumn-wallace", shown_at=None,
        press=[li("None found beyond gallery/institutional pages.")], press_score=0, wiki_count=0, shown_at_score=4, status_draft=False)

    text = apply_research(
        text, "leon-waller", wiki_count=0,
        shown_at=[li("None confirmed as exhibition venues — the biographical material found describes a museum-education and writing career (Center for African Art, Brooklyn Museum, Museum for African Art, Brooklyn Children's Museum) rather than gallery/museum exhibitions as a visual artist.")], shown_at_score=0,
        press=[li("None found.")], press_score=0,
        note="Birth year and Virginia background match this docket's b. 1949 (born King William County, VA; VCU B.S. in Education/art focus, 1975), but the found bio centers on a museum-education and writing career — Center for African Art startup staff (1983), Brooklyn Museum educator, Director of Education at the Museum for African Art, Brooklyn Children's Museum, Parsons/New School/CityTech adjunct — rather than a confirmed exhibition record as a visual artist. Plausibly the same person given this docket's single artwork credit, but unconfirmed.",
    )

    text = apply_research(
        text, "burnham-ware", wiki_count=0,
        shown_at=[li("None found. No web presence located under this exact name.")], shown_at_score=0,
        press=[li("None found.")], press_score=0,
        status_draft=False,
    )

    text = apply_research(
        text, "ian-weaver", wiki_count=0,
        shown_at=[
            li("Saint Louis Art Museum", "https://theseenjournal.org/profile-artist-ian-weaver/"),
            li("Chicago Cultural Center", "https://theseenjournal.org/profile-artist-ian-weaver/"),
            li("Fort Worth Contemporary Arts", "https://theseenjournal.org/profile-artist-ian-weaver/"),
            li("Bemis Center for Contemporary Arts", "https://www.bemiscenter.org/residents/ian-weaver", "residency"),
            li("International Studio & Curatorial Program (ISCP), NY", "https://iscp-nyc.org/resident/ian-weaver", "residency"),
        ],
        press=[li("THE SEEN — “Nostalgia, A Dark Saccharine: Profile of the Artist // Ian Weaver”", "https://theseenjournal.org/profile-artist-ian-weaver/")],
        note="Confirmed: b. 1970, Chicago, IL — matches this docket's b. 1970 exactly. Washington University in St. Louis MFA (2008); Associate Professor at Saint Mary's College; work centers on a fictive history of Chicago's demolished “Black Bottom” neighborhood.",
    )

    DOCKETS_HTML.write_text(text, encoding="utf-8")
    print("Applied batch-7 (partial) updates.")


if __name__ == "__main__":
    main()
