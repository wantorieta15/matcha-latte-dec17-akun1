# The Perfect Iced Matcha Latte in Grams

Entry for the make.fun bounty **"The Perfect Iced Matcha Latte in Grams"** —
a layered iced matcha latte written entirely in grams, no spoons or cups.

## The recipe concept

- **5g ceremonial matcha + 50g water at 70°C** — a 1:10 ratio whisked into a
  bold, glossy concentrate. Sifting first and whisking in a zigzag for
  30 seconds prevents clumps and builds a fine foam.
- **200g cold milk + 12g sugar syrup + 100g ice** — the cold, lightly sweet
  base that fills the glass.
- **Layering** — pouring the matcha slowly over the back of a spoon floats
  it on top of the milk, giving the signature green-over-white layers
  instead of a uniform pale green drink.
- **The tip** — keeping the whisking ratio at 1:10 matcha-to-water means the
  paste stays intense enough to taste like matcha, never milky or watery,
  even after it meets 200g of milk.

## How to run

```bash
python3 main.py
```

This validates the entry (1–500 characters) and writes it to
`/output/entry.txt`, then reads the file back to verify it matches exactly.

To write somewhere else, set `MAKEFUN_OUTPUT_DIR`:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/matcha-out python3 main.py
```

The entry is written to `$MAKEFUN_OUTPUT_DIR/entry.txt` with no trailing
newline. Python 3 standard library only — no dependencies.
