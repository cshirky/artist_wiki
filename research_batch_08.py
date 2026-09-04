#!/usr/bin/env python3
"""One-off script: applies batch-8 gallery/press research — the final 16
artists in DOCKETS.md's alphabetical table, positions 272-287 (Stephanie
Weaver through Allan Zion), completing gallery/press research for all 287
dockets. Uses apply_research for automatic score derivation."""

from docket_html_utils import DOCKETS_HTML, apply_research, li


def main():
    text = DOCKETS_HTML.read_text(encoding="utf-8")

    text = apply_research(
        text, "stephanie-weaver", wiki_count=0,
        shown_at=[
            li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artists/stephanie-weaver", "1971-72 Artist-in-Residence; “Hallelujah” (1971, oil on board) and “Ina's Guides and Protectors” (1972, woodcut) are in the museum's collection"),
        ],
        press=[li("None found.")], press_score=0,
        note="Confirmed via the museum's own artist page: 1971-72 Artist-in-Residence — matches this docket's b. 1946. A living Huntsville, AL animal-portrait painter and Huntsville Art League president shares the exact name but has no apparent connection to the Studio Museum in Harlem or this docket's record — a namesake, not the same person; not used as a source here.",
    )

    text = apply_research(
        text, "linda-whitaker", wiki_count=0,
        shown_at=[
            li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artists/linda-whitaker", "1987-88 Artist-in-Residence; “Torn Curtain / The Light Within” (1988, oil on canvas) is in the museum's collection"),
            li("TAI Modern, Santa Fe", "https://taimodern.com/artist/linda-whitaker/", "represented artist; solo exhibition “The Floor of the Sky”"),
        ],
        press=[li("TAI Modern — press release for “The Floor of the Sky”", "https://taimodern.com/article/press-release-linda-whitaker/")],
        note="Confirmed: b. 1953 — matches this docket's b. 1953 exactly. Landscape artist who worked in Taos, NM before a ~20-year hiatus (became a realtor in Murrieta, CA); TAI Modern's retrospective marked her return to exhibiting.",
    )

    text = apply_research(
        text, "bernard-williams", wiki_count=2,
        shown_at=[
            li("Elmhurst Art Museum", "https://meierfoundation.org/award_recipients/bernard-williams/", "“Crossings” (2025), solo exhibition of paintings and sculptures"),
            li("International Studio & Curatorial Program (ISCP), NY", "https://iscp-nyc.org/resident/bernard-williams"),
            li("John Michael Kohler Arts Center", "https://meierfoundation.org/award_recipients/bernard-williams/", "residency, 2006, leading to a permanent Chicago Transit Authority sculpture commission"),
        ],
        press=[li("Hyperallergic — “A Moving Encounter With the Art of Bernard Williams”", "https://hyperallergic.com/a-moving-encounter-with-the-art-of-bernard-williams/")],
        note="Confirmed: b. 1964, Chicago — matches this docket's b. 1964 exactly. BFA University of Illinois Champaign-Urbana, MFA Northwestern; taught at School of the Art Institute of Chicago, 1991-2003.",
    )

    text = apply_research(
        text, "bri-williams", wiki_count=2,
        shown_at=[
            li("Kunsthaus Glarus, Switzerland", "https://artviewer.org/bri-wiliams-at-kunsthaus-glarus/"),
            li("Dvir Gallery, Paris", "https://dvirgallery.com/artists/80-bri-williams/", "“Mock Serenade” (2023)"),
            li("Clima, Milan", "https://www.climagallery.com/artist/bri-williams/", "“An arrow shot over the house that hits no one” (2025)"),
            li("Progetto, Lecce, Italy", "https://art-ono.com/gallery-artist/bri-williams/", "“Out” (2021)"),
        ],
        press=[li("Flash Art — “Bri Williams: Defamiliarizing Myths”", "https://flash---art.com/article/bri-williams/")],
        note="Confirmed: b. 1993, Long Beach, CA — matches this docket's b. 1993 exactly. BFA School of the Art Institute of Chicago (2015), MFA Mills College (2017); soap-cast sculpture/installation practice.",
    )

    text = apply_research(
        text, "dan-williams", wiki_count=0,
        shown_at=[
            li("Museum of Modern Art (MoMA)", "https://www.moma.org/collection/works/53205", "“Untitled (Juneteenth Emancipation Day celebration)” (1982) in the permanent collection"),
        ],
        press=[li("MoMA Magazine — “Daniel S. Williams and the Art of Bearing Witness”", "https://www.moma.org/magazine/articles/913")],
        note="Confirmed as Daniel S. Williams: b. 1942, New York City — matches this docket's b. 1942 exactly, and medium (Photograph) matches. Documentary photographer who spent three decades photographing Juneteenth and Emancipation Day celebrations; also has a dedicated Smithsonian American Art Museum artist page.",
    )

    text = apply_research(
        text, "edna-williams", wiki_count=0,
        shown_at=[
            li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artists/edna-williams", "“Eiffel Tower” (1978, oil on canvas), gifted by the artist"),
        ],
        press=[li("None found.")], press_score=0,
        note="No biographical information beyond the museum's own collection page could be found — a common name with no distinguishing details (no birth year, medium beyond this one painting) made further identification unreliable.",
    )

    text = apply_research(
        text, "fabian-williams", wiki_count=0,
        shown_at=[li("None confirmed — see note.")], shown_at_score=0,
        press=[li("None found.")], press_score=0,
        status_draft=False,
        note="This docket has no dates and no artworks in the museum's collection feed to check against. The prominent contemporary artist sharing this name, Atlanta muralist Fabian “Occasional Superstar” Williams (b. Fayetteville, NC; East Carolina University; advertising career before turning to murals), has no apparent Studio Museum in Harlem connection in his bio — likely a namesake, not confirmed as the same person, so not used as a source here.",
    )

    text = apply_research(
        text, "grace-williams", wiki_count=0,
        shown_at=[
            li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artists/grace-williams", "Artist-in-Residence, mid-1970s"),
            li("NY Office of General Services (State Art Collection)", "https://ogs.ny.gov/grace-williams", "“African War Shield,” acrylic on canvas"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1943, born in Jamaica, based in NYC — matches this docket's b. 1943 exactly. Work held in private collections including Percy Sutton and Nina Simone per the NY OGS bio.",
    )
    text = apply_research(text, "grace-williams", shown_at=None,
        press=[li("None found beyond bio/collection pages.")], press_score=0, wiki_count=0, shown_at_score=2, status_draft=False)

    text = apply_research(
        text, "michael-kelly-williams", wiki_count=3,
        shown_at=[
            li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artists/michael-kelly-williams", "1986-87 Artist-in-Residence"),
            li("Boston University Art Gallery", "https://www.rbpmw-efanyc.org/michael-kelly-williams", "“Syncopated Rhythms: 20th Century African American Art from the George and Joyce Wein Collection” (2005-06)"),
            li("Robert Blackburn Printmaking Workshop", "https://www.rbpmw-efanyc.org/michael-kelly-williams", "first recipient, RBPMW Legacy Publishing Fellowship at the Elizabeth Foundation"),
        ],
        press=[li("None found beyond institutional/collection pages.")], press_score=0,
        note="Confirmed: b. 1950, Neuilly-sur-Seine, France (grew up in Detroit) — matches this docket's b. 1950 exactly. BFA Printmaking, University of Michigan (1975); MFA Sculpture, Brooklyn College. Art director for Julie Dash's 1991 film “Daughters of the Dust.” Work held by the Schomburg Center, Library of Congress, Detroit Institute of Arts, Philadelphia Museum of Art, and Bronx Museum.",
    )

    text = apply_research(
        text, "randy-williams", wiki_count=0,
        shown_at=[
            li("Public Art Fund", "https://www.publicartfund.org/artists/view/randy-williams/", "“Messages to the Public,” Times Square (1985)"),
            li("Museum of Modern Art (MoMA)", "https://www.moma.org/artists/134077-randy-williams"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1947, New York City — matches this docket's b. 1947 exactly. BS from NYU, MA in Art Education from Sir George Williams University (Montreal); Professor of Studio and Art Education at Manhattanville College and longtime educational consultant to the Metropolitan Museum of Art. Assemblage/construction practice.",
    )
    text = apply_research(text, "randy-williams", shown_at=None,
        press=[li("None found beyond institutional pages.")], press_score=0, wiki_count=0, shown_at_score=2, status_draft=False)

    text = apply_research(
        text, "rachel-eulena-willliams", wiki_count=0,
        shown_at=[
            li("Dundee Contemporary Arts, UK", "https://www.dca.org.uk/exhibition-archive/rachel-eulena-williams/", "first major solo exhibition at a UK public institution"),
            li("Xavier Hufkens, Brussels", "https://www.hauserwirth.com/viewing-room/rachel-eulena-williams/", "“Joy & Rain” (2022)"),
            li("The Modern Institute, Glasgow", "https://ocula.com/artists/rachel-eulena-williams/"),
            li("CANADA, New York", "https://canadanewyork.com/artists/rachel-eulena-williams"),
            li("Cooper Cole, Toronto", "https://ocula.com/artists/rachel-eulena-williams/"),
        ],
        press=[li("Maake Magazine — profile", "https://www.maakemagazine.com/rachel-eulena-williams")],
        note="This docket carries no dates, but identity is confirmed directly: her work is explicitly held in the Studio Museum in Harlem's own collection (alongside the Pérez Art Museum, Miami) per multiple gallery bios. B. 1991, Miami; BFA Cooper Union (2013); paint/rope/canvas sculpture-painting hybrids.",
    )

    text = apply_research(
        text, "lerone-wilson", wiki_count=0,
        shown_at=[
            li("Wallach Art Gallery, Columbia University", "https://wallach.columbia.edu/lerone-wilson"),
            li("G.R. N'Namdi Gallery, New York/Chicago", "https://www.mashgallery.com/artists/lerone-wilson/"),
            li("Rush Arts Gallery", "https://www.artsy.net/artist/lerone-wilson/about"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1968 — matches this docket's b. 1968 exactly. Known for “Sculpted Encaustic Paintings” (melted beeswax, resin, carnauba, pigment). 2011 Bombay Sapphire Artisan Award winner (beat ~4,000 entrants); Louis Comfort Tiffany Award finalist.",
    )
    text = apply_research(text, "lerone-wilson", shown_at=None,
        press=[li("None found beyond gallery pages.")], press_score=0, wiki_count=0, shown_at_score=3, status_draft=False)

    text = apply_research(
        text, "wendy-wilson", wiki_count=3,
        shown_at=[li("None confirmed — see note.")], shown_at_score=0,
        press=[li("None found.")], press_score=0,
        status_draft=False,
        note="No confident match: this docket has no dates to check against, and “Wendy Wilson” turns up several different artists (a Denver-based illustrator, others) with no clear tie to the Studio Museum in Harlem or to this docket's Print/Work-on-Paper medium. Left unconfirmed rather than guessed.",
    )

    text = apply_research(
        text, "christopher-wynter", wiki_count=3,
        shown_at=[
            li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artists/christopher-wynter", "1992 Artist-in-Residence (“From the Studio”)"),
            li("Skoto Gallery, New York", "https://skotogallery.viewingrooms.com/viewing-room/33-christopher-wynter-between-moments/", "“Between Moments: From Harlem to Hualien” (2024)"),
            li("MTA Arts & Design", None, "commissioned glass mosaics for the NYC subway system"),
        ],
        shown_at_score=2,
        press=[li("Harlem World Magazine — “Christopher Wynter: Between Moments From Harlem To Hualien At Skoto Gallery”", "https://www.harlemworldmagazine.com/christopher-wynter-between-moments-from-harlem-to-hualien-at-skoto-gallery/")],
        note="Direct Studio Museum in Harlem tie confirmed via the museum's own artist page (1992 AIR). Painter, multimedia sculptor, and installation artist; has taught at Pratt Institute since 1997; work also lived/worked with artisans in Côte d'Ivoire, Mali, Taiwan, and with Indigenous communities in Japan.",
    )

    text = apply_research(
        text, "y%C3%A9anzi", wiki_count=0,
        shown_at=[
            li("Venice Biennale", "https://news.artnet.com/art-world/shop-the-show-ivorian-artist-yeanzi-2030957", "represented Côte d'Ivoire, 2022 (59th Biennale)"),
            li("Dakar Biennale (Biennale de Dakar)", "https://africancontemporary.com/Yeanzi.htm", "14th edition"),
            li("Melbye-Konan, Hamburg", "https://www.melbye-konan.com/artists/31-yeanzi/", "first European solo exhibition"),
        ],
        press=[li("Artnet News — “Shop the Show: Why Popular Ivorian Artist Yéanzi Started 'Painting' With Plastic”", "https://news.artnet.com/art-world/shop-the-show-ivorian-artist-yeanzi-2030957")],
        note="Confirmed: b. 1988, Katiola, Côte d'Ivoire — matches this docket's b. 1988 exactly. Graduate of the École Nationale des Beaux-Arts, Abidjan; known for large-scale figures made by dripping melted recycled plastic onto paper; winner of the 2013 Grand Prix Guy Nairay.",
    )

    text = apply_research(
        text, "allan-zion", wiki_count=0,
        shown_at=[
            li("National Gallery of Jamaica", "https://www.panamericanart.com/artists/246-(alan-johnson)-zion/", "permanent collection of Jamaican intuitive/naive art"),
            li("Pan American Art Projects", "https://www.panamericanart.com/artists/246-(alan-johnson)-zion/"),
            li("The Olympia Gallery", "https://www.theolympiagallery.com/artist-allan-zion"),
        ],
        press=None, press_score=0,
        note="Confirmed as Allan “Zion” Johnson (birth name Isaac Johnson): b. May 28, 1930, St Andrew, Jamaica (d. 2006) — matches this docket's b. 1930 exactly. Self-taught Jamaican intuitive painter and Zion Revivalist; work also held in the Wayne and Myrene Cox Collection. Not to be confused with Ben-Zion (Benzion Weinman), an unrelated Ukrainian-American Jewish painter who shares no connection to this docket's subject.",
    )
    text = apply_research(text, "allan-zion", shown_at=None,
        press=[li("None found beyond gallery/collection pages.")], press_score=0, wiki_count=0, shown_at_score=3, status_draft=False)

    DOCKETS_HTML.write_text(text, encoding="utf-8")
    print("Applied batch-8 updates — gallery/press research now complete for all 287 dockets.")


if __name__ == "__main__":
    main()
