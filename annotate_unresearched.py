#!/usr/bin/env python3
"""One-off: make explicit, in each docket's Notes, why Shown at/Press are
still 'Not yet researched' -- for the 4 dockets where identity is
genuinely unconfirmed (so exhibition/press history was deliberately not
attached to a possibly-wrong person) and the 1 docket that isn't a real
person at all. Added 2026-09-04 after a manual audit distinguished these
from actual research gaps (see fill_gap_dockets.py)."""

from docket_html_utils import DOCKETS_HTML, append_note, get_article_span


UNCONFIRMED_IDENTITY_NOTE = (
    "Shown at and Press are deliberately left “Not yet researched” "
    "rather than filled in — this docket's identity is still unconfirmed "
    "(see the note above), and attaching exhibition/press history to it "
    "risks documenting the wrong artist's career. Revisit once identity "
    "is confirmed."
)

NOT_A_PERSON_NOTE = (
    "Shown at and Press are deliberately left “Not yet researched” "
    "because there is no person to research: this is the museum's own "
    "placeholder credit line for unattributed photographs, not an artist "
    "name."
)


def main():
    text = DOCKETS_HTML.read_text(encoding="utf-8")

    for slug in ["ra%C3%BAl-acero", "bk-adams", "lotte-andersen", "sheila-batiste"]:
        m = get_article_span(text, slug)
        article = append_note(m.group(0), UNCONFIRMED_IDENTITY_NOTE)
        text = text[: m.start()] + article + text[m.end() :]

    m = get_article_span(text, "unidentified-artist-2")
    article = append_note(m.group(0), NOT_A_PERSON_NOTE)
    text = text[: m.start()] + article + text[m.end() :]

    DOCKETS_HTML.write_text(text, encoding="utf-8")
    print("Annotated 5 dockets explaining their unresearched Shown at/Press fields.")


if __name__ == "__main__":
    main()
