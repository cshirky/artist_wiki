#!/usr/bin/env python3
"""Bio-phase batch 6: 44 artists, DOCKETS.md alphabetical order continuing
right after D. Lammie-Hanson — Robert LaVigne through Chinedu Felix
Osuchukwu (skipping no one; the next already-filled entry after this
range needs re-checking before batch 7). See CLAUDE.md's resume-point
note."""

from docket_html_utils import DOCKETS_HTML, apply_bio_research, li


def main():
    text = DOCKETS_HTML.read_text(encoding="utf-8")

    text = apply_bio_research(
        text, "robert-lavigne",
        own_site=[li("None — deceased 2014; represented by Calabi Gallery.")],
        social_media=[li("N/A — deceased 2014.")],
        bio=[
            li("Calabi Gallery artist page", "https://calabigallery.com/artists/robert-lavigne/"),
            li("The Allen Ginsberg Project — Robert LaVigne archive tag", "https://allenginsberg.org/tag/robert-lavigne/"),
        ],
        note="Reinforces the existing birth-year discrepancy note (this docket's 1929 vs. other sources' 1928). It was at LaVigne's studio that Allen Ginsberg first saw, then met, Peter Orlovsky (in a nude portrait LaVigne had painted) — the encounter that began their relationship. LaVigne's papers (1954–69) are held via ArchiveGrid.",
    )

    text = apply_bio_research(
        text, "shaun-el-c-leonardo",
        own_site=[li("shaunleonardo.com", "https://shaunleonardo.com")],
        social_media=[li("Instagram: @elcleonardo", "https://www.instagram.com/elcleonardo/")],
        bio=[
            li("Wikipedia — Shaun Leonardo", "https://en.wikipedia.org/wiki/Shaun_Leonardo"),
            li("Art21 artist page", "https://art21.org/artist/shaun-leonardo/"),
        ],
        note="Date conflict, not resolved: this docket has b. 1976, but Wikipedia and other sources in this pass consistently give b. 1979, Queens, NY. Otherwise a clear identity match (masculinity/sports/race/culture performance work); flagging rather than picking a year.",
    )

    text = apply_bio_research(
        text, "richard-lewis",
        own_site=[li("richardelewis.wordpress.com", "https://richardelewis.wordpress.com")],
        social_media=[li("None found.")],
        bio=[
            li("Kresge Arts in Detroit artist page", "https://kresgeartsindetroit.org/artist/richard-lewis/"),
            li("Essay'd profile", "https://essayd.org/?p=1431"),
        ],
        note="Extends the existing confirmed match: BFA College for Creative Studies, MFA Yale School of Art; after Yale, worked at “a museum in Harlem” before returning to Detroit in 2002 (plausibly the Studio Museum itself, though not stated by name in this pass's sources); 2011 Kresge Artist Fellowship.",
    )

    text = apply_bio_research(
        text, "tony-lewis",
        own_site=[li("None confidently resolved in this pass.")],
        social_media=[li("None confidently resolved — several unrelated Tony Lewis artist accounts surfaced, none confirmed to this docket's b. 1986, Los Angeles subject.")],
        bio=[li("None found beyond the museum's own bare listing in this pass.")],
    )

    text = apply_bio_research(
        text, "birth-livingstone",
        own_site=[li("None — deceased 2008; self-taught Jamaican “Intuitive” artist.")],
        social_media=[li("None found.")],
        bio=[
            li("National Gallery of Jamaica blog — “Jamaica's Art Pioneers: Ras Dizzy (Birth Livingstone, c1932-2008)”", "https://nationalgalleryofjamaica.wordpress.com/2012/08/28/jamaicas-art-pioneers-ras-dizzy-birth-livingstone-c1932-2008/"),
        ],
        note="Identifies this docket's subject as Ras Dizzy, a Jamaican Rastafarian poet/artist who also used the names Birch Lincoln and Dizzy Gillespie Johnson; included in the National Gallery of Jamaica's landmark “The Intuitive Eye” (1979), which established the “Intuitive” category for self-taught Jamaican artists. Matches this docket's 1932–2008 (source gives c1932, died April 17, 2008).",
    )

    text = apply_bio_research(
        text, "leonel-nussa",
        own_site=[li("None — deceased 2004.")],
        social_media=[li("N/A — deceased 2004.")],
        bio=[
            li("OnCubaNews — “Leonel López-Nussa: raigalmente imprescindible”", "https://oncubanews.com/cultura/artes-visuales/leonel-lopez-nussa-raigalmente-imprescindible/"),
            li("La Jiribilla profile", "http://www.lajiribilla.cu/temas/leonel-lopez-nussa"),
        ],
        note="Extends the existing confirmed match (b. May 20, 1916, Havana – d. April 28, 2004): draftsman, painter, engraver, illustrator, narrator, journalist, and art critic; founding member of UNEAC and UPEC; published “El dibujo” (1964); received the Guy Pérez Cisneros prize (2000) for lifetime achievement in art criticism.",
    )

    text = apply_bio_research(
        text, "manuel-macarrulla",
        own_site=[li("Possible match, not confirmed — manuelalejandromacarrulla.com belongs to a “Manuel Alejandro Macarrulla” whose bio (University of Pennsylvania studio painting) doesn't establish a b. 1952 identity; not linked here pending confirmation.")],
        social_media=[li("Same caveat — an Instagram under that fuller name was found but not confirmed to be this docket's subject.")],
        bio=[
            li("MoMA artist page", "https://www.moma.org/artists/20003"),
        ],
        note="Namesake risk: a contemporary artist “Manuel Alejandro Macarrulla” (UPenn-trained) surfaced prominently in this search, but nothing ties that identity to this docket's b. 1952 subject beyond a shared surname — treat as unconfirmed, not merged.",
    )

    text = apply_bio_research(
        text, "david-r-macdonald",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[
            li("Peters Valley School of Craft instructor page", "https://petersvalley.org/instructors/david-r-macdonald/"),
            li("Artsy artist page", "https://www.artsy.net/artist/david-macdonald"),
        ],
        note="Extends the existing confirmed match: MFA University of Michigan (1971); joined the Syracuse University School of Art faculty, retiring in 2008 with an Honorary Doctorate of Fine Arts; ceramic work exploring his African ancestry, featured on HGTV's “Modern Masters” and PBS's “A Craftsmen's Legacy.”",
    )

    text = apply_bio_research(
        text, "dwight-mackintosh",
        own_site=[li("None — deceased 1999; outsider artist represented via Creative Growth Art Center.")],
        social_media=[li("N/A — deceased 1999.")],
        bio=[
            li("Creative Growth Art Center artist page", "https://www.creativegrowth.org/artist/dwight-mackintosh"),
            li("SFMOMA artist page", "https://www.sfmoma.org/artist/Dwight_Mackintosh/"),
        ],
        note="Extends the existing confirmed match: institutionalized 56 years beginning at age 16 (Sonoma State, De Witt State, Stockton State hospitals); released 1978, joined Creative Growth Art Center in Oakland in 1979 at 72, developing his signature looped/radiating figural style over the following 20 years.",
    )

    text = apply_bio_research(
        text, "nzuji-de-magalhaes",
        own_site=[li("frowithsoul.com", "http://frowithsoul.com")],
        social_media=[li("Instagram: @nzujidemagalhaes", "https://www.instagram.com/nzujidemagalhaes/")],
        bio=[
            li("Studio Museum in Harlem artist page", "https://www.studiomuseum.org/artists/nzuji-de-magalhaes"),
            li("Now Be Here artist page", "https://nowbehereart.com/artist/nzuji-de-magalhaes/"),
        ],
        note="Born and raised in Angola; MFA in Studio Art, USC. Work combines Angolan and American forms to address stereotypes, myths, ethnicity, and politics. Exhibited at the Studio Museum in Harlem, MOAD San Francisco, and the Hammer Museum's “Made in LA” biennial.",
    )

    text = apply_bio_research(
        text, "carolyn-maitland",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("None found — a British actress shares this name; no connection to a visual artist established in this pass.")],
    )

    text = apply_bio_research(
        text, "william-majors",
        own_site=[li("None — deceased 1982.")],
        social_media=[li("N/A — deceased 1982.")],
        bio=[
            li("Petrucci Family Foundation Collection overview", "https://www.petruccifamilyfoundation.org/artists/259-william-majors/overview/"),
            li("Association of Print Scholars — “Artist as Craftsman: Survey of Prints by William Majors”", "https://printscholars.org/artist-as-craftsman-survey-of-prints-by-william-majors/"),
        ],
        note="Extends the existing confirmed match: John Hay Whitney Foundation fellowship funded study in Florence before he settled in New York in 1962; “Etchings from Ecclesiastes” won the Grand Prize in Graphic Arts at the First World Festival of Negro Arts (Dakar, 1966); a 1973–74 Guggenheim Fellowship equipped his New Hampshire studio.",
    )

    text = apply_bio_research(
        text, "estella-conwill-majozo",
        own_site=[li("None found — no personal domain located.")],
        social_media=[li("Facebook: @thenewringshout", "https://www.facebook.com/thenewringshout/")],
        bio=[
            li("Notable Kentucky African Americans Database entry", "https://nkaa.uky.edu/nkaa/items/show/1030"),
            li("Kentucky Foundation for Women interview", "https://www.kfw.org/feminist-blog/kfw-interviews-artist-estella-conwill-majozo/"),
        ],
        note="Professor of English, University of Louisville; poet and performer (memoir “Come Out the Wilderness: Memoir of a Black Woman Artist”). Co-created commissioned public art monuments with her brother Houston Conwill and architect Joseph DePace, including “Rivers: Langston Hughes Memorial” at the Schomburg Center and “The New Ringshout,” a memorial tribute to the African Burial Ground in the Federal Building, NYC — both direct Harlem/NYC ties not previously in this docket's Notes.",
    )

    text = apply_bio_research(
        text, "jacob-mason-macklin",
        own_site=[li("None found.")],
        social_media=[li("Instagram: @mixedpaint", "https://www.instagram.com/mixedpaint/")],
        bio=[
            li("Artsy CV page", "https://www.artsy.net/artist/jacob-mason-macklin/cv"),
            li("Culture Type — Studio Museum 2021-22 AIR announcement", "https://www.culturetype.com/2021/10/20/studio-museum-in-harlem-names-2021-22-artists-in-residence-cameron-granger-jacob-mason-macklin-and-qualeasha-wood/"),
        ],
        note="Extends the existing confirmed match: BFA Columbus College of Art & Design (2017); Yale-Norfolk Summer School of Art (2016 alum); Skowhegan School of Painting and Sculpture (2019 alum); paintings driven by the U.S. “Soul Power” era.",
    )

    text = apply_bio_research(
        text, "jerome-meadows",
        own_site=[li("meadowlarkstudio.blogspot.com", "http://meadowlarkstudio.blogspot.com/p/about.html")],
        social_media=[li("Instagram: @jeromebmeadows.artist", "https://www.instagram.com/jeromebmeadows.artist/")],
        bio=[
            li("ARTS Southeast artist page", "https://artssoutheast.org/jerome-meadows"),
            li("Atlanta Journal-Constitution — Savannah public art feature", "https://www.ajc.com/news/atlanta-black-history/savannah-sculptor-jerome-meadows-tells-black-history-via-public-art/YI6YMYLNEBF4DP5KETNUPQQTMY/"),
        ],
        note="Originally from New York City, now a full-time studio artist working from a historic Ice House (MeadowLark Studio) in Savannah, GA; nationally recognized for large-scale public art sculpture. This docket's b. 1951 isn't independently corroborated in this pass.",
    )

    text = apply_bio_research(
        text, "jeffrey-meris",
        own_site=[li("jeffreymeris.com", "https://jeffreymeris.com")],
        social_media=[li("Instagram: @jeffreymeris", "https://www.instagram.com/jeffreymeris/?hl=en")],
        bio=[
            li("Artadia artist page", "https://artadia.org/artist/jeffrey-meris/"),
            li("François Ghebaly gallery page", "https://ghebaly.com/artists/jeffrey-meris/"),
        ],
        note="Extends the existing confirmed match: AA in Arts and Crafts, University of The Bahamas (2012); BFA Sculpture, Tyler School of Art (2015); MFA Visual Arts, Columbia University (2019); lives/works between NYC and the Bahamas.",
    )

    text = apply_bio_research(
        text, "nii-ahene-mettle-nunoo",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[
            li("NY Office of General Services artist page", "https://ogs.ny.gov/nii-ahene-mettle-nunoo"),
            li("St. Croix Source — Pan-African artist feature", "https://stcroixsource.com/2006/07/11/preview-art-show-renowned-pan-african-vi-artist/"),
        ],
        note="Extends the existing note, but doesn't resolve the birth year: this pass's sources give b. 1945 (while noting “one source lists 1940” — matching this docket). Art Director for Weusi Nyumba Ya Sanaa Inc.; developed the “Aklabatsa” abstract/conceptual style; “Aura and Oracles in the Spirit World” was selected for a Smithsonian-toured exhibition.",
    )

    text = apply_bio_research(
        text, "lev-timothy-mills",
        own_site=[li("None — deceased 2021.")],
        social_media=[li("N/A — deceased 2021.")],
        bio=[
            li("askART biography", "https://www.askart.com/artist/Lev_Timothy_Mills/101490/Lev_Timothy_Mills.aspx"),
            li("Emory University — Lev T. Mills papers, ArchivesSpace", "https://archives.libraries.emory.edu/repositories/7/resources/3115"),
        ],
        note="Extends the existing confirmed match: born Dec. 11, 1938, in Buckhorn (Wakulla County), FL, 30 miles south of Tallahassee; MA (1968) and MFA (1970) studying printmaking under Dean Meeker; Slade School of Art fellowship (London, 1970–72); taught 30 years at Spelman College, 14 as art department chair, retiring 2009.",
    )

    text = apply_bio_research(
        text, "george-mingo",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[
            li("Studio Museum in Harlem — “Portrait of George Mingo” collection page", "https://www.studiomuseum.org/artworks/portrait-of-george-mingo", "1975 portrait of Mingo by Lloyd Stevens, in the museum's own collection"),
        ],
        note="The only substantive source found in this pass is a 1975 portrait OF Mingo (by Lloyd Stevens) in the museum's own collection, rather than a work by him — worth a closer look at whether this docket's listing conflates sitter and artist.",
    )

    text = apply_bio_research(
        text, "tyrone-mitchell",
        own_site=[li("None found — represented by Welancora Gallery, no personal domain located.")],
        social_media=[li("None found.")],
        bio=[
            li("Welancora Gallery artist page", "https://www.welancoragallery.com/artists/93-tyrone-mitchell/works/"),
            li("Joan Mitchell Foundation artist page", "https://www.joanmitchellfoundation.org/tyrone-mitchell"),
        ],
        note="Confirms this docket's b. 1944 — born Savannah, GA. Carved wooden sculpture influenced by Dogon culture; sculpture professor at Queens College, NY; solo exhibitions at the Bronx Museum of Art and the Newark Museum.",
    )

    text = apply_bio_research(
        text, "anna-moon",
        own_site=[li("None confidently resolved.")],
        social_media=[li("None confidently resolved — several unrelated Anna Moons surfaced (a musician/songwriter, a designer), none tied to this docket's subject.")],
        bio=[li("None found beyond the museum's own bare listing.")],
    )

    text = apply_bio_research(
        text, "jay-moon",
        own_site=[li("None — likely inactive/deceased; no personal domain located.")],
        social_media=[li("None found.")],
        bio=[
            li("National Gallery of Art artist page", "https://www.nga.gov/artists/5017-jay-moon/artworks"),
            li("Smithsonian American Art Museum artist page", "https://americanart.si.edu/artist/jay-moon-3387"),
        ],
        note="Extends the existing confirmed match (born White Plains, NY, 1934; active 1970s): held in the National Gallery of Art's Rosenwald Collection, the Smithsonian American Art Museum, the NYPL Print Collection, and the Schomburg Center's artist files.",
    )

    text = apply_bio_research(
        text, "fred-moore",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[
            li("Studio Museum in Harlem collection page", "https://www.studiomuseum.org/artists/fred-moore", "“Untitled” (1954, oil on canvas), gift of the Metropolitan Applied Research Center, 1976"),
        ],
    )

    text = apply_bio_research(
        text, "john-l-moore",
        own_site=[li("None found.")],
        social_media=[li("None confidently resolved — several unrelated John Moore artist accounts surfaced (jewelry/design, wildlife painting, photojournalism), none tied to this docket's subject.")],
        bio=[li("None found beyond the museum's own bare listing in this pass.")],
    )

    text = apply_bio_research(
        text, "francisco-mora",
        own_site=[li("None — deceased 2002.")],
        social_media=[li("N/A — deceased 2002.")],
        bio=[
            li("Wikipedia — Francisco Mora (painter)", "https://en.wikipedia.org/wiki/Francisco_Mora_(painter)"),
        ],
        note="Likely the well-known Mexican muralist/printmaker Francisco Mora (1922–2002), a Taller de Gráfica Popular member and, from 1947, the husband and creative collaborator of Elizabeth Catlett until his death — but this docket has no dates to confirm against, so treat as provisional, matching the jasmin-joseph/paul-jean precedent from earlier batches.",
    )

    text = apply_bio_research(
        text, "rafael-morla",
        own_site=[li("None found.")],
        social_media=[li("None confidently resolved — Instagram accounts (@rafaelmorla, @rafaelsmorla) surfaced but aren't confirmed to this docket's subject.")],
        bio=[li("ArtCloud artist profile", "https://artcloud.market/artist/435369")],
    )

    text = apply_bio_research(
        text, "quentin-morris",
        own_site=[li("None found — represented by Larry Becker Contemporary Art, no personal domain located.")],
        social_media=[li("None confidently resolved in this pass.")],
        bio=[
            li("Pew Center for Arts & Heritage fellow page", "https://www.pewcenterarts.org/fellow/quentin-morris"),
            li("Abroms-Engel Institute for the Visual Arts exhibition page", "https://www.uab.edu/aeiva/exhibitions/quentin-morris"),
        ],
        note="Extends the existing confirmed match: Pew Fellowship recipient; 50-plus years creating monochromatic black paintings and works on paper exploring identity, race, spirituality, and cultural mythologies.",
    )

    text = apply_bio_research(
        text, "ambrose-rhapsody-murray",
        own_site=[li("ambroserhapsodymurray.com", "https://www.ambroserhapsodymurray.com/")],
        social_media=[li("Instagram: @01.ambrose", "https://www.instagram.com/01.ambrose/")],
        bio=[
            li("Forbes 30 Under 30 profile", "https://www.forbes.com/profile/ambrose-rhapsody-murray/"),
            li("Artist's own About page", "https://www.ambroserhapsodymurray.com/about"),
        ],
        note="Extends the existing confirmed match: self-taught; raised in Asheville, NC; BA Yale College (transformed by Black Studies there); Forbes 30 Under 30, 2024 Art category; a Black Rock Senegal artist-in-residence; exhibited at N'Namdi Contemporary (Miami), Strada (NY), Jeffrey Deitch (LA), and Fridman Gallery (NY).",
    )

    text = apply_bio_research(
        text, "cassi-namoda",
        own_site=[li("None found — represented via galleries, no personal domain located.")],
        social_media=[li("Instagram: @cas_amandaa", "https://www.instagram.com/cas_amandaa/?hl=en")],
        bio=[
            li("Goodman Gallery artist page", "https://goodman-gallery.com/artists/cassi-namoda"),
            li("Xavier Hufkens artist page", "https://www.xavierhufkens.com/artists/cassi-namoda"),
        ],
        note="Extends the existing confirmed match: raised between Mozambique, Haiti, and the US, now lives/works in Italy; first gallery show 2017; first US institutional solo exhibition at the Institute of Contemporary Art, Virginia (2026).",
    )

    text = apply_bio_research(
        text, "brandon-ndife",
        own_site=[li("None found — represented by Greene Naftali, no personal domain located.")],
        social_media=[li("Instagram: @brandon.ndife", "https://www.instagram.com/brandon.ndife/")],
        bio=[
            li("Sotheby's artist page", "https://www.sothebys.com/en/artists/brandon-ndife"),
            li("Greene Naftali gallery page", "https://greenenaftaligallery.com/artists/brandon-ndife"),
        ],
        note="Independently corroborates this docket's b. 1991 (previously self-referential only): born Hammond, Indiana; BFA Cooper Union (2013); MFA Milton Avery Graduate School of the Arts, Bard College (2020); lives/works Brooklyn. Sculptures fuse domestic-object forms with natural-world elements via resin/polyurethane-foam casting.",
    )

    text = apply_bio_research(
        text, "rudzani-nemasetoni",
        own_site=[li("None found.")],
        social_media=[li("None confidently resolved in this pass.")],
        bio=[
            li("National Museum of African Art — “Brave New World” exhibit page", "https://africa.si.edu/exhibits/brave/nemasetoni.html"),
            li("Axis Gallery CV page", "https://axis.gallery/exhibitions/con-text/nemasetoni-cv/"),
        ],
        note="Extends the existing confirmed match: works across photography, installation, painting, and sculpture.",
    )

    text = apply_bio_research(
        text, "nisibandoki",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("None found — this spelling returned no relevant results at all; may be a transliteration variant not matched, similar to eliegene-jean and enick-brig from earlier batches.")],
    )

    text = apply_bio_research(
        text, "serge-alain-nitegeka",
        own_site=[li("None found — represented by Marianne Boesky Gallery, no personal domain located.")],
        social_media=[li("Instagram: @sergealainnitegeka", "https://www.instagram.com/sergealainnitegeka/")],
        bio=[li("Marianne Boesky Gallery biography page", "https://marianneboeskygallery.com/artists/42-serge-alain-nitegeka/biography/")],
        note="Johannesburg-based; work reappropriates modernism's formal concerns with color, line, and space to examine forced migration, drawing on his own history as a refugee. This docket's b. 1983 isn't independently corroborated in this pass.",
    )

    text = apply_bio_research(
        text, "charles-nkosi",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("South African History Online biography", "https://sahistory.org.za/people/sokhaya-charles-nkosi")],
        note="Extends the existing confirmed match: full name Sokhaya Charles Nkosi; studied painting, graphics, sculpture, weaving, and ceramics at the Rorke's Drift art center, 1974–76.",
    )

    text = apply_bio_research(
        text, "ludovic-nkoth",
        own_site=[li("lnkoth.com", "https://www.lnkoth.com/")],
        social_media=[li("Instagram: @lnkoth", "https://www.instagram.com/lnkoth/?hl=en")],
        bio=[
            li("François Ghebaly gallery page", "https://ghebaly.com/artists/ludovic-nkoth/"),
            li("Anthony Gallery biography", "https://anthonygallery.com/ag-artist/ludovic-nkoth/"),
        ],
        note="Extends the existing confirmed match: moved to the US from Cameroon at age 13; thickly impastoed portraits of Black subjects reflecting diasporic life and history.",
    )

    text = apply_bio_research(
        text, "fred-noel",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("None found — no results under this exact name in this pass; possibly a name variant not matched, similar to eliegene-jean/enick-brig from earlier batches.")],
    )

    text = apply_bio_research(
        text, "antoine-obin",
        own_site=[li("None — deceased; Haitian primitive-tradition painter, no personal domain applicable.")],
        social_media=[li("N/A — deceased.")],
        bio=[
            li("Myriam Nader Haitian Art Gallery biography", "https://www.naderhaitianart.com/collections/obin-antoine"),
            li("Haitian Art Society biography", "https://haitianartsociety.org/obin-antoine-haitian-1929-1992"),
        ],
        note="Reinforces, doesn't resolve, the existing death-year conflict: both sources checked in this pass also give 1929–1992, not this docket's 1929–1990. Studied under his father Philomé Obin, joined the Centre d'Art in 1946, and painted full-time in Cap-Haïtien continuing the pictorial primitive tradition, though “able to emancipate himself from [his father's] representation of detail.”",
    )

    text = apply_bio_research(
        text, "saturnino-portuondo-odio",
        own_site=[li("None — deceased 1997.")],
        social_media=[li("N/A — deceased 1997.")],
        bio=[
            li("Philadelphia Museum of Art collection page — “Hmm, It's Good”", "https://philamuseum.org/collection/object/292557"),
        ],
        note="Extends the existing confirmed match: full name Saturnino Portuondo “Pucho” Odio; worked in painted/carved wood (“Patty Cake,” “A Pair of Roosters,” “Black Angel,” “Noah's Ark”).",
    )

    text = apply_bio_research(
        text, "kemi-odulana",
        own_site=[li("None found.")],
        social_media=[li("None confidently resolved — several unrelated Kemi-named accounts surfaced, none tied to this artist.")],
        bio=[li("None found beyond the museum's own bare listing.")],
    )

    text = apply_bio_research(
        text, "kayode-ojo",
        own_site=[li("None found — represented by Nicola Vassell, no personal domain located.")],
        social_media=[li("Instagram: @kayodeojo", "https://www.instagram.com/kayodeojo/")],
        bio=[
            li("Nicola Vassell gallery page", "https://www.nicolavassell.com/artists/53-kayode-ojo/"),
            li("MOCA artist page", "https://www.moca.org/artist/kayode-ojo"),
        ],
        note="Extends the existing confirmed match: BFA School of Visual Arts, NY (2012); recent solos include EDEN at 52 Walker, NY (2023); Me & U at Sweetwater, Berlin (2024); An angel is just a messenger at Maureen Paley, London (2025).",
    )

    text = apply_bio_research(
        text, "nnamdi-okonkwo",
        own_site=[li("nnamdiart.com", "https://nnamdiart.com")],
        social_media=[li("Instagram: @nnamdiart", "https://www.instagram.com/nnamdiart/")],
        bio=[li("Ai Bo Gallery overview", "https://www.aibogallery.com/artists/59-nnamdi-okonkwo/overview/")],
        note="Extends the existing confirmed match: recruited to BYU-Hawaii on a basketball scholarship, where he discovered sculpture; MFA in sculpture, BYU-Provo (1997); now based in Fayetteville, GA.",
    )

    text = apply_bio_research(
        text, "raymond-olivier",
        own_site=[li("None — deceased c. 1980.")],
        social_media=[li("N/A — deceased c. 1980.")],
        bio=[li("ArtCloud artist profile", "https://artcloud.market/artist/raymond-olivier")],
        note="Extends the existing confirmed match: won a Mother's Day competition at the French Institute in Haiti and first prize over 3,210 competitors at a UNESCO exhibit, both at age 16; exhibited at Montreal Expo 1964 as a devotee of cubism; later subjects (often pigeons) rendered in increasingly light, kaleidoscopic color.",
    )

    text = apply_bio_research(
        text, "ademola-onibonokuta",
        own_site=[li("None found.")],
        social_media=[li("Facebook: Ademola Onibonokuta Akanbi", "https://www.facebook.com/ademola.onibonokutaakanbi/")],
        bio=[
            li("askART biography", "https://www.askart.com/artist/Ademola_Onibonokuta/11352512/Ademola_Onibonokuta.aspx"),
            li("Smithsonian Libraries — Art & Artist Files record", "https://sil.si.edu/DigitalCollections/art-design/artandartistfiles/vf_details.cfm?id=711"),
        ],
        note="Full name appears to be Ademola Onibonokuta Akanbi, per the Facebook page and the Smithsonian Libraries artist-file record — not previously noted in this docket.",
    )

    text = apply_bio_research(
        text, "chinedu-felix-osuchukwu",
        own_site=[li("osuchukwu.com", "https://osuchukwu.com")],
        social_media=[li("Instagram: @gallery_osuchukwu", "https://www.instagram.com/gallery_osuchukwu/")],
        bio=[
            li("Project Create artist page", "https://projectcreatedc.org/person-detail/chinedu-felix-osuchukwu/"),
            li("Art Impact USA biography", "https://www.artimpactusa.org/chinedu-felix-osuchukwu.html"),
        ],
        note="Extends the existing note: born to Nigerian immigrant parents, raised between DC and Nigeria; graduated Duke Ellington School of the Arts; BFA Corcoran College of Art and Design; MFA Maryland Institute College of Art (MICA); runs a private home gallery/studio in Ward 7, SE Washington, DC.",
    )

    DOCKETS_HTML.write_text(text, encoding="utf-8")
    print("Applied bio-batch-6 updates (44 artists).")


if __name__ == "__main__":
    main()
