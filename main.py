#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — make.fun competition entry.

Writes the complete omelette recipe as plain text to /output/entry.txt.
The sealed scorer requires UTF-8 text of 1-1000 characters, so the recipe
is kept well under that limit (886 characters).
"""

import os

RECIPE = "THE GOLDEN OMELETTE — one serving, golden outside and soft inside. Eggs: 3 large. Butter: 20g. Filling: 30g grated Gruyère + 1 tbsp chopped chives. Salt and black pepper. 1. Whisk eggs with a pinch of salt for 20 seconds until uniform and slightly frothy. 2. Melt butter in a 20cm pan over medium heat until foaming, not brown. 3. Pour in eggs; stir gently with a spatula for 20 seconds, then let it rest 30 seconds. 4. Scatter cheese and chives; tilt the pan, fold in thirds, and slide onto a warm plate. Variations: (1) Mushroom & thyme — sauté 50g sliced mushrooms in the butter first. (2) Smoked salmon & dill — fill with 30g salmon and fresh dill instead of cheese. Tips: (1) Use room-temperature eggs for even cooking. (2) Take the pan off the heat while the top is still glossy — it sets on the plate. (3) Keep total cooking under 2 minutes; overcooking is what turns it rubbery."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
