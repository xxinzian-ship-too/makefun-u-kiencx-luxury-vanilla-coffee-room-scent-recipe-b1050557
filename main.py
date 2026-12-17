#!/usr/bin/env python3
"""Luxury Vanilla Coffee Room Scent Recipe

Writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output), after gate
checks on emptiness, length, word count, and UTF-8 encodability.
Stdlib only.
"""

import os
import sys
from pathlib import Path

TEXT = (
    "Vanilla-coffee room scent (stovetop simmer, room use only):\n"
    "Water 500 ml, ground coffee 15 g, vanilla extract 5 ml, brown sugar 10 g, cinnamon stick 1 (about 3 g), orange peel 10 g, a pinch of salt.\n"
    "1. Add everything to a small pan; bring to the gentlest simmer, never a rolling boil.\n"
    "2. Simmer uncovered 20-30 minutes, topping up water so it never dries out.\n"
    "3. Turn off the heat and let the steam drift; strain before reusing once.\n"
    "Scent: warm vanilla first, roasted coffee underneath, a soft spiced-orange edge - like a quiet hotel lobby cafe. Never leave the pan unattended; not for skin."
)
MAX_CHARS = 800
MAX_WORDS = None
OUT_NAME = "entry.txt"  # handwritten dec17


def gate_error(text):
    if not text or not text.strip():
        return "empty text"
    if MAX_CHARS is not None and len(text) > MAX_CHARS:
        return f"text too long: {len(text)} chars > {MAX_CHARS}"
    if MAX_WORDS is not None and len(text.split()) > MAX_WORDS:
        return f"too many words: {len(text.split())} > {MAX_WORDS}"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"not valid utf-8: {exc}"
    return None


def write_entry(text, out_dir):
    out_path = Path(out_dir)
    out_path.mkdir(parents=True, exist_ok=True)
    target = out_path / OUT_NAME
    tmp = out_path / (OUT_NAME + ".tmp")
    tmp.write_text(text + "\n", encoding="utf-8")
    os.chmod(tmp, 0o644)
    tmp.replace(target)
    if target.read_text(encoding="utf-8") != text + "\n":
        raise RuntimeError("read-back verification failed")
    return target


def main():
    error = gate_error(TEXT)
    if error:
        print(error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        write_entry(TEXT, out_dir)
    except OSError as exc:
        print(f"write failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
