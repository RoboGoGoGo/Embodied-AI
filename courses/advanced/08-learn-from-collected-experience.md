# 8. Learn from Previously Collected Robot Experience

Fit IQL value, critic and policy objectives while auditing dataset support and evaluation exposure.

**Course:** Embodied AI Advanced. **Week:** 8 of 16. **Level:** Advanced. **Format:** Derivation, numerical checks, CPU lab and research discussion.

## What you will learn

- Explain why value maximization over unsupported actions can fail.
- Derive expectile regression and advantage-weighted behavior fitting.
- Compare offline learning with behavior cloning under fixed data access.

## The idea

![IQL uses dataset action values during fitting; coverage and function approximation still limit generalization.](../../assets/advanced/diagrams/08-mechanism.png)

*Mechanism diagram: IQL uses dataset action values during fitting; coverage and function approximation still limit generalization.*

### Offline experience is a constraint on knowledge

A robot dataset contains successful reaches and failed pushes, but no action that opens a particular cupboard. An offline learner cannot assume a critic is accurate for every action the policy can output. Maximizing over poorly supported actions can select optimistic model errors. Larger neural networks do not manufacture missing causal evidence. Describe the behavior policies, coverage, failures and action semantics before choosing an offline objective.

For transitions in a fixed dataset, IQL avoids querying newly sampled policy actions in its value-fitting step. It fits an upper expectile of dataset action values. With residual delta = Q(s,a) − V(s), the asymmetric squared loss is

$$
\mathcal L_V=\mathbb E_D\left[|\tau-\mathbf 1(\delta<0)|\delta^2\right],\qquad 0<\tau<1.
$$

Positive residuals receive weight tau, negative residuals weight 1 − tau. At tau above one half, underprediction is penalized more strongly, shifting the fitted value upward within the action distribution represented by the data. An expectile is not a quantile: it uses squared residual magnitude, so outliers influence it differently.

### Back up values and extract a policy

The critic target backs up the learned next-state value. The policy then fits dataset actions weighted by estimated advantage:

$$
\mathcal L_Q=\mathbb E_D[(Q(s,a)-[r+\gamma(1-d)V(s')])^2],
$$

$$
\mathcal L_\pi=-\mathbb E_D\left[\min(w_{\max},\exp(\beta[Q(s,a)-V(s)]))\log\pi_\theta(a\mid s)\right].
$$

Detach the advantage weights during policy fitting. A cap prevents a few large exponentials from dominating every batch. Tau, beta and the cap are algorithm choices; selecting them on final test success consumes test information. The reference uses two critics and slowly updated target critics in its value/weight estimates, following a common stabilized teaching formulation.

An alternative conservative-value family penalizes high values on candidate actions relative to dataset actions. Such penalties depend on action proposals, normalization and coefficient choices. The lesson discusses this comparison but the supplied executable trainer implements IQL, not a claimed full CQL reproduction. Implementing a conservative penalty is an assessed extension requiring its own checks.

### Audit the dataset and behavior baseline

The authored CPU dataset uses noisy proportional reaches in the same scalar-integrator plant as PPO and SAC. It has 40 episodes of 16 transitions, with complete terminal labels. No new environment interactions are used for optimization. Fresh evaluation still requires interaction and is counted separately. The dataset is synthetic task supervision, not an unsupervised or demonstration-free robot claim.

A fair behavior-cloning baseline uses the same input normalization, actor family and dataset access. Offline policy improvement should be evaluated against that trained baseline and the behavior distribution, not only against a randomly initialized actor. The reference preserves initial/trained IQL measurements; producing the full BC control is part of the assignment. State that distinction when reporting the provided results.

### Relabel a goal only when the transition remains valid

A replayed transition records an actual consequence of an action. [HER](https://arxiv.org/abs/1707.01495v3) reuses that consequence with an achieved goal, relying on a goal-conditioned problem in which changing the requested goal does not change the physical transition law. The reward can then be recomputed using the new goal.

For example, changing the requested destination from the left tray to the right tray does not retroactively change the measured object motion. Changing a goal that also selects a different object mass or rearranges the scene would change the environment; the old transition cannot automatically stand for that intervention. Reward and termination conventions also need to remain valid under the new label.

Relabeling supplies additional training targets from recorded evidence; it does not add coverage of an unobserved grasp, collision or action. A failed push cannot certify a successful lift. The IQL trainer in this lesson does not implement HER: its fixed dataset, reward and terminal flags remain the declared teaching experiment. A relabeling extension would need explicit goals, achieved-goal extraction and justified reward/termination recomputation.

### Work it through

For equally likely action values 0 and 1, minimizing an expectile objective with tau = 0.7 yields V = 0.7. At V inside that interval, derivative balance is (1 − tau)V = tau(1 − V). At tau 0.5 the solution is the mean, 0.5. This simple case shows upward emphasis without claiming an arbitrary maximum over unseen actions.

If advantage is 0.4 and beta is 3, its unbounded weight is exp(1.2), about 3.32. A cap of 2 changes the optimization influence. Multiplying all rewards by a constant can change advantage magnitude and effective weighting unless beta is adjusted. Record reward preprocessing and whether returns were normalized.

Split robot trajectories before creating overlapping windows; otherwise nearly identical histories can cross dataset and evaluation boundaries. Explicitly identify whether a target robot appears in pretraining, normalization statistics, validation or adaptation. “Offline” describes the update data source; it does not imply absence of target exposure.

![An executed IQL curve reports frozen-evaluation return after updates on the fixed 640-transition authored reach dataset.](../../assets/advanced/diagrams/08-example.png)

*Reference figure: Read its axes and scope label. The underlying executed values and source hash are retained in the repository’s figure data.*

## Reference observation

In the executed seed-0 run, frozen-evaluation mean return changes from -6.3920 to -0.2103; final-error success changes from 0.0625 to 1.0000. These are 128 fresh same-dynamics resets of one trained candidate. Report return and success separately, and use independent training seeds before a broader learning claim.

## Read the code

These self-contained Python examples need only the standard library. Their expected output is executed and checked during local validation. The separate complete lab uses CPU PyTorch.

### Numerical check 1

```python
values, tau = [0.0,1.0], 0.7
v = tau
loss = sum((tau if q-v>=0 else 1-tau)*(q-v)**2 for q in values)/2
print(f"two-point expectile={v:.6f}")
print(f"mean asymmetric loss={loss:.6f}")
```

**Expected output**

```text
two-point expectile=0.700000
mean asymmetric loss=0.105000
```

**Trace one input.** For these two equally weighted values, derivative balance places the expectile at tau, rather than at a sample quantile.

### Numerical check 2

```python
import math
advantage, beta, cap = 0.4, 3.0, 2.0
weight = math.exp(beta*advantage)
print(f"unbounded weight={weight:.6f}")
print(f"capped weight={min(cap,weight):.6f}")
```

**Expected output**

```text
unbounded weight=3.320117
capped weight=2.000000
```

**Trace one input.** The cap changes how strongly this dataset action contributes; it does not change the recorded action itself.

## Your task

Run the IQL trainer with its fixed 640-transition dataset. Add an actor-only behavior-cloning control using identical data and architecture, then compare candidates on frozen fresh resets. Remove one action region from the training data and audit extrapolation. Keep held-out interaction out of gradient updates. State that the supplied reference includes IQL and initial-policy controls; a matched BC/CQL study is your extension.

From the repository root, after the [isolated Advanced lab setup](README.md#cpu-lab-setup):

```sh
python -B labs/graduate.py --week 8 --seed 0 --output runs/graduate/week-08-seed-0.json
```

The command refuses an existing output or checkpoint path. Choose a new name for another attempt. JSON retains conditions and numerical results; the adjacent PyTorch file retains candidate weights and available optimizer states for inspection. It is not a complete training-resume implementation. The lab uses authored synthetic states/data and disclosed reward or target supervision, rather than a native robot simulator.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=reach). Use a hand-written program to illustrate the lesson’s information, action or evaluation question. Freeze the program before comparing the three declared starts, then export code and traces. Explain which assumptions differ from the Python experiment.

The browser is a deterministic kinematic teaching analogy. It does not run PyTorch, train the neural candidates, perform image perception or reproduce native robot physics. Keep browser results in a separate evidence table.

## Check your understanding

1. Derive the expectile stationary condition for a two-point distribution.

2. Does avoiding sampled out-of-dataset actions eliminate every generalization error?

3. Design an offline comparison when data collection policies differ in quality.

### Compare your reasoning

1. Balance positive and negative residual derivatives with their asymmetric weights; for values zero/one at equal frequency the interior solution is tau.

2. No. Function approximation, state coverage, transition estimation and policy generalization can still fail.

3. Fix and disclose dataset identity, mixture, budget and splits; compare BC and offline methods on that identical dataset before studying data-quality changes.

## What to submit

A derivation with assumptions, the two numerical checks, the exact executed lab report/candidate, a controlled comparison and a failure analysis. Distinguish the provided baseline from your implemented extension and a proposed native study. Include training/data/evaluation budgets, independent-seed results where appropriate and a claim limited to the tested conditions. Keep unsuccessful attempts.

## Primary reading

[IQL paper](https://arxiv.org/abs/2110.06169v1) and [author implementation](https://github.com/ikostrikov/implicit_q_learning) define the mechanism. [Conservative Q-Learning](https://arxiv.org/abs/2006.04779) provides a contrasting objective. These are foundational readings, not recent-paper claims.

For the reading critique, name its original contribution, reconstruct one method term, identify supervision and target exposure, and propose a mechanism-specific ablation. Foundational method papers support the derivations; the separate Paper Reading seminar supplies the recent November–December 2026 robotics discussion.
