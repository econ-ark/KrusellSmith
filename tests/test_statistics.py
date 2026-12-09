"""The statistics, on data whose answers are known."""

import numpy as np

from krusellsmith1998.statistics import den_haan_errors, law_of_motion, wealth_distribution

RULE = {"bad": (0.085, 0.965), "good": (0.095, 0.962)}


def path(states, k0=11.6):
    k = [k0]
    for s in states[:-1]:
        a, b = RULE[("bad", "good")[s]]
        k.append(np.exp(a + b * np.log(k[-1])))
    return np.array(k)


def test_law_of_motion_recovers_an_exact_rule():
    states = np.random.default_rng(0).integers(0, 2, 2000)
    law = law_of_motion(path(states), states, slice(100, 2000))
    for name, (a, b) in RULE.items():
        assert abs(law[name]["a"] - a) < 1e-9 and abs(law[name]["b"] - b) < 1e-9
        assert law[name]["R2"] > 1 - 1e-12


def test_den_haan_errors_are_zero_for_an_exact_rule():
    states = np.random.default_rng(1).integers(0, 2, 500)
    errors = den_haan_errors(path(states), states, slice(50, 500), RULE)
    assert errors["max_pct"] < 1e-9


def test_wealth_of_an_equal_distribution():
    w = wealth_distribution(np.ones((3, 1000)), slice(0, 3))
    assert abs(w["gini"]) < 1e-12
    assert abs(w["top_pct"]["10"] - 10) < 1e-9 and abs(w["bottom20_pct"] - 20) < 1e-9


def test_wealth_when_one_agent_holds_everything():
    holdings = np.zeros((1, 100))
    holdings[0, -1] = 1.0
    w = wealth_distribution(holdings, slice(0, 1))
    assert abs(w["gini"] - 0.99) < 1e-12  # (n - 1) / n
    assert w["top_pct"]["1"] == 100 and w["bottom20_pct"] == 0
