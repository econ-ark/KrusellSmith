# -*- coding: utf-8 -*-
# ---
# jupyter:
#   jupytext:
#     formats: ipynb,py:percent
#     notebook_metadata_filter: all
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.6.0
#   kernelspec:
#     display_name: Python 3
#     language: python
#     name: python3
#   language_info:
#     codemirror_mode:
#       name: ipython
#       version: 3
#     file_extension: .py
#     mimetype: text/x-python
#     name: python
#     nbconvert_exporter: python
#     pygments_lexer: ipython3
#     version: 3.7.3
# ---

# %% [markdown]
# # [Krusell Smith (1998)](https://www.journals.uchicago.edu/doi/pdf/10.1086/250034)
#
# - Original version by Tim Munday 
# - Comments and extensions by Tao Wang
# - Further edits by Chris Carroll

# %% [markdown]
# [![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/econ-ark/KrusellSmith/HEAD?filepath=Code%2FPython%2FKrusellSmith.ipynb)
#

# %% [markdown]
# ### Overview
#
# The benchmark Krusell-Smith model has the following broad features:
#    * The aggregate state switches between "good" and "bad" with known probabilities
#    * All consumers experience the same aggregate state for the economy (good or bad)
#    * _ex ante_ there is only one type of consumer, which is infinitely lived
#    * _ex post_ heterogeneity arises from uninsurable idiosyncratic income shocks
#       * Specifically, individuals are at risk of spells of unemployment
#       * In a spell of unemployment, their income is zero
#    
# Thus, each agent faces two types of uncertainty: About their employment state, and about the income they will earn when employed.  And the values of income and unemployment risk depend on the aggregate state.
#

# %% [markdown]
# ### Details
#
# #### Idiosyncratic
# Each agent _attempts_ to supply an amount of productive labor $\ell$ in each period.  (Here and below we mostly follow the notation of Krusell and Smith (1998)).
#
# However, whether they _succeed_ in supplying that labor (and earning a corresponding wage) is governed by the realization of the stochastic variable $\epsilon$.  If the agent is unlucky, $\epsilon$ is zero and the agent is unemployed.  The amount of labor they succeed in supplying is thus $\epsilon\ell$.
#
# #### Aggregate
# Aggregate output ($\bar{y}$) is produced using a Cobb-Douglas production function using capital and labor. (Bars over variables indicate the aggregate value of a variable that has different values across different idiosyncratic consumers).
#
# $z$ denotes the aggregate shock to productivity. $z$ can take two values, either $z_g$ -- the "good" state, or $z_b < z_g$ -- the "bad" state.  Consumers gain income from providing labor, and from the rental return on any capital they own.  Labor and capital markets are perfectly efficient so both factors are paid their marginal products.
#
# The agent can choose to save by buying capital $k$ which is bounded below at the borrowing constraint of 0.
#
#
# Putting all of this together, aggregate output is given by: 
# \begin{eqnarray}
# \bar{y} & = & z\bar{k}^\alpha \bar{\ell}^{1-\alpha}
# \end{eqnarray}
#

# %% [markdown]
# The aggregate shocks $z$ follow first-order Markov chains with the transition probability of moving from state $s$ to state $s'$ denoted by $\pi_{ss'}$. The aggregate shocks and individual shocks are correlated: The probability of being unemployed is higher in bad times, when aggregate productivity is low, than in good times, when aggregate productivity is high.
#
# #### Idiosyncratic and Aggregate Together
#
# The individual shocks satisfy the law of large numbers, and the model is constructed so that the fraction of agents who are unemployed is always $u_g$ in the good state and $u_b$ in the bad state. Given the aggregate state, individual shocks are independent from each other.
#
# For the individual, the probability of moving between a good state and employment to a bad state and unemployment is denoted $\pi_{gb10}$ with similar notation for the other transition probabilities.
#
# (Krusell and Smith allow for serially correlated unemployment at the idiosyncratic level. Here we will simplify this and have unemployment be serially uncorrelated.)

# %% [markdown]
# Finally, $\Gamma$ denotes the current distribution of consumers over capital and employment status, and $H$ denotes the law of motion of this distribution. 

# %% [markdown]
# #### The Idiosyncratic Individual's Problem Given the Aggregate State
#
# The individual's problem is:
# \begin{eqnarray*}
# V(k, \epsilon; \Gamma, z) &=& \max_{k'}\{U(c) + \beta \mathbb{E}[V(k' ,\epsilon'; \Gamma', z')|z, \epsilon]\} \\
# c + k' &=& r(\bar{k}, \bar{\ell}, z)k + w(\bar{k}, \bar{\ell}, z)\ell\epsilon + (1-\delta)k \\
# \Gamma' &=& H(\Gamma, z, z') \\
# k' &\geq& 0 \\
# \end{eqnarray*}

# %% [markdown]
# Krusell and Smith define an equilibrium as a law of motion $H$, a value function $V$, a rule for updating capital $f$ and pricing functions $r$ and $w$, such that $V$ and $f$ solve the consumers' problem, $r$ and $w$ denote the marginal products of capital and labor, and $H$ is consistent with $f$ (i.e. if we add up all of the individual agents capital choices we get the correct distribution of capital).

# %% [markdown]
# ##### Discussion of the KS Algorithm
#
# In principle, $\Gamma$ is a high-dimensional object because it includes the whole distribution of individuals' wealth and employment states. Because the optimal amount to save is a nonlinear function of the level of idiosyncratic $k$, next period's aggregate capital stock $\bar{k}'$ depends on the distribution of the holdings of idiosyncratic $k$ across the population of consumers. Therefore the law of motion $H$ is not a trivial function of the $\Gamma$. 
#
# KS simplified this problem by noting the following. 
#
# 1. The agent cares about the future aggregate state only insofar as that state affects their own personal value of $c$
# 1. Future values of $c$ depend on the aggregate state only through the budget constraint
# 1. The channels by which the budget constraint depends on the aggregate state are:
#    * The probability distributions of $\epsilon$ and $z$ are affected by the aggregate state
#    * Interest rates and wages depend on the future values of $\bar{k}$ and $\bar{\ell}$
# 1. The probability distributions for the future values of $\{\epsilon, z\}$ are known
#    * They are fully determined by the Markov transition matrices
# 1. But the values of $r$ and $w$ are both determined by the future value of $\bar{k}$ (in combination with the exogenous values of $\bar{\ell}$ and $z'$)
#    * So the only _endogenous_ object that the agent needs to form expectations about, in order to have a complete rational expectation about everything affecting them, is $\bar{k}'$
#
# The key result in Krusell and Smith is the discovery that a very simple rule, linear in logs, does an extraordinarily good job (though not quite perfect) in forecasting $\bar{k'}$
#
# They then argue that, since rationality is surely bounded to some degree, the solution that an agent obtains using a good forecasting rule for $\bar{k}'$ is "good enough" to compute an "approximate" solution to the consumer's optimization problem.
#
# They define a generic algorithm to find a forecasting rule for $\bar{k}$ as follows
#
# 1. Choose the number of moments $n$ of the distribution of $k$ to be included in the set of variables to forecast $\bar{k}'$. In the simplest case, $n=1$, the only forecasting variable for next period's $\bar{k}'$ is the mean (the first moment) of current capital, $\bar{k}$.
# 2. Each individual adopts the same belief about the law of motion of these moments, $H_I$ and finds the optimal decision policy, $f_I$, contingent on that guess.
# 3. Use the optimal policy to simulate a history of aggregate capital with a large number of agents. 
# 4. Characterize the realized law of motion using the same number of moments $n$ 
# 5. Compare it with the $H_I$, what is taken as given by individuals. 
# 6. Iterate until the two converge. 
#
# In the end, the solution to the original problem is well approximated by the following simplified problem:
#
# \begin{eqnarray*}
# V(k, \epsilon; \bar k, z) &=& \max_{c, k'}\{U(c) + \beta E[V(k' ,\epsilon'; \bar k', z')|z, \epsilon]\} \\
# c + k' &=& r(\bar{k}, \bar{\ell}, z)k + w(\bar{k}, \bar{\ell}, z)\ell\epsilon + (1-\delta)k \\
# \text{When }~ z=z_g, \quad \log\bar{k}' & = & a_0 + a_1 \log\bar k \\
# \text{When }~ z=z_b,  \quad \log\bar{k}' & = & b_0 + b_1 \log\bar k \\
# k' &\geq& 0 \\
# \end{eqnarray*}

# %% [markdown]
# ## Implementation Using the HARK Toolkit

# %% [markdown]
# #### The Consumer

# %% code_folding=[0, 6]
# Import generic setup tools

# This is a jupytext paired notebook that autogenerates KrusellSmith.py
# which can be executed from a terminal command line via "ipython KrusellSmith.py"
# But a terminal does not permit inline figures, so we need to test jupyter vs terminal
# Google "how can I check if code is executed in the ipython notebook"
def in_ipynb():
    try:
        if str(type(get_ipython())) == "<class 'ipykernel.zmqshell.ZMQInteractiveShell'>":
            return True
        else:
            return False
    except NameError:
        return False

# Determine whether to make the figures inline (for spyder or jupyter)
# vs whatever is the automatic setting that will apply if run from the terminal
if in_ipynb():
    # The magic command for inline figures is a syntax error when run from the shell,
    # so do this instead
    get_ipython().run_line_magic('matplotlib', 'inline') 
else:
    get_ipython().run_line_magic('matplotlib', 'auto') 

# Import the plot-figure library matplotlib

import matplotlib.pyplot as plt
import numpy as np
np.set_printoptions(legacy="1.25")  # print numbers plainly, not as np.float64(...)

from copy import deepcopy
from HARK.utilities import plot_funcs, make_figs
from HARK.distributions import DiscreteDistribution

# %% code_folding=[0]
# Markov consumer type that allows aggregate shocks
from HARK.ConsumptionSaving.ConsAggShockModel import AggShockMarkovConsumerType

# %% code_folding=[0]
# Define a dictionary to make an 'instance' of our Krusell-Smith consumer.

# The folded dictionary below contains many parameters to the 
# AggShockMarkovConsumerType agent that are not needed for the KS model
KSAgentDictionary = { 
    "LivPrb" : [1.0],                      # Survival probability
    "AgentCount" : 10000,                  # Number of agents of this type (only matters for simulation)
    "kLogInitMean" : 0.0,                  # Mean of log initial capital (only matters for simulation)
    "kLogInitStd"  : 0.0,                  # Standard deviation of log initial capital (only for simulation)
    "pLogInitMean" : 0.0,                  # Mean of log initial permanent income (only matters for simulation)
    "pLogInitStd"  : 0.0,                  # Standard deviation of log initial permanent income (only matters for simulation)
    "PermGroFacAgg" : 1.0,                 # Aggregate permanent income growth factor (only matters for simulation)
    "T_age" : None,                        # Age after which simulated agents are automatically killed
    "T_cycle" : 1,                         # Number of periods in the cycle for this agent type
# Parameters for constructing the "assets above minimum" grid. It must reach the wealth agents
# actually hold (about 38 on average in the benchmark, and over 100 for the most patient type
# below); above its top, HARK extrapolates.
    "aXtraMin" : 0.001,                    # Minimum end-of-period "assets above minimum" value
    "aXtraMax" : 400,                      # Maximum end-of-period "assets above minimum" value               
    "aXtraExtra" : None,                   # Some other value of "assets above minimum" to add to the grid
    "aXtraNestFac" : 3,                    # Exponential nesting factor when constructing "assets above minimum" grid
    "aXtraCount" : 64,                     # Number of points in the grid of "assets above minimum"
# The income process is specified directly below, so HARK's parameters for building one are not needed
    "BoroCnstArt" : 0.0,                   # Artificial borrowing constraint; imposed minimum level of end-of period assets   
    "PermGroFac" : [1.0],                  # Permanent income growth factor
# New Parameters that we need now    
    'MgridBase': np.array([0.1,0.3,0.6,
                           0.8,0.9,0.98,
                           1.0,1.02,1.1,
                           1.2,1.6,2.0,
                           3.0]),          # Grid of capital-to-labor-ratios (factors) 
    'PermShkAggStd' : [0.0,0.0],           # Standard deviation of log aggregate permanent shocks by state. No continous shocks in a state.
    'TranShkAggStd' : [0.0,0.0],           # Standard deviation of log aggregate transitory shocks by state. No continuous shocks in a state.
    'PermGroFacAgg' : 1.0
}

# Here we state just the "interesting" parts of the consumer's specification

KSAgentDictionary['CRRA']    = 1.0      # Relative risk aversion 
KSAgentDictionary['DiscFac'] = 0.99     # Intertemporal discount factor
KSAgentDictionary['cycles']  = 0        # cycles=0 means consumer is infinitely lived

# KS assume that 'good' and 'bad' times are of equal expected duration
# The probability of a change in the aggregate state is p_change=0.125
p_change=0.125
p_remain=1-p_change

# Now we define macro transition probabilities for AggShockMarkovConsumerType
#   [i,j] is probability of being in state j next period conditional on being in state i this period. 
# In both states, there is 0.875 chance of staying, 0.125 chance of switching
AggMrkvArray = \
np.array([[p_remain,p_change],  # Probabilities of states 0 and 1 next period if in state 0
          [p_change,p_remain]]) # Probabilities of states 0 and 1 next period if in state 1
KSAgentDictionary['MrkvArray'] = AggMrkvArray

# HARK builds some of an agent's inputs with "constructor" functions. Setting a constructor
# to None tells HARK to use the object supplied directly instead: here the grid of capital-
# to-labor ratios above, and the income distribution specified below.
KSAgentDictionary['constructors'] = AggShockMarkovConsumerType.default_['params']['constructors'].copy()
KSAgentDictionary['constructors']['MgridBase'] = None
KSAgentDictionary['constructors']['IncShkDstnInd'] = None

# %%
# Create the Krusell-Smith agent as an instance of AggShockMarkovConsumerType 
KSAgent = AggShockMarkovConsumerType(**KSAgentDictionary)

# %% [markdown]
# Now we need to specify the income distribution. 
#
# The HARK toolkit allows for two components of labor income: Persistent (or permanent), and transitory.  
#
# Using the KS notation above, a HARK consumer's income is
# \begin{eqnarray}
# y & = & w p \ell \epsilon 
# \end{eqnarray}
# where $p$ is the persistent component of income.  Krusell and Smith did not incorporate a persistent component of income, however, so we will simply calibrate $p=1$ for all states.
#
# For each of the two aggregate states we need to specify:
#    * The _proportion_ of consumers in the $e$ and the $u$ states
#    * The level of persistent/permanent productivity $p$ (always 1)
#    * The ratio of actual to permanent productivity in each state $\{e,u\}$
#       * In the KS notation, this is $\epsilon\ell$  
#

# %% code_folding=[]
# Construct the income distribution for the Krusell-Smith agent
prb_eg = 0.96         # Probability of   employment in the good state
prb_ug = 1-prb_eg     # Probability of unemployment in the good state
prb_eb = 0.90         # Probability of   employment in the bad state
prb_ub = 1-prb_eb     # Probability of unemployment in the bad state
p_ind  = 1            # Persistent component of income is always 1
ell_ug = ell_ub = 0   # Labor supply is zero for unemployed consumers in either agg state
ell_eg = 1.0/prb_eg   # Labor supply for employed consumer in good state
ell_eb = 1.0/prb_eb   # so prb_eg*ell_eg + prb_ug*ell_ug = prb_eb*ell_eb + prb_ub*ell_ub = 1

# IncShkDstnInd holds one list for each period of the agent's cycle (here there is only one),
# with one discrete distribution for each aggregate Markov state. Each distribution has
#   the probabilities of its outcomes (employed, unemployed)
#   and its outcomes, one row per variable:
#     idiosyncratic persistent income level (KS have no persistent shocks, so p_ind is always 1.0)
#     idiosyncratic transitory income level

KSAgent.assign_parameters(IncShkDstnInd=[[
     DiscreteDistribution(np.array([prb_eg,prb_ug]),
                          np.array([[p_ind,p_ind],
                                    [ell_eg,ell_ug]])), # Agg state good
     DiscreteDistribution(np.array([prb_eb,prb_ub]),
                          np.array([[p_ind,p_ind],
                                    [ell_eb,ell_ub]]))  # Agg state bad
]])

# %% [markdown]
# Up to this point, individual agents do not have enough information to solve their decision problem yet. What is missing are beliefs about the endogenous macro variables $r$ and $w$, both of which are functions of $\bar{k}$. 

# %% [markdown]
# #### The Aggregate Economy

# %% code_folding=[]
from HARK.ConsumptionSaving.ConsAggShockModel import CobbDouglasMarkovEconomy

KSEconomyDictionary = {
    'PermShkAggCount': 1, 
    'TranShkAggCount': 1, 
    'PermShkAggStd': [0.0,0.0], 
    'TranShkAggStd': [0.0,0.0], 
    'DeprRte': 0.025, # Depreciation rate
    'DiscFac': 0.99,
    'CRRA': 1.0,
    'PermGroFacAgg': [1.0,1.0],
    'act_T':1200, # Number of periods for economy to run in simulation
    'intercept_prev': [0.0,0.0], # Make some initial guesses at linear savings rule intercepts for each state
    'slope_prev': [1.0,1.0], # Make some initial guesses at linear savings rule slopes for each state
    'DampingFac': 0.7, # Weight on the previous saving rule when updating it; at HARK's default of 0.1 the rules cycle and never converge
    'max_loops': 100,  # Maximum number of updates of the saving rule (HARK's default is 20)
    'verbose': True,   # Print the saving rule after each update
    'MrkvInit': 0   # Pick a state to start in (we pick the first state)
}

# The 'interesting' parts of the CobbDouglasMarkovEconomy
KSEconomyDictionary['CapShare']  = 0.36
KSEconomyDictionary['MrkvArray'] = AggMrkvArray

KSEconomy = CobbDouglasMarkovEconomy(agents = [KSAgent], **KSEconomyDictionary) # Combine production and consumption sides into an "Economy"

# %% [markdown]
# We have now populated the $\texttt{KSEconomy}$ with $\texttt{KSAgents}$ defined before. That is basically telling the agents to take the macro state from the $\texttt{KSEconomy}$. 
#
# Now we construct the $\texttt{AggShkDstn}$ that specifies the evolution of the dynamics of the $\texttt{KSEconomy}$.
#
# The structure of the inputs for $\texttt{AggShkDstn}$ follows the same logic as for $\texttt{IncShkDstnInd}$. Now there is only one possible outcome for each aggregate state (the KS aggregate states are very simple), therefore, each aggregate state has only one possible condition which happens with probability 1.

# %% code_folding=[]
# Calibrate the magnitude of the aggregate shocks

Tran_g = 1.01 # Aggregate shock in the good state (Krusell and Smith's z_g)
Tran_b = 0.99 # and the bad state

# The HARK framework allows permanent shocks
Perm_g = Perm_b = 1.0 # KS assume there are no aggregate permanent shocks

# Aggregate shock distribution by state: the probabilities of the outcomes, then the outcomes,
# one row for the aggregate permanent shock and one for the aggregate transitory shock.
# HARK applies the transitory shock to labor, not to total factor productivity, so a shock of
# 1.01 raises output by 1.01**(1-CapShare), about 0.64 percent, not Krusell and Smith's 1 percent.

KSAggShkDstn = [
     DiscreteDistribution(np.array([1.0]), np.array([[Perm_g], [Tran_g]])), # Aggregate good
     DiscreteDistribution(np.array([1.0]), np.array([[Perm_b], [Tran_b]]))  # Aggregate bad
]

KSEconomy.AggShkDstn = KSAggShkDstn

# %% [markdown]
# #### Summing Up
#
# The combined idiosyncratic and aggregate assumptions can be summarized mathematically as follows.
#
# $\forall \{s,s'\}=\{g,b\}\times\{g,b\}$, the following two conditions hold:
#
# $$\underbrace{\pi_{ss'01}}_{p(s \rightarrow s',u \rightarrow e)}+\underbrace{\pi_{ss'00}}_{p(s \rightarrow s', u \rightarrow u)} = \underbrace{\pi_{ss'11}}_{p(s\rightarrow s', e \rightarrow e) }  + \underbrace{\pi_{ss'10}}_{p(s \rightarrow s', e \rightarrow u)} = \underbrace{\pi_{ss'}}_{p(s\rightarrow s')}$$
#
# $$u_s \frac{\pi_{ss'00}}{\pi_{ss'}}+ (1-u_s) \frac{\pi_{ss'10}}{\pi_{ss'}} = u_{s'}$$
#
# These are the conditions in Krusell and Smith's model, where unemployment is serially correlated. The implementation above is simpler: each agent's employment is drawn independently each period, with the unemployment rate $u_s$ of the current aggregate state.

# %% [markdown]
# ### Solving the Model
# Now, we have fully defined all of the elements of the macroeconomy, and we are in position to construct an object that represents the economy and to construct a rational expectations equilibrium.

# %% code_folding=[]
# Construct the economy, make an initial history, then solve 

KSEconomy.give_agent_params() # Makes attributes of the economy, attributes of the agent, and has it build its inputs

KSEconomy.make_AggShkHist() # Make a simulated history of the economy

# Solve macro problem by finding a fixed point for beliefs

KSEconomy.solve() # Solve the economy using the market method. 
# i.e. guess the saving function, and iterate until a fixed point

# %% [markdown]
# Each line above is the aggregate saving rule after one update, $\log A = \text{intercept} + \text{slope} \log M$ for the good and the bad state; the last line is the converged rule. Updating stops when the rule changes by less than HARK's default tolerance, 0.0001.

# %% code_folding=[]
# Plot some key results

print('Aggregate savings as a function of aggregate market resources:')
bottom = 0.1
top = 2 * KSEconomy.kSS
x = np.linspace(bottom, top, 1000, endpoint=True)
y0 = KSEconomy.AFunc[0](x)
y1 = KSEconomy.AFunc[1](x)
plt.plot(x, y0)
plt.plot(x, y1)
plt.xlim([bottom, top])
make_figs('aggregate_savings', True, False, '../../Figures')
plt.show()
plt.clf()

print('Consumption function in the good state, at each gridpoint of aggregate market resources (in general equilibrium):')
m_grid = np.linspace(0,10,200)
for M in KSAgent.Mgrid:
    c_at_this_M = KSAgent.solution[0].cFunc[0](m_grid,M*np.ones_like(m_grid))
    plt.plot(m_grid,c_at_this_M)
make_figs('consumption_function', True, False, '../../Figures')
plt.show()
plt.clf()

print('Savings in the bad state, at each gridpoint of aggregate market resources (in general equilibrium):')
m_grid = np.linspace(0,10,200)
for M in KSAgent.Mgrid:
    s_at_this_M = m_grid-KSAgent.solution[0].cFunc[1](m_grid,M*np.ones_like(m_grid))
    plt.plot(m_grid,s_at_this_M)
make_figs('savings_function', True, False, '../../Figures')
plt.show()

# %% [markdown]
# ### The Wealth Distribution in KS
#
# #### Benchmark Model
#

# %%
sim_wealth = KSEconomy.reap_state['aLvl'][0]


print("The mean of individual wealth is "+ str(sim_wealth.mean()) + ";\n the standard deviation is "
      + str(sim_wealth.std())+";\n the median is " + str(np.median(sim_wealth)) +".")

# %% code_folding=[]
# Get some tools for plotting simulated vs actual wealth distributions
from HARK.utilities import get_lorenz_shares

# The cstwMPC model conveniently has data on the wealth distribution 
# from the U.S. Survey of Consumer Finances
from HARK.Calibration import load_SCF_wealth_weights
SCF_wealth, SCF_weights = load_SCF_wealth_weights()

# %% code_folding=[]
# Construct the Lorenz curves and plot them

pctiles = np.linspace(0.001,0.999,15)
SCF_Lorenz_points = get_lorenz_shares(SCF_wealth,weights=SCF_weights,percentiles=pctiles)
sim_Lorenz_points = get_lorenz_shares(sim_wealth,percentiles=pctiles)

# Plot 
plt.figure(figsize=(5,5))
plt.title('Wealth Distribution')
plt.plot(pctiles,SCF_Lorenz_points,'--k',label='SCF')
plt.plot(pctiles,sim_Lorenz_points,'-b',label='Benchmark KS')
plt.plot(pctiles,pctiles,'g-.',label='45 Degree')
plt.xlabel('Percentile of net worth')
plt.ylabel('Cumulative share of wealth')
plt.legend(loc=2)
plt.ylim([0,1])
make_figs('wealth_distribution_1', True, False, '../../Figures')
plt.show()

# %%
# Calculate a measure of the difference between the simulated and empirical distributions
lorenz_distance = np.sqrt(np.sum((SCF_Lorenz_points - sim_Lorenz_points)**2))
print("The Euclidean distance between simulated wealth distribution and the estimates from the SCF data is "+str(lorenz_distance) )

# %% [markdown]
# #### Heterogeneous Time Preference Rates
#
# As the figures show, the distribution of wealth that the baseline KS model produces is very far from matching the empirical degree of inequality in the US data.
#
# This could matter for macroeconomic purposes.  For example, the SCF data indicate that many agents are concentrated at low values of wealth where the MPC is very large.  We might expect, therefore, that a fiscal policy "stimulus" that gives a fixed amount of money to every agent would have a large effect on the consumption of the low-wealth households who have a high Marginal Propensity to Consume.
#
# KS attempt to address this problem by assuming that an individual agent's time preference rate can change over time.
#
# The rationale is that this represents a generational transition: The "agent" is really a "dynasty" and the time preference rate of the "child" dynast may differ from that of the "parent."
#
# Specifically, KS assume that $\beta$ can take on three values, 0.9858, 0.9894, and 0.9930, and that the transition probabilities are such that 
# - The invariant distribution for $\beta$’s has 80 percent of the population at the middle $\beta$ and 10 percent at each of the other $\beta$’s.
# - Immediate transitions between the extreme values of $\beta$ occur with probability zero. 
# - The average duration of the highest and lowest $\beta$’s is 50 years. 
#
# The HARK toolkit is not natively set up to accommodate stochastic time preference factors (though an extension to accommodate this would be easy).  
#
# Here, instead, we assume that different agents have different values of $\beta$ that are uniformly distributed over some range. We approximate the uniform distribution by three points.  The agents are heterogeneous _ex ante_ (and permanently).

# %% code_folding=[]
# Construct the distribution of types
from HARK.distributions import Uniform


# Specify the distribution of the discount factor
num_types = 3              # number of types we want;
DiscFac_mean   = 0.9858    # center of beta distribution 
DiscFac_spread = 0.0085    # spread of beta distribution
DiscFac_dstn = Uniform(bot=DiscFac_mean-DiscFac_spread, top=DiscFac_mean+DiscFac_spread).discretize(N=num_types).atoms[0]

BaselineType = deepcopy(KSAgent)

MyTypes = [] # initialize an empty list to hold our consumer types
for nn in range(len(DiscFac_dstn)):
    # Now create the types, and append them to the list MyTypes
    NewType = deepcopy(BaselineType)
    NewType.assign_parameters(DiscFac=DiscFac_dstn[nn], seed=nn) # give each consumer type a different RNG seed
    NewType.reset_rng()
    MyTypes.append(NewType)

# %% code_folding=[]
# Put all agents into the economy
KSEconomy_sim = CobbDouglasMarkovEconomy(agents = MyTypes, **KSEconomyDictionary) 
KSEconomy_sim.AggShkDstn = KSAggShkDstn # Agg shocks are the same as defined earlier

KSEconomy_sim.give_agent_params() # Makes attributes of the economy, attributes of the agents

KSEconomy_sim.make_AggShkHist() # Make a simulated prehistory of the economy
KSEconomy_sim.solve()          # Solve macro problem by getting a fixed point dynamic rule

# %% code_folding=[]
# Get the level of end-of-period assets a for all types of consumers
aLvl_all = np.concatenate([KSEconomy_sim.reap_state['aLvl'][i] for i in range(len(MyTypes))])

K_per_L = np.mean(aLvl_all)  # mean wealth is capital per unit of labor, since mean labor supply is 1
print('Capital per unit of labor (mean wealth) is ' + str(K_per_L) + ';\n the capital-to-output ratio, (K/L)^(1-CapShare), is '
      + str(K_per_L**(1 - KSEconomyDictionary['CapShare'])) + ' (quarterly).')

# %% code_folding=[]
# Plot the distribution of wealth across all agent types
sim_3beta_wealth = aLvl_all
pctiles = np.linspace(0.001,0.999,15)
sim_Lorenz_points = get_lorenz_shares(sim_wealth,percentiles=pctiles)
SCF_Lorenz_points = get_lorenz_shares(SCF_wealth,weights=SCF_weights,percentiles=pctiles)
sim_3beta_Lorenz_points = get_lorenz_shares(sim_3beta_wealth,percentiles=pctiles)

## Plot
plt.figure(figsize=(5,5))
plt.title('Wealth Distribution')
plt.plot(pctiles,SCF_Lorenz_points,'--k',label='SCF')
plt.plot(pctiles,sim_Lorenz_points,'-b',label='Benchmark KS')
plt.plot(pctiles,sim_3beta_Lorenz_points,'-*r',label='3 Types')
plt.plot(pctiles,pctiles,'g-.',label='45 Degree')
plt.xlabel('Percentile of net worth')
plt.ylabel('Cumulative share of wealth')
plt.legend(loc=2)
plt.ylim([0,1])
make_figs('wealth_distribution_2', True, False, '../../Figures')
plt.show()

# %% code_folding=[]
# The mean and highest levels of wealth for the three types of consumer, and the top of the asset grid
print('Mean wealth by type:    ' + str([round(float(np.mean(KSEconomy_sim.reap_state['aLvl'][i])), 2) for i in range(3)]))
print('Highest wealth by type: ' + str([round(float(np.max(KSEconomy_sim.reap_state['aLvl'][i])), 2) for i in range(3)]))
print('Top of the asset grid:  ' + str(KSAgentDictionary['aXtraMax']))

# %% code_folding=[]
# Plot the distribution of wealth 
for i in range(len(MyTypes)):
    if i<=2:
        plt.hist(np.log(KSEconomy_sim.reap_state['aLvl'][i])\
                 ,label=r'$\beta$='+str(round(DiscFac_dstn[i],4))\
                 ,bins=np.arange(-2.,np.log(max(aLvl_all)),0.05))
        plt.yticks([])
plt.legend(loc=2)
plt.title('Log Wealth Distribution of 3 Types')
make_figs('log_wealth_3_types', True, False, '../../Figures')
plt.show()

# %% code_folding=[]
# Distribution of wealth in original model with one type
plt.hist(np.log(sim_wealth),bins=np.arange(-2.,np.log(max(aLvl_all)),0.05))
plt.yticks([])
plt.title('Log Wealth Distribution of Original Model with One Type')
make_figs('log_wealth_1', True, False, '../../Figures')
plt.show()

# %% [markdown]
# ### Target Wealth is Nonlinear in Time Preference Rate
#
# Note the nonlinear relationship between wealth and time preference in the economy with three types.  Although the three groups are uniformly spaced in $\beta$ values, there is a lot of overlap in the distribution of wealth of the two impatient types, who are both separated from the most patient type by a large gap.  
#
# A model of buffer stock saving that has simplified enough to be [tractable](https://llorracc.github.io/TractableBufferStock/) yields some insight.  If $\sigma$ is the probability of becoming unemployed (the model's measure of income risk), $r$ is the interest rate, and $\theta$ is the time preference rate, then for an 'impatient' consumer (for whom $\theta > r$), in the logarithmic utility case an approximate formula for the target level of wealth is:
#
# <!-- Search for 'an approximation to target market resources' and note that a=m-1, and \gamma=0 -->
#
# \begin{eqnarray}
#  a & \approx & \left(\frac{1}{ \theta(1+(\theta-r)/\sigma)-r}\right)
# \end{eqnarray}
#
# Conceptually, this reflects the fact that the only reason any of these agents holds positive wealth is the precautionary motive.  (If there is no uncertainty, $\sigma=0$ and thus $a=0$).  
#
# For positive uncertainty $\sigma>0$, as the degree of impatience (given by $\theta-r$) approaches zero, the target level of wealth approaches infinity.  
#
# A plot of $a$ as a function of $\theta$ for a particular parameterization is shown below.

# %% code_folding=[]
# Plot target wealth as a function of time preference rate for calibrated tractable model
fig = plt.figure()
ax  = plt.axes()
sigma = 0.01
r = 0.02
theta = np.linspace(0.023,0.10,100)
plt.plot(theta,1/(theta*(1+(theta-r)/sigma)-r))
plt.xlabel(r'$\theta$')
plt.ylabel('Target wealth')
make_figs('target_wealth', True, False, '../../Figures')
plt.show()

# %% [markdown]
# ## New and Improved Krusell-Smith Model
#
# The figures above were generated from a model that is very similar to, but not exactly like, the model presented in Krusell & Smith (1998), using tools that were already in HARK and could be adapted for this purpose.  It differs from the KS model in three ways. Individual unemployment is drawn independently each period instead of being serially correlated. The aggregate shock multiplies labor instead of total factor productivity, so a shock of 1.01 raises output by about 0.64 percent instead of 1 percent. And because each employed agent's labor is scaled by the inverse of the employment rate, aggregate labor does not fall in bad times.
#
# More recently, we have added a model to HARK that exactly replicates the Krusell-Smith model (without dynastic discount factor heterogeneity).  In the cells below, we present a basic example of using this model. The default parameters are taken directly from Krusell & Smith (1998) and their results are replicated almost exactly.

# %%
# Import Krusell-Smith model
from HARK.ConsumptionSaving.ConsAggShockModel import KrusellSmithType, KrusellSmithEconomy
from time import time
from scipy.stats import linregress

# %%
# HARK 0.16.0 through 0.17.2 solve each round of the Krusell-Smith economy with the agents'
# first beliefs about aggregate saving instead of their updated ones
# (https://github.com/econ-ark/HARK/issues/1928). Rebuilding the agents' expectations
# from their current beliefs before each solve corrects this; once HARK is fixed, it is harmless.
class KrusellSmithAgent(KrusellSmithType):
    def pre_solve(self):
        self.construct("transition_arrays", "ProbArray", "mNextArray", "MnextArray", "RnextArray")
        super().pre_solve()

# Make default KS agent type and economy.  DampingFac is the weight on the previous saving
# rule when updating it: with HARK's default of 0.1 the updates cycle and never converge.
KStype = KrusellSmithAgent(seed=0)
KSeconomy = KrusellSmithEconomy(agents=[KStype], DampingFac=0.7)
KSeconomy.make_Mrkv_history()
KSeconomy.give_agent_params()

# %%
# Solve the Krusell-Smith economy
t0 = time()
print("Now solving for the equilibrium of the Krusell-Smith (1998) model.  This might take a few minutes...")
KSeconomy.solve()
t1 = time()
print('Solving the Krusell-Smith model took ' + str(t1-t0) + ' seconds.')

# %%
# Plot the consumption function for each discrete state
state_names = ['bad economy, unemployed', 'bad economy, employed',
               'good economy, unemployed', 'good economy, employed']

for j in range(4):
    plt.xlabel(r'Idiosyncratic market resources $m$')
    plt.ylabel(r'Consumption $c$')
    plt.title('Consumption function by aggregate market resources: ' + state_names[j])
    plot_funcs(KStype.solution[0].cFunc[j].xInterpolators, 0., 50.)

# %%
# Extract history of aggregate capital and run a serial autoregression
mystr = lambda x : '{:.4f}'.format(x)
mystr2 = lambda x : '{:.7f}'.format(x)
K_hist = np.array(KSeconomy.history['Aprev'])[KSeconomy.T_discard:]
Mrkv_hist = KSeconomy.MrkvNow_hist[KSeconomy.T_discard:]
bad = Mrkv_hist[:-1] == 0
good = Mrkv_hist[:-1] == 1
logK_t = np.log(K_hist[:-1])
logK_tp1 = np.log(K_hist[1:])
results_bad = linregress(logK_t[bad], logK_tp1[bad])
results_good = linregress(logK_t[good], logK_tp1[good])
print('')
print('Equilibrium dynamics of aggregate capital:')
print("Bad state:  log k' = " + mystr(results_bad[1]) + ' + ' + mystr(results_bad[0]) + ' log k (r-sq = ' +  mystr2(results_bad[2]**2) + ')')
print("Good state: log k' = " + mystr(results_good[1]) + ' + ' + mystr(results_good[0]) + ' log k (r-sq = ' +  mystr2(results_good[2]**2) + ')')
print('')
print("Krusell & Smith's published results (p877):")
print("Bad state:  log k' = 0.085 + 0.965 log k (r-sq = 0.999998)")
print("Good state: log k' = 0.095 + 0.962 log k (r-sq = 0.999998)")

# %%
