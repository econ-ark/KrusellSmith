"""Figures of a solved economy. Each draws on a matplotlib Axes and does nothing else."""

import numpy as np

from krusellsmith1998 import reference
from krusellsmith1998.model import aggregate_resources
from krusellsmith1998.statistics import STATES, lorenz_curve

STATE_COLORS = {"bad": "tab:red", "good": "tab:blue"}


def plot_law_of_motion(eq, law, ax):
    """The paper's figure 1: next period's capital against this period's, in each aggregate state, with
    the fitted law of motion and the 45-degree line."""
    t = np.arange(len(eq.capital))[eq.sample]
    t = t[t + 1 < len(eq.capital)]
    k, k1, s = eq.capital[t], eq.capital[t + 1], eq.state[t]
    grid = np.linspace(k.min(), k.max(), 50)
    for j, name in enumerate(STATES):
        these = s == j
        ax.plot(k[these], k1[these], ".", ms=1.5, color=STATE_COLORS[name], alpha=0.4, rasterized=True)
        a, b = law[name]["a"], law[name]["b"]
        ax.plot(grid, np.exp(a + b * np.log(grid)), color=STATE_COLORS[name], lw=1, label=f"{name} times")
    ax.plot(grid, grid, color="0.5", lw=0.8, ls="--", label="45-degree line")
    ax.set_xlabel("capital this quarter, $k$")
    ax.set_ylabel("capital next quarter, $k'$")
    ax.legend(frameon=False)


def plot_saving_rules(eq, ax, aggregate_capital=11.7, state=1, k_max=60.0):
    """The paper's figure 2: an agent's capital next quarter as a function of capital this quarter, employed
    and unemployed, at aggregate capital aggregate_capital in state state (the paper's: 11.7, good)."""
    cal = eq.calibration
    z = (cal.productivity_bad, cal.productivity_good)[state]
    u = (cal.unemployment_rate_bad, cal.unemployment_rate_good)[state]
    L = (1.0 - u) * cal.labor_endowment
    R = 1.0 + z * cal.capital_share * (aggregate_capital / L) ** (cal.capital_share - 1.0) - cal.depreciation_rate
    W = z * (1.0 - cal.capital_share) * (aggregate_capital / L) ** cal.capital_share
    k = np.linspace(0.0, k_max, 200)
    for employed, label, color in ((True, "employed", "tab:green"), (False, "unemployed", "tab:orange")):
        m = R * k + W * cal.labor_endowment * employed
        ax.plot(k, m - eq.consumption(m, aggregate_capital, state, employed), color=color, label=label)
    ax.plot(k, k, color="0.5", lw=0.8, ls="--", label="45-degree line")
    ax.set_xlabel("own capital this quarter")
    ax.set_ylabel("own capital next quarter")
    ax.legend(frameon=False)


def plot_consumption_functions(eq, ax, aggregate_capital=None, m_max=30.0):
    """Consumption against market resources in each of the four states (bad or good, unemployed or
    employed), at aggregate capital aggregate_capital (by default, its mean in the sample)."""
    K = float(np.mean(eq.capital[eq.sample])) if aggregate_capital is None else aggregate_capital
    m = np.linspace(0.0, m_max, 200)
    for state, name in enumerate(STATES):
        for employed, style in ((False, "--"), (True, "-")):
            label = f"{name}, {'employed' if employed else 'unemployed'}"
            ax.plot(m, eq.consumption(m, K, state, employed), style, color=STATE_COLORS[name], label=label)
    ax.set_xlabel("market resources $m$")
    ax.set_ylabel("consumption $c$")
    ax.set_title(f"aggregate capital {K:.2f}", fontsize="medium")
    ax.legend(frameon=False)


def table1_lorenz_points(row):
    """The Lorenz curve's points implied by a row of the paper's Table 1: the top p percent holding s
    percent means the poorest 1 - p/100 hold 1 - s/100."""
    top = row["top_pct"]
    p = [1.0 - q / 100 for q in sorted(top, reverse=True)]
    return np.array(p), np.array([1.0 - top[q] / 100 for q in sorted(top, reverse=True)])


def plot_wealth_lorenz(eq, ax):
    """The Lorenz curve of capital in the simulation, averaged over the sample's quarters, against the
    points of the paper's Table 1 for its benchmark model and for the data."""
    periods = slice(eq.sample.start - 1, eq.sample.stop - 1)
    p, share = lorenz_curve(eq.assets, periods)
    ax.plot(p, share, color="k", label="HARK, benchmark")
    for row, marker, label in (("benchmark", "s", "Krusell and Smith, benchmark"), ("data", "+", "data (their Table 1)")):
        x, y = table1_lorenz_points(reference.WEALTH[row])
        ax.plot(x, y, marker, ls="none", ms=6, mfc="none", color="k", label=label)
    ax.plot([0, 1], [0, 1], color="0.5", lw=0.8, ls="--")
    ax.set_xlabel("fraction of agents, poorest first")
    ax.set_ylabel("fraction of wealth held")
    ax.legend(frameon=False)
