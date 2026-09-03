#!/usr/bin/env python3
"""
One-off merge: pulls the Wikipedia-search-attempt data recorded in
ARTIST_IMAGE_NOWIKI.md / ARTIST_NOIMAGE_NOWIKI.md (the search links, any
"Search lands on" rejected-namesake note, and the manual review Notes line)
into each artist's own docket file, as a new "## Wikipedia search" section.
Dates and Museum page are skipped since every docket already carries those
in its frontmatter.

Idempotent — a docket that already has a "## Wikipedia search" section is
left untouched, so re-running after a NOWIKI/docket edit is safe.

Usage:
    python3 merge_nowiki_into_dockets.py
"""

import re
from pathlib import Path

ROOT = Path(__file__).parent
ARTIST_DATA = ROOT / "ARTIST_DATA"
DOCKETS_DIR = ARTIST_DATA / "dockets"
DOCKETS_MD = ARTIST_DATA / "DOCKETS.md"

ENTRY_RE = re.compile(r"(?m)^## (\d+)\. (.+)$")
TABLE_ROW_RE = re.compile(
    r"^\| \[(?P<name>.+?)\]\((?P<path>dockets/.+?)\) \| (?P<dates>.*?) \| "
    r"(?P<pool>.*?) \| (?P<status>.*?) \|$"
)


def parse_entry_body(name, body):
    rec = {"search_wikipedia": None, "search_google": None,
           "search_lands_on": None, "notes": ""}
    for line in body.strip("\n").splitlines():
        line = line.strip()
        if not line:
            continue
        if re.match(r"^- Dates: ", line) or re.match(r"^- \[Museum page\]\(", line):
            continue  # already in the docket's frontmatter
        m = re.match(r"^- \[Search Wikipedia\]\((.+)\)$", line)
        if m:
            rec["search_wikipedia"] = m.group(1)
            continue
        m = re.match(r"^- \[Search Google\]\((.+)\)$", line)
        if m:
            rec["search_google"] = m.group(1)
            continue
        m = re.match(r"^- Search lands on: (.+)$", line)
        if m:
            rec["search_lands_on"] = m.group(1)
            continue
        m = re.match(r"^- Notes:\s?(.*)$", line)
        if m:
            rec["notes"] = m.group(1).strip()
            continue
        raise ValueError(f"{name}: unrecognized NOWIKI line: {line!r}")
    return rec


def parse_nowiki(path):
    text = path.read_text(encoding="utf-8")
    parts = ENTRY_RE.split(text)
    entries = {}
    for i in range(1, len(parts), 3):
        name = parts[i + 1].strip()
        entries[name] = parse_entry_body(name, parts[i + 2])
    return entries


def parse_dockets_table(path):
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        m = TABLE_ROW_RE.match(line.strip())
        if m:
            rows.append(m.groupdict())
    return rows


def build_section(rec):
    lines = ["## Wikipedia search", ""]
    if rec["search_wikipedia"]:
        lines.append(f"- [Search Wikipedia]({rec['search_wikipedia']})")
    if rec["search_google"]:
        lines.append(f"- [Search Google]({rec['search_google']})")
    if rec["search_lands_on"]:
        lines.append(f"- Search lands on: {rec['search_lands_on']}")
    notes = rec["notes"] if rec["notes"] else "None yet."
    lines.append(f"- Review notes: {notes}")
    lines.append("")
    return "\n".join(lines)


def insert_section(text, section):
    if "## Wikipedia search" in text:
        return text, False
    for anchor in ("## Wikipedia mentions", "## Notes"):
        idx = text.find(f"\n{anchor}")
        if idx != -1:
            return text[: idx + 1] + section + "\n" + text[idx + 1 :], True
    return text.rstrip("\n") + "\n\n" + section, True


def main():
    image_pool = parse_nowiki(ARTIST_DATA / "ARTIST_IMAGE_NOWIKI.md")
    noimage_pool = parse_nowiki(ARTIST_DATA / "ARTIST_NOIMAGE_NOWIKI.md")
    rows = parse_dockets_table(DOCKETS_MD)

    changed = skipped = missing = 0
    for row in rows:
        pool_dict = image_pool if row["pool"] == "has images" else noimage_pool
        rec = pool_dict.get(row["name"])
        if rec is None:
            print(f"MISSING NOWIKI entry for {row['name']!r} (pool={row['pool']})")
            missing += 1
            continue

        docket_path = ROOT / "ARTIST_DATA" / row["path"]
        text = docket_path.read_text(encoding="utf-8")
        new_text, did_insert = insert_section(text, build_section(rec))
        if did_insert:
            docket_path.write_text(new_text, encoding="utf-8")
            changed += 1
        else:
            skipped += 1

    print(f"\nUpdated {changed} dockets, skipped {skipped} (already merged), "
          f"{missing} missing NOWIKI entries.")


if __name__ == "__main__":
    main()
