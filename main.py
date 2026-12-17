"""Effective After Dinner — a one-line resignation, filed by the house cat.

Running this module leaves the note where the grader expects it:
``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (falling back to ``/output``).
Only the standard library is used.
"""

import os
from pathlib import Path

# The resignation itself. One line, formal register, deadpan sting.
NOTE = (
    "Dear Management, I resign effective after dinner: your performance "
    "review cites late feeding, unscooped litter, and locking me out of "
    "the bathroom. Severance: tuna."
)

MAX_CHARS = 200
MAX_WORDS = 25


def check_note(text):
    """Refuse to file a note that breaks the stated limits."""
    if not text.strip():
        raise ValueError("resignation must not be blank")
    if "\n" in text:
        raise ValueError("resignation must stay on one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"resignation is {len(text)} chars, limit {MAX_CHARS}")
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError(f"resignation is {words} words, limit {MAX_WORDS}")


def main():
    check_note(NOTE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
