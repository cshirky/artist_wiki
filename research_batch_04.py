#!/usr/bin/env python3
"""One-off script: applies batch-4 gallery/press research (artists 91-140,
alphabetical, per DOCKETS.md) directly to ARTIST_DATA/dockets.html."""

from docket_html_utils import DOCKETS_HTML, apply_update, li


def main():
    text = DOCKETS_HTML.read_text(encoding="utf-8")

    text = apply_update(
        text, "walter-lobyn-hamilton",
        shown_at=[
            li("Newfields (IMA)", "https://discovernewfields.org/newsroom/what-i-have-you-have", "“What I Have You Have” (2023-24)"),
            li("Long-Sharp Gallery", "https://www.nuvo.net/arts/review-walter-lobyn-hamilton-at-long-sharp-gallery/article_0e923502-23bb-11e8-b364-fbb0ba2dcf11.html", "“Narrative Not Included”"),
        ],
        press=[li("Erato Magazine", "https://eratomagazine.com/2024/07/04/walter-lobyn-hamilton-spins-albums-into-art-a-review-of-what-i-have-you-have/")],
        quality=(1, 2, 1, 0), status_draft=True,
    )

    text = apply_update(
        text, "ranu-harding",
        shown_at=[li("None found.")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "kay-hassan",
        shown_at=[
            li("Jack Shainman Gallery", "https://www.jackshainman.com/artists/kay-hassan/", "“Everyday People”"),
            li("Johannesburg Art Gallery", "https://africanah.org/kay-hassan/", "“Urbanation” (2008)"),
            li("Kunsthalle Bern", "https://ocula.com/artists/kay-hassan/"),
        ],
        press=[li("OkayAfrica", "https://www.okayafrica.com/kay-hassan-everyday-people-jack-shainman-gallery-nyc/")],
        quality=(3, 3, 1, 5), status_draft=True,
        note="Confirmed: b. 1956, Johannesburg — matches this docket's b. 1956 exactly.",
    )

    text = apply_update(
        text, "rosalyn-hawthorne",
        shown_at=[li("None found.")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "frederick-hayes",
        shown_at=[
            li("Patricia Sweetow Gallery", "https://www.patriciasweetowgallery.com/artists/frederick-hayes/"),
            li("Cindy Rucker Gallery", "https://www.cindyruckergallery.com/fred-hayes", "“Local Heads”"),
            li("Hallwalls Contemporary Arts Center", "https://newamericanpaintings.com/artists/frederick-hayes"),
        ],
        press=[li("Highbrow Magazine — “Artist Frederick Hayes Sheds Light on the Human Condition”", "https://www.highbrowmagazine.com/10432-artist-frederick-hayes-sheds-light-human-condition-new-exhibit")],
        quality=(2, 3, 1, 1), status_draft=True,
        note="Confirmed: b. 1955, Atlanta — matches this docket's b. 1955 exactly. Drawings are also in the Studio Museum in Harlem's own collection per his bio.",
    )

    text = apply_update(
        text, "gregory-henry",
        shown_at=[li("None found.")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "stephanie-hill",
        shown_at=[li("None found.")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "arnold-c-hinton",
        shown_at=[li("Artsy — listing for “Sack of Salt”", "https://www.artsy.net/artwork/arnold-hinton-sack-of-salt", "a 1976 print of the same title as the museum's 1992 held work")],
        press=[li("None found.")], press_count=0,
        quality=(0, 1, 0, 0), status_draft=True,
    )

    text = apply_update(
        text, "wayne-hodge",
        shown_at=[
            li("Smack Mellon", "https://www.smackmellon.org/artist/wayne-hodge/"),
            li("The Studio Museum in Harlem", "https://www.hallwalls.org/visual/5711.html", "“The Bearden Project” (2011) and “The Shadows Took Shape”"),
            li("Contemporary Arts Museum Houston / Walker Art Center / YBCA", "https://ybca.org/artist/wayne-hodge/", "“The Radical Presence” tour"),
        ],
        press=None,
        quality=(2, 0, 3, 0), status_draft=True,
    )
    text = apply_update(text, "wayne-hodge", press=[li("None found beyond gallery/institutional pages.")], press_count=0)

    text = apply_update(
        text, "reggie-burrows-hodges",
        shown_at=[
            li("Karma", "https://karmakarma.org/exhibitions/reggie-burrows-hodges-la-2025/press-release/", "“Authorities of Reason” (2025)"),
            li("Getty", "https://www.getty.edu/exhibitions/reggie-burrows-hodges/", "“A Theater of Passions”"),
            li("Addison Gallery of American Art", "https://addison.andover.edu/new-suite-of-works-by-reggie-burrows-hodges-opens-september-1/", "“Turning a Big Ship,” first solo museum show"),
        ],
        press=None,
        quality=(1, 3, 0, 1), status_draft=True,
        note="Confirmed: b. 1965, Compton, CA — matches this docket's b. 1965 exactly.",
    )
    text = apply_update(text, "reggie-burrows-hodges", press=[li("None found beyond gallery/museum pages.")], press_count=0)

    text = apply_update(
        text, "fred-holland",
        shown_at=[
            li("Jack Tilton Gallery", "https://www.jacktiltongallery.com/exhibitions/fred-holland/biography", "showing there since 2009"),
            li("MoMA PS1 / Newark Museum / The Drawing Center", "https://news.artnet.com/market/fred-holland-artist-obituary-446093"),
        ],
        press=[li("artcritical — “The Journey of Life is Circular: Fred Holland, 1951 to 2016”", "https://artcritical.com/2016/05/26/lilly-wei-on-fred-holland/")],
        quality=(2, 2, 1, 3), status_draft=True,
        note="Confirmed: 1951–2016 — matches this docket's 1951–2016 exactly. Also exhibited paintings/sculptures at the Studio Museum in Harlem itself per his obituary.",
    )

    text = apply_update(
        text, "jacqui-holmes",
        shown_at=[li("None found. A stained-glass artist of the same name (Port Elizabeth, South Africa) turned up but nothing ties her to this docket's Studio Museum listing.")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "charles-hoppe",
        shown_at=[li("None found.")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "patricia-howard",
        shown_at=[li("None found beyond auction/market-listing sites (MutualArt, Saatchi Art); no gallery or press record located.")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "jibade-khalil-huffman",
        shown_at=[
            li("Anat Ebgi Gallery", "https://anatebgi.com/exhibitions/jibade-khalil-huffman-control/", "“Control” (2024)"),
            li("Halsey Institute of Contemporary Art", "https://www.kmacmuseum.org/jibadekhalilhuffman"),
            li("Tufts University Art Gallery", "https://anatebgi.com/artists/jibade-khalil-huffman/", "“Now That I Can Dance”"),
        ],
        press=[li("Hypebeast", "https://hypebeast.com/2024/11/jibade-khalil-huffman-control-exhibition-anat-egbi")],
        quality=(2, 3, 1, 3), status_draft=True,
        note="Confirmed: b. 1981, Detroit — matches this docket's b. 1981 exactly.",
    )

    text = apply_update(
        text, "manuel-hughes",
        shown_at=[
            li("Kenkeleba Gallery", "https://hearnefineart.com/artists/51-manuel-hughes/biography/"),
            li("O.K. Harris, New York", "https://www.artsandartists.org/hechinger-collection/collection-database/manuel-hughes/"),
            li("Hammond Harkins Galleries", "https://www.carterburdengallery.org/manuel-hughes"),
        ],
        press=[li("St. Louis Public Radio — “Artist Manuel Hughes Reflects On His African American Experience In St. Louis”", "https://www.stlpr.org/arts/2013-03-29/artist-manuel-hughes-reflects-on-his-african-american-experience-in-st-louis")],
        quality=(2, 3, 1, 1), status_draft=True,
        note="Birth-year note: this docket has b. 1940; bios elsewhere give “born in 1938” — close enough it may just be a source discrepancy, but flagging rather than resolving it. Own bio's museum list explicitly includes “the Studio Museum of Harlem” — a direct institutional tie.",
    )

    text = apply_update(
        text, "timothy-yanick-hunter",
        shown_at=[
            li("COOPER COLE / Bradley Ertaskiran", "https://artviewer.org/timothy-yanick-hunter-at-cooper-cole-toronto-and-bradley-ertaskiran-montreal/", "“Antecedent Conditions For A Landslide”"),
            li("Art Gallery of Ontario", "https://ago.ca/agoinsider/timothy-yanick-hunter"),
            li("Oakville Galleries", "https://partnersinart.ca/projects/timothy-yanick-hunter-collapse-and-incompletion/", "“Collapse and Incompletion,” first solo show"),
        ],
        press=[li("The Brooklyn Rail — “Noise / Grain”", "https://brooklynrail.org/2024/11/artseen/timothy-yanick-hunter-noise-grain/")],
        quality=(2, 3, 1, 1), status_draft=True,
        note="Own bio confirms his work is in “the institutional collections of The Studio Museum in Harlem” — a direct tie.",
    )

    text = apply_update(
        text, "jerald-ieans",
        shown_at=[
            li("The Studio Museum in Harlem", "http://www.solomonprojects.com/artistpage/ieans/bio.html", "included in Thelma Golden's “Freestyle” (2001)"),
            li("Saint Louis Art Museum", "https://www.maune.com/artists/jerald-ieans", "youngest artist given a solo “Currents” show; “On Being Blue” (2007)"),
        ],
        press=[li("Artforum (January 2002) — introduced by Robert Storr", "http://www.solomonprojects.com/artistpage/ieans/bio.html")],
        quality=(1, 2, 1, 1), status_draft=True,
        note="Confirmed: included in the Studio Museum in Harlem's own “Freestyle” (2001), curated by Thelma Golden — a direct institutional tie.",
    )

    text = apply_update(
        text, "eldridge-suggs-iii",
        shown_at=[li("None found beyond the museum's own collection records (“John Henry,” “Michelle in Grace,” “Protest,” all 1970; “Don Quixote Ready for Battle,” 1969).")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "joseph-joe-s-lewis-iii",
        shown_at=[
            li("UC Irvine, Claire Trevor School of the Arts", "https://art.arts.uci.edu/joseph-s-lewis-iii", "professor and former dean"),
            li("Fashion Moda, New York", "https://en.wikipedia.org/wiki/Joe_Lewis_(artist)", "co-founding director"),
        ],
        press=None,
        quality=(2, 0, 3, 0), status_draft=True,
        note="IMPORTANT: this docket's artist appears to already have a Wikipedia article, under the shortened name “Joe Lewis (artist)” (https://en.wikipedia.org/wiki/Joe_Lewis_(artist)) — bio matches exactly (b. 1953 NYC, Fashion Moda co-founder, UC Irvine art dean, president of the Noah Purifoy Foundation). The automated matcher likely missed it because the docket's full name (“Joseph (\"Joe\") S. Lewis III”) doesn't match the article title. Worth adding to MANUAL_WIKI_MATCHES and moving this entry to ARTIST_ERRATA.md rather than continuing to research it as a no-Wikipedia docket.",
    )

    text = apply_update(
        text, "alex-jackson",
        shown_at=[
            li("Jenkins Johnson Gallery", "https://www.jenkinsjohnsongallery.com/artists/51-alex-jackson/"),
            li("Steven Zevitas Gallery", "https://www.stevenzevitasgallery.com/alex-jackson-artist-page", "“Earthgrazer” (2023)"),
            li("Elmhurst Art Museum", "https://theoffingmag.com/art/alex-jacksons-mythologies-of-survival/"),
        ],
        press=[li("The Offing — “Alex Jackson's Mythologies of Survival”", "https://theoffingmag.com/art/alex-jacksons-mythologies-of-survival/")],
        quality=(1, 3, 1, 0), status_draft=True,
        note="Own bio's collection list includes the Studio Museum in Harlem — a direct institutional tie.",
    )

    text = apply_update(
        text, "duron-jackson",
        shown_at=[
            li("Brooklyn Museum", "https://www.brooklynmuseum.org/exhibitions/raw_cooked_jackson", "“Raw/Cooked” solo exhibition"),
            li("Zidoun-Bossuyt Gallery", "https://zidoun-bossuyt.com/artists/duron-jackson/"),
            li("Aljira, a Center for Contemporary Art", "https://www.prnewswire.com/news-releases/aljira-announces-november-18-opening-of-duron-jackson-the-missing---an-exhibition-confronting-the-reality-of-mass-incarceration-in-america-300547360.html", "“The Missing” (2017)"),
        ],
        press=[li("Artillery Magazine", "https://artillerymag.com/duron-jackson/")],
        quality=(1, 3, 1, 0), status_draft=True,
        note="Confirmed: b. 1965, Brooklyn — matches this docket's b. 1965 exactly.",
    )

    text = apply_update(
        text, "gerald-jackson",
        shown_at=[
            li("Allan Stone Gallery", "https://brooklynrail.org/2021/12/artseen/Gerald-Jackson/", "represented there 1968–1990"),
            li("Gordon Robichaux", "https://www.gordonrobichaux.com/artists/jackson-gerald"),
            li("Kienzle Art Foundation, Berlin", "https://www.frieze.com/article/gerald-jackson-los-angeles-2022-review", "“Keep Looking: Works from 1978–2025,” first European show"),
        ],
        press=[li("Frieze — “Gerald Jackson Transcends the Self”", "https://www.frieze.com/article/gerald-jackson-los-angeles-2022-review")],
        quality=(2, 3, 1, 3), status_draft=True,
        note="Confirmed: b. 1936, Chicago — matches this docket's b. 1936 exactly.",
    )

    text = apply_update(
        text, "reginald-jackson",
        shown_at=[li("TheHistoryMakers biography", "https://www.thehistorymakers.org/biography/reginald-l-jackson", "lists his work/papers as held by the Studio Museum in Harlem among other institutions")],
        press=None,
        quality=(0, 0, 0, 0), status_draft=False,
        note="Thin: identified as Reginald L. Jackson, emeritus professor of communications at Simmons University and artist emeritus at Northeastern's African American Master Artists in Residence Program — plausible but not conclusively tied to this docket's museum listing.",
    )
    text = apply_update(text, "reginald-jackson", press=[li("None found.")], press_count=0)

    text = apply_update(
        text, "walter-c-jackson",
        shown_at=[
            li("Eric Firestone Gallery", "https://www.ericfirestonegallery.com/artists/walter-c-jackson", "“Spirit Keepers” and The Armory Show 2024"),
            li("Museum of Modern Art", "https://www.moma.org/artists/134443-walter-c-jackson", "“Just Above Midtown”"),
        ],
        press=None,
        quality=(1, 2, 0, 0), status_draft=True,
        note="Confirmed: b. 1940, Studio Museum in Harlem Artist-in-Residence in 1982 — a direct institutional tie and exact date match to this docket's b. 1940.",
    )
    text = apply_update(text, "walter-c-jackson", press=[li("None found beyond gallery pages.")], press_count=0)

    text = apply_update(
        text, "feburary-james",
        shown_at=[
            li("Ross + Kramer Gallery", "https://www.rkgallery.com/artists/february-james/"),
            li("Anthony Gallery, Chicago", "https://anthonygallery.com/ag-artist/february-james/", "“Will Your Name Be My Love Song?”"),
        ],
        press=[li("Hypebeast — “February James Explores Black Identity and Sexuality at Luce Gallery”", "https://hypebeast.com/2020/6/february-james-i-painted-flowers-for-you-exhibition-luce-gallery")],
        quality=(1, 2, 1, 0), status_draft=True,
        note="The museum's own spelling, “Feburary,” appears to be a transcription of her real name, February James.",
    )

    text = apply_update(
        text, "njena-surae-jarvis",
        shown_at=[
            li("Corcoran Gallery of Art", "https://almalewis.org/artist/njena-surae-jarvis/"),
            li("Pennsylvania Academy of Fine Art", "https://almalewis.org/artist/njena-surae-jarvis/"),
            li("11th Street Bridge Park, Anacostia DC", "https://www.eastcityart.com/art-news/11th-street-bridge-park-announces-selection-of-major-commissioned-artwork-by-martha-jackson-jarvis-and-njena-surae-jarvis/", "public art commission with her mother, Martha Jackson Jarvis"),
        ],
        press=[li("East City Art", "https://www.eastcityart.com/art-news/11th-street-bridge-park-announces-selection-of-major-commissioned-artwork-by-martha-jackson-jarvis-and-njena-surae-jarvis/")],
        quality=(2, 3, 1, 2), status_draft=True,
        note="Own bio's exhibition list explicitly includes “the Studio Museum of Harlem” — a direct institutional tie.",
    )

    text = apply_update(
        text, "eliegene-jean",
        shown_at=[li("None found.")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "paul-jean",
        shown_at=[
            li("Galerie Bonheur", "https://galeriebonheur.com/artist/pauljean"),
            li("Myriam Nader Haitian Art Gallery", "https://artcloud.market/artist/paul-jean"),
        ],
        press=None,
        quality=(1, 0, 0, 0), status_draft=True,
    )
    text = apply_update(text, "paul-jean", press=[li("None found.")], press_count=0)

    text = apply_update(
        text, "noah-jemison",
        shown_at=[li("Skoto Gallery", "https://www.mutualart.com/Artist/Noah-Jemison/99F3442A8BD0EC33")],
        press=[li("The Art Newspaper (Nov. 2022) — “Just Above Midtown” at MoMA", "https://westwoodgallery.com/artworks/1726-joshua-charow-noah-jemison-in-his-williamsburg-loft-2023/")],
        quality=(1, 1, 1, 0), status_draft=True,
        note="Confirmed: b. 1943 — matches this docket's b. 1943 exactly.",
    )

    text = apply_update(
        text, "a-k-jenkins",
        shown_at=[li("Melanie Flood Projects, Portland", "https://collectordaily.com/artists/a-k-jenkins/", "“Demos/Desires” (2021)")],
        press=None,
        quality=(0, 1, 0, 0), status_draft=True,
    )
    text = apply_update(text, "a-k-jenkins", press=[li("None found.")], press_count=0)

    text = apply_update(
        text, "genesis-jerez",
        shown_at=[
            li("MoMA PS1", "https://www.culturetype.com/2022/01/18/on-view-see-images-from-studio-museum-in-harlems-artists-in-residence-exhibition-featuring-widline-cadet-jacolby-satterwhite-texas-isaiah-and-genesis-jerez-at-moma-ps1/", "“(Never) As I Was,” Studio Museum AIR 2020–21 group show"),
            li("Hauser & Wirth", "https://www.culturetype.com/2022/01/18/on-view-see-images-from-studio-museum-in-harlems-artists-in-residence-exhibition-featuring-widline-cadet-jacolby-satterwhite-texas-isaiah-and-genesis-jerez-at-moma-ps1/", "“The New Bend” (2022)"),
            li("Utah Museum of Contemporary Art", "https://utahmoca.org/exhibition/2021-doctorow-prize-winner-genesis-jerez/", "2021 Catherine Doctorow Prize winner"),
        ],
        press=[li("Culture Type", "https://www.culturetype.com/2022/01/18/on-view-see-images-from-studio-museum-in-harlems-artists-in-residence-exhibition-featuring-widline-cadet-jacolby-satterwhite-texas-isaiah-and-genesis-jerez-at-moma-ps1/")],
        quality=(1, 3, 1, 0), status_draft=True,
        note="Confirmed: Studio Museum in Harlem 2020–21 Artist-in-Residence — a direct institutional tie.",
    )

    text = apply_update(
        text, "david-l-johnson",
        shown_at=[
            li("Galerie Thomas Schulte, Berlin", "https://www.galeriethomasschulte.com/artists/180-david-l.-johnson/"),
            li("Theta, New York", "https://www.theta.nyc/davidljohnson"),
            li("Whitney Museum of American Art", "https://whitney.org/artists/20357", "Whitney Biennial 2026"),
        ],
        press=[li("BOMB Magazine — studio visit", "https://bombmagazine.org/articles/2023/01/11/studio-visit-david-l-johnson/")],
        quality=(2, 3, 1, 2), status_draft=True,
        note="Confirmed: b. 1993, New York City — matches this docket's b. 1993 exactly.",
    )

    text = apply_update(
        text, "oliver-johnson",
        shown_at=[
            li("Wildenstein Gallery, New York", "http://www.galleryfelicie.com/oliverbio.asp", "1979 show arranged by Felice and Roland Balay"),
            li("Whitney Museum of American Art", "https://whitney.org/artists/4546", "collection"),
        ],
        press=None,
        quality=(1, 0, 0, 0), status_draft=True,
        note="Identified as Oliver Johnson (b. 1948, Jacksonville FL), a self-taught artist who began painting in prison (Sing-Sing, Attica) — distinguished from an unrelated British artist of the same name (b. 1972, based in Valencia, Spain). Docket has no dates to confirm against, but the biography (African American, self-taught, 1970s NYC gallery breakthrough) fits a Studio Museum in Harlem connection well.",
    )
    text = apply_update(text, "oliver-johnson", press=[li("None found.")], press_count=0)

    text = apply_update(
        text, "jasmin-joseph",
        shown_at=[
            li("National Gallery of Art", "https://www.washingtonpost.com/entertainment/art/2024/10/23/haitian-art-national-gallery-review/", "“Spirit & Strength: Modern Art from Haiti” (2024)"),
            li("Watergate Gallery", "https://www.eastcityart.com/openings-and-events/haiti/"),
        ],
        press=[li("The Washington Post — “At the National Gallery, loving Haitian art is a patriotic act”", "https://www.washingtonpost.com/entertainment/art/2024/10/23/haitian-art-national-gallery-review/")],
        quality=(2, 2, 1, 2), status_draft=True,
    )

    text = apply_update(
        text, "william-joseph",
        shown_at=[li("None confirmed. A Denver sculptor/painter named William (Bill) Joseph (1926–2003) is a plausible candidate — public art commissions in eight states — but nothing ties him specifically to this docket's Studio Museum listing, and this docket has no dates to check against.")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "joyce-kalema",
        shown_at=[li("None found beyond the museum's own held work (2012 mixed-media piece, garden fence/enamel/spray paint).")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "lunga-kama",
        shown_at=[
            li("Stevenson Gallery, Cape Town", "https://www.slideshare.net/slideshow/curriculum-vitae-of-lunga-kama/46533300", "“Disguise” (2009)"),
            li("Tatham Art Gallery", "https://www.slideshare.net/slideshow/curriculum-vitae-of-lunga-kama/46533300", "A.R.T. Show (2011)"),
            li("Brundyn+ Gallery, Cape Town", "https://www.slideshare.net/slideshow/curriculum-vitae-of-lunga-kama/46533300", "“Demonstrations: Performing being Black” (2013)"),
        ],
        press=None,
        quality=(1, 3, 0, 1), status_draft=True,
    )
    text = apply_update(text, "lunga-kama", press=[li("None found beyond his own CV.")], press_count=0)

    text = apply_update(
        text, "martin-w-kane",
        shown_at=[li("None confirmed. A Scottish painter named Martin Kane (b. 1958, Cardiff; Jill George Gallery, London) turned up, but his birth year doesn't match this docket's b. 1952, and nothing ties him to a Studio Museum in Harlem connection.")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "james-h-karales",
        shown_at=[
            li("Howard Greenberg Gallery", "https://www.howardgreenberg.com/artists/69-james-karales/", "first major exhibition, 1999"),
            li("Rebekah Jacob Gallery", "https://www.rebekahjacobgallery.com/james-karales"),
            li("U.S. Department of State — Art in Embassies", "https://art.state.gov/personnel/james_karales/"),
        ],
        press=[li("The Eye of Photography Magazine", "https://loeildelaphotographie.com/en/james-karales-civil-rights-photographer-new-york/")],
        quality=(3, 3, 1, 5), status_draft=True,
        note="Confirmed: 1930–2002 — matches this docket's 1930–2002 exactly. Photographed the 1965 Selma-to-Montgomery march for Look magazine.",
    )

    text = apply_update(
        text, "paul-farwell-keene",
        shown_at=[
            li("Michener Art Museum", "https://michenerartmuseum.org/exhibition/paul-keene-his-art-and-legacy/", "“Paul Keene: His Art and Legacy”"),
            li("National Gallery of Art", "https://www.nga.gov/artists/34245-paul-keene"),
        ],
        press=None,
        quality=(2, 0, 2, 0), status_draft=True,
        note="Confirmed: 1920–2009, Tuskegee Airman, founding member of Galerie Huit in Paris, exhibited alongside Picasso and Léger at the Salon de Mai — matches this docket's 1920–2009 exactly.",
    )
    text = apply_update(text, "paul-farwell-keene", press=[li("None found beyond museum pages.")], press_count=0)

    text = apply_update(
        text, "william-keith",
        shown_at=[li("None found. Confirmed as a distinct, modern William Keith (January 20, 1929 – September 1, 2004) — not the famous 19th-century California landscape painter of the same name — but no exhibition record located yet.")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "lauren-kelley",
        shown_at=[
            li("New Museum", "https://www.laurenkelleyart.com/"),
            li("Spelman College Museum of Fine Art", "https://www.laurenkelleyart.com/"),
            li("The Kitchen, New York", "https://www.txstgalleries.org/lauren-kelley", "solo exhibition"),
        ],
        press=[li("Life+Times — “Artist Lauren Kelley Discusses Her Work and 'Twisted Sister'”", "https://lifeandtimes.com/artist-lauren-kelley-discusses-her-work-and-twisted-sister")],
        quality=(3, 3, 1, 5), status_draft=True,
        note="Confirmed: b. 1975 — matches this docket's b. 1975 exactly.",
    )

    text = apply_update(
        text, "khalif-kelly",
        shown_at=[
            li("The Studio Museum in Harlem", "https://africanah.org/khalif-kelly/", "Artist-in-Residence, July–October 2009"),
            li("Monica De Cardenas, Milan", "https://monicadecardenas.com/khalif-kelly/"),
            li("Santa Monica Museum of Art", "https://artmap.com/smmoa/exhibition/khalif-kelly-2009"),
        ],
        press=None,
        quality=(1, 3, 0, 0), status_draft=True,
        note="Confirmed: b. 1980, Nashville — matches this docket's b. 1980 exactly.",
    )
    text = apply_update(text, "khalif-kelly", press=[li("None found beyond gallery/market pages.")], press_count=0)

    text = apply_update(
        text, "michael-s-kendall",
        shown_at=[li("None confirmed. A “Mike Kendall” is an active Benicia, CA artist (Arts Benicia community), but nothing ties him to a Studio Museum in Harlem connection, and this docket has no dates to check against.")], shown_at_count=0,
        press=[li("None found.")], press_count=0,
    )

    text = apply_update(
        text, "john-kendrick",
        shown_at=[li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artists/john-kendrick", "Artist-in-Residence, 1974–75; painted a 1973 portrait of James Baldwin held in the museum's collection")],
        press=None,
        quality=(1, 0, 0, 0), status_draft=True,
        note="Confirmed: 1952–1982 — matches this docket's 1952–1982 exactly.",
    )
    text = apply_update(text, "john-kendrick", press=[li("None found.")], press_count=0)

    text = apply_update(
        text, "clifford-prince-king",
        shown_at=[
            li("Gordon Robichaux", "https://www.gordonrobichaux.com/artists/clifford-prince-king", "“Hush-a-bye Dreams” (2023)"),
            li("Public Art Fund", "https://www.publicartfund.org/exhibitions/view/clifford-prince-king-let-me-know-when-you-get-home/", "citywide bus-shelter/newsstand exhibition"),
            li("Light Work, Syracuse", "https://www.lightwork.org/archive/clifford-prince-king-we-used-to-lay-together/"),
        ],
        press=[li("Aperture — “Clifford Prince King's Tender Images about Sexuality and Belonging”", "https://aperture.org/editorial/clifford-prince-king-tender-photographs-about-love-and-friendship/")],
        quality=(2, 3, 1, 2), status_draft=True,
        note="Confirmed: b. 1993, Tucson, AZ — matches this docket's b. 1993 exactly. Work is also in the Studio Museum in Harlem's own permanent collection, per his bio.",
    )

    text = apply_update(
        text, "william-kitt",
        shown_at=[
            li("The Studio Museum in Harlem", "https://www.nypl.org/events/exhibitions/community-showcases/william-kitt-jesus-harlem", "“Inmates and Former Inmates, 1973”"),
            li("New York Public Library", "https://www.nypl.org/events/exhibitions/community-showcases/william-kitt-jesus-harlem", "“Jesus in Harlem” showcase"),
        ],
        press=None,
        quality=(1, 2, 0, 0), status_draft=True,
        note="Self-taught Harlem artist who began painting in 2003, per the NYPL feature — plausible fit for the museum's listing, though no birth date is available to cross-check.",
    )
    text = apply_update(text, "william-kitt", press=[li("None found.")], press_count=0)

    text = apply_update(
        text, "jas-knight",
        shown_at=[
            li("Bill Hodges Gallery", "https://whitehotmagazine.com/articles/solitary-figures-paintings-jas-knight/3231", "debut solo show (2015)"),
            li("Samek Art Museum", "https://museum.bucknell.edu/2015/08/10/jas-knight-euhemerized/", "“Euhemerized”"),
            li("Smithsonian — Men of Change", "https://menofchange.si.edu/exhibit/artist-pairings/jas-knight/"),
        ],
        press=[li("Whitehot Magazine — “Solitary Figures: The Paintings of Jas Knight”", "https://whitehotmagazine.com/articles/solitary-figures-paintings-jas-knight/3231")],
        quality=(1, 3, 1, 0), status_draft=True,
    )

    text = apply_update(
        text, "jeremy-kost",
        shown_at=[
            li("The Andy Warhol Museum", "https://press.warhol.org/press/hugo-boss-presents-jeremy-kost-of-an-instance-in-partnership-with-the-andy-warhol-museum/", "“Of An Instance”"),
            li("Conner Contemporary Art", "https://www.out.com/entertainment/art-books/2012/05/03/interview-and-slideshow-jeremy-kosts-exhibition-instance"),
            li("The Gallery at Circus", "https://wehotimes.com/the-gallery-at-circus-presents-inaugural-exhibit-jeremy-kost-seismic-dreams/", "“Seismic Dreams” (2020)"),
        ],
        press=[li("W Magazine — “Five Questions for Jeremy Kost”", "https://www.wmagazine.com/story/five-questions-for-jeremy-kost")],
        quality=(2, 3, 1, 1), status_draft=True,
    )

    DOCKETS_HTML.write_text(text, encoding="utf-8")
    print("Applied batch-4 updates.")


if __name__ == "__main__":
    main()
