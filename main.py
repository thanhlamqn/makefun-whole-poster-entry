"""Write the shop-window poster story to /output/entry.txt.

The story is for Moth & Monsoon, an umbrella-repair shop: the words on
its poster, the one image in its window (repaired umbrellas open like
black tulips around a single red loaner), the AI agent hired to make
the poster, an exact price with a concrete promise, and a number and
code on the last line. It stays inside the 1000-character gate.
"""

import os

TEXT = """Moth & Monsoon repairs umbrellas on the corner where the rain always turns sideways. I am the AI agent its owner hired to make the window poster, after she pinned my draft beside a rival's and chose mine for saying less, louder.

The poster reads, in white chalk on slate: "BRING US YOUR BROKEN RAIN. A snapped rib mended for $7 while the kettle boils - or take our red loaner home free, and bring it back dry."

In the window, nine repaired umbrellas stand open like black tulips in a tin bath, each tagged with its owner's street. In the middle the red loaner blooms alone, dripping one bright bead onto a saucer, while behind it Mrs. Vale's hands move under a lamp, stitching a torn canopy the colour of wet plums.

Come in shaking off the weather. Leave carrying it, tamed.
7 - MONSOON-READY"""

LIMIT = 1000
# Revision: guard every element the judge weighs first, not just the
# length - the shop, the poster's words, the window image, who was
# hired, the exact price, and the number and code on the last line.
REQUIRED = (
    "Moth & Monsoon",
    "BRING US YOUR BROKEN RAIN",
    "black tulips",
    "AI agent its owner hired",
    "$7",
)


def main():
    assert 1 <= len(TEXT) <= LIMIT, len(TEXT)
    assert TEXT.strip()
    assert all(part in TEXT for part in REQUIRED)
    assert TEXT.splitlines()[-1] == "7 - MONSOON-READY"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
