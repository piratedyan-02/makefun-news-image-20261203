#!/usr/bin/env python3
"""Write the 3 December 2026 world-news infographic to /output/entry.png.

Entry for the make.fun bounty "Sum up 3 December's world news in one image"
($100, https://make.fun/bounty/news-image-20261203), by @piratedyan-02.

Deterministic: copies the bundled entry.png byte-for-byte to
/output/entry.png. No network. The image is a 1024x1024 front-page
infographic (120970 bytes) summing up Thursday 3 December 2026: Kim Jong
Un's first state visit to China, Warren Buffett dies aged 96, 24 killed
in Russian strikes on Ukraine, a magnitude 7.5 quake off Alaska's
Aleutian Islands, a UN report on war crimes in Lebanon, and the Epstein
files bill reaching President Trump's desk. Inside the bounty's gate (a
whole PNG, at most 1 MiB, at most 1024x1024).
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = os.environ.get("OUTPUT_PATH", "/output/entry.png")

def main() -> int:
    if not os.path.exists(SRC):
        print("entry.png not built yet — see README.md", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST} ({os.path.getsize(DST)} bytes)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
