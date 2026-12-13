---
# REMARK metadata (econ-ark/REMARK STANDARD.md) and Econ-ARK website fields
remark-version: "2.0"
remark-name: KrusellSmith
tier: 2
github_repo_url: https://github.com/econ-ark/KrusellSmith
title-original-paper: "Income and Wealth Heterogeneity in the Macroeconomy"
notebooks:
  - Code/Python/KrusellSmith.ipynb
tags:
  - REMARK
  - Replication
  - Notebook
keywords:
  - heterogeneous agents
  - incomplete markets
  - aggregate uncertainty
  - approximate aggregation
  - HARK
---

# Abstract

This REMARK solves the benchmark economy of Krusell and Smith (1998) with HARK's `KrusellSmithType` and
`KrusellSmithEconomy`, and sets every number the paper reports about that economy beside the one HARK
computes. HARK's law of motion for aggregate capital has the paper's near-perfect fit; rounded as the paper
rounds, it is the paper's in good times, and in bad times it predicts capital about 0.17 percent lower, at
the edge of what the paper's rounding allows. Its forecasts of prices 25 years ahead err by at most a fifth
of a percent. HARK reproduces the paper's aggregate time series, with complete and with incomplete markets,
within the range that other histories of shocks give, and the paper's finding that closing insurance
markets raises capital by less than one percent (0.7 percent; the paper's 0.6). It reproduces the
benchmark's distribution of wealth, far too equal compared with the data, to within two points of every
share the paper reports, with a Gini coefficient of 0.24 against the paper's 0.25, on a grid of assets four
times finer than HARK's default. The paper's stochastic-β economy is not reproduced: HARK has no stochastic
discount factor.

# What it establishes

- That HARK's `KrusellSmithType` solves the paper's benchmark economy: the employment process meets every
  restriction the paper states (`tests/test_calibration.py`), and the law of motion, its accuracy, the
  distribution of wealth and the aggregate moments are the paper's or close to them, with each remaining
  gap measured and shown not to be sampling error.
- Which digits of each statistic are robust: the same statistics for four other seeds, which change both
  the aggregate shock history and the idiosyncratic draws, and for grids from 32 to 256 points
  (`robustness/`).
- That HARK's default grid of assets is fine for the law of motion and too coarse for the distribution of
  wealth.
- That econ-ark 0.16.0 to 0.17.2 solve the model wrongly unless the agents' expectations are rebuilt from
  their current beliefs before each solve (econ-ark/HARK#1928), which the package does.

# Using it

The [README](README.md) explains how to reproduce the results with Docker, with uv, with conda or on
Binder, what each file is for, and how to use the package `krusellsmith1998` in another program. The
notebook runs in about seven minutes on a recent laptop.

# For teaching

**Prerequisites:** graduate macroeconomic theory (dynamic programming, competitive equilibrium with
heterogeneous agents), the Krusell and Smith paper, and some Python.

**What a student learns:** how Krusell and Smith's algorithm finds an approximate equilibrium in an
economy whose state includes a distribution; how to judge it by the fit of the law of motion, by
forecasts of prices and by Den Haan's statistic; how close the incomplete-markets economy's aggregates are
to the representative agent's; and how to tell which digits of a simulated statistic are robust, by
changing the seed and the grid.
