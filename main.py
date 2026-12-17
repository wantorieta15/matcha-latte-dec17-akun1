#!/usr/bin/env python3
"""Entry generator for the make.fun bounty "The Perfect Iced Matcha Latte in Grams".

The recipe is a layered iced matcha latte written entirely in grams,
built around four deliberate choices that keep it cafe-bold at home:

1. Bold 1:10 ratio -- 5g of ceremonial matcha whisked into only 50g of
   70°C water makes a thick, glossy concentrate rather than a thin tea.
   That 1:10 matcha-to-water ratio is what lets the green layer stand
   up to 200g of cold milk and 100g of melting ice without tasting
   milky, washed-out, or pale by the last sip.
2. Syrup dissolved in cold milk -- the 12g of sugar syrup is stirred
   straight into the cold milk (never granulated sugar, which would
   sink and stay gritty in a cold drink), so sweetness is evenly
   distributed through the white layer before the matcha ever lands.
3. Layered over a spoon -- the whisked matcha is poured slowly over
   the back of a spoon held just above the milk, breaking the fall of
   the stream so it floats as a clean green-over-white layer instead
   of plunging in and turning the whole glass a uniform pale green.
4. Anti-clump tip -- sifting the matcha first, then whisking in a fast
   zigzag for 30 seconds, hydrates every particle before it can ball
   up; the dense 1:10 paste plus the sift is what guarantees a smooth,
   clump-free foam with no bitter green specks.

Running this script validates the entry length (1-500 characters) and
writes it to ``entry.txt`` inside the directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable (default ``/output``),
then reads the file back to verify it matches exactly.
"""

import os
import sys

ENTRY = (
    "5g ceremonial matcha, 50g water at 70°C, 200g cold milk, 12g sugar "
    "syrup, 100g ice. Sift matcha, whisk with water in a zigzag for 30 "
    "seconds until glossy foam forms. Fill a glass with ice and milk, "
    "stir in syrup, then pour matcha slowly over a spoon to layer. Tip: "
    "whisk at 1:10 matcha-to-water for a bold paste that never tastes "
    "milky or clumps."
)

MIN_LENGTH = 1
MAX_LENGTH = 500


def validate(entry):
    """Raise ValueError unless the entry length is within the limits."""
    length = len(entry)
    if length < MIN_LENGTH or length > MAX_LENGTH:
        raise ValueError(
            f"entry length {length} is outside the allowed "
            f"{MIN_LENGTH}-{MAX_LENGTH} character range"
        )
    return length


def output_path():
    """Return the entry.txt path inside MAKEFUN_OUTPUT_DIR (or /output)."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def write_entry(entry):
    """Write the entry directly to entry.txt and verify it by reading back."""
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != entry:
        raise IOError(f"read-back mismatch: {path} does not match the entry")
    return path


def main():
    try:
        length = validate(ENTRY)
        path = write_entry(ENTRY)
    except (ValueError, IOError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(f"wrote {length} characters to {path} (read-back verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
