#!/usr/bin/env python3
"""One-off script: applies batch-5 gallery/press research (artists 141-190,
alphabetical, per DOCKETS.md) directly to ARTIST_DATA/dockets.html.
Skips georges-liautaud (already researched). Uses apply_research, which
derives gallery/press counts and the quality score automatically."""

from docket_html_utils import DOCKETS_HTML, apply_research, li


def main():
    text = DOCKETS_HTML.read_text(encoding="utf-8")

    text = apply_research(
        text, "d-lammie-hanson", wiki_count=0,
        shown_at=[
            li("Ogden Museum of Southern Art", "https://ogdenmuseum.org/d-lammie-hanson/"),
            li("Personal Structures, 60th Venice Biennale", "https://knowhereart.com/post/15243-from-harlem-to-new-orleans-to-venice-d-lammie-hanson-to-showcase-work-at-pigmented-black-fine-art-faire", "“The Common Threads that Bind Us,” 2024"),
            li("Hyde Park Art Center", "https://www.hydeparkart.org/directory/d-lammie-hanson/"),
        ],
        press=[li("Paper Monuments", "https://www.papermonuments.org/d-lammiehanson")],
    )

    text = apply_research(
        text, "robert-lavigne", wiki_count=5,
        shown_at=[
            li("California Palace of the Legion of Honor", "https://calabigallery.com/artists/robert-lavigne/"),
            li("Calabi Gallery", "https://calabigallery.com/artists/robert-lavigne/"),
        ],
        press=None, press_score=0,
        note="Minor birth-year discrepancy: this docket has 1929–2014; bios elsewhere give 1928–2014 (b. St. Maries, Idaho). Portraitist of the Beat Generation (Ginsberg, McClure, Whalen circle); work is held at the Hirshhorn Museum.",
    )
    text = apply_research(text, "robert-lavigne", shown_at=None,
        press=[li("None found beyond gallery/auction pages.")], press_score=0, wiki_count=5, shown_at_score=2, status_draft=False)

    text = apply_research(
        text, "shaun-el-c-leonardo", wiki_count=3,
        shown_at=[
            li("MASS MoCA / The Bronx Museum", "https://bronxmuseum.org/exhibition/shaun-leonardo-the-breath-of-empty-space/", "“The Breath of Empty Space”"),
            li("Cristin Tierney Gallery", "https://www.cristintierney.com/exhibitions/107-shaun-leonardo-the-invisible-man/press_release_text/", "“The Invisible Man,” first show with the gallery"),
            li("El Museo del Barrio", "https://ybca.org/artist/shaun-leonardo/", "Performa 07"),
        ],
        press=None, press_score=0,
    )
    text = apply_research(text, "shaun-el-c-leonardo", shown_at=None,
        press=[li("None found beyond gallery/museum pages.")], press_score=0, wiki_count=3, shown_at_score=3, status_draft=False)

    text = apply_research(
        text, "richard-lewis", wiki_count=0,
        shown_at=[
            li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artists/richard-lewis", "Artist-in-Residence"),
            li("Saginaw Art Museum", "https://www.saginawartmuseum.org/exhibition/richardlewis2026/", "“The Price of the Ticket”"),
            li("Cranbrook Art Museum", "https://www.mcontemporaryart.com/artists/richard-lewis", "“Skilled Labor: Black Realism in Detroit”"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1966, Detroit — matches this docket's b. 1966 exactly.",
    )
    text = apply_research(text, "richard-lewis", shown_at=None,
        press=[li("None found beyond gallery pages.")], press_score=0, wiki_count=0, shown_at_score=3, status_draft=False)

    text = apply_research(
        text, "tony-lewis", wiki_count=2,
        shown_at=[
            li("Massimo De Carlo, Milan", "https://www.studiointernational.com/tony-lewis-interview-the-dangers-as-far-as-i-can-see-massimo-de-carlo-milan", "“The Dangers (As Far As I Can See)”"),
            li("Pace Gallery", "https://www.pacegallery.com/hiding-in-plain-sight-tony-lewis/"),
            li("Olney Gleason", "https://www.olneygleason.com/exhibitions/18-tony-lewis-abstract-slavery/", "“Abstract Slavery,” first NY solo show"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1986, Los Angeles — matches this docket's b. 1986 exactly.",
    )
    text = apply_research(text, "tony-lewis", shown_at=None,
        press=[li("None found beyond gallery pages.")], press_score=0, wiki_count=2, shown_at_score=3, status_draft=False)

    text = apply_research(
        text, "birth-livingstone", wiki_count=0,
        shown_at=[li("None found.")], shown_at_score=0,
        press=[li("None found.")], press_score=0,
        status_draft=False,
    )

    text = apply_research(
        text, "leonel-nussa", wiki_count=1,
        shown_at=[li("None found beyond a listing among Cuban artists (¡PRESENTE! Contemporary Art from Cuba directory); no exhibition record located.")], shown_at_score=0,
        press=[li("None found.")], press_score=0,
        status_draft=False,
    )

    text = apply_research(
        text, "manuel-macarrulla", wiki_count=0,
        shown_at=[
            li("MoMA PS1", "https://www.manuelalejandromacarrulla.com/about", "“Special Projects,” 1986"),
            li("Long Island Biennial", "https://queensbotanical.org/calendar/category/art-gallery/list/?tribe_event_display=past&tribe_paged=1", "“The Body Politic” (2024)"),
        ],
        press=None, press_score=0,
    )
    text = apply_research(text, "manuel-macarrulla", shown_at=None,
        press=[li("None found beyond his own site.")], press_score=0, wiki_count=0, shown_at_score=2, status_draft=False)

    text = apply_research(
        text, "david-r-macdonald", wiki_count=0,
        shown_at=[
            li("Eric Firestone Gallery", "https://www.ericfirestonegallery.com/artists/david-macdonald", "“Spirit Keepers” (2025)"),
            li("Everson Museum of Art", "https://www.redlodgeclaycenter.com/artist/david-macdonald/", "“The Power of Pattern” (2011)"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1945, Hackensack, NJ — matches this docket's b. 1945 exactly. Work is also in the Studio Museum in Harlem's own permanent collection, per his bio.",
    )
    text = apply_research(text, "david-r-macdonald", shown_at=None,
        press=[li("None found beyond gallery/museum pages.")], press_score=0, wiki_count=0, shown_at_score=2, status_draft=False)

    text = apply_research(
        text, "dwight-mackintosh", wiki_count=1,
        shown_at=[
            li("Collection de l'Art Brut, Lausanne", "https://www.creativegrowth.org/artist/dwight-mackintosh", "retrospective"),
            li("Fraenkel Gallery / Andrew Edlin Gallery", "https://christianberst.com/en/artists/dwight-mackintosh", "“Vis-à-vis” (2015)"),
            li("Frieze New York", "https://christianberst.com/en/artists/dwight-mackintosh", "“The Doors of Perception” (2019)"),
        ],
        press=None, press_score=0,
        note="Confirmed: 1906–1999, Hayward, CA — matches this docket's 1906–1999 exactly. Work is also in the Studio Museum in Harlem's own permanent collection, per his bio.",
    )
    text = apply_research(text, "dwight-mackintosh", shown_at=None,
        press=[li("None found beyond gallery pages.")], press_score=0, wiki_count=1, shown_at_score=3, status_draft=False)

    text = apply_research(
        text, "nzuji-de-magalhaes", wiki_count=1,
        shown_at=[
            li("The Studio Museum in Harlem", "https://boxheartgallery.com/art-and-artists/recent-exhibiting-artists/nzuji-de-magalhaes/", "“The Bearden Project” and “Assembly Required” (2012–13)"),
            li("Hammer Museum", "https://www.artsy.net/artist/nzuji-de-magalhaes", "“Made in L.A.” biennial"),
            li("BoxHeart Gallery", "https://boxheartgallery.com/nzuji-de-magalhaes-african-woman/"),
        ],
        press=None, press_score=0,
    )
    text = apply_research(text, "nzuji-de-magalhaes", shown_at=None,
        press=[li("None found beyond gallery pages.")], press_score=0, wiki_count=1, shown_at_score=3, status_draft=False)

    text = apply_research(
        text, "carolyn-maitland", wiki_count=0,
        shown_at=[li("None found.")], shown_at_score=0,
        press=[li("None found.")], press_score=0,
        status_draft=False,
    )

    text = apply_research(
        text, "william-majors", wiki_count=5,
        shown_at=[
            li("Museum of Modern Art", "https://printscholars.org/artist-as-craftsman-survey-of-prints-by-william-majors/", "published “Etchings from Ecclesiastes” portfolio, 1965"),
            li("Brandywine Workshop and Archives", "https://printscholars.org/artist-as-craftsman-survey-of-prints-by-william-majors/", "“Artist as Craftsman” retrospective (2018)"),
        ],
        press=None, press_score=0,
        note="Confirmed: 1930–1982 — matches this docket's 1930–1982 exactly. Member of Spiral, the 1960s Black artists' collective with Romare Bearden and Norman Lewis.",
    )
    text = apply_research(text, "william-majors", shown_at=None,
        press=[li("None found beyond museum/archive pages.")], press_score=0, wiki_count=5, shown_at_score=2, status_draft=False)

    text = apply_research(
        text, "estella-conwill-majozo", wiki_count=2,
        shown_at=[
            li("Museum of Modern Art", "https://www.moma.org/artists/8468"),
            li("Yerba Buena Gardens, San Francisco", "https://gallery98.org/2024/the-new-merengue-installation-by-houston-conwill-joseph-de-pace-estella-conwill-majozo-the-brooklyn-museum-folded-poster-with-description-and-artists-statement-on-back-1992/", "“Revelation: Martin Luther King Jr. Peace Memorial”"),
            li("The Schomburg Center", "https://gallery98.org/2024/the-new-merengue-installation-by-houston-conwill-joseph-de-pace-estella-conwill-majozo-the-brooklyn-museum-folded-poster-with-description-and-artists-statement-on-back-1992/", "“Rivers: Langston Hughes Memorial”"),
        ],
        press=None, press_score=0,
    )
    text = apply_research(text, "estella-conwill-majozo", shown_at=None,
        press=[li("None found beyond museum pages.")], press_score=0, wiki_count=2, shown_at_score=3, status_draft=False)

    text = apply_research(
        text, "jacob-mason-macklin", wiki_count=0,
        shown_at=[
            li("MAMOTH, London", "https://artviewer.org/jacob-mason-macklin-at-mamoth/", "“Underground,” European debut, culmination of a Studio Museum in Harlem AIR (2021–22)"),
            li("Swiss Institute", "https://artviewer.org/jacob-mason-macklin-at-no-place-gallery/"),
            li("No Place Gallery", "https://www.artforum.com/picks/jacob-mason-macklin-82151", "“Pure Hell”"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1995, Columbus, OH — matches this docket's b. 1995 exactly. Studio Museum in Harlem AIR 2021–22 is a direct institutional tie.",
    )
    text = apply_research(text, "jacob-mason-macklin", shown_at=None,
        press=[li("None found beyond gallery pages.")], press_score=0, wiki_count=0, shown_at_score=3, status_draft=False)

    text = apply_research(
        text, "jerome-meadows", wiki_count=5,
        shown_at=[
            li("Telfair Museums", "https://www.connectsavannah.com/savannah/jerome-meadows-goes-small/Content?oid=3943767", "“Reframing A Perceptual Paradigm” (2009)"),
            li("Portsmouth African Burying Ground Memorial", "https://www.ajc.com/news/atlanta-black-history/savannah-sculptor-jerome-meadows-tells-black-history-via-public-art/YI6YMYLNEBF4DP5KETNUPQQTMY/"),
        ],
        press=[li("Atlanta Journal-Constitution — “Savannah sculptor Jerome Meadows tells Black history via public art”", "https://www.ajc.com/news/atlanta-black-history/savannah-sculptor-jerome-meadows-tells-black-history-via-public-art/YI6YMYLNEBF4DP5KETNUPQQTMY/")],
    )

    text = apply_research(
        text, "jeffrey-meris", wiki_count=5,
        shown_at=[
            li("François Ghebaly", "https://ghebaly.com/exhibitions/jeffrey-meris-assotto-ottossa/", "“Assotto:ottossA,” debut solo show"),
            li("The Shed", "https://www.theshed.org/program/385-jeffrey-meris"),
            li("White Columns", "https://whitecolumns.org/exhibitions/jeffrey-meris/"),
        ],
        press=[li("Artillery Magazine — “Pick of the Week: Jeffrey Meris”", "https://artillerymag.com/pick-of-the-week-jeffrey-meris/")],
        note="Confirmed: b. 1991, Haiti — matches this docket's b. 1991 exactly. Also a former Artist-in-Residence at the Studio Museum in Harlem — a direct institutional tie.",
    )

    text = apply_research(
        text, "nii-ahene-mettle-nunoo", wiki_count=1,
        shown_at=[
            li("Weusi Artist Collective", "https://www.weusiartistcollective.gallery/our-members/nil-ahene-la-mettle-nunoo/"),
        ],
        press=[li("GhanaWeb — “Ghanaian artworks depict societal cultural experiences – Mettle Nunoo”", "https://www.ghanaweb.com/GhanaHomePage/entertainment/Ghanaian-artworks-depict-societal-cultural-experiences-Mettle-Nunoo-607728")],
        note="Ghanaian-born, made Harlem his home from 1971 — a plausible fit for this docket's b. 1940, though no source states his birth year directly.",
    )

    text = apply_research(
        text, "lev-timothy-mills", wiki_count=1,
        shown_at=[
            li("Victoria and Albert Museum", "https://collections.vam.ac.uk/item/O686567/something-in-common-print-mills-lev/"),
            li("Mason Murer Fine Art", "https://www.artsatl.org/lev-mills/", "50-year retrospective"),
        ],
        press=[li("ARTS ATL — “Lev Mills retrospective surveys 50 years of social, political, popular upheaval”", "https://www.artsatl.org/lev-mills/")],
        note="Confirmed: b. 1938, Tallahassee, FL — matches this docket's b. 1938 exactly.",
    )

    text = apply_research(
        text, "george-mingo", wiki_count=0,
        shown_at=[li("None found beyond the museum's own held portrait of him (by Lloyd Stevens, 1975) — worth double-checking whether “George Mingo” is meant as the artist or the portrait's subject in the museum's own listing.")], shown_at_score=0,
        press=[li("None found.")], press_score=0,
        status_draft=False,
    )

    text = apply_research(
        text, "anna-moon", wiki_count=0,
        shown_at=[li("None found beyond the museum's own held work (“Young Black Boy Standing Before a Fence,” 1973).")], shown_at_score=0,
        press=[li("None found.")], press_score=0,
        status_draft=False,
    )

    text = apply_research(
        text, "jay-moon", wiki_count=0,
        shown_at=[
            li("National Gallery of Art", "https://www.nga.gov/artists/5017-jay-moon"),
            li("Smithsonian American Art Museum", "https://americanart.si.edu/artist/jay-moon-3387"),
        ],
        press=None, press_score=0,
        note="Confirmed: “American artist, born 1934” per NGA — matches this docket's b. 1934 exactly. (Distinct from contemporary Korean artist Jaye Moon.)",
    )
    text = apply_research(text, "jay-moon", shown_at=None,
        press=[li("None found beyond museum pages.")], press_score=0, wiki_count=0, shown_at_score=2, status_draft=False)

    text = apply_research(
        text, "fred-moore", wiki_count=0,
        shown_at=[li("None found beyond the museum's own held work (“Untitled, 1954,” gift from the Metropolitan Applied Research Center, 1976). Distinct from the Disney animator of the same name (1911–1952).")], shown_at_score=0,
        press=[li("None found.")], press_score=0,
        status_draft=False,
    )

    text = apply_research(
        text, "john-l-moore", wiki_count=1,
        shown_at=[
            li("The High Museum of Art, Atlanta", "https://www.artsy.net/artist/john-l-moore"),
            li("MoMA PS1", "https://www.artsy.net/artist/john-l-moore"),
            li("Tomoko Liguori Gallery", "https://www.artsy.net/artist/john-l-moore"),
        ],
        press=None, press_score=0,
        note="Distinguished from an unrelated painter also named John Moore (b. 1941, St. Louis).",
    )
    text = apply_research(text, "john-l-moore", shown_at=None,
        press=[li("None found.")], press_score=0, wiki_count=1, shown_at_score=3, status_draft=False)

    text = apply_research(
        text, "francisco-mora", wiki_count=0,
        shown_at=[li("Two candidates found, neither confirmed against this docket (which has no dates): a historic Mexican muralist Francisco Mora (1922–2002, Taller de Gráfica Popular, studied under Diego Rivera), and a living Mexican-American painter Francisco X. Mora (Milwaukee Art Museum, Racine Art Museum). Unclear which — or whether either — matches this listing.")], shown_at_score=0,
        press=[li("None found.")], press_score=0,
        status_draft=False,
    )

    text = apply_research(
        text, "rafael-morla", wiki_count=0,
        shown_at=[li("Galerie Bonheur", "https://galeriebonheur.com/morla-rafael/", "represented since 1987")],
        press=None, press_score=0,
    )
    text = apply_research(text, "rafael-morla", shown_at=None,
        press=[li("None found beyond gallery/market pages.")], press_score=0, wiki_count=0, shown_at_score=1, status_draft=False)

    text = apply_research(
        text, "quentin-morris", wiki_count=2,
        shown_at=[
            li("Arcadia University", "https://www.arcadia.edu/exhibitions/gallery-archive/quentin-morris-works-on-paper/", "“Works on Paper” (2023)"),
            li("Larry Becker Contemporary Art", "https://www.artnet.com/galleries/larry-becker-contemporary-art/quentin-morris-paintings-and-drawings-3/"),
            li("Blum & Poe", "https://www.pewcenterarts.org/fellow/quentin-morris"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1945, Philadelphia — matches this docket's b. 1945 exactly.",
    )
    text = apply_research(text, "quentin-morris", shown_at=None,
        press=[li("None found beyond gallery pages.")], press_score=0, wiki_count=2, shown_at_score=3, status_draft=False)

    text = apply_research(
        text, "ambrose-rhapsody-murray", wiki_count=1,
        shown_at=[
            li("Fridman Gallery", "https://fridmangallery.com/2025/08/07/exhibitions-ambrose-rhapsody-murray-within-listening-distance-of-the-sea-03-12-04-19-2025/", "“Within Listening Distance of the Sea…,” first NY solo show"),
            li("UT Downtown Gallery", "https://downtown.utk.edu/ambrose-rhapsody-murray/", "“My Memory is a Machine”"),
        ],
        press=[li("Galerie Magazine — “Next Big Things: Ambrose Rhapsody Murray”", "https://galeriemagazine.com/next-big-things-ambrose-murray/")],
        note="Confirmed: b. 1996, Jacksonville, FL — matches this docket's b. 1996 exactly. Work is also in the Studio Museum in Harlem's own permanent collection, per her bio.",
    )

    text = apply_research(
        text, "cassi-namoda", wiki_count=2,
        shown_at=[
            li("303 Gallery", "https://www.303gallery.com/gallery-exhibitions/cassi-namoda2/press-release", "“Night Always Returns” (2025)"),
            li("Goodman Gallery", "https://goodman-gallery.com/artists/cassi-namoda"),
            li("Institute for Contemporary Art VCU", "https://icavcu.org/exhibitions/cassi-namoda-solo-exhibition/"),
        ],
        press=[li("ArteFuse", "https://artefuse.com/cassi-namoda-paints-the-night-as-memory-and-myth-at-303-gallery-nyc/")],
        note="Confirmed: b. 1988, Maputo, Mozambique — matches this docket's b. 1988 exactly. Work is also in the Studio Museum in Harlem's own permanent collection, per her bio.",
    )

    text = apply_research(
        text, "brandon-ndife", wiki_count=2,
        shown_at=[
            li("Greene Naftali", "https://greenenaftaligallery.com/artists/brandon-ndife"),
            li("Holtermann Fine Art", "https://www.holtermannfineart.com/exhibitions/brandon-ndife-palimpsests", "“Palimpsests,” London debut"),
            li("Storm King Art Center", "https://ocula.com/artists/brandon-ndife/"),
        ],
        press=[li("Cultured — “Brandon Ndife Ditches Painting for Sculptural Portals”", "https://www.culturedmag.com/article/2021/11/23/brandon-ndife-ditches-painting-for-sculptural-portals/")],
        note="Confirmed: b. 1991 per this docket; work is in the Studio Museum in Harlem's own permanent collection, per his bio.",
    )

    text = apply_research(
        text, "rudzani-nemasetoni", wiki_count=0,
        shown_at=[
            li("The Studio Museum in Harlem", "https://africa.si.edu/exhibits/brave/nemasetoni.html", "Artist-in-Residence, 1994; “Passages” and “Selected Works from the Permanent Collection” (1999)"),
            li("National Museum of African Art (Smithsonian)", "https://africa.si.edu/exhibits/brave/nemasetoni.html", "“Claiming Art/Reclaiming Space”"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1962, Soweto — matches this docket's b. 1962 exactly. Studio Museum in Harlem AIR (1994) is a direct institutional tie.",
    )
    text = apply_research(text, "rudzani-nemasetoni", shown_at=None,
        press=[li("None found beyond museum/gallery pages.")], press_score=0, wiki_count=0, shown_at_score=2, status_draft=False)

    text = apply_research(
        text, "nisibandoki", wiki_count=0,
        shown_at=[li("None found.")], shown_at_score=0,
        press=[li("None found.")], press_score=0,
        status_draft=False,
    )

    text = apply_research(
        text, "serge-alain-nitegeka", wiki_count=5,
        shown_at=[
            li("Marianne Boesky Gallery", "https://marianneboeskygallery.com/exhibitions/325-serge-alain-nitegeka-configurations-in-black/press_release_text/", "“Configurations in Black” (2025), fifth solo show there"),
            li("Wits Art Museum", "https://artafricamagazine.org/serge-alain-nitegeka-returning-to-wits-art-museum-with-black-subjects/", "“Black Subjects,” first Johannesburg institutional solo show"),
            li("Venice Biennale 2015 (South African Pavilion)", "https://www.stevenson.info/artist/serge-alain-nitegeka"),
        ],
        press=[li("ART AFRICA Magazine", "https://artafricamagazine.org/serge-alain-nitegeka-returning-to-wits-art-museum-with-black-subjects/")],
    )

    text = apply_research(
        text, "charles-nkosi", wiki_count=1,
        shown_at=[
            li("Stable Gallery, Durban", "https://sahistory.org.za/people/sokhaya-charles-nkosi", "first solo exhibition, 1979"),
            li("Fort Hare University / George Meiring Art Gallery", "https://sahistory.org.za/people/sokhaya-charles-nkosi"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. January 27, 1949, Durban — matches this docket's b. 1949 exactly.",
    )
    text = apply_research(text, "charles-nkosi", shown_at=None,
        press=[li("None found beyond South African History Online.")], press_score=0, wiki_count=1, shown_at_score=2, status_draft=False)

    text = apply_research(
        text, "ludovic-nkoth", wiki_count=0,
        shown_at=[
            li("François Ghebaly", "https://ghebaly.com/exhibitions/ludovic-nkoth-the-is-of-it/", "“The Is of It”"),
            li("Luce Gallery", "https://www.lucegallery.com/artisti/ludovic-nkoth"),
        ],
        press=[li("Hyperallergic — “Ludovic Nkoth's Fleeting Feelings of Home”", "https://hyperallergic.com/ludovic-nkoth-fleeting-feelings-of-home/")],
        note="Confirmed: b. 1994, Yaoundé, Cameroon — matches this docket's b. 1994 exactly.",
    )

    text = apply_research(
        text, "fred-noel", wiki_count=0,
        shown_at=[li("None found.")], shown_at_score=0,
        press=[li("None found.")], press_score=0,
        status_draft=False,
    )

    text = apply_research(
        text, "antoine-obin", wiki_count=1,
        shown_at=[
            li("Myriam Nader Haitian Art Gallery", "https://www.naderhaitianart.com/collections/obin-antoine"),
            li("National Gallery of Art", "https://www.nga.gov/stories/articles/10-haitian-artists-know", "“10 Haitian Artists to Know”"),
        ],
        press=None, press_score=0,
        note="Death-year conflict: this docket has 1929–1990, but the Haitian Art Society and Nader gallery both give 1929–1992. Everything else matches exactly (Cap-Haïtien-born son of Philomé Obin, joined Centre d'Art 1946) — flagging rather than resolving the discrepancy.",
    )
    text = apply_research(text, "antoine-obin", shown_at=None,
        press=[li("None found beyond gallery/museum pages.")], press_score=0, wiki_count=1, shown_at_score=2, status_draft=False)

    text = apply_research(
        text, "saturnino-portuondo-odio", wiki_count=0,
        shown_at=[li("Philadelphia Museum of Art", "https://philamuseum.org/collection/object/292557", "“Hmm, It's Good” (not on view)")],
        press=None, press_score=0,
        note="Confirmed: 1928–1997 — matches this docket's 1928–1997 exactly.",
    )
    text = apply_research(text, "saturnino-portuondo-odio", shown_at=None,
        press=[li("None found beyond auction-house records (Christie's).")], press_score=0, wiki_count=0, shown_at_score=1, status_draft=False)

    text = apply_research(
        text, "kemi-odulana", wiki_count=0,
        shown_at=[li("SIDE Gallery", "http://www.artthrob.co.za/Artists/default.aspx", "drawing exhibition, 2010")],
        press=None, press_score=0,
    )
    text = apply_research(text, "kemi-odulana", shown_at=None,
        press=[li("None found.")], press_score=0, wiki_count=0, shown_at_score=1, status_draft=False)

    text = apply_research(
        text, "kayode-ojo", wiki_count=4,
        shown_at=[
            li("David Zwirner (52 Walker)", "https://www.davidzwirner.com/exhibitions/2023/kayode-ojo-eden", "“EDEN”"),
            li("Maureen Paley, London", "https://www.maureenpaley.com/exhibitions/kayode-ojo/press-release", "“An angel is just a messenger”"),
            li("Nicola Vassell", "https://www.nicolavassell.com/artists/53-kayode-ojo/"),
        ],
        press=[li("Frieze — “Kayode Ojo's Synthetic Opulence Taps into Our Consumer Desires”", "https://www.frieze.com/article/kayode-ojo-review-2021")],
        note="Confirmed: b. 1990, Cookeville, TN — matches this docket's b. 1990 exactly.",
    )

    text = apply_research(
        text, "nnamdi-okonkwo", wiki_count=0,
        shown_at=[
            li("Black Art In America Gallery & Gardens", "https://www.blackartinamerica.com/products/okonkwo-nnamdi-intent"),
            li("E&S Gallery", "https://eandsgallery.com/product-category/nnamdi-okonkwo/"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1965, Nigeria — matches this docket's b. 1965 exactly.",
    )
    text = apply_research(text, "nnamdi-okonkwo", shown_at=None,
        press=[li("None found beyond gallery pages.")], press_score=0, wiki_count=0, shown_at_score=2, status_draft=False)

    text = apply_research(
        text, "raymond-olivier", wiki_count=1,
        shown_at=[li("1964 Montreal Expo", "https://artcloud.market/artist/raymond-olivier")],
        press=None, press_score=0,
        note="Confirmed: born November 27, 1943, Port-au-Prince, died circa 1980 — matches this docket's 1943–1980 exactly.",
    )
    text = apply_research(text, "raymond-olivier", shown_at=None,
        press=[li("None found beyond market/auction pages.")], press_score=0, wiki_count=1, shown_at_score=1, status_draft=False)

    text = apply_research(
        text, "ademola-onibonokuta", wiki_count=1,
        shown_at=[li("“Contemporary Nigerian Artists” traveling exhibition (1969–73, incl. Miami galleries, 1980)", "https://sil.si.edu/DigitalCollections/art-design/artandartistfiles/vf_details.cfm?id=711")],
        press=None, press_score=0,
    )
    text = apply_research(text, "ademola-onibonokuta", shown_at=None,
        press=[li("None found beyond Smithsonian Libraries' artist-file record.")], press_score=0, wiki_count=1, shown_at_score=1, status_draft=False)

    text = apply_research(
        text, "chinedu-felix-osuchukwu", wiki_count=0,
        shown_at=[
            li("Vivid Solutions Gallery", "https://www.eastcityart.com/openings-and-events/vivid-solutions-gallery-presents-chinedu-felix-osuchukwu-facing-reality/", "“Facing Reality” (2017), first solo show in 13 years"),
            li("Woolly Mammoth Theatre", "https://www.woollymammoth.net/productions/artist-talk-chinedu-felix-osu/", "“Works on Paper: In the Moment”"),
        ],
        press=[li("East City Art", "https://www.eastcityart.com/openings-and-events/vivid-solutions-gallery-presents-chinedu-felix-osuchukwu-facing-reality/")],
        note="DC Commission on the Arts and Humanities commissioner; work is in the personal collections of Peggy Cooper Cafritz and Bill and Melinda Gates.",
    )

    text = apply_research(
        text, "hayward-oubre", wiki_count=0,
        shown_at=[
            li("New Orleans Museum of Art", "https://noma.org/exhibitions/hayward-oubre-structural-integrity/", "“Structural Integrity”"),
            li("Stanley Museum of Art", "https://stanleymuseum.uiowa.edu/hayward-oubre-structural-integrity"),
            li("Birmingham Museum of Art", "https://www.artsbma.org/exhibition/hayward-oubre-structural-integrity/"),
        ],
        press=[li("Burnaway", "https://burnaway.org/magazine/hayward-oubre-structural-integrity-at-birmingham-museum-of-art/")],
        note="Confirmed: 1916–2006, born New Orleans — matches this docket's 1916–2006 exactly. First BFA graduate of Dillard University; MFA under Hale Woodruff at Atlanta University.",
    )

    text = apply_research(
        text, "sanou-oumar", wiki_count=0,
        shown_at=[
            li("Gordon Robichaux", "https://www.gordonrobichaux.com/exhibitions/sanou-oumar", "two-person debut with Matt Paweski (2018)"),
            li("Herald St, London", "http://www.heraldst.com/sanou-oumar", "first solo show (2019)"),
            li("Frieze New York (with Gordon Robichaux)", "http://www.gordonrobichaux.com/sanou.oumar.frieze.html", "2019"),
        ],
        press=[li("FAD Magazine", "https://fadmagazine.com/2019/09/12/sanou-oumar/")],
        note="Confirmed: b. 1986, Burkina Faso, lives in the Bronx and works in Harlem — matches this docket's b. 1986 exactly.",
    )

    text = apply_research(
        text, "jared-owens", wiki_count=1,
        shown_at=[
            li("MoMA PS1", "https://www.moma.org/artists/132265", "“Marking Time: Art in the Age of Mass Incarceration”"),
            li("Martos Gallery", "https://ocula.com/artists/jared-owens/"),
            li("Malin Gallery", "https://www.surfacemag.com/articles/jared-owens-anthem-x-malin-gallery/"),
        ],
        press=[li("Cultured — “When Art's Against the Carceral State”", "https://www.culturedmag.com/article/2022/09/23/jared-owens-malin-gallery-legal-system/")],
        note="Confirmed: b. 1968, Queens, NY — matches this docket's b. 1968 exactly.",
    )

    text = apply_research(
        text, "lee-pate", wiki_count=0,
        shown_at=[
            li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artists/lee-pate", "Artist-in-Residence, 1977–78"),
            li("National Gallery of Art", "https://www.nga.gov/artworks/230915-untitled", "gift of Larry D. and Brenda A. Thompson"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1952 — matches this docket's b. 1952 exactly.",
    )
    text = apply_research(text, "lee-pate", shown_at=None,
        press=[li("None found beyond museum pages.")], press_score=0, wiki_count=0, shown_at_score=2, status_draft=False)

    DOCKETS_HTML.write_text(text, encoding="utf-8")
    print("Applied batch-5 updates.")


if __name__ == "__main__":
    main()
