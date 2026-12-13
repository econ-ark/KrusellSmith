"""Tabulate the robustness records beside the default solution (baseline/numbers.json), as Markdown.

    python robustness/summary.py > robustness/summary.md
"""

import json
from pathlib import Path

here = Path(__file__).parent
records = {"default": json.loads((here.parent / "baseline" / "numbers.json").read_text())}
order = ["seed-1", "seed-2", "seed-3", "seed-4", "grid-32", "grid-64", "grid-256", "hark-defaults"]
for name in order:
    path = here / f"{name}.json"
    if path.exists():
        records[name] = json.loads(path.read_text())

ROWS = [
    ("bad: a", lambda r: r["law_of_motion"]["hark"]["bad"]["a"], "{:.4f}"),
    ("bad: b", lambda r: r["law_of_motion"]["hark"]["bad"]["b"], "{:.4f}"),
    ("good: a", lambda r: r["law_of_motion"]["hark"]["good"]["a"], "{:.4f}"),
    ("good: b", lambda r: r["law_of_motion"]["hark"]["good"]["b"], "{:.4f}"),
    ("k' vs paper's law, bad (max %)", lambda r: r["law_of_motion_predicted_k_difference_max_pct"]["bad"], "{:.3f}"),
    ("k' vs paper's law, good (max %)", lambda r: r["law_of_motion_predicted_k_difference_max_pct"]["good"], "{:.3f}"),
    ("R2, bad", lambda r: r["law_of_motion"]["hark"]["bad"]["R2"], "{:.7f}"),
    ("sigma, bad (%)", lambda r: r["law_of_motion"]["hark"]["bad"]["sigma_pct"], "{:.4f}"),
    ("Den Haan, mean (%)", lambda r: r["den_haan_errors"]["hark_rule"]["mean_pct"], "{:.3f}"),
    ("Den Haan, max (%)", lambda r: r["den_haan_errors"]["hark_rule"]["max_pct"], "{:.3f}"),
    ("forecast r, max (%)", lambda r: r["price_forecast_errors"]["hark"]["max_pct_any_horizon"]["r"], "{:.3f}"),
    ("forecast w, max (%)", lambda r: r["price_forecast_errors"]["hark"]["max_pct_any_horizon"]["w"], "{:.3f}"),
    ("top 1%", lambda r: r["wealth"]["hark"]["top_pct"]["1"], "{:.2f}"),
    ("top 5%", lambda r: r["wealth"]["hark"]["top_pct"]["5"], "{:.2f}"),
    ("top 10%", lambda r: r["wealth"]["hark"]["top_pct"]["10"], "{:.2f}"),
    ("top 20%", lambda r: r["wealth"]["hark"]["top_pct"]["20"], "{:.2f}"),
    ("top 30%", lambda r: r["wealth"]["hark"]["top_pct"]["30"], "{:.2f}"),
    ("bottom 20%", lambda r: r["wealth"]["hark"]["bottom20_pct"], "{:.2f}"),
    ("Gini", lambda r: r["wealth"]["hark"]["gini"], "{:.4f}"),
    ("good quarters in the sample (%)", lambda r: r["good_share_pct"], "{:.1f}"),
    ("mean k, incomplete", lambda r: r["aggregates"]["hark"]["incomplete_markets"]["mean_k"], "{:.3f}"),
    ("mean k, complete", lambda r: r["aggregates"]["hark"]["complete_markets"]["mean_k"], "{:.3f}"),
    ("precautionary saving (%)", lambda r: r["precautionary_saving_pct"]["hark"], "{:.2f}"),
    ("corr(c,y), incomplete", lambda r: r["aggregates"]["hark"]["incomplete_markets"]["corr_c_y"], "{:.3f}"),
    ("sd(i), incomplete", lambda r: r["aggregates"]["hark"]["incomplete_markets"]["sd_i"], "{:.4f}"),
    ("corr(y,y-4), incomplete", lambda r: r["aggregates"]["hark"]["incomplete_markets"]["corr_y_y4"], "{:.3f}"),
    ("largest holding", lambda r: r["largest_holding"], "{:.1f}"),
    ("loops", lambda r: r["solution"]["loops"], "{}"),
    ("seconds", lambda r: r["solution"]["seconds"], "{:.0f}"),
]

names = list(records)
print("| statistic | " + " | ".join(names) + " |")
print("|---|" + "---|" * len(names))
for label, get, fmt in ROWS:
    print(f"| {label} | " + " | ".join(fmt.format(get(records[n])) for n in names) + " |")
