#!/bin/bash
# Krusell and Smith (1998) - quick check (a minute or two once the environment exists).
#
# Builds the pinned environment, runs the tests, solves a small version of the economy (the "quick"
# settings: 2,000 agents, 3,000 quarters, HARK's default grid), and checks every number against the
# committed baseline/quick-numbers.json. reproduce.sh runs everything.

set -euo pipefail
cd "$(dirname "$0")"

./setup_env.sh

echo ""
echo "=== Tests ==="
.venv/bin/python -m pytest -q tests

regenerated=$(mktemp -d)
trap 'rm -rf "$regenerated"' EXIT

echo ""
echo "=== Solving the economy at the quick settings ==="
.venv/bin/python - "$regenerated" <<'PYTHON'
import json, sys
from krusellsmith1998 import LEVELS, replication, solve

eq = solve(settings=LEVELS["quick"])
numbers = replication(eq)
law = numbers["law_of_motion"]["hark"]
print(f"Solved in {eq.seconds:.0f} s ({eq.loops} loops): "
      f"good log k' = {law['good']['a']:.4f} + {law['good']['b']:.4f} log k, "
      f"bad log k' = {law['bad']['a']:.4f} + {law['bad']['b']:.4f} log k (paper: 0.095 + 0.962, 0.085 + 0.965)")
json.dump(numbers, open(f"{sys.argv[1]}/numbers.json", "w"), indent=2, default=float)
PYTHON

echo "=== Comparing with baseline/quick-numbers.json ==="
.venv/bin/python .github/check_baseline.py baseline/quick-numbers.json "$regenerated/numbers.json"

echo ""
echo "=== Quick check passed at $(date). Run reproduce.sh for everything. ==="
