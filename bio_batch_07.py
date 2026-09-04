#!/usr/bin/env python3
"""Bio-phase batch 7: 50 artists, DOCKETS.md alphabetical order continuing
right after Chinedu Felix Osuchukwu (skipping Michel Sivnil, already
filled) — Hayward Oubre through Yarrow Slaps. See CLAUDE.md's
resume-point note."""

from docket_html_utils import DOCKETS_HTML, apply_bio_research, li


def main():
    text = DOCKETS_HTML.read_text(encoding="utf-8")

    text = apply_bio_research(
        text, "hayward-oubre",
        own_site=[li("None — deceased 2006.")],
        social_media=[li("N/A — deceased 2006.")],
        bio=[
            li("askART biography", "https://www.askart.com/artist/Hayward_L_Oubre_Jr/10040574/Hayward_L_Oubre_Jr.aspx"),
            li("New Orleans Museum of Art — “Hayward Oubre: Structural Integrity”", "https://noma.org/exhibitions/hayward-oubre-structural-integrity/"),
        ],
        note="Extends the existing confirmed match: served in the 97th Regiment (an all-Black unit building the Alaska Highway) during WWII, interrupting his Atlanta University postgraduate studies; earned an MFA from the University of Iowa (1948) after the war; first chair of Alabama State University's art department (1949-65), then founded Winston-Salem State University's. Best known for modernist sculpture made from wire coat hangers.",
    )

    text = apply_bio_research(
        text, "sanou-oumar",
        own_site=[li("None found — represented by Gordon Robichaux (NY) and Herald St (London), no personal domain located.")],
        social_media=[li("Possible match, not confirmed — an Instagram @sanou834 surfaced but wasn't independently cross-verified.")],
        bio=[
            li("Gordon Robichaux artist page", "https://www.gordonrobichaux.com/artists/sanou-oumar"),
            li("Herald St artist page", "http://www.heraldst.com/sanou-oumar"),
        ],
        note="Date conflict, not resolved: this docket has b. 1986, but this pass's sources (MutualArt, Ocula) give b. 1980. Otherwise consistent with the existing note (Burkina Faso-born, Bronx-based).",
    )

    text = apply_bio_research(
        text, "jared-owens",
        own_site=[li("jaredowens.art", "https://jaredowens.art/")],
        social_media=[li("Instagram: @jaredowensart", "https://www.instagram.com/jaredowensart/")],
        bio=[
            li("Creative Capital artist page", "https://creative-capital.org/artists/jared-owens/"),
            li("Mural Arts artist page", "https://muralarts.org/artists/jared-owens/"),
        ],
        note="Extends the existing confirmed match: a justice-impacted artist with a studio at the Silver Art Project (World Trade Center) since 2021, where he's also Artist Liaison; 2024 Frieze Impact Prize finalist; 2022-23 Art for Justice Fellow; 2020 Right of Return Fellow.",
    )

    text = apply_bio_research(
        text, "lee-pate",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("Studio Museum in Harlem artist page", "https://www.studiomuseum.org/artists/lee-pate")],
        note="Extends the existing confirmed match: 1977-78 Studio Museum in Harlem Artist-in-Residence — a direct institutional tie not previously in this docket's Notes.",
    )

    text = apply_bio_research(
        text, "damien-paul",
        own_site=[li("None found — Haitian sculptor/painter, no personal domain located.")],
        social_media=[li("None found.")],
        bio=[
            li("Myriam Nader Haitian Art Gallery biography", "https://www.naderhaitianart.com/collections/paul-damien"),
            li("Haitian Art Society biography", "https://haitianartsociety.org/paul-damien-haitian-b-1941"),
        ],
        note="Extends the existing confirmed match: began iron sculpture at the Art Center in 1969 before turning to primitive painting; emigrated to the US in the 1980s, now based in Florida. Work held by the Brooklyn Museum, the Davenport (Figge) Museum, Milwaukee Art Museum, and Le Centre d'Art (Port-au-Prince), among others.",
    )

    text = apply_bio_research(
        text, "gerard-paul",
        own_site=[li("None found — Haitian painter, no personal domain located.")],
        social_media=[li("None found.")],
        bio=[
            li("Myriam Nader Haitian Art Gallery biography", "https://www.naderhaitianart.com/collections/paul-gerard"),
            li("Haitian Art Society biography", "https://haitianartsociety.org/paul-gerard-haitian-b-1943"),
        ],
        note="Extends the existing confirmed match: orphaned at age 6, apprenticed to a carpenter and then a bricklayer before becoming a house painter; discovered while working as a houseboy at the German Embassy in Port-au-Prince (1963) when the ambassador's wife encouraged his first painting. Gained recognition via Galerie Monnin (1972) and won the “Masters of the Dew” competition (1978); moved to the US in the early 1980s, after which he reportedly stopped painting.",
    )

    text = apply_bio_research(
        text, "james-payne",
        own_site=[li("None confirmed in this pass.")],
        social_media=[li("None confidently resolved — several unrelated James Paynes surfaced (an art-history YouTuber/TV presenter, a musician), none tied to this docket's subject.")],
        bio=[li("None found beyond the museum's own bare listing.")],
    )

    text = apply_bio_research(
        text, "malcolm-peacock",
        own_site=[li("None found.")],
        social_media=[li("Instagram: @malcolmpeacock", "https://www.instagram.com/malcolmpeacock/")],
        bio=[
            li("Counterpublic artist page", "https://counterpublic.org/people/malcolm-peacock/"),
            li("Joan Mitchell Foundation artist page", "https://www.joanmitchellfoundation.org/malcolm-peacock"),
        ],
        note="Extends the existing confirmed match: exhibited at the Whitney Biennial, MoMA PS1, Carnegie Museum of Art, Artists Space, and the Baltimore Museum of Art; shown by Cindy Rucker Gallery, Terrault Contemporary, and Rose Arcade.",
    )

    text = apply_bio_research(
        text, "alexis-peskine",
        own_site=[li("None found — represented by October Gallery, no personal domain located.")],
        social_media=[li("Instagram: @alexispeskine", "https://www.instagram.com/alexispeskine/")],
        bio=[li("October Gallery artist page", "https://www.octobergallery.co.uk/artists/peskine")],
        note="This docket's b. 1979 isn't independently corroborated in this pass. Signature works: large-scale mixed-media portraits of the African diaspora made by hammering nails of varying gauge into coffee/mud-stained wood, with gold leaf; Fulbright scholarship and Hennessy Black Masters Art Competition award.",
    )

    text = apply_bio_research(
        text, "lamar-peterson",
        own_site=[li("None found — represented by Fredericks & Freiser, no personal domain located.")],
        social_media=[li("Instagram: @lamarpeterson74", "https://www.instagram.com/lamarpeterson74/")],
        bio=[
            li("SITE SANTA FE artist page", "https://www.sitesantafe.org/en/artists/lamar-peterson/"),
            li("MPLSART — 2022 McKnight Visual Artist Fellow feature", "https://www.mplsart.com/written/2024/04/2022-mcknight-lamar-peterson"),
        ],
        note="Extends the existing confirmed match: lives/works Brooklyn; represented by Fredericks & Freiser; 2022 McKnight Visual Artist Fellow.",
    )

    text = apply_bio_research(
        text, "dawit-l-petros-2",
        own_site=[li("dawitlpetros.com", "http://www.dawitlpetros.com/")],
        social_media=[li("Instagram: @dawitlpetros", "https://www.instagram.com/dawitlpetros/")],
        bio=[
            li("Bradley Ertaskiran artist page", "https://bradleyertaskiran.com/en/artists/dawit-l-petros-en/"),
            li("Liverpool Biennial 2025 artist page", "https://www.biennial.com/artists/dawit-l-petros/"),
        ],
        note="Extends the existing note (still flagging, not resolving, the “-2” slug suffix for a DUPLICATE_CANDIDATES.md check): Eritrean-born, Canadian-raised, now Chicago- and Montreal-based; core medium is photography, though the practice also spans sculpture, video, sound, and installation.",
    )

    text = apply_bio_research(
        text, "max-petrus",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[
            li("Library of Congress — Baldwin author photo credit", "https://www.loc.gov/item/89714084/"),
            li("Studio Museum in Harlem artist page", "https://www.studiomuseum.org/artists/max-petrus"),
        ],
        note="Extends the existing confirmed match with specific titled works: “Beauford Delaney and James Baldwin, Paris, France” (1976, color photograph), “Hands of James Baldwin and Beauford Delaney” (1973, silver print), and a 1976 portrait of Delaney; also credited for a James Baldwin author photo (Library of Congress record).",
    )

    text = apply_bio_research(
        text, "essie-bendolph-pettway",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("Souls Grown Deep artist page", "https://www.soulsgrowndeep.org/artist/essie-bendolph-pettway")],
        note="Date conflict, not resolved: this docket has b. 1942, but Souls Grown Deep gives b. 1956. Daughter of fellow Gee's Bend quiltmaker Mary Lee Bendolph and granddaughter of Aolar Mosely; worked many years at a Selma military-clothing factory while continuing to quilt at home.",
    )

    text = apply_bio_research(
        text, "derriann-pharr",
        own_site=[li("None found — see Linktree for current links.")],
        social_media=[li("Instagram: @derriannxo", "https://www.instagram.com/derriannxo/?hl=en")],
        bio=[
            li("Luis De Jesus Los Angeles artist page", "https://www.luisdejesus.com/artists/derriann-pharr"),
            li("Studio Museum in Harlem — 2026 AIR cohort announcement", "https://www.studiomuseum.org/press/studio-museum-in-harlem-announces-2026-artist-in-residence-cohort"),
        ],
        note="Extends the existing confirmed match: solo exhibitions at Luis De Jesus Los Angeles, Scott Miller Projects (Birmingham), and Bells Gallery (Dothan, AL); runs the CLUB DERRIANN print shop.",
    )

    text = apply_bio_research(
        text, "james-phillips",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[
            li("askART biography", "https://www.askart.com/artist/James_Phillips/101213/James_Phillips.aspx"),
            li("Amistad Research Center artist page", "https://amistadresearchcenter.org/artist/james-phillips"),
        ],
        note="Extends the existing confirmed match: born in Brooklyn, NY; member of the Harlem-founded Weusi Artist Collective (1969-73) before joining AfriCOBRA in 1973; artist-in-residence at Howard University and visiting lecturer at UC Berkeley.",
    )

    text = apply_bio_research(
        text, "andre-pierre",
        own_site=[li("None — deceased 2005.")],
        social_media=[li("N/A — deceased 2005.")],
        bio=[
            li("documenta 14 artist page", "https://www.documenta14.de/en/artists/14561/andre-pierre"),
            li("Haitian Art Society biography", "https://haitianartsociety.org/pierre-andre-haitian-1916-2005"),
        ],
        note="Extends the existing confirmed match with more detail on the Maya Deren connection: he became “La Place” (second in command) in the houmfour Deren was initiated into; she suggested he paint on canvas and offer work to the Centre d'Art, leading to a 20-year relationship with dealer Issa el Saieh.",
    )

    text = apply_bio_research(
        text, "murray-de-pillars",
        own_site=[li("None — deceased 2008.")],
        social_media=[li("N/A — deceased 2008.")],
        bio=[
            li("Wikipedia — Murry DePillars", "https://en.wikipedia.org/wiki/Murry_DePillars"),
            li("VCU News obituary", "https://www.news.vcu.edu/article/Longtime_VCU_School_of_the_Arts_dean_dies"),
        ],
        note="Extends the existing confirmed match: Chicago-born; AA Kennedy-King Community College, BA Art Education, MA Urban Studies (Roosevelt University), PhD Art Education (Penn State); VCU assistant dean 1971-76 then dean 1976-95; a lifelong jazz enthusiast. Note the more common spelling “Murry DePillars” per Wikipedia/VCU, vs. this docket's “Murray De Pillars.”",
    )

    text = apply_bio_research(
        text, "ted-pontiflet",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[
            li("NY Office of General Services artist page", "https://ogs.ny.gov/ted-pontiflet"),
            li("SF Bay View — “Ted Pontiflet says farewell to Oakland”", "https://sfbayview.com/2010/11/ted-pontiflet-says-farewell-to-oakland/"),
        ],
        note="Extends the existing note: raised in West Oakland, studied sculpture at California College of Arts and Crafts in the early 1960s on a scholarship to Yale. Beyond the James Baldwin photomontage series, also photographed Baldwin's funeral, capturing Amiri Baraka, Toni Morrison, Maya Angelou, and David Dinkins outside the church.",
    )

    text = apply_bio_research(
        text, "larry-potter",
        own_site=[li("None — deceased 1966.")],
        social_media=[li("N/A — deceased 1966.")],
        bio=[
            li("Les Amis de Beauford Delaney — “Beauford and Larry Potter”", "http://lesamisdebeauforddelaney.blogspot.com/2025/06/beauford-and-larry-potter.html"),
            li("Entrée to Black Paris — “Remembering Ed Clark”", "https://www.entreetoblackparis.com/blog/remembering-ed-clark"),
        ],
        note="Extends the existing confirmed match: first arrived in Paris in 1956, returned briefly to the US, then moved back in 1958; died of an asthma attack in Paris in 1966. Enrolled at the Académie de la Grande Chaumière alongside fellow expatriates Ed Clark, Herbert Gentry, and Harold Cousins, all part of Beauford Delaney's circle; shown with Delaney in “10 American Negro Artists” at Den Frie, Copenhagen (1964).",
    )

    text = apply_bio_research(
        text, "zoe-pulley",
        own_site=[li("zoepulley.com", "https://www.zoepulley.com")],
        social_media=[li("Instagram: @zpulley", "https://www.instagram.com/zpulley/?hl=en")],
        bio=[
            li("Center for Book Arts artist page", "https://centerforbookarts.org/people/zoe-pulley"),
            li("It's Nice That feature", "https://www.itsnicethat.com/articles/zoe-pulley-discover-graphic-design-060922"),
        ],
        note="Extends the existing confirmed match: MFA in graphic design, Rhode Island School of Design (2023); BFA, Virginia Commonwealth University (2015); ongoing projects include the GRAN SANS wearable line (inspired by her grandmother) and the collectively authored publication Black Joy Archive.",
    )

    text = apply_bio_research(
        text, "simonette-quamina",
        own_site=[li("None confirmed in this pass — see the EFA Studio Program page.")],
        social_media=[li("Instagram: @simonette_quamina", "https://www.instagram.com/simonette_quamina/")],
        bio=[
            li("EFA Studio Program artist page", "https://www.studios-efanyc.org/simonette-quamina"),
            li("Anderson Ranch Arts Center artist page", "https://www.andersonranch.org/people/simonette-quamina/"),
        ],
        note="Extends the existing confirmed match: exhibited at El Museo del Barrio and Smack Mellon; monumental prints and collaged graphite drawings.",
    )

    text = apply_bio_research(
        text, "clarence-m-queen",
        own_site=[li("None — deceased 2015.")],
        social_media=[li("N/A — deceased 2015.")],
        bio=[
            li("Philadelphia Tribune obituary", "https://www.phillytrib.com/obituaries/clarence-m-queen-74-artist-sculptor/article_d32cb965-e0e2-5317-8910-e5f3efc082c4.html"),
            li("Philadelphia Inquirer obituary", "https://www.inquirer.com/philly/obituaries/20150626_Clarence_Milo_Queen__74__auto_mechanic_and_sculptor.html"),
        ],
        note="Extends the existing confirmed match: began art at age 5 under his father and grandfather, John G. Queen (both artists who built mummers-parade floats); his most successful association was with the Cinque Gallery (founded by Romare Bearden, Ernest Crichlow, and Norman Lewis), following a sold-out one-man show, “Clarence Queen: Adventures in Metal.” This pass didn't independently corroborate the existing Ile Ife Artists Consortium detail.",
    )

    text = apply_bio_research(
        text, "michael-queenland",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[
            li("SculptureCenter artist page", "https://www.sculpture-center.org/artists/12494/michael-queenland"),
            li("Yale School of Art faculty page", "https://www.art.yale.edu/michael-queenland"),
        ],
        note="Extends the existing confirmed match: works with everyday/ephemeral materials (soap bubbles, brooms, spider webs) exploring the legacies of radical US social/political movements; solo shows at Maureen Paley (London), Kristina Kite Gallery (LA), and “Rudy's Ramp of Remainders” at the Santa Monica Museum of Art.",
    )

    text = apply_bio_research(
        text, "ronny-quevedo",
        own_site=[li("None found — represented by Alexander Gray Associates, no personal domain located.")],
        social_media=[li("Instagram: @ronny.q", "https://www.instagram.com/ronny.q/")],
        bio=[
            li("Alexander Gray Associates artist page", "https://www.alexandergray.com/artists/ronny-quevedo/"),
            li("Whitney Museum of American Art artist page", "https://whitney.org/artists/18511"),
        ],
        note="Extends the existing confirmed match: work held by the Whitney Museum of American Art and Pérez Art Museum Miami.",
    )

    text = apply_bio_research(
        text, "erika-ranee",
        own_site=[li("erikaranee.com", "https://www.erikaranee.com/artist.php?aID=1&iT=1")],
        social_media=[li("Instagram: @erikaranee", "https://www.instagram.com/erikaranee/")],
        bio=[
            li("The Creative Independent interview", "https://thecreativeindependent.com/people/visual-artist-erika-ranee-on-what-you-can-learn-through-moments-of-frustration/"),
            li("Klaus von Nichtssagend Gallery artist page", "https://klausgallery.com/artist/erika-ranee/"),
        ],
        note="Reinforces, doesn't newly confirm, the existing flag: no explicit birth year turned up in this pass either, so this docket's b. 1965 remains treat-as-likely-not-confirmed. Adds: MFA painting, UC Berkeley; two New York Foundation for the Arts Fellowships in Painting (1996, 2021).",
    )

    text = apply_bio_research(
        text, "robert-reid",
        own_site=[li("None — deceased 2002.")],
        social_media=[li("N/A — deceased 2002.")],
        bio=[
            li("RISD Museum — “Paintings by Robert Reid”", "https://risdmuseum.org/exhibitions-events/exhibitions/paintings-robert-reid"),
            li("Archives of American Art — Robert Dennis Reid papers", "https://www.aaa.si.edu/collections/robert-dennis-reid-papers-8399"),
        ],
        note="Extends the existing confirmed match with a direct institutional tie not previously in this docket's Notes: exhibited at the Studio Museum in Harlem in 1968-69. Reinforces (doesn't repeat) the existing namesake caution against the unrelated 1862-1929 American Impressionist Robert Reid.",
    )

    text = apply_bio_research(
        text, "jamea-richmond-edwards",
        own_site=[li("jamearichmondedwardsstudios.com", "https://jamearichmondedwardsstudios.com/")],
        social_media=[li("Instagram: @jamearichmondedwards", "https://www.instagram.com/jamearichmondedwards/?hl=en")],
        bio=[
            li("Mississippi Museum of Art artist page", "https://www.msmuseumart.org/the-great-migration/featured-artists/jamea-richmond-edwards/"),
            li("Culture Type feature", "https://www.culturetype.com/2018/04/20/artist-jamea-richmond-edwards-explores-issues-of-identity-perception-and-the-lure-of-luxe-goods/"),
        ],
        note="Extends the existing confirmed match: BA Jackson State University (2004); MFA painting, Howard University (2012).",
    )

    text = apply_bio_research(
        text, "gregory-ridley",
        own_site=[li("None — deceased 2004.")],
        social_media=[li("N/A — deceased 2004.")],
        bio=[
            li("Amistad Research Center artist page", "https://amistadresearchcenter.org/artist/gregory-ridley-jr"),
            li("Black Art Auction biography", "https://blackartauction.squarespace.com/gregory-ridley-"),
        ],
        note="Extends the existing confirmed match: family moved to Nashville in 1936; after Navy service, enrolled at Fisk under Aaron Douglas, becoming lifelong friends; his metal-repoussé sculpture (e.g. “Nefertiti,” 1989) carries Douglas's rhythmic-narrative imprint and ancient-Egyptian inspiration.",
    )

    text = apply_bio_research(
        text, "enrico-riley",
        own_site=[li("None found — Dartmouth faculty page functions as the primary online presence.")],
        social_media=[li("Instagram: @rileyenrico", "https://www.instagram.com/rileyenrico/")],
        bio=[
            li("Dartmouth Studio Art Department faculty page", "https://studioart.dartmouth.edu/people/enrico-riley"),
            li("Jenkins Johnson Gallery biography", "https://www.jenkinsjohnsongallery.com/artists/42-enrico-riley/biography/"),
        ],
        note="Extends the existing confirmed match: BA Visual Studies, Dartmouth; MFA painting, Yale School of Art; Guggenheim Fellow, Rome Prize, American Academy of Arts and Letters Purchase Prize, Jacobus Family Fellowship. Work held by the Virginia Museum of Fine Arts, the Studio Museum in Harlem, the Hood Museum, and the Nasher Sculpture Center.",
    )

    text = apply_bio_research(
        text, "bob-rivera",
        own_site=[li("riverastudio.net", "https://riverastudio.net/page-8/")],
        social_media=[li("None found.")],
        bio=[li("Studio Museum in Harlem artist page", "https://www.studiomuseum.org/artists/bob-rivera")],
        note="Extends the existing confirmed match: exhibited at the Pennsylvania Academy of Fine Arts, West Chester State College, and the Institute of Contemporary Art; returned to NYC in 1982, completing public/private commissions across PA, NJ, CT, and NY, with reviews in The New York Times and New York Daily News. Doesn't resolve or further corroborate the existing “possibly Robert Wallace Rivera” flag.",
    )

    text = apply_bio_research(
        text, "andy-robert",
        own_site=[li("andyrobert.com", "https://andyrobert.com/contact")],
        social_media=[li("Instagram: @andy_robert", "https://www.instagram.com/andy_robert/")],
        bio=[
            li("Michael Werner Gallery biography", "https://www.michaelwerner.com/artists/andy-robert/biography"),
            li("Artists Space artist page", "https://artistsspace.org/artists/andy-robert"),
        ],
        note="Extends the existing confirmed match: BFA Painting, Maryland Institute College of Art (2008); MFA, CalArts (2011); represented by Michael Werner Gallery, Hannah Hoffman, and Greene Naftali.",
    )

    text = apply_bio_research(
        text, "ellington-robinson",
        own_site=[li("None independently re-confirmed in this pass — see the existing note re: the artist's own site/CV.")],
        social_media=[li("Possible match, not confirmed — an Instagram @ellivesart surfaced but wasn't cross-verified against the Studio Museum listing in this pass.")],
        bio=[li("MutualArt overview page", "https://www.mutualart.com/Artist/Ellington-Robinson/F95BCD5BFAE63ADE")],
        note="This pass adds no independent confirmation beyond the existing note (which already ties the museum's page and the artist's own site/CV together); the @ellivesart handle is offered tentatively only.",
    )

    text = apply_bio_research(
        text, "marc-andre-robinson",
        own_site=[li("marcandrerobinson.com", "http://marcandrerobinson.com/about")],
        social_media=[li("Instagram: @marcandrerobinson", "https://www.instagram.com/marcandrerobinson/")],
        bio=[li("Marginal Utility Inc. exhibition page", "http://www.marginalutility.org/artists-exhibitions/2010/marc-andre-robinson/")],
        note="Extends the existing confirmed match: sculpture/installation/drawing and interactive public projects centered on African American history, culture, and political histories; lives/works Brooklyn.",
    )

    text = apply_bio_research(
        text, "nadine-robinson",
        own_site=[li("None found.")],
        social_media=[li("None confidently resolved — several unrelated Nadine Robinsons surfaced.")],
        bio=[
            li("Vielmetter Los Angeles artist page", "https://vielmetter.com/artists/nadine-robinson/"),
            li("SITE SANTA FE artist page", "https://www.sitesantafe.org/en/artists/nadine-robinson/"),
        ],
        note="Extends the existing confirmed match: after London and Kingston, Jamaica, immigrated to Brooklyn then settled in the Bronx. Known for “sonic paintings” combining minimalist geometry with biblical verses, German fables, hip-hop samples, and Jamaican mysticism.",
    )

    text = apply_bio_research(
        text, "mosie-romney",
        own_site=[li("None found — represented by Sebastian Gladstone, LA, no personal domain located.")],
        social_media=[li("Instagram: @mosie_river", "https://www.instagram.com/mosie_river/")],
        bio=[li("Woaw Gallery biography page", "https://www.woawgallery.com/artists/163-mosie-romney/biography/")],
        note="Extends the existing confirmed match: Jamaican-American; BS Visual Arts, SUNY Purchase (2016).",
    )

    text = apply_bio_research(
        text, "rozeal",
        own_site=[li("None found.")],
        social_media=[li("None confidently resolved in this pass.")],
        bio=[
            li("Wikipedia — Iona Rozeal Brown", "https://en.wikipedia.org/wiki/Iona_Rozeal_Brown"),
            li("National Gallery of Art artist page", "https://www.nga.gov/artists/41580-rozeal-formerly-known-iona-rozeal-brown"),
        ],
        note="Reinforces the existing IMPORTANT flag (probable missed Wikipedia match) with independent corroboration: BS kinesiology, University of Maryland, College Park (1991); BFA San Francisco Art Institute (1999); MFA Yale School of Art (2002); exhibited at the High Museum of Art, the Studio Museum in Harlem, and the Corcoran Gallery of Art. Still not actioned into MANUAL_WIKI_MATCHES/ARTIST_ERRATA.",
    )

    text = apply_bio_research(
        text, "john-rozelle",
        own_site=[li("johnrozelle.com", "https://www.johnrozelle.com/about")],
        social_media=[li("None found.")],
        bio=[li("Artsy artist page", "https://www.artsy.net/artist/john-rozelle")],
        note="Extends the existing confirmed match: 1990 National Endowment for the Arts Fellowship recipient.",
    )

    text = apply_bio_research(
        text, "duhirwe-rushemeza",
        own_site=[li("duhirwe.com", "https://duhirwe.com")],
        social_media=[
            li("Instagram: @duhirwestudio", "https://www.instagram.com/duhirwestudio/?hl=en"),
            li("Twitter/X: @Duhirwe", "https://x.com/Duhirwe"),
        ],
        bio=[li("CUNY TV artist bio", "https://tv.cuny.edu/bio/duhirwe_rushemeza")],
        note="Extends the existing note with online presence — works with collage, painting, printmaking, and sculpture.",
    )

    text = apply_bio_research(
        text, "tajh-rust",
        own_site=[li("None found — represented by Matthew Brown Gallery and Fridman Gallery, no personal domain located.")],
        social_media=[li("Instagram: @tajhrust", "https://www.instagram.com/tajhrust/?hl=en")],
        bio=[
            li("Ocula Artist biography", "https://ocula.com/artists/tajh-rust/"),
            li("Fridman Gallery exhibition page", "https://fridmangallery.com/exhibitions/62-tajh-rust-passages/"),
        ],
        note="Extends the existing confirmed match: also represented by Sakhile&Me and Silver Art Projects.",
    )

    text = apply_bio_research(
        text, "ed-salter",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("None found beyond the museum's own bare listing — per the existing note, this docket needs a more targeted follow-up (e.g. a direct fetch of the Studio Museum page) in a future pass; this WebSearch pass surfaced nothing further.")],
    )

    text = apply_bio_research(
        text, "coumba-samba",
        own_site=[li("None found.")],
        social_media=[li("Instagram: @savecoumba", "https://www.instagram.com/savecoumba/")],
        bio=[li("Art Viewer artist page", "https://artviewer.org/artist/coumba-samba/")],
        note="Extends the existing note: also part of the electronic/art-pop duo NEW YORK. Recent exhibitions: “kinship” at KIN, Brussels (Jan. 2025), and Arcadia Missa, London (Sept. 2024).",
    )

    text = apply_bio_research(
        text, "curtis-talwst-santiago",
        own_site=[li("curtissantiago.art", "https://www.curtissantiago.art/")],
        social_media=[li("Instagram: @talwst", "https://www.instagram.com/talwst/")],
        bio=[
            li("Esker Foundation artist page", "https://eskerfoundation.com/artist/curtis-talwst-santiago/"),
            li("Wikipedia — Curtis Santiago", "https://en.wikipedia.org/wiki/Curtis_Santiago"),
        ],
        note="Extends the existing confirmed match: apprenticed under Lawrence Paul Yuxweluptun; exhibited at the inaugural Toronto Biennial of Art (2019), the New Museum, the Drawing Center, and SITE Santa Fe. Now based in Munich.",
    )

    text = apply_bio_research(
        text, "patricia-satterwhite",
        own_site=[li("None — deceased 2016.")],
        social_media=[li("N/A — deceased 2016.")],
        bio=[
            li("The Vinyl Factory — “Patricia” release page", "https://www.thevinylfactory.com/product/patricia-satterwhite-jacolby-satterwhite-nick-weiss-patricia"),
            li("Document Journal feature", "https://www.documentjournal.com/2019/12/jacolby-satterwhites-unwavering-mission-to-honor-his-mothers-artistic-legacy/"),
        ],
        note="Extends the existing confirmed match: her thousands of drawings — mostly diagrams of household machines and devices — evolved from functional, realistic structures toward abstract, poetic gestures as her schizophrenia progressed; recorded seven albums over her lifetime. Still has a Wikidata item (Q28871248) but apparently no full Wikipedia article, per the existing note.",
    )

    text = apply_bio_research(
        text, "sidney-schenck",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("Plain Sight Archive artist page", "https://plainsightarchive.org/sidney-schenck")],
        note="Doesn't independently confirm this docket's b. 1956 (still unconfirmed per the existing flag). Adds a specific commission: a Stations of the Cross mural at St. Theresa of Avila, Anacostia, Washington, DC.",
    )

    text = apply_bio_research(
        text, "bernard-de-seignora",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[
            li("Studio Museum in Harlem collection page", "https://www.studiomuseum.org/artists/bernard-de-seignora", "“Just Like a Tree Planted by the Waters (I Shall Not Be Moved)” (1976, ink and oil pastel), gift of the Metropolitan Applied Research Center"),
        ],
        note="Extends the existing note with the specific title/medium/gift-source of the one work in the museum's collection — nothing else found beyond this, so the existing call for a more targeted follow-up still stands.",
    )

    text = apply_bio_research(
        text, "rudy-shepherd",
        own_site=[li("rudyshepherd.com", "https://www.rudyshepherd.com/bio")],
        social_media=[li("Instagram: @rudyshepherd", "https://www.instagram.com/rudyshepherd/?hl=en")],
        bio=[li("Socrates Sculpture Park artist page", "https://socratessculpturepark.org/artist/rudy-shepherd/")],
        note="Doesn't independently confirm this docket's b. 1975 (still unconfirmed per the existing flag). Work investigates the lives of criminals and victims of crime, probing the grey areas between innocence and guilt.",
    )

    text = apply_bio_research(
        text, "tariku-shiferaw",
        own_site=[li("tarikushiferaw.com", "https://www.tarikushiferaw.com/bio-2")],
        social_media=[li("Instagram: @abstractexit", "https://www.instagram.com/abstractexit/")],
        bio=[li("Galerie Lelong artist page", "https://galerielelong.com/artists/19-tariku-shiferaw/")],
        note="Extends the existing note: included in the 2017 Whitney Biennial as part of Occupy Museums; Men of Change, a four-year Smithsonian traveling exhibition (2019-23).",
    )

    text = apply_bio_research(
        text, "david-shrobe",
        own_site=[li("davidshrobe.com", "https://www.davidshrobe.com")],
        social_media=[li("Instagram: @daveshrobe", "https://www.instagram.com/daveshrobe/")],
        bio=[li("Smack Mellon artist page", "https://www.smackmellon.org/artist/david-shrobe/")],
        note="Extends the existing confirmed match: gathers found materials from the streets of his Harlem neighborhood; was an artist-in-residence at the Sugar Hill Children's Museum of Art & Storytelling.",
    )

    text = apply_bio_research(
        text, "taylor-simmons",
        own_site=[li("taylorsimmons.carrd.co", "https://taylorsimmons.carrd.co/")],
        social_media=[li("Instagram: @taytheism", "https://www.instagram.com/taytheism/?hl=en")],
        bio=[li("Sixi Museum artist overview page", "https://siximuseum.com/en/artists/30-taylor-simmons/overview/")],
        note="Extends the existing confirmed match: layered compositions in acrylic, oil, airbrush, and wax, with a neon-colored palette depicting hazy scenes of everyday life.",
    )

    text = apply_bio_research(
        text, "yarrow-slaps",
        own_site=[li("yarrowslapsart.com", "http://www.yarrowslapsart.com/")],
        social_media=[li("Instagram: @yarrowslaps", "https://www.instagram.com/yarrowslaps/?hl=en")],
        bio=[
            li("Escape Into Life artist page", "https://www.escapeintolife.com/painting/yarrow-slaps/"),
            li("The Matt Gonzalez Reader profile", "https://themattgonzalezreader.com/2023/03/07/yarrow-lazer-smith/"),
        ],
        note="Extends the existing confirmed match: born into a family of artists; co-director of SWIM gallery; authored the illustrated book Ramen Forever; recent solo show “Lyfe In a Strange Land” at Void Gallery, San Francisco.",
    )

    DOCKETS_HTML.write_text(text, encoding="utf-8")
    print("Applied bio-batch-7 updates (50 artists).")


if __name__ == "__main__":
    main()
