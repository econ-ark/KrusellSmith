"""The economy HARK solves is the paper's: its parameters and its transition matrix."""

from dataclasses import asdict

import numpy as np
from HARK.ConsumptionSaving.ConsAggShockModel import KrusellSmithEconomy

from krusellsmith1998 import Calibration, reference

cal = Calibration()
P = KrusellSmithEconomy(**cal.hark_economy_parameters()).MrkvIndArray  # bu, be, gu, ge


def test_calibration_is_the_papers():
    c, r = asdict(cal), reference.CALIBRATION
    assert c["discount_factor"] == r["discount_factor"] and c["relative_risk_aversion"] == r["relative_risk_aversion"]
    assert c["capital_share"] == r["capital_share"] and c["depreciation_rate"] == r["depreciation_rate"]
    for s in ("bad", "good"):
        assert c[f"productivity_{s}"] == r["productivity"][s]
        assert c[f"unemployment_rate_{s}"] == r["unemployment_rate"][s]
        assert c[f"mean_duration_{s}"] == r["mean_duration_of_aggregate_state"][s]
        assert c[f"mean_spell_{s}"] == r["mean_unemployment_spell"][s]


def test_transition_matrix_meets_the_papers_restrictions():
    assert np.allclose(P.sum(axis=1), 1.0) and (P >= 0).all()
    blocks = {"b": slice(0, 2), "g": slice(2, 4)}
    u = {"b": cal.unemployment_rate_bad, "g": cal.unemployment_rate_good}
    pi = {(s, t): P[blocks[s].start, blocks[t]].sum() for s in "bg" for t in "bg"}
    # each employment state sees the same aggregate transition probabilities
    for s in "bg":
        for t in "bg":
            assert np.isclose(P[blocks[s].start + 1, blocks[t]].sum(), pi[s, t])
    # aggregate states last eight quarters on average
    assert np.isclose(1 / (1 - pi["b", "b"]), 8) and np.isclose(1 / (1 - pi["g", "g"]), 8)
    # unemployment spells, within a state, last 2.5 and 1.5 quarters
    assert np.isclose(1 / (1 - P[0, 0] / pi["b", "b"]), 2.5) and np.isclose(1 / (1 - P[2, 2] / pi["g", "g"]), 1.5)
    # the unemployment rate is the state's next quarter, from any state to any state
    for s in "bg":
        for t in "bg":
            i, j = blocks[s].start, blocks[t].start
            nxt = (u[s] * P[i, j] + (1 - u[s]) * P[i + 1, j]) / pi[s, t]
            assert np.isclose(nxt, u[t])
    # pi_gb00 / pi_gb = 1.25 pi_bb00 / pi_bb and pi_bg00 / pi_bg = 0.75 pi_gg00 / pi_gg
    assert np.isclose(P[2, 0] / pi["g", "b"], 1.25 * P[0, 0] / pi["b", "b"])
    assert np.isclose(P[0, 2] / pi["b", "g"], 0.75 * P[2, 2] / pi["g", "g"])
