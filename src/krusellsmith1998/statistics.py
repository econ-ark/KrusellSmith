"""The statistics Krusell and Smith (1998) report, computed from a simulated history.

Each function takes arrays, not a HARK object, so that it applies to any solution of the economy:

    capital[t]   aggregate capital in period t
    state[t]     the aggregate state in period t, 0 bad and 1 good
    holdings[t]  the distribution of capital across agents in period t (one row per period)

and the periods to use, as a slice (the paper discards the first 1,000 of 11,000).
"""

import numpy as np

STATES = ("bad", "good")


def law_of_motion(capital, state, sample):
    """Krusell and Smith's law of motion: OLS of log k_{t+1} on log k_t in each aggregate state.

    Returns, for "bad" and "good": the intercept a, the slope b, R2, the standard deviation of the
    residual in percent (sigma_pct, the paper's sigma-hat), and the number of observations.
    """
    t = np.arange(len(capital))[sample]
    t = t[t + 1 < len(capital)]
    x, y, z = np.log(capital[t]), np.log(capital[t + 1]), state[t]
    out = {}
    for j, name in enumerate(STATES):
        these = z == j
        b, a = np.polyfit(x[these], y[these], 1)
        residual = y[these] - (a + b * x[these])
        out[name] = {
            "a": float(a),
            "b": float(b),
            "R2": float(1.0 - residual.var() / y[these].var()),
            "sigma_pct": float(100 * residual.std(ddof=2)),
            "observations": int(these.sum()),
        }
    return out


def _iterate(rule, k0, states):
    """Capital from k0 by the law of motion rule, along the states; one more value than states."""
    k = np.empty(len(states) + 1)
    k[0] = k0
    for j, s in enumerate(states):
        a, b = rule[STATES[s]]
        k[j + 1] = np.exp(a + b * np.log(k[j]))
    return k


def _coefficients(rule):
    return {name: (rule[name]["a"], rule[name]["b"]) if isinstance(rule[name], dict) else rule[name] for name in STATES}


def den_haan_errors(capital, state, sample, rule):
    """Den Haan's (2010) accuracy test: capital from the law of motion alone, iterated from the first
    period of the sample along the simulated states, against simulated capital. Returns the mean and
    the maximum absolute difference, in percent of capital (100 times the difference of logs)."""
    t0, t1 = sample.start, min(sample.stop, len(capital))
    path = _iterate(_coefficients(rule), capital[t0], state[t0 : t1 - 1])
    error = 100 * np.abs(np.log(path) - np.log(capital[t0:t1]))
    return {"mean_pct": float(error.mean()), "max_pct": float(error.max())}


def price_forecast_errors(capital, state, sample, rule, calibration, horizon=100, every=1):
    """Krusell and Smith's forecast test (p. 878): from each starting period, forecast capital up to
    horizon quarters ahead by the law of motion alone, given the states that follow, and compare the
    interest rate and the wage it implies with those in the simulation.

    The rental rate is r = z alpha (K/L)^(alpha - 1) and the wage w = z (1 - alpha) (K/L)^alpha, with
    z and L set by the state, so the forecast's relative errors depend only on its capital. Returns the
    largest relative error, in percent, of r, of w and of capital, over all starting periods (every
    every-th period of the sample) and all horizons up to horizon; and the same at the horizon itself.
    """
    alpha = calibration.capital_share
    coefficients = _coefficients(rule)
    t0, t1 = sample.start, min(sample.stop, len(capital))
    worst = {"r": 0.0, "w": 0.0, "k": 0.0}
    at_horizon = {"r": 0.0, "w": 0.0, "k": 0.0}
    starts = range(t0, t1 - horizon, every)
    for t in starts:
        ratio = _iterate(coefficients, capital[t], state[t : t + horizon]) / capital[t : t + horizon + 1]
        errors = {"r": np.abs(ratio ** (alpha - 1) - 1), "w": np.abs(ratio**alpha - 1), "k": np.abs(ratio - 1)}
        for key, e in errors.items():
            worst[key] = max(worst[key], float(e.max()))
            at_horizon[key] = max(at_horizon[key], float(e[-1]))
    return {
        "horizon_quarters": horizon,
        "starting_periods": len(starts),
        "max_pct_any_horizon": {key: 100 * v for key, v in worst.items()},
        "max_pct_at_horizon": {key: 100 * v for key, v in at_horizon.items()},
    }


def wealth_distribution(holdings, periods, top=(1, 5, 10, 20, 30)):
    """Table 1's statistics, computed in each period and averaged over periods, as in Smith's code:
    the percentage of wealth held by the richest top percent, by the poorest 20 percent, the percentage
    of agents with negative wealth, and the Gini coefficient.

    holdings: the distribution of capital in each period, one row per period; periods: which rows.
    """
    shares = {p: [] for p in top}
    bottom20, negative, gini = [], [], []
    for row in holdings[periods]:
        k = np.sort(row)
        n, total = k.size, k.sum()
        for p in top:
            shares[p].append(k[n - int(round(n * p / 100)) :].sum() / total)
        bottom20.append(k[: int(round(n * 0.2))].sum() / total)
        negative.append((k < 0).mean())
        # Gini = 1 - 2 x (area under the Lorenz curve), with the curve linear between agents
        lorenz = np.cumsum(k) / total
        gini.append(1.0 - (2.0 * lorenz.sum() - 1.0) / n)
    return {
        "top_pct": {str(p): float(100 * np.mean(v)) for p, v in shares.items()},
        "bottom20_pct": float(100 * np.mean(bottom20)),
        "negative_pct": float(100 * np.mean(negative)),
        "gini": float(np.mean(gini)),
        "periods_averaged": len(gini),
    }


def lorenz_curve(holdings, periods, points=101):
    """The Lorenz curve of capital, averaged over periods: the share of wealth held by the poorest
    fraction p of agents, at points values of p from 0 to 1."""
    p = np.linspace(0.0, 1.0, points)
    curves = []
    for row in holdings[periods]:
        k = np.sort(row)
        cumulative = np.concatenate([[0.0], np.cumsum(k)]) / k.sum()
        curves.append(np.interp(p, np.linspace(0.0, 1.0, k.size + 1), cumulative))
    return p, np.mean(curves, axis=0)


def output(capital, state, calibration):
    """Aggregate output z K^alpha L^(1 - alpha), with productivity z and labor L set by the state."""
    cal = calibration
    z = np.where(state == 0, cal.productivity_bad, cal.productivity_good)
    u = np.where(state == 0, cal.unemployment_rate_bad, cal.unemployment_rate_good)
    L = (1.0 - u) * cal.labor_endowment
    return z * capital**cal.capital_share * L ** (1.0 - cal.capital_share)


def aggregate_moments(capital, state, sample, calibration):
    """Table 2's statistics in levels: mean capital, the correlation of consumption with output, the
    standard deviation of investment, and output's autocorrelation at four quarters.

    Investment is k_{t+1} - (1 - delta) k_t and consumption output less investment. Also returns the
    same moments of the logs of output, consumption and investment, since the paper does not say which
    it reports (its standard deviation of investment is that of levels)."""
    t = np.arange(len(capital))[sample]
    t = t[t + 1 < len(capital)]
    y = output(capital[t], state[t], calibration)
    i = capital[t + 1] - (1.0 - calibration.depreciation_rate) * capital[t]
    c = y - i

    def moments(c, y, i):
        return {
            "corr_c_y": float(np.corrcoef(c, y)[0, 1]),
            "sd_i": float(i.std()),
            "corr_y_y4": float(np.corrcoef(y[4:], y[:-4])[0, 1]),
        }

    return {"mean_k": float(capital[t].mean()), **moments(c, y, i), "logs": moments(np.log(c), np.log(y), np.log(i))}
