#!/usr/bin/env python3
"""Write the iced matcha latte recipe to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
import sys
from pathlib import Path

RECIPE = (
    "Iced Matcha Latte (350 ml glass)\n"
    "4g ceremonial matcha, 50g water, 10g honey, 180g cold whole milk, 100g ice.\n"
    "1. Sift matcha into a bowl; add honey and 50g water at 75°C.\n"
    "2. Whisk in a fast W motion for 20 seconds until smooth and lightly foamy, no clumps.\n"
    "3. Fill glass with ice, pour in milk, then slowly pour matcha over a spoon's back so it layers on top.\n"
    "4. Stir before drinking.\n"
    "Tip: 75°C water, not boiling, keeps matcha sweet, not bitter; hotter water scorches it.\n"
)


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main() -> int:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = RECIPE.encode("utf-8")
    target.write_bytes(payload)
    target.chmod(0o644)
    written = target.read_bytes()
    if written != payload:
        print(
            f"error: {target} holds {len(written)} bytes, expected {len(payload)}",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {target} ({len(payload)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
