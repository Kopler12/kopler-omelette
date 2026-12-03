#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — make.fun competition entry.

Writes the complete omelette recipe as plain text to /output/entry.txt.
The sealed scorer requires UTF-8 text of 1-1000 characters, so the recipe
is kept well under that limit.
"""

import os

RECIPE = "THE GOLDEN OMELETTE — one serving, golden outside, soft and custardy inside. Eggs: 3 large. Butter: 20g. Filling: 30g grated Gruyère + 1 tbsp chopped chives. Salt and black pepper. 1. Whisk the eggs with a pinch of salt for 20 seconds until smooth and just frothy. 2. Melt the butter in a 20cm pan over medium heat until it foams — never let it brown. 3. Pour in the eggs; stir gently with a spatula for 20 seconds, then leave it to set for 30 seconds. 4. Scatter the cheese and chives, tilt the pan, fold into thirds and slide onto a warm plate. Variations: (1) Mushroom & thyme — sauté 50g sliced mushrooms in the butter first. (2) Smoked salmon & dill — swap the cheese for 30g salmon and fresh dill. Tips: (1) Start with room-temperature eggs so they cook evenly. (2) Take the pan off the heat while the top is still glossy — it finishes setting on the plate. (3) Keep the whole cook under 2 minutes; overcooking is what makes it rubbery."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
