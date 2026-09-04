#!/usr/bin/env python3
"""Bio-phase batch 8 (FINAL): 50 artists, DOCKETS.md alphabetical order
continuing right after Yarrow Slaps — A.J. Smith through Yéanzi. This
completes the Own Site/Social Media/Bio phase for all 287 dockets. See
CLAUDE.md's resume-point note."""

from docket_html_utils import DOCKETS_HTML, apply_bio_research, li


def main():
    text = DOCKETS_HTML.read_text(encoding="utf-8")

    text = apply_bio_research(
        text, "aj-smith",
        own_site=[li("ajsmithart.com", "https://ajsmithart.com/links.html")],
        social_media=[li("None found.")],
        bio=[
            li("Wikipedia — A.J. Smith (artist)", "https://en.wikipedia.org/wiki/A.J._Smith_(artist)"),
            li("Arkansas Democrat-Gazette feature", "https://www.arkansasonline.com/news/2025/nov/12/little-rock-artist-aj-smiths-work-to-be-shown-at/"),
        ],
        note="IMPORTANT — confirmed Wikipedia match missed by the automated matcher: “A.J. Smith (artist)” (b. 1952, Jonestown, MS) matches this docket exactly — BFA Kansas City Art Institute (1974), MFA Queens College, CUNY (1977), apprenticed five years under Robert Blackburn, 1978-79 Studio Museum in Harlem AIR, professor at University of Arkansas Little Rock since 1982, married to fellow artist Marjorie Williams-Smith. Flag for MANUAL_WIKI_MATCHES/ARTIST_ERRATA — this docket likely shouldn't exist once that's actioned.",
    )

    text = apply_bio_research(
        text, "alfred-j-smith",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("Wikidata item (Q29075848)", "https://www.wikidata.org/wiki/Q29075848")],
        note="This docket's Wikidata item gives residences in Montclair, Washington DC, and Boston, with activity around 1979 — consistent context, but no linked Wikipedia article was found. Caution: a Howard University Dept. of Art faculty member “Alfred F. Smith” (different middle initial) surfaced in this search and should not be conflated with this docket's Alfred J. Smith without further confirmation.",
    )

    text = apply_bio_research(
        text, "aswuzi-smith",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("None found beyond the museum's own bare listing.")],
    )

    text = apply_bio_research(
        text, "george-geo-smith",
        own_site=[li("None — deceased 1999.")],
        social_media=[li("N/A — deceased 1999.")],
        bio=[
            li("Whitney Museum of American Art collection page — “Target NYC”", "https://whitney.org/collection/works/27859"),
            li("Amistad Research Center artist page", "https://amistadresearchcenter.org/artist/george-smith"),
        ],
        note="Extends the existing confirmed match: work also held by the Equitable Life Assurance Society and Medgar Evers College, in addition to the Studio Museum in Harlem and (per this pass) the Whitney Museum of American Art.",
    )

    text = apply_bio_research(
        text, "george-smith",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[
            li("Rice University faculty profile", "https://profiles.rice.edu/faculty/george-smith"),
            li("Houston Chronicle feature", "https://www.houstonchronicle.com/entertainment/theater/article/After-being-overlooked-for-too-long-Houston-13340366.php"),
        ],
        note="Extends the existing confirmed match: taught at the University at Buffalo for 9 years before moving to Rice (1981), retiring in 2010; Guggenheim Fellowship and NEA grants. His father worked in a Buffalo steel mill — a personal source for the steel material in his sculpture.",
    )

    text = apply_bio_research(
        text, "ira-smith",
        own_site=[li("None — deceased 1992 (if this is Ira Harrington Smith).")],
        social_media=[li("N/A.")],
        bio=[li("Feature on Ira Harrington Smith's Virgin Islands career", "https://valeriesims.com/popular-ira-harrington-smith-paintings-st-thomas-us-virgin-islands")],
        note="Reinforces, doesn't resolve, the existing “possible match, unconfirmed” flag — additional detail on Ira Harrington Smith (b. Nov. 8, 1915, Maplewood, NJ; Pratt Institute grad; ran the Smith's Fancy guest house/gallery on St. Thomas with his wife Doris). Still no dates in this docket to confirm against, and other unrelated “Ira Smith” artists exist (a contemporary Australian painter surfaced in this pass) — treat as provisional only.",
    )

    text = apply_bio_research(
        text, "paul-anthony-smith",
        own_site=[li("None found — represented by Timothy Taylor, Jack Shainman, and Nicola Vassell, no personal domain located.")],
        social_media=[li("Instagram: @paulanthonysmithstudio", "https://www.instagram.com/paulanthonysmithstudio/?hl=en")],
        bio=[
            li("Timothy Taylor Gallery artist page", "https://www.timothytaylor.com/artists/paul-anthony-smith/"),
            li("Jack Shainman Gallery artist page", "https://jackshainman.com/artists/paul_anthony_smith"),
        ],
        note="Extends the existing confirmed match: born St. Ann's Bay, Jamaica.",
    )

    text = apply_bio_research(
        text, "vincent-smith",
        own_site=[li("None — deceased 2003.")],
        social_media=[li("N/A — deceased 2003.")],
        bio=[
            li("Wikipedia — Vincent D. Smith", "https://en.wikipedia.org/wiki/Vincent_D._Smith"),
            li("Black Art Story profile", "https://blackartstory.org/2021/01/26/profile-vincent-dacosta-smith-1929-2003/"),
        ],
        note="Reinforces the existing IMPORTANT flag with independent corroboration and rich biographical detail: full name Vincent DaCosta Smith; parents immigrated from Barbados; decided to become a professional artist at 22 after seeing a Cézanne exhibit at MoMA; Skowhegan School scholarship (1953-56). Still not actioned into MANUAL_WIKI_MATCHES/ARTIST_ERRATA.",
    )

    text = apply_bio_research(
        text, "ephrem-solomon",
        own_site=[li("None found — represented by Kristin Hjellegjerde Gallery, no personal domain located.")],
        social_media=[li("Instagram: @ephrem_solomon", "https://www.instagram.com/ephrem_solomon/")],
        bio=[li("Kristin Hjellegjerde Gallery artist page", "https://kristinhjellegjerde.com/artists/103/overview/")],
        note="Extends the existing confirmed match: work also held by the Royal Ontario Museum and the Saatchi Collection.",
    )

    text = apply_bio_research(
        text, "stan-squirewell",
        own_site=[li("None found.")],
        social_media=[li("Instagram: @ssquirewell", "https://www.instagram.com/ssquirewell/")],
        bio=[
            li("Kavi Gupta Gallery artist page", "https://kavigupta.com/artists/78-stan-squirewell/"),
            li("Colossal feature", "https://www.thisiscolossal.com/2025/10/stan-squirewell-robitussin-hotcombs-grease-photo-portraits-collages/"),
        ],
        note="Extends the existing confirmed match: work also held by the National Museum of African American History and Culture and the Reginald F. Lewis Museum.",
    )

    text = apply_bio_research(
        text, "james-everett-stanley",
        own_site=[li("jameseverettstanley.com", "https://jameseverettstanley.com")],
        social_media=[li("Instagram: @jamesestanley", "https://www.instagram.com/jamesestanley/")],
        bio=[
            li("Chautauqua Visual Arts artist page", "https://art.chq.org/our-people/james-everett-stanley/"),
            li("Second Street Gallery artist page", "https://www.secondstreetgallery.org/james-everett-stanley"),
        ],
        note="Extends the existing confirmed match: exhibited at Sean Horton Presents (NY, 2023), Hirschl & Adler Modern (NY, 2023), and Art Basel Miami Beach (2021).",
    )

    text = apply_bio_research(
        text, "lloyd-stevens",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("Studio Museum in Harlem artwork page — “Portrait of George Mingo”", "https://www.studiomuseum.org/artworks/portrait-of-george-mingo")],
        note="No further biographical detail found beyond what's already confirmed; reconfirms the 1975 “Portrait of George Mingo” as a gift of an anonymous donor.",
    )

    text = apply_bio_research(
        text, "allen-stringfellow",
        own_site=[li("None — deceased 2004.")],
        social_media=[li("N/A — deceased 2004.")],
        bio=[
            li("askART biography", "https://www.askart.com/artist/Allen_Stringfellow/11175589/Allen_Stringfellow.aspx"),
            li("Krannert Art Museum artist profile", "https://kam.illinois.edu/artist-profile/allen-t-stringfellow"),
        ],
        note="Extends the existing confirmed match: a WPA-era silk-screening teacher; part of Chicago's Southside Community Art Center (dedicated by Eleanor Roosevelt in the 1940s); signature works include “Ladies Day,” “The Gallery,” and “All That Jazz.”",
    )

    text = apply_bio_research(
        text, "devin-troy-strother",
        own_site=[li("devintroystrother.com", "https://devintroystrother.com/")],
        social_media=[li("Instagram: @devintroy", "https://www.instagram.com/devintroy/?hl=en")],
        bio=[li("Hollis Taggart artist page", "https://www.hollistaggart.com/artists/44-devin-troy-strother/")],
        note="Extends the existing confirmed match with no new date/education detail beyond what's already in this docket.",
    )

    text = apply_bio_research(
        text, "dick-stroud",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("None found beyond the museum's own listing — this pass's obituary search surfaced nothing matching; the existing note's call for a more targeted follow-up still stands.")],
    )

    text = apply_bio_research(
        text, "terrell-richard-avedon-studio",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("None found beyond the museum's own listing.")],
        note="Extends the existing note with more specific context: the museum's work under this credit is a “Portrait of Elizabeth Catlett,” gifted by Lowery Stokes Sims in 2002 and included in the exhibition “Regarding the Figure” (April-August 2017) — still doesn't resolve whether “Terrell Richard” names a person, an Avedon-studio assistant, or a garbled/misattributed credit; needs a direct fetch of the museum's own artwork page in a future pass.",
    )

    text = apply_bio_research(
        text, "michelle-talibah",
        own_site=[li("newdoorcreative.com", "https://www.newdoorcreative.com/about")],
        social_media=[li("None found personal.")],
        bio=[li("CanvasRebel Magazine feature", "https://canvasrebel.com/meet-michelle-talibah/")],
        note="Extends the existing confirmed match: degrees from Antioch College, UMass-Boston, and MICA; founded New Door Creative Gallery in Baltimore (2004), the first gallery to open in the Station North Arts District.",
    )

    text = apply_bio_research(
        text, "janet-e-taylor",
        own_site=[li("janettaylorpickett.com", "https://janettaylorpickett.com/about")],
        social_media=[li("None found.")],
        bio=[
            li("Wikipedia — Janet Taylor Pickett", "https://en.wikipedia.org/wiki/Janet_Taylor_Pickett"),
            li("MoMA artist page", "https://www.moma.org/artists/73486"),
        ],
        note="Reinforces, doesn't resolve, the existing POSSIBLE-match flag: Janet Taylor Pickett (b. Aug. 13, 1948, Ann Arbor, MI) has her own Wikipedia article and matches this docket's b. 1948 exactly; also exhibited in “Progressions: Cultural Legacy” at MoMA PS1 (1986). The name still doesn't literally match (“Janet E. Taylor” vs. “Janet Taylor Pickett”), so this remains unconfirmed pending direct verification.",
    )

    text = apply_bio_research(
        text, "thomas-teamoh",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[
            li("ArtSlant artist page", "https://www.artslant.com/global/artists/show/151353-thomas-teamoh"),
            li("Artavita artist page", "https://www.artavita.com/artists/4820-thomas-teamoh"),
        ],
        note="Extends the existing confirmed match: exhibited in NYC, Florida, Canada, and Beijing from 1971 to the present; received multiple first-place painting and photography awards, 2002-2005.",
    )

    text = apply_bio_research(
        text, "felandus-thames",
        own_site=[li("felandus.com", "https://www.felandus.com/about")],
        social_media=[li("Instagram: @felandus", "https://www.instagram.com/felandus/?hl=en")],
        bio=[li("Colossal feature", "https://www.thisiscolossal.com/2025/11/felandus-thames-beaded-portraits/")],
        note="Resolves the existing flag: this pass independently confirms b. 1974, Jackson, Mississippi (previously unconfirmed). Now based in Woodbridge, CT, with a studio in West Haven.",
    )

    text = apply_bio_research(
        text, "chiffon-thomas",
        own_site=[li("chanelcthomas.com", "http://www.chanelcthomas.com/")],
        social_media=[li("Instagram: @c.chronicles", "https://www.instagram.com/c.chronicles/")],
        bio=[li("Perrotin artist page", "https://www.perrotin.com/en/artists/chiffon-thomas")],
        note="Extends the existing confirmed match: also represented by Kavi Gupta Gallery.",
    )

    text = apply_bio_research(
        text, "james-son-ford-thomas",
        own_site=[li("None — deceased 1993.")],
        social_media=[li("N/A — deceased 1993.")],
        bio=[
            li("Wikipedia — James Thomas (blues musician)", "https://en.wikipedia.org/wiki/James_Thomas_(blues_musician)"),
            li("Mississippi Encyclopedia entry", "https://mississippiencyclopedia.org/entries/james-son-ford-thomas/"),
        ],
        note="Reinforces the existing IMPORTANT flag with independent corroboration: worked as a gravedigger (1961-71) before returning to sculpting human skulls in unfired “gumbo” clay; gained national attention via the 1981 “Black Folk Art in America, 1930-1980” exhibition at the Corcoran Gallery. Still not actioned into MANUAL_WIKI_MATCHES/ARTIST_ERRATA.",
    )

    text = apply_bio_research(
        text, "philip-thomas",
        own_site=[li("None found.")],
        social_media=[li("Instagram: @phillipthomasart", "https://www.instagram.com/phillipthomasart/?hl=en")],
        bio=[
            li("AFRICANAH.ORG profile", "https://africanah.org/phillip-thomas/"),
            li("Jamaicans.com interview", "https://jamaicans.com/jamaican-artist-phillip-thomas/"),
        ],
        note="Extends the existing confirmed match with additional accolades: Bronze Musgrave Medal (2014); winner of the 2016 Jamaican/Caribbean Biennale.",
    )

    text = apply_bio_research(
        text, "justin-randolph-thompson",
        own_site=[li("None found personal — see the Murate Art District bio page.")],
        social_media=[li("Instagram: @justinrandolphthompson", "https://www.instagram.com/justinrandolphthompson/")],
        bio=[
            li("Murate Art District bio page", "https://www.murateartdistrict.it/en/contenuto/justin-randolph-thompson-bio/"),
            li("Dynamo Art Factory artist page", "https://www.dynamoartfactory.org/dettaglio/justin-randolph-thompson/"),
        ],
        note="Extends the existing confirmed match with further recognition: a Visual Artist Grant from the Fundación Marcelino Botín, two Foundation for Contemporary Arts Emergency Grants, a Jerome Fellowship (Franconia Sculpture Park), and an Emerging Artist Fellowship (Socrates Sculpture Park).",
    )

    text = apply_bio_research(
        text, "renee-townsend",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("None found beyond the museum's own listing and the “Tommy” (c. 1987) title/date already confirmed.")],
    )

    text = apply_bio_research(
        text, "brad-trent",
        own_site=[li("bradtrent.com", "https://www.bradtrent.com/About/Biography/1/")],
        social_media=[li("None found.")],
        bio=[li("ISO1200 Magazine — “The Federation of Black Cowboys: An homage to Richard Avedon by Brad Trent”", "https://www.iso1200.com/2016/04/the-federation-of-black-cowboys-homage.html")],
        note="Extends the existing confirmed match: the “Black Cowboy” series (for The Village Voice, an homage to Richard Avedon's “In The American West”) documents the New York chapter of the Federation of Black Cowboys, based in Howard Beach, Queens.",
    )

    text = apply_bio_research(
        text, "pierre-joseph-valcin",
        own_site=[li("None — deceased 2000.")],
        social_media=[li("N/A — deceased 2000.")],
        bio=[
            li("askART biography", "https://www.askart.com/bio/Pierre_Joseph_Valcin/11135057/Pierre_Joseph_Valcin"),
            li("Haitian Art Society biography", "https://haitianartsociety.org/valcin-pierre-joseph-1925-2000"),
        ],
        note="Extends the existing confirmed match: before painting, worked as a mechanic and stone mason; raised by his half-brother Gerard Valcin's mother; his style is looser and more intuitive than Gerard's.",
    )

    text = apply_bio_research(
        text, "julio-valdez",
        own_site=[li("juliovaldez.com", "http://juliovaldez.com")],
        social_media=[li("Instagram: @juliovaldezstudio", "https://www.instagram.com/juliovaldezstudio/?hl=en")],
        bio=[li("Latin American Masters artist page", "https://www.latinamericanmasters.com/artists/julio-valdez")],
        note="Extends the existing confirmed match: 1994 Robert Blackburn Printmaking Workshop fellowship; exhibiting internationally since 1984.",
    )

    text = apply_bio_research(
        text, "adolfo-nadal-walcot",
        own_site=[li("None — deceased 2021.")],
        social_media=[li("N/A — deceased 2021.")],
        bio=[
            li("Espacio Insular feature — “Adolfo Nadal Walcot: la pasión del Caribe”", "https://www.espacinsular.org/index.php/cultura-y-sociedad/8431-adolfo-nadal-walcot-la-pasion-del-caribe"),
        ],
        note="Extends the existing confirmed match: self-taught, first inspired by an uncle's caricatures and wooden toys, later by M.C. Escher (encountered while a political exile in Europe); founded the Casa de la Cultura of San Pedro de Macorís; founding member of the Association of Latin American Artists of Quebec. Still no linked Wikipedia article found beyond the existing Wikidata item.",
    )

    text = apply_bio_research(
        text, "henderson-day-bo-walker",
        own_site=[li("None — deceased 1986.")],
        social_media=[li("N/A — deceased 1986.")],
        bio=[li("The Brooklyn College Vanguard — “The Monumental Bo Walker”", "https://vanguard.blog.brooklyn.edu/2020/01/the-monumental-bo-walker/")],
        note="Extends the existing confirmed match: born in the basement of a local Charlottesville hospital, which served as the segregated labor/delivery unit for Black patients; a 1985 sculpture gift to Brooklyn College came with a Presidential Medal; his brother Frank Walker, also a Charlottesville artist, is the primary oral-history source for his biography. Still no linked Wikipedia article found beyond the existing Wikidata item.",
    )

    text = apply_bio_research(
        text, "autumn-wallace",
        own_site=[li("None found — represented by Gaa Gallery, no personal domain located.")],
        social_media=[li("Instagram: @veggiemon", "https://www.instagram.com/veggiemon/?hl=en")],
        bio=[li("New American Paintings artist page", "https://www.newamericanpaintings.com/artists/autumn-wallace")],
        note="Extends the existing confirmed match with representation detail.",
    )

    text = apply_bio_research(
        text, "leon-waller",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("None found beyond what's already in the existing note — this pass's search surfaced only an unrelated “Richard Waller” at the Brooklyn Museum, reinforcing rather than resolving the ambiguity already flagged.")],
    )

    text = apply_bio_research(
        text, "burnham-ware",
        own_site=[li("None found.")],
        social_media=[li("None confidently resolved — several unrelated Burnham-named Instagram accounts surfaced, none tied to this artist.")],
        bio=[li("None found beyond the museum's own bare listing.")],
    )

    text = apply_bio_research(
        text, "ian-weaver",
        own_site=[li("ianweaverartist.com", "http://www.ianweaverartist.com")],
        social_media=[li("Instagram: @chroniclesofweaver", "https://www.instagram.com/chroniclesofweaver/")],
        bio=[li("Artadia artist page", "https://artadia.org/artist/ian-weaver/")],
        note="Extends the existing confirmed match: exhibited at the Saint Louis Art Museum, the Chicago Cultural Center, and Fort Worth Contemporary Arts.",
    )

    text = apply_bio_research(
        text, "stephanie-weaver",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("Studio Museum in Harlem artist page", "https://www.studiomuseum.org/artists/stephanie-weaver")],
        note="Extends the existing confirmed match with specific titled works from her 1971-72 AIR: “Hallelujah” (1971) and “Ina's Guides and Protectors” (1972, woodcut on paper). Reinforces (doesn't repeat) the existing namesake caution against the unrelated living Huntsville, AL painter.",
    )

    text = apply_bio_research(
        text, "linda-whitaker",
        own_site=[li("None — retired from painting.")],
        social_media=[li("N/A.")],
        bio=[li("TAI Modern artist page", "https://taimodern.com/artist/linda-whitaker/")],
        note="Doesn't independently confirm this docket's b. 1953 (still unconfirmed per the existing flag). Extends with career detail: MFA School of Fine Arts, Boston; BA psychology, UMass; a 1990 Wurlitzer Foundation residency grant in Taos and inclusion in Montclair State College's “Black Women in the Arts”; stopped painting because the work “had become too personal and revealing.”",
    )

    text = apply_bio_research(
        text, "bernard-williams",
        own_site=[li("bernardwilliamsart.com", "http://bernardwilliamsart.com")],
        social_media=[li("None found.")],
        bio=[li("Artadia artist page", "https://artadia.org/artist/bernard-williams/")],
        note="Extends the existing confirmed match: represented by Thomas McCormick Gallery (Chicago), Slate Gallery (Brooklyn), and G.R. N'Namdi Gallery (Miami/Detroit).",
    )

    text = apply_bio_research(
        text, "bri-williams",
        own_site=[li("None found — represented by Dvir Gallery, no personal domain located.")],
        social_media=[li("Instagram: @bri.williamsx", "https://www.instagram.com/bri.williamsx/")],
        bio=[li("Dvir Gallery artist page", "https://dvirgallery.com/artists/80-bri-williams/")],
        note="Extends the existing confirmed match: lives/works Oakland, CA.",
    )

    text = apply_bio_research(
        text, "dan-williams",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("MoMA collection page — “Untitled (Juneteenth Emancipation Day celebration)”", "https://www.moma.org/collection/works/53205", "1982, chromogenic print")],
        note="Extends the existing confirmed match with a specific titled/dated work, also held by MoMA.",
    )

    text = apply_bio_research(
        text, "edna-williams",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("None found beyond the museum's own listing.")],
        note="Extends the existing note with the specific titled work: “Eiffel Tower” (1978, oil on canvas), gifted to the museum by the artist herself in 1987 — still no further biographical detail found.",
    )

    text = apply_bio_research(
        text, "fabian-williams",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("None found beyond the museum's own bare listing.")],
        note="This pass surfaced nothing to resolve the existing namesake-risk flag against the Atlanta muralist Fabian “Occasional Superstar” Williams — still kept unreviewed, not merged.",
    )

    text = apply_bio_research(
        text, "grace-williams",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("HuffPost feature — “Harlem's Hidden Treasure – Artist Grace Williams”", "https://www.huffpost.com/entry/harlems-hidden-treasure-artist-grace-williams-now_b_5939774ee4b0b65670e5683d")],
        note="Extends the existing confirmed match: 1976 Studio Museum in Harlem Artist-in-Residence (a direct institutional tie not previously in this docket's Notes); founder of the “Reflections” art medium/gallery concept; ongoing visionary installation space “Village of Enchantment”; work also held in Mario Cuomo's collection.",
    )

    text = apply_bio_research(
        text, "michael-kelly-williams",
        own_site=[li("michaelkellywilliams.com", "https://michaelkellywilliams.com/curriculum-vitae/")],
        social_media=[li("None found.")],
        bio=[li("AFRICANAH.ORG profile", "https://africanah.org/michael-kelly-williams/")],
        note="Extends the existing confirmed match: 1986-87 Studio Museum in Harlem Artist-in-Residence (a direct institutional tie not previously in this docket's Notes), plus Robert Blackburn's Printmaking Workshop (1979-83) and Skowhegan (1988); on “Daughters of the Dust” he made the chair and worked with Kerry James Marshall on the tombstones and figureheads.",
    )

    text = apply_bio_research(
        text, "randy-williams",
        own_site=[li("randywilliams.net", "https://randywilliams.net/biography/")],
        social_media=[li("None found.")],
        bio=[li("BOMB Magazine oral history", "https://bombmagazine.org/articles/2024/11/12/an-oral-history-with-randy-williams-by-dan-mills/")],
        note="Extends the existing confirmed match: Artistic Director of the New York State Summer School of the Visual Arts for 30+ years; National Endowment for the Arts and New York Foundation for the Arts fellowships.",
    )

    text = apply_bio_research(
        text, "rachel-eulena-willliams",
        own_site=[li("None found.")],
        social_media=[li("Instagram: @rae_eulena", "https://www.instagram.com/rae_eulena/?hl=en")],
        bio=[li("Ocula Artist biography", "https://ocula.com/artists/rachel-eulena-williams/")],
        note="Extends the existing confirmed match: also shown at The Modern Institute (Glasgow), Xavier Hufkens (Brussels), Pace Gallery (NY), Night Gallery (LA), and Ceysson & Bénétière (Luxembourg).",
    )

    text = apply_bio_research(
        text, "lerone-wilson",
        own_site=[li("leronewilson.com", "https://www.leronewilson.com/about-lerone-process")],
        social_media=[li("None confirmed in this pass.")],
        bio=[li("Palo Gallery biography", "https://www.palogallery.com/artists/33-lerone-wilson/biography/")],
        note="Extends the existing confirmed match: also shown at Bill Hodges Gallery, Chelsea.",
    )

    text = apply_bio_research(
        text, "wendy-wilson",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[li("None found beyond the museum's own bare listing — this pass surfaced nothing to resolve the existing unconfirmed-identity flag.")],
    )

    text = apply_bio_research(
        text, "christopher-wynter",
        own_site=[li("None found personal — see the Pratt Institute faculty page.")],
        social_media=[li("None found.")],
        bio=[li("Pratt Institute faculty page", "https://www.pratt.edu/people/christopher-wynter/")],
        note="Extends the existing confirmed match: BA Long Island University, Brooklyn Campus; work also held by MTA Arts & Design, Kenkeleba House, and multiple corporate collections (Mitsubishi, Merrill Lynch, SAP America); exhibited in Germany, the Dominican Republic, Malaysia, and Côte d'Ivoire.",
    )

    text = apply_bio_research(
        text, "allan-zion",
        own_site=[li("None — deceased 2006.")],
        social_media=[li("N/A — deceased 2006.")],
        bio=[
            li("Pan American Art Projects artist page", "https://www.panamericanart.com/artists/246-(alan-johnson)-zion/"),
            li("Hyperallergic — “In Jamaica, Documenting — and Honoring — a Rich History”", "https://hyperallergic.com/in-jamaica-documenting-and-honoring-a-rich-history/"),
        ],
        note="Extends the existing confirmed match: birth name Isaac Johnson; began as a furniture/pushcart painter as a child, later self-taught in painting from around 1965, exhibiting regularly from 1980; lived and worked in August Town, near Kingston. Known for his “Moscow, USA” series. Work also held in the Herman van Asbroeck Collection, in addition to the Wayne and Myrene Cox Collection already noted.",
    )

    text = apply_bio_research(
        text, "y%C3%A9anzi",
        own_site=[li("None found personal — see gallery pages.")],
        social_media=[li("None confirmed in this pass.")],
        bio=[
            li("Melbye-Konan Gallery artist page", "https://www.melbye-konan.com/artists/31-yeanzi/overview/"),
            li("African Space Art Project artist page", "https://www.africanspaceartproject.com/artists/yeanzi/"),
        ],
        note="Extends the existing confirmed match: graduated first in his class from the École Nationale des Beaux-Arts, Abidjan (2012); now living between Côte d'Ivoire and France; working with melted recycled plastic since 2013.",
    )

    DOCKETS_HTML.write_text(text, encoding="utf-8")
    print("Applied bio-batch-8 (FINAL) updates (50 artists).")


if __name__ == "__main__":
    main()
