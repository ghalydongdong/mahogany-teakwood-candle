import os

TEXT = """A dark-wood kitchen candle, weighed like a recipe.

For one 200 g candle:
- Soy wax 176 g
- Fragrance oil 24 g total: mahogany 8 g, teakwood 7 g, dark oak 5 g, frosted lavender 4 g
- Cotton wick, sized for a 70-80 mm jar, 1 piece (about 1 g)
- Heatproof jar, 220 ml

Steps:
1. Fix the wick to the jar base, centre it, and warm the jar slightly.
2. Melt wax in a water bath to 75 C. Remove from heat.
3. At 65 C stir in fragrance slowly, 2 minutes.
4. Pour at 58-60 C in one steady stream, wick centred.
5. Cool 4 hours, trim wick to 5 mm, cure 7 days before first burn.

Burn safety: heatproof surface, max 3 hours, never unattended, away from curtains, children, and pets; stop at 10 mm wax left."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
