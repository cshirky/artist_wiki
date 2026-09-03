#!/usr/bin/env python3
"""
Builds ARTIST_DATA/dockets.html: a single static page combining every
artist's docket (frontmatter + all "## " sections, the latter now including
the "## Wikipedia search" section added by merge_nowiki_into_dockets.py)
into one alphabetized, filterable view. Sort order and the has-images/
no-images pool label come from DOCKETS.md's table, which is already
maintained in last-name order.

Re-run after any docket edit or DOCKETS.md regeneration:
    python3 build_dockets_page.py
"""

import html
import re
from pathlib import Path

ROOT = Path(__file__).parent
ARTIST_DATA = ROOT / "ARTIST_DATA"
DOCKETS_MD = ARTIST_DATA / "DOCKETS.md"
OUT_PATH = ARTIST_DATA / "dockets.html"

TABLE_ROW_RE = re.compile(
    r"^\| \[(?P<name>.+?)\]\((?P<path>dockets/.+?)\) \| (?P<dates>.*?) \| "
    r"(?P<pool>.*?) \| (?P<status>.*?) \|$"
)
FRONT_FIELD_RE = re.compile(
    r"^- (Dates|Museum page|Identity anchor|Status|Docket quality): (.*)$"
)
LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)]+)\)")
BOLD_RE = re.compile(r"\*\*([^*]+)\*\*")
ITALIC_RE = re.compile(r"(?<!\*)\*([^*]+)\*(?!\*)")
BARE_URL_RE = re.compile(r"(https?://\S+)")
TRAILING_PUNCT_RE = re.compile(r"([.,;:!?)\]]+)$")


def _linkify_bare(m):
    url = m.group(1)
    trail_m = TRAILING_PUNCT_RE.search(url)
    trail = ""
    if trail_m:
        trail = trail_m.group(1)
        url = url[: -len(trail)]
    return f'<a href="{url}" target="_blank" rel="noopener">{url}</a>{trail}'


def render_inline(text):
    text = html.escape(text, quote=False)
    if "](" not in text:
        text = BARE_URL_RE.sub(_linkify_bare, text)
    text = LINK_RE.sub(
        r'<a href="\2" target="_blank" rel="noopener">\1</a>', text
    )
    text = BOLD_RE.sub(r"<strong>\1</strong>", text)
    text = ITALIC_RE.sub(r"<em>\1</em>", text)
    return text


def render_list(body, section_name=None):
    """Body is a block of '- ' (and occasional nested '  - ') bullet lines."""
    lines = [l for l in body.strip("\n").splitlines() if l.strip()]
    if not lines:
        empty_text = "No notes." if section_name == "Notes" else "Not yet researched."
        return f'<p class="empty">{empty_text}</p>'
    out = ["<ul>"]
    li_open = False
    nested_open = False
    for line in lines:
        if line.startswith("  -"):
            if not nested_open:
                out.append("<ul class=\"nested\">")
                nested_open = True
            out.append(f"<li>{render_inline(line[3:].strip())}</li>")
        else:
            if nested_open:
                out.append("</ul>")
                nested_open = False
            if li_open:
                out.append("</li>")
            out.append(f"<li>{render_inline(line.lstrip('-').strip())}")
            li_open = True
    if nested_open:
        out.append("</ul>")
    if li_open:
        out.append("</li>")
    out.append("</ul>")
    return "\n".join(out)


def parse_dockets_table(path):
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        m = TABLE_ROW_RE.match(line.strip())
        if m:
            rows.append(m.groupdict())
    return rows


def parse_docket(text):
    parts = re.split(r"(?m)^## (.+)$", text)
    front = parts[0]
    front_fields = {}
    for line in front.splitlines():
        m = FRONT_FIELD_RE.match(line.strip())
        if m:
            front_fields[m.group(1)] = m.group(2)
    sections = []
    for i in range(1, len(parts), 2):
        sections.append((parts[i].strip(), parts[i + 1]))
    return front_fields, sections


STATUS_CLASS = {"unreviewed": "st-unreviewed", "draft": "st-draft", "verified": "st-verified"}

QUALITY_RE = re.compile(
    r"^(\d+/5) \(galleries (\d+) \+ press (\d+) \+ wiki (\d+), ÷\d+\)$"
)


def parse_quality(raw):
    m = QUALITY_RE.match(raw.strip())
    if not m:
        return None
    score, g, p, w = m.groups()
    return score, int(g), int(p), int(w)


def render_quality(raw):
    parsed = parse_quality(raw)
    if parsed is None:
        return html.escape(raw)
    score, g, p, w = parsed
    return (
        f"<strong>{html.escape(score)}</strong> — {g} gallery links, "
        f"{p} press links, {w} wikipedia mentions"
    )


SECTION_COUNT_LABEL = {
    "Shown at (up to 5)": "Shown at",
    "Press (up to 5)": "Press",
    "Wikipedia mentions (up to 5)": "Wikipedia mentions",
}


def rename_section_counts(sections, quality):
    if quality is None:
        return sections
    _, g, p, w = quality
    counts = {"Shown at": g, "Press": p, "Wikipedia mentions": w}
    renamed = []
    for name, body in sections:
        base = SECTION_COUNT_LABEL.get(name)
        if base:
            renamed.append((f"{base} ({counts[base]})", body))
        else:
            renamed.append((name, body))
    return renamed


def reorder_sections(sections):
    sections = list(sections)
    idx_search = next((i for i, (n, _) in enumerate(sections) if n == "Wikipedia search"), None)
    if idx_search is None:
        return sections
    _, body = sections.pop(idx_search)
    idx_bio = next((i for i, (n, _) in enumerate(sections) if n == "Bio"), None)
    insert_at = idx_bio + 1 if idx_bio is not None else len(sections)
    sections.insert(insert_at, ("Searches", body))
    return sections


def render_artist(row):
    docket_path = ARTIST_DATA / row["path"]
    slug = docket_path.stem
    text = docket_path.read_text(encoding="utf-8")
    front, sections = parse_docket(text)

    status = front.get("Status", row["status"]).strip()
    status_class = STATUS_CLASS.get(status, "")
    pool_class = "pool-image" if row["pool"] == "has images" else "pool-noimage"

    front_lines = []
    if front.get("Museum page"):
        front_lines.append(f'<div class="meta-row">{render_inline("Museum page: " + front["Museum page"])}</div>')
    if front.get("Identity anchor"):
        anchor = front["Identity anchor"].replace(
            "in the flashcards data", "shared publicly by the museum"
        )
        front_lines.append(f'<div class="meta-row anchor">{render_inline(anchor)}</div>')
    quality = parse_quality(front["Docket quality"]) if front.get("Docket quality") else None
    if front.get("Docket quality"):
        front_lines.append(f'<div class="meta-row quality">Docket quality: {render_quality(front["Docket quality"])}</div>')

    sections_html = []
    for name, body in rename_section_counts(reorder_sections(sections), quality):
        sections_html.append(
            f'<details><summary>{html.escape(name)}</summary>{render_list(body, section_name=name)}</details>'
        )

    dates = html.escape(front.get("Dates", row["dates"]))
    name_esc = html.escape(row["name"])

    return f"""
<article class="artist" id="{html.escape(slug)}" data-name="{name_esc.lower()}">
  <h2>{name_esc}</h2>
  <div class="badges">
    <span class="badge {pool_class}">{html.escape(row["pool"])}</span>
    <span class="badge {status_class}">{html.escape(status)}</span>
    <span class="badge dates">{dates}</span>
  </div>
  {"".join(front_lines)}
  <div class="sections">
    {"".join(sections_html)}
  </div>
</article>
"""


CSS = """
:root {
  color-scheme: light dark;
  --bg: #fafaf8; --fg: #1a1a1a; --muted: #666; --border: #ddd;
  --card-bg: #fff; --accent: #2b5fb0;
  --badge-bg: #eee; --badge-fg: #333;
  --pool-image: #d7ebd9; --pool-noimage: #f0e3d4;
  --st-unreviewed: #eee; --st-draft: #fde9c4; --st-verified: #d3ecd6;
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #16181c; --fg: #e7e7e5; --muted: #9a9a9a; --border: #333;
    --card-bg: #1f2226; --accent: #7fb0f5;
    --badge-bg: #2a2d32; --badge-fg: #ccc;
    --pool-image: #234a2c; --pool-noimage: #4a3a20;
    --st-unreviewed: #2a2d32; --st-draft: #4a3a20; --st-verified: #234a2c;
  }
}
* { box-sizing: border-box; }
body { background: var(--bg); color: var(--fg); font-family: -apple-system, Segoe UI, Helvetica, Arial, sans-serif; margin: 0; padding: 0 1rem 4rem; }
header { position: sticky; top: 0; background: var(--bg); padding: 1rem 0; border-bottom: 1px solid var(--border); z-index: 10; }
h1 { font-size: 1.3rem; margin: 0 0 .5rem; }
#count { color: var(--muted); font-size: .9rem; }
#filter { width: 100%; max-width: 420px; padding: .5rem .7rem; font-size: 1rem; border: 1px solid var(--border); border-radius: 6px; background: var(--card-bg); color: var(--fg); margin-top: .5rem; }
main { max-width: 900px; margin: 0 auto; }
.artist { background: var(--card-bg); border: 1px solid var(--border); border-radius: 8px; padding: 1rem 1.2rem; margin: 1rem 0; }
.artist h2 { margin: 0 0 .4rem; font-size: 1.15rem; }
.badges { display: flex; flex-wrap: wrap; gap: .4rem; margin-bottom: .5rem; }
.badge { font-size: .75rem; padding: .15rem .5rem; border-radius: 999px; background: var(--badge-bg); color: var(--badge-fg); }
.pool-image { background: var(--pool-image); }
.pool-noimage { background: var(--pool-noimage); }
.st-unreviewed { background: var(--st-unreviewed); }
.st-draft { background: var(--st-draft); }
.st-verified { background: var(--st-verified); }
.meta-row { font-size: .88rem; color: var(--muted); margin: .15rem 0; }
.meta-row a { color: var(--accent); }
.sections { margin-top: .6rem; }
details { border-top: 1px solid var(--border); padding: .35rem 0; }
details > summary { cursor: pointer; font-weight: 600; font-size: .92rem; }
details ul { margin: .4rem 0 .3rem 1.1rem; padding: 0; }
details ul.nested { margin-left: 1.2rem; }
details li { margin: .2rem 0; font-size: .9rem; }
.empty { color: var(--muted); font-size: .88rem; margin: .3rem 0 .3rem 1.1rem; }
a { color: var(--accent); }
.hidden { display: none !important; }
"""

JS = """
const filterInput = document.getElementById('filter');
const artists = Array.from(document.querySelectorAll('.artist'));
const countEl = document.getElementById('count');
const total = artists.length;
function applyFilter() {
  const q = filterInput.value.trim().toLowerCase();
  let shown = 0;
  for (const el of artists) {
    const match = !q || el.dataset.name.includes(q) || el.textContent.toLowerCase().includes(q);
    el.classList.toggle('hidden', !match);
    if (match) shown++;
  }
  countEl.textContent = q ? `${shown} of ${total} artists` : `${total} artists`;
}
filterInput.addEventListener('input', applyFilter);
applyFilter();
"""


def main():
    rows = parse_dockets_table(DOCKETS_MD)
    articles = "\n".join(render_artist(row) for row in rows)

    html_doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Artist Dockets</title>
<style>{CSS}</style>
</head>
<body>
<header>
  <h1>Studio Museum Artist Dockets</h1>
  <div id="count">{len(rows)} artists</div>
  <input id="filter" type="text" placeholder="Filter by name or any docket text…">
</header>
<main>
{articles}
</main>
<script>{JS}</script>
</body>
</html>
"""
    OUT_PATH.write_text(html_doc, encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({len(rows)} artists)")


if __name__ == "__main__":
    main()
