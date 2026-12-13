# Krusell and Smith (1998): Income and Wealth Heterogeneity in the Macroeconomy

[![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/econ-ark/KrusellSmith/HEAD?filepath=Code%2FPython%2FKrusellSmith.ipynb)
[![reproduce](https://github.com/econ-ark/KrusellSmith/actions/workflows/reproduce.yml/badge.svg)](https://github.com/econ-ark/KrusellSmith/actions/workflows/reproduce.yml)

**A Reproducible REMARK (Tier 2)** replicating the benchmark economy of Krusell, Per, and Anthony A. Smith,
Jr. (1998), "Income and Wealth Heterogeneity in the Macroeconomy," *Journal of Political Economy* 106(5),
867–896, [doi:10.1086/250034](https://doi.org/10.1086/250034), with the
[Econ-ARK](https://econ-ark.org) toolkit HARK.

## Overview

Krusell and Smith's economy has a continuum of infinitely lived agents who face uninsurable unemployment
risk, an aggregate productivity shock that switches between good and bad times, and one asset, capital.
Because prices depend on aggregate capital, and next quarter's aggregate capital depends on how wealth is
distributed, an agent's problem has the whole distribution of wealth in its state. Krusell and Smith's
answer is approximate aggregation: agents who forecast next quarter's capital from this quarter's mean
alone, by a log-linear rule in each aggregate state, make almost no mistakes, and the rule that is
self-fulfilling fits the simulated economy with an R² of 0.999998.

This repository solves the paper's **benchmark economy** with HARK's `KrusellSmithType` and
`KrusellSmithEconomy`, and computes from the simulation every number the paper reports about it:

- the law of motion for aggregate capital in each state, with its R² and its standard error (p. 877);
- the accuracy of forecasts of prices 25 years ahead (p. 878), and Den Haan's (2010) statistic;
- the distribution of wealth: the benchmark row of the paper's Table 1, and the share of the poorest 20
  percent (p. 882);
- the aggregate time series with complete and with incomplete markets: the benchmark rows of the paper's
  Table 2, and the precautionary saving they imply (p. 887).

The notebook, `Code/Python/KrusellSmith.ipynb`, sets each beside the paper's, draws the paper's figures
of the law of motion, of an agent's saving rule and of the Lorenz curve, and writes the numbers and the
figures to `baseline/` for other documents to use. The computation is also an installable Python package,
`krusellsmith1998` (in `src/`).

### What is not reproduced

- **The stochastic-β economy** (pp. 882–886), in which each dynasty's discount factor follows a Markov
  chain, the unemployed have some income and agents may borrow. HARK's `KrusellSmithType` has no
  stochastic discount factor, so this REMARK reproduces only the benchmark economy. The paper's numbers
  for that economy are recorded in `src/krusellsmith1998/reference.py`, so that what is left out is
  visible.
- **The other rows of the paper's Table 2**, for risk aversion of five and for valued leisure.

## Results

From `baseline/numbers.json`: the paper's simulation (5,000 agents, 11,000 quarters, the first 1,000
discarded) on a grid of 128 points of assets.

**The law of motion**, log k′ = a + b log k:

| | a | b | R² | σ̂ (%) |
|---|---|---|---|---|
| good times, paper | 0.095 | 0.962 | 0.999998 | 0.0028 |
| good times, HARK | 0.0948 | 0.9625 | 0.999999 | 0.0025 |
| bad times, paper | 0.085 | 0.965 | 0.999998 | 0.0036 |
| bad times, HARK | 0.0835 | 0.9649 | 0.999998 | 0.0033 |

The coefficients are collinear over the narrow range of capital the economy visits (10.9 to 12.4), so the
laws are better compared by what they predict. In good times HARK's law predicts next quarter's capital
within 0.10 percent of the paper's. In bad times it predicts about 0.17 percent less, at every seed and
grid tried (below). The paper prints three decimals, which leaves its own prediction uncertain by up to
0.0005 + 0.0005 log k, or 0.176 percent at the top of that range: HARK's bad-times law is at the edge of
what rounding allows, consistent with the paper only if both its coefficients were rounded by nearly as
much as they could be.

**Forecasts.** From every quarter of the sample, capital forecast 100 quarters ahead by the law of motion
alone errs by at most 0.28 percent, the wage by at most 0.10 percent and the rental rate by at most 0.18
percent. The paper says its price forecasts err by "less than 0.1 percent", without defining the error.
Den Haan's statistic: the law of motion iterated alone over the 10,000 quarters stays 0.05 percent from
simulated capital on average, and 0.28 percent at most.

**The distribution of wealth** (percentage of wealth held; Gini coefficient):

| | top 1% | top 5% | top 10% | top 20% | top 30% | bottom 20% | Gini |
|---|---|---|---|---|---|---|---|
| paper | 3 | 11 | 19 | 35 | 46 | 9 | 0.25 |
| HARK | 2.6 | 10.5 | 18.9 | 33.3 | 45.7 | 9.6 | 0.238 |
| data (the paper's) | 30 | 51 | 64 | 79 | 88 | | 0.79 |

**The aggregate time series** (moments of levels):

| | mean k | corr(c, y) | sd(i) | corr(y, y₋₄) |
|---|---|---|---|---|
| complete markets, paper | 11.54 | 0.691 | 0.031 | 0.486 |
| complete markets, HARK | 11.51 | 0.699 | 0.0305 | 0.480 |
| incomplete markets, paper | 11.61 | 0.701 | 0.030 | 0.481 |
| incomplete markets, HARK | 11.60 | 0.708 | 0.0302 | 0.475 |

Closing the insurance markets raises mean capital by 0.74 percent (the paper: 0.6 percent).

## How robust the numbers are

The default solution uses one seed and one grid. `robustness/` records the same statistics for four other
seeds, each of which changes both the history of aggregate states and the idiosyncratic draws, and for
grids of 32, 64 and 256 points of assets (seed 0), and for HARK's own defaults (10,000 agents, 32 points up
to 50). `robustness/summary.md` tabulates them; the main lessons:

- **The law of motion is robust to the third decimal**, to the seed and to the grid. Rounded as the paper
  rounds, HARK's law is log k′ = 0.095 + 0.962 log k in good times (0.963 for two seeds), the paper's
  exactly, and 0.083 + 0.965 log k in bad times in every record, against the paper's 0.085 + 0.965. Its
  R² rounds to 0.999998 or 0.999999 throughout. The gap between HARK's and the paper's predictions in bad
  times, 0.17 to 0.18 percent, is the same in every record, so it is not sampling error.
- **The forecast errors depend on the history of shocks**: the largest error of the rental rate's forecast
  ranges from 0.11 to 0.18 percent across seeds, and the wage's from 0.06 to 0.10. Seed 0's history, the
  default, gives the largest.
- **The distribution of wealth depends on the grid** more than on the seed. The Gini coefficient is 0.216
  on HARK's default 32 points, 0.232 on 64, 0.238 on 128 and 0.240 on 256: halving the step changes it by
  about 0.4 times as much each time, so it converges to about 0.24. Across seeds on 128 points it ranges
  from 0.231 to 0.238, and the shares of the top 10 and 30 percent from 18.5 to 18.9 and 45.2 to 45.7.
  The paper's 19 and 46 are within those ranges; its Gini of 0.25 and its top 20 percent's 35 are not
  (HARK: 0.24 and about 33). Whether that last gap is HARK's, the paper's (its spline solution, its
  simulation) or a difference of definition, only an independent solution of the economy can tell.
- **The aggregates depend on the history of shocks.** Mean capital ranges from 11.60 to 11.66 with
  incomplete markets and 11.51 to 11.58 with complete markets, across histories with 47 to 51 percent of
  quarters in good times; the paper's 11.61 and 11.54 are within those ranges. So are its correlations:
  corr(c, y) ranges from 0.691 to 0.711 and corr(y, y₋₄) from 0.438 to 0.484 across seeds. The standard
  deviation of investment, 0.0302 to 0.0304, is the paper's 0.030.
- **Precautionary saving** is 0.70 to 0.74 percent across seeds, against the paper's 0.6, and 0.73 on 256
  points; HARK's coarse default grid overstates it (0.92 to 0.95).
- **HARK's default grid** gives the same law of motion and aggregates but a Gini coefficient of 0.22: fine
  for the aggregates, too coarse for the distribution of wealth. The richest agent holds 42 to 52 in every
  record, within the grid (whose top is 100, or 50 for HARK's defaults).

The records are made by `robustness/record.py`, several minutes each; `reproduce.sh` does not rerun them.

## A HARK bug this works around

In econ-ark 0.16.0 to 0.17.2, `KrusellSmithType` solves every loop of the economy's equilibrium search with
the expectations built from the first guess of the beliefs, so the search converges to a wrong equilibrium,
with mean capital far below the right one (econ-ark/HARK#1928; fixed by econ-ark/HARK#1929). The solver reads arrays of
next quarter's prices and resources that a constructor builds from the beliefs, and `pre_solve` did not
rebuild them. The package's `_Households` rebuilds them before each solve, which is harmless where HARK
already does. HARK's default damping of the belief update, 0.1, then makes the beliefs cycle; the package
uses 0.7, with which they converge in 17 or 18 loops.

## Reproducing the results

Every Python package is pinned in `uv.lock` (Python 3.12, econ-ark 0.17.2). The environment manager is
[uv](https://docs.astral.sh/uv/).

**With uv:**

```bash
git clone https://github.com/econ-ark/KrusellSmith
cd KrusellSmith
./reproduce.sh        # builds .venv, runs the tests, executes the notebook (about ten minutes)
./reproduce_min.sh    # builds .venv, runs the tests, checks a small solution (a minute or two)
```

The executed notebook is written to `results/`, and its numbers and figures to `baseline/`.

**With Docker:**

```bash
docker build -t krusellsmith .
docker run --rm -v "$PWD/results:/app/results" -v "$PWD/baseline:/app/baseline" krusellsmith
```

**With conda:** `binder/environment.yml` installs Python and uv; then run `./reproduce.sh` as above.

```bash
conda env create -f binder/environment.yml
conda activate krusellsmith
./reproduce.sh
```

**On Binder:** the badge above opens the notebook in a browser, with the pinned environment.

## Using the package

```python
from krusellsmith1998 import Calibration, Settings, LEVELS, solve, replication

eq = solve()                          # the benchmark at the default settings, a few minutes
numbers = replication(eq)             # every statistic, beside the paper's, as a dictionary
eq = solve(settings=LEVELS["hark"])   # HARK's own default grids and number of agents
```

`Calibration` is the economy (the paper's by default) and `Settings` how it is solved and simulated.
`solve` returns an `Equilibrium`, which holds the simulated history of aggregate capital, of the aggregate
state and of every agent's assets, and the agents' consumption functions. The statistics
(`law_of_motion`, `den_haan_errors`, `price_forecast_errors`, `wealth_distribution`, `aggregate_moments`)
take arrays, so they apply to any solution of the economy. `solve_complete_markets` and
`simulate_complete_markets` solve the representative-agent economy. The `plot_*` functions draw the
figures on a matplotlib Axes.

Another project can install the package from GitHub:

```bash
pip install "krusellsmith1998 @ git+https://github.com/econ-ark/KrusellSmith"
```

It requires econ-ark 0.17 (0.17.2). HARK's main branch gives identical numbers, but its version is now
0.18.0.dev, which this requirement excludes.

## Files

| File | What it is |
|---|---|
| `Code/Python/KrusellSmith.ipynb` | The replication: solves the economy and sets each statistic beside the paper's |
| `src/krusellsmith1998/model.py` | The economy (`Calibration`), how it is solved (`Settings`, `LEVELS`) and `solve` |
| `src/krusellsmith1998/statistics.py` | The paper's statistics, computed from a simulated history |
| `src/krusellsmith1998/complete_markets.py` | The complete-markets (representative-agent) economy |
| `src/krusellsmith1998/replication.py` | Every statistic from one solution, beside the paper's |
| `src/krusellsmith1998/reference.py` | The paper's numbers, with their pages |
| `src/krusellsmith1998/figures.py` | The figures |
| `baseline/` | The notebook's numbers (`numbers.json`) and figures; `quick-numbers.json` for `reproduce_min.sh` |
| `robustness/` | The same statistics for other seeds and grids, and the script that records them |
| `tests/` | The calibration against the paper's restrictions, and the statistics on known cases |
| `reproduce.sh`, `reproduce_min.sh`, `setup_env.sh` | Reproduction and the environment |
| `pyproject.toml`, `uv.lock`, `.python-version` | The package and the pinned environment |
| `binder/`, `Dockerfile` | Binder and Docker |
| `.github/` | Continuous integration and the baseline check |

## History of this REMARK

Version 1 began as a notebook in Econ-ARK's DemARK collection in 2018, by Tim Munday, with comments and
extensions by Tao Wang and edits by Christopher Carroll, and became this REMARK in 2020. Its main model
was an approximation built from HARK's general `AggShockMarkovConsumerType`: unemployment drawn
independently each quarter, a shock to labor rather than to total factor productivity, and aggregate labor
that did not fall in bad times. It also gave three ex ante types of agent different discount factors, and
showed how target wealth depends on impatience. A last section, by Matthew White, used HARK's
`KrusellSmithType`, which replicates the paper's model exactly. Version 1's notebook, ported to econ-ark
0.17.2, is commit `84ca770` in this repository's history.

Version 2 replaces the approximation with `KrusellSmithType`, computes everything the paper reports about
its benchmark economy, adds the complete-markets economy, and packages the computation.

## References

- Krusell, Per, and Anthony A. Smith, Jr. (1998). "Income and Wealth Heterogeneity in the Macroeconomy."
  *Journal of Political Economy* 106(5): 867–896.
- Den Haan, Wouter J. (2010). "Assessing the Accuracy of the Aggregate Law of Motion in Models with
  Heterogeneous Agents." *Journal of Economic Dynamics and Control* 34(1): 79–99.
- HARK, the Heterogeneous-Agents Resources and toolKit: https://github.com/econ-ark/HARK, documented at
  https://docs.econ-ark.org.

## License

Apache License 2.0 (`LICENSE`).
