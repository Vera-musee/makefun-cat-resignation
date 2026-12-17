#!/usr/bin/env python3
"""cat-resignation — one-line entry."""
import os
from pathlib import Path
# Formal resignation, duties itemized like a job description.
LINE = 'I resign as your resident cat; the 6 a.m. wake-up service and lap-warming duties end Friday.'
assert 0 < len(LINE) <= 200 and "\n" not in LINE
assert LINE == LINE.strip()
out = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
