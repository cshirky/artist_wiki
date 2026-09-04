#!/usr/bin/env python3
"""One-off script: applies batch-1 gallery/press research directly to
ARTIST_DATA/dockets.html (now the canonical, hand/programmatically-edited
record; the docket .md files are no longer touched)."""

import html
import re
from pathlib import Path

DOCKETS_HTML = Path(__file__).parent / "ARTIST_DATA" / "dockets.html"


def li(label, url=None, context=""):
    if url:
        inner = f'<a href="{html.escape(url, quote=True)}" target="_blank" rel="noopener">{html.escape(label)}</a>'
    else:
        inner = html.escape(label)
    if context:
        inner += " — " + html.escape(context)
    return f"<li>{inner}</li>"


def build_ul(items):
    if not items:
        return '<p class="empty">Not yet researched.</p>'
    return "<ul>\n" + "\n".join(items) + "\n</ul>"


SECTION_RE_TMPL = (
    r'(<details><summary>{name}\s*\()\d+(\)</summary>)'
    r'(?:<ul>.*?</ul>|<p class="empty">.*?</p>)(</details>)'
)


def replace_section(article, name, count, new_body):
    pattern = re.compile(SECTION_RE_TMPL.format(name=re.escape(name)), re.S)
    replacement = rf"\g<1>{count}\g<2>{new_body}\g<3>"
    new_article, n = pattern.subn(replacement, article, count=1)
    if n != 1:
        raise ValueError(f"section {name!r} not found/replaced (n={n})")
    return new_article


def replace_quality(article, score, g, p, w):
    pattern = re.compile(
        r'(Docket quality: <strong>)\d/5(</strong> — )\d+( gallery links, )\d+( press links, )\d+( wikipedia mentions)'
    )
    replacement = rf"\g<1>{score}/5\g<2>{g}\g<3>{p}\g<4>{w}\g<5>"
    new_article, n = pattern.subn(replacement, article, count=1)
    if n != 1:
        raise ValueError("quality line not found/replaced")
    return new_article


def set_status_draft(article):
    new_article, n = re.subn(
        r'<span class="badge st-unreviewed">unreviewed</span>',
        '<span class="badge st-draft">draft</span>',
        article,
        count=1,
    )
    if n != 1:
        raise ValueError("status badge not found/replaced (already draft/verified?)")
    return new_article


def append_note(article, note_text):
    note_li = li(note_text)
    pattern = re.compile(
        r'(<details><summary>Notes</summary>)(?:<ul>(.*?)</ul>|<p class="empty">.*?</p>)(</details>)',
        re.S,
    )
    m = pattern.search(article)
    if not m:
        raise ValueError("Notes section not found")
    existing = m.group(2) or ""
    new_ul = f"<ul>{existing}\n{note_li}\n</ul>"
    return article[: m.start()] + m.group(1) + new_ul + m.group(3) + article[m.end() :]


def get_article_span(text, slug):
    m = re.search(
        r'<article class="artist" id="' + re.escape(slug) + r'".*?</article>', text, re.S
    )
    if not m:
        raise ValueError(f"article {slug!r} not found")
    return m


def apply_update(text, slug, shown_at=None, press=None, quality=None, status_draft=False, note=None):
    m = get_article_span(text, slug)
    article = m.group(0)
    if shown_at is not None:
        article = replace_section(article, "Shown at", len(shown_at), build_ul(shown_at))
    if press is not None:
        article = replace_section(article, "Press", len(press), build_ul(press))
    if quality is not None:
        article = replace_quality(article, *quality)
    if status_draft:
        article = set_status_draft(article)
    if note is not None:
        article = append_note(article, note)
    return text[: m.start()] + article + text[m.end() :]


def main():
    text = DOCKETS_HTML.read_text(encoding="utf-8")

    # --- Confirmed: add real Shown at / Press content ---

    text = apply_update(
        text, "francisco-alvarado-juarez",
        shown_at=[
            li("The Studio Museum in Harlem", "https://www.studiomuseum.org/artists/francisco-alvarado-juarez", "1987–88 Artist in Residence"),
            li("Smithsonian American Art Museum", "https://americanart.si.edu/artist/francisco-alvarado-juarez-6160", "artist page, permanent collection"),
            li("North Dakota Museum of Art", "https://ndmoa.com/2017/08/francisco-alvarado-juarez-yerba-linda/", "“Yerba Linda” installation (2017)"),
        ],
        press=[
            li("27east.com — “The Recycled and Reinvented Work of Francisco Alvarado-Juárez”", "https://www.27east.com/arts-living/article_a7e51a97-570d-5eb2-9de4-6c0c392101fe.html"),
        ],
        quality=(2, 3, 1, 1),
        status_draft=True,
    )

    text = apply_update(
        text, "kenseth-armstead",
        shown_at=[
            li("Socrates Sculpture Park", "https://socratessculpturepark.org/artist/kenseth-armstead", "artist page"),
            li("BRIC", "https://archive.bricartsmedia.org/art-exhibitions/kenseth-armstead-master-work-slaves-new-york-1776", "“Master Work: Slaves of New York 1776”"),
            li("LMAKprojects", "http://arthash.blogspot.com/2011/05/kenseth-armstead-will-present-his-first.html", "first solo exhibition, “Spook™: INVOCATION” (2011)"),
        ],
        press=[
            li("Kenseth Armstead — press", "https://www.kensetharmstead.com/press/", "per the artist's own press page: coverage includes The New York Times (2004), ARTnews (2023), Artnet News (2025), and Sculpture Magazine (2021)"),
        ],
        quality=(2, 3, 1, 2),
        status_draft=True,
    )

    text = apply_update(
        text, "jabu-arnell",
        shown_at=[
            li("The Studio Museum in Harlem", "https://www.studiomuseum.org/exhibitions/concealed", "“Concealed: Selections from the Permanent Collection” (2015)"),
            li("Amant, Siena Residency", "https://www.amant.org/residents/173-jabu-arnell", "summer 2024 resident"),
            li("Framer Framed, Amsterdam", "https://framerframed.nl/en/mensen/jabu-arnell/", "artist page"),
        ],
        press=[
            li("Rob Perrée — “Jabu Arnell(e)”", "http://robperree.com/articles/1303/jabu-arnelle"),
        ],
        quality=(2, 3, 1, 1),
        status_draft=True,
    )

    text = apply_update(
        text, "albert-artwell",
        shown_at=[
            li("National Gallery of Jamaica", "https://nationalgalleryofjamaica.wordpress.com/tag/albert-artwell/", "permanent display; founding figure of the Jamaican intuitive movement"),
            li("HKW (Haus der Kulturen der Welt), Berlin", "https://www.hkw.de/en/programme/o-quilombismo/albert-artwell", "“O Quilombismo”"),
            li("The Courthouse Gallery & Cafe, Ocho Rios, Jamaica", "https://www.thecourthousegalleryja.com/gallery/albert-artwell"),
            li("The Olympia Gallery", "https://www.theolympiagallery.com/artist-albert-artwell"),
        ],
        press=[
            li("Frieze — Rianna Jade Parker, “The Inward Yearning of Jamaica's 'Intuitive' Artists”", "https://www.frieze.com/article/rianna-jade-parker-jamaica-244"),
            li("National Gallery of Jamaica — “In Memoriam Albert Artwell (1942-2018)”", "https://nationalgalleryofjamaica.wordpress.com/2018/06/24/in-memoriam-albert-artwell-1942-2018/"),
        ],
        quality=(2, 4, 2, 1),
        status_draft=True,
        note="Death year conflict: this docket (from the museum's own listing) has 1942–2014, but the National Gallery of Jamaica's 2018 in-memoriam post gives 1942–2018. Same person on every other identifying detail (Catadupa, Jamaica-born founder of the intuitive movement, enamel/religious folk painting) — flagging the date mismatch rather than resolving it.",
    )

    text = apply_update(
        text, "kobina-badowah",
        shown_at=[
            li("Fowler Museum at UCLA", "https://fowler.ucla.edu/exhibitions/asafo-flags/", "“Art, Honor, and Ridicule: Fante Asafo Flags from Southern Ghana” (2022)"),
        ],
        press=[
            li("ART AFRICA Magazine", "https://artafricamagazine.org/art-honour-and-ridicule-fante-asofo-flags-from-southern-ghana-at-the-fowler-museum-at-the-university-of-california-los-angeles-united-states/"),
            li("Fowler Museum press release (PDF)", "https://fowler.ucla.edu/wp-content/uploads/2022/09/Fowler_PR_AsafoFlags.pdf"),
        ],
        quality=(1, 1, 2, 0),
        status_draft=True,
    )

    text = apply_update(
        text, "noel-anderson",
        shown_at=[
            li("12th Berlin Biennale for Contemporary Art", "https://12.berlinbiennale.de/artists/noel-w-anderson/"),
            li("Zidoun-Bossuyt Gallery", "https://zidoun-bossuyt.com/exhibitions/make-me-come-out-myself-noel-w-anderson/", "“Make Me Come Out Myself”"),
            li("University Art Museum (per Univ. at Albany)", "https://www.albany.edu/news-center/news/2025-anderson-weaves-memory-meaning-through-black-excellence", "“Black Excellence,” largest solo museum show to date, through April 3, 2026"),
        ],
        press=[
            li("BMCC / Shirley Fiterman Art Center — “Black Exhaustion” exhibition announcement", "https://www.bmcc.cuny.edu/news/shirley-fiterman-art-center-presents-black-exhaustion-an-exhibition-by-noel-w-anderson/"),
        ],
        quality=(1, 3, 1, 0),
        status_draft=True,
        note="Confirmed via Zidoun-Bossuyt's 2025 CV PDF: “Born in 1981 in Louisville, KY. Lives and works in Harlem, NY” — matches this docket's b. 1981 exactly and ties directly to Harlem.",
    )

    # --- Near-matches: record in Notes only, no Shown at / Press added ---

    text = apply_update(
        text, "ra%C3%BAl-acero",
        note="Possible match: a Raúl Acero (b. 1952) is a ceramic sculptor and University of Redlands art professor (Ohio University MFA) whose exhibition bio lists “The Studio Museum in Harlem” among his permanent-collection credits — a real point in favor, since it would fit this docket's 1989–90 Artist-in-Residence record. But the birth year is off by two, and no source ties the Redlands professor to that specific residency. Unconfirmed.",
    )

    text = apply_update(
        text, "bk-adams",
        note="Possible match: a BK Adams (Brooklyn-based sculptor represented by Claire Oliver Gallery — a Harlem gallery — with work in the Smithsonian NMAAHC and Anacostia Community Museum collections) turned up in search. The Harlem gallery connection is suggestive, but this docket has no dates or medium to cross-check against, so unconfirmed.",
    )

    text = apply_update(
        text, "john-bankston",
        note="Possible match: a John Bankston (b. 1956, Benton Harbor MI; SAIC MFA; Rena Bransten Gallery) makes coloring-book-style narrative oil paintings on canvas/linen about a recurring character journeying through a “Rainbow Forest,” encountering spells and sorcerers — thematically and materially close to this docket's oil-on-linen works (“Waiting for the Sorcerer,” “A Spell is Cast”). But the birth year doesn't match (1956 vs. this docket's 1963). Unconfirmed.",
    )

    text = apply_update(
        text, "lotte-andersen",
        note="Possible match: a London-based artist/art director named Lotte Andersen (exhibited at Whitechapel Gallery, Helena Anrather NY, David Kordansky LA; press in i-D, Dazed, The Guardian) turned up in search. No source gives a birth year to check against this docket's b. 1989, so unconfirmed.",
    )

    text = apply_update(
        text, "sheila-batiste",
        note="Possible match: a Sheila Batiste is an East Hampton, NY art teacher and exhibiting artist (Guild Hall, Art Omi residency, “Southern Pride, KKK Series”) whose work explores growing up in the South in the 1950s–60s — plausible for someone born c. 1955, but no source confirms a birth year or a direct Studio Museum connection. Unconfirmed.",
    )

    DOCKETS_HTML.write_text(text, encoding="utf-8")
    print("Applied batch-1 updates.")


if __name__ == "__main__":
    main()
