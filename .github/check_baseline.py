"""Compare a regenerated numbers.json with a committed one.

    python .github/check_baseline.py <committed numbers.json> <regenerated numbers.json>

Fails if a number differs by more than 1e-3 relative (and 1e-9 absolute, for numbers that are zero up to
round-off), or if any other value differs. Timings and software versions are not compared. The tolerance
allows for floating-point differences across platforms, which the economy's equilibrium search can
amplify; on one machine the numbers repeat exactly.
"""

import json
import math
import sys

IGNORED = {"seconds", "replication_seconds", "versions"}


def compare(a, b, path=""):
    if isinstance(a, dict) and isinstance(b, dict):
        for key in sorted((a.keys() | b.keys()) - IGNORED):
            yield from compare(a.get(key), b.get(key), f"{path}.{key}")
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)):
            yield from compare(x, y, f"{path}[{i}]")
    elif isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        if not math.isclose(a, b, rel_tol=1e-3, abs_tol=1e-9):
            yield f"{path}: committed {a}, regenerated {b}"
    elif a != b:
        yield f"{path}: committed {a!r}, regenerated {b!r}"


if __name__ == "__main__":
    committed, regenerated = (json.load(open(p)) for p in sys.argv[1:3])
    problems = list(compare(committed, regenerated))
    print("\n".join(problems) or "numbers match the committed baseline")
    sys.exit(1 if problems else 0)
