#!/usr/bin/env python3
"""One-off script: applies batch-6 gallery/press research (partial —
artists 191-206 of DOCKETS.md, minus James Payne where nothing confident
was found; research on this batch was cut short by the session's
WebSearch budget limit). Uses apply_research for automatic score
derivation."""

from docket_html_utils import DOCKETS_HTML, apply_research, li


def main():
    text = DOCKETS_HTML.read_text(encoding="utf-8")

    text = apply_research(
        text, "damien-paul", wiki_count=0,
        shown_at=[
            li("Brooklyn Museum", "https://www.naderhaitianart.com/collections/paul-damien"),
            li("Milwaukee Art Museum / Figge Art Museum", "https://haitianartsociety.org/paul-damien-haitian-b-1941"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1941, Cul-de-Sac valley, Haiti — matches this docket's b. 1941 exactly.",
    )
    text = apply_research(text, "damien-paul", shown_at=None,
        press=[li("None found beyond gallery pages.")], press_score=0, wiki_count=0, shown_at_score=2, status_draft=False)

    text = apply_research(
        text, "gerard-paul", wiki_count=1,
        shown_at=[
            li("Galerie Monnin, Port-au-Prince", "https://www.naderhaitianart.com/collections/paul-gerard", "gained recognition there by 1972"),
            li("Séraphine Gallery, Paris", "https://www.naderhaitianart.com/collections/paul-gerard", "1972"),
        ],
        press=None, press_score=0,
        note="Confirmed: born October 9, 1943, Port-au-Prince — matches this docket's b. 1943 exactly.",
    )
    text = apply_research(text, "gerard-paul", shown_at=None,
        press=[li("None found beyond gallery pages.")], press_score=0, wiki_count=1, shown_at_score=2, status_draft=False)

    text = apply_research(
        text, "james-payne", wiki_count=0,
        shown_at=[li("None confirmed. Three different “James Payne”s turned up (a Vancouver mosaic artist, d. 2023; a London gallery owner/curator; a Chicago-born sculptor/printmaker based in Queens, NY) — none clearly tied to this docket's Studio Museum listing, which has no dates to check against.")], shown_at_score=0,
        press=[li("None found.")], press_score=0,
        status_draft=False,
    )

    text = apply_research(
        text, "malcolm-peacock", wiki_count=3,
        shown_at=[
            li("Baltimore Museum of Art", "https://artbma.org/exhibition/malcolm-peacock-a-signal-a-sprout/", "“a signal, a sprout,” first solo museum exhibition"),
            li("Artists Space", "https://www.culturedmag.com/article/2024/11/21/young-artist-malcolm-peacock-interview/", "duo show with Shala Miller"),
        ],
        press=[li("Cultured — “Malcolm Peacock Did What No Young Artist Is Supposed to”", "https://www.culturedmag.com/article/2024/11/21/young-artist-malcolm-peacock-interview/")],
        note="Confirmed: b. 1994, Raleigh, NC — matches this docket's b. 1994 exactly. Also a Studio Museum in Harlem resident and 58th Carnegie International Fine Prize recipient.",
    )

    text = apply_research(
        text, "alexis-peskine", wiki_count=2,
        shown_at=[
            li("October Gallery, London", "https://www.octobergallery.co.uk/artists/peskine", "“Forest Figures” (2024), third show there"),
        ],
        press=[li("Contemporary And (C&)", "https://contemporaryand.com/es/events/alexis-peskine-power-figures")],
    )

    text = apply_research(
        text, "lamar-peterson", wiki_count=4,
        shown_at=[
            li("The Studio Museum in Harlem", "https://fredericksfreisergallery.com/artists/lamar-peterson", "solo exhibition"),
            li("Fredericks & Freiser", "https://www.fredericksfreisergallery.com/exhibitions/lamar-peterson8", "“The View from Outside” (2025)"),
            li("Orlando Museum of Art", "https://omart.org/exhibitions/lamar_peterson_suburbia_sublime/", "“Suburbia Sublime”"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1974, St. Petersburg, FL — matches this docket's b. 1974 exactly. Direct Studio Museum in Harlem exhibition tie.",
    )
    text = apply_research(text, "lamar-peterson", shown_at=None,
        press=[li("None found beyond gallery/museum pages.")], press_score=0, wiki_count=4, shown_at_score=3, status_draft=False)

    text = apply_research(
        text, "dawit-l-petros-2", wiki_count=5,
        shown_at=[
            li("Remai Modern", "https://remaimodern.org/whats-on/exhibitions-all/dawit-l-petros-from-the-edge-of-the-horizon-i/", "“From the Edge of the Horizon I”"),
            li("Bradley Ertaskiran, Montreal", "https://bradleyertaskiran.com/en/exhibition/dawit-l-petros/"),
            li("Art Gallery of Ontario / Tiwani Contemporary", "https://www.tiwani.co.uk/news/103-dawit-l.-petros-the-art-gallery-of/"),
        ],
        press=None, press_score=0,
        note="2025 Scotiabank Photography Award winner. Docket slug has a “-2” suffix, suggesting a museum-side duplicate/alternate entry — worth checking against DUPLICATE_CANDIDATES.md.",
    )
    text = apply_research(text, "dawit-l-petros-2", shown_at=None,
        press=[li("None found beyond gallery/museum pages.")], press_score=0, wiki_count=5, shown_at_score=3, status_draft=False)

    text = apply_research(
        text, "max-petrus", wiki_count=0,
        shown_at=[
            li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artists/max-petrus", "“Regarding the Figure” (2017) and “Under Another Name” (2014-15)"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1956 — matches this docket's b. 1956 exactly. Photographs (1973-76) depict Beauford Delaney and James Baldwin.",
    )
    text = apply_research(text, "max-petrus", shown_at=None,
        press=[li("None found beyond the museum's own exhibition pages.")], press_score=0, wiki_count=0, shown_at_score=1, status_draft=False)

    text = apply_research(
        text, "essie-bendolph-pettway", wiki_count=1,
        shown_at=[
            li("Alison Jacques Gallery, London", "https://www.alisonjacquesgallery.com/exhibitions/192/works/", "“The Gee's Bend Quiltmakers,” first European solo exhibition for the group"),
            li("Souls Grown Deep Foundation", "https://www.soulsgrowndeep.org/artist/essie-bendolph-pettway"),
        ],
        press=None, press_score=0,
    )
    text = apply_research(text, "essie-bendolph-pettway", shown_at=None,
        press=[li("None found beyond gallery/foundation pages.")], press_score=0, wiki_count=1, shown_at_score=2, status_draft=False)

    text = apply_research(
        text, "james-phillips", wiki_count=1,
        shown_at=[
            li("HEMPHILL Artworks", "https://www.hemphillartworks.com/exhibitions/james-phillips-the-pattern-plays-the-mind?view=slider", "“The Pattern Plays the Mind,” inaugural show there"),
            li("U.S. Department of State — Art in Embassies", "https://art.state.gov/personnel/james_phillips/"),
        ],
        press=None, press_score=0,
        note="Confirmed: b. 1945 — matches this docket's b. 1945 exactly. AfriCOBRA member since 1973.",
    )
    text = apply_research(text, "james-phillips", shown_at=None,
        press=[li("None found beyond gallery/institutional pages.")], press_score=0, wiki_count=1, shown_at_score=2, status_draft=False)

    text = apply_research(
        text, "andre-pierre", wiki_count=4,
        shown_at=[
            li("documenta 14", "https://www.documenta14.de/en/artists/14561/andre-pierre", "2017"),
            li("Wadsworth Atheneum / Davenport Museum / Milwaukee Art Museum", "https://indigoarts.com/artists/andr-pierre"),
        ],
        press=None, press_score=0,
        note="Confirmed: 1914–2005, Port-au-Prince — matches this docket's 1914–2005 exactly. Gold Medal, 5th Venezuelan Biennale (1996); friend and collaborator of filmmaker Maya Deren.",
    )
    text = apply_research(text, "andre-pierre", shown_at=None,
        press=[li("None found beyond gallery/museum pages.")], press_score=0, wiki_count=4, shown_at_score=2, status_draft=False)

    text = apply_research(
        text, "murray-de-pillars", wiki_count=5,
        shown_at=[
            li("The Studio Museum in Harlem", "https://store.studiomuseum.org/products/copy-of-murray-depillars-paintings", "“Murray DePillars: Paintings” (1976–77)"),
            li("Whitney Museum of American Art / Museum of Contemporary Art Chicago", "https://www.askart.com/artist/Murray_N_Depillars/10013958/Murray_N_Depillars.aspx"),
        ],
        press=[li("Chicago Reader — “Morning Art: Murray DePillars”", "https://chicagoreader.com/blogs/morning-art-murray-depillars/")],
        note="Confirmed: 1938–2008 — matches this docket's 1938–2008 exactly. AfriCOBRA member; Dean of VCU's School of the Arts, 1976–1995. Direct Studio Museum in Harlem solo show tie.",
    )

    text = apply_research(
        text, "ted-pontiflet", wiki_count=0,
        shown_at=[
            li("Esther Massry Gallery", "https://www.mutualart.com/Artist/Ted-Pontiflet/AB6E9A17892E4B0E"),
        ],
        press=None, press_score=0,
        note="Best known for a photo-montage series on James Baldwin; work is also in the Studio Museum in Harlem's own collection.",
    )
    text = apply_research(text, "ted-pontiflet", shown_at=None,
        press=[li("None found beyond gallery/market pages.")], press_score=0, wiki_count=0, shown_at_score=1, status_draft=False)

    text = apply_research(
        text, "larry-potter", wiki_count=2,
        shown_at=[
            li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artists/larry-potter", "“Explorations in the City of Light: African-American Artists in Paris, 1945–65”"),
            li("Saint Louis Art Museum", "https://www.slam.org/collection/objects/62269/"),
        ],
        press=None, press_score=0,
        note="Confirmed: 1925–1966, grew up in Harlem, part of the postwar Black expatriate art scene in Paris (with Ed Clark, Beauford Delaney, Herbert Gentry) — matches this docket's 1925–1966 exactly.",
    )
    text = apply_research(text, "larry-potter", shown_at=None,
        press=[li("None found beyond museum pages.")], press_score=0, wiki_count=2, shown_at_score=2, status_draft=False)

    text = apply_research(
        text, "zoe-pulley", wiki_count=1,
        shown_at=[
            li("The Studio Museum in Harlem", "https://www.studiomuseum.org/residency/open-studios/zoe-pulley", "Artist-in-Residence"),
            li("MoMA PS1", "https://www.itsnicethat.com/articles/zoe-pulley-discover-graphic-design-060922", "“kitchenette” installation (2024)"),
            li("Newport Art Museum", "https://www.itsnicethat.com/articles/zoe-pulley-discover-graphic-design-060922", "“Dress Code”"),
        ],
        press=[li("It's Nice That — “Preserving generational Black narratives through print”", "https://www.itsnicethat.com/articles/zoe-pulley-discover-graphic-design-060922")],
        note="Confirmed: b. 1993 — matches this docket's b. 1993 exactly. Studio Museum in Harlem AIR is a direct institutional tie.",
    )

    DOCKETS_HTML.write_text(text, encoding="utf-8")
    print("Applied batch-6 (partial) updates.")


if __name__ == "__main__":
    main()
