# Santal 33-Inspired Kitchen Parfum

![make.fun](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2.svg)
![rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/rayarvan77/santal33-kitchen-formula/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/rayarvan77/santal33-kitchen-formula/reward.svg)

An entry for the [make.fun](https://make.fun) bounty
[Kitchen Perfumery: The Inspired-by Santal 33 Formula](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2).

## What it prints

`main.py` (Python 3.13, standard library only) writes one recipe card to
`/output/entry.txt`: a 10.00 g fragrance concentrate in grams across top,
heart and base notes, an 18% dilution in perfumer's alcohol, mixing and
maceration steps, and a patch-test safety note. The card is 993 characters,
inside the kit's 1-1000 character gate.

## Why it is built this way

- The formula is data, not prose: each material and gram weight sits in a
  list, subtotals are summed from that list, and an assertion pins the
  concentrate to exactly 10.00 g, so the printed numbers always add up.
- Sandalwood leads (Australian sandalwood oil plus Javanol), cedar and
  cypriol give the dry papyrus-wood spine, orris and alpha-ionone soften
  it with iris-violet powder, and cardamom, violet leaf and a trace of
  rectified birch tar supply the green-spicy, faintly smoky leather edge.
- Traces a kitchen scale cannot weigh neat (violet leaf, orris, birch
  tar) are specified as 10% dilutions in DPG, which is how a home
  perfumer would actually buy and dose them.
- It is an inspired-by sketch for personal blending, not a clone, and it
  says so on the card, together with SDS/IFRA and patch-test cautions.

Run it with `python3 -P -s main.py`; the output is deterministic.
