"""Solve the benchmark economy at the default settings with one change, and record the replication's numbers.

    python robustness/record.py NAME [setting=value ...]

writes robustness/NAME.json. The settings are krusellsmith1998.Settings's fields; for example

    python robustness/record.py seed-3 seed=3 shock_seed=3
    python robustness/record.py grid-256 asset_grid_points=256

robustness/summary.py tabulates the records. reproduce.sh does not run this: each record takes several
minutes, and they are committed.
"""

import json
import sys
from dataclasses import fields, replace
from pathlib import Path

from krusellsmith1998 import Settings, replication, solve

name, assignments = sys.argv[1], sys.argv[2:]
types = {f.name: f.type for f in fields(Settings)}
changes = {}
for assignment in assignments:
    key, value = assignment.split("=")
    changes[key] = {"int": int, "float": float}[types[key] if isinstance(types[key], str) else types[key].__name__](value)

eq = solve(settings=replace(Settings(), **changes))
numbers = replication(eq)
numbers["record"] = {"name": name, "changes": changes}
out = Path(__file__).parent / f"{name}.json"
out.write_text(json.dumps(numbers, indent=2, default=float) + "\n")
print(f"{name}: {eq.loops} loops, {eq.seconds:.0f} s; wrote {out}")
