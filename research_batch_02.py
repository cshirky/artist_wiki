#!/usr/bin/env python3
"""One-off script: applies batch-2 gallery/press research (artists 16-40,
alphabetical, per DOCKETS.md) directly to ARTIST_DATA/dockets.html."""

from docket_html_utils import DOCKETS_HTML, apply_update, li


def main():
    text = DOCKETS_HTML.read_text(encoding="utf-8")

    # --- Confirmed: add real Shown at / Press content ---

    text = apply_update(
        text, "mambu-bayoh",
        shown_at=[li("Gleason's Gym, Brooklyn", "https://whitehotmagazine.com/articles/brooklyn-s-gleason-s-gym/5912", "documented development of the “Champions” art-and-boxing show")],
        press=[li("Neo-Griot (Kalamu ya Salaam)", "http://kalamu.com/neogriot/2015/06/02/photo-essay-the-photography-of-social-documentarian-mambu-bayoh/", "photo essay profile")],
        quality=(1, 1, 1, 0), status_draft=True,
    )

    text = apply_update(
        text, "cleveland-john-bellow",
        shown_at=[li("Fine Arts Museums of San Francisco (de Young)", "https://www.famsf.org/stories/who-is-cleveland-bellow", "included in “Soul of a Nation: Art in the Age of Black Power,” 2019–2020")],
        press=[li("Culture Shock Art — “Artist a Day: Cleveland Bellow”", "https://cshockart.com/2019/02/27/artist-a-day-cleveland-bellow/")],
        quality=(1, 1, 1, 1), status_draft=True,
    )

    text = apply_update(
        text, "kajahl-benes",
        shown_at=[
            li("Richard Heller Gallery", "https://www.richardhellergallery.com/artists/kajahl", "“Unearthed Entities”"),
            li("Monique Meloche Gallery", "https://www.moniquemeloche.com/artists/41-kajahl/", "“Royal Specter”"),
            li("Tillou Fine Art", "https://www.tilloufineart.com/exhibitions/kajahl-obscure-origins/selected-works?view=slider", "“Obscure Origins,” curated by Larry Ossei-Mensah"),
        ],
        press=[li("UChicago Voices — “Black Baroque”", "https://voices.uchicago.edu/blackbaroque/kajahl-benes/")],
        quality=(1, 3, 1, 0), status_draft=True,
        note="Confirmed: b. 1985 in Santa Cruz, CA per multiple bios — matches this docket's b. 1985 exactly.",
    )

    text = apply_update(
        text, "paul-stephen",
        shown_at=[
            li("Marianne Boesky Gallery", "https://marianneboeskygallery.com/exhibitions/40-paul-stephen-benjamin-pure-very-new-curated-by-lisa-freiman/press_release_text/", "“Pure, Very, New” (2019), curated by Lisa Freiman"),
            li("GAVLAK", "https://gavlakgallery.com/exhibitions/paul-stephen-benjamin-black-is-a-color", "“Black Is A Color”"),
            li("Telfair Museums", "https://www.telfair.org/exhibitions/paul-stephen-benjamin-reinterpreting-the-sound-of-blackness/", "“Reinterpreting the Sound of Blackness”"),
        ],
        press=[li("ArteFuse", "https://artefuse.com/paul-stephen-benjamin-pure-very-new-curated-by-lisa-freiman-at-marianne-boesky-gallery-on-24th-street-video/")],
        quality=(2, 3, 1, 3), status_draft=True,
    )

    text = apply_update(
        text, "leonardo-benzant",
        shown_at=[
            li("Claire Oliver Gallery", "https://www.harlemworldmagazine.com/claire-oliver-gallery-presents-solo-exhibition-by-leonardo-benzant-in-harlem-ny/", "“Across Seven Ruins & Redemptions_Somo Kamarioka”"),
            li("TERN Gallery", "https://www.terngallery.com/projects-with/leonardo-benzant"),
            li("Harvey B. Gantt Center for African-American Arts + Culture", "https://www.ganttcenter.org/calendar/open-air-leonardo-benzant/", "artist talk"),
        ],
        press=[li("Cerebral Women (podcast)", "https://cerebralwomen.com/2021/12/01/episode-84-a-conversation-with-leonardo-benzant/")],
        quality=(1, 3, 1, 0), status_draft=True,
    )

    text = apply_update(
        text, "bright-bimpong",
        shown_at=[li("Brush Art Gallery and Studios, Lowell MA (Smithsonian record)", "https://www.si.edu/object/siris_sil_558885", "“Perspectives: five African visions” (1991)")],
        press=[li("Bonhams — auction lot notes", "https://www.bonhams.com/auctions/23332/lot/79/", "confirms “Ghanaian, born 1960”")],
        quality=(1, 1, 1, 0), status_draft=True,
        note="Confirmed: independently dated “born 1960” by Bonhams — matches this docket's b. 1960 exactly.",
    )

    text = apply_update(
        text, "appau-junior-boakye-yiadom",
        shown_at=[
            li("South London Gallery", "https://www.southlondongallery.org/events/appau-jnr-boakye-yiadom-performance/"),
            li("Gallery Primo Alonso, London", "https://www.artrabbit.com/events/backwash-solo-show-by-appau-junior-boakye-yiadom", "“Backwash,” first solo show after the Royal Academy Schools"),
        ],
        press=[li("Frieze", "https://www.frieze.com/article/gabriel-hartley-and-appau-junior-boakye-yiadom")],
        quality=(1, 2, 1, 0), status_draft=True,
        note="Confirmed: b. 1984 in London per Frieze/gallery bios — matches this docket's b. 1984 exactly.",
    )

    text = apply_update(
        text, "terry-boddie",
        shown_at=[
            li("U.S. Department of State — Art in Embassies", "https://art.state.gov/personnel/terry_boddie/"),
            li("Shiva Gallery, John Jay College", "https://shivagallery.org/terry-boddie/"),
            li("Terry Boddie — about", "https://www.terryboddie.com/about-1", "lists exhibitions incl. Brooklyn Museum's “Infinite Island: Contemporary Caribbean Art” and Parc La Villette, Paris"),
        ],
        press=None,
        quality=(2, 3, 0, 3), status_draft=True,
    )
    text = apply_update(text, "terry-boddie", press=[li("None found in independent art press yet; institutional bios (NYU, Bennington, U.S. Dept. of State) are the main sources so far.")], press_count=0)

    text = apply_update(
        text, "andre-bradley",
        shown_at=[
            li("Light Work", "https://www.lightwork.org/archive/the-archive-as-liberation/", "“The Archive as Liberation”"),
            li("Silver Eye Center for Photography", "https://silvereye.org/exhibitions/family-systems-theory", "“Family Systems Theory”"),
            li("RISD Museum", "https://risdmuseum.org/art-design/collection/i-learned-about-race-today-2015621", "“I Learned About Race Today,” permanent collection"),
        ],
        press=[li("University of Georgia — “Artist Andre Bradley Exhibits ‘You Can't Blame Some Body’”", "https://art.uga.edu/news-and-events/artist-andre-bradley-exhibits-you-cant-blame-some-body")],
        quality=(1, 3, 1, 0), status_draft=True,
    )

    text = apply_update(
        text, "michael-bramwell",
        shown_at=[
            li("MoMA", "https://www.moma.org/artists/70469?locale=en", "artist page"),
            li("The Studio Museum in Harlem", "https://www.studiomuseum.org/keywords/michael-bramwell", "keyword/exhibition-history page"),
            li("MESDA (Museum of Early Southern Decorative Arts)", "https://mesda.org/about-house-party-guest-curator-michael-j-bramwell/", "guest curator, “House Party”"),
        ],
        press=[li("The Decorative Arts Trust — “MESDA's House Party Exhibition”", "https://decorativeartstrust.org/house-party-article/")],
        quality=(1, 3, 1, 0), status_draft=True,
    )

    text = apply_update(
        text, "greg-breda",
        shown_at=[
            li("Patron Gallery, Chicago", "https://patrongallery.com/artist/gregbreda"),
            li("Petrucci Family Foundation Collection of African American Art", "https://pffcollection.com/artists/greg-breda/"),
        ],
        press=[
            li("The Art Newspaper", "https://www.theartnewspaper.com/2022/01/14/greg-breda-paints-black-cinema-patron-gallery"),
            li("Culture Type", "https://www.culturetype.com/2022/01/28/on-view-see-images-from-greg-breda-still-at-patron-gallery-in-chicago-exhibition-pays-tribute-to-sidney-poitier-and-resilient-characters-in-black-cinema/"),
        ],
        quality=(1, 2, 2, 0), status_draft=True,
    )

    text = apply_update(
        text, "robert-st-brice",
        shown_at=[
            li("Myriam Nader Haitian Art Gallery", "https://www.naderhaitianart.com/collections/saint-brice-robert", "biography and works"),
            li("Galerie Lakaye", "https://www.galerielakaye.com/haitian-art-2/robert-st-brice-1"),
            li("Expressions Galerie D'Art", "https://expressionsgaleriedart.com/artist/robert-st-brice/"),
        ],
        press=[li("Haitian Art Society — biography", "https://haitianartsociety.org/st-brice-robert-haitian-1893-1973")],
        quality=(1, 3, 1, 0), status_draft=True,
        note="Birth-year conflict: this docket has 1898–1973 (matching the museum), but the Haitian Art Society and several dealer bios give 1893–1973. Everything else lines up (Pétion-Ville-born Vodou priest turned painter, discovered by Alex John/DeWitt Peters, Centre d'Art) — flagging the date mismatch rather than resolving it.",
    )

    text = apply_update(
        text, "james-andrew-brown",
        shown_at=[li("Ramapo College, Berrie Center", "https://www.ramapo.edu/berriecenter/exhibitions/archive-2008/", "“Anna and James” (2008)")],
        press=None,
        quality=(1, 1, 0, 1), status_draft=True,
    )
    text = apply_update(text, "james-andrew-brown", press=[li("None found beyond market-listing sites (Artnet, Artsy); no independent art-press coverage located yet.")], press_count=0)

    text = apply_update(
        text, "charles-r-burwell",
        shown_at=[
            li("Bridgette Mayer Gallery", "http://www.bridgettemayergallery.com/artists/charles-burwell"),
            li("Delaware Art Museum", "https://emuseum.delart.org/people/755/charles-burwell", "collection record"),
            li("The Pew Center for Arts & Heritage", "https://www.pewcenterarts.org/fellow/charles-burwell", "2008 Pew Fellow"),
        ],
        press=[li("WHYY — “The abstract art of Charles Burwell”", "https://whyy.org/segments/the-abstract-art-of-charles-burwell-3/")],
        quality=(2, 3, 1, 3), status_draft=True,
    )

    text = apply_update(
        text, "louis-cameron",
        shown_at=[
            li("Contemporary Art Museum St. Louis", "https://camstl.org/exhibitions/louis-cameron/"),
            li("Galerie Michael Janssen", "https://michaeljanssen.gallery/blogs/exhibitions/louis-cameron"),
            li("1GAP Gallery", "https://www.1gapgallery.com/louiscameron"),
        ],
        press=[li("Artforum — event listing", "https://www.artforum.com/events/louis-cameron-249800/")],
        quality=(2, 3, 1, 2), status_draft=True,
    )

    text = apply_update(
        text, "colin-chase",
        shown_at=[
            li("City College of New York", "https://www.ccny.cuny.edu/giving/colin-chase-sculpture-fund-art-department", "Colin Chase Sculpture Fund; taught there 34 years"),
            li("University at Albany Fine Art Collections", "https://www.universityartmuseum.org/index.php/Detail/entities/6794"),
            li("Joan Mitchell Foundation", "https://www.joanmitchellfoundation.org/colin-chase"),
        ],
        press=[li("The New York Times obituary (via Legacy.com)", "https://www.legacy.com/us/obituaries/nytimes/name/colin-chase-obituary?id=34299627")],
        quality=(1, 3, 1, 0), status_draft=True,
        note="Confirmed: 1954–2022, Ulster County NY-born, June Kelly Gallery-represented sculptor — matches this docket's 1954–2022 exactly.",
    )

    # --- Researched, nothing found: explicit "None found" (doesn't count toward score) ---

    text = apply_update(
        text, "derrick-beard",
        shown_at=[li("None found. Searches surface Derrick Adams and photographer Peter Beard instead — no confident hit for a “Derrick Beard.”")], shown_at_count=0,
        press=[li("None found, for the same reason.")], press_count=0,
    )

    text = apply_update(
        text, "gino-beghe",
        shown_at=[li("None found beyond auction/market-database listings (AskArt, Worthpoint); no independent gallery or exhibition record located.")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
        note="AskArt lists a “Gino Beghe” with a tempera-on-cardboard “Piazza del Popolo, Rome” (1972) — the same work and medium as this docket's museum-held Painting — so likely the right person, just with no press/gallery footprint turned up yet.",
    )

    text = apply_update(
        text, "b-k",
        shown_at=[li("Not meaningfully searchable — “B.K.” is recorded only as initials, with no full name to search on.")], shown_at_count=0,
        press=[li("Same limitation.")], press_count=0,
    )

    text = apply_update(
        text, "john-braithwaite",
        shown_at=[li("None found. Searches return only the Studio Museum's own general pages, no artist-specific results.")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "enick-brig",
        shown_at=[li("None found beyond the Studio Museum's own artist page.")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "benjamin-e-campbell",
        shown_at=[li("None found. The name is too generic to isolate from unrelated Campbells and Campbell-named galleries.")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "juan-cash",
        shown_at=[li("None found beyond the Studio Museum's own artist page.")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "wesley-clark",
        shown_at=[li("None found for this 1938–2021 subject. The only active “Wesley Clark” artist turned up is a b. 1979 Washington, D.C. conceptual artist — a different, much younger person.")], shown_at_count=0,
        press=[li("None found, same reason.")], press_count=0,
    )

    DOCKETS_HTML.write_text(text, encoding="utf-8")
    print("Applied batch-2 updates.")


if __name__ == "__main__":
    main()
