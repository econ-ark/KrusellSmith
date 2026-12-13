"""Krusell and Smith (1998), "Income and Wealth Heterogeneity in the Macroeconomy": the benchmark economy,
solved with HARK.

    from krusellsmith1998 import solve, replication
    eq = solve()                # the benchmark economy, a few minutes
    numbers = replication(eq)   # what the paper reports, computed from the simulation, beside the paper's

The computation of the REMARK econ-ark/KrusellSmith. It reproduces the paper's benchmark economy, not its
stochastic-beta economy.

Each name is imported from its module when it is first used, so that the modules that need no HARK
(reference, statistics) can be imported where HARK is not installed.
"""

import importlib

_EXPORTS = {
    "Calibration": "model",
    "Equilibrium": "model",
    "LEVELS": "model",
    "Settings": "model",
    "solve": "model",
    "aggregate_resources": "model",
    "replication": "replication",
    "solve_complete_markets": "complete_markets",
    "simulate_complete_markets": "complete_markets",
    "aggregate_moments": "statistics",
    "den_haan_errors": "statistics",
    "law_of_motion": "statistics",
    "lorenz_curve": "statistics",
    "price_forecast_errors": "statistics",
    "wealth_distribution": "statistics",
    "plot_consumption_functions": "figures",
    "plot_law_of_motion": "figures",
    "plot_saving_rules": "figures",
    "plot_wealth_lorenz": "figures",
}

__all__ = sorted(_EXPORTS)


def __getattr__(name):
    if name in _EXPORTS:
        value = getattr(importlib.import_module(f"krusellsmith1998.{_EXPORTS[name]}"), name)
        globals()[name] = value
        return value
    raise AttributeError(f"module 'krusellsmith1998' has no attribute {name!r}")


def __dir__():
    return sorted(set(globals()) | set(__all__))
