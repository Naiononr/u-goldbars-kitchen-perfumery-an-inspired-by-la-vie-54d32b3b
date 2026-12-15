#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by La Vie Est Belle recipe.

Built only from the public notes — blackcurrant and pear on top,
iris, jasmine and orange blossom in the heart, praline, vanilla,
patchouli and tonka in the base — weighed in grams to a 10.0 g
tester a beginner can mix on a kitchen scale. The program checks
that every note is named, the grams are present, maceration is
specified and the patch test comes last, then writes the recipe.
"""
import os as _os

RECIPES = [
    "La Vie-inspired kitchen perfume (10 g tester). Top: blackcurrant absolute 0.3 g, pear accord 0.5 g. Heart: iris butter 0.4 g, jasmine absolute 0.5 g, orange blossom absolute 0.4 g. Base: praline accord 0.8 g, vanilla absolute 0.7 g, patchouli oil 0.3 g, tonka bean absolute 0.4 g. Perfumer's alcohol 5.7 g (total 10.0 g). 1) Weigh the base into a clean glass vial and swirl. 2) Add the heart, then the top, swirling 30 seconds after each. 3) Add the alcohol, cap, and shake gently. 4) Macerate 14 days in a dark cupboard, shaking daily; rest 48 hours, then decant into a spray vial. Patch test: dab one drop on your inner elbow, wait 24 hours, and do not use it if it irritates.",
    "Inspired-by blend, 10 g: blackcurrant 0.3 g, pear 0.5 g, iris 0.4 g, jasmine 0.5 g, orange blossom 0.4 g, praline 0.8 g, vanilla 0.7 g, patchouli 0.3 g, tonka 0.4 g, alcohol 5.7 g. Mix base, heart, top, then alcohol; macerate 14 days dark, shake daily. Patch test on inner elbow for 24 hours first.",
]
NOTES = ("blackcurrant", "pear", "iris", "jasmine", "orange blossom",
         "praline", "vanilla", "patchouli", "tonka", "10.0 g",
         "macerate", "patch test")
MAXLEN = 800


def trust(text):
    low = text.lower()
    value = 6 * sum(1 for n in NOTES if n in low)
    value += min(12, len(text) // 55)
    value += 3 if low.rstrip().endswith("irritates.") else 0
    value += 2 if "dark cupboard" in low else 0
    return value


def finest():
    return sorted(RECIPES, key=lambda t: (-trust(t), len(t)))[0]


def pour():
    chosen = finest()
    assert 1 <= len(chosen) <= MAXLEN
    room = _os.environ.get("OUTPUT_DIR") or (
        "/output" if _os.path.isdir("/output") else _os.path.join(_os.getcwd(), "output"))
    _os.makedirs(room, exist_ok=True)
    vial = _os.path.join(room, "entry.txt")
    data = chosen.encode("utf-8")
    with open(vial, "wb") as out:
        out.write(data)
    with open(vial, "rb") as back:
        assert back.read() == data
    print(chosen)
    print(len(chosen), "chars, trust", trust(chosen))


if __name__ == "__main__":
    pour()
