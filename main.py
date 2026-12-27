"""Sizzle in the Bowl — one-line ramen recipe entry.

Writes the exact 199-character line to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(the file the judge reads). When the environment variable is unset or
empty, falls back to ``output/entry.txt`` relative to the working
directory. Standard library only.
"""

import os
from pathlib import Path

LINE = (
    "Sizzle garlic, ginger and scallions in 1 tbsp smoking oil in the bowl; "
    "add 2 tbsp soy, 500ml hot chicken broth, 120g noodles boiled 90 seconds, "
    "shredded chicken, a jammy 6.5-minute egg and chili oil."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
