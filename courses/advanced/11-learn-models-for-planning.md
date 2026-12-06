# 11. Learn Predictive Models for Robot Planning

Train a latent transition with reconstruction, plan through its predictions and test changed dynamics.

**Course:** Embodied AI Advanced. **Week:** 11 of 16. **Level:** Advanced. **Format:** Derivation, numerical checks, CPU lab and research discussion.

## What you will learn

- Derive a latent prediction objective with reconstruction and stopped targets.
- Distinguish one-step fit from multi-step planning validity.
- Execute model-based action selection and test a declared dynamics shift.

## The idea

![A reconstruction-trained latent model supplies a one-step grid planner, with measured trajectories under nominal and changed dynamics.](../../assets/advanced/diagrams/11-mechanism.png)

*Mechanism diagram: A reconstruction-trained latent model supplies a one-step grid planner, with measured trajectories under nominal and changed dynamics.*

### A planner searches for model weaknesses too

A robot model predicts that a forceful push will move an object neatly into a bin. The planner chooses that push because its prediction has low cost. If the model extrapolates poorly for large forces, optimization can select precisely the region where the prediction is least trustworthy. A low average validation loss does not prevent this model exploitation. Evaluate the actions selected by the planner, not just random held-out transitions.

A latent model maps observations to state z, predicts a next latent using action and decodes a measurement or reward. In a simple objective,

$$
z_t=e_\theta(o_t),\quad \hat z_{t+1}=f_\theta(z_t,a_t),\quad
\mathcal L=\|d_\theta(z_t)-o_t\|^2+\|d_\theta(\hat z_{t+1})-o_{t+1}\|^2+\lambda\|\hat z_{t+1}-\operatorname{sg}(e_\theta(o_{t+1}))\|^2.
$$

The stop-gradient operator prevents a target encoder output from moving through that particular residual, while the reconstruction path still trains the encoder. Stop-gradient alone is not a universal collapse-prevention theorem. If both latent states and decoder can discard relevant information, a small latent-consistency loss can coexist with useless predictions. Inspect reconstruction, planning behavior and representation diagnostics separately.

### Propagate errors across imagined time

For a deterministic model with one-step error at most epsilon on relevant states and Lipschitz constant L, a simple rollout-error bound follows the recurrence enext ≤ L e + epsilon:

$$
e_H\le\epsilon\sum_{k=0}^{H-1}L^k.
$$

If L exceeds one, the bound grows quickly; if the planner visits states outside the validated region, the assumed epsilon may no longer apply at all. Stochastic and multimodal transitions need probabilistic prediction and calibration rather than a single deterministic mean. Ensembles can expose disagreement but do not guarantee coverage of shared model errors.

A multi-step training objective can unroll predictions and compare future latent/observation targets. It changes optimization and may help rollout consistency. It also requires correct sequence ordering and terminal handling. Do not cross an episode reset during an imagined rollout. Validation splits should preserve whole trajectories and hold out relevant dynamics conditions.

### Inspect the executable model-based loop

The reference trains an encoder into four latent dimensions, a neural latent transition and a decoder on authored scalar dynamics xnext = 0.85x + 0.2a. It includes reconstruction and a stopped latent target. A one-step planner evaluates 41 candidate actions at each observed state, chooses the smallest predicted quadratic cost and replans after execution.

The nominal environment uses action gain 0.2. A separate shifted execution uses gain 0.06 with the same frozen model. Both trajectories and nominal selected actions are retained. The planner is discrete and one-step, not a multi-step continuous optimizer or a reproduction of a modern large world-model system. It nevertheless executes a learned predictive model inside a feedback decision loop.

### Work it through

With one-step error epsilon 0.01 and L = 1.2, a three-step bound is 0.0364. This is a worst-case bound under strong assumptions, not a predicted empirical error. For scalar dynamics 0.85x + 0.2a from x = 0.7, action −1 predicts 0.395. Under actual gain 0.06, it produces 0.535. The action interface is unchanged while the physical response differs.

Compare a learned planner with an exact-dynamics grid planner and a hand-written feedback baseline. Separate model-fit error from action-grid resolution and controller cost weighting. Extend to a longer horizon only after checking one-step prediction and reset semantics. Then test model errors at actions selected by optimization, where ordinary random validation can be optimistic.

A native manipulation extension needs contact states, partial observations, physical parameters and reward/success definitions. A scalar latent state is a teaching instrument for model learning and feedback, not evidence of grasp prediction or physical reasoning. Record where privileged simulator information is used and evaluate any learned visual pathway independently.

![A frozen learned latent model replans in nominal and reduced-action-gain scalar dynamics; plotted states are executed observations.](../../assets/advanced/diagrams/11-example.png)

*Reference figure: Read its axes and scope label. The underlying executed values and source hash are retained in the repository’s figure data.*

## Reference observation

The figure shows measured scalar states under nominal action gain 0.20 and shifted gain 0.06, using the same frozen learned model and repeated one-step planning. Inspect the retained trajectories rather than inferring robustness from training loss. The shifted dynamics are not a new robot body.

## Read the code

These self-contained Python examples need only the standard library. Their expected output is executed and checked during local validation. The separate complete lab uses CPU PyTorch.

### Numerical check 1

```python
epsilon, lip, horizon = 0.01, 1.2, 3
bound = epsilon*sum(lip**k for k in range(horizon))
print(f"rollout error bound={bound:.6f}")
x, a = 0.7, -1.0
print(f"nominal next={0.85*x+0.2*a:.6f}")
print(f"shifted next={0.85*x+0.06*a:.6f}")
```

**Expected output**

```text
rollout error bound=0.036400
nominal next=0.395000
shifted next=0.535000
```

**Trace one input.** The bound assumes a valid uniform error region; the dynamics-shift example shows why an action-compatible model can still predict incorrectly.

### Numerical check 2

```python
x, goal = 0.7, 0.0
actions = [-1.0,-0.5,0.0,0.5,1.0]
cost = lambda a: (0.85*x+0.2*a-goal)**2+0.005*a*a
chosen = min(actions,key=cost)
print(f"chosen action={chosen:.1f}")
print(f"predicted cost={cost(chosen):.6f}")
```

**Expected output**

```text
chosen action=-1.0
predicted cost=0.161025
```

**Trace one input.** This uses exact authored dynamics as a diagnostic grid planner. The neural lab uses its fitted decoder predictions instead.

## Your task

Train the latent dynamics reference and inspect nominal/shifted closed-loop trajectories. Add exact-dynamics and no-model feedback controls. Validate errors on planner-selected actions, then implement a three-step beam or random-shooting extension with identical action bounds. Preserve model checkpoint, candidate actions, selected action and measured next state. Report one-step versus multi-step scope explicitly.

From the repository root, after the [isolated Advanced lab setup](README.md#cpu-lab-setup):

```sh
python -B labs/graduate.py --week 11 --seed 0 --output runs/graduate/week-11-seed-0.json
```

The command refuses an existing output or checkpoint path. Choose a new name for another attempt. JSON retains conditions and numerical results; the adjacent PyTorch file retains candidate weights and available optimizer states for inspection. It is not a complete training-resume implementation. The lab uses authored synthetic states/data and disclosed reward or target supervision, rather than a native robot simulator.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=clearance). Use a hand-written program to illustrate the lesson’s information, action or evaluation question. Freeze the program before comparing the three declared starts, then export code and traces. Explain which assumptions differ from the Python experiment.

The browser is a deterministic kinematic teaching analogy. It does not run PyTorch, train the neural candidates, perform image perception or reproduce native robot physics. Keep browser results in a separate evidence table.

## Check your understanding

1. Derive the rollout-error bound recursively and list its assumptions.

2. Can latent consistency alone rule out a collapsed representation?

3. What distinguishes model-error failure from planner failure in this reference?

### Compare your reasoning

1. Apply enext ≤ L e + epsilon from e0=0; require the Lipschitz/error conditions throughout the imagined and executed region.

2. No. A constant encoder and constant transition can match latent targets while discarding physical information.

3. Compare learned predictions with measured transitions and compare selected actions with an exact-model planner on the identical grid and cost.

## What to submit

A derivation with assumptions, the two numerical checks, the exact executed lab report/candidate, a controlled comparison and a failure analysis. Distinguish the provided baseline from your implemented extension and a proposed native study. Include training/data/evaluation budgets, independent-seed results where appropriate and a claim limited to the tested conditions. Keep unsuccessful attempts.

## Primary reading

[TD-MPC2](https://arxiv.org/abs/2310.16828) supplies a modern latent-planning reference. Compare its learned objectives and multi-step planning with this much smaller reconstruction-based one-step lab; do not transfer the paper’s results to the teaching code.

For the reading critique, name its original contribution, reconstruct one method term, identify supervision and target exposure, and propose a mechanism-specific ablation. Foundational method papers support the derivations; the separate Paper Reading seminar supplies the recent November–December 2026 robotics discussion.
