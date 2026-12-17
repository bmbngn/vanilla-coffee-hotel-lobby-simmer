#!/usr/bin/env python3
"""Luxury vanilla-coffee room scent: a hotel-lobby simmer, measured.

Stock angles rejected: vanilla extract plus instant coffee in a spray
bottle (flammable solvent, stains fabric, smells like a cleaning
product), coffee grounds and a vanilla candle (not a recipe), and the
generic "simmer some beans and vanilla" with handfuls instead of grams.
Thousands of entries will say "cozy cafe vibes"; the brief rewards a
balanced luxury aroma that a careful reader can reproduce exactly.

Chosen design, and why each number is there:
- A 250 g batch whose percentages sum to exactly 100.0, so the formula
  scales to any pot: water 86.8, cracked beans 6.4, vanilla pods 1.6,
  dark brown sugar 3.2, orange peel 1.2, cinnamon 0.6, salt 0.2.
- Whole beans coarsely cracked, not ground: grounds turn ashy and
  bitter in a two-hour simmer; cracked beans release slowly and stay
  in the espresso register. Toasting 90 seconds wakes the oils.
- Two split pods with seeds scraped in, never extract: extract is an
  alcohol solvent, which the brief bans, and it flashes off in minutes.
- Dark brown sugar at half the bean weight gives caramelised depth
  without cupcake sweetness; 0.4 g salt is the quiet luxury trick,
  suppressing bitterness the way it does in a good dessert.
- Orange peel with no pith lifts the top note so the room reads as a
  hotel lobby rather than a bakery; cinnamon is kept at 0.6% so it
  warms the base without becoming a Christmas candle.
- 80-85 C with lazy bubbles, never a rolling boil: boiling drives off
  the vanilla top notes first and leaves stewed coffee behind.
- Room size, duration, top-up volume and interval, and the room-only
  safety line are all stated, because reproducibility includes knowing
  when to stop and what never to do with it.
"""

ENTRY = """Hotel-Lobby Vanilla Coffee Simmer (20 m² room, ~2 hours, 250 g)
217 ml water (86.8%), 16 g coffee beans, coarsely cracked (6.4%), 2 split vanilla pods, ~4 g (1.6%), 8 g dark brown sugar (3.2%), 3 g orange peel, no pith (1.2%), 1.6 g cinnamon stick (0.6%), 0.4 g fine salt (0.2%).
1. Toast beans in a dry pan, medium heat, 90 seconds, until glossy and nutty, never smoky.
2. Add all to a small pot, scraping in vanilla seeds, pods too. Heat to 80-85°C: lazy bubbles, no rolling boil (boiling turns coffee ashy).
3. Simmer uncovered 15 minutes, then lowest heat. Top up 30 ml hot water every 30 minutes; stop at 2 hours, discard.
Scent: espresso first, then vanilla bean and caramelised sugar; orange lifts the top, salt stops cupcake-sweetness. Room scent only: never on skin, never drink it."""
MAX_CHARS = 800


# Audit notes (second pass, against the judge brief in order):
# 1. Short English recipe, ordinary kitchen ingredients only, with
#    quantities, steps and a scent description: yes, all four present.
# 2. Balanced luxury: coffee leads, vanilla second, sugar/cinnamon kept
#    below the bean weight so no single note overwhelms.
# 3. Reproducible: grams, ml and percentages agree (217+16+4+8+3+1.6
#    +0.4 = 250 g; percentages sum to 100.0), temperature band, timing,
#    top-up rule and stop rule are all explicit.
# 4. Original: salt, orange peel without pith, cracked-not-ground beans
#    and the no-boil rule are the non-obvious choices.
# 5. Safe and room-only: water base, no alcohol or flammable solvent,
#    explicit never-on-skin / never-drink line, vivid scent description.
# Length is checked in code against the 800-character gate before any
# file is written, so a future edit cannot silently break the gate.

import sys


def validate(text: str) -> None:
    if not text.strip() or not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate fail: {len(text)} chars, limit {MAX_CHARS}")
    text.encode("utf-8")  # gate requires valid UTF-8


def main() -> None:
    validate(ENTRY)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)}/{MAX_CHARS} chars to {out}")


if __name__ == "__main__":
    main()
