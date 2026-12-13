"""Everything the paper reports about its benchmark economy, computed from one solution, beside the paper's numbers."""

import platform
from dataclasses import asdict

import numpy as np

from krusellsmith1998 import reference
from krusellsmith1998.complete_markets import simulate_complete_markets, solve_complete_markets
from krusellsmith1998.statistics import (
    aggregate_moments,
    den_haan_errors,
    law_of_motion,
    price_forecast_errors,
    wealth_distribution,
)


def replication(eq, forecast_every=1):
    """The replication's numbers for the Equilibrium eq, as a dictionary that json can write.

    For each statistic, "hark" is computed from eq's simulation and "paper" is Krusell and Smith's.
    """
    import HARK

    cal, sample = eq.calibration, eq.sample
    law = law_of_motion(eq.capital, eq.state, sample)
    paper_rule = {name: (row["a"], row["b"]) for name, row in reference.LAW_OF_MOTION.items()}

    # The distribution of capital in period t is the assets agents saved in t - 1.
    wealth = wealth_distribution(eq.assets, slice(sample.start - 1, sample.stop - 1))

    complete = solve_complete_markets(cal)
    capital_cm = simulate_complete_markets(eq.state, eq.capital[0], cal, complete)

    incomplete = aggregate_moments(eq.capital, eq.state, sample, cal)
    complete_moments = aggregate_moments(capital_cm, eq.state, sample, cal)
    precautionary = 100 * (incomplete["mean_k"] / complete_moments["mean_k"] - 1)

    k_range = eq.capital[sample]
    grid = np.linspace(k_range.min(), k_range.max(), 201)
    predicted = {
        name: float(100 * np.max(np.abs((law[name]["a"] + law[name]["b"] * np.log(grid)) - (a + b * np.log(grid)))))
        for name, (a, b) in paper_rule.items()
    }

    return {
        "description": "Krusell and Smith's (1998) benchmark economy solved with HARK's KrusellSmithType "
        "(econ-ark/KrusellSmith, package krusellsmith1998), beside the paper's numbers",
        "versions": {"econ-ark": HARK.__version__, "numpy": np.__version__, "python": platform.python_version()},
        "calibration": asdict(cal),
        "settings": asdict(eq.settings),
        "solution": {
            "loops": eq.loops,
            "seconds": round(eq.seconds, 1),
            "saving_rule_log_A_on_log_M": {name: {"intercept": a, "slope": b} for name, (a, b) in eq.saving_rule.items()},
        },
        "law_of_motion": {"hark": law, "paper": reference.LAW_OF_MOTION},
        "law_of_motion_predicted_k_difference_max_pct": predicted,
        "capital_range": [float(k_range.min()), float(k_range.max())],
        "good_share_pct": float(100 * eq.state[sample].mean()),
        "den_haan_errors": {
            "hark_rule": den_haan_errors(eq.capital, eq.state, sample, law),
            "paper_rule": den_haan_errors(eq.capital, eq.state, sample, paper_rule),
        },
        "price_forecast_errors": {
            "hark": price_forecast_errors(eq.capital, eq.state, sample, law, cal, every=forecast_every),
            "paper_max_pct": reference.FORECAST_MAX_ERROR_PCT,
        },
        "wealth": {
            "hark": wealth,
            "paper": {**reference.WEALTH["benchmark"], "bottom20_pct": reference.BOTTOM_20_PCT},
            "data": reference.WEALTH["data"],
        },
        "aggregates": {
            "hark": {"complete_markets": complete_moments, "incomplete_markets": incomplete},
            "paper": {k: reference.AGGREGATES[k] for k in ("complete_markets", "incomplete_markets")},
        },
        "precautionary_saving_pct": {"hark": float(precautionary), "paper": reference.PRECAUTIONARY_SAVING_PCT},
        "largest_holding": float(eq.assets[sample].max()),
        "asset_grid_max": float(eq.settings.asset_grid_max),
    }
