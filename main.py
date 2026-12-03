#!/usr/bin/env python3
"""Fridge Raid Breakfast: The $5 Student Recipe Contest.

Writes one complete 10-minute, high-protein student breakfast recipe
to /output/entry.txt. Gate: 1-1000 characters of UTF-8 text.
"""

import os
import shutil

ENTRY = """FRIDGE-RAID SCRAMBLE — 10-minute protein pan
Technique: crispy-edge scramble — hot, fast eggs with golden, lacy edges.

2 eggs, 150g Greek yogurt, 2 slices bread, 30g frozen spinach, 30g grated cheddar, 1 tsp butter, 1/4 tsp salt, 1/4 tsp smoked paprika, 1/8 tsp black pepper.
1. Microwave spinach 60 sec; squeeze dry.
2. Melt butter in a pan, medium-high. Toast bread 60 sec a side; lift out.
3. Beat eggs with salt, paprika, pepper. Pour in, wait 20 sec, fold 60 sec till just set.
4. Fold in spinach and cheddar off heat. Serve on toast, yogurt on the side.
~40g protein per serving.

Variations: Chilli-crunch — swap paprika for 1/2 tsp chilli flakes + 1 tbsp sriracha. Mushroom melt — swap spinach for 50g mushrooms, fried 2 min first.

Tips: 1) Squeeze spinach dry or the eggs go watery. 2) Pull eggs off heat while glossy — they finish in the pan's heat. 3) Toast bread first, while the pan is hottest.

Golden lacy edges, molten cheddar, cool yogurt — breakfast that tastes like you tried."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of the output dir, never the dir itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    # Gate: 1-1000 characters, not only whitespace.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    assert text.strip(), "entry is only whitespace"
    # Brief fit: numbered steps, a protein figure, and the two variations.
    assert "1." in text and "4." in text, "entry must carry numbered steps"
    assert "protein per serving" in text, "entry must state protein per serving"
    assert "Variations:" in text and "Tips:" in text, "entry must carry variations and tips"

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    # Verify the file on disk round-trips exactly.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "written entry does not match"
    assert 1 <= len(written) <= 1000, "written entry fails the gate"
    print(f"wrote {out_path}: {len(text)} chars, {len(text.split())} words")


if __name__ == "__main__":
    main()
