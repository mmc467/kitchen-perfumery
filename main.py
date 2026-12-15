#!/usr/bin/env python3
"""Kitchen Perfumery entry: print the recipe, mirror it to /output."""

import os
from pathlib import Path

TITLE = "Kitchen Perfumery — an original inspired-by blend (public notes only, not the proprietary formula)"

INGREDIENTS = [
    ("Top", "blackcurrant bud absolute 0.30 g; pear accord (or pear ester fragrance oil) 0.70 g"),
    ("Heart", "iris butter (or orris accord) 0.60 g; jasmine absolute 0.80 g; orange blossom absolute 0.50 g"),
    ("Base", "praline accord 1.20 g; vanilla absolute 1.40 g; patchouli oil 0.60 g; tonka bean absolute 0.90 g"),
    ("Carrier", "fractionated coconut oil or jojoba oil 3.00 g"),
]

STEPS = [
    "Warm the thick absolutes (vanilla, tonka, praline, iris) in a cup of warm water for 5 minutes so they pour.",
    "In a clean glass vial, add base notes first (praline, vanilla, patchouli, tonka), swirl 30 seconds.",
    "Add heart notes (iris, jasmine, orange blossom), swirl; then top notes (blackcurrant, pear), swirl.",
    "Add carrier oil, cap tightly, shake gently for 1 minute.",
    "Macerate in a dark cupboard 14 days, shaking once a day; the praline-vanilla base rounds out and the pear softens.",
    "Rest 2 more days, then decant into a roller bottle. Use within 6 months; store away from heat and light.",
]

SAFETY = (
    "Safety: patch-test a drop on the inner elbow and wait 24 hours before wearing; "
    "stop use if irritation occurs, and never apply undiluted absolutes to skin."
)


def build_entry() -> str:
    lines = [TITLE, "", "Makes 10.0 g of perfume oil. Weigh everything on a 0.01 g scale.", ""]
    lines.append("Ingredients (grams):")
    lines.extend(f"{layer}: {items}" for layer, items in INGREDIENTS)
    total_grams = 0.30 + 0.70 + 0.60 + 0.80 + 0.50 + 1.20 + 1.40 + 0.60 + 0.90 + 3.00
    lines.append(f"Total: {total_grams:.2f} g")
    lines.append("")
    lines.append("Steps:")
    lines.extend(f"{index}. {step}" for index, step in enumerate(STEPS, start=1))
    lines.append("")
    lines.append(SAFETY)
    return "\n".join(lines)


def main() -> None:
    entry = build_entry()
    print(entry)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
