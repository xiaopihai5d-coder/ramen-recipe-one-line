"""One-Line Recipe for the Perfect Bowl of Ramen — make.fun entry."""

import os
from pathlib import Path

LINE = (
    "Simmer 1L chicken stock with ginger, garlic and shiitake 20 min, "
    "whisk in 2 tbsp miso, 1 tbsp soy and chili oil, boil fresh ramen "
    "2 min, top with egg, scallion and nori, finish with toasted sesame."
)


def write_entry() -> None:
    """Write the judged line to entry.txt in the output directory."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


def main() -> None:
    write_entry()
    print("🍜 " + LINE + " 🥢")


if __name__ == "__main__":
    main()
