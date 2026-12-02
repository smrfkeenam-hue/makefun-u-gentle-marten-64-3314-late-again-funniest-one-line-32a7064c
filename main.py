"""Late Again: Funniest One-Line Excuse — writes the entry line."""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late — the barista spelled my name so wrong "
    "I waited politely for a stranger's coffee."
)


def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
