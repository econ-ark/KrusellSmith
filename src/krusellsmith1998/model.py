"""Krusell and Smith's (1998) benchmark economy, solved with HARK's KrusellSmithType.

What the economy is (Calibration) is kept apart from how it is solved (Settings):

    from krusellsmith1998 import Calibration, Settings, solve
    eq = solve()                          # the benchmark at the default settings, a few minutes
    eq = solve(settings=LEVELS["hark"])   # with HARK's own default grids and 10,000 agents

solve returns an Equilibrium: the simulated history of aggregate capital and of every agent's
assets, from which statistics.py computes what Krusell and Smith report.

HARK's equilibrium object is not Krusell and Smith's. HARK's agents believe that aggregate
end-of-period assets A are log-linear in aggregate market resources M in each aggregate state;
Krusell and Smith's believe that next period's capital k' is log-linear in this period's capital k.
The two say the same thing about the economy, since k' = A and M is a known function of k and the
state, and the law of motion Krusell and Smith report is computed here from the simulated history,
as they computed theirs.
"""

import time
from dataclasses import asdict, dataclass

import numpy as np

from HARK.ConsumptionSaving.ConsAggShockModel import KrusellSmithEconomy, KrusellSmithType
from HARK.distributions import MarkovProcess


@dataclass(frozen=True)
class Calibration:
    """The economy. The defaults are Krusell and Smith's benchmark (pp. 876-877).

    labor_endowment is l-tilde, the labor an employed agent supplies. The paper does not print it;
    0.3271 is the value in Smith's code, and HARK's default. With it, aggregate capital is near 11.6,
    the scale of the paper's Table 2.
    The unemployment process is pinned down by the unemployment rates, the mean durations of the
    aggregate states and of unemployment spells, and the two restrictions on the persistence of
    unemployment across a change of state (relative_persistence_*; see HARK's
    KrusellSmithEconomy.make_MrkvArray).
    """

    discount_factor: float = 0.99
    relative_risk_aversion: float = 1.0
    capital_share: float = 0.36
    depreciation_rate: float = 0.025
    labor_endowment: float = 0.3271
    productivity_bad: float = 0.99
    productivity_good: float = 1.01
    unemployment_rate_bad: float = 0.10
    unemployment_rate_good: float = 0.04
    mean_duration_bad: float = 8.0  # quarters
    mean_duration_good: float = 8.0
    mean_spell_bad: float = 2.5  # quarters of unemployment
    mean_spell_good: float = 1.5
    relative_persistence_good_to_bad: float = 1.25  # pi_gb00 / pi_gb = 1.25 pi_bb00 / pi_bb
    relative_persistence_bad_to_good: float = 0.75  # pi_bg00 / pi_bg = 0.75 pi_gg00 / pi_gg

    def hark_economy_parameters(self):
        """The calibration in the names HARK's KrusellSmithEconomy uses."""
        return {
            "DiscFac": self.discount_factor,
            "CRRA": self.relative_risk_aversion,
            "CapShare": self.capital_share,
            "DeprRte": self.depreciation_rate,
            "LbrInd": self.labor_endowment,
            "ProdB": self.productivity_bad,
            "ProdG": self.productivity_good,
            "UrateB": self.unemployment_rate_bad,
            "UrateG": self.unemployment_rate_good,
            "DurMeanB": self.mean_duration_bad,
            "DurMeanG": self.mean_duration_good,
            "SpellMeanB": self.mean_spell_bad,
            "SpellMeanG": self.mean_spell_good,
            "RelProbGB": self.relative_persistence_good_to_bad,
            "RelProbBG": self.relative_persistence_bad_to_good,
        }


@dataclass(frozen=True)
class Settings:
    """How the economy is solved and simulated. The defaults are the paper's simulation (5,000 agents,
    11,000 periods, the first 1,000 discarded; p. 877) with a grid fine enough for the wealth
    distribution.

    asset_grid_points, asset_grid_max: HARK's grid of end-of-period assets (aCount, aMax). HARK's
        default, 32 points up to 50, is fine for the law of motion but too coarse for the wealth
        distribution: the Gini coefficient rises from 0.216 to 0.238 as the grid goes from 32 points
        to 128, and by 0.002 more at 256 (README, "How robust the numbers are").
    aggregate_grid_points: HARK's grid of aggregate market resources (MaggCount).
    damping: the weight on the old saving rule when HARK updates beliefs (DampingFac). HARK's default,
        0.1, makes the rule cycle once beliefs are updated correctly; 0.7 converges.
    tolerance, max_loops: when HARK stops updating beliefs.
    seed: the seed of agents' idiosyncratic draws (employment).
    shock_seed: the seed of the history of aggregate states. HARK always draws it with seed 0; another
        seed draws another history from the same Markov chain.
    """

    agents: int = 5000
    periods: int = 11000
    periods_discarded: int = 1000
    asset_grid_points: int = 128
    asset_grid_max: float = 100.0
    aggregate_grid_points: int = 25
    damping: float = 0.7
    tolerance: float = 1e-4
    max_loops: int = 100
    seed: int = 0
    shock_seed: int = 0


# Settings by name: "default" is the paper's simulation on a fine grid; "hark" is HARK's own defaults
# for the grids and the number of agents (with damping that converges); "quick" is for tests.
LEVELS = {
    "default": Settings(),
    "hark": Settings(agents=10000, asset_grid_points=32, asset_grid_max=50.0),
    "quick": Settings(agents=2000, periods=3000, periods_discarded=500, asset_grid_points=32, asset_grid_max=50.0),
}


class _Households(KrusellSmithType):
    """HARK's KrusellSmithType, with its expectations rebuilt from the current beliefs before each solve.

    HARK's solver does not read the beliefs AFunc directly: it reads arrays of next period's prices and
    resources that a constructor builds from AFunc. In econ-ark 0.16.0 to 0.17.2, and on HARK's main
    branch until econ-ark/HARK#1929, KrusellSmithType.pre_solve does not rebuild them, so every loop
    of the economy's solve uses the arrays built from the first guess, and the equilibrium is wrong
    (econ-ark/HARK#1928). Rebuilding them here is harmless where HARK already does.
    """

    def pre_solve(self):
        self.construct("transition_arrays", "ProbArray", "mNextArray", "MnextArray", "RnextArray")
        super().pre_solve()


@dataclass
class Equilibrium:
    """A solved and simulated economy.

    capital[t]: aggregate capital in period t, the mean of the assets agents carried into it.
    state[t]: the aggregate state in period t, 0 bad and 1 good.
    assets[t, i]: agent i's end-of-period assets in period t, so that assets[t - 1] is the
        distribution of capital in period t (capital[t] = assets[t - 1].mean() for t >= 1).
    saving_rule: HARK's converged beliefs, log A = intercept + slope log M, by state (bad, good).
    """

    calibration: Calibration
    settings: Settings
    economy: object
    households: object
    capital: np.ndarray
    state: np.ndarray
    assets: np.ndarray
    saving_rule: dict
    loops: int
    seconds: float

    @property
    def sample(self):
        """The periods used for statistics: all but the first periods_discarded."""
        return slice(self.settings.periods_discarded, self.settings.periods)

    def consumption(self, m, aggregate_capital, state, employed):
        """Consumption of an agent with market resources m when aggregate capital is aggregate_capital,
        in state 0 (bad) or 1 (good), employed or not."""
        cal = self.calibration
        z = (cal.productivity_bad, cal.productivity_good)[state]
        u = (cal.unemployment_rate_bad, cal.unemployment_rate_good)[state]
        M = aggregate_resources(aggregate_capital, z, u, cal)
        m = np.asarray(m, dtype=float)
        return self.households.solution[0].cFunc[2 * state + int(employed)](m, M * np.ones_like(m))


def aggregate_resources(K, productivity, unemployment_rate, calibration):
    """Aggregate market resources M = R K + W L for capital K, as HARK's KrusellSmithEconomy computes them."""
    cal = calibration
    L = (1.0 - unemployment_rate) * cal.labor_endowment
    k = K / L
    R = 1.0 + productivity * cal.capital_share * k ** (cal.capital_share - 1.0) - cal.depreciation_rate
    W = productivity * (1.0 - cal.capital_share) * k**cal.capital_share
    return R * K + W * L


def solve(calibration=None, settings=None, verbose=False):
    """Solve and simulate Krusell and Smith's economy with HARK; returns an Equilibrium."""
    cal = calibration or Calibration()
    s = settings or Settings()
    households = _Households(
        seed=s.seed,
        AgentCount=s.agents,
        DiscFac=cal.discount_factor,
        CRRA=cal.relative_risk_aversion,
        aCount=s.asset_grid_points,
        aMax=s.asset_grid_max,
        MaggCount=s.aggregate_grid_points,
        track_vars=["aNow"],
    )
    economy = KrusellSmithEconomy(
        agents=[households],
        act_T=s.periods,
        T_discard=s.periods_discarded,
        DampingFac=s.damping,
        tolerance=s.tolerance,
        max_loops=s.max_loops,
        verbose=verbose,
        **cal.hark_economy_parameters(),
    )
    _draw_aggregate_states(economy, s.shock_seed)
    economy.give_agent_params()

    loops = _count_loops(economy)
    start = time.time()
    economy.solve()
    seconds = time.time() - start

    # In the period HARK's history calls t, agents act on the capital economy.history["Aprev"][t - 1]
    # and the state economy.MrkvNow_hist[t - 1], and save economy.history["Aprev"][t]. So capital[t]
    # = Aprev[t - 1] and state[t] = MrkvNow_hist[t - 1], with the first period's from HARK's initial values.
    Aprev = np.asarray(economy.history["Aprev"], dtype=float)
    capital = np.concatenate([[economy.KSS], Aprev[:-1]])
    state = np.concatenate([[economy.MrkvInit], np.asarray(economy.MrkvNow_hist)[:-1]]).astype(int)
    assets = np.asarray(households.history["aNow"], dtype=float)
    beliefs = economy.dynamics.AFunc  # the last update; economy.AFunc keeps the initial guess
    rule = {name: (float(beliefs[j].intercept), float(beliefs[j].slope)) for j, name in enumerate(("bad", "good"))}
    return Equilibrium(cal, s, economy, households, capital, state, assets, rule, loops["count"], seconds)


def _draw_aggregate_states(economy, seed):
    """The history of aggregate states, drawn as HARK's KrusellSmithEconomy.make_Mrkv_history draws it, with
    the given seed (HARK's own uses 0)."""
    history = np.zeros(economy.act_T, dtype=int)
    now = economy.MrkvInit
    process = MarkovProcess(economy.MrkvAggArray, seed=seed)
    for t in range(economy.act_T):
        history[t] = now
        now = process.draw(now)
    economy.MrkvNow_hist = history


def _count_loops(economy):
    """Count the loops of economy.solve, by wrapping its update_dynamics."""
    counter = {"count": 0}
    update = economy.update_dynamics

    def counted():
        counter["count"] += 1
        return update()

    economy.update_dynamics = counted
    return counter


def settings_dict(eq):
    """The calibration and settings of an Equilibrium, as plain dictionaries."""
    return {"calibration": asdict(eq.calibration), "settings": asdict(eq.settings)}
