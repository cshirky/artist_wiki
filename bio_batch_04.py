#!/usr/bin/env python3
"""Bio-phase batch 4: 20 artists, DOCKETS.md alphabetical order continuing
right after Fred Holland — Jacqui Holmes through A.K. Jenkins. Cut short
by this session's WebSearch budget limit (200/200) partway through a
100-artist target; see CLAUDE.md's resume-point note for the next
starting point."""

from docket_html_utils import DOCKETS_HTML, apply_bio_research, li


def main():
    text = DOCKETS_HTML.read_text(encoding="utf-8")

    text = apply_bio_research(
        text, "jacqui-holmes",
        own_site=[li("None found (1979-80 era Artist-in-Residence, no web presence beyond the museum).")],
        social_media=[li("None found.")],
        bio=[
            li("Studio Museum in Harlem artist page", "https://www.studiomuseum.org/artists/jacqui-holmes", "1979-80 Artist-in-Residence"),
        ],
        note="Confirms this docket's b. 1951 via the museum's own AIR record.",
    )

    text = apply_bio_research(
        text, "charles-hoppe",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[
            li("Studio Museum in Harlem collection page", "https://www.studiomuseum.org/artists/charles-hoppe", "“The Remainder of Her Life” (1972, oil on canvas board), gifted anonymously 1976"),
        ],
    )

    text = apply_bio_research(
        text, "patricia-howard",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[
            li("Studio Museum in Harlem collection page", "https://www.studiomuseum.org/artworks/still-life", "“Still Life” (1976, oil on canvas)"),
        ],
    )

    text = apply_bio_research(
        text, "jibade-khalil-huffman",
        own_site=[li("Tumblr: jibadekhalilhuffman.tumblr.com", "https://jibadekhalilhuffman.tumblr.com/")],
        social_media=[li("None confirmed in this pass.")],
        bio=[
            li("The Brooklyn Rail contributor page", "https://brooklynrail.org/contributor/jibade-khalil-huffman/"),
            li("Magenta Plains artist bio", "https://magentaplains.com/artists/jibade-khalil-huffman/bio"),
        ],
        note="Author of three poetry collections (“19 Names For Our Band,” “James Brown is Dead,” “Sleeper Hold”); BA Bard, MFA Literary Arts Brown, MFA Roski/USC. Exhibited at MoMA PS1 and the Hammer Museum.",
    )

    text = apply_bio_research(
        text, "manuel-hughes",
        own_site=[li("None found — represented by Hearne Fine Art and Carter Burden Gallery; no personal domain located.")],
        social_media=[li("None found.")],
        bio=[
            li("Carter Burden Gallery artist page", "https://www.carterburdengallery.org/manuel-hughes"),
            li("International Arts & Artists (Hechinger Collection) artist page", "https://www.artsandartists.org/hechinger-collection/collection-database/manuel-hughes/"),
        ],
        note="This pass's sources say b. 1938, Arkansas — close to, but not exactly matching, this docket's b. 1940 already flagged as a possible source discrepancy in the existing note; not resolving it further. Taught at Pratt Institute's School of Design 30+ years; still-life painter of draped fabrics and collected household objects.",
    )

    text = apply_bio_research(
        text, "timothy-yanick-hunter",
        own_site=[li("None confirmed in this pass — check Cooper Cole gallery site.")],
        social_media=[li("Instagram: @yanickhunter", "https://www.instagram.com/yanickhunter/")],
        bio=[
            li("Toronto Biennial of Art artist bio", "https://torontobiennial.org/artist/timothy-yanick-hunter/"),
            li("Black Rock Senegal artist page", "https://blackrocksenegal.org/timothy-yanick-hunter/"),
        ],
        note="B. 1990, Toronto — this docket has no dates to check against. BA University of Toronto; 2022 Toronto Biennial of Art; 2022 Sobey Art Award longlist; residencies at the Art Gallery of Ontario, PADA Studios (Portugal), and Black Rock Senegal.",
    )

    text = apply_bio_research(
        text, "jerald-ieans",
        own_site=[li("None found — no personal domain located.")],
        social_media=[li("None found.")],
        bio=[
            li("askART biography", "https://www.askart.com/bio/Jerald_Ieans/11210718/Jerald_Ieans"),
            li("Maune Contemporary Fine Art Gallery artist page", "https://www.maune.com/artists/jerald-ieans"),
        ],
        note="B. 1970, Waukegan, IL, based St. Louis; self-taught. Confirms and extends the existing note: included in Thelma Golden's “Freestyle” (2001) at the Studio Museum in Harlem, and singled out in Artforum (Jan. 2002) by MoMA's Robert Storr as a young artist of note.",
    )

    text = apply_bio_research(
        text, "eldridge-suggs-iii",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[
            li("Studio Museum in Harlem collection page", "https://www.studiomuseum.org/artists/eldridge-suggs-iii", "“John Henry,” “Michelle in Grace,” and “Protest” (all 1970) in the museum's collection"),
        ],
    )

    text = apply_bio_research(
        text, "joseph-joe-s-lewis-iii",
        own_site=[li("None found — no personal domain located.")],
        social_media=[li("None confirmed in this pass.")],
        bio=[
            li("UC Irvine faculty page", "https://www.arts.uci.edu/faculty/joseph-s-lewis-iii"),
            li("Wikipedia — Joe Lewis (artist)", "https://en.wikipedia.org/wiki/Joe_Lewis_(artist)"),
        ],
        note="Reinforces the existing IMPORTANT flag: this pass independently corroborates the Wikipedia match (b. 1953 NYC, co-founding director of Fashion Moda, dean of UC Irvine's Claire Trevor School of the Arts 2010-14, now president of the Noah Purifoy Foundation) — strengthens the case for moving this to MANUAL_WIKI_MATCHES/ARTIST_ERRATA.",
    )

    text = apply_bio_research(
        text, "alex-jackson",
        own_site=[li("None confirmed in this pass.")],
        social_media=[li("Instagram: @alexjacksonartist", "https://www.instagram.com/alexjacksonartist/")],
        bio=[
            li("Jenkins Johnson Gallery biography", "https://www.jenkinsjohnsongallery.com/artists/51-alex-jackson/biography/"),
            li("Steven Zevitas Gallery artist page", "https://www.stevenzevitasgallery.com/artists-1/alexjackson"),
        ],
        note="Confirms this docket's b. 1993, Milwaukee, WI. MFA Yale, BFA UW-Madison, Skowhegan resident; narrative painting built around a recurring fictional character, “The Architect.”",
    )

    text = apply_bio_research(
        text, "duron-jackson",
        own_site=[li("duronjackson.com")],
        social_media=[li("None confirmed in this pass.")],
        bio=[
            li("AFRICANAH.ORG profile", "https://africanah.org/duron-jackson/"),
            li("Sharpe-Walentas Studio Program page", "https://www.thestudioprogram.com/2016/duron-jackson"),
        ],
        note="Confirms this docket's b. 1965, Brooklyn. MFA Sculpture, Bard College (Milton Avery School of Art); Modern Painters' “100 artists to watch” (2012); Brooklyn Museum's Raw/Cooked solo show; 2013 Fulbright.",
    )

    text = apply_bio_research(
        text, "gerald-jackson",
        own_site=[li("None found — represented by Parker Gallery and Gordon Robichaux; no personal domain located.")],
        social_media=[li("None found.")],
        bio=[
            li("Gordon Robichaux artist page", "https://www.gordonrobichaux.com/artists/jackson-gerald"),
            li("Parker Gallery artist page", "https://parkergallery.com/artists/gerald-jackson"),
        ],
        note="Confirms this docket's b. 1936, Chicago. Included in “Afro-American Artists: New York and Boston” (1970) and “Black Artists: Two Generations” (Newark Museum, 1971); work also in the Hammer Museum, Cornell's Johnson Museum, the Met, and MoMA.",
    )

    text = apply_bio_research(
        text, "reginald-jackson",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[
            li("The HistoryMakers biography", "https://www.thehistorymakers.org/biography/reginald-l-jackson"),
        ],
        note="Reinforces (doesn't resolve) the existing thin-identification note: as Reginald L. Jackson, emeritus professor of communications at Simmons University and artist emeritus at Northeastern's African American Master Artists in Residence Program — Fulbright and Ford Foundation fellow. Still not conclusively tied to this docket's museum listing.",
    )

    text = apply_bio_research(
        text, "walter-c-jackson",
        own_site=[li("None found in this pass.")],
        social_media=[li("None found in this pass.")],
        bio=[
            li("The HistoryMakers biography", "https://www.thehistorymakers.org/biography/walter-c-jackson"),
            li("Eric Firestone Gallery artist page", "https://www.ericfirestonegallery.com/artists/walter-c-jackson"),
        ],
        note="Extends the existing confirmed match: sculptor combining wood/sisal/jute with industrial plastic/aluminum; 1982 Studio Museum AIR alongside Tyrone Mitchell and Janet Henry; MFA University of Tennessee (1971), taught sculpture there through 1980. Work also held by the Schomburg Center and the Anderson Museum of Contemporary Art (Roswell, NM).",
    )

    text = apply_bio_research(
        text, "feburary-james",
        own_site=[li("None confirmed in this pass.")],
        social_media=[li("Instagram: @februaryjames", "https://www.instagram.com/februaryjames/?hl=en")],
        bio=[
            li("Artnet artist page", "https://www.artnet.com/artists/february-james/"),
            li("Anthony Gallery biography", "https://anthonygallery.com/ag-artist/february-james/"),
        ],
        note="Reinforces the existing note on the museum's “Feburary” misspelling — her actual name is February James. Born Washington, DC, based LA; BFA ArtCenter College of Design; former makeup artist; watercolor/ink and oil portraits on Black identity.",
    )

    text = apply_bio_research(
        text, "njena-surae-jarvis",
        own_site=[li("njenajarvis.com", "https://www.njenajarvis.com/")],
        social_media=[li("Active on Instagram (specific handle not resolved in this pass).")],
        bio=[
            li("ALMA | LEWIS artist page", "https://almalewis.org/njena-surae-jarvis/"),
            li("Material World Studio — “About the Artist”", "https://www.materialworld.studio/about-the-artist"),
        ],
        note="Reinforces the existing note (Studio Museum in Harlem tie via her own bio). Born Washington, DC; BFA Cooper Union; body-casting/costume-based sculpture and performance on inherited identity. This docket's existing Wikipedia-mentions note already distinguishes her from the unrelated rapper Njena Reddd Foxxx — not repeated here.",
    )

    text = apply_bio_research(
        text, "eliegene-jean",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("None found — no results under this exact name or close variants; possibly a transliteration not matched by this spelling, similar to enick-brig in an earlier batch.")],
    )

    text = apply_bio_research(
        text, "paul-jean",
        own_site=[li("None found — Haitian Cap-Haïtien-style painter, no personal domain located.")],
        social_media=[li("None found.")],
        bio=[
            li("Galerie Bonheur artist page", "https://galeriebonheur.com/artist/pauljean"),
        ],
        note="Studio Museum in Harlem collection includes “Untitled (Woman in Garden)” and “Untitled (Man in Garden).” This docket has no dates to check against; a common enough name that identity should be treated as provisional.",
    )

    text = apply_bio_research(
        text, "noah-jemison",
        own_site=[li("None found — represented by Skoto Gallery; no personal domain located.")],
        social_media=[li("None found.")],
        bio=[
            li("SAIC Digital Collections page", "https://digitalcollections.saic.edu/islandora/object/islandora:64553"),
            li("MoMA artist page", "https://www.moma.org/artists/134013"),
        ],
        note="Extends the existing confirmed match: 1978-79 Studio Museum in Harlem Artist-in-Residence (a direct institutional tie not previously in this docket's Notes); encaustic painter.",
    )

    text = apply_bio_research(
        text, "a-k-jenkins",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("None found beyond the museum's own bare listing.")],
    )

    DOCKETS_HTML.write_text(text, encoding="utf-8")
    print("Applied bio-batch-4 updates (20 artists).")


if __name__ == "__main__":
    main()
