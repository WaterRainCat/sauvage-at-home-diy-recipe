#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe — entry generator.

Writes one original inspired-by DIY perfume recipe (a home blend evoking
the public notes of Dior Sauvage) to ``entry.txt`` inside the output
directory named by the ``MAKEFUN_OUTPUT_DIR`` environment variable
(default ``/output``).

Python 3.13, standard library only. Output is deterministic: the same
bytes on every run. Drop convention: 1 drop ≈ 0.05 mL (20 drops ≈ 1 mL),
so the drops and millilitres in the recipe agree with each other.
"""

import os
import sys
from pathlib import Path

RECIPE = """DIY Sauvage-style Eau de Toilette (30 mL, 12%) — inspired-by, not the commercial formula.

CONCENTRATE (3.6 mL) — mix in a 30 mL amber glass bottle, base to top:
- Ambroxan 10% — 10 drops (0.5 mL)
- Vanilla absolute 10% — 12 drops (0.6 mL)
- Lavender oil — 16 drops (0.8 mL)
- Sichuan pepper oil — 6 drops (0.3 mL)
- Star anise oil — 4 drops (0.2 mL)
- Calabrian bergamot oil, bergaptene-free — 24 drops (1.2 mL), added last.

MACERATE: cap and swirl, then rest 14 days in a cool dark place, shaking daily; usable after 48 h.
DILUTE: add 26.4 mL perfumer's alcohol (95% ethanol) to reach 30 mL — 12% fragrance. Chill 24 h, filter, rest 1 week before use.

SAFETY: patch-test one diluted drop on the inner forearm, wait 24 h. Alcohol is flammable — no flames, mix in ventilated air. Bergamot is phototoxic — avoid sun on sprayed skin. Store upright, cool and dark; use within 12 months."""


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    text = RECIPE
    if not (1 <= len(text) <= 1000) or not text.strip():
        print(f"recipe length {len(text)} out of range 1-1000", file=sys.stderr)
        return 1
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
