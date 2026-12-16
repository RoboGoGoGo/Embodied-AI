# 13. Transfer Skills Across Robots and Environments

Declare embodiment changes, adaptation budgets and target exposure before claiming transfer.

**Course:** Embodied AI Advanced. **Week:** 13 of 16. **Level:** Advanced. **Format:** Derivation, numerical checks, CPU lab and research discussion.

## What you will learn

- Separate interface remapping, system identification and learned adaptation.
- Define zero-shot and budgeted adaptation protocols.
- Evaluate target improvement together with retained source behavior.

## The idea

![Cross-body claims need actual embodiment changes and exposure accounting; the CPU reference is context-conditioned regression.](../../assets/advanced/diagrams/13-mechanism.png)

*Mechanism diagram: Cross-body claims need actual embodiment changes and exposure accounting; the CPU reference is context-conditioned regression.*

### A new body changes more than vector length

A policy trained on one arm is connected to another arm with the same number of joints. Joint limits, link lengths, actuator response, gripper behavior and camera geometry still differ. Even equal-shaped observations and actions can encode different physical meanings. Cross-robot work starts with an explicit source/target contract and a description of what changes, what is held fixed and what information is supplied to adaptation.

Some changes can be addressed by known geometry, such as expressing a task-space target in a calibrated frame. Others require identification, such as an unknown action gain. Still others require learning a new policy because the body cannot execute the original behavior. An interface adapter is useful engineering, but it is not automatically acquired skill transfer.

### Formalize an adaptation budget

Let a source candidate be theta0 and an adaptation procedure map source knowledge and target experience into a target candidate. Define the budget as a vector rather than one scalar:

$$
\theta_B=\mathcal A(\theta_0,D_{\mathrm{target}};B),\qquad B=(N_{\mathrm{env}},N_{\mathrm{grad}},N_{\mathrm{labels}},T_{\mathrm{compute}},N_{\mathrm{human}}).
$$

Zero-shot execution forbids target-task parameter updates, but may still use a model pretrained on related robots or a calibrated action interface. Say what target information was used to choose prompts, processors, normalization or checkpoints. A result is not zero-shot simply because its final evaluation script contains no optimizer.

An adaptation curve measures independently evaluated target return after declared exposure amounts. Area under a curve rewards early acquisition, but depends on axis scale and sampling. Compare the same budgets and disclose offline preparation. A method that consumes twice as many replay examples per gradient step is not matched in example or compute budget merely because update counts agree.

### Domain randomization and identification are different controls

Training over varied parameters can improve robustness inside the variation distribution. Identifying a target parameter can support explicit adaptation. Compare a fixed source policy, a broadly randomized policy, a target-from-scratch learner and an adapted learner with matched target exposure. A privileged true-parameter baseline diagnoses what correct identification might enable; it has an information advantage.

$$
\mathcal R_{\mathrm{target}}(B)=\mathbb E_{e\sim P_{\mathrm{target}}}[R(\theta_B,e)],\qquad
\Delta_{\mathrm{source}}=R_{\mathrm{source}}(\theta_B)-R_{\mathrm{source}}(\theta_0).
$$

These are separate outcomes. A target gain with a large source loss may still be useful for a single deployment but does not establish retained general capability. A new reset seed in the same dynamics does not constitute a new body. Define embodiments through actual kinematics, actuation and sensing changes.

### Inspect the context-conditioned transfer baseline

The CPU reference first learns a source action relation, then adapts to a different relation. An explicit context bit identifies source versus target, making simultaneous retention representable. It compares target-only updates with source replay and retains source/target errors. This is synthetic regression with an embodiment-like context, not an actual two-robot control experiment.

The default comparison matches 120 optimizer steps but replay processes twice as many examples per step. That mismatch is recorded in the output and must appear in the conclusion. Your assignment adds an equal-example control. A fair comparison may also equalize wall time, but doing so answers a different resource question; show the budget you chose rather than implying every resource can be equal simultaneously.

### Work it through

Suppose target success improves from 0.2 to 0.8 while source success drops from 0.9 to 0.6. Target gain is 0.6 and source change is −0.3. Averaging those into one number hides a capability tradeoff. Report the pair and the uncertainty over independent training runs or relevant task groups.

For an actuator gain change from 0.2 to 0.1, doubling a normalized action can recover an intended small displacement only while the result remains inside bounds and the dynamics model remains valid. A requested action 0.8 would map to 1.6 and saturate. Some source behaviors become unreachable under a target action budget; no adapter can erase that physical constraint.

A native extension should pick two explicitly supported bodies, keep task definitions comparable and record collision, controller and sensing differences. If the target requires new demonstrations or resets authored by a human, count that assistance. The CPU exercise supports reasoning about adaptation and retention; native cross-body competence remains a separate experiment.

![Target-only and replay adaptation report both source and target synthetic regression errors with an explicitly unequal example budget.](../../assets/advanced/diagrams/13-example.png)

*Reference figure: Read its axes and scope label. The underlying executed values and source hash are retained in the repository’s figure data.*

## Separate first grasps from recovery

A stacking policy can finish more towers even as it succeeds less often on the first grasp. [Tables A4 and A5 of RobotDLSS](https://arxiv.org/pdf/2612.14021v2) compare training images for the same simulated trajectories. Each block task uses 1,000 demonstrations. Actions, model architecture and training steps stay fixed. The reference renderer also receives photographs of the physical robot and workspace.

| Training images | Towers on first grasp | Towers after a miss | Total towers |
| --- | ---: | ---: | ---: |
| Texture swap | 18/30 | 1/11 | 19/30 |
| Reference rendering | 14/30 | 9/15 | 23/30 |

**Reconstruct the result.** Each policy had 30 physical trials. The recovery column includes only trials in which that policy missed a grasp. Multiply the frequency of a miss by the conditional recovery rate to express recovered towers per scheduled trial.

$$
\frac{14}{30}+\frac{15}{30}\frac{9}{15}=\frac{23}{30}.
$$

The reference condition lost four first-grasp completions and gained eight recoveries. Adding 14/30 directly to 9/15 would give a probability above one. Even the correct decomposition leaves a question open. The two policies produced their own misses, so they may have faced different recovery states.

**Design a control.** Save a set of post-miss scenes and test both policies from each scene with equivalent observation histories. Report this recovery comparison separately from end-to-end success. A policy that avoids most misses could still be poor at recovering from one.

## Separate retargeting feasibility from execution time

Motion retargeting makes the action contract concrete. For a planar two-link target arm with lengths $l_1,l_2$ and aligned base coordinates, a desired hand point $(x,y)$ gives

$$
c_2=\frac{x^2+y^2-l_1^2-l_2^2}{2l_1l_2},\qquad
q_2=\pm\arccos(c_2),\qquad
q_1=\operatorname{atan2}(y,x)-\operatorname{atan2}(l_2\sin q_2,l_1+l_2\cos q_2).
$$

The unrestricted geometric workspace satisfies $|l_1-l_2|\leq\sqrt{x^2+y^2}\leq l_1+l_2$. Outside that annulus, there is no solution. Inside it, consider both elbow branches and apply the declared joint bounds before selecting a configuration. Point reachability does not impose hand orientation, clearance, contact or torque feasibility.

For source lengths (0.60, 0.40) m, angles (π/2, −π/2) rad place the hand at (0.40, 0.60) m. Copying them to lengths (0.45, 0.35) m gives a 0.158114 m endpoint error. The independent [motion-transfer CPU exercise](../../labs/motion_transfer.py) solves the target inverse problem and then imposes a rate-limited position update:

$$
q_{t+1,i}=q_{t,i}+\operatorname{clip}(q_i^*-q_{t,i},-\omega_i\Delta t,\omega_i\Delta t).
$$

Here $\omega_i=0.5$ rad/s and $\Delta t=0.1$ s are authored limits, not measurements from a commercial arm. The reference is selected near the source configuration, and both joints start at zero for tracking. At one second, endpoint error is 0.516352 m; at four seconds it rounds to 0.000000 m. The program models immediate velocity response and has no dynamics or obstacles. Increasing the deadline fixes this example's rate conflict; it does not validate a physical controller or preserve a task's original time budget.

```sh
python -B labs/motion_transfer.py --output runs/motion-transfer-advanced.json
```

The report also retains an arm that cannot reach the original point, a geometrically reachable point excluded by joint limits, and a scaled goal that is reached while missing the original point. Compare those failures before fitting a learner. A useful ablation holds the absolute goal fixed while changing only the body mapping; a separate retimed condition changes only the allowed duration. Preserve rejected references and preparation costs alongside accepted motions.

The [EMR project](https://rcl-robotics.github.io/emr-project/) distinguishes its paper's `0.1.x` baseline from the `0.2.0` solver release announced on 9 December 2026. Record the version and robot configuration when reporting retargeting speed; a newer release's throughput cannot be inserted into an older paper's comparison without a matched evaluation. Our exercise shares the question of feasible motion references, not EMR's solver or empirical claims. The context-conditioned regression lab below remains a separate learning experiment.

## Reference observation

The two candidates trade source and target mapping error under explicit context. The source-replay branch processes twice as many examples per optimizer step. The plotted comparison therefore supports an inspectable retention example, not a matched-example or matched-compute advantage.

## Read the code

These self-contained Python examples need only the standard library. Their expected output is executed and checked during local validation. The separate complete lab uses CPU PyTorch.

### Numerical check 1

```python
source_before, source_after = 0.9, 0.6
target_before, target_after = 0.2, 0.8
print(f"target gain={target_after-target_before:+.3f}")
print(f"source change={source_after-source_before:+.3f}")
```

**Expected output**

```text
target gain=+0.600
source change=-0.300
```

**Trace one input.** The two metrics answer different questions; pooling them would conceal source forgetting.

### Numerical check 2

```python
source_gain, target_gain, requested = 0.2, 0.1, 0.8
adapted = source_gain/target_gain*requested
executed = max(-1.0,min(1.0,adapted))
print(f"mapped action={adapted:.3f}; bounded action={executed:.3f}")
print(f"desired displacement={source_gain*requested:.3f}; achieved={target_gain*executed:.3f}")
```

**Expected output**

```text
mapped action=1.600; bounded action=1.000
desired displacement=0.160; achieved=0.100
```

**Trace one input.** Action rescaling cannot reproduce a displacement outside the target’s one-step reachable interval.

## Your task

Run the context-conditioned transfer reference. Report source/target errors, frozen-source target error and every exposure budget. Add a replay control with the same number of processed examples as target-only adaptation; preserve independent training seeds. Propose a native two-body extension with exact source/target interfaces and test conditions. Do not call the scalar context bit a real robot embodiment.

From the repository root, after the [isolated Advanced lab setup](README.md#cpu-lab-setup):

```sh
python -B labs/graduate.py --week 13 --seed 0 --output runs/graduate/week-13-seed-0.json
```

The command refuses an existing output or checkpoint path. Choose a new name for another attempt. JSON retains conditions and numerical results; the adjacent PyTorch file retains candidate weights and available optimizer states for inspection. It is not a complete training-resume implementation. The lab uses authored synthetic states/data and disclosed reward or target supervision, rather than a native robot simulator.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=shelf). Use a hand-written program to illustrate the lesson’s information, action or evaluation question. Freeze the program before comparing the three declared starts, then export code and traces. Explain which assumptions differ from the Python experiment.

The browser is a deterministic kinematic teaching analogy. It does not run PyTorch, train the neural candidates, perform image perception or reproduce native robot physics. Keep browser results in a separate evidence table.

## Check your understanding

1. Why does a context variable matter when source and target demand different actions at the same observed position?

2. Can identical optimizer-step counts establish a fair compute comparison?

3. State a falsifiable cross-body transfer hypothesis with a budget and retention test.

### Compare your reasoning

1. Without body/context information, conflicting targets at identical inputs may be impossible for a deterministic policy to satisfy.

2. No. Batch sizes, replay examples, architectures and optimization operations can differ.

3. For example: a source-informed learner reaches a preregistered target success threshold with fewer target transitions than a matched from-scratch learner, while retaining source performance within a declared tolerance.

## What to submit

A derivation with assumptions, the two numerical checks, the exact executed lab report/candidate, a controlled comparison and a failure analysis. Distinguish the provided baseline from your implemented extension and a proposed native study. Include training/data/evaluation budgets, independent-seed results where appropriate and a claim limited to the tested conditions. Keep unsuccessful attempts.

## Primary reading

[Rapid Motor Adaptation](https://arxiv.org/abs/2107.04034) studies learned adaptation under physical variation. Audit its privileged training information and deployment observations before proposing a manipulation counterpart.

For the reading critique, name its original contribution, reconstruct one method term, identify supervision and target exposure, and propose a mechanism-specific ablation. Foundational method papers support the derivations; the separate Paper Reading seminar supplies the recent November–December 2026 robotics discussion.
