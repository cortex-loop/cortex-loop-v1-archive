# RLdim-mvpa-model Math Extraction

This document extracts the relevant task factorization, model math, and neural-analysis math from the external repository [`brain-machine-intelligence/RLdim-mvpa-model`](https://github.com/brain-machine-intelligence/RLdim-mvpa-model).

It is a critique-support summary, not Cortex authority.

## Quick Navigation

- If you want the task/environment factorization, read Section 2.
- If you want the reinforcement-learning and arbitration math, read Section 3.
- If you want the neural geometry / MVPA math, read Section 4.
- If you want the honest limits of the extraction, read Section 5.
- If you want the exact external source files used, read Section 6.

## 1. Provenance And Scope

### What this extraction is based on

Observed:

- The repo is code-first, not manuscript-first.
- The only first-party high-level exposition I found is [`README.md`](https://raw.githubusercontent.com/brain-machine-intelligence/RLdim-mvpa-model/main/README.md).
- The math-bearing sources are MATLAB files under:
  - [`functions/analysis_simulation/`](https://github.com/brain-machine-intelligence/RLdim-mvpa-model/tree/main/functions/analysis_simulation)
  - [`functions/analysis_neural_data/`](https://github.com/brain-machine-intelligence/RLdim-mvpa-model/tree/main/functions/analysis_neural_data)

Observed:

- I did not find first-party `.tex` manuscript sources in this repo.
- The `.tex` files that do exist are vendored dependencies under `packages/spm12/` and are unrelated to the repo's RL/MVPA model description.

Consequence:

- This document is a code-derived extraction.
- Where the repo comments are explicit, I mark the claim `Observed`.
- Where the repo structure strongly suggests a mathematical reading but does not state it directly, I mark the claim `Inferred`.

### External files used for this extraction

- [`README.md`](https://raw.githubusercontent.com/brain-machine-intelligence/RLdim-mvpa-model/main/README.md)
- [`functions/analysis_simulation/BATCH_ORI_FULL.m`](https://raw.githubusercontent.com/brain-machine-intelligence/RLdim-mvpa-model/main/functions/analysis_simulation/BATCH_ORI_FULL.m)
- [`functions/analysis_simulation/ArbBat_Ori.m`](https://raw.githubusercontent.com/brain-machine-intelligence/RLdim-mvpa-model/main/functions/analysis_simulation/ArbBat_Ori.m)
- [`functions/analysis_simulation/eval_ArbitrationRL3c.m`](https://raw.githubusercontent.com/brain-machine-intelligence/RLdim-mvpa-model/main/functions/analysis_simulation/eval_ArbitrationRL3c.m)
- [`functions/analysis_simulation/Model_Map_Init2.m`](https://raw.githubusercontent.com/brain-machine-intelligence/RLdim-mvpa-model/main/functions/analysis_simulation/Model_Map_Init2.m)
- [`functions/analysis_simulation/Model_RL_Init.m`](https://raw.githubusercontent.com/brain-machine-intelligence/RLdim-mvpa-model/main/functions/analysis_simulation/Model_RL_Init.m)
- [`functions/analysis_simulation/Model_RL2.m`](https://raw.githubusercontent.com/brain-machine-intelligence/RLdim-mvpa-model/main/functions/analysis_simulation/Model_RL2.m)
- [`functions/analysis_simulation/Bayesian_Arbitration_Init.m`](https://raw.githubusercontent.com/brain-machine-intelligence/RLdim-mvpa-model/main/functions/analysis_simulation/Bayesian_Arbitration_Init.m)
- [`functions/analysis_simulation/Bayesian_Arbitration_v4.m`](https://raw.githubusercontent.com/brain-machine-intelligence/RLdim-mvpa-model/main/functions/analysis_simulation/Bayesian_Arbitration_v4.m)
- [`functions/analysis_neural_data/ana_shattering.m`](https://raw.githubusercontent.com/brain-machine-intelligence/RLdim-mvpa-model/main/functions/analysis_neural_data/ana_shattering.m)
- [`functions/analysis_neural_data/linear_shattering.m`](https://raw.githubusercontent.com/brain-machine-intelligence/RLdim-mvpa-model/main/functions/analysis_neural_data/linear_shattering.m)
- [`functions/analysis_neural_data/ana_ccgp.m`](https://raw.githubusercontent.com/brain-machine-intelligence/RLdim-mvpa-model/main/functions/analysis_neural_data/ana_ccgp.m)

## 2. Task And Environment Factorization

### 2.1 Core task structure

Observed from the README:

- The task is a sequential two-choice Markov decision task.
- Each trial starts in an initial state `S1`.
- The participant makes two sequential choices.
- Reward is obtained in the terminal stage.
- The task varies by:
  - goal context
  - uncertainty context

Observed from `Model_Map_Init2.m`:

- The main task map used in this repo is `sangwan2012b` / `sangwan2012c`.
- The state space has:
  - `N_state = 9`
  - `N_action = 2`
  - `N_transition = 3`
- The nonterminal structure is:
  - one initial state
  - four second-stage states
  - four terminal states
- Terminal states are `6:9`.

An honest compact factorization is:

\[
\mathcal{S} = \{1,\dots,9\}, \quad \mathcal{A} = \{L,R\}, \quad H = 2 \text{ choices per trial}
\]

with terminal set:

\[
\mathcal{S}_{\mathrm{term}} = \{6,7,8,9\}.
\]

### 2.2 Transition factorization

Observed:

- `Model_Map_Init2.m` builds a task-specific transition kernel `T(s,a,s')`.
- In `sangwan2012c`, connectivity is stored explicitly in `connection_info`.
- A trial/block-level probability vector `prob_seed_mat` is then assigned to the two reachable next states for each state-action pair.

So the operational transition model is:

\[
P(s_{t+1}\mid s_t, a_t, c_t)
\]

where `c_t` is the current block/context configuration.

Observed:

- In `eval_ArbitrationRL3c.m`, the block conditions set:
  - `[0.9, 0.1]` for block conditions `1` and `4`
  - `[0.5, 0.5]` for block conditions `2` and `3`

So uncertainty is operationalized as transition concentration:

\[
\text{low uncertainty} \Rightarrow [0.9,0.1], \qquad
\text{high uncertainty} \Rightarrow [0.5,0.5].
\]

### 2.3 Reward and goal factorization

Observed:

- The base terminal reward vector is initialized as:

\[
r = [40, 20, 10, 0]
\]

for terminal states `6:9`.

Observed:

- `Model_Map_Init2.m` stores:
  - `goal_state_index = [6, 7, 8]`
  - `goal_condition_G`
  - `goal_condition_H`

Inferred:

- The environment factorization is not just a plain reward vector.
- It is a reward vector plus a goal-condition rule over subsets of terminal states.
- The README describes this as a goal-context manipulation:
  - specific goal condition
  - flexible goal condition

The honest task factorization is therefore:

\[
R_t = R(s_{t,\mathrm{term}}, g_t)
\]

where:

- `s_{t,\mathrm{term}}` is the reached terminal state
- `g_t` is the active goal context / goal label

Observed:

- The code carries goal annotations into the neural regressors and logging.
- Goal labels are part of the per-trial metadata used in the neural analysis.

### 2.4 Full trial-level factorization

An honest compact trial factorization, combining the explicit code and README description, is:

\[
(\text{goal context}, \text{uncertainty context}) \to
P(s_{t+1}\mid s_t,a_t,c_t), \; R(s_{\mathrm{term}}, g_t)
\]

with:

- a fixed two-stage choice structure
- context-controlled transition uncertainty
- goal-conditioned reward evaluation at terminal states

## 3. RL And Arbitration Math

## 3.1 High-level factorization

Observed from `eval_ArbitrationRL3c.m`:

- The repo instantiates:
  - one model-based learner `state_fwd`
  - one model-free learner `state_sarsa`
  - one arbitrator `myArbitrator`

The clean factorization is:

\[
\text{Environment} + \text{MB learner} + \text{MF learner} + \text{Arbitrator}.
\]

More explicitly:

\[
Q^{\mathrm{MB}}_t,\; Q^{\mathrm{MF}}_t,\; p^{\mathrm{MB}}_t,\; p^{\mathrm{MF}}_t,\; Q^{\mathrm{arb}}_t.
\]

## 3.2 Parameterization used in fitting / simulation

Observed from `BATCH_ORI_FULL.m` and `eval_ArbitrationRL3c.m`:

For the standard six-parameter fit:

\[
\theta =
(\epsilon_{\mathrm{MB}},\; \alpha_{\mathrm{MF\;PE}},\; A_{12},\; A_{21},\; \tau,\; \alpha)
\]

where:

- `param_in(1)` controls the MB zero-PE tolerance
- `param_in(2)` controls the MF absolute-PE estimator learning rate
- `param_in(3)` sets `A_12`
- `param_in(4)` sets `A_21`
- `param_in(5)` is the softmax / inverse-temperature parameter shared across controllers
- `param_in(6)` is the shared learning rate for SARSA and forward learning

Observed:

- Some eight-parameter variants also let high-uncertainty `tau` and `alpha` differ from low-uncertainty `tau` and `alpha`.

### 3.3 Model-free learner: SARSA

Observed from `Model_RL2.m`:

The SARSA update is standard.

For nonterminal `s'`:

\[
\delta^{\mathrm{RPE}}_t
= r_t + \gamma Q^{\mathrm{MF}}(s_{t+1}, a_{t+1}) - Q^{\mathrm{MF}}(s_t, a_t)
\]

and for terminal `s'`:

\[
\delta^{\mathrm{RPE}}_t
= r_t - Q^{\mathrm{MF}}(s_t, a_t).
\]

Then:

\[
Q^{\mathrm{MF}}(s_t,a_t)
\leftarrow
Q^{\mathrm{MF}}(s_t,a_t) + \alpha \, \delta^{\mathrm{RPE}}_t.
\]

Observed:

- `gamma` is fixed to `1.0`.
- Action choice is softmax over `Q`.

### 3.4 Model-based learner: transition learning + forward value

Observed from `Model_RL2.m`:

The forward learner maintains a transition model:

\[
T(s,a,s').
\]

Transition surprise is defined as:

\[
\delta^{\mathrm{SPE}}_t = 1 - T(s_t, a_t, s_{t+1}).
\]

Then the visited transition is updated upward:

\[
T(s_t,a_t,s_{t+1})
\leftarrow
T(s_t,a_t,s_{t+1}) + \alpha \, \delta^{\mathrm{SPE}}_t
\]

and the unvisited outgoing transitions are multiplicatively shrunk:

\[
T(s_t,a_t,j)
\leftarrow
T(s_t,a_t,j)(1-\alpha), \qquad j \neq s_{t+1}.
\]

Observed:

- This keeps the outgoing transition row normalized.

The forward Q-value is then recomputed as an expected next-state value:

\[
Q^{\mathrm{MB}}(s_t,a_t)
=
\sum_j T(s_t,a_t,j)\left(r(j) + \max_{a'} Q^{\mathrm{MB}}(j,a')\right).
\]

This is a one-step forward expectation over the learned transition model.

### 3.5 Arbitration: reliability signals

Observed from `Bayesian_Arbitration_Init.m` and `Bayesian_Arbitration_v4.m`:

- The arbitrator uses `K = 3` PE bins:
  - negative
  - near-zero
  - positive
- The MB side (`m1`) tracks binned SPE history.
- The MF side (`m2`) does not use a parallel full Bayesian PE-history model in the current code.
- Instead, it uses an absolute-RPE estimator and converts it into a heuristic reliability term.

This asymmetry matters.

### 3.6 MB-side reliability math

Observed:

- SPE samples are binned using thresholds:

\[
\text{thr}_{\mathrm{MB}} = \epsilon_{\mathrm{MB}}[-1, 1].
\]

- A PE-history matrix is shifted over time.
- Discounting is currently disabled by setting the discount vector to all ones.
- Discounted counts are computed as:

\[
n_k = \sum_{\tau} \mathbf{1}\{\text{PE at lag }\tau \in k\}.
\]

Observed from the code:

Posterior mean is computed as:

\[
\mu_k = \frac{1 + n_k}{K + \sum_j n_j}.
\]

Posterior variance is computed as:

\[
\sigma_k^2

=
\frac{(1+n_k)}{(K+\sum_j n_j)^2}
\cdot
\frac{K + \sum_{j \neq k} n_j - 1}{K + \sum_j n_j + 1}.
\]

The reliability-like score is inverse Fano:

\[
\mathrm{invFano}_k = \frac{\mu_k}{\sigma_k^2}.
\]

Observed:

- The code then weights the three bins using:

\[
w = [-0.2,\; 0.7,\; -0.2]^\top
\]

to emphasize the zero-PE bin.

So the MB reliability input is effectively:

\[
u_{\mathrm{MB}} = w^\top \mathrm{invFano}^{\mathrm{MB}}.
\]

### 3.7 MF-side reliability math

Observed:

- The current code does not use a symmetric Bayesian PE history for the MF learner.
- Instead it keeps a scalar running estimator named like an absolute-PE term.

Observed:

- The commented line suggests the intended update may once have been:

\[
\hat e_t
\leftarrow
\hat e_{t-1}
+
\alpha_e \left(|\delta^{\mathrm{RPE}}_t| - \hat e_{t-1}\right)
\]

- But the live code actually updates it using the raw RPE, not the absolute value:

\[
\hat e_t
\leftarrow
\hat e_{t-1}
+
\alpha_e \left(\delta^{\mathrm{RPE}}_t - \hat e_{t-1}\right).
\]

Observed:

- The resulting “inverse Fano” proxy is then hard-coded as:

\[
\mathrm{invFano}^{\mathrm{MF}}
=
\begin{bmatrix}
0 \\
(40 - \hat e_t)/40 \\
0
\end{bmatrix}.
\]

This is not a full Bayesian analogue of the MB side.
It is a heuristic reliability surrogate.

It is also slightly name-misaligned with the code variable `m2_absPEestimate`, because the live update line is not actually taking the absolute value.

That is an important honesty point for any later critique.

### 3.8 Dynamic arbitration

Observed from `Bayesian_Arbitration_v4.m`:

The model computes switching rates:

\[
\beta_t = \mathrm{rate}_{12}
= \frac{A_{12}}{1 + \exp(B_{12} \cdot u_{\mathrm{MB}})}
\]

\[
\alpha_t = \mathrm{rate}_{21}
= \frac{A_{21}}{1 + \exp(B_{21} \cdot u_{\mathrm{MF}})}
\]

where:

- `12` means MB to MF
- `21` means MF to MB

Observed:

- The code then defines:

\[
\Tau_t = \frac{1}{\alpha_t + \beta_t}
\]

\[
p^{\mathrm{MB}}_{\infty,t} = \alpha_t \Tau_t
\]

and updates the MB arbitration weight continuously:

\[
p^{\mathrm{MB}}_t
=
p^{\mathrm{MB}}_{\infty,t}

+
\left(p^{\mathrm{MB}}_{t-1} - p^{\mathrm{MB}}_{\infty,t}\right)
\exp\!\left(-\frac{\Delta t}{\Tau_t}\right).
\]

Then:

\[
p^{\mathrm{MF}}_t = 1 - p^{\mathrm{MB}}_t.
\]

This is the main arbitration dynamic in the code.

### 3.9 Q integration and action choice

Observed:

The arbitrator combines MB and MF Q-values as:

\[
Q^{\mathrm{arb}}
=
\left(
(p^{\mathrm{MB}} Q^{\mathrm{MB}})^p
+
(p^{\mathrm{MF}} Q^{\mathrm{MF}})^p
\right)^{1/p}.
\]

Observed:

- The default code uses `p = 1`.
- So the default integration is just weighted expectation:

\[
Q^{\mathrm{arb}}
=
p^{\mathrm{MB}} Q^{\mathrm{MB}}
+
p^{\mathrm{MF}} Q^{\mathrm{MF}}.
\]

Action probability is then softmax:

\[
P(a \mid s)
=
\frac{\exp(\tau Q^{\mathrm{arb}}(s,a))}
{\sum_{a'} \exp(\tau Q^{\mathrm{arb}}(s,a'))}.
\]

### 3.10 What is mathematically explicit vs implicit

Observed:

- The task graph, reward seeds, transition kernels, SARSA update, forward model update, and arbitration update are explicit in code.

Observed:

- The repo also emits many model-derived regressors:
  - SPE
  - RPE
  - MB/MF uncertainty
  - MB/MF means
  - MB/MF inverse Fano
  - MB/MF weights
  - Q-values
  - transition rates

Inferred:

- The intended computational story is “arbitration between model-based and model-free control under goal and uncertainty context,” but the mathematical object is better described as:
  - one explicit MB learner
  - one explicit MF learner
  - one asymmetric reliability arbitration layer
  - one decoding pipeline that asks whether goal/uncertainty structure is linearly separable in BOLD patterns

## 4. Neural Geometry / MVPA Math

### 4.1 Pattern object

Observed from the README and code:

- The core neural object is a multi-voxel pattern matrix:

\[
X \in \mathbb{R}^{V \times T}
\]

where:

- `V` = number of voxels in the ROI
- `T` = sampled event/trial timepoints after event extraction

The repo describes this as:

- `N_voxel x N_event x N_trial` before flattening into the decoding stage
- then pattern matrices and label vectors are passed into the linear classifiers

### 4.2 Label factorization

Observed:

- The decoding analyses are label-driven.
- Labels are created from task variables such as:
  - goal
  - uncertainty
  - mixed goal × uncertainty labels

Observed from the wrappers:

- `ana_shattering.m` can use labels like `Goal(6,7,8)xUC`
- `ana_ccgp.m` uses one variable as the decoded target and another as the cross-condition split (`CClabel`)

### 4.3 Shattering dimensionality

Observed from the README:

- Shattering dimensionality is operationalized by averaging test accuracies of all relevant linear SVMs.
- Chance level is `0.5`.

Observed from `linear_shattering.m`:

For a chosen subset of `m` classes out of `c` total classes:

1. Enumerate binary labelings of the chosen classes.
2. Remove degenerate labelings and collapse complements.
3. For each valid binary partition:
   - undersample to balance classes
   - train linear SVMs
   - evaluate held-out accuracy
4. Aggregate the accuracies.

The number of nontrivial binary partitions up to complement symmetry is:

\[
\frac{2^m - 2}{2}.
\]

So the code is measuring an operational separability score over all binary partitions, not a closed-form latent dimension.

### 4.4 CCGP

Observed from the README:

- CCGP is used to test whether a representation of variable `B` generalizes across conditions of variable `A`.

Observed from `ana_ccgp.m` and `linear_shattering.m`:

- The code uses a cross-condition label `CClabel`.
- For each held-out run and held-out cross-condition:
  - train on one condition set
  - test on the held-out condition
- Then average the resulting classification accuracies.

So the operational CCGP object is:

\[
\mathrm{CCGP}(B \mid A)
=
\text{mean test accuracy when training to decode } B \text{ in one condition of } A \text{ and testing in another.}
\]

### 4.5 What the neural math is, exactly

Observed:

- The neural side is not a symbolic geometry derivation.
- It is a decoding-based operational geometry analysis.

That means:

- SD is implemented as average separability over valid binary partitions.
- CCGP is implemented as cross-condition generalization accuracy.
- The geometry is therefore empirical and classifier-defined, not theorem-defined inside this repo.

## 5. Honest Limits Of This Extraction

### 5.1 What is explicit

Observed:

- The environment graph
- Transition uncertainty manipulation
- Base reward vector
- SARSA update
- Forward model update
- Arbitration update
- Regressor definitions
- SD and CCGP procedures

### 5.2 What is only partially explicit

Inferred:

- The mapping between the block-condition labels `G`, `G'`, `H`, `H'` and the verbal “specific goal / flexible goal × low / high uncertainty” description is strongly suggested by README wording and variable names, but not fully spelled out in the code comments I inspected.

Observed:

- The MB side uses a more explicitly Bayesian reliability update than the MF side.
- The MF side uses a heuristic absolute-RPE estimate rather than a symmetric Bayesian PE-history update.

This is a real asymmetry in the implemented math.

### 5.3 What is not present in the repo

Observed:

- No first-party manuscript LaTeX source
- No theorem/proof document
- No full symbolic derivation of the arbitration model
- No first-party document that unifies the RL model and the neural geometry analysis into one formal generative theory

That means the honest statement is:

- this repo contains operational model math and analysis math
- it does not contain a full formal mathematical treatment of the whole paper claim

### 5.4 What another agent should critique first

If another agent critiques this repo, the highest-value questions are:

1. Is the task factorization cleanly recoverable from code alone, or does it still depend too much on paper knowledge?
2. Is the arbitrator mathematically coherent as an asymmetric MB/MF reliability combiner, or is it mixing a Bayesian MB reliability with a heuristic MF reliability in a way that should be called out?
3. Is the “inverse Fano” language fully justified by the MF implementation, or only by the MB implementation?
4. Does the neural side really measure “dimension” in a principled way, or only classifier separability over partition families?
5. Is the CCGP implementation faithful to the intended abstraction/generalization claim?

## 6. Minimal File Map For Another Agent

If another agent wants the smallest high-value read order:

1. [`README.md`](https://raw.githubusercontent.com/brain-machine-intelligence/RLdim-mvpa-model/main/README.md)
2. [`functions/analysis_simulation/eval_ArbitrationRL3c.m`](https://raw.githubusercontent.com/brain-machine-intelligence/RLdim-mvpa-model/main/functions/analysis_simulation/eval_ArbitrationRL3c.m)
3. [`functions/analysis_simulation/Bayesian_Arbitration_v4.m`](https://raw.githubusercontent.com/brain-machine-intelligence/RLdim-mvpa-model/main/functions/analysis_simulation/Bayesian_Arbitration_v4.m)
4. [`functions/analysis_simulation/Model_RL2.m`](https://raw.githubusercontent.com/brain-machine-intelligence/RLdim-mvpa-model/main/functions/analysis_simulation/Model_RL2.m)
5. [`functions/analysis_simulation/Model_Map_Init2.m`](https://raw.githubusercontent.com/brain-machine-intelligence/RLdim-mvpa-model/main/functions/analysis_simulation/Model_Map_Init2.m)
6. [`functions/analysis_neural_data/linear_shattering.m`](https://raw.githubusercontent.com/brain-machine-intelligence/RLdim-mvpa-model/main/functions/analysis_neural_data/linear_shattering.m)
7. [`functions/analysis_neural_data/ana_ccgp.m`](https://raw.githubusercontent.com/brain-machine-intelligence/RLdim-mvpa-model/main/functions/analysis_neural_data/ana_ccgp.m)

If another agent only needs the model math, stop after item 5.
If another agent only needs the neural geometry math, start from item 6.
