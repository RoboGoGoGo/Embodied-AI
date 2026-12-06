# 1. Make Decisions with Incomplete Robot Observations

Derive a belief update and identify which observations are available when a robot acts.

**Course:** Embodied AI Advanced. **Week:** 1 of 16. **Level:** Advanced. **Format:** Derivation, numerical checks, CPU lab and research discussion.

## What you will learn

- Formulate a manipulation episode as a partially observed decision problem.
- Derive a Bayesian belief update from conditional independence assumptions.
- Prove a memoryless limitation and audit information leakage.

## The idea

![A belief update separates dynamics prediction from measurement correction; duplicated frames are not independent evidence.](../../assets/advanced/diagrams/01-mechanism.png)

*Mechanism diagram: A belief update separates dynamics prediction from measurement correction; duplicated frames are not independent evidence.*

### Start at a partially hidden grasp

A wrist camera loses sight of a cube when the gripper approaches. Two images can look identical even though one attempt has a secured grasp and the other has an empty hand. Lifting in both cases is a policy decision under incomplete information. A larger network cannot recover evidence that never reaches it. Force measurements, an earlier view or a diagnostic motion might distinguish the cases, but their availability and cost belong in the problem definition.

Let the hidden physical state contain joint position and velocity, object pose and contact mode. An observation is produced by sensors after a transition. We use the ordering: receive observation, update estimate, choose action, transition, receive the next observation. A dataset with a different ordering must be translated explicitly. Otherwise the learner can accidentally use a post-grasp measurement to decide the preceding grasp.

### Derive an information state

A POMDP specifies states, actions, transition kernel, observation kernel, reward, discount and initial-state distribution. Assume the hidden state is Markov, the next observation is conditionally independent of earlier history given the next state, and the transition depends only on current state and action. Define the available history and belief as

$$
h_t=(o_0,a_0,\ldots,a_{t-1},o_t),\qquad b_t(s)=P(s_t=s\mid h_t).
$$

Prediction marginalizes the previous state. Conditioning on the new observation then gives

$$
b_{t+1}(s')=\frac{O(o_{t+1}\mid s')\sum_s T(s'\mid s,a_t)b_t(s)}{\sum_{\bar s}O(o_{t+1}\mid\bar s)\sum_sT(\bar s\mid s,a_t)b_t(s)}.
$$

The denominator normalizes a probability distribution; it also detects an observation assigned zero probability by the model. For continuous state, replace sums with integrals. A learned recurrent vector is an approximate information state. Calling it a belief does not establish calibrated probabilities or sufficient statistics.

A policy over beliefs can maximize expected reward. With a correct model, a belief contains the history information needed for future decisions. This sufficiency statement depends on the chosen state and model. Hidden friction that changes within an episode, or delayed observations without timestamp state, can invalidate the assumed Markov description.

### Separate a limitation from an optimization failure

Suppose two equally likely hidden states yield the same current observation. Left is uniquely successful in one and right in the other. Any memoryless randomized policy has average success at most one half: putting probability p on left gives success (p + 1 − p)/2. A history cue can remove this ambiguity if it is informative and retained. This is an information limitation rather than proof that a particular optimizer failed.

History can also hurt. A stale cue after an object has moved is evidence about the wrong state unless the transition model accounts for that movement. Compare a memoryless baseline, a history model and a privileged-state baseline under the same action budget. The privileged model is a diagnostic upper reference, not a deployable sensor solution.

### Work it through

For a fixed hidden bit with prior 0.5, a sensor reports the correct bit with probability 0.8. One positive reading gives posterior 0.8. A second conditionally independent positive reading gives 0.941176. Reusing the same cached camera frame twice is not two independent readings; applying the same update twice would overstate certainty. A camera dropout, a changed extrinsic transform and repeated stale frames therefore need separate interventions.

![The exact fixed-bit Bayesian posterior changes over four independent readings under a known 0.8-accurate observation model.](../../assets/advanced/diagrams/01-example.png)

*Reference figure: Read its axes and scope label. The underlying executed values and source hash are retained in the repository’s figure data.*

## Reference observation

The executed fixed-bit posterior rises from 0.5 to about 0.941 after two positive readings, then falls after a negative reading. This is a numerical Bayesian update with known likelihoods, not a learned sensor model. Check how a reused frame would create false confidence.

## Read the code

These self-contained Python examples need only the standard library. Their expected output is executed and checked during local validation. The separate complete lab uses CPU PyTorch.

### Numerical check 1

```python
prior, likelihood = 0.5, 0.8
for _ in range(2):
    prior = likelihood*prior / (likelihood*prior + (1-likelihood)*(1-prior))
    print(f"belief={prior:.6f}")
```

**Expected output**

```text
belief=0.800000
belief=0.941176
```

**Trace one input.** The second update multiplies new independent evidence; repeating a cached frame violates that assumption.

### Numerical check 2

```python
import math
p = 0.8
entropy = -p*math.log2(p)-(1-p)*math.log2(1-p)
print(f"entropy={entropy:.6f} bits")
print(f"best memoryless success={(0.3+0.7)/2:.1f}")
```

**Expected output**

```text
entropy=0.721928 bits
best memoryless success=0.5
```

**Trace one input.** An uncertain belief has positive entropy; randomizing between two indistinguishable states still cannot exceed 0.5 average success.

## Your task

Run the fixed-hidden-bit filter. Change the sensor model and compare a genuinely new reading with an accidentally reused reading. Extend the model with a hidden-state flip probability and implement prediction before correction. Report posterior calibration over many generated sequences, not just confidence on one trace. The supplied reference executes the no-transition case; the flip model is your assessed extension.

From the repository root, after the [isolated Advanced lab setup](README.md#cpu-lab-setup):

```sh
python -B labs/graduate.py --week 1 --seed 0 --output runs/graduate/week-01-seed-0.json
```

The command refuses an existing output or checkpoint path. Choose a new name for another attempt. JSON retains conditions and numerical results; the adjacent PyTorch file retains candidate weights and available optimizer states for inspection. It is not a complete training-resume implementation. The lab uses authored synthetic states/data and disclosed reward or target supervision, rather than a native robot simulator.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=precision). Use a hand-written program to illustrate the lesson’s information, action or evaluation question. Freeze the program before comparing the three declared starts, then export code and traces. Explain which assumptions differ from the Python experiment.

The browser is a deterministic kinematic teaching analogy. It does not run PyTorch, train the neural candidates, perform image perception or reproduce native robot physics. Keep browser results in a separate evidence table.

## Check your understanding

1. Derive the two-state update when the hidden bit flips with probability 0.1 before each new observation.

2. Prove the 0.5 memoryless bound and state exactly which change would invalidate it.

3. Design a sensor comparison that distinguishes dropout, stale frames and camera relocation.

### Compare your reasoning

1. First predict bminus = 0.1 + 0.8b, then apply the likelihood normalization. Prediction moves an extreme belief toward 0.5.

2. The identical observation forces the same action distribution in both states; unequal priors or an informative extra observation changes the bound.

3. Intervene separately on presence, capture time and geometry. Hold task resets, action budget and policy selection rules fixed; retain timestamps and calibration versions.

## What to submit

A derivation with assumptions, the two numerical checks, the exact executed lab report/candidate, a controlled comparison and a failure analysis. Distinguish the provided baseline from your implemented extension and a proposed native study. Include training/data/evaluation budgets, independent-seed results where appropriate and a claim limited to the tested conditions. Keep unsuccessful attempts.

## Primary reading

[RoboticsBook: perception and probabilistic inference](https://www.roboticsbook.org/) provides a robotics-oriented reference. Locate a Bayes-filter derivation and match its transition/measurement ordering to this lesson. For current research, compare the sensor-access assumptions in the separate [Paper Reading course](../paper-reading/README.md).

For the reading critique, name its original contribution, reconstruct one method term, identify supervision and target exposure, and propose a mechanism-specific ablation. Foundational method papers support the derivations; the separate Paper Reading seminar supplies the recent November–December 2026 robotics discussion.
