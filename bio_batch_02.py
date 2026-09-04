#!/usr/bin/env python3
"""Bio-phase batch 2: 25 researched artists (DOCKETS.md alphabetical order,
continuing right after Kajahl Benes) plus 2 quick placeholder entries for
names that were never searchable to begin with ("Unidentified Artist" and
"B.K.", both already flagged unidentifiable by an earlier phase's Notes/
Wikipedia-mentions research) — Paul Stephen Benjamin through
Brett Cook-Dizney."""

from docket_html_utils import DOCKETS_HTML, apply_bio_research, li


def main():
    text = DOCKETS_HTML.read_text(encoding="utf-8")

    # --- two unsearchable placeholders, no web search needed ---
    text = apply_bio_research(
        text, "unidentified-artist-2",
        own_site=[li("Not researchable — the museum lists this entry literally as “Unidentified Artist,” with no name to search.")],
        social_media=[li("Not researchable — no name to search.")],
        bio=[li("Not researchable — no name to search.")],
    )

    text = apply_bio_research(
        text, "b-k",
        own_site=[li("Not researchable as given — the museum records only the initials “B.K.,” with no full name (see this docket's Wikipedia-mentions note for the earlier search attempt).")],
        social_media=[li("Not researchable as given.")],
        bio=[li("Not researchable as given.")],
    )

    text = apply_bio_research(
        text, "paul-stephen",
        own_site=[li("paulstephenbenjamin.com", "https://paulstephenbenjamin.com/")],
        social_media=[li("None confirmed in this pass.")],
        bio=[
            li("Artadia artist page", "https://artadia.org/artist/paul-stephen-benjamin/"),
            li("ARTS ATL profile", "https://www.artsatl.org/atlanta-artist-paul-stephen-benjamin-finds-himself-in-the-midst-of-a-career-moment/"),
        ],
        note="Atlanta-based conceptual artist (video/painting/sculpture meditating on the color black); b. Chicago, BA University of Illinois Urbana-Champaign, MFA Georgia State. This docket has no dates to check against, but the docket slug (“paul-stephen”, not “paul-stephen-benjamin”) is worth a look — may be a truncated slug rather than a different person.",
    )

    text = apply_bio_research(
        text, "leonardo-benzant",
        own_site=[li("leonardobenzant.com (referenced by multiple sources; not independently loaded in this pass)")],
        social_media=[li("None confirmed in this pass.")],
        bio=[
            li("U.S. Department of State — Art in Embassies", "https://art.state.gov/personnel/leonardo_benzant/"),
            li("AFRICANAH.ORG profile", "https://africanah.org/leonardo-benzant/"),
        ],
        note="Confirmed: b. 1972, Brooklyn (Dominican-American, Haitian heritage) — matches this docket's b. 1972 exactly. BFA Pratt Institute (2010); beaded sculpture and painting practice framed as “Urban Shamanism.”",
    )

    text = apply_bio_research(
        text, "bright-bimpong",
        own_site=[li("None found (represented via Saatchi Art marketplace, no personal domain located).")],
        social_media=[li("None found.")],
        bio=[
            li("Bonhams — lot biography", "https://www.bonhams.com/auction/23332/lot/79/bright-bimpong-ghanaian-born-1960-adwoa-585-x-38-x-305cm-23-116-x-14-1516-x-12in/"),
            li("AskArt biography", "https://www.askart.com/artist/Bright_Bimpong/11194554/Bright_Bimpong.aspx"),
        ],
        note="Ghanaian sculptor (not a painter, despite this docket's medium note — worth checking against the museum's actual record); College of Art, Kwame Nkrumah University of Science and Technology, Kumasi; MA sculpture, Rutgers Mason Gross (1995). Public commissions include a bronze for the 1996 Olympics Atlanta face-lift and a piece at the University of Alaska Anchorage.",
    )

    text = apply_bio_research(
        text, "appau-junior-boakye-yiadom",
        own_site=[li("None found — no personal domain located.")],
        social_media=[li("None confirmed in this pass.")],
        bio=[
            li("Thomas Dane Gallery biography", "https://www.thomasdanegallery.com/artists/258-appau-jnr-boakye-yiadom/biography/"),
            li("Jerwood Arts artist page", "https://jerwoodarts.org/artist/appau-junior-boakye-yiadom/"),
        ],
    )

    text = apply_bio_research(
        text, "terry-boddie",
        own_site=[li("terryboddie.com", "https://www.terryboddie.com/about-1")],
        social_media=[li("None confirmed in this pass.")],
        bio=[
            li("Smithsonian American Art Museum artist page", "https://americanart.si.edu/artist/terry-boddie-31755"),
            li("Bennington College faculty page", "https://www.bennington.edu/academics/faculty/terry-boddie"),
        ],
        note="Confirmed: b. 1965, Saint Kitts and Nevis — matches this docket's b. 1965 exactly. BFA NYU Tisch, MFA Hunter College; photographer/multidisciplinary artist on memory, migration, and globalization.",
    )

    text = apply_bio_research(
        text, "andre-bradley",
        own_site=[li("None confirmed in this pass — check Silver Eye Center for Photography or aint-bad.com for a possible link.")],
        social_media=[li("None confirmed in this pass.")],
        bio=[
            li("University of Arkansas news — “School of Art Welcomes Artist Andre Bradley to Campus”", "https://news.uark.edu/articles/70224/school-of-art-welcomes-artist-andre-bradley-to-campus"),
            li("Aint–Bad profile", "https://aint-bad.com/article/2016/02/11/andre-bradley/"),
        ],
        note="Philadelphia-based photographer/publisher (book “Dark Archives”); Hampshire College (James Baldwin Scholar, 2008), MICA, Image Text Ithaca, RISD MFA photography; assistant director of pre-college education, Tyler School of Art. This pass could not independently confirm this docket's b. 1987.",
    )

    text = apply_bio_research(
        text, "john-braithwaite",
        own_site=[li("Not determinable — see this docket's existing Wikipedia-mentions note: 160 fulltext hits, all namesakes, no dates or artworks recorded to narrow on.")],
        social_media=[li("Not determinable, same reason.")],
        bio=[li("None found beyond the museum's own bare listing.")],
    )

    text = apply_bio_research(
        text, "michael-bramwell",
        own_site=[li("None found in this pass.")],
        social_media=[li("None found in this pass.")],
        bio=[
            li("Studio Museum in Harlem artist page", "https://www.studiomuseum.org/artists/michael-bramwell", "collection work: “Cargo (No. 339-401)” (1999, graphite and resin on paper)"),
        ],
        note="Found: American curator and visual artist, b. 1953 — this docket's dates badge currently shows “—” (no dates), so this is new information, not a conflict. Also has a Wikidata item (Q6828797) — worth a follow-up check for a possible missed Wikipedia match.",
    )

    text = apply_bio_research(
        text, "greg-breda",
        own_site=[li("None found — represented by PATRON gallery, Chicago; no personal domain located.")],
        social_media=[li("None confirmed in this pass.")],
        bio=[
            li("Hammer Museum (UCLA) — Made in L.A. 2025 artist page", "https://hammer.ucla.edu/made-la-2025/greg-breda"),
            li("The Art Newspaper profile", "https://www.theartnewspaper.com/2022/01/14/greg-breda-paints-black-cinema-patron-gallery"),
        ],
        note="Confirmed: b. 1959, Los Angeles — matches this docket's b. 1959 exactly. Self-taught painter, intimate portraits on vellum/silken polyester.",
    )

    text = apply_bio_research(
        text, "robert-st-brice",
        own_site=[li("None found — deceased 1973, pre-web Haitian Vodou-priest-turned-painter.")],
        social_media=[li("None found.")],
        bio=[
            li("Nader Haitian Art — artist biography", "https://www.naderhaitianart.com/collections/saint-brice-robert"),
            li("Haitian Art Society — artist page", "https://haitianartsociety.org/st-brice-robert-haitian-1893-1973"),
        ],
        note="Both sources used here repeat the same 1893-vs-1898 birth-year split already flagged in this docket's existing Notes — no new resolution found. Career began in his fifties after American artist Alex H. John introduced his work to DeWitt Peters (Centre d'Art) in 1949; first NY solo show 1960.",
    )

    text = apply_bio_research(
        text, "enick-brig",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("None found — no results under this exact name; possibly a transliteration of a Haitian name not matched by this spelling.")],
    )

    text = apply_bio_research(
        text, "james-andrew-brown",
        own_site=[li("None found in this pass.")],
        social_media=[li("None found in this pass.")],
        bio=[
            li("AskArt biography", "https://www.askart.com/artist/James_Andrew_Brown/131651/James_Andrew_Brown.aspx"),
        ],
        note="Confirmed: b. 1953, based in New Jersey — matches this docket's b. 1953 exactly. Painter/sculptor/installation/performance/video artist; Professor of Art, William Paterson University; 1982-83 Studio Museum in Harlem Artist-in-Residence.",
    )

    text = apply_bio_research(
        text, "charles-r-burwell",
        own_site=[li("None found — represented by Bridgette Mayer Gallery, Philadelphia; no personal domain located.")],
        social_media=[li("None found.")],
        bio=[
            li("The Pew Center for Arts & Heritage — fellow page", "https://www.pewcenterarts.org/fellow/charles-burwell"),
            li("The Philadelphia Inquirer profile", "https://www.inquirer.com/philly/entertainment/arts/20121106_A_private__simple_life__a_bold__cerebral_artist.html"),
        ],
        note="Confirmed: b. 1955, West Philadelphia — matches this docket's b. 1955 exactly. Densely patterned large-scale abstract paintings; Pew Fellow.",
    )

    text = apply_bio_research(
        text, "louis-cameron",
        own_site=[li("louiscameron.com", "https://www.louiscameron.com/")],
        social_media=[li("Instagram: @_louiscameron_", "https://www.instagram.com/_louiscameron_/", "1,768 followers")],
        bio=[
            li("Contemporary Art Museum St. Louis artist page", "https://camstl.org/exhibitions/louis-cameron/"),
            li("Own-site bio", "https://www.louiscameron.com/bio"),
        ],
        note="Confirmed: b. 1973, based in Berlin — matches this docket's b. 1973 exactly.",
    )

    text = apply_bio_research(
        text, "benjamin-e-campbell",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("None found — no results under this exact name distinguishable from other Campbell painters; this docket has no medium or location to narrow the search on.")],
    )

    text = apply_bio_research(
        text, "juan-cash",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("None found beyond the museum's own bare listing — consistent with this docket's existing Wikipedia-mentions note (0 article hits for the name).")],
    )

    text = apply_bio_research(
        text, "colin-chase",
        own_site=[li("None found — represented by June Kelly Gallery; no personal domain located (deceased 2022).")],
        social_media=[li("None found.")],
        bio=[
            li("The New York Times (Legacy.com) obituary", "https://www.legacy.com/us/obituaries/nytimes/name/colin-chase-obituary?id=34299627"),
            li("June Kelly Gallery — artist bio", "http://www.junekellygallery.com/chase/chasebio.htm"),
        ],
    )

    text = apply_bio_research(
        text, "wesley-clark",
        own_site=[li("None found for the 1938–2021 subject of this docket — every search surfaces a different, unrelated living Wesley Clark (b. 1979, Washington DC/Hyattsville MD, nkondi-influenced assemblage artist).")],
        social_media=[li("None found for this docket's subject, same reason.")],
        bio=[li("None found for this docket's subject — see this docket's existing Notes for the b. 1979 namesake's ‘Doing for Self’ Nkondi piece, already flagged there as not fitting this docket's 1938–2021 dates.")],
    )

    text = apply_bio_research(
        text, "cameron-clayborn",
        own_site=[li("None found — represented by Simone Subal Gallery; no personal domain located.")],
        social_media=[li("None confirmed in this pass.")],
        bio=[
            li("Whitney Museum of American Art artist page", "https://whitney.org/artists/21555"),
            li("Simone Subal Gallery artist page", "https://simonesubal.com/artists/cameron-clayborn/"),
        ],
        note="Confirmed: b. 1992, Pine Bluff, AR, raised Memphis TN, based New Haven CT — matches this docket's b. 1992 exactly. 2021 Baloise Art Prize; work in the Detroit Institute of Arts and Whitney Museum collections.",
    )

    text = apply_bio_research(
        text, "taha-clayton",
        own_site=[li("None found — check Instagram/Facebook links below.")],
        social_media=[
            li("Instagram: @tahaclayton", "https://www.instagram.com/tahaclayton/"),
            li("Facebook: Taha Clayton Art", "https://www.facebook.com/tahaclaytonart/"),
        ],
        bio=[
            li("New American Paintings artist page", "https://www.newamericanpaintings.com/artists/taha-clayton"),
            li("Fine Art Connoisseur profile", "https://fineartconnoisseur.com/2020/10/approaching-contemporary-realism-as-a-storyteller/"),
        ],
        note="Born Houston, TX, raised Toronto, ON, based Brooklyn — this docket has no dates to check against. Self-taught photo-realistic portrait painter; a work was included in the 2024 Lunar Codex time capsule.",
    )

    text = apply_bio_research(
        text, "mike-cloud",
        own_site=[li("None found — represented by Thomas Erben Gallery and Ceysson & Bénétière; no personal domain located.")],
        social_media=[li("None found in this pass.")],
        bio=[
            li("Ocula artist page", "https://ocula.com/artists/mike-cloud/"),
            li("MCA Chicago artist page", "https://mcachicago.org/art-artists/artists/mike-cloud/"),
        ],
        note="Confirmed: b. 1974 — matches this docket's b. 1974 exactly. MFA Yale, BFA University of Illinois-Chicago; systematic/mathematical approach to painting with collaged material.",
    )

    text = apply_bio_research(
        text, "derrick-alexis-coard",
        own_site=[li("None found (deceased 2017) — represented by Salon 94.")],
        social_media=[li("None found.")],
        bio=[
            li("Salon 94 artist page", "https://salon94.com/artists/derrick-alexis-coard/"),
            li("Wallpaper* — review of “I Am that I Am”", "https://www.wallpaper.com/art/exhibitions-shows/derrick-alexis-coard-salon-94-new-york"),
        ],
        note="This pass's sources consistently give 1981–2017 — corroborating the earlier-flagged birth-year conflict (this docket says b. 1961; Salon 94/Ocula and others say b. 1981) rather than resolving it. Brooklyn-based, affiliated with the Healing Arts Initiative (H.A.I.); portraits of bearded Black men made while living with schizoaffective disorder.",
    )

    text = apply_bio_research(
        text, "king-cobra",
        own_site=[li("doreengarner.com", "http://www.doreengarner.com/")],
        social_media=[li("None confirmed in this pass.")],
        bio=[
            li("Art21 artist page", "https://art21.org/artist/king-cobra/"),
            li("Daily Art Magazine — “Doreen Garner: The Artist Behind KING COBRA and Body Horror Sculptures”", "https://www.dailyartmagazine.com/doreen-garner/"),
        ],
    )

    text = apply_bio_research(
        text, "brett-cook",
        own_site=[li("None found under this shortened name — see brett-cook-dizney's docket for an (outdated) personal-site link found under his earlier name.")],
        social_media=[li("Instagram: @brettcookstudio", "https://www.instagram.com/brettcookstudio/?hl=en")],
        bio=[
            li("KQED — “Brett Cook Reflects on 30 Years of Socially Conscious Art”", "https://www.kqed.org/arts/13928948/brett-cook-reflects-on-30-years-of-socially-conscious-art"),
            li("United States Artists profile", "https://www.unitedstatesartists.org/artists/brett-cook"),
        ],
        note="This pass reinforces the existing probable-duplicate flag with brett-cook-dizney: identical tagger-to-muralist-to-multimedia biography, Bay Area base, and a Studio Museum in Harlem collection tie in both. Now Youth Speaks/California Arts Council Legacy Artist Fellow.",
    )

    text = apply_bio_research(
        text, "brett-cook-dizney",
        own_site=[li("A 2012-era link (brett-cook.com) turned up but wasn't verified live in this pass — likely stale; check brett-cook's docket for a current Instagram instead.")],
        social_media=[li("None confirmed live in this pass — see brett-cook's docket for a current handle (@brettcookstudio), likely the same person's present-day account.")],
        bio=[
            li("Artnet biography", "https://www.artnet.com/artists/brett-cook-dizney/biography"),
            li("Wikidata item", "https://www.wikidata.org/wiki/Q28865190"),
        ],
        note="Confirmed: b. 1968, San Francisco — matches this docket's b. 1968 exactly. UC Berkeley; 1997-98 Studio Museum in Harlem Artist-in-Residence (a direct institutional tie, matching this docket's existing note). Reinforces the probable-duplicate flag with brett-cook — same biography under an earlier, longer name.",
    )

    DOCKETS_HTML.write_text(text, encoding="utf-8")
    print("Applied bio-batch-2 updates (27 artists: 25 researched + 2 quick placeholders).")


if __name__ == "__main__":
    main()
