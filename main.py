#!/usr/bin/env python3
"""Cat resignation letter, duties itemized."""
import os
from pathlib import Path

# Formal notice: wake-up service and lap-warming end Friday.
LINE = "I resign as your resident cat; the 6 a.m. wake-up service and lap-warming duties end Friday."
LIMIT = 200


def main() -> None:
    assert 0 < len(LINE) <= LIMIT
    assert "\n" not in LINE and LINE == LINE.strip()
    assert LINE.endswith(".")
    target = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
