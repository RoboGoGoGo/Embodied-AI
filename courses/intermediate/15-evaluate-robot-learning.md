# 15. Find Out Whether the Robot Actually Learned

Use independent evidence, uncertainty, matched comparisons and clear denominators to evaluate robot learning.

**Course:** Embodied AI Intermediate. **Week:** 15 of 16. **Format:** Concept session, worked-example session and CPU lab.

## What you will learn

- Separate training variation, rollout variation and evaluator limitations.
- Calculate descriptive rates and an assumption-dependent uncertainty interval.
- Design an ablation and retain candidate/resource identities.

## The idea

A report gives 62.5% success overall, but only one of four changed-condition attempts succeeds. Which question does the pooled number answer?

![Candidate identity, data separation, condition groups and declared resource budgets support an interpretable comparison.](../../assets/intermediate/diagrams/15-mechanism.png)

*Mechanism diagram: Candidate identity, data separation, condition groups and declared resource budgets support an interpretable comparison.*

### State the question and freeze the candidate

Name the exact program or checkpoint, input processing, controller and conditions. If adaptation is allowed during evaluation, its information and budget belong in the protocol. An identifier such as “latest” cannot support a reproducible comparison. Candidate identity should survive later training or file replacement.

Training data update parameters. Validation results can influence model and setting choices. A held-out test supports a question not used for those choices. Repeatedly inspecting failures and tuning on the same test turns it into development evidence. Holdouts must match the claimed axis: new frames, scenes, objects, instructions and bodies are not interchangeable.

### Keep rates and denominators explicit

For k successes in n declared attempts, the observed rate is $\hat p=k/n$. Record reset errors, interruptions and exclusions. Six successes out of ten scheduled attempts differs from six out of eight executed attempts when two resets failed. Both can be informative if their meanings and statuses are disclosed.

Report conditions alongside the aggregate. Four of four familiar successes and one of four changed successes pool to five of eight. The pooled estimate is arithmetically correct but does not establish reliable changed-condition performance. A mixture can change its overall score without improving every group.

### Describe uncertainty under a sampling model

For independent comparable Bernoulli trials, a Wilson interval at a chosen normal multiplier z uses

$$
c=\frac{\hat p+z^2/(2n)}{1+z^2/n},\qquad
m=\frac{z\sqrt{\hat p(1-\hat p)/n+z^2/(4n^2)}}{1+z^2/n}.
$$

The interval is $[c-m,c+m]$. Using z = 1.96 gives a conventional approximate 95% interval under that sampling model. It is not a guarantee about an arbitrary next robot attempt or a remedy for unobserved failure criteria. With n = 0 there is no observed rate to divide by.

Repeated deterministic rollouts of one checkpoint are not independent training runs. Different seeds of training expose acquisition variability; evaluation resets expose behavior under sampled starts. Clustered conditions, adaptive candidate selection and correlated trials need an appropriate analysis rather than automatic use of a binomial formula. We report between-seed standard deviation in the learning figures, explicitly labelled as such.

### Match the mechanism being tested

An ablation changes a declared component while controlling plausible alternatives. Removing a sensor-fusion module together with a camera and extra labels changes several factors. Adding recovery examples changes supervision cost. Improving a score after giving a method more interactions is useful evidence about that complete setup, not isolated proof of a better learning rule.

Declare interactions, labels, resets, optimization and human help separately where relevant. Keep raw outcomes and failure traces. An evaluator can judge only what its information supports; if object support is hidden in the video, preserve the uncertainty or collect additional evidence rather than labeling an unseen event confidently.

### Treat the starting state as part of the task

Consider two reports about moving a block to a tray. One begins with the block already grasped; the other begins with the block resting on a table. Equal final success rates would describe different capabilities.

| Starting condition | What success can establish | What it leaves untested |
|---|---|---|
| Block held by the gripper | Transport and placement under the declared grasp | Finding a grasp and picking up the block |
| Block on the table | The complete tested pick-and-place sequence | Transfer to untested objects, starts or robots |

A [foundational HER experiment](https://arxiv.org/abs/1707.01495v3) makes half its pick-and-place training starts a recorded grasped state. That is exploration assistance rather than a supplied movement trajectory. Report assisted training starts separately from the starting distribution of the final evaluation; neither should be inferred from the task name.

**Check the comparison.** Method A needs 200 attempts after grasp-assisted training, while B needs 300 without that assistance. Which learner is more interaction-efficient? The attempt counts alone cannot isolate that question. First match or separately report the starting-state assistance, its preparation cost and the final test condition.

## Work it through

For k = 5 and n = 8, the observed success rate is 0.625. The Wilson interval with z = 1.96 is approximately 0.306–0.863. Its width reflects limited independent data under the binomial assumptions; it does not account for a biased set of conditions or an incorrect success checker.

For a separate dataset of ten scheduled attempts with six successes, two task failures and two reset errors, report scheduled success 6/10 and execution-conditional success 6/8, plus both error categories. Choose these statistics before inspecting which looks better.

![Five successes in eight authored independent trials give an approximate Wilson interval from 0.306 to 0.863 under the stated binomial model.](../../assets/intermediate/diagrams/15-example.png)

*Worked-example figure: Five successes in eight authored independent trials give an approximate Wilson interval from 0.306 to 0.863 under the stated binomial model.*

### Compare the same layouts

In [RobotDLSS, Appendix C.2](https://arxiv.org/pdf/2612.14021v2), two pick-and-place policies learned from the same simulated episodes with different training images. The authors ran both on each of 30 physical layouts. Reconstruct each success rate from the paired outcomes.

| Outcome on a layout | Layouts |
| --- | ---: |
| Both policies succeeded | 12 |
| Only the policy trained on re-rendered images succeeded | 7 |
| Only the original policy succeeded | 2 |
| Both failed | 9 |

**Which counts determine the improvement?** The shared successes contribute equally to both totals. Success rose from (12 + 2)/30 to (12 + 7)/30. Subtracting gives (7 − 2)/30, or 16.7 percentage points. The policies disagreed on nine layouts, even though the net gain was only five.

**Try changing the test mix.** The banana accounted for five layouts, with five successes after re-rendering and one before. Without those layouts the rates are 14/25 and 13/25, a difference of four percentage points. Keep the full result and show this calculation alongside it. It tells us how much the measured gain depends on one object. A separate interval for each policy would lose the information about which layouts changed outcome.

## Read the code

These Python examples are self-contained. Trace the supplied inputs before comparing the expected output; the separate CPU lab provides the complete reference exercise.

### Calculate an uncertainty interval

```python
from math import sqrt
k, n, z = 5, 8, 1.96
p = k/n
denominator = 1 + z*z/n
centre = (p + z*z/(2*n))/denominator
margin = z*sqrt(p*(1-p)/n + z*z/(4*n*n))/denominator
print(f"rate: {p:.3f}")
print(f"Wilson interval: {centre-margin:.3f} to {centre+margin:.3f}")
```

**Expected output**

```text
rate: 0.625
Wilson interval: 0.306 to 0.863
```

**Trace one input.** The interval uses the supplied independent-trial model. Its bounds differ from a statement that success is guaranteed at the observed 62.5% rate.

### Preserve two denominators

```python
records = ["success"]*6 + ["task failure"]*2 + ["reset error"]*2
successes = records.count("success")
executed = len(records) - records.count("reset error")
print(f"scheduled: {successes}/{len(records)}")
print(f"execution-conditional: {successes}/{executed}")
```

**Expected output**

```text
scheduled: 6/10
execution-conditional: 6/8
```

**Trace one input.** Reset errors remain in the scheduled population but are separately excluded from the execution-conditional statistic. Their count must still be reported.

## Your task

Run the reference from the repository root using Python and its standard library. No robot, GPU or external package is required:

```sh
python3 -B labs/semester.py --week 15 --seed 0 --output runs/semester/week-15.json
```

Before running, write a prediction. Then inspect the JSON result, change one declared condition and retain both outputs. A frozen protocol, condition-level raw outcomes, justified uncertainty analysis and one mechanism-specific ablation.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=variation). Freeze two programs before the checks, export all seed outcomes and state what these deterministic cases can and cannot establish statistically.

The browser provides a separate deterministic kinematic analogy with structured state, swept hand/carried-block checks and seeded starts. It does not execute the Python learner, perform camera perception or simulate full robot dynamics. Keep its outcomes separate from the CPU learning records.

## Check your understanding

1. What assumption makes the Wilson interval inappropriate for repeated identical deterministic trials?

2. Why report both condition-level and pooled counts?

3. How can evaluation leakage occur without changing a training data file?

4. What would isolate the benefit of a model update from fresh observations?

### Compare your reasoning

1. Those trials do not supply independent comparable Bernoulli samples of the intended varied population.

2. The aggregate describes the mixture and can conceal systematic failures in a relevant condition group.

3. Repeatedly using test outcomes to choose settings or candidates makes those outcomes part of development.

4. Compare updated-model replanning against fixed-model replanning with the same fresh observations and budgets.

## What to submit

A frozen protocol, condition-level raw outcomes, justified uncertainty analysis and one mechanism-specific ablation. Include the predicted result, executed output, exact source/candidate identity, assumptions and at least one failure or untested condition.
