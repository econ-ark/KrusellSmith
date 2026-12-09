"""Krusell and Smith's complete-markets benchmark: the representative agent.

With complete markets, agents insure their unemployment risk among themselves, and the economy
behaves as if one agent owned all the capital and supplied all the labor: L_t = (1 - u_t) l-tilde, set
by the aggregate state. The agent maximizes E sum beta^t u(C_t) subject to

    C_t + K_{t+1} = z_t K_t^alpha L_t^(1 - alpha) + (1 - delta) K_t.

This is the first column of the paper's Table 2. It is solved here by the endogenous grid method on a
grid of next period's capital, and simulated along the same aggregate states as the incomplete-markets
economy, as the paper does (footnote 22).
"""

import numpy as np

from krusellsmith1998.model import Calibration


def _technology(cal):
    z = np.array([cal.productivity_bad, cal.productivity_good])
    L = (1.0 - np.array([cal.unemployment_rate_bad, cal.unemployment_rate_good])) * cal.labor_endowment
    return z, L


def _transition(cal):
    stay = 1.0 - 1.0 / np.array([cal.mean_duration_bad, cal.mean_duration_good])
    return np.array([[stay[0], 1.0 - stay[0]], [1.0 - stay[1], stay[1]]])


def _resources(K, s, cal):
    z, L = _technology(cal)
    return z[s] * K**cal.capital_share * L[s] ** (1.0 - cal.capital_share) + (1.0 - cal.depreciation_rate) * K


def solve_complete_markets(calibration=None, grid_points=400, k_min=5.0, k_max=25.0, tolerance=1e-12, max_iterations=20000):
    """The representative agent's consumption as a function of resources X = z K^alpha L^(1-alpha) + (1-delta) K,
    in each state. Returns a function consumption(X, s)."""
    cal = calibration or Calibration()
    rho, beta, alpha, delta = cal.relative_risk_aversion, cal.discount_factor, cal.capital_share, cal.depreciation_rate
    z, L = _technology(cal)
    P = _transition(cal)
    K_next = np.linspace(k_min, k_max, grid_points)  # next period's capital
    X_next = np.array([_resources(K_next, s, cal) for s in (0, 1)])  # next period's resources, by next state
    R_next = np.array([1.0 - delta + alpha * z[s] * (K_next / L[s]) ** (alpha - 1.0) for s in (0, 1)])

    # Start from consuming the net return on capital: C = X - K
    X_grid = [X_next[s] for s in (0, 1)]
    C_grid = [X_next[s] - K_next for s in (0, 1)]
    for iteration in range(max_iterations):
        C_next = np.array([np.interp(X_next[s], X_grid[s], C_grid[s]) for s in (0, 1)])
        marginal = R_next * C_next ** (-rho)  # by next state
        C_new, X_new = [], []
        for s in (0, 1):
            expectation = P[s] @ marginal
            C = (beta * expectation) ** (-1.0 / rho)
            C_new.append(C)
            X_new.append(C + K_next)
        change = max(np.max(np.abs(C_new[s] - np.interp(X_new[s], X_grid[s], C_grid[s]))) for s in (0, 1))
        X_grid, C_grid = X_new, C_new
        if change < tolerance:
            break
    else:
        raise RuntimeError("the complete-markets consumption rule did not converge")

    def consumption(X, s):
        return np.interp(X, X_grid[s], C_grid[s])

    consumption.iterations = iteration + 1
    consumption.capital_range = (k_min, k_max)
    return consumption


def simulate_complete_markets(state, k0, calibration=None, consumption=None):
    """Aggregate capital in the complete-markets economy along the aggregate states state[0], state[1], ...,
    from k0 in the first period. Returns an array as long as state."""
    cal = calibration or Calibration()
    consumption = consumption or solve_complete_markets(cal)
    K = np.empty(len(state))
    K[0] = k0
    for t in range(len(state) - 1):
        X = _resources(K[t], state[t], cal)
        K[t + 1] = X - consumption(X, state[t])
    lo, hi = consumption.capital_range
    if K.min() < lo or K.max() > hi:
        raise RuntimeError(f"capital left the grid ({K.min():.2f} to {K.max():.2f}, grid {lo} to {hi})")
    return K
