#!/usr/bin/env python3
"""Write one beginner DIY perfume recipe inspired by Black Opium's notes."""

import os

RECIPE = """Black Opium-inspired perfume, 30.00 g batch (about 13% strength).
Weigh on a 0.01 g scale into a glass bottle: perfumer's alcohol
(96% ethanol) 26.00 g; vanilla absolute 1.20 g; black coffee absolute
1.00 g; pear accord 0.45 g; jasmine absolute 0.30 g; orange blossom
absolute 0.30 g; patchouli oil 0.30 g; cedarwood oil 0.30 g; pink
pepper oil 0.15 g.
Mix: pour in half the alcohol. Stir in vanilla, coffee, patchouli
and cedar until dissolved, then jasmine and orange blossom, last
pear and pink pepper. Add the rest of the alcohol, cap, shake one
minute.
Macerate capped in a dark cupboard 3 weeks, shaking every
few days. If cloudy, chill overnight and pour through a coffee
filter, then rest one more week before wearing.
Safety: patch test first - one drop on the inner elbow, wait 24
hours, stop if it itches or reddens. Keep off broken skin and eyes,
away from flame (alcohol is flammable), out of children's reach.
Inspired by the public notes, not the original perfume.
"""


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip(), "entry must not be only whitespace"
    for note in ("coffee", "vanilla", "jasmine", "orange blossom",
                 "pear", "pink pepper", "patchouli", "cedar"):
        assert note in text.lower(), note
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
