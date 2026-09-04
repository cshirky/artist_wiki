#!/usr/bin/env python3
"""Bio-phase batch 3: 50 artists, DOCKETS.md alphabetical order continuing
right after Brett Cook-Dizney — Hervé Cortinat through Fred Holland."""

from docket_html_utils import DOCKETS_HTML, apply_bio_research, li


def main():
    text = DOCKETS_HTML.read_text(encoding="utf-8")

    text = apply_bio_research(
        text, "herv%C3%A9-cortinat",
        own_site=[li("hervecortinat.com", "https://www.hervecortinat.com/")],
        social_media=[li("Instagram: @herve_cortinat_photo", "https://www.instagram.com/herve_cortinat_photo/", "230 followers")],
        bio=[li("Portfolio site", "https://herve-cortinat.book.fr/")],
        note="Paris-based reportage photographer. This docket has no dates to check against, and this is a common-enough French name that identity should be treated as provisional.",
    )

    text = apply_bio_research(
        text, "kyrae-cowan",
        own_site=[li("None found under “Kyrae Cowan” specifically — see Notes: he now appears to work under the name “Kyrae Dawaun.”")],
        social_media=[li("None confirmed in this pass.")],
        bio=[
            li("Hamiltonian Artists artist page", "https://www.hamiltonianartists.org/artists1/kyrae-dawaun"),
            li("BmoreArt — “Art AND: Kyrae Dawaun”", "https://bmoreart.com/2023/03/art-and-kyrae-dawaun.html"),
        ],
        note="Apparent name change: recent sources (2021-23 Hamiltonian Fellowship onward) consistently use “Kyrae Dawaun” rather than “Kyrae Cowan” — the existing Notes' identification (Hamiltonian Fellow, organic pigments) still checks out, but worth flagging that his current working name differs from this docket's.",
    )

    text = apply_bio_research(
        text, "brandon-coley-cox",
        own_site=[li("None found in this pass.")],
        social_media=[li("X (Twitter): @bcoxart", "https://x.com/bcoxart?lang=en")],
        bio=[
            li("Grant Wood Art Colony fellow page", "https://grantwood.uiowa.edu/fellows/brandon-coley-cox"),
            li("Long Road Projects artist page", "http://longroadprojects.com/brandon-coley-cox"),
        ],
        note="Confirmed: b. 1985, Brooklyn-based — matches this docket's b. 1985 exactly. MFA Yale; makes paper embedded with metal, meteorites, powdered tires, and other found materials.",
    )

    text = apply_bio_research(
        text, "russell-craig",
        own_site=[li("None found in this pass.")],
        social_media=[li("None confirmed in this pass.")],
        bio=[
            li("Mural Arts Philadelphia artist page", "https://muralarts.org/artists/russell-craig/"),
            li("PhillyVoice profile", "https://www.phillyvoice.com/russell-craig-incarcerated-artist-philly-mural-arts/"),
        ],
        note="Philadelphia-based self-taught painter, formerly incarcerated; co-founder of Right of Return USA (fellowship for formerly incarcerated artists); work in the Brooklyn Museum's permanent collection. This docket has no dates to check against.",
    )

    text = apply_bio_research(
        text, "leonard-daley",
        own_site=[li("None found — deceased 2006, self-taught Jamaican intuitive painter.")],
        social_media=[li("None found.")],
        bio=[
            li("National Gallery of Jamaica — artist page", "https://nationalgalleryofjamaica.wordpress.com/2010/03/12/leonard-daley-1930-2006/"),
            li("Hyperallergic — “Bold Spirits: The Jamaican Intuitives Ras Dizzy and Leonard Daley”", "https://hyperallergic.com/bold-spirits-the-jamaican-intuitives-ras-dizzy-and-leonard-daley/"),
        ],
    )

    text = apply_bio_research(
        text, "andrews-ofori-danso",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[
            li("Indigo Arts — Ghanaian artists gallery page", "https://indigoarts.com/artists/ghanaian-artists-various"),
        ],
        note="Accra, Ghana-based painter; thin web presence beyond gallery/museum listings. This docket has no dates to check against.",
    )

    text = apply_bio_research(
        text, "pat-davis",
        own_site=[li("None found (this identification is itself provisional — see Notes).")],
        social_media=[li("None found.")],
        bio=[
            li("Buffalo AKG Art Museum — “We Wanted a Revolution” exhibition blog", "https://buffaloakg.org/blog/exhibition-spotlight-dindga-mccannon-and-%E2%80%9Cwhere-we-%E2%80%9D-black-women-artists-we-wanted-revolution"),
            li("California African American Museum (via X/Twitter) — “Where We At” Black Women Artists, 1980 photo caption", "https://x.com/CAAMinLA/status/949425982145839104"),
        ],
        note="Corroborates (doesn't fully confirm) the existing Notes: a Pat Davis, American, 1943–2017, appears in the 1980 “Where We At” Black Women Artists group photo alongside Dindga McCannon and others — consistent with this docket's existing Wikipedia-mentions note inferring WWA membership from context. Still no independent source directly ties this Pat Davis to the museum's own “Jamaican Sunset” (1976) credit.",
    )

    text = apply_bio_research(
        text, "walter-davis",
        own_site=[li("None found — deceased 2001.")],
        social_media=[li("None found.")],
        bio=[
            li("Studio Museum in Harlem artist page", "https://www.studiomuseum.org/artists/walter-davis", "“Bird Flight” (1979) and “Black Bird Totem” (1970) in the museum's collection"),
        ],
    )

    text = apply_bio_research(
        text, "c-daniel-dawson",
        own_site=[li("None found.")],
        social_media=[li("None confirmed in this pass.")],
        bio=[
            li("PEN America profile", "https://pen.org/profile/c-danny-dawson/"),
            li("Columbia University African American and African Diaspora Studies Department page", "https://afamstudies.columbia.edu/content/c-daniel-dawson"),
        ],
        note="Reinforces the existing Notes: photographer/filmmaker/curator/scholar; curated “Harlem Heyday: The Photographs of James Van Der Zee” and “The Sound I Saw: The Jazz Photographs of Roy DeCarava”; also Director of Special Projects at the Caribbean Cultural Center and Curatorial Consultant/Director of Education at the Museum for African Art.",
    )

    text = apply_bio_research(
        text, "t-j-dedeaux-norris",
        own_site=[li("mekajean.com")],
        social_media=[li("Instagram: @tj_dedeaux_norris", "https://www.instagram.com/tj_dedeaux_norris/")],
        bio=[
            li("Ocula artist page", "https://ocula.com/artists/tj-dedeaux-norris/"),
            li("MacDowell artist page", "https://www.macdowell.org/artists/tameka-jenean-norris"),
        ],
        note="Also works/performs under the names Tameka Norris and Meka Jean. This docket's existing Notes flag a possible Wikipedia article filed under a different name — worth checking “Tameka Norris” (which does have a Wikipedia article per this pass's search) against that lead directly.",
    )

    text = apply_bio_research(
        text, "karoly-demeter",
        own_site=[li("None found — deceased 1983.")],
        social_media=[li("None found.")],
        bio=[li("Wikidata item", "https://www.wikidata.org/wiki/Q20479573")],
        note="This pass could not independently verify the 1892–1983 dates or find substantive biographical narrative beyond the existing Notes' Kieselbach Gallery citation and a bare Wikidata item — identity remains only as solid as that one prior source.",
    )

    text = apply_bio_research(
        text, "james-denmark",
        own_site=[li("None found in this pass.")],
        social_media=[li("None confirmed in this pass.")],
        bio=[
            li("U.S. Department of State — Art in Embassies", "https://art.state.gov/personnel/james_denmark/"),
            li("AskArt biography", "https://www.askart.com/bio/James_Denmark/5013889/James_Denmark"),
        ],
        note="Confirms and extends the existing note: BA Florida A&M, MFA Pratt Institute (1976); collage/watercolor/charcoal practice influenced by Norman Lewis, Romare Bearden, Jacob Lawrence, and Ernest Crichlow at Pratt; over 60 solo shows; work in the Metropolitan Museum.",
    )

    text = apply_bio_research(
        text, "joseph-a-depace",
        own_site=[li("Not determinable — see Notes.")],
        social_media=[li("Not determinable.")],
        bio=[li("None found distinguishing this docket's artist from an architect of the same name who collaborated with Houston Conwill and Estella Conwill Majozo on a 1980s-90s NYC project — may or may not be the same person; this docket has no dates or medium to confirm against.")],
    )

    text = apply_bio_research(
        text, "delphine-desane",
        own_site=[li("None confirmed in this pass — check her Instagram (linked in gallery bios but not independently verified here).")],
        social_media=[li("Active on Instagram (specific handle not resolved in this pass — her work was discovered there by Vogue Italia's creative director).")],
        bio=[
            li("Artnet News — “On the Heels of a 'Vogue' Cover, Painter Delphine Desane Talks About What It's Like to Breakthrough From Stylist to Art Star”", "https://news.artnet.com/art-world/delphine-desane-1916431"),
            li("Luce Gallery artist page", "https://www.lucegallery.com/artisti/delphine-desane"),
        ],
        note="Confirmed: b. 1988, Paris, based Brooklyn — matches this docket's b. 1988 exactly. January 2020 Vogue Italia cover; portraiture on motherhood/Black womanhood.",
    )

    text = apply_bio_research(
        text, "modou-dieng",
        own_site=[li("None found — no personal domain located.")],
        social_media=[li("None confirmed in this pass.")],
        bio=[
            li("terremoto.mx contributor page", "https://terremoto.mx/en/colaborador/modou-dieng/"),
            li("193 Gallery artist page", "https://www.193gallery.com/artists/62-modou-dieng-yacine/"),
        ],
        note="Now generally credited as “Modou Dieng Yacine.” Confirmed: b. 1970, Saint-Louis, Senegal — matches this docket's b. 1970 exactly. MFA San Francisco Art Institute; curator (Blackpuffin, Chicago) as well as multidisciplinary artist.",
    )

    text = apply_bio_research(
        text, "vincent-s-dillard",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("None found beyond the museum's own bare listing.")],
    )

    text = apply_bio_research(
        text, "john-dowell",
        own_site=[li("johndowell.com", "https://johndowell.com/")],
        social_media=[li("None confirmed in this pass.")],
        bio=[
            li("Wikipedia — John E. Dowell Jr.", "https://en.wikipedia.org/wiki/John_E._Dowell_Jr."),
            li("Philadelphia Museum of Art collection page", "https://philamuseum.org/collection/object/92625"),
        ],
        note="IMPORTANT: this artist has his own Wikipedia article — John E. Dowell Jr. (b. 1941), matching this docket's b. 1941 exactly, first Black artist to complete master printer training at Tamarind Lithography Workshop, professor of printmaking at Tyler School of Art/Temple. This docket's premise (no Wikipedia article) is wrong — flagging for MANUAL_WIKI_MATCHES / ARTIST_ERRATA, same as the james-h-karales/murray-de-pillars/james-son-ford-thomas pattern from the gallery/press phase.",
    )

    text = apply_bio_research(
        text, "deshawn-dumas",
        own_site=[li("None confirmed in this pass — check Instagram linked from his gallery (Ethan Cohen).")],
        social_media=[li("Active on Instagram per his gallery's site (specific handle not resolved in this pass).")],
        bio=[
            li("Ethan Cohen Gallery artist overview", "https://www.ecfa.com/artists/70-deshawn-dumas/overview/"),
            li("Harvey B. Gantt Center artist page", "https://www.ganttcenter.org/exhibitions/artists/deshawn-dumas/"),
        ],
        note="Confirmed: b. 1985 — matches this docket's b. 1985 exactly. MA Fine Art/History of Art and Design, Pratt Institute; wall works from chain-link fence, steel, spray paint, plexiglass.",
    )

    text = apply_bio_research(
        text, "delano-dunn",
        own_site=[li("None confirmed in this pass.")],
        social_media=[li("Instagram: @delanodunn", "https://www.instagram.com/delanodunn/", "2,557 followers")],
        bio=[
            li("Lesley Heller Gallery bio", "https://www.lesleyheller.com/artists/delano-dunn/bio"),
            li("School of the Art Institute of Chicago faculty page", "https://www.saic.edu/profiles/faculty/delano-dunn"),
        ],
        note="Confirmed: b. 1978, Los Angeles — matches this docket's b. 1978 exactly.",
    )

    text = apply_bio_research(
        text, "andile-dyalvane",
        own_site=[li("imisoceramics.co.za", "https://imisoceramics.co.za/about-andile/")],
        social_media=[li("None confirmed in this pass.")],
        bio=[
            li("Southern Guild artist page", "https://southernguild.com/artists/andile-dyalvane"),
            li("Friedman Benda artist page", "https://www.friedmanbenda.com/artists/andile-dyalvane/"),
        ],
        note="Confirmed: b. 1978, Ngobozana, Eastern Cape, South Africa — matches this docket's b. 1978 exactly. Co-founded Imiso Ceramics (2005) with Zizipho Poswa; work in the Metropolitan Museum, Vitra Design Museum, and Iziko South African National Gallery.",
    )

    text = apply_bio_research(
        text, "touhami-ennadre",
        own_site=[li("None confirmed in this pass.")],
        social_media=[
            li("Facebook", "https://www.facebook.com/touhami.ennadre/about/"),
            li("Flickr — Touhami Ennadre Pool", "https://www.flickr.com/groups/touhamiennadre/?rb=1"),
        ],
        bio=[
            li("International Center of Photography — constituent page", "https://www.icp.org/browse/archive/constituents/touhami-ennadre"),
            li("Hespress (Morocco) profile", "https://en.hespress.com/51247-black-white-and-human-photographer-touhami-ennadre-on-his-lifes-work-quest-to-give-back.html"),
        ],
        note="Confirmed: b. 1953, Casablanca, Morocco, based Paris — matches this docket's b. 1953 exactly. Chevalier des Arts et des Lettres; monochrome photography using Japanese organic paper.",
    )

    text = apply_bio_research(
        text, "mel-ettrick",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("None found beyond the museum's own bare listing.")],
    )

    text = apply_bio_research(
        text, "jose-a-figueroa",
        own_site=[li("None found — no personal domain located.")],
        social_media=[li("None found.")],
        bio=[
            li("International Center of Photography — constituent page", "https://www.icp.org/browse/archive/constituents/jos%C3%A9-a-figueroa"),
            li("North Dakota Museum of Art artist page", "https://ndmoa.com/2001/03/jose-alberto-figueroa/"),
        ],
        note="Confirmed: b. 1946, Havana — matches this docket's b. 1946 exactly. Assistant/student of Alberto Korda (the Che Guevara photographer); photo-reporter for Cuba International magazine, 1968-76; book “Cuban Self-Portrait” (1964-2009).",
    )

    text = apply_bio_research(
        text, "kohshin-finley",
        own_site=[li("kohshinfinley.com", "https://www.kohshinfinley.com/")],
        social_media=[li("Instagram: @kohshinfinley", "https://www.instagram.com/kohshinfinley/")],
        bio=[
            li("Own-site artist statement", "https://www.kohshinfinley.com/statement"),
            li("Majestic Journal profile", "https://www.majesticjournal.com/kohshin-finley"),
        ],
        note="LA-based, Black-Mexican, BFA Otis College of Art and Design; large-scale oil portraits of friends/community, preceded by poems he writes about each subject. This docket has no dates to check against.",
    )

    text = apply_bio_research(
        text, "david-fludd",
        own_site=[li("None found under his own name — see Instagram.")],
        social_media=[li("Instagram: @studiofludd", "https://www.instagram.com/studiofludd/", "8,869 followers")],
        bio=[
            li("MacDowell artist page", "https://www.macdowell.org/artists/david-fludd"),
            li("Petrucci Family Foundation Collection overview", "https://www.petruccifamilyfoundation.org/artists/78-david-fludd/overview/"),
        ],
        note="Confirmed: b. 1965, New York City — matches this docket's b. 1965 exactly, and this docket's existing note about a Studio Museum in Harlem AIR tie is corroborated (1992 AIR). BA Morehouse (1987), MFA Yale (1991); 1998 Solomon Guggenheim Fellow.",
    )

    text = apply_bio_research(
        text, "shaunté-gates",
        own_site=[li("shauntegates.com", "https://www.shauntegates.com/")],
        social_media=[li("Instagram: @studio.gates", "https://www.instagram.com/studio.gates/", "4,377 followers")],
        bio=[
            li("Sperone Westwater artist page", "https://www.speronewestwater.com/artists/shaunte-gates"),
            li("Rush Philanthropic Arts Foundation artist page", "https://rushphilanthropic.org/artist/shaunte-gates/"),
        ],
        note="Washington, DC-born and -based; featured in the Smithsonian's traveling exhibition “Men of Change” (2019-23); 2022 Louis Comfort Tiffany Biennial Grant. This docket has no dates to check against.",
    )

    text = apply_bio_research(
        text, "buraimoh-gbadamosi",
        own_site=[li("None found — deceased; Osogbo-movement sculptor with minimal web presence beyond institutional pages.")],
        social_media=[li("None found.")],
        bio=[
            li("Google Arts & Culture — “From Tailor to Outstanding Sculptor: Buraimoh Gbadamosi”", "https://artsandculture.google.com/story/from-tailor-to-outstanding-sculptor-buraimoh-gbadamosi-the-osun-osogbo-grove/-gWRgAa3RXdtaw?hl=en"),
            li("Smithsonian National Museum of African Art — Oshogbo exhibition artist page", "https://africa.si.edu/exhibits/oshogbo/gbad_B.htm"),
        ],
        note="This pass's Google Arts & Culture source independently corroborates the existing birth-year-conflict note (b. 1936, not this docket's 1925) — a former carpenter recruited by Susanne Wenger to carve for the Osun-Osogbo shrines, known for stone/wood “Kiliwi” spirit figures. Not to be confused with the separate, better-known Osogbo artist Jimoh Buraimoh (b. 1943) — a different person despite the similar name.",
    )

    text = apply_bio_research(
        text, "justin-georges",
        own_site=[li("None found — deceased-era (1971-72 AIR) artist, no web presence beyond the museum.")],
        social_media=[li("None found.")],
        bio=[
            li("Studio Museum in Harlem artist page", "https://www.studiomuseum.org/artists/justin-georges", "1971-72 Artist-in-Residence; 1972 silver print gift to the museum"),
        ],
        note="See also the separate justine-georges docket — searches for “Justine Georges” return only this artist's (“Justin George”) museum page, with no independent trace of a distinct “Justine Georges.” Possible duplicate/misspelling pair, flagging rather than merging.",
    )

    text = apply_bio_research(
        text, "rennie-george",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[
            li("Studio Museum in Harlem — “From the Studio: Fifty-Eight Years of Artists in Residence”", "https://www.studiomuseum.org/exhibitions/artist-in-residence-alumni-installation", "listed as a distinct AIR alumnus, separate from Justin George"),
        ],
        note="Confirmed as a genuinely separate person from justin-georges/justine-georges — both names appear independently in the museum's own AIR alumni list.",
    )

    text = apply_bio_research(
        text, "justine-georges",
        own_site=[li("None found — see Notes; this may be a duplicate or misspelling of justin-georges rather than an independently confirmable identity.")],
        social_media=[li("None found.")],
        bio=[li("Every search for “Justine Georges” resolves back to the museum's page for “Justin George” (justin-georges) — no independent trace of a distinct Justine Georges found.")],
        note="Flagging as a probable duplicate-name pair with justin-georges (not merged here — that's a separate cleanup decision per this project's Docket workflow).",
    )

    text = apply_bio_research(
        text, "paul-giovanopoulos",
        own_site=[li("None found — no personal domain located.")],
        social_media=[li("None found.")],
        bio=[
            li("Artnet biography", "https://www.artnet.com/artists/paul-giovanopoulos/biography"),
            li("Hellenic Diaspora portfolio page", "https://www.hellenicdiaspora.org/home/en/portfolio-category_cat/paul-giovanopoulos/"),
        ],
        note="Confirms the existing note: b. November 11, 1939, Kastoria, Greece — matches this docket's b. 1939 exactly. US citizen since 1961; NYU/SVA/Parsons/Pratt; work collected by Steve Wynn, James Cameron, Sylvester Stallone, Michael Bloomberg among others.",
    )

    text = apply_bio_research(
        text, "simon-gouverneur",
        own_site=[li("None found — deceased 1990.")],
        social_media=[li("None found.")],
        bio=[
            li("Smithsonian American Art Museum artist page", "https://americanart.si.edu/artist/simon-gouverneur-32152"),
            li("National Gallery of Art artist page", "https://www.nga.gov/artists/42660-simon-gouverneur"),
        ],
        note="Confirms the existing note: b. 1934, the Bronx, d. 1990, Washington DC — matches this docket's 1934–1990 exactly. Studied in Madrid and Rome; obsessive, encoded abstract compositions on language/mysticism; work in the Corcoran Gallery and museums in Caracas and Cali.",
    )

    text = apply_bio_research(
        text, "cameron-granger",
        own_site=[li("None confirmed in this pass.")],
        social_media=[li("None confirmed in this pass.")],
        bio=[
            li("Queens Museum — “Cameron A. Granger: 9999”", "https://queensmuseum.org/exhibition/cameron-a-granger-9999/"),
            li("Culture Type — 2021-22 Studio Museum AIR announcement", "https://www.culturetype.com/2021/10/20/studio-museum-in-harlem-names-2021-22-artists-in-residence-cameron-granger-jacob-mason-macklin-and-qualeasha-wood/"),
        ],
        note="Confirms the existing note: b. 1993, Cleveland, OH; video artist. “Before I Let Go” won Best Experimental Film and the Audience Award at the 2023 BlackStar Film Festival.",
    )

    text = apply_bio_research(
        text, "ray-grist",
        own_site=[li("raygrist.com", "https://raygrist.com/bio")],
        social_media=[li("None confirmed in this pass.")],
        bio=[
            li("Columbia Academic Commons — “Ray Grist: Catalog of Works”", "https://academiccommons.columbia.edu/doi/10.7916/D8FJ2G3G"),
            li("The Burgess Fine Arts Collection artist page", "http://www.burgessfinearts.com/grist.html"),
        ],
        note="Confirms and extends the existing note (Bob Blackburn Printmaking Workshop, 1969-70 first exhibitions at the Studio Museum in Harlem and Cinque Gallery): also studied 13 years under master printmaker Mohammad Khalil; Editor-in-Chief/Publisher/Art Director of JUMP magazine; wrote/directed/produced a 2010 documentary on painter Jay Milder.",
    )

    text = apply_bio_research(
        text, "alteronce-gumby",
        own_site=[li("alteroncegumby.com", "https://www.alteroncegumby.com/about")],
        social_media=[li("Instagram: @alteroncegumby", "https://www.instagram.com/alteroncegumby/?hl=en")],
        bio=[
            li("The Creative Independent interview", "https://thecreativeindependent.com/people/painter-and-installation-artist-alteronce-gumby-on-discovering-what-excites-you/"),
            li("Nicola Vassell Gallery artist page", "https://www.nicolavassell.com/artists/54-alteronce-gumby/"),
        ],
        note="Confirmed: b. 1985, Harrisburg, PA — matches this docket's b. 1985 exactly. MFA Yale (Robert Reed Memorial Scholarship), BFA Hunter College; “tonal paintings” exploring color theory, cosmology, and astrophysics; directed the documentary “COLOR.”",
    )

    text = apply_bio_research(
        text, "roy-gumpel",
        own_site=[li("roygumpelphotography.virb.com", "http://roygumpelphotography.virb.com/")],
        social_media=[li("Instagram: @roygumpelphotos", "https://www.instagram.com/roygumpelphotos/")],
        bio=[
            li("Chronogram — “Parting Shot: Roy Gumpel”", "https://www.chronogram.com/arts/parting-shot-roy-gumpel-2214730/"),
            li("The Sun Magazine — contributor page", "https://www.thesunmagazine.org/authors/10753-roy-gumpel"),
        ],
        note="Confirmed: b. 1956, Port Chester, NY — matches this docket's b. 1956 exactly. Photographer since 1972; hosted a National Geographic Explorer documentary on Route 66 (2008) based on his own photographs.",
    )

    text = apply_bio_research(
        text, "chase-hall",
        own_site=[li("None confirmed in this pass — check galleries below.")],
        social_media=[li("None confirmed in this pass.")],
        bio=[
            li("David Kordansky Gallery artist page", "https://www.davidkordanskygallery.com/artist/chase-hall"),
            li("Nicola Vassell Gallery artist page", "https://www.nicolavassell.com/artists/44-chase-hall/"),
        ],
        note="Confirms the existing note: b. 1993, St. Paul, MN. Paints on raw cotton canvas, engaging his biracial heritage and the history of cotton.",
    )

    text = apply_bio_research(
        text, "russell-hamilton",
        own_site=[li("None found in this pass.")],
        social_media=[li("None found in this pass.")],
        bio=[
            li("Minneapolis College of Art and Design faculty page", "https://www.mcad.edu/faculty/russell-hamilton"),
            li("Studio Museum in Harlem artist page", "https://www.studiomuseum.org/artists/russell-hamilton"),
        ],
        note="Reinforces the existing split with russell-m-hamilton: this pass independently confirms an MFA-sculptor Russell Hamilton (BA comparative politics, U Minnesota; MFA sculpture, U Washington Seattle), 1993 Studio Museum AIR, now MCAD associate professor — consistent with (not contradicting) the earlier split reasoning based on medium. Still no dates in this docket to fully pin the split down.",
    )

    text = apply_bio_research(
        text, "russell-m-hamilton",
        own_site=[li("None found — deceased 2014.")],
        social_media=[li("None found.")],
        bio=[
            li("Albuquerque Journal — “Artist and 'Local Treasure' Russell Hamilton dies at 64”", "https://www.abqjournal.com/489618/artist-and-local-treasure-russell-hamilton-dies-at-64.html"),
        ],
        note="Reinforces the existing tentative split with russell-hamilton: this pass independently confirms a Tamarind Institute-trained master printmaker Russell Hamilton (1950–2014), from the Springfield, MO area, co-founder of Exhibit 208 Gallery in Albuquerque, named a “Local Treasure” by Matrix Fine Art (2009) — consistent with the Work on Paper medium already used to justify keeping this as a separate docket from russell-hamilton.",
    )

    text = apply_bio_research(
        text, "walter-lobyn-hamilton",
        own_site=[li("vinylrecordartist.com", "https://vinylrecordartist.com/")],
        social_media=[li("Facebook: “Lobyn Hamilton: Vinyl Record Artist”", "https://www.facebook.com/p/Lobyn-Hamilton-Vinyl-Record-Artist-100069118883244/")],
        bio=[
            li("Indianapolis Business Journal — “Vinyl record artist Lobyn Hamilton taking a spin at Newfields”", "https://www.ibj.com/articles/vinyl-record-artist-lobyn-hamilton-taking-a-spin-at-newfields"),
            li("IRAAA — “Making Art of Song”", "http://iraaa.museum.hamptonu.edu/page/Making-Art-of-Song"),
        ],
        note="Self-taught, Indianapolis-based; makes portraits (Malcolm X, Lauryn Hill, Gil Scott-Heron, Bob Dylan) from deconstructed vinyl records/album covers, from a 30,000-LP personal collection; covered in The New Yorker, Complex, and the Chicago Tribune, and featured on FOX's Empire. This docket has no dates to check against.",
    )

    text = apply_bio_research(
        text, "ranu-harding",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("None found — no results distinguishable from other artists named Harding; this docket has no medium or location to narrow the search on.")],
    )

    text = apply_bio_research(
        text, "kay-hassan",
        own_site=[li("None found — no personal domain located.")],
        social_media=[li("None found.")],
        bio=[
            li("South African History Online — biography", "https://sahistory.org.za/people/kay-hassan"),
            li("Jack Shainman Gallery artist page", "https://www.jackshainman.com/artists/kay-hassan/"),
        ],
        note="Confirms the existing note: b. 1956, Johannesburg. Large-scale “constructions” of torn/reconfigured billboard-poster paper; themes of migration, dispossession, and urban life.",
    )

    text = apply_bio_research(
        text, "rosalyn-hawthorne",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("None found beyond the museum's own bare listing.")],
    )

    text = apply_bio_research(
        text, "frederick-hayes",
        own_site=[li("None confirmed in this pass.")],
        social_media=[li("None confirmed in this pass.")],
        bio=[
            li("High Museum of Art (Atlanta BMA) artist page", "https://www.artsbma.org/artist/frederick-hayes-american-born-1955/"),
            li("Highbrow Magazine profile", "https://www.highbrowmagazine.com/10432-artist-frederick-hayes-sheds-light-human-condition-new-exhibit"),
        ],
        note="Confirms the existing note: b. 1955, Atlanta, based Brooklyn. San Francisco Art Institute, studied under Robert Colescott, Julius Hatofsky, Richard Berger. Represented by Peg Alston Fine Arts, Jeff Bailey Gallery, and Patricia Sweetow Gallery.",
    )

    text = apply_bio_research(
        text, "gregory-henry",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[
            li("Studio Museum in Harlem artist page", "https://www.studiomuseum.org/artists/gregory-henry", "“Bird C” (1992, steel and wood) in the museum's collection"),
        ],
        note="Work also held by the Corcoran Gallery, the Harriet Tubman Museum (Atlanta), Ronald Reagan International Airport, Artscape (Baltimore), the Kansas African American Museum (Wichita), and the Kennedy Museum of Art (Ohio University). This docket has no dates to check against.",
    )

    text = apply_bio_research(
        text, "stephanie-hill",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("None found beyond the museum's own bare listing — a general Studio Museum AIR-program connection surfaced in search but couldn't be traced to a specific citation naming this artist, so it isn't asserted here as confirmed.")],
    )

    text = apply_bio_research(
        text, "arnold-c-hinton",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[
            li("Studio Museum in Harlem collection page", "https://www.studiomuseum.org/artists/arnold-c-hinton", "“Sack of Salt” (1992, digital print), bequest of Peggy Cooper Cafritz"),
        ],
        note="Confirms this docket's b. 1940 (matches exactly) but adds nothing beyond the museum's own collection record.",
    )

    text = apply_bio_research(
        text, "wayne-hodge",
        own_site=[li("wayne-hodge.com", "https://wayne-hodge.com/home.html")],
        social_media=[li("Instagram: @wayne.hodge.165", "https://www.instagram.com/wayne.hodge.165/", "403 followers")],
        bio=[
            li("Smack Mellon artist page", "https://www.smackmellon.org/artist/wayne-hodge/"),
            li("YBCA artist page", "https://ybca.org/artist/wayne-hodge/"),
        ],
        note="BFA Virginia Commonwealth University (1998), MFA Rutgers (2001); Whitney Independent Study Program and Skowhegan alum; collage/performance/photography on history, media, and race. Included in “The Bearden Project” at the Studio Museum in Harlem (2011) — a direct institutional tie. This docket has no dates to check against.",
    )

    text = apply_bio_research(
        text, "reggie-burrows-hodges",
        own_site=[li("None confirmed in this pass.")],
        social_media=[li("None confirmed in this pass.")],
        bio=[
            li("KARMA gallery bio", "https://karmakarma.org/artists/reggie-burrows-hodges/bio/"),
            li("Joan Mitchell Foundation artist page", "https://www.joanmitchellfoundation.org/reggie-burrows-hodges"),
        ],
        note="Confirms the existing note: b. 1965, Compton, CA; based Maine/Bay Area. University of Kansas (theater/film); acrylic-and-pastel figures emerging from a black ground. 2021 Jacob Lawrence Award, American Academy of Arts and Letters.",
    )

    text = apply_bio_research(
        text, "fred-holland",
        own_site=[li("None found (deceased 2016).")],
        social_media=[li("None found.")],
        bio=[
            li("Artnet News obituary — “Sculptor and Choreographer Fred Holland Dies at 65”", "https://news.artnet.com/market/fred-holland-artist-obituary-446093"),
            li("artcritical — “The Journey of Life is Circular: Fred Holland, 1951 to 2016”", "https://artcritical.com/2016/05/26/lilly-wei-on-fred-holland/"),
        ],
        note="Confirms and extends the existing note: b. Columbus, OH, 1951; Columbus College of Art & Design (1973); danced with Meredith Monk and Ishmael Houston-Jones's Zero Moving Dance Company until a 1992 injury prompted his return to visual art. His final show opened at Tilton Gallery days before his death; the Studio Museum in Harlem exhibited “Palatable” (Mar-Jun 2016), the direct institutional tie already noted.",
    )

    DOCKETS_HTML.write_text(text, encoding="utf-8")
    print("Applied bio-batch-3 updates (50 artists).")


if __name__ == "__main__":
    main()
