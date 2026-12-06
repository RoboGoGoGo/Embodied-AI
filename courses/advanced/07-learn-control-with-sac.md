# 7. Learn Continuous Robot Control with SAC

Train an entropy-regularized actor with replay, twin critics and slowly updated target networks.

**Course:** Embodied AI Advanced. **Week:** 7 of 16. **Level:** Graduate. **Format:** Derivation, numerical checks, CPU lab and research discussion.

## What you will learn

- Derive soft value targets and a reparameterized policy objective.
- Implement replay, twin critics, target updates and transformed densities.
- Separate entropy, reward scale and independent control performance.

## The idea

![SAC separates detached critic targets from differentiable action-to-value gradients and slowly averaged target weights.](../../assets/advanced/diagrams/07-mechanism.png)

*Mechanism diagram: SAC separates detached critic targets from differentiable action-to-value gradients and slowly averaged target weights.*

### Learn from retained interaction

A robot has a limited interaction budget. Reusing earlier transitions can improve data efficiency, but those transitions were collected by older policies. SAC is an off-policy actor–critic method that learns from replay and trades return against policy entropy. The entropy term rewards stochasticity under a specified action density; it does not by itself discover every useful skill or remove task supervision.

The soft return adds an entropy bonus with temperature alpha. In the fixed-temperature teaching version, the target uses a next action from the current actor and the smaller of two slowly updated target critics:

$$
y=r+\gamma(1-d)\left[\min_{i=1,2}Q_{\bar\phi_i}(s',a')-\alpha\log\pi_\theta(a'\mid s')\right],\qquad a'\sim\pi_\theta(\cdot\mid s').
$$

Fit each critic by mean squared residual to a detached target. Minimizing two estimates reduces one source of overestimation, but correlated critic errors and missing data can still bias values. Genuine terminal transitions have no future soft value. For a collector truncation of a continuing task, preserve the final observation and bootstrap according to the objective.

### Derive the actor update

Sample a standard Normal noise variable and transform it through the policy’s mean, standard deviation and tanh. This reparameterization lets derivatives pass through the sampled action into a differentiable critic:

$$
\mathcal L_\pi=\mathbb E_{s\sim D,\xi\sim\mathcal N(0,I)}\left[\alpha\log\pi_\theta(a_\theta(s,\xi)\mid s)-\min_iQ_{\phi_i}(s,a_\theta(s,\xi))\right].
$$

Freeze critic parameters for this backward pass while retaining gradients through Q with respect to its action input. Detaching the sampled action would destroy the pathwise policy gradient; optimizing critic weights during the actor step would change the intended objective. The tanh log-Jacobian from Week 6 is required for the entropy term.

Target parameters use a Polyak update, bartheta ← (1 − tau)bartheta + tau theta. This is a parameter average, not an independent model fit or unbiased target. Small tau makes targets move slowly; too-small movement can also lag useful changes. Replay samples must keep observation, action, reward, next observation and terminal flag from the same transition.

### Reward and entropy units matter

Multiplying reward by ten without changing alpha changes the relative preference for entropy. Differential entropy also depends on action coordinates. Rescaling normalized actions to actuator units adds a density scale term; consistently define where temperature and density are measured. A fixed temperature of 0.05 is a teaching choice, not a universal robot setting. Automatic temperature tuning is a separate extension with a declared target entropy.

The CPU reference collects 16 parallel scalar-integrator transitions per iteration for 600 iterations, using random actions during the first 20. It samples replay uniformly, trains two neural critics and a bounded Gaussian actor, and retains target networks. The environment interaction budget is 9,600 transitions; replay minibatch reuse increases optimization work beyond that count.

### Work it through

If next minimum Q is 0.8, next log density is −0.5, alpha is 0.2, reward is 1 and gamma is 0.9, the soft target is 1.81. Treating the transition as terminal changes the target to 1. A target parameter 0.4, online parameter 1.0 and tau 0.1 produce new target 0.46. These calculations test signs and update direction before a neural run.

Inspect critic loss alongside independent actor return, final error, action saturation and density statistics. A critic can fit replay while the policy exploits errors outside replay coverage. A useful failure investigation freezes an exact candidate, evaluates without optimization and compares behavior to replay action support. Count updates, environment transitions and evaluation interactions separately when comparing with PPO.

The point-integrator reference contains no sparse grasp discovery, visual encoder or force control. A native robot extension needs a meaningful reward, admissible exploration, real termination rules and relevant success evaluation. Entropy regularization is not a substitute for those problem specifications.

![An executed SAC curve reports frozen-evaluation return against optimization updates in the fully observed scalar plant.](../../assets/advanced/diagrams/07-example.png)

*Reference figure: Read its axes and scope label. The underlying executed values and source hash are retained in the repository’s figure data.*

## Reference observation

In the executed seed-0 run, frozen-evaluation mean return changes from -6.3920 to -0.2757; final-error success changes from 0.0625 to 1.0000. These are 128 fresh same-dynamics resets of one trained candidate. Report return and success separately, and use independent training seeds before a broader learning claim.

## Read the code

These self-contained Python examples need only the standard library. Their expected output is executed and checked during local validation. The separate complete lab uses CPU PyTorch.

### Numerical check 1

```python
reward, gamma, q, logp, alpha = 1.0, 0.9, 0.8, -0.5, 0.2
for done in [False,True]:
    target = reward+gamma*(not done)*(q-alpha*logp)
    print(f"terminal={done}; target={target:.6f}")
```

**Expected output**

```text
terminal=False; target=1.810000
terminal=True; target=1.000000
```

**Trace one input.** The entropy bonus enters as minus alpha times log density inside the continuing soft value.

### Numerical check 2

```python
old, online, tau = 0.4, 1.0, 0.1
new = (1-tau)*old+tau*online
print(f"target parameter={new:.6f}")
print(f"online fraction={tau:.2f}; retained target fraction={1-tau:.2f}")
```

**Expected output**

```text
target parameter=0.460000
online fraction=0.10; retained target fraction=0.90
```

**Trace one input.** Only one tenth of this update comes from the current online parameter; do not interchange the two weights.

## Your task

Train SAC and inspect the retained actor, both critics and both targets. Check transformed-density gradients against finite differences at a nonsaturated action. Compare fixed alpha values under unchanged reward scale, retaining the same transition budget. Inspect whether final control improves across independent training seeds; report failures. The checkpoint is an inspection artifact, not a complete resumable replay snapshot.

From the repository root, after the [isolated graduate lab setup](README.md#cpu-lab-setup):

```sh
python -B labs/graduate.py --week 7 --seed 0 --output runs/graduate/week-07-seed-0.json
```

The command refuses an existing output or checkpoint path. Choose a new name for another attempt. JSON retains conditions and numerical results; the adjacent PyTorch file retains candidate weights and available optimizer states for inspection. It is not a complete training-resume implementation. The lab uses authored synthetic states/data and disclosed reward or target supervision, rather than a native robot simulator.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=variation). Use a hand-written program to illustrate the lesson’s information, action or evaluation question. Freeze the program before comparing the three declared starts, then export code and traces. Explain which assumptions differ from the Python experiment.

The browser is a deterministic kinematic teaching analogy. It does not run PyTorch, train the neural candidates, perform image perception or reproduce native robot physics. Keep browser results in a separate evidence table.

## Check your understanding

1. Derive the sign of the entropy term in the soft target and actor loss.

2. Which gradients must be stopped during critic and actor updates?

3. Why is matching only environment transitions insufficient for a compute-efficiency claim?

### Compare your reasoning

1. Entropy is expected negative log density: maximize Q − alpha logpi, or minimize alpha logpi − Q for the actor.

2. Detach the entire critic target. Freeze critic parameters in the actor update but retain the action-to-Q derivative.

3. SAC replay reuse, critic updates, batch size, architecture and evaluation all consume additional compute. Report those resources as well.

## What to submit

A derivation with assumptions, the two numerical checks, the exact executed lab report/candidate, a controlled comparison and a failure analysis. Distinguish the provided baseline from your implemented extension and a proposed native study. Include training/data/evaluation budgets, independent-seed results where appropriate and a claim limited to the tested conditions. Keep unsuccessful attempts.

## Primary reading

[Spinning Up: SAC](https://spinningup.openai.com/en/latest/algorithms/sac.html) gives the soft objectives and reparameterization. Match each term to the teaching code and identify that its temperature is fixed.

For the reading critique, name its original contribution, reconstruct one method term, identify supervision and target exposure, and propose a mechanism-specific ablation. Foundational method papers support the derivations; the separate Paper Reading seminar supplies the recent November–December 2026 robotics discussion.
