#!/usr/bin/env python3
"""Shared helpers for research_batch_NN.py scripts that apply gallery/press
research findings directly to ARTIST_DATA/dockets.html (the canonical,
hand/programmatically-edited record — the docket .md files are no longer
touched)."""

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


def _plural(n, singular, plural):
    return singular if n == 1 else plural


def replace_plain_section(article, name, new_body):
    """Like replace_section, but for sections with no "(N)" count suffix in
    their <summary> — Own site / Social media / Bio."""
    pattern = re.compile(
        r'(<details><summary>' + re.escape(name) + r'</summary>)'
        r'(?:<ul>.*?</ul>|<p class="empty">.*?</p>)(</details>)',
        re.S,
    )
    replacement = rf"\g<1>{new_body}\g<2>"
    new_article, n = pattern.subn(replacement, article, count=1)
    if n != 1:
        raise ValueError(f"section {name!r} not found/replaced (n={n})")
    return new_article


def apply_bio_research(text, slug, own_site=None, social_media=None, bio=None, note=None):
    """Entry point for the Own Site/Social Media/Bio phase (bio_batch_NN.py
    scripts). These three sections carry no "(N)" count and aren't part of
    the gallery/press docket quality score — unlike apply_research, nothing
    here is auto-derived, so pass exactly the li(...) lists you want
    rendered for each section you're filling in (leave a param None to skip
    touching that section)."""
    m = get_article_span(text, slug)
    article = m.group(0)
    if own_site is not None:
        article = replace_plain_section(article, "Own site", build_ul(own_site))
    if social_media is not None:
        article = replace_plain_section(article, "Social media", build_ul(social_media))
    if bio is not None:
        article = replace_plain_section(article, "Bio", build_ul(bio))
    if note is not None:
        article = append_note(article, note)
    return text[: m.start()] + article + text[m.end() :]


def replace_quality(article, score, g, p, w):
    pattern = re.compile(
        r'Docket quality: <strong>\d/5</strong> — \d+ gallery links?, \d+ press links?, \d+ wikipedia mentions?'
    )
    replacement = (
        f'Docket quality: <strong>{score}/5</strong> — '
        f'{g} {_plural(g, "gallery link", "gallery links")}, '
        f'{p} {_plural(p, "press link", "press links")}, '
        f'{w} {_plural(w, "wikipedia mention", "wikipedia mentions")}'
    )
    new_article, n = pattern.subn(replacement, article, count=1)
    if n != 1:
        raise ValueError("quality line not found/replaced")
    return new_article


def set_status_draft(article):
    """Status is tracked as a hidden data-status attribute on <article> (no
    visible badge, per the 2026-09-03 cleanup) — moves unreviewed -> draft."""
    new_article, n = re.subn(
        r'(<article class="artist" id="[^"]*" data-name="[^"]*" data-status=")unreviewed(")',
        r"\g<1>draft\g<2>",
        article,
        count=1,
    )
    if n != 1:
        raise ValueError("data-status=\"unreviewed\" not found/replaced (already draft/verified?)")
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


def apply_research(
    text,
    slug,
    shown_at,
    press,
    wiki_count,
    shown_at_score=None,
    press_score=None,
    status_draft=True,
    note=None,
):
    """Preferred entry point for research_batch_NN.py scripts: derives the
    gallery/press counts from the actual list lengths (overridable via
    *_score for "None found" bullets that shouldn't count) and computes the
    quality score automatically, so it can never drift out of sync with
    what's actually rendered."""
    g = len(shown_at) if shown_at_score is None else shown_at_score
    p = len(press) if press_score is None else press_score
    score = round((g + p + wiki_count) / 3)
    return apply_update(
        text,
        slug,
        shown_at=shown_at,
        press=press,
        shown_at_count=g,
        press_count=p,
        quality=(score, g, p, wiki_count),
        status_draft=status_draft,
        note=note,
    )


def apply_update(
    text,
    slug,
    shown_at=None,
    press=None,
    shown_at_count=None,
    press_count=None,
    quality=None,
    status_draft=False,
    note=None,
):
    """shown_at/press are lists of li(...) strings. Pass *_count explicitly
    when the list contains an explanatory "None found" bullet that should
    NOT count toward the gallery/press score (matching the existing
    convention: a "None found" bullet counts 0)."""
    m = get_article_span(text, slug)
    article = m.group(0)
    if shown_at is not None:
        count = len(shown_at) if shown_at_count is None else shown_at_count
        article = replace_section(article, "Shown at", count, build_ul(shown_at))
    if press is not None:
        count = len(press) if press_count is None else press_count
        article = replace_section(article, "Press", count, build_ul(press))
    if quality is not None:
        article = replace_quality(article, *quality)
    if status_draft:
        article = set_status_draft(article)
    if note is not None:
        article = append_note(article, note)
    return text[: m.start()] + article + text[m.end() :]
