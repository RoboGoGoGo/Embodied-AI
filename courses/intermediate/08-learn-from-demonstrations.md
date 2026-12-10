# 8. Teach a Robot Through Demonstrations

Fit an action predictor from recorded robot experience and test its coverage in execution.

**Course:** Embodied AI Intermediate. **Week:** 8 of 16. **Format:** Concept session, worked-example session and CPU lab.

## What you will learn

- Specify a supervised imitation objective and its training split.
- Derive and execute a gradient step for a small linear policy.
- Separate label agreement, recovery coverage and rollout competence.

## The idea

A policy predicts recorded actions accurately but repeatedly misses grasps after a small initial error. How can training loss and execution disagree?

![Recorded observation-action pairs define a supervised loss, and a retained parameter update changes the predicted action.](../../assets/intermediate/diagrams/08-mechanism.png)

*Mechanism diagram: Recorded observation-action pairs define a supervised loss, and a retained parameter update changes the predicted action.*

### Record the information the policy will receive

A teleoperator commands the task robot through a separate interface while the recorder stores observations and command labels. Pair the available observation history with the teacher action at the correct decision time. Preserve controller semantics, units, camera identities and interventions. A measured response and a requested command are different labels; choose the one that matches the learning objective.

Split complete episodes or collection groups before choosing normalization and model settings. Adjacent video frames from one episode are strongly related. A random frame split can produce a low test loss without testing a new scene or recovery state. Fit preprocessing statistics using training records only, and carry those exact statistics with the released policy.

### Write a small imitation objective

For authored scalar features $x_i$ and teacher actions $y_i$, consider the linear predictor $\hat y_i=w x_i$. With $N$ examples, mean-squared error is

$$
L(w)=\frac{1}{N}\sum_{i=1}^{N}(w x_i-y_i)^2.
$$

Here $w$ is a trainable parameter. These scalar features simplify the calculation; a camera-based policy has a much larger input representation. The loss’s units are squared action units. A low loss measures agreement with labels under this objective, not a probability of successful placement.

### Derive the update

For one example, the derivative of squared error is $2x_i(w x_i-y_i)$. Averaging gives

$$
\frac{dL}{dw}=\frac{2}{N}\sum_i x_i(w x_i-y_i),\qquad
w_{k+1}=w_k-\eta\frac{dL}{dw}.
$$

Learning rate $\eta$ controls the step size. The index $k$ counts optimization updates rather than robot interactions. The negative gradient direction locally reduces the loss for a sufficiently small step; an arbitrarily large step can instead increase it. Inspect both the objective and actual updated predictions.

### Sequential errors change the input distribution

A policy’s actions affect its later observations. An early alignment error may put it outside the demonstration coverage, where the most familiar action is inappropriate. Recovery examples teach actions in those situations, but they add supervision and collection cost. Compare useful coverage under declared label budgets instead of assuming frame count measures information.

Multiple teacher strategies can also produce different correct actions from similar visible inputs. Their arithmetic mean may be a poor physical strategy. Extra history, missing teacher information or a representation of alternative action sequences can matter. Action chunks improve temporal representation while changing how often new information enters the decision.

### Preserve a complete candidate

A fitted weight is one component of the executable system. Keep feature extraction, normalization, action scaling, controller settings and training data identity with it. Test a frozen candidate on held-out episode conditions and report action loss, task outcomes and interventions separately. The separate browser recovery activity is a useful coverage analogy; hand-editing its rule is not the gradient-trained policy demonstrated by the CPU calculation.

## Work it through

Use pairs (1, 0.5), (2, 1.0), (3, 1.5). At w = 0, the mean-squared error is (0.25 + 1 + 2.25)/3 = 1.1667. The gradient is −4.6667. With learning rate 0.1, the first updated weight is 0.4667. Re-evaluating the same objective gives about 0.005185.

A held-out scalar input x = 1.5 has teacher action 0.75 under this authored relationship. Agreement there tests interpolation of this specified mapping, not visual understanding or a grasp under contact uncertainty.

![The actual CPU linear-policy training run reduces its squared-error objective on the authored mapping; this is not a native robot success curve.](../../assets/intermediate/diagrams/08-example.png)

*Worked-example figure: The actual CPU linear-policy training run reduces its squared-error objective on the authored mapping; this is not a native robot success curve.*

## When the demonstration comes from another body

A human demonstration is not automatically a set of robot action labels. The recorder may provide hand positions, body landmarks or joint estimates, while the learner is expected to output commands for a particular robot controller. Retargeting supplies a mapping between those representations. The choice of mapping defines part of the learning problem: preserving joint angles, preserving an absolute hand position and preserving a fraction of the arm's reach are different objectives.

Use the same calibrated base frame for two planar arms. The source has link lengths (0.60, 0.40) m and joint angles (π/2, −π/2) rad, putting its hand at (0.40, 0.60) m. Copying the angles to a target with lengths (0.45, 0.35) m puts its hand at (0.35, 0.45) m. Its endpoint error against the original target is about 0.158 m. Inverse kinematics can instead find target-body joint angles that preserve (0.40, 0.60) m. Neither result trains an imitation policy; they describe how a reference could be constructed before fitting one.

Run the optional [motion-transfer exercise](../../labs/motion_transfer.py) from a checkout of this repository:

```sh
python -B labs/motion_transfer.py --output runs/motion-transfer-first.json
```

The standard-library program prints a short comparison and retains the inputs, requested goals and tracking samples in JSON. Use a new output name on another run. Inspect `copy_joint_angles`, `preserve_absolute_goal` and `short_arm_scaled_goal`. The last condition reaches its newly scaled target with negligible error, yet remains about 0.361 m from the original target. Record both errors; choosing the smaller one after seeing the result would hide the changed task.

For a demonstration dataset, preserve the original motion, body and frame definitions, retargeting version, requested reference, rejected samples, timestamps and controller response. Split source recordings before producing related retargeted variants, so transformations of the same demonstration do not appear on both sides of the train/test boundary. Then evaluate the learned policy in execution under the original task definition. [EMR](https://arxiv.org/abs/2612.03948v1) supplies a recent research context for contact-aware kinematic retargeting; this authored two-link exercise isolates geometry and rate limits without reproducing that method or its results.

**Discuss with your partner.** Would you keep an unreachable demonstration by moving its target into the workspace? A defensible choice is to reject it with its reason, or explicitly define a new task distribution. Silently changing the target would make the resulting labels answer a different question.

## Read the code

These Python examples are self-contained. Trace the supplied inputs before comparing the expected output; the separate CPU lab provides the complete reference exercise.

### Execute one fitted-policy update

```python
pairs = [(1.0, 0.5), (2.0, 1.0), (3.0, 1.5)]
w, rate = 0.0, 0.1
gradient = 2*sum(x*(w*x-y) for x,y in pairs)/len(pairs)
w -= rate*gradient
loss = sum((w*x-y)**2 for x,y in pairs)/len(pairs)
print(f"weight: {w:.4f}")
print(f"training loss: {loss:.6f}")
```

**Expected output**

```text
weight: 0.4667
training loss: 0.005185
```

**Trace one input.** The gradient is negative, so subtracting it increases w toward 0.5. Recompute loss with the updated weight rather than printing the old objective.

### Normalize using training statistics

```python
training = [1.0, 2.0, 3.0]
mean_train = sum(training)/len(training)
new_observation = 10.0
print(f"training mean: {mean_train:.1f}")
print(f"new centred value: {new_observation - mean_train:.1f}")
```

**Expected output**

```text
training mean: 2.0
new centred value: 8.0
```

**Trace one input.** The training mean stays 2.0 when the new observation arrives. Re-fitting it using held-out observations would change the declared preprocessing and use test information.

## Your task

Run the reference from the repository root using Python and its standard library. No robot, GPU or external package is required:

```sh
python3 -B labs/semester.py --week 8 --seed 0 --output runs/semester/week-08.json
```

Before running, write a prediction. Then inspect the JSON result, change one declared condition and retain both outputs. A hand-derived gradient, training and held-out errors, a coverage comparison and the exact preprocessing/candidate definition.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=variation). Compare centred-only and recovery-covered decisions on matched starts; report which labels or human-written rules supply the correction.

The browser provides a separate deterministic kinematic analogy with structured state, swept hand/carried-block checks and seeded starts. It does not execute the Python learner, perform camera perception or simulate full robot dynamics. Keep its outcomes separate from the CPU learning records.

## Check your understanding

1. Why can increasing the learning rate make the imitation loss worse?

2. What is missing from a dataset containing only centred successful grasps?

3. What belongs with the fitted weight when exporting a policy?

4. Does the held-out scalar example establish image-based manipulation?

### Compare your reasoning

1. The local descent direction does not guarantee improvement for every step length; a large step can overshoot into higher loss.

2. It omits offset and recovery states that the learned policy may visit after its own errors.

3. Preserve input/normalization definitions, action semantics, controller identity, training lineage and the exact parameter artifact.

4. No. It tests interpolation in an authored one-dimensional mapping; image perception and contact execution are separate.

## What to submit

A hand-derived gradient, training and held-out errors, a coverage comparison and the exact preprocessing/candidate definition. Include the predicted result, executed output, exact source/candidate identity, assumptions and at least one failure or untested condition.
