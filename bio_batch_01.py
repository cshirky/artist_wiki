#!/usr/bin/env python3
"""One-off script: batch 1 of the Own Site / Social Media / Bio phase (the
gallery/press phase is complete for all 287 dockets; this is the next
phase, filling in the three fields that phase didn't touch). Covers the
first 16 searchable artists (in DOCKETS.md alphabetical order) that were
still empty in all three fields, from Raúl Acero through Kajahl Benes.
Two entries in this alphabetical range were skipped: "Unidentified
Artist" and "B.K." are not real, searchable names — both already carry a
Notes entry from an earlier phase explaining they're unidentifiable as
given."""

from docket_html_utils import DOCKETS_HTML, apply_bio_research, li


def main():
    text = DOCKETS_HTML.read_text(encoding="utf-8")

    text = apply_bio_research(
        text, "ra%C3%BAl-acero",
        own_site=[li("None confirmed — the underlying identity is itself unresolved (see Notes).")],
        social_media=[li("None confirmed — two different Instagram accounts turned up attributed to a “Raul Acero,” neither verifiably tied to this docket's artist.")],
        bio=[
            li("University of Redlands faculty page (unconfirmed candidate)", "https://www.redlands.edu/faculty-and-staff-directory/art/raul-acero"),
        ],
        note="Update to the earlier near-match note: the Redlands faculty bio for Raúl Acero (Emeritus Professor of Art, MFA Ohio University) now explicitly lists “The Studio Museum in Harlem NYC” among his permanent-collection credits — stronger circumstantial evidence than before, but the birth-year conflict flagged previously (this candidate is usually given as b. 1952, this docket says b. 1950) is still unresolved, so identity remains unconfirmed rather than settled.",
    )

    text = apply_bio_research(
        text, "bk-adams",
        own_site=[li("None found — no personal domain located; represented commercially by Claire Oliver Gallery.")],
        social_media=[li("None confirmed — no specific handle located in this pass.")],
        bio=[
            li("Claire Oliver Gallery artist overview", "https://www.claireoliver.com/artists/49-bk-adams/overview/"),
            li("Claire Oliver Gallery — BK Adams CV (PDF)", "https://www.claireoliver.com/usr/library/documents/main/artists/49/bk-adams-cv-updated-2025.pdf"),
        ],
    )

    text = apply_bio_research(
        text, "francisco-alvarado-juarez",
        own_site=[li("None found — no personal domain located.")],
        social_media=[li("None found.")],
        bio=[
            li("Smithsonian American Art Museum artist page", "https://americanart.si.edu/artist/francisco-alvarado-juarez-6160"),
        ],
        note="Confirmed: b. 1950, Tela, Honduras — matches this docket's b. 1950 exactly. 1987-88 Studio Museum in Harlem Artist-in-Residence.",
    )

    text = apply_bio_research(
        text, "lotte-andersen",
        own_site=[li("None found — represented by multiple galleries, no personal domain located.")],
        social_media=[li("None confirmed.")],
        bio=[
            li("Guts Gallery artist page", "https://gutsgallery.co.uk/artists/193-lotte-andersen/"),
            li("MutualArt overview", "https://www.mutualart.com/Artist/Lotte-Andersen/5EB835356402A31E"),
        ],
    )

    text = apply_bio_research(
        text, "noel-anderson",
        own_site=[li("EFA Studio Program's profile references a personal website link, but this pass didn't resolve the actual URL — worth a direct look.", "https://www.studios-efanyc.org/noel-w-anderson")],
        social_media=[li("Instagram: @nwa_studios", "https://www.instagram.com/nwa_studios/?hl=en", "over 6,000 followers")],
        bio=[
            li("Zidoun-Bossuyt Gallery — Noel W. Anderson CV (PDF)", "https://zidoun-bossuyt.com/wp-content/uploads/2025/09/Noel-W.-Anderson_CV-2025.pdf"),
            li("EFA Studio Program profile", "https://www.studios-efanyc.org/noel-w-anderson"),
        ],
    )

    text = apply_bio_research(
        text, "kenseth-armstead",
        own_site=[li("kensetharmstead.com", "https://www.kensetharmstead.com/")],
        social_media=[li("Instagram: @kenseth.armstead", "https://www.instagram.com/kenseth.armstead/", "3,348 followers")],
        bio=[
            li("NYC Public Design Commission bio", "https://www.nyc.gov/site/designcommission/about/people/kenseth-armstead.page"),
            li("Laundromat Project artist page", "https://laundromatproject.org/people/kenseth-armstead/"),
        ],
    )

    text = apply_bio_research(
        text, "jabu-arnell",
        own_site=[li("jabuarnell.com", "http://www.jabuarnell.com")],
        social_media=[li("Instagram: @jabu_arnell", "https://www.instagram.com/jabu_arnell/")],
        bio=[
            li("Amant residency page", "https://www.amant.org/residents/173-jabu-arnell"),
            li("MutualArt biography", "https://www.mutualart.com/Artist/Jabu-Arnell/BC41C0956F410DA5/Biography"),
        ],
        note="Born St. Maarten, based Amsterdam (Gerrit Rietveld Akademie); this docket carries no dates to cross-check, but the museum's own listing and the sculpture/video/sound/light practice described match.",
    )

    text = apply_bio_research(
        text, "albert-artwell",
        own_site=[li("None found — self-taught Jamaican Intuitive painter, no personal site (deceased).")],
        social_media=[li("None found.")],
        bio=[
            li("National Gallery of Jamaica — In Memoriam", "https://nationalgalleryofjamaica.wordpress.com/2018/06/24/in-memoriam-albert-artwell-1942-2018/"),
            li("HKW (Haus der Kulturen der Welt) contributor page", "https://www.hkw.de/en/programme/contributors/albert-artwell"),
        ],
        note="Date conflict: this docket's badge shows 1942–2014, but the National Gallery of Jamaica's own In Memoriam post gives 1942–2018. The NGJ source looks authoritative (their own memorial notice) — the docket's death year is likely wrong and worth correcting to 2018 in a future pass.",
    )

    text = apply_bio_research(
        text, "kobina-badowah",
        own_site=[li("None found — rural Ghanaian Asafo-flag maker (Kormantse Workshop), no web presence (deceased 1999).")],
        social_media=[li("None found.")],
        bio=[
            li("Fowler Museum (UCLA) — “Fante Asafo Flags from Southern Ghana” press release (PDF)", "https://fowler.ucla.edu/wp-content/uploads/2022/09/Fowler_PR_AsafoFlags.pdf"),
            li("Maharam — “Asafo Flags” story", "https://www.maharam.com/stories/banks_asafo-flags"),
        ],
    )

    text = apply_bio_research(
        text, "john-bankston",
        own_site=[li("None found — represented by Rena Bransten Gallery, San Francisco; no personal domain located.")],
        social_media=[li("None confirmed.")],
        bio=[
            li("SFMOMA artist page", "https://www.sfmoma.org/artist/John_Bankston/"),
            li("Artadia artist page", "https://artadia.org/artist/john-bankston/"),
        ],
        note="Resolves the earlier near-match note: this pass's sources (SFMOMA, Artadia) consistently give b. 1963, Benton Harbor, MI — matching this docket's b. 1963 exactly. The b. 1956 figure flagged previously as a birth-year mismatch appears to have been a source error elsewhere, not a different person; treat this as confirmed. BFA University of Chicago, MFA SAIC; coloring-book-style narrative paintings on Black male identity/relationships; in the Rubell Collection's ‘30 Americans’ and the Studio Museum's ‘Freestyle.’",
    )

    text = apply_bio_research(
        text, "sheila-batiste",
        own_site=[li("None found.")],
        social_media=[li("None confirmed.")],
        bio=[
            li("Guild Hall artist press page", "https://pc.guildhall.org/artpress_artist/sheila-batiste/"),
            li("The East Hampton Star — “The Art Scene” (02.11.16)", "https://www.easthamptonstar.com/archive/art-scene-021116"),
        ],
        note="Corroborates (does not fully confirm) the earlier near-match note: East Hampton School District art teacher known for wire-sculpture “wire drawings,” work held by Guild Hall — consistent with the earlier-flagged ‘Southern Pride, KKK Series’ connection, but no source in this pass gives a birth year to check against this docket's b. 1955.",
    )

    text = apply_bio_research(
        text, "mambu-bayoh",
        own_site=[li("None found — no personal domain; Instagram/Facebook are his primary channels.")],
        social_media=[
            li("Facebook", "https://www.facebook.com/people/Mambu-Bayoh/100063850714402/"),
            li("Active on Instagram (specific handle not resolved in this pass).")
        ],
        bio=[
            li("Neo-Griot — photo essay on Mambu Bayoh", "http://kalamu.com/neogriot/2015/06/02/photo-essay-the-photography-of-social-documentarian-mambu-bayoh/"),
        ],
        note="Liberian-born, Sierra Leonean, New York-based photographer/social documentarian; also makes metal wall sculpture (“Goma Mask,” in the Studio Museum's collection) — this docket has no dates to check against.",
    )

    text = apply_bio_research(
        text, "derrick-beard",
        own_site=[li("None found (deceased 2018).")],
        social_media=[li("None found.")],
        bio=[
            li("Library of Congress — name authority record", "https://id.loc.gov/authorities/names/no2002060984.html"),
            li("Amistad Research Center — creator record", "http://amistadresearchcenter.tulane.edu/archon/?p=creators%2Fcreator&id=145"),
        ],
        note="Better known as one of the pre-eminent collectors/dealers of African Americana (the Derrick Joshua Beard/Sankofa collection, held partly by the Smithsonian) than as a practicing visual artist — worth flagging since this docket lists him under ‘artist.’ B. 1958, Chicago — matches this docket's b. 1958 exactly.",
    )

    text = apply_bio_research(
        text, "gino-beghe",
        own_site=[li("None found.")],
        social_media=[li("None found.")],
        bio=[
            li("AskArt biography", "https://www.askart.com/artist/gino_beghe/11087946/gino_beghe.aspx?alert=info"),
        ],
        note="Very thin identity: only auction/print-listing sources found (no birth/death dates, no substantive biographical narrative), best known for a limited print titled ‘What If They Gave A War And Nobody Came.’ This docket has no dates or medium to confirm against — flagging for a closer identity pass rather than treating as settled.",
    )

    text = apply_bio_research(
        text, "cleveland-john-bellow",
        own_site=[li("None found (deceased 2009).")],
        social_media=[li("None found.")],
        bio=[
            li("Fine Arts Museums of San Francisco — “Who Is Cleveland Bellow?”", "https://www.famsf.org/stories/who-is-cleveland-bellow"),
            li("Artprice biography", "https://www.artprice.com/artist/213913/cleveland-bellow/biography"),
        ],
        note="Confirmed: b. 1946 (April 30), San Francisco, d. 2009 — matches this docket's b. 1946 exactly. Most sources give his name simply as “Cleveland Bellow” (this docket adds “John” as a middle name). BFA/MA California College of Arts and Crafts; painter/printmaker/photographer central to the Bay Area scene, in Tate Modern's ‘Soul of a Nation.’",
    )

    text = apply_bio_research(
        text, "kajahl-benes",
        own_site=[li("None found — represented by galleries; no personal domain located.")],
        social_media=[li("None confirmed.")],
        bio=[
            li("Monique Meloche Gallery — biography", "https://www.moniquemeloche.com/artists/41-kajahl/"),
            li("Joan Mitchell Foundation artist page", "https://www.joanmitchellfoundation.org/kajahl-benes"),
        ],
        note="Confirmed: b. 1985, Santa Cruz, CA — matches this docket's b. 1985 exactly. BFA San Francisco State (2008), MFA Hunter College (2012); oil-painted portraits combining African, Asian, European, and Pre-Columbian iconography.",
    )

    DOCKETS_HTML.write_text(text, encoding="utf-8")
    print("Applied bio-batch-1 updates (16 artists).")


if __name__ == "__main__":
    main()
