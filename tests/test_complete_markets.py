"""The complete-markets economy reaches the deterministic steady state when there is no aggregate risk."""

from dataclasses import replace

import numpy as np

from krusellsmith1998 import Calibration, simulate_complete_markets, solve_complete_markets


def test_steady_state_without_aggregate_risk():
    cal = replace(Calibration(), productivity_bad=1.0, productivity_good=1.0,
                  unemployment_rate_bad=0.07, unemployment_rate_good=0.07)
    L = 0.93 * cal.labor_endowment
    k_star = ((1 / cal.discount_factor - 1 + cal.depreciation_rate) / cal.capital_share) ** (1 / (cal.capital_share - 1)) * L
    K = simulate_complete_markets(np.zeros(3000, dtype=int), 9.0, cal, solve_complete_markets(cal))
    assert abs(K[-1] / k_star - 1) < 1e-4
