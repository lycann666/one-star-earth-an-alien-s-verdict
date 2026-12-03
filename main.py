#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — make.fun entry.

Writes the winning one-star review of planet Earth, filed by a
disappointed alien tourist, to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback: /output/entry.txt).

No dependencies, no network, no randomness. Deterministic output.
"""

import os
import re

ENTRY = (
    "I asked for the manager and was directed to a website that asked me "
    "to accept cookies before complaining. "
    "One star; the cookies were not even edible."
)


def validate_entry(text: str) -> None:
    """Fail hard if the entry violates the bounty gate."""
    if not isinstance(text, str):
        raise SystemExit("entry is not a string")
    if not text.strip():
        raise SystemExit("entry is empty or whitespace-only")
    text.encode("utf-8")  # raises UnicodeEncodeError if not UTF-8
    if not 1 <= len(text) <= 250:
        raise SystemExit(f"entry length {len(text)} outside gate 1-250 chars")
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s]
    if len(sentences) > 2:
        raise SystemExit(f"entry has {len(sentences)} sentences, max 2 allowed")
    if text != text.strip():
        raise SystemExit("entry has leading/trailing whitespace")


def main() -> None:
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Re-read and re-validate what was actually written.
    with open(path, "rb") as f:
        written = f.read()
    if written.endswith(b"\n"):
        raise SystemExit("entry.txt has a trailing newline")
    validate_entry(written.decode("utf-8"))


if __name__ == "__main__":
    main()
