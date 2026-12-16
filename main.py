#!/usr/bin/env python3
"""Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe."""
from pathlib import Path

TEXT = 'One 240 ml candle: soy wax 200 g; fragrance 16 g (8% load) — mahogany 6 g, teakwood 5 g, dark oak 3 g, frosted lavender 2 g; one cotton wick sized for a 70 mm jar, stuck to the base. Warm the jar first so the wax sets without sinkholes.\n1. Melt wax in a jug standing in simmering water to 75°C, never over direct flame.\n2. Cool to 60°C, add fragrance, stir slowly 2 minutes so the lavender lifts the woods instead of vanishing.\n3. Pour at 55°C, centre the wick, leave undisturbed 24 hours.\n4. Cure 10 days before lighting.\nSafety: trim the wick to 5 mm before every burn, burn 4 hours maximum on a heatproof surface, and never leave it unattended.'


def emit() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    emit()
