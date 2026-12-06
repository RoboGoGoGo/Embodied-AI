# 5. Stabilize Neural Robot Learning

Derive actor–critic estimators, implement GAE and diagnose neural optimization before scaling.

**Course:** Embodied AI Advanced. **Week:** 5 of 16. **Level:** Graduate. **Format:** Derivation, numerical checks, CPU lab and research discussion.

## What you will learn

- Derive a baseline-corrected policy gradient and explain its conditions.
- Compute bootstrapped advantages with genuine termination handling.
- Measure gradient, value and policy diagnostics on an actual neural learner.

## The idea

![Bootstrapped advantages depend on genuine termination masks and a declared rollout boundary.](../../assets/advanced/diagrams/05-mechanism.png)

*Mechanism diagram: Bootstrapped advantages depend on genuine termination masks and a declared rollout boundary.*

### A learning curve does not identify the failure

A continuous-action robot policy stops improving. Possible causes include a critic with the wrong terminal mask, saturated actions, missing observations, an unstable learning rate or a reward that favors standing still. More samples do not diagnose which mechanism failed. Start by making the estimator and its information flow explicit, then inspect numerical and behavioral evidence together.

For a differentiable stochastic policy and environment dynamics independent of policy parameters, the likelihood-ratio identity expresses the gradient of expected return as an expectation over trajectory scores. Causality removes rewards received before the action; an action-independent baseline can reduce variance:

$$
\nabla_\theta J=\mathbb E\left[\sum_t\gamma^t\nabla_\theta\log\pi_\theta(a_t\mid s_t)\left(G_t-b(s_t)\right)\right].
$$

Here G is the discounted return measured from the current step; gamma to the power t accounts for discounting from the episode start. Practical uniformly sampled rollout surrogates need their own weighting interpretation. Why can the baseline disappear in expectation? Conditional on state, summing pi(a|s) times the score gives the derivative of the normalized probability mass, which is zero. This assumes the baseline does not depend on the sampled action. When computing an actor surrogate, detach the advantage estimate; differentiating through a fitted critic generally changes the intended estimator.

### Derive a practical advantage estimate

A critic approximates expected future return. The one-step residual uses reward plus a bootstrapped value:

$$
\delta_t=r_t+\gamma m_tV_\phi(s_{t+1})-V_\phi(s_t),\qquad
\hat A_t=\delta_t+\gamma\lambda m_t\hat A_{t+1}.
$$

Here m is zero after genuine task termination. At an artificial rollout boundary of a continuing task, bootstrap from the final observation but stop the sampled recursive sum at that boundary. If a vectorized environment automatically resets, do not substitute the reset observation for the final next observation. The reference avoids that ambiguity by collecting complete fixed-horizon episodes with remaining time included in the state.

The lambda parameter interpolates between a short bootstrapped estimate and longer sampled residual sums. It changes bias/variance under an imperfect critic. Setting lambda to one does not remove every source of error, especially if rollout boundaries or terminal labels are wrong. Returns for value fitting are advantage plus the old value; they are detached targets, not a gradient path through future critic outputs.

### Neural optimization is part of the method

The reference has a tanh Gaussian actor, a separate two-hidden-layer critic, Adam updates and gradient-norm clipping. It records policy loss, value loss, approximate policy divergence and the norm before clipping. The critic predicts dense future reward in a one-dimensional position-integrator task. This is actual neural actor–critic optimization, with a deliberately simple fully observed plant.

Normalize advantages using a declared batch and an epsilon that prevents division by zero. Normalization rescales the finite-batch estimator; it does not repair a wrong reward, mismatched action density or biased dataset. A negative actor loss can arise from the chosen surrogate convention; it is not a success measure. Similarly, a decreasing value loss can mean successful fitting to incorrect targets.

### Work it through

Take two residuals, 0.3 and −0.2, with gamma = 0.9 and lambda = 0.8. The final advantage is −0.2 and the preceding advantage is 0.156. With a terminal reward of 1 and arbitrary next value 8, the correct target is 1; incorrectly continuing with gamma 0.9 gives 8.2. A single mask error can dominate a small legitimate learning signal.

Before a large robot run, compare analytic/autograd gradients with central differences on a tiny fixed input. Verify that detached targets do not receive gradient, actor parameters change after an update, evaluation does not mutate weights and all diagnostics remain finite. These checks support implementation correctness. Useful task learning still requires independent execution and meaningful success criteria.

The eight-update reference in this week is intentionally short for inspection. It is not a convergence claim. Week 6 increases the budget and retains a complete PPO learning curve. Changing an optimizer after seeing the final evaluation score makes that condition development data; reserve a later evaluation protocol before tuning.

![A short neural PPO inspection run changes frozen-evaluation return on 128 scalar-integrator resets under one training seed.](../../assets/advanced/diagrams/05-example.png)

*Reference figure: Read its axes and scope label. The underlying executed values and source hash are retained in the repository’s figure data.*

## Reference observation

In the executed seed-0 run, frozen-evaluation mean return changes from -6.3920 to -0.6276; final-error success changes from 0.0625 to 0.7812. These are 128 fresh same-dynamics resets of one trained candidate. Report return and success separately, and use independent training seeds before a broader learning claim.

## Read the code

These self-contained Python examples need only the standard library. Their expected output is executed and checked during local validation. The separate complete lab uses CPU PyTorch.

### Numerical check 1

```python
gamma, lam = 0.9, 0.8
last = -0.2
first = 0.3+gamma*lam*last
print(f"advantages=({first:.6f}, {last:.6f})")
print(f"terminal target={1.0:.1f}; incorrect continuation={1+gamma*8:.1f}")
```

**Expected output**

```text
advantages=(0.156000, -0.200000)
terminal target=1.0; incorrect continuation=8.2
```

**Trace one input.** The recursive advantage carries a discounted later residual; a true terminal target carries no post-task value.

### Numerical check 2

```python
import math
log_new, log_old = math.log(0.24), math.log(0.2)
ratio = math.exp(log_new-log_old)
approx_kl = (ratio-1)-math.log(ratio)
print(f"ratio={ratio:.6f}")
print(f"single-sample divergence diagnostic={approx_kl:.6f}")
```

**Expected output**

```text
ratio=1.200000
single-sample divergence diagnostic=0.017678
```

**Trace one input.** This nonnegative per-sample expression is a divergence diagnostic; a useful estimate requires the old-policy sampling distribution.

## Your task

Run eight PPO updates and inspect every diagnostic, not only final return. Deliberately remove the terminal mask in a disposable copy and compare targets for the final step. Write a finite-difference test for one actor parameter on a fixed raw action, holding observations and old log densities constant. Restore the correct implementation before interpreting learning. Keep all failed diagnostic runs.

From the repository root, after the [isolated graduate lab setup](README.md#cpu-lab-setup):

```sh
python -B labs/graduate.py --week 5 --seed 0 --output runs/graduate/week-05-seed-0.json
```

The command refuses an existing output or checkpoint path. Choose a new name for another attempt. JSON retains conditions and numerical results; the adjacent PyTorch file retains candidate weights and available optimizer states for inspection. It is not a complete training-resume implementation. The lab uses authored synthetic states/data and disclosed reward or target supervision, rather than a native robot simulator.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=variation). Use a hand-written program to illustrate the lesson’s information, action or evaluation question. Freeze the program before comparing the three declared starts, then export code and traces. Explain which assumptions differ from the Python experiment.

The browser is a deterministic kinematic teaching analogy. It does not run PyTorch, train the neural candidates, perform image perception or reproduce native robot physics. Keep browser results in a separate evidence table.

## Check your understanding

1. Prove the action-independent baseline identity for a finite action set.

2. What gradient path is introduced if the actor loss differentiates through its advantage target?

3. Can low critic loss establish policy improvement?

### Compare your reasoning

1. Sum b(s)∇pi(a|s) over actions to obtain b(s)∇1 = 0. The baseline cannot depend on the sampled action in this argument.

2. The derivative includes the target estimator’s parameter dependence, rather than only the policy score term. A shared encoder requires an explicitly chosen objective.

3. No. The critic may fit biased or incorrect targets, and value fitting is different from independent policy execution.

## What to submit

A derivation with assumptions, the two numerical checks, the exact executed lab report/candidate, a controlled comparison and a failure analysis. Distinguish the provided baseline from your implemented extension and a proposed native study. Include training/data/evaluation budgets, independent-seed results where appropriate and a claim limited to the tested conditions. Keep unsuccessful attempts.

## Primary reading

[Generalized Advantage Estimation](https://arxiv.org/abs/1506.02438) is the primary estimator reference. Reproduce the residual-sum identity and identify the role of an imperfect value function.

For the reading critique, name its original contribution, reconstruct one method term, identify supervision and target exposure, and propose a mechanism-specific ablation. Foundational method papers support the derivations; the separate Paper Reading seminar supplies the recent November–December 2026 robotics discussion.
