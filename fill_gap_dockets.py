#!/usr/bin/env python3
"""One-off: fill the three genuine Shown-at/Press gaps found during a
manual audit (2026-09-04) -- John Bankston, Russell Hamilton, Tyrone
Mitchell -- where identity was already confirmed but the gallery/press
fields were simply never researched. Uses apply_update (not
apply_research) so existing Wikipedia-mentions counts aren't touched."""

from docket_html_utils import DOCKETS_HTML, apply_update, li


def main():
    text = DOCKETS_HTML.read_text(encoding="utf-8")

    # John Bankston -- identity confirmed (b. 1963) in the bio phase;
    # wiki_count stays 4.
    text = apply_update(
        text, "john-bankston",
        shown_at=[
            li("Rena Bransten Gallery, San Francisco", "https://renabranstengallery.com/artists/john-bankston/", "represented artist; solo survey “20 Years in the Rainbow Forest” (Feb–Apr 2024)"),
            li("Studio Museum in Harlem", "https://www.studiomuseum.org/artists/john-bankston", "included in “Freestyle” (2001)"),
            li("New Britain Museum of American Art", "https://nbmaa.org/exhibitions/30-americans", "“30 Americans,” a traveling exhibition organized by the Rubell Collection"),
        ],
        press=[
            li("Bay Area Reporter — “John Bankston's '20 Years in the Rainbow Forest'”", "https://www.ebar.com/story.php?ch=arts__culture&sc=art&id=331784"),
            li("Squarecylinder — “John Bankston: a 20-year Survey”", "https://www.squarecylinder.com/2024/02/john-bankston-a-20-year-survey/"),
        ],
        quality=(3, 3, 2, 4),
        status_draft=True,
        note="Gallery/press research completed in a follow-up pass, now that identity is independently confirmed (b. 1963 matches exactly, per the bio-phase note above).",
    )

    # Russell Hamilton -- Shown at already had 2 links; only Press was
    # genuinely un-researched. No independent press coverage found.
    text = apply_update(
        text, "russell-hamilton",
        press=[
            li("None found — no independent press coverage located in this pass; MCAD's own institutional pages (artist talks, faculty news) aren't independent press.")
        ],
        press_count=0,
        quality=(1, 2, 0, 0),
        note="Press: searched and found nothing beyond MCAD's own institutional announcements (e.g. an artist talk on his show “An Empirical Voice” at the Hopkins Center for the Arts) — no independent review or feature located.",
    )

    # Tyrone Mitchell -- identity confirmed (b. 1944, Savannah GA) in the
    # bio phase; wiki_count stays 2.
    text = apply_update(
        text, "tyrone-mitchell",
        shown_at=[
            li("Welancora Gallery, Brooklyn", "https://www.welancoragallery.com/artists/93-tyrone-mitchell/works/", "represented artist; solo exhibition “Journey Into The Lost and Found”"),
            li("Tyrone Mitchell — CV", "https://www.tyronemitchellart.com/583544494043", "lists solo exhibitions at the Bronx Museum of the Arts and the Newark Museum, among others"),
            li("Morris Museum, Morristown, NJ", "https://morrismuseum.org/on-view/past-exhibitions/new-sculpture-new-jersey", "“New Sculpture/New Jersey” group exhibition"),
        ],
        press=[
            li("Meer — “Tyrone Mitchell. Journey into the lost and found”", "https://www.meer.com/en/78857-tyrone-mitchell-journey-into-the-lost-and-found"),
            li("Also reported (not independently verified with a direct link in this pass) to have been covered by Arte Fuse, ARTFORUM, and The New York Times, per Welancora Gallery's own artist bio — worth a follow-up search for direct links."),
        ],
        press_count=1,
        quality=(2, 3, 1, 2),
        status_draft=True,
        note="Gallery/press research completed in a follow-up pass; identity already independently confirmed in the bio phase (b. 1944, Savannah GA; Dogon-influenced wood sculpture; sculpture professor, Queens College).",
    )

    DOCKETS_HTML.write_text(text, encoding="utf-8")
    print("Filled gallery/press gaps for john-bankston, russell-hamilton, tyrone-mitchell.")


if __name__ == "__main__":
    main()
