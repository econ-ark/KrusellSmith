#!/bin/bash
# Krusell and Smith (1998) - full reproduction of the benchmark economy.
#
# Builds the pinned environment (setup_env.sh), runs the tests, then executes the notebook.
# The executed copy is written to results/; the notebook writes its numbers and figures to baseline/.
# About ten minutes on a recent laptop.
#
# Requires uv (https://docs.astral.sh/uv/); binder/environment.yml installs it.

set -euo pipefail
cd "$(dirname "$0")"

echo "=== Krusell and Smith (1998) reproduction, started $(date) ==="

./setup_env.sh

echo ""
echo "=== Tests ==="
.venv/bin/python -m pytest -q tests

mkdir -p results
echo ""
echo "=== Executing Code/Python/KrusellSmith.ipynb ==="
(cd Code/Python && ../../.venv/bin/jupyter nbconvert --to notebook --execute \
    --ExecutePreprocessor.kernel_name=krusellsmith \
    --ExecutePreprocessor.timeout=-1 \
    --output-dir ../../results KrusellSmith.ipynb)
echo "Executed copy written to results/KrusellSmith.ipynb; numbers and figures in baseline/"

echo ""
echo "=== Reproduction completed successfully at $(date) ==="
