#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line (max 140 characters) in the voice of the Moon
reviewing Earth after watching it for four billion years.
Standard library only, no network, no randomness, fully deterministic.
"""

import os

# The Moon's one-line review of Earth, chosen after theme research:
# it pairs the Moon's daily work (pulling the tides for four billion
# years) with humanity's only visit (a flag and a footprint) — the
# paltry "thank-you" is the quiet sting, in a reviewer's voice.
MAX_CHARS = 140
LINE = (
    "Four billion years of pulling your tides, "
    "and all I got was a flag and a footprint."
)


def validate(text: str) -> str:
    """Check the gate: UTF-8 text of 1-140 chars, not only whitespace."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"line is {len(text)} chars, must be 1-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    text.encode("utf-8")
    return text


def write_entry(text: str, path: str) -> None:
    """Write the line exactly, no trailing newline, deterministic bytes."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main() -> None:
    text = validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(text, os.path.join(output_dir, "entry.txt"))


if __name__ == "__main__":
    main()
