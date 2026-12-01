#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — winning recipe (C3, Tomato-Gochujang Parmesan).

Writes the recipe text to /output/entry.txt. The text is the whole entry:
one pack of instant noodles, exact amounts for broth boost, protein,
vegetables, egg and toppings, timed steps, two variations, three tips.
Gate: UTF-8 text of 1 to 1000 characters. Winner of blind pairwise votes
against 11 other candidates (see RECORD.md in the build work dir).
"""

import os

LINE = (
    "TOMATO-GOCHUJANG PARMESAN BOWL \u2014 1 pack tomato instant noodles. "
    "Broth boost: 2 tbsp tomato paste + 1 tsp gochujang + 1 tsp butter + "
    "1/2 tsp sugar, stirred into the seasoning. Protein: 60 g sliced salami "
    "or chorizo. Veg: 1 handful cherry tomatoes, halved; 4 spring onions, "
    "sliced. Egg: 1, boiled 6 1/2 min, halved. Toppings: 2 tbsp grated "
    "parmesan + a pinch of dried oregano. Cook: boil 400 ml water; fry salami "
    "1 min on medium-high until the edges curl. Add water and noodles, cook "
    "3 min. Stir in tomato paste, gochujang, butter and sugar; simmer 1 min. "
    "Add cherry tomatoes, cook 30 sec. Serve in a warm bowl, top with the "
    "egg, parmesan, oregano and spring onions. Variations: swap salami for "
    "80 g mushrooms + 1 tsp smoked paprika; swap parmesan for 1 tbsp cream "
    "cheese stirred in at the end. Tips: 1) Fry the paste 30 sec before "
    "adding water and its raw edge disappears. 2) Sugar is not sweetness \u2014 "
    "it rounds the tomato's acid. 3) Parmesan on top, never boiled in, or "
    "the broth turns grainy."
)

assert 1 <= len(LINE.encode("utf-8")) <= 1000, len(LINE.encode("utf-8"))
assert LINE.strip(), "entry must not be only whitespace"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(f"entry: {len(LINE.encode('utf-8'))} bytes, {len(LINE)} chars")
