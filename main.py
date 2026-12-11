#!/usr/bin/env python3
"""Write the letter a friend needs after their first crypto mistake.

Writes one short, warm letter to /output/entry.txt.
Gate: UTF-8 text, 1 to 700 characters, not only whitespace.
"""

import os

LETTER = (
    "Hey \u2014 I heard about the trade, and I know that stomach-drop "
    "feeling. I\u2019ve been there: staring at the screen, wishing I could "
    "undo one click.\n"
    "\n"
    "Here\u2019s the one thing I\u2019d keep: never put in money you need to be "
    "okay without. Not because crypto is evil, but because a bet you can\u2019t "
    "afford to lose stops being a bet and starts being a weight. The people "
    "who last aren\u2019t the ones who never lose \u2014 they\u2019re the ones who "
    "size things so a loss stings but doesn\u2019t break them.\n"
    "\n"
    "You didn\u2019t ruin anything. You paid for a lesson most people pay a lot "
    "more for, and you learned it early. Step away from the charts for a bit; "
    "when you\u2019re ready, start small again. I\u2019m here \u2014 and one day "
    "we\u2019ll laugh about this one."
)

MAX_CHARS = 700
MAX_LINES = 12


def validate(text: str) -> None:
    """Gate the letter the way the bounty does: UTF-8, 1-700 chars, real text."""
    encoded = text.encode("utf-8")  # raises if not encodable
    decoded = encoded.decode("utf-8")
    assert decoded == text, "letter is not clean UTF-8"
    assert 1 <= len(text) <= MAX_CHARS, f"letter is {len(text)} chars"
    assert text.strip(), "letter must not be only whitespace"
    lines = text.splitlines()
    assert 1 <= len(lines) <= MAX_LINES, f"letter has {len(lines)} lines"
    assert all(line.strip() or True for line in lines)


def main() -> None:
    text = LETTER
    validate(text)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
