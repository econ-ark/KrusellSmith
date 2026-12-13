#!/bin/bash
# Build the pinned environment, .venv, from uv.lock (Python 3.12, econ-ark 0.17.2, and this
# repository's package krusellsmith1998, editable), and register its Jupyter kernel, krusellsmith.
#
# Safe to re-run: uv installs only what is missing, and downloads Python 3.12 if it is not installed.
# Set SETUP_USER_KERNEL=1 to also register the kernel for the current user, so that a Jupyter server
# outside the environment (Binder's, for example) can use it.

set -euo pipefail
cd "$(dirname "$0")"

echo "=== Syncing .venv from uv.lock ==="
uv sync --locked --python 3.12

.venv/bin/python -m ipykernel install --prefix .venv --name krusellsmith --display-name "Krusell-Smith (HARK)" > /dev/null
if [[ "${SETUP_USER_KERNEL:-0}" == "1" ]]; then
    .venv/bin/python -m ipykernel install --user --name krusellsmith --display-name "Krusell-Smith (HARK)"
fi

echo "=== Environment ready: .venv (kernel krusellsmith) ==="
