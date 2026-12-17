#!/usr/bin/env python3
"""Write a short original DIY perfume recipe entry."""
import os
from pathlib import Path

TEXT = """Kitchen Perfume, Libre-inspired (original, ~10 g)
Top: lavender oil 0.60 g, mandarin oil 0.40 g, blackcurrant bud 0.15 g, petitgrain oil 0.25 g.
Heart: lavender absolute 0.50 g, orange blossom absolute 0.35 g, jasmine absolute 0.25 g.
Base: white musk 0.50 g, vanilla absolute 0.40 g, cedarwood oil 0.30 g, ambroxan (ambergris substitute) 0.20 g.
Carrier: perfumer's alcohol 6.10 g.
Mix base, heart, then top in a clean glass vial; add alcohol and swirl. Cap, macerate dark/cool 14 days, swirling daily. Chill 2 days, filter if cloudy, decant to a 10 ml spray; rest 3 days.
Safety: patch-test inner elbow 24 h; avoid eyes/broken skin/sun on sprayed skin; keep from flame. Stop if irritation occurs.
"""


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path.cwd() / "output"
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
