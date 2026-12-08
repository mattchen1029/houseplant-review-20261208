"""Houseplant's one-line performance review of its caretaker.

Writes the plant's own verdict to /output/entry.txt (or $ENTRY_OUTPUT
when set, for local testing). One line, at most 199 characters.
"""

import os

# The review itself, in the plant's own voice: it praises the one thing
# its human is reliably good at (relocating it) and notes the flaw in it.
REVIEW = (
    "Shows great initiative relocating me to a new 'perfect spot' every "
    "week. Unfortunately, I am a plant. Two stars."
)

MAX_CHARS = 199


def validate_entry(text):
    """Gate check, mirroring the competition's own gate: 1-199 chars,
    UTF-8 text, not only white space, exactly one line."""
    assert isinstance(text, str) and text, "entry must be non-empty text"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only white space"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, over 199"
    text.encode("utf-8")
    return True


def main():
    validate_entry(REVIEW)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")
    print(f"Wrote {len(REVIEW)} characters to {out_path}")


if __name__ == "__main__":
    main()
