# 4. Learn Representations That Support Robot Decisions

Train recurrent state on a hidden-cue task and separate prediction, representation and control evidence.

**Course:** Embodied AI Advanced. **Week:** 4 of 16. **Level:** Advanced. **Format:** Derivation, numerical checks, CPU lab and research discussion.

## What you will learn

- Define history-based representations and supervised predictive objectives.
- Explain contrastive negatives and representation-collapse risks.
- Train a recurrent baseline and design information-matched comparisons.

## The idea

![A recurrent state can retain an earlier cue that a current-observation classifier cannot recover.](../../assets/advanced/diagrams/04-mechanism.png)

*Mechanism diagram: A recurrent state can retain an earlier cue that a current-observation classifier cannot recover.*

### Make the representation earn its role

A robot sees a drawer handle before its wrist camera becomes occluded. A useful internal state should preserve the handle information needed later, while discarding irrelevant image details. Reconstruction alone may spend capacity on background texture. Reward prediction alone may ignore geometry that matters on a new task. Representation learning should be assessed against a specified decision problem, not just a visually appealing latent-space plot.

Write a recurrent state zt = f(ztminus1, ot, atminus1). A prediction head can estimate the next observation, reward or a task-relevant measurement. Training with complete sequences requires a declared reset convention and gradient horizon. If the training pipeline shuffles timesteps independently, the recurrent state no longer corresponds to a physically possible history.

### Predictive and contrastive objectives

A squared prediction objective fits a conditional mean under the chosen target and weighting:

$$
\mathcal L_{\mathrm{pred}}=\mathbb E\left[\|g_\theta(z_t,a_t)-y_{t+1}\|_2^2\right].
$$

A low error can still conceal lost information. If a target has two equally likely modes, the mean may not correspond to either physical outcome. A contrastive objective instead scores a matching pair against negative candidates:

$$
\mathcal L_{\mathrm{NCE}}=-\log\frac{\exp(\operatorname{sim}(z,z^+)/\tau)}{\exp(\operatorname{sim}(z,z^+)/\tau)+\sum_j\exp(\operatorname{sim}(z,z^-_j)/\tau)}.
$$

Temperature tau changes the scale of logits and gradients. Negatives from the same object at a nearby time can be false negatives. Positives that share a background but not task state encourage a shortcut. Multimodal fusion introduces another choice: concatenate features, attend across views or combine estimates with an explicit probabilistic model. Each has different missing-sensor and synchronization assumptions.

A representation objective is a surrogate for downstream usefulness. To test it, freeze the encoder and compare decision heads with identical target exposure and optimization budgets. Also evaluate end-to-end adaptation separately. A linear probe that predicts privileged simulator state is a diagnostic. It is not evidence that a deployed policy receives that state.

### A trainable memory counterexample

The reference creates balanced six-step sequences. The first scalar observation reveals a hidden sign; the next five observations are zero. A small GRU and linear head learn to predict the sign at the final step. Every final current observation is identical, so a memoryless classifier cannot exceed 0.5 balanced accuracy without extra information.

The GRU receives only the current observation and recurrent hidden state. Its hidden state resets between independent sequences. We train a neural model with backpropagation through all six steps and measure final-cue accuracy. This demonstrates a concrete recurrent mechanism under an exact information pattern. It is not a visual robot representation, a general belief estimator or a long-horizon manipulation benchmark.

### Work it through

For two contrastive logits 2 and 0, the probability assigned to the positive is about 0.880797; its negative log probability is about 0.126928. Lowering temperature sharpens the choice but can magnify a misleading positive relation. For a scalar prediction of 0.2 against target 1, the derivative of squared error is −1.6. A finite-difference check validates that local computation before attributing a training failure to architecture.

To extend toward robots, generate sequences with explicitly timestamped camera visibility, proprioception and an initial object cue. Split by task condition or object identity before creating overlapping windows; random window splitting can put almost identical frames in both sets. Compare memory, current observation and an oracle cue. Count recurrent parameters, optimizer updates and history length. Keep the information advantage of an oracle separate from a better learned encoder.

A useful ablation replaces the early cue with random noise while keeping the label distribution balanced. Another shifts the cue-to-decision delay. If the model succeeds only at the training delay, report the temporal generalization limit. Good accuracy on duplicated synthetic sequences is an optimization check, not an unseen-sequence learning claim.

![An executed recurrent hidden-cue learner reduces training loss on two repeated six-step patterns; no unseen visual task is tested.](../../assets/advanced/diagrams/04-example.png)

*Reference figure: Read its axes and scope label. The underlying executed values and source hash are retained in the repository’s figure data.*

## Reference observation

The GRU reaches final-cue accuracy 1.00 on the two repeated six-step patterns, versus the analytical 0.5 memoryless bound. This demonstrates successful fitting of the memory mechanism. Independent noisy/delayed sequence generalization is the assigned extension.

## Read the code

These self-contained Python examples need only the standard library. Their expected output is executed and checked during local validation. The separate complete lab uses CPU PyTorch.

### Numerical check 1

```python
import math
pos, neg = 2.0, 0.0
p = math.exp(pos)/(math.exp(pos)+math.exp(neg))
print(f"positive probability={p:.6f}")
print(f"contrastive loss={-math.log(p):.6f}")
```

**Expected output**

```text
positive probability=0.880797
contrastive loss=0.126928
```

**Trace one input.** The normalization includes both candidates; the target is their pairing relation, not a calibrated robot-state probability.

### Numerical check 2

```python
prediction, target, eps = 0.2, 1.0, 1e-6
loss = lambda x: (x-target)**2
analytic = 2*(prediction-target)
numeric = (loss(prediction+eps)-loss(prediction-eps))/(2*eps)
print(f"gradient={analytic:.6f}; finite difference={numeric:.6f}")
```

**Expected output**

```text
gradient=-1.600000; finite difference=-1.600000
```

**Trace one input.** A local gradient test can succeed even when the representation target omits information required for control.

## Your task

Train the six-step GRU baseline and report its final-cue accuracy next to the analytical 0.5 memoryless bound. The default training sequences exhaust two repeated cue patterns; clearly label this as an optimization check. Your extension must vary cue timing/noise and evaluate independent sequences. Compare frozen-encoder and end-to-end heads without using evaluation labels for representation selection.

From the repository root, after the [isolated Advanced lab setup](README.md#cpu-lab-setup):

```sh
python -B labs/graduate.py --week 4 --seed 0 --output runs/graduate/week-04-seed-0.json
```

The command refuses an existing output or checkpoint path. Choose a new name for another attempt. JSON retains conditions and numerical results; the adjacent PyTorch file retains candidate weights and available optimizer states for inspection. It is not a complete training-resume implementation. The lab uses authored synthetic states/data and disclosed reward or target supervision, rather than a native robot simulator.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=precision). Use a hand-written program to illustrate the lesson’s information, action or evaluation question. Freeze the program before comparing the three declared starts, then export code and traces. Explain which assumptions differ from the Python experiment.

The browser is a deterministic kinematic teaching analogy. It does not run PyTorch, train the neural candidates, perform image perception or reproduce native robot physics. Keep browser results in a separate evidence table.

## Check your understanding

1. Prove why a constant representation cannot solve the balanced hidden-cue task.

2. Why is a random train/test split of overlapping camera windows risky?

3. Specify an information-matched fusion ablation with a missing wrist camera.

### Compare your reasoning

1. All final predictions become identical; balanced positive and negative labels give at most 0.5 classification accuracy.

2. Near-identical frames and histories can cross the split, leaking task trajectories and creating optimistic estimates.

3. Train and evaluate methods with the same available observations, timestamps and reset rules. Remove the same stream at the same times; compare an explicitly named privileged diagnostic separately.

## What to submit

A derivation with assumptions, the two numerical checks, the exact executed lab report/candidate, a controlled comparison and a failure analysis. Distinguish the provided baseline from your implemented extension and a proposed native study. Include training/data/evaluation budgets, independent-seed results where appropriate and a claim limited to the tested conditions. Keep unsuccessful attempts.

## Primary reading

[Contrastive Predictive Coding](https://arxiv.org/abs/1807.03748) supplies a primary representation-learning objective. Identify how its positive/negative construction differs from a multi-camera robot dataset.

For the reading critique, name its original contribution, reconstruct one method term, identify supervision and target exposure, and propose a mechanism-specific ablation. Foundational method papers support the derivations; the separate Paper Reading seminar supplies the recent November–December 2026 robotics discussion.
