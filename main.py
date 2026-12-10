#!/usr/bin/env python3
"""The Houseplant's Long Memory.

Writes one line to /output/entry.txt: the note a neglected houseplant
leaves for the person who forgot to water it.

The note: take your time — my leaves have learned to droop quietly so
they don't disturb you, and the soil has stopped expecting anything at
all. It is polite on the surface ("take your time") and cutting
underneath (the plant has given up expecting water), it uses two concrete
pieces of plant life (drooping leaves, dry soil), it has no setup and no
explanation, and it sounds like the plant's own weary, pointed voice.
"""

import os

NOTE = (
    "Take your time. My leaves have learned to droop quietly so they "
    "don't disturb you, and the soil has stopped expecting anything at all."
)


def main() -> None:
    # Gate check, run before writing: 1-200 characters, one line, not only
    # whitespace, UTF-8. The note is 134 characters, so it fits with room.
    assert 1 <= len(NOTE) <= 200, "note outside the 1-200 character gate"
    assert "\n" not in NOTE and NOTE.strip(), "note must be one non-blank line"
    NOTE.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE + "\n")


if __name__ == "__main__":
    main()
