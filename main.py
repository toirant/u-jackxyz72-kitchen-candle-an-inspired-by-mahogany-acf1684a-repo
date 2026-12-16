# SPDX-License-Identifier: MIT
"""Write an original inspired-by mahogany teakwood candle recipe.

The recipe below is an original formulation inspired only by the public
scent-note description (mahogany, black teakwood, dark oak, frosted
lavender). It is not affiliated with, or a copy of, any branded product.
Quantities are scaled for a single first-timer batch in one jar, with
temperatures in both Celsius and Fahrenheit so a kitchen thermometer
in either scale works.
"""

import os

# One entry, kept dense and practical: amounts first, then the method a
# beginner can follow without extra equipment beyond a double boiler,
# a thermometer, a scale, and a heatproof pouring jug.
ENTRY = """Kitchen Candle (inspired-by, not affiliated): a warm mahogany-teakwood style candle for a first-timer.

Yield: one 8 oz (240 ml) amber jar, about 6.5 cm diameter.
Wax: 200 g soy-coconut blend (70/30), weighed dry.
Fragrance: 10% load = 20 g total candle-safe fragrance oil: 9 g mahogany, 6 g black teakwood, 3 g dark oak, 2 g frosted lavender.
Wick: CDN-12 or ECO-12 cotton wick, fixed centred with a wick sticker; trim to 6 mm before lighting.

1. Melt wax in a double boiler to 75°C (167°F); never heat wax directly.
2. Off the heat, cool to 65°C (149°F), add fragrance, stir gently for 2 minutes so it binds evenly.
3. Cool to 57°C (135°F), pour slowly down the inside of the jar to avoid bubbles; tap the jar and centre the wick with a holder.
4. Cool undisturbed 24 hours, lid it, then cure 10-14 days before the first burn for the best scent throw.

Safety: burn on a heatproof surface for at most 4 hours, never leave it unattended, and stop when 13 mm of wax remains.
"""


def main() -> None:
    """Write the recipe to the grader's output path as UTF-8."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
