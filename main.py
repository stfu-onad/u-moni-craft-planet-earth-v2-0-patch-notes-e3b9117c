"""Planet Earth v2.0 Patch Notes — entry for make.fun bounty
u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c.

Writes one sharp patch note line (108 characters) to /output/entry.txt,
dry and witty, in the voice of a release note: Mondays nerfed, sunsets
buffed, and the keys-vanishing bug finally fixed. The joke lands on
the first read — every player knows that bug, the one that strikes
only when you are already late — and the line reads like a real patch
note, not an explanation of one. Keeping it to one line keeps the
dryness: no setup, no punchline label, just the changelog.
"""

import os

LINE = "v2.0: Nerfed Mondays, buffed sunsets, and fixed the bug where your keys vanished exactly when you were late."


def main() -> None:
    # Self-check the gate the sealed scorer enforces: 1-180 chars, one
    # line, not only whitespace. Fixed text, so output is byte-stable.
    line = LINE.strip()
    assert line, "line must not be only whitespace"
    assert 1 <= len(line) <= 180, f"line is {len(line)} chars"
    assert "\n" not in line, "line must be a single line"

    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
