"""The numbers Krusell and Smith (1998) report for their benchmark economy.

Krusell, Per, and Anthony A. Smith, Jr. (1998), "Income and Wealth Heterogeneity in the
Macroeconomy," Journal of Political Economy 106(5), 867-896, doi:10.1086/250034.
Page numbers are the journal's. Each number was checked against the published text.

The paper's stochastic-beta economy is not reproduced here; its numbers are recorded only so that
a reader can see what this REMARK leaves out.
"""

# Section III.A (pp. 876-877): the benchmark economy. The labor endowment of an employed agent
# (l-tilde) is not printed in the paper; 0.3271 is the value in Smith's code, and HARK's default.
CALIBRATION = {
    "discount_factor": 0.99,
    "relative_risk_aversion": 1.0,
    "capital_share": 0.36,
    "depreciation_rate": 0.025,
    "productivity": {"bad": 0.99, "good": 1.01},
    "unemployment_rate": {"bad": 0.10, "good": 0.04},
    "mean_duration_of_aggregate_state": {"bad": 8.0, "good": 8.0},  # quarters
    "mean_unemployment_spell": {"bad": 2.5, "good": 1.5},  # quarters
    # pi_gb00 / pi_gb = 1.25 pi_bb00 / pi_bb and pi_bg00 / pi_bg = 0.75 pi_gg00 / pi_gg
    "relative_unemployment_persistence": {"good_to_bad": 1.25, "bad_to_good": 0.75},
    "borrowing_limit": 0.0,
    "unemployment_income": 0.0,
}

# Section III.B (p. 877)
SIMULATION = {"agents": 5000, "periods": 11000, "periods_discarded": 1000}

# Section III.C (p. 877): log k' = a + b log k in each aggregate state; sigma is the standard
# deviation of the regression error, in percent.
LAW_OF_MOTION = {
    "good": {"a": 0.095, "b": 0.962, "R2": 0.999998, "sigma_pct": 0.0028},
    "bad": {"a": 0.085, "b": 0.965, "R2": 0.999998, "sigma_pct": 0.0036},
}

# p. 878: "forecasts of prices 25 years ahead (given the sequence of future aggregate productivity
# shocks) have maximum errors of less than 0.1 percent."
FORECAST_HORIZON_QUARTERS = 100
FORECAST_MAX_ERROR_PCT = 0.1

# Table 1 (p. 884): percentage of wealth held by the top 1, 5, 10, 20 and 30 percent; the
# fraction with wealth below zero, in percent; and the Gini coefficient. The data are averages of
# Wolff (1994) and Diaz-Gimenez, Quadrini and Rios-Rull (1997) (footnote 21).
WEALTH = {
    "benchmark": {"top_pct": {1: 3, 5: 11, 10: 19, 20: 35, 30: 46}, "negative_pct": 0, "gini": 0.25},
    "stochastic_beta": {"top_pct": {1: 24, 5: 55, 10: 73, 20: 88, 30: 92}, "negative_pct": 11, "gini": 0.82},
    "data": {"top_pct": {1: 30, 5: 51, 10: 64, 20: 79, 30: 88}, "negative_pct": 11, "gini": 0.79},
}
# p. 882: "the benchmark model predicts that the poorest 20 percent hold (on average) 9 percent of
# total wealth".
BOTTOM_20_PCT = 9

# Table 2 (p. 886): mean of aggregate capital, the correlation of aggregate consumption with output,
# the standard deviation of aggregate investment, and output's autocorrelation at four quarters.
# Footnote 22: 11,000 observations, the first 1,000 discarded, the same aggregate shocks for every
# economy. The paper does not say whether the moments are of levels or of logs. The standard deviation
# of investment tells them apart: in levels it is about 0.03, as in the table, and in logs about 0.1.
AGGREGATES = {
    "complete_markets": {"mean_k": 11.54, "corr_c_y": 0.691, "sd_i": 0.031, "corr_y_y4": 0.486},
    "incomplete_markets": {"mean_k": 11.61, "corr_c_y": 0.701, "sd_i": 0.030, "corr_y_y4": 0.481},
    "stochastic_beta": {"mean_k": 11.78, "corr_c_y": 0.825, "sd_i": 0.027, "corr_y_y4": 0.459},
}
# p. 887: precautionary saving in the benchmark, the percentage increase in the capital stock when
# insurance markets are closed.
PRECAUTIONARY_SAVING_PCT = 0.6
