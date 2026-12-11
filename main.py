"""Restart Required to Update: The Honest One-Line Popup.

Writes a single plain-text line (max 199 characters) to /output/entry.txt,
or to the path in the ENTRY_OUT environment variable for local testing.
"""

import os

# Final line, chosen over two alternates for the fastest painful laugh:
# the footnote exposes the popup's "only 2 minutes" lie with the real cost
# (47 unsaved tabs, re-logging in, forgetting the job), and the snooze
# button admits what "Later" actually means.
ENTRY = (
    "Restart Required to Install Updates: only 2 minutes* (*plus 40 "
    "reopening 47 unsaved tabs, re-logging into everything, and "
    "remembering your job). [Now] [Lie again in 1 hour]"
)


def validate(entry: str) -> str:
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if len(entry) > 199:
        raise ValueError(f"entry is {len(entry)} characters; limit is 199")
    # Plain text only: reject Markdown headings, links, and code spans.
    if entry.startswith("#") or "](" in entry or "`" in entry:
        raise ValueError("entry must be plain text, not Markdown")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")


if __name__ == "__main__":
    main()
