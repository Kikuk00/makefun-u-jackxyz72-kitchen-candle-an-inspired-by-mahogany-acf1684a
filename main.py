import os

ENTRY = """MAHOGANY TEAKWOOD, 218G FILL: 200G COCONUT-SOY, 9% LOAD, CD-14 WICK
Inspired by rich mahogany, black teakwood, dark oak and frosted lavender - an original home blend, not the proprietary formula. Use a 300ml (75mm-wide) amber jar, 200g coconut-soy wax, 18g fragrance oil (9% of wax weight; 218g total fill), and one CD-14 cotton wick glued centred. Blend the 18g as: mahogany 6.3g, black teakwood 5.4g, dark oak 3.6g, frosted lavender 2.7g.
1) Melt wax in a double boiler to 68C; no direct flame. 2) Off heat, cool to 60C, add fragrance, stir slowly 2 full minutes so it binds. 3) Cool to 55C, pour slowly down the jar wall to avoid bubbles; centre the wick with a clothespin. 4) Set 24 hours untouched, then trim wick to 5mm.
Cure 10-14 days before burning: lavender softens, woods deepen. Safety: burn max 4 hours, on a heatproof surface, never unattended, stop at 10mm wax left. First burn: full melt pool in 2-3 hours; if it tunnels, use CD-16 next pour."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
