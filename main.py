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

# Gate limits mirrored here so a careless future edit to NOTE fails loudly
# at run time instead of silently producing an ineligible entry: the note
# must be non-blank, occupy exactly one line (no embedded newlines, no
# leading/trailing padding that could inflate the count), stay within
# MAX_CHARS characters, and stay within MAX_WORDS whitespace-separated
# words. Validation runs before anything is written to disk.


def check_note(text):
    """Refuse to file a note that breaks the stated limits.

    Checks, in order: non-blank content, single line, no surrounding
    whitespace, character limit, then word limit. Raising here keeps a
    malformed resignation from ever reaching ``entry.txt``.
    """
    if not text.strip():
        raise ValueError("resignation must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("resignation must stay on one line")
    if text != text.strip():
        raise ValueError("resignation must not have leading/trailing space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"resignation is {len(text)} chars, limit {MAX_CHARS}")
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError(f"resignation is {words} words, limit {MAX_WORDS}")


def main():
    check_note(NOTE)
    # Honour MAKEFUN_OUTPUT_DIR when set (even to a nested path that does
    # not exist yet); otherwise fall back to the grader's /output. A blank
    # or whitespace-only value is treated as unset rather than writing to
    # a directory literally named with spaces.
    configured = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    out_dir = Path(configured) if configured else Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        raise SystemExit(
            f"cannot create output directory {out_dir}: {exc}"
        ) from exc
    target = out_dir / "entry.txt"
    try:
        target.write_text(NOTE + "\n", encoding="utf-8")
    except OSError as exc:
        raise SystemExit(f"cannot write resignation to {target}: {exc}") from exc


if __name__ == "__main__":
    main()
