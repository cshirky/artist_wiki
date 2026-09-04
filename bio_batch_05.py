#!/usr/bin/env python3
"""Bio-phase batch 5: 20 artists, DOCKETS.md alphabetical order continuing
right after A.K. Jenkins — Genesis Jerez through D. Lammie-Hanson (skipping
Georges Liautaud, already filled). See CLAUDE.md's resume-point note."""

from docket_html_utils import DOCKETS_HTML, apply_bio_research, li


def main():
    text = DOCKETS_HTML.read_text(encoding="utf-8")

    text = apply_bio_research(
        text, "genesis-jerez",
        own_site=[li("Ocula artist profile (no personal domain found)", "https://ocula.com/artists/genesis-jerez/")],
        social_media=[li("Multiple Instagram accounts surfaced under this name; not confidently resolved to one handle in this pass.")],
        bio=[
            li("Ocula Artist biography", "https://ocula.com/artists/genesis-jerez/"),
            li("Daily Art Fair artist page", "https://dailyartfair.com/artist/genesis-jerez"),
        ],
        note="Confirms this docket's b. 1993: BFA Fashion Institute of Technology (2016); 2019 BronxArtSpace resident. Practice draws from family photos of a Dominican household in NYC public housing, rendered in Xerox paper and oil on linen — consistent with the existing Wikipedia-mentions note describing her as a Bronx-based painter.",
    )

    text = apply_bio_research(
        text, "david-l-johnson",
        own_site=[li("davidljohnson.nyc", "https://davidljohnson.nyc")],
        social_media=[li("Instagram: @david_johnso", "https://www.instagram.com/david_johnso/?hl=en")],
        bio=[
            li("Artadia artist page", "https://artadia.org/artist/david-l-johnson/"),
            li("Galerie Thomas Schulte artist page", "https://www.galeriethomasschulte.com/artists/180-david-l.-johnson/"),
        ],
        note="Extends the existing confirmed match: BFA Cooper Union (2015), MFA University of Pennsylvania (2020); documents and intervenes in the spatial politics of cities via photography, video, and found/stolen objects.",
    )

    text = apply_bio_research(
        text, "oliver-johnson",
        own_site=[li("None found — self-taught; historically represented by Wildenstein Gallery, no personal domain located.")],
        social_media=[li("None found.")],
        bio=[
            li("askART biography", "https://www.askart.com/artist/Oliver_Johnson/11169303/Oliver_Johnson.aspx"),
            li("Whitney Museum of American Art artist page", "https://whitney.org/artists/4546"),
        ],
        note="Direct institutional tie not previously in this docket's Notes: included in the Studio Museum in Harlem's own “Black Romantic” (2002), and in “Black New York Artists of the 20th Century” (Schomburg Center/NYPL, 1998). Career breakthrough: a 1977 Bedford-Stuyvesant Restoration Art and Cultural Center group show led to a 1979 Wildenstein Gallery show, arranged by Knoedler Gallery's former president.",
    )

    text = apply_bio_research(
        text, "jasmin-joseph",
        own_site=[li("None found.")],
        social_media=[li("None confirmed in this pass — Instagram accounts under this name (@jastheele, @jasminjoseph) are not confidently tied to this artist.")],
        bio=[
            li("Myriam Nader Haitian Art Gallery biography", "https://www.naderhaitianart.com/collections/joseph-jasmin"),
            li("Gail Pellett Productions — Haitian Master Artists profile", "https://gailpellettproductions.com/haitian-master-artists-jasmin-joseph/"),
        ],
        note="Likely the Haitian master painter/sculptor Jasmin Joseph (1923–2005) — fits the museum's documented Haitian holdings (cf. Georges Liautaud, André Pierre elsewhere in this docket set) — but this docket carries no dates to confirm against, so identity should be treated as provisional, not confirmed, matching the paul-jean precedent from an earlier batch.",
    )

    text = apply_bio_research(
        text, "william-joseph",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("None found beyond the museum's own bare listing — too common a name to search further without dates or medium to anchor it.")],
    )

    text = apply_bio_research(
        text, "joyce-kalema",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[
            li("Studio Museum in Harlem collection page", "https://www.studiomuseum.org/artworks/kalema-joyce-2018-40-137-vw1-jpg", "2012 mixed-media sculpture: garden fence, black enamel plaster, spray paint"),
        ],
    )

    text = apply_bio_research(
        text, "lunga-kama",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("None found beyond the museum's own listing in this pass.")],
    )

    text = apply_bio_research(
        text, "martin-w-kane",
        own_site=[li("mkanephoto.com", "https://mkanephoto.com/")],
        social_media=[li("Instagram: @martinkane", "https://www.instagram.com/martinkane/")],
        bio=[
            li("LinkedIn profile — documentary photographer/filmmaker, Greensboro, NC", "https://www.linkedin.com/in/martin-kane-8ba2a24/"),
        ],
        note="Possible match, not confirmed — this docket's b. 1952 isn't independently corroborated in this pass; treat as provisional.",
    )

    text = apply_bio_research(
        text, "james-h-karales",
        own_site=[li("None — deceased 2002; estate represented by Howard Greenberg Gallery.")],
        social_media=[li("N/A — deceased 2002.")],
        bio=[
            li("Wikipedia — James Karales", "https://en.wikipedia.org/wiki/James_Karales"),
            li("Howard Greenberg Gallery artist page", "https://www.howardgreenberg.com/artists/james-karales"),
        ],
        note="Extends the existing confirmed match: staff photographer for Look magazine 1960–71; darkroom assistant to W. Eugene Smith for two years prior. BFA Ohio University (1955).",
    )

    text = apply_bio_research(
        text, "paul-farwell-keene",
        own_site=[li("None — deceased 2009; estate represented by Dolan Maxwell.")],
        social_media=[li("N/A — deceased 2009.")],
        bio=[
            li("Wikipedia — Paul F. Keene Jr.", "https://en.wikipedia.org/wiki/Paul_F._Keene_Jr."),
            li("Dolan Maxwell artist overview", "https://dolanmaxwell.com/artists/40-paul-keene/overview/"),
        ],
        note="Extends the existing confirmed match: BFA (1947) and MFA (1948), Tyler School of Fine Art; John J. Whitney fellowship to study/teach in Haiti 1952–54; later taught at Philadelphia College of Art, Tyler School of Art, and Bucks County Community College.",
    )

    text = apply_bio_research(
        text, "william-keith",
        own_site=[li("None — deceased 2004.")],
        social_media=[li("N/A — deceased 2004.")],
        bio=[
            li("Wikipedia — Bill Keith (artist)", "https://en.wikipedia.org/wiki/Bill_Keith_(artist)"),
            li("Jacket2 — Bill Keith EPC author page", "https://jacket2.org/commentary/bill-keith"),
        ],
        note="IMPORTANT — probable missed Wikipedia match: “Bill Keith (artist)” (b. Jan. 20, 1929, New Rochelle NY – d. Sept. 1, 2004) matches this docket's 1929–2004 dates exactly. Painter/collagist/poet/photographer who studied with Charles Alston and Roy De Carava, founded and directed the Malcolm X Art Center (to 1975), and whose visual poetry increasingly drew on African and African-American iconography — a strong biographical fit beyond just the dates. Flag for MANUAL_WIKI_MATCHES/ARTIST_ERRATA review, same pattern as john-dowell and joseph-joe-s-lewis-iii from the prior batch — this docket likely shouldn't exist once that's actioned.",
    )

    text = apply_bio_research(
        text, "lauren-kelley",
        own_site=[li("laurenkelleystudio.com", "https://laurenkelleystudio.com/home.html")],
        social_media=[li("None confidently resolved in this pass — several similarly named Instagram accounts (Lauren Kelly, not Kelley) surfaced but aren't a confirmed match.")],
        bio=[li("Artist's own studio site", "https://laurenkelleystudio.com/home.html")],
    )

    text = apply_bio_research(
        text, "khalif-kelly",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[
            li("AFRICANAH.ORG profile", "https://africanah.org/khalif-kelly/"),
            li("Saatchi Gallery artist page", "https://www.saatchigallery.com/artist/khalif_kelly"),
        ],
        note="Extends the existing confirmed match: BFA painting, School of the Art Institute of Chicago; MFA program, Yale. “Electronicon,” Santa Monica Museum of Art (2009).",
    )

    text = apply_bio_research(
        text, "michael-s-kendall",
        own_site=[li("None found.")],
        social_media=[li("None found — several unrelated Michael/Mike Kendall accounts surfaced, none confirmed to this artist.")],
        bio=[li("None found beyond the museum's own bare listing.")],
    )

    text = apply_bio_research(
        text, "john-kendrick",
        own_site=[li("None — died 1982 at age 30.")],
        social_media=[li("N/A — died 1982.")],
        bio=[
            li("Studio Museum in Harlem artist page", "https://www.studiomuseum.org/artists/john-kendrick", "portrait “James Baldwin” (1973)"),
        ],
        note="Extends the existing confirmed match: 1974–75 Studio Museum in Harlem Artist-in-Residence — a direct institutional tie not previously in this docket's Notes.",
    )

    text = apply_bio_research(
        text, "clifford-prince-king",
        own_site=[li("cliffordprinceking.com", "https://cliffordprinceking.com")],
        social_media=[li("Instagram: @cliffordprinceking", "https://www.instagram.com/cliffordprinceking/?hl=en")],
        bio=[li("Gordon Robichaux artist page", "https://www.gordonrobichaux.com/artists/clifford-prince-king")],
        note="Extends the existing confirmed match: LA-based photographer/filmmaker; first monograph Orange Grove (TIS books, 2022); solo shows at Gordon Robichaux (2023), STARS Gallery LA (2020, 2022), and flatmarkus Zurich (2024); collections include the Hammer Museum, ICA Miami, LACMA, and the Studio Museum in Harlem's own permanent collection.",
    )

    text = apply_bio_research(
        text, "william-kitt",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[
            li("NYPL — “William Kitt: Jesus in Harlem” exhibition page", "https://www.nypl.org/events/exhibitions/community-showcases/william-kitt-jesus-harlem"),
        ],
        note="Extends the existing note: 18 pastel works (2008–2019) shown at NYPL's George Bruce branch, near where he grew up; learned figure drawing using dancers from the Broadway production of Chicago as live models. A Wikidata item exists (Q28858896) but no linked Wikipedia article was found.",
    )

    text = apply_bio_research(
        text, "jas-knight",
        own_site=[li("None confirmed in this pass.")],
        social_media=[li("Instagram: @jasknightart", "https://www.instagram.com/jasknightart/")],
        bio=[
            li("Bill Hodges Gallery artist page", "https://www.billhodgesgallery.com/artists/168-jas-knight/works/"),
            li("Smithsonian — Men of Change artist pairing", "https://menofchange.si.edu/exhibit/artist-pairings/jas-knight/"),
        ],
        note="Greenpoint, Brooklyn-based painter of hyperrealistic portraits; born Hartford, CT; trained at the Pennsylvania Academy of Fine Arts and BFA at the University of the Arts, Philadelphia; debut solo show 2015, Bill Hodges Gallery. This docket has no dates to confirm identity against.",
    )

    text = apply_bio_research(
        text, "jeremy-kost",
        own_site=[li("jeremykost.com", "https://jeremykost.com")],
        social_media=[li("Instagram: @jeremykost", "https://www.instagram.com/jeremykost/")],
        bio=[
            li("International Center of Photography constituent page", "https://www.icp.org/browse/archive/constituents/jeremy-kost"),
            li("ARTnews interview", "https://www.artnews.com/art-news/artists/democratization-not-monetization-jeremy-kost-on-selling-his-instagram-nudes-for-100-each-4463/"),
        ],
        note="Confirms this docket's b. 1977. Born Corpus Christi, TX, based NYC; Polaroid-based photo-collage chronicling gender, sexuality, and nightlife, strongly Warhol-influenced. Monograph Love.Hate.Nature. (International Center of Photography, 2009).",
    )

    text = apply_bio_research(
        text, "d-lammie-hanson",
        own_site=[li("None found — no personal domain located; represented via gallery/institution pages.")],
        social_media=[
            li("Instagram: @dlammiehansonfineart", "https://www.instagram.com/dlammiehansonfineart/"),
            li("Facebook: D. Lammie-Hanson Fine Art", "https://www.facebook.com/dlammiehansonfineart/"),
        ],
        bio=[
            li("Hyde Park Art Center artist directory page", "https://www.hydeparkart.org/directory/d-lammie-hanson/"),
            li("Paper Monuments artist page", "https://www.papermonuments.org/d-lammiehanson"),
        ],
        note="Self-taught visual artist from Harlem, now based in Chicago; professional practice since 1990. Known for the “Barna Black” series — metalpoint drawn over a black surface to render dark skin/natural hair as reflective and noble.",
    )

    DOCKETS_HTML.write_text(text, encoding="utf-8")
    print("Applied bio-batch-5 updates (20 artists).")


if __name__ == "__main__":
    main()
