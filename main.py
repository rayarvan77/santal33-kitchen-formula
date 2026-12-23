#!/usr/bin/env python3
"""Kitchen perfumery: a sandalwood-led formula inspired by Santal 33.

The recipe is data first: every gram below is weighed into a 10.00 g
concentrate, and the printed card is generated from that same data so
the subtotals can never drift away from the ingredients.
"""
import os

# (material, grams in the 10 g concentrate). Traces that no kitchen
# scale can weigh neat arrive as 10% dilutions in DPG, noted as such.
TOP = [
    ("cardamom EO", 0.45),
    ("violet leaf abs. 10%/DPG", 0.35),
    ("bergamot FCF EO", 0.25),
    ("black pepper EO", 0.20),
]
HEART = [
    ("Virginia cedar EO", 0.85),
    ("alpha-ionone (violet)", 0.75),
    ("orris butter 10%/DPG (iris)", 0.70),
    ("cypriol EO (papyrus)", 0.40),
    ("ambrette CO2", 0.25),
]
BASE = [
    ("Australian sandalwood EO", 2.30),
    ("Iso E Super", 1.15),
    ("Atlas cedar EO", 0.65),
    ("Javanol", 0.50),
    ("ethylene brassylate musk", 0.50),
    ("Ambroxan", 0.30),
    ("Suederal LT (leather)", 0.30),
    ("birch tar rect. 10%/DPG", 0.10),
]


def section(name, items):
    """One note family as a single weighed line, with its subtotal."""
    total = sum(g for _, g in items)
    parts = ", ".join(f"{mat} {g:.2f}" for mat, g in items)
    return f"{name} {total:.2f}g: {parts}."


def build_card():
    concentrate = sum(g for group in (TOP, HEART, BASE) for _, g in group)
    assert abs(concentrate - 10.00) < 1e-9, concentrate
    lines = [
        "Santal 33-inspired parfum (not a clone), 10.00 g concentrate:",
        section("TOP", TOP),
        section("HEART", HEART),
        section("BASE", BASE),
        "Dilute 1.80 g + 8.20 g perfumer's alcohol (96% EtOH) = 10.00 g, 18%.",
        "Weigh base>heart>top on a 0.01 g scale into amber glass; warm "
        "30-35 C water bath till Ambroxan/musk dissolve. Rest 7 d "
        "dark, add alcohol, macerate 4-6 wk cool/dark, shake daily wk 1 "
        "then weekly; chill, paper-filter if hazy.",
        "Safety: patch-test 1 drop inside elbow, wait 24-48 h; stop if "
        "itch/redness. Avoid eyes/broken skin; flammable. Check SDS/IFRA "
        "limits first (birch tar, violet leaf, cardamom); personal use.",
    ]
    return "\n".join(lines) + "\n"


def main():
    card = build_card()
    assert 1 <= len(card) <= 1000, len(card)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(card)


if __name__ == "__main__":
    main()
