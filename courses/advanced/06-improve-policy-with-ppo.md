# 6. Improve a Robot Policy with PPO

Train a bounded neural policy with PPO-Clip, a value critic and on-policy rollout diagnostics.

**Course:** Embodied AI Advanced. **Week:** 6 of 16. **Level:** Graduate. **Format:** Derivation, numerical checks, CPU lab and research discussion.

## What you will learn

- Derive the clipped surrogate for positive and negative advantages.
- Compute action densities consistently under a tanh transformation.
- Train, freeze and evaluate a neural actor against its initial candidate.

## The idea

![PPO reuses on-policy rollouts with stored old densities, measured divergence and independent frozen evaluation.](../../assets/advanced/diagrams/06-mechanism.png)

*Mechanism diagram: PPO reuses on-policy rollouts with stored old densities, measured divergence and independent frozen evaluation.*

### Reusing a rollout changes the policy distribution

A robot collects movements under a policy, then takes several optimization steps using those same observations and actions. The policy is no longer identical to the one that generated the data. PPO-Clip controls a surrogate incentive through the ratio of new to old action density. It does not turn arbitrary old replay into on-policy experience, and clipping does not impose a hard bound on every realized policy change.

For data collected under a frozen old policy, define a density ratio and maximize

$$
\rho_t(\theta)=\exp(\log\pi_\theta(a_t\mid s_t)-\log\pi_{\mathrm{old}}(a_t\mid s_t)),
$$

$$
L^{\mathrm{clip}}(\theta)=\mathbb E_t\left[\min\left(\rho_t\hat A_t,\operatorname{clip}(\rho_t,1-\epsilon,1+\epsilon)\hat A_t\right)\right].
$$

For positive advantage, a ratio above the upper threshold stops increasing that sample’s surrogate. For negative advantage, a ratio below the lower threshold stops making the surrogate less negative. The minimum matters: simply clipping the ratio everywhere would remove penalties in the opposite direction as well. Work both signs by hand before implementing the loss.

### Preserve the probability model through action bounds

The actor samples a real-valued latent action u from a Gaussian and applies a = tanh(u). The density of the bounded action requires a change-of-variables term:

$$
\log\pi(a\mid s)=\sum_j\left[\log\mathcal N(u_j;\mu_j,\sigma_j^2)-\log(1-\tanh^2u_j)\right].
$$

Use a numerically stable expression for the log Jacobian, especially when tanh saturates. Retain the raw latent sample during collection. Reconstructing it from a clipped bounded action can lose information. For PPO ratios, the same fixed bijection’s Jacobian cancels between old and new densities; for entropy-regularized objectives it cannot simply be omitted.

The reference clamps log standard deviation to a declared interval and uses deterministic tanh(mean) for evaluation. The evaluated policy therefore differs from the stochastic training behavior; name that choice. No extra environment-side clipping is needed for a tanh action in the normalized interval. Mapping to physical actuator ranges would require the scale Jacobian for absolute densities and an explicit unit convention.

### Implement the full update path

Each reference update collects 32 complete 16-step episodes. Observations contain position, goal and remaining horizon. GAE uses a separate neural value estimator. Four full-batch optimizer epochs reuse the fixed old log densities and detached targets; an approximate-divergence threshold can stop epochs early. Gradients are clipped by norm, and losses and diagnostics are retained.

Forty updates consume 20,480 environment transitions. Fresh evaluation uses a separate random generator and 128 same-dynamics resets without updating weights. This makes budget and candidate identity inspectable. It does not establish unseen-dynamics generalization or manipulation competence: the plant has no inertia, contact, camera or gripper.

### Work it through

With epsilon 0.2 and advantage +2, ratio 1.4 yields surrogate 2.4 rather than 2.8. With advantage −2 and ratio 0.6, the clipped surrogate is −1.6 rather than −1.2. With advantage −2 and ratio 1.4, the minimum remains −2.8, penalizing an increase in probability of a bad action. These cases distinguish the actual objective from unconditional ratio clipping.

Compare the initial actor, trained actor and a hand-written proportional controller under the same reset distribution. The controller’s design knowledge is a resource; it is not an untrained baseline with no prior task information. Repeat training across seeds. Plot environment transitions against held-out return and final error, then report successful and failed seeds. A tiny CPU training curve is a mechanism check, not a PPO benchmark reproduction.

An optional native extension should preserve the observation/action contract, controller period and termination semantics before increasing model size. Record controller intervention and simulator resets. If a pretrained feature extractor is introduced, its provenance and pretraining exposure are part of the comparison.

![An executed neural PPO curve reports frozen-evaluation return against environment transitions for a single training seed.](../../assets/advanced/diagrams/06-example.png)

*Reference figure: Read its axes and scope label. The underlying executed values and source hash are retained in the repository’s figure data.*

## Reference observation

In the executed seed-0 run, frozen-evaluation mean return changes from -6.3920 to -0.2051; final-error success changes from 0.0625 to 1.0000. These are 128 fresh same-dynamics resets of one trained candidate. Report return and success separately, and use independent training seeds before a broader learning claim.

## Read the code

These self-contained Python examples need only the standard library. Their expected output is executed and checked during local validation. The separate complete lab uses CPU PyTorch.

### Numerical check 1

```python
eps = 0.2
for ratio, advantage in [(1.4,2.0),(0.6,-2.0),(1.4,-2.0)]:
    clipped = max(1-eps,min(1+eps,ratio))
    value = min(ratio*advantage,clipped*advantage)
    print(f"ratio={ratio:.1f}; A={advantage:+.1f}; surrogate={value:.1f}")
```

**Expected output**

```text
ratio=1.4; A=+2.0; surrogate=2.4
ratio=0.6; A=-2.0; surrogate=-1.6
ratio=1.4; A=-2.0; surrogate=-2.8
```

**Trace one input.** The negative-advantage cases show why the minimum of two signed terms is essential.

### Numerical check 2

```python
import math
u, mu, sigma = 0.7, 0.2, 0.5
a = math.tanh(u)
log_normal = -0.5*((u-mu)/sigma)**2-math.log(sigma)-0.5*math.log(2*math.pi)
log_action = log_normal-math.log(1-a*a)
print(f"bounded action={a:.6f}")
print(f"log density={log_action:.6f}")
```

**Expected output**

```text
bounded action=0.604368
log density=-0.271251
```

**Trace one input.** The density is with respect to bounded-action coordinates. A density can exceed one; it is not a discrete probability.

## Your task

Train the complete 40-update PPO reference. Save its JSON and checkpoint, compare initial/trained evaluation and repeat at three or more training seeds. Verify that actor tensors change during training and remain unchanged during evaluation. Ablate clipping or GAE in a disposable copy at the same transition budget, preserving optimizer differences and divergence failures. The later capstone provides a three-seed study command.

From the repository root, after the [isolated graduate lab setup](README.md#cpu-lab-setup):

```sh
python -B labs/graduate.py --week 6 --seed 0 --output runs/graduate/week-06-seed-0.json
```

The command refuses an existing output or checkpoint path. Choose a new name for another attempt. JSON retains conditions and numerical results; the adjacent PyTorch file retains candidate weights and available optimizer states for inspection. It is not a complete training-resume implementation. The lab uses authored synthetic states/data and disclosed reward or target supervision, rather than a native robot simulator.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=reach). Use a hand-written program to illustrate the lesson’s information, action or evaluation question. Freeze the program before comparing the three declared starts, then export code and traces. Explain which assumptions differ from the Python experiment.

The browser is a deterministic kinematic teaching analogy. It does not run PyTorch, train the neural candidates, perform image perception or reproduce native robot physics. Keep browser results in a separate evidence table.

## Check your understanding

1. Compute the clipped surrogate at both advantage signs and ratios on each side of the interval.

2. Why does tanh’s Jacobian cancel in a PPO ratio but remain necessary in SAC entropy?

3. Does clipping guarantee the KL divergence stays below a chosen number?

### Compare your reasoning

1. Use the minimum after multiplying by the signed advantage; clipping alone produces the wrong branch for negative advantages.

2. The same bijection evaluated at the same action contributes equal terms to numerator and denominator, whereas entropy uses an absolute log density.

3. No. PPO clipping modifies the surrogate incentive, not every parameter-induced distribution change. Measure divergence and disclose early stopping.

## What to submit

A derivation with assumptions, the two numerical checks, the exact executed lab report/candidate, a controlled comparison and a failure analysis. Distinguish the provided baseline from your implemented extension and a proposed native study. Include training/data/evaluation budgets, independent-seed results where appropriate and a claim limited to the tested conditions. Keep unsuccessful attempts.

## Primary reading

[Spinning Up: PPO](https://spinningup.openai.com/en/latest/algorithms/ppo.html) provides the surrogate and implementation context. Compare this full-batch teaching implementation with its minibatch/parallel design; this is an independent mechanism lab, not a reported reproduction.

For the reading critique, name its original contribution, reconstruct one method term, identify supervision and target exposure, and propose a mechanism-specific ablation. Foundational method papers support the derivations; the separate Paper Reading seminar supplies the recent November–December 2026 robotics discussion.
