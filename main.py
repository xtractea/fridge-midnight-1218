#!/usr/bin/env python3
"""One line about opening the fridge at midnight, staged like theatre."""
import os
from pathlib import Path

# SPDX-License-Identifier: MIT

SCENE = {
    "cue": "Opening the fridge at midnight isn't hunger, it's an encore:",
    "cast": "the light applauds, the leftovers bow,",
    "exit": "and I take my bow holding only a glass of water.",
}


def curtain_up() -> str:
    sentence = " ".join(SCENE.values())
    if sentence.count("midnight") != 1:
        raise ValueError("the scene happens once a night")
    if not (1 <= len(sentence) <= 200):
        raise ValueError(f"entry length {len(sentence)} out of bounds")
    return sentence


def main() -> None:
    text = curtain_up()
    assert "\n" not in text, "one line, one encore"
    default = Path("/output/entry.txt")
    fallback_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if default.parent.exists():
        target = default
    elif fallback_dir:
        target = Path(fallback_dir) / "entry.txt"
    else:
        target = Path("entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
