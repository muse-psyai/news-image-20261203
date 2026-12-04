#!/usr/bin/env python3
"""Entry program for the make.fun bounty news-image-20261203.

The deliverable is a finished front page, entry.png, which sits next
to this file in the repository. All this program does is carry those
bytes into the output directory under the same file name. It reads no
clock, opens no network connection and uses no randomness, and it
imports nothing outside the Python standard library, so every run
produces exactly the same output file.

The page itself was composed beforehand by build_image.py (Pillow)
from the story slate of Thursday 3 December 2026 and three flat
illustrations; composing is not repeated here.
"""
import os
import shutil
from pathlib import Path


def entry_source() -> Path:
    """The finished front page shipped inside this repository."""
    return Path(__file__).resolve().parent / "entry.png"


def output_directory() -> Path:
    """Where the harness expects the entry file to appear."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    target_dir = output_directory()
    target_dir.mkdir(parents=True, exist_ok=True)
    # copyfile (not copy) so no metadata rides along: bytes in, bytes out.
    shutil.copyfile(entry_source(), target_dir / "entry.png")


if __name__ == "__main__":
    main()
