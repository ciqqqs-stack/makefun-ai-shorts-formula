#!/usr/bin/env python3
"""Best AI Shorts Formula entry: writes the formula to /output/entry.txt."""

import os

ENTRY = (
    "0-2s: 06:00 alarm; VO 'My AI earned while I slept' Loop: how much? "
    "CAPTIONS word-by-word Anton Bold $ yellow bottom. "
    "BEATS 2-7 balance; 7-19 02:00/03:30/05:00 1 line each; 19-24 fail; "
    "24-30 balance, 'Beat it?' "
    "TOOLS Runway/ElevenLabs/CapCut 9:16 30fps. SERIES same alarm daily."
)


def main() -> None:
    # Gate from RULES.txt: /output/entry.txt must be UTF-8 text of
    # 1 to 280 characters, not only white space. Fail loudly here
    # instead of shipping an entry the scorer would reject.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, gate is 1-280"
    assert ENTRY.strip(), "entry must not be only white space"
    path = "/output/entry.txt"
    os.makedirs("/output", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match the formula"
    print(f"wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
