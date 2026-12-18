#!/usr/bin/env python3
"""Build schema/schema.json, schema/schema.md and schema/schema.html.

Usage (from anywhere):
    python schema/build_schema.py

The CSV files under data/ are the ground truth; every count, sample value,
distinct value, relationship integrity check and low-cardinality list is
recomputed from them on each run.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from schema._build.build import main  # noqa: E402


if __name__ == "__main__":
    main()
