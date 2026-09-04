#!/usr/bin/env python3
"""One-off script: applies batch-3 gallery/press research (artists 41-90,
alphabetical, per DOCKETS.md) directly to ARTIST_DATA/dockets.html.
Skips ada-cruz, sonia-louise-davis, embah, adebisi-fabunmi (already
researched)."""

from docket_html_utils import DOCKETS_HTML, apply_update, li


def main():
    text = DOCKETS_HTML.read_text(encoding="utf-8")

    text = apply_update(
        text, "cameron-clayborn",
        shown_at=[
            li("Los Angeles County Museum of Art", "https://casawabi.org/en/wabi_artist/cameron-clayborn/", "bio/exhibition list"),
            li("Hamburger Bahnhof, Berlin", "https://flash---art.com/article/cameron-clayborn/", "“nothing left to be”"),
            li("Simone Subal Gallery", "https://simonesubal.com/artists/cameron-clayborn/"),
        ],
        press=[li("Flash Art", "https://flash---art.com/article/cameron-clayborn/")],
        quality=(1, 3, 1, 1), status_draft=True,
    )

    text = apply_update(
        text, "taha-clayton",
        shown_at=[
            li("Tremaine Gallery, The Hotchkiss School", "https://www.hotchkiss.org/post-page/~board/art-news/post/tremaine-gallery-presents-historic-presence-featuring-taha-clayton", "“Historic Presence” (2026)"),
            li("LatchKey Gallery", "https://www.latchkeygallery.com/taha-clayton"),
        ],
        press=[li("Chronogram — “Parting Shot: Taha Clayton's Soldier of Love”", "https://www.chronogram.com/arts/parting-shot-taha-claytons-soldier-of-love-january-2022-14521376/")],
        quality=(1, 2, 1, 0), status_draft=True,
    )

    text = apply_update(
        text, "mike-cloud",
        shown_at=[
            li("MCA Chicago", "https://visit.mcachicago.org/exhibitions/chicago-works-mike-cloud-worldless-obstruction/", "“Chicago Works: Mike Cloud”"),
            li("Thomas Erben Gallery, New York", "https://ocula.com/art-galleries/thomas-erben-gallery/exhibitions/mike-cloud/", "“Tears in Abstraction” (2019)"),
        ],
        press=[li("ARTnews — “Mike Cloud Invents a New Kind of Portrait Painting”", "https://www.artnews.com/art-news/artists/mike-cloud-profile-thomas-erben-13489/")],
        quality=(1, 2, 1, 2), status_draft=True,
    )

    text = apply_update(
        text, "derrick-alexis-coard",
        shown_at=[
            li("KARMA / Salon 94", "https://karmakarma.org/exhibitions/derrick-alexis-coard-ny-2024/press-release/", "“I Am that I Am” (2024)"),
            li("White Columns, New York", "https://www.whitecolumns.org/sections/exhibition.php?id=1329", "2014 solo show"),
            li("Project Ability, Glasgow", "https://www.project-ability.co.uk/exhibitions/derrick-alexis-coard/", "first solo show outside the US, curated by Matthew Higgs (2016)"),
        ],
        press=[li("Wallpaper*", "https://www.wallpaper.com/art/exhibitions-shows/derrick-alexis-coard-salon-94-new-york")],
        quality=(1, 3, 1, 1), status_draft=True,
        note="Birth-year conflict: this docket has b. 1961, but Salon 94/Ocula and other gallery bios give “born in 1981 in Brooklyn.” Everything else is unmistakably the same artist (bearded-Black-men portraiture made while living with schizoaffective disorder) — flagging rather than resolving the 20-year gap.",
    )

    text = apply_update(
        text, "king-cobra",
        shown_at=[
            li("Sikkema Malloy Jenkins", "https://www.smjny.com/ex20260327kingcobra", "“Heathens”"),
            li("Art21 (New York Close Up)", "https://art21.org/watch/new-york-close-up/doreen-garner-on-her-own-terms/"),
        ],
        press=[
            li("Daily Art Magazine — “Doreen Garner: The Artist Behind KING COBRA and Body Horror Sculptures”", "https://www.dailyartmagazine.com/doreen-garner/"),
            li("Cultured — “Artist King Cobra Hangs White Flesh on White Walls”", "https://www.culturedmag.com/article/2023/04/11/king-cobra-doreen-lynette-garner-white-flesh-art/"),
        ],
        quality=(1, 2, 2, 0), status_draft=True,
        note="Confirmed: KING COBRA is the working name of Doreen Lynette Garner, b. 1986, Philadelphia — matches this docket's b. 1986 exactly.",
    )

    text = apply_update(
        text, "brett-cook",
        shown_at=[
            li("Yerba Buena Center for the Arts", "https://ybca.org/event/brett-cook-liz-lerman-reflection-and-action/", "“Reflection & Action,” with Liz Lerman"),
            li("Smithsonian National Portrait Gallery", "https://www.unitedstatesartists.org/artists/brett-cook", "collection"),
        ],
        press=[li("KQED — “Brett Cook Reflects on 30 Years of Socially Conscious Art”", "https://www.kqed.org/arts/13928948/brett-cook-reflects-on-30-years-of-socially-conscious-art")],
        quality=(1, 2, 1, 1), status_draft=True,
        note="Likely the same artist as [[brett-cook-dizney]] under a shortened name — near-identical biography (tagger-to-muralist arc, “Reflection & Action” at YBCA). Flagging as a probable duplicate-name pair rather than merging the dockets.",
    )

    text = apply_update(
        text, "brett-cook-dizney",
        shown_at=[
            li("PPOW, New York", "https://www.kqed.org/arts/13928948/brett-cook-reflects-on-30-years-of-socially-conscious-art", "solo show"),
            li("New Museum of Contemporary Art", "https://www.kqed.org/arts/13928948/brett-cook-reflects-on-30-years-of-socially-conscious-art", "group exhibition"),
        ],
        press=[li("Harvard Gazette — “Politics and paint make a great mix”", "https://news.harvard.edu/gazette/story/2001/02/politics-and-paint-make-a-great-mix")],
        quality=(1, 2, 1, 1), status_draft=True,
        note="Confirmed: Studio Museum in Harlem Artist-in-Residence, 1997–98 — direct institutional tie. Likely the same artist as [[brett-cook]] under a later, shortened name (identical tagger-to-muralist biography). Flagging as a probable duplicate-name pair rather than merging the dockets.",
    )

    text = apply_update(
        text, "herv%C3%A9-cortinat",
        shown_at=[li("None found beyond his own site (hervecortinat.com); no third-party gallery record located.")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "kyrae-cowan",
        shown_at=[li("Olly Olly (per East City Art)", "https://www.eastcityart.com/openings-and-events/olly-olly-presents-revelationrevolution-group-exhibition/", "“Revelation/Revolution” group show, curated by Dawne Langford (2017)")],
        press=None,
        quality=(0, 1, 0, 0), status_draft=True,
        note="Distinct from the similarly-named “Kyra Cowan,” a Brisbane, Australia artist who also turned up in search — different person, different spelling. This docket's Kyrae Cowan is a 2021–2023 Hamiltonian Fellow working with organic pigments.",
    )
    text = apply_update(text, "kyrae-cowan", press=[li("None found beyond the Hamiltonian Fellowship bio.")], press_count=0)

    text = apply_update(
        text, "brandon-coley-cox",
        shown_at=[
            li("Grant Wood Art Colony, University of Iowa", "https://grantwood.uiowa.edu/fellows/brandon-coley-cox", "fellow"),
            li("Garis & Hahn Gallery", "https://www.mutualart.com/Exhibition/Yale-MFA-Painting-and-Printmaking-Gradua/9452704009719467", "Yale MFA Painting and Printmaking Graduates 2015"),
            li("A.I.R. Gallery", "https://www.artsy.net/artist/brandon-coley-cox"),
        ],
        press=[li("Long Road Projects", "http://longroadprojects.com/brandon-coley-cox")],
        quality=(1, 3, 1, 0), status_draft=True,
    )

    text = apply_update(
        text, "russell-craig",
        shown_at=[
            li("MoMA PS1", "https://justicelab.columbia.edu/events/russell-craig-exhibition", "“Marking Time: Art in the Age of Mass Incarceration”"),
            li("Philadelphia's Magic Gardens", "https://www.phillymagicgardens.org/event/blood-sweat-tears-works-russell-craig/", "“Blood, Sweat, and Tears,” first solo exhibition"),
            li("Jane Lombard Gallery", "https://www.janelombardgallery.com/artists/133-russell-craig/"),
        ],
        press=None,
        quality=(1, 3, 0, 1), status_draft=True,
    )
    text = apply_update(text, "russell-craig", press=[li("None found beyond gallery/market bios (Ocula, Artsy).")], press_count=0)

    text = apply_update(
        text, "leonard-daley",
        shown_at=[
            li("Cavin-Morris Gallery, New York", "https://whitehotmagazine.com/articles/mountaintop-at-cavin-morris-gallery/6435", "“Mountaintop”"),
            li("National Gallery of Jamaica", "https://nationalgalleryofjamaica.wordpress.com/2010/03/12/leonard-daley-1930-2006/"),
        ],
        press=[
            li("Hyperallergic — “Bold Spirits: The Jamaican Intuitives Ras Dizzy and Leonard Daley”", "https://hyperallergic.com/bold-spirits-the-jamaican-intuitives-ras-dizzy-and-leonard-daley/"),
            li("brutjournal — “Jamaica's Leonard Daley: Painter of Swirling Cosmic Visions”", "https://brutjournal.com/article/jamaicas-leonard-daley-painter-of-swirling-cosmic-visions-september-2022/"),
        ],
        quality=(1, 2, 2, 0), status_draft=True,
        note="Confirmed: 1930–2006, Point Hill, St. Catherine, Jamaica — matches this docket's 1930–2006 exactly.",
    )

    text = apply_update(
        text, "andrews-ofori-danso",
        shown_at=[li("None found beyond an Invaluable auction listing; no gallery or exhibition record located.")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "pat-davis",
        shown_at=[li("Brooklyn Museum", "https://www.studiomuseum.org/artists/pat-davis", "included in “We Wanted a Revolution: Black Radical Women, 1965–85”")],
        press=None,
        quality=(0, 1, 0, 1), status_draft=True,
        note="Identified via the museum's own held work, “Jamaican Sunset” (1976), and a photograph credited to Pat Davis in the Brooklyn Museum's “We Wanted a Revolution” exhibition record — no independent (non-museum) source confirms these are the same Pat Davis yet.",
    )
    text = apply_update(text, "pat-davis", press=[li("None found.")], press_count=0)

    text = apply_update(
        text, "walter-davis",
        shown_at=[li("None found beyond the museum's own artwork records (“Bird Flight,” 1979; “Black Bird Totem,” 1970); no independent gallery or exhibition source located.")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "c-daniel-dawson",
        shown_at=[
            li("Kamoinge Workshop", "https://www.kamoinge.com/c-daniel-dawson", "member; “Olaifa and Egypt,” 1978, in the Cincinnati Art Museum's Kamoinge retrospective"),
            li("Indigo Arts Alliance", "https://indigoartsalliance.me/c-daniel-dawson/", "namesake curatorial fellowship"),
        ],
        press=[li("Columbia African American and African Diaspora Studies — retirement feature", "https://afamstudies.columbia.edu/news/department-honors-retired-faculty-member-c-daniel-dawson")],
        quality=(2, 2, 1, 3), status_draft=True,
        note="Also served as the Studio Museum in Harlem's own curator of photography, film and video — a direct institutional tie beyond just being listed in the artist directory.",
    )

    text = apply_update(
        text, "t-j-dedeaux-norris",
        shown_at=[
            li("University Galleries, Illinois State University", "https://galleries.illinoisstate.edu/exhibitions/2021/tj-dedeaux-norris/", "“Second Line” (2021)"),
            li("Figge Art Museum", "https://figgeartmuseum.org/art/exhibitions/view/tj-dedeaux-norris-presents-the-estate-of-tameka-jenean-norris/206"),
            li("Walter Maciel Gallery", "https://artillerymag.com/t-j-dedeaux-norris/", "“Breach of Confidentiality,” debut solo show"),
        ],
        press=[li("Sixty Inches From Center — “T.J. Dedeaux-Norris: A Journey Through Art and Identity”", "https://sixtyinchesfromcenter.org/t-j-dedeaux-norris-a-journey-through-art-and-identity/")],
        quality=(2, 3, 1, 2), status_draft=True,
    )

    text = apply_update(
        text, "karoly-demeter",
        shown_at=[li("Kieselbach Gallery, Budapest", "https://www.kieselbach.hu/artist/demeter_-karoly_2628")],
        press=None,
        quality=(0, 1, 0, 0), status_draft=True,
    )
    text = apply_update(text, "karoly-demeter", press=[li("None found beyond the gallery's own artist page.")], press_count=0,
        note="Confirmed: 1892–1983 per Kieselbach Gallery — matches this docket's 1892–1983 exactly.")

    text = apply_update(
        text, "james-denmark",
        shown_at=[
            li("U.S. Department of State — Art in Embassies", "https://art.state.gov/personnel/james_denmark/"),
            li("Gallery Chuma, Charleston", "http://www.gallerychuma.com/james_denmark.htm"),
            li("Neema Fine Art Gallery", "https://neemagallery.com/collections/james-denmark"),
        ],
        press=[li("Narrative Network — “James Denmark: Artist Vibes from Low Country”", "https://www.narrativenetwork.net/james-denmark-artist-vibes-from-low-country/")],
        quality=(2, 3, 1, 3), status_draft=True,
        note="Confirmed: b. 1936, Winter Haven, FL — matches this docket's b. 1936 exactly.",
    )

    text = apply_update(
        text, "joseph-a-depace",
        shown_at=[li("None found.")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "delphine-desane",
        shown_at=[
            li("Luce Gallery, Turin", "https://www.lucegallery.com/artisti/delphine-desane", "first solo exhibition (2021) and “Refuge Poétique”"),
            li("Taymour Grahne Gallery, London", "https://artandculture.com/artists/delphine-desane/", "“Contemporary Domesticity” (2021)"),
        ],
        press=None,
        quality=(1, 2, 0, 3), status_draft=True,
        note="Own bio explicitly lists the Studio Museum in Harlem among the museums holding her work — a direct institutional tie.",
    )
    text = apply_update(text, "delphine-desane", press=[li("None found beyond market-listing sites (Artnet, Artsy, MutualArt).")], press_count=0)

    text = apply_update(
        text, "modou-dieng",
        shown_at=[
            li("Kavi Gupta Gallery", "https://kavigupta.com/artists/109-modou-dieng/"),
            li("193 Gallery, Paris", "https://www.193gallery.com/artists/62-modou-dieng-yacine/"),
        ],
        press=[li("University of Southern Indiana — “Internationally known artist, Modou Dieng, exhibiting at New Harmony Gallery of Contemporary Art”", "https://www.usi.edu/news/releases/2022/07/internationally-known-artist-modou-dieng-exhibiting-at-new-harmony-gallery-of-contemporary-art")],
        quality=(1, 2, 1, 0), status_draft=True,
        note="Own bio lists his work in “the collections of the Studio Museum in New York” — a direct institutional tie.",
    )

    text = apply_update(
        text, "vincent-s-dillard",
        shown_at=[li("None found beyond an Artsy auction-results page with no biography.")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "john-dowell",
        shown_at=[
            li("Arthur Ross Gallery, University of Pennsylvania", "https://arthurrossgallery.org/event/the-path-john-e-dowell-jr/", "“Paths to Freedom”"),
            li("African American Museum in Philadelphia", "https://www.inquirer.com/philly/entertainment/arts/john-dowell-cotton-exhibit-philadelphia-african-american-museum-20180925.html", "“Cotton: The Soft, Dangerous Beauty of the Past”"),
            li("James Oliver Gallery", "https://6abc.com/post/artist-john-dowell-jr-explores-life-experiences-exhibition-got-james-oliver-gallery-philadelphia/18019430/", "“I Got Through It” (2025)"),
        ],
        press=[li("PhillyVoice — “Five for Friday: Photographer John Dowell”", "https://www.phillyvoice.com/five-friday-photographer-john-dowell/")],
        quality=(2, 3, 1, 3), status_draft=True,
        note="Confirmed: b. 1941, Philadelphia native, Tyler School of Art professor emeritus — matches this docket's b. 1941 exactly.",
    )

    text = apply_update(
        text, "deshawn-dumas",
        shown_at=[
            li("Museum of the African Diaspora (MoAD)", "https://www.moadsf.org/exhibition/moad-emerging-artists-presents-deshawn-dumas/"),
            li("Ethan Cohen Gallery", "https://www.ecfa.com/exhibitions/66-deshawn-dumas-holocene-extinction/", "“Holocene Extinction” (2017)"),
            li("Janet Kurnatowski Gallery, Brooklyn", "https://artcritical.com/2013/05/27/deshawn-dumas/", "“Future Primitive”"),
        ],
        press=[li("artcritical — “The World isn't a Monochrome: In the Studio with DeShawn Dumas”", "https://artcritical.com/2013/05/27/deshawn-dumas/")],
        quality=(2, 3, 1, 1), status_draft=True,
    )

    text = apply_update(
        text, "delano-dunn",
        shown_at=[
            li("Lesley Heller Gallery", "https://www.lesleyheller.com/exhibitions/20190417-delano-dunn-phantom-paradise", "“Phantom Paradise”"),
            li("Montague Contemporary", "https://www.montaguecontemporary.com/exhibitions/54-the-thrill-is-gone-delano-dunn/works/", "“The Thrill Is Gone” (2025)"),
            li("Wassaic Project", "https://www.wassaicproject.org/exhibitions/delano-dunn-echoes-in-the-margin", "“Echoes in the Margin,” curated by Mickalene Thomas"),
        ],
        press=[li("Hyperallergic — “Finding Darkness, Pain, and Jubilance Under the Rainbow”", "https://hyperallergic.com/363110/finding-darkness-pain-and-jubilance-under-the-rainbow/")],
        quality=(2, 3, 1, 0), status_draft=True,
        note="Confirmed: b. 1978, Los Angeles — matches this docket's b. 1978 exactly.",
    )

    text = apply_update(
        text, "andile-dyalvane",
        shown_at=[
            li("Friedman Benda, New York", "https://www.friedmanbenda.com/artists/andile-dyalvane/", "four exhibitions, incl. “OoNomathotholo: Ancestral Whispers” (2024)"),
            li("Southern Guild, Cape Town", "https://southernguild.com/artists/andile-dyalvane", "“iNgqweji” (2025–26)"),
        ],
        press=[li("Designboom — “I used clay as a tool to heal”", "https://www.designboom.com/art/andile-dyalvane-interview-oonomathotholo-ancestral-whispers-friedman-benda-new-york-09-11-2024/")],
        quality=(1, 2, 1, 3), status_draft=True,
        note="Confirmed: b. 1978, Ngobozana, Eastern Cape, South Africa — matches this docket's b. 1978 exactly.",
    )

    text = apply_update(
        text, "touhami-ennadre",
        shown_at=[
            li("Mohammed VI Museum of Modern and Contemporary Art, Rabat", "https://loeildelaphotographie.com/en/mohammed-vi-museum-of-modern-and-contemporary-art-touhami-ennadre-qasida-noire/", "“Qasida Noire” (2022–23)"),
            li("Siilk Gallery", "https://siilkgallery.com/artists/touhami-ennadre/"),
        ],
        press=[li("Hespress — “Black, white and human: Photographer Touhami Ennadre on his life's work”", "https://en.hespress.com/51247-black-white-and-human-photographer-touhami-ennadre-on-his-lifes-work-quest-to-give-back.html")],
        quality=(2, 2, 1, 5), status_draft=True,
    )

    text = apply_update(
        text, "mel-ettrick",
        shown_at=[li("None found for “Mel Ettrick.” A “Michelle Ettrick” — ceramic sculptor, “JUST A MOMENT” at FOCUS Gallery/Penland (2021) — is a plausible nickname match, but nothing ties her to this docket's Studio Museum listing.")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "jose-a-figueroa",
        shown_at=[
            li("North Dakota Museum of Art", "https://ndmoa.com/2001/03/jose-alberto-figueroa/"),
            li("Museum of Fine Arts, Houston", "https://www.mfah.org/press/navigating-the-waves-contemporary-cuban-photography-opens-september-29-2024-in-the-nancy-and-rich-kinder-building-of-the-mfah", "“Navigating the Waves: Contemporary Cuban Photography” (2024)"),
            li("Estudio Figueroa-Vives, Havana", "https://universes.art/en/specials/the-permanent-journey/jose-a-figueroa", "gallery he co-founded"),
        ],
        press=[li("Random Lengths News — “Figueroa on Figueroa”", "https://www.randomlengthsnews.com/archives/2013/06/21/figueroa-on-figueroa/3811")],
        quality=(2, 3, 1, 1), status_draft=True,
    )

    text = apply_update(
        text, "kohshin-finley",
        shown_at=[
            li("Jeffrey Deitch, Los Angeles", "https://deitch.com/los-angeles/exhibitions/kohshin-finley-still-life", "“Still Life”"),
            li("The Broad", "https://www.thebroad.org/events/free-soul-nation-gallery-talks-kohshin-finley", "“Soul of a Nation” gallery talk"),
            li("Various Small Fires", "https://www.vsf.la/exhibitions/118-kohshin-finley-eight-artworks/overview/"),
        ],
        press=[li("Dallas Morning News — “Kohshin Finley paints with legacy in mind”", "https://www.dallasnews.com/arts-entertainment/visual-arts/2022/10/27/kohshin-finley-paints-with-legacy-in-mind-for-him-and-his-subjects/")],
        quality=(1, 3, 1, 0), status_draft=True,
    )

    text = apply_update(
        text, "david-fludd",
        shown_at=[
            li("MacDowell", "https://www.macdowell.org/artists/david-fludd", "Fellow"),
            li("Petrucci Family Foundation Collection of African American Art", "https://pffcollection.com/artists/david-fludd/"),
            li("Akron Art Museum", "https://mainstreetartscs.org/blog/air-david-fludd/", "“RETOLD: African American Art and Folklore”"),
        ],
        press=[li("BOMB Magazine", "https://bombmagazine.org/author/david-fludd/")],
        quality=(2, 3, 1, 2), status_draft=True,
        note="Confirmed: b. 1965, New York City; Studio Museum in Harlem Artist-in-Residence — matches this docket's b. 1965 exactly and ties directly to the museum.",
    )

    text = apply_update(
        text, "shaunté-gates",
        shown_at=[
            li("Sperone Westwater", "https://www.speronewestwater.com/artists/shaunte-gates"),
            li("Marc Straus Gallery", "https://marcstraus.com/artists/98-shaunte-gates/", "“The Night Before: Poppies & Parachutes” (2026)"),
            li("Virginia Tech Center for the Arts", "https://artscenter.vt.edu/exhibitions/shaunte-gates.html", "solo exhibition (2025)"),
        ],
        press=[li("Musée Magazine", "https://museemagazine.com/culture/2026/2/4/shaunt-gates-the-night-before-poppies-amp-parachutes-marc-straus-gallery")],
        quality=(2, 3, 1, 0), status_draft=True,
        note="Own bio confirms “an acquisition by the Studio Museum in Harlem's Collection” — a direct institutional tie.",
    )

    text = apply_update(
        text, "buraimoh-gbadamosi",
        shown_at=[li("Tate Modern", "https://www.tate.org.uk/whats-on/tate-modern/nigerian-modernism/exhibition-guide", "“Nigerian Modernism”")],
        press=None,
        quality=(0, 1, 0, 0), status_draft=True,
        note="Birth-year conflict: this docket has 1925–2014, but the National Gallery of Art (Nigeria) profile of the Osogbo movement gives “born in 1936.” Everything else matches (Osun-Osogbo Sacred Groves shrine artist; “Good Deed of Every Man,” 1965, gouache and beads on plywood, is explicitly in the Studio Museum's own collection) — flagging the date conflict rather than resolving it.",
    )
    text = apply_update(text, "buraimoh-gbadamosi", press=[li("None found beyond the Tate/NGA institutional pages.")], press_count=0)

    text = apply_update(
        text, "justin-georges",
        shown_at=[li("None found beyond the Studio Museum's own artist page (listed there as “Justin George”).")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "rennie-george",
        shown_at=[li("None found. The only “Rennie George”/“George Rennie” hits are an unrelated Scottish landscape painter (1874–1953) and a 19th-century sculptor — different people.")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "justine-georges",
        shown_at=[li("None found.")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "paul-giovanopoulos",
        shown_at=[
            li("Larcada Gallery, New York", "https://www.askart.com/artist/Paul_A_Giovanopoulos/28664/Paul_A_Giovanopoulos.aspx"),
            li("Louis K. Meisel Gallery, New York", "https://www.askart.com/artist/Paul_A_Giovanopoulos/28664/Paul_A_Giovanopoulos.aspx"),
        ],
        press=None,
        quality=(1, 2, 0, 2), status_draft=True,
        note="Confirmed: b. 1939, Kastoria, Greece — matches this docket's b. 1939 exactly.",
    )
    text = apply_update(text, "paul-giovanopoulos", press=[li("None found beyond auction/market databases (AskArt, Artnet, Invaluable).")], press_count=0)

    text = apply_update(
        text, "simon-gouverneur",
        shown_at=[
            li("National Gallery of Art", "https://www.nga.gov/artists/42660-simon-gouverneur"),
            li("Smithsonian American Art Museum", "https://americanart.si.edu/artist/simon-gouverneur-32152"),
            li("Curator's Office, Washington DC", "https://www.artnet.com/artists/simon-gouverneur/biography", "“Mystic Logic: Works from the Estate of Simon Gouverneur”"),
        ],
        press=None,
        quality=(1, 3, 0, 3), status_draft=True,
        note="Own bio's collection list explicitly includes “the Studio Museum in New York” — a direct institutional tie. Confirmed: 1934–1990, matches this docket's 1934–1990 exactly.",
    )
    text = apply_update(text, "simon-gouverneur", press=[li("None found beyond museum/gallery bios.")], press_count=0)

    text = apply_update(
        text, "cameron-granger",
        shown_at=[
            li("Kate Werble Gallery, New York", "https://curatorsintl.org/collaborators/26277-cameron-granger", "solo exhibition (2025)"),
            li("Queens Museum", "https://queensmuseum.org/exhibition/cameron-a-granger-9999/", "“9999”"),
            li("Contemporary Arts Center, Cincinnati", "https://www.contemporaryartscenter.org/visit/exhibitions/2022/09/cameron-granger-the-cartographer-tries-to-map-a-way-to-heaven", "“The Cartographer Tries to Map a Way to Heaven”"),
        ],
        press=[li("Cultured — “Cameron A. Granger Makes Pseudo-Documentaries”", "https://www.culturedmag.com/article/2024/11/21/young-artist-cameron-a-granger-interview/")],
        quality=(2, 3, 1, 1), status_draft=True,
        note="Confirmed: alum of the Studio Museum in Harlem's AIR program (2021–22) — a direct institutional tie.",
    )

    text = apply_update(
        text, "ray-grist",
        shown_at=[
            li("Cinque Gallery", "https://raygrist.com/exhibitions", "early exhibitions, 1969–70, after debuting at the Studio Museum in Harlem"),
            li("Kenkelaba Gallery", "https://raygrist.com/exhibitions", "“The Search for Freedom: African American Abstract Painting, 1945–1975” (1991)"),
        ],
        press=None,
        quality=(1, 2, 0, 2), status_draft=True,
        note="Confirmed: first exhibited at the Studio Museum in Harlem itself in 1969–70, per his own exhibition history — a direct institutional tie; trained under Bob Blackburn (Printmaking Workshop), matching this docket's Print/Work on Paper medium.",
    )
    text = apply_update(text, "ray-grist", press=[li("None found beyond his own exhibitions page.")], press_count=0)

    text = apply_update(
        text, "alteronce-gumby",
        shown_at=[
            li("Nicola Vassell Gallery", "https://www.nicolavassell.com/artists/54-alteronce-gumby/", "“Prince of the Far Rainbow” (2024)"),
            li("Anderson Collection at Stanford University", "https://anderson.stanford.edu/exhibitions/alteronce-gumby/", "first West Coast museum exhibition"),
            li("Allentown Art Museum", "https://www.allentownartmuseum.org/exhibitions/alteronce-gumby-dark-matter/", "“Dark Matter” (2022)"),
        ],
        press=[li("Surface — “Alteronce Gumby is Asking the Hard Questions”", "https://www.surfacemag.com/articles/alteronce-gumby-interview/")],
        quality=(2, 3, 1, 2), status_draft=True,
    )

    text = apply_update(
        text, "roy-gumpel",
        shown_at=[li("Ruby Gallery, Kingston NY", "https://www.chronogram.com/arts/parting-shot-roy-gumpel-2214730/", "“How to Work the Machine”")],
        press=[li("The Sun Magazine", "https://www.thesunmagazine.org/authors/10753-roy-gumpel")],
        quality=(1, 1, 1, 2), status_draft=True,
        note="Confirmed: b. 1956, Port Chester, NY — matches this docket's b. 1956 exactly.",
    )

    text = apply_update(
        text, "chase-hall",
        shown_at=[
            li("David Kordansky Gallery", "https://www.davidkordanskygallery.com/artist/chase-hall", "“Halfrican” (2024)"),
            li("SCAD Museum of Art", "https://www.scadmoa.org/exhibitions/the-close-of-day", "solo exhibition (2023)"),
            li("Parrish Art Museum", "https://parrishart.org/exhibitions/fresh-paint-chase-hall/", "“Fresh Paint”"),
        ],
        press=[li("Artnet News — “Breakout Painter Chase Hall Hits at the Heart of Race and Fatherhood”", "https://news.artnet.com/art-world/chase-hall-2651546")],
        quality=(2, 3, 1, 0), status_draft=True,
        note="Confirmed: b. 1993, St. Paul, MN — matches this docket's b. 1993 exactly.",
    )

    text = apply_update(
        text, "russell-hamilton",
        shown_at=[
            li("Second Street Gallery", "https://www.secondstreetgallery.org/home-russell-hamilton"),
            li("Minneapolis College of Art and Design", "https://www.mcad.edu/faculty/russell-hamilton", "faculty page"),
        ],
        press=None,
        quality=(1, 2, 0, 0), status_draft=True,
        note="Confirmed: Studio Museum in Harlem Artist-in-Residence, per his own MCAD faculty bio — a direct institutional tie. NOTE: there is also a separate [[russell-m-hamilton]] docket for a same-name artist; the Tamarind Institute master printmaker bio (1950–2014) was attributed there instead, based on medium (Work on Paper/printmaking) rather than this MFA sculptor's — worth double-checking if either docket gets a closer review.",
    )

    text = apply_update(
        text, "russell-m-hamilton",
        shown_at=[li("Exhibit 208, Albuquerque", "http://exhibit208.com/artists-/russell-hamilton/1", "co-director")],
        press=None,
        quality=(0, 1, 0, 0), status_draft=True,
        note="Tentatively identified as the Russell Hamilton (1950–2014) who was a master printmaker at the Tamarind Institute, Santa Fe — the Work on Paper medium fits better than the MFA sculptor bio attributed to the separate [[russell-hamilton]] docket, but the museum gives no dates to confirm this split. Worth a closer look to see whether these two dockets are actually the same person.",
    )
    text = apply_update(text, "russell-m-hamilton", press=[li("None found.")], press_count=0)

    DOCKETS_HTML.write_text(text, encoding="utf-8")
    print("Applied batch-3 updates.")


if __name__ == "__main__":
    main()
