#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Pancakes — write the recipe line.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Standard library only.
"""
import os
import sys
from pathlib import Path

LINE = (
    "Whisk 1 cup flour, 2 tsp baking powder, 1 Tbsp sugar, ½ tsp salt; "
    "stir in ¾ cup milk + 1 Tbsp lemon, 1 egg, 2 Tbsp butter "
    "(lumpy = fluffy!), rest 10 min, fry medium-low till bubbles pop, flip once."
)
MAX_CHARS = 200


def main():
    if (not 1 <= len(LINE) <= MAX_CHARS or "\n" in LINE
            or LINE.strip() != LINE):
        print(f"error: line must be 1-{MAX_CHARS} chars on one line",
              file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    destination.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {destination} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
