# 8. Measuring Robot Learning

Read success rates and distinguish pooled from condition-level results.

**Course:** Embodied AI Basics. **Format:** Illustrated reading. **Study time:** about 25–40 minutes, including the questions.

## What you will learn

- Define an evaluation candidate, test conditions, denominator and outcome rule.
- Separate return, completion, quality, generalization and acquisition cost.
- Interpret condition-level results, small samples, leakage and matched controls.

## The idea

A report says 62.5% success, while almost every changed-condition attempt fails. What does the single average conceal?

A robot video can show that one attempt happened. Evaluation asks a more specific question: how did a defined system perform across a defined set of attempts, under a rule chosen before the outcomes were known? The quality of that question determines which conclusions the result can support.

![Matched workcell scenes vary object position, clutter and illumination. Evaluation should report which conditions were tested.](../../assets/basics/08-evaluation-conditions.webp)

*Matched workcell scenes vary object position, clutter and illumination. Evaluation should report which conditions were tested. AI-generated illustration.*

### Specify what is being tested

Identify the exact candidate: checkpoint or program, relevant model settings, observation processing and controller interface. “The latest model” is not a stable identity. If a candidate changes during the test, explain the allowed adaptation and its resource budget.

Conditions include the robot, task, objects, starting states, camera geometry, physical parameters, action timing and any assistance. A different random seed is a new random draw under a particular setup; it is not automatically a different task, body or environment.

A declared success rule should state relevant final relations and intermediate events. A success judgment based only on the hand ending near a target answers a different question from one that checks supported placement after release.

### Metrics measure different things

| Quantity | What it helps answer | What it does not establish alone |
| --- | --- | --- |
| Task-success rate | How often the declared goal was met | Execution quality, cost or broad generalization |
| Return | How much reward accumulated under a definition | That the human-intended task was completed |
| Action or prediction loss | How well an objective was fitted | Closed-loop task competence |
| Completion time or action count | Resource use during attempts | The cost of acquiring the policy |
| Collision, drop or retry records | Particular aspects of execution | Events absent from the observations |
| Interaction and human-help budget | Acquisition cost | Competence on an unrelated future setup |

Keep the raw outcomes behind aggregate metrics. An evaluator cannot recover missing force evidence merely by giving a confident quality score. If a criterion is unobservable, mark that limitation or collect the needed measurement.

### Denominators and unavailable attempts

A success rate needs a numerator and denominator. Decide how failed resets, interrupted attempts and infrastructure errors are handled before examining results. There is no single denominator that answers every question, but silently excluding inconvenient attempts changes the result.

For an all-scheduled-attempts protocol, six successes from ten scheduled attempts is 6/10 even if two attempts could not reset. An execution-conditional statistic might instead report six successes among eight executed attempts, while separately reporting the two reset errors. State which question each statistic answers.

### Development, validation and held-out evaluation

Training data update the learner. Validation or development results can influence model choices. A held-out test asks about performance on conditions not used for those choices. Repeatedly inspecting test failures and tuning against them turns that test into development evidence.

Splits should match the intended claim. A new-frame split within familiar episodes does not establish new-scene transfer. A new-object split does not establish a new robot body. Naming the generalization axis is more informative than using “unseen” without explanation.

### Matched comparisons and ablations

A comparison should control plausible alternative explanations. If a new method uses twice the demonstrations, a better camera and a longer action budget, the result may be useful, but it does not isolate its proposed policy mechanism.

An **ablation** changes or removes a particular component to investigate its contribution. A meaningful comparison preserves relevant resources and interfaces or reports where they differ. If a component requires extra supervision, count that information rather than hiding it inside a supposedly matched baseline.

Matched initial states can also make failure diagnosis clearer. Comparing instruction variants from the same scene is different from comparing unrelated starts where both target difficulty and language changed.

### Repeated attempts and uncertainty

Ten attempts from one trained checkpoint assess that checkpoint under sampled conditions. Ten independently trained candidates also expose variation in learning. Repeating one deterministic trajectory ten times does not create ten independent tests of diverse circumstances.

Small samples are sensitive to individual outcomes. Eight successes in ten attempts is an observed 80%; one additional failure changes the estimate to 8/11, about 72.7%. Neither value is a guarantee for the next attempt. Use uncertainty estimates appropriate to the sampling and dependence structure when making stronger comparisons.

An average can also hide systematic failures. Report groups that correspond to the question being studied, such as familiar versus changed lighting or source versus target embodiment. Selecting groups only after searching for a favorable story needs to be disclosed.

## Work it through

![Distinct training, validation and held-out test groups serve different roles; familiar trials succeed four out of four while changed trials succeed one out of four.](../../assets/basics/diagrams/08-evaluation-splits.png)

*Filled check marks denote success; crosses denote failure. The authored 5/8 pooled result hides a large condition difference. The data-group boxes above describe separate roles, not a flow of shared episodes between splits.*

The following counts are authored teaching examples, not measurements from the pictured scenes.

| Condition | Scheduled attempts | Successes | Observed rate |
| --- | --- | --- | --- |
| Familiar arrangement | 4 | 4 | 100% |
| Changed arrangement | 4 | 1 | 25% |
| Pooled | 8 | 5 | 62.5% |

The pooled value is mathematically correct, but it hides the condition-level difference. It cannot establish reliable transfer to changed arrangements. Four attempts per condition also leave considerable uncertainty about future performance.

Now compare two learning methods. A reaches 7/10 task successes after 100 collection attempts; B reaches 7/10 after 1,000. The final observed rates are equal in this small test, while the collection costs differ. If A also received 50 human corrections and B received none, neither interaction count alone describes the total resource difference.

Finally, suppose a video evaluator labels a placement successful, but the object disappears behind the tray wall before release. The video may not establish supported placement. Preserve the uncertain judgment and seek additional evidence rather than converting an unseen event into an exact success label.

### Worked example: change one cause at a time

Suppose a new robot succeeds after you both add recovery examples and enable a force sensor. The result alone cannot tell you which change helped. Use four conditions instead:

| Training examples | Without force feedback | With force feedback |
|---|---|---|
| Direct successful motions | Condition A | Condition B |
| Motions that include recovery | Condition C | Condition D |

Compare A with C to study the examples while holding sensing fixed. Compare C with D to study force feedback with the same kind of examples. Compare the size of those improvements to ask whether the two changes work together. These are proposed conditions, not measured results.

Keep the task, test layouts and evaluation rule comparable. If testing starts with a peg already grasped, the result concerns insertion; it does not also show that the robot can find and pick up the peg. [FINEST](https://arxiv.org/abs/2612.04960v1) provides a recent research example of separating demonstration behavior from execution-time sensing. The table above stands on its own without reading the paper.

### Same score, different failures

A robot has ten chances to put a cup on a tray. You save each starting layout and run both the old and the new controller on it. Both score 8 out of 10. Did the update change anything?

| Starting layouts | Old controller | New controller |
| --- | --- | --- |
| 1 to 6 | Succeeds | Succeeds |
| 7 and 8 | Misses | Succeeds |
| 9 and 10 | Succeeds | Misses |

**Pick four layouts to replay before reading on.** Which ones could teach you what changed?

Start with layouts 7 to 10 and compare the two runs for each. The update fixed two misses and introduced two others. Check the first frame for a shifted cup, then watch where the fingers close. If the cup started closer to the robot on the second run, a change in the reset could explain the gain. Matching the layout number is only useful if the scene really was restored.

These are invented trials. [Intermediate week 15](../intermediate/15-evaluate-robot-learning.md#compare-the-same-layouts) applies the same idea to a published robot experiment.

## Read the code

These short Python examples are explained on the page. Their inputs and outputs are provided, so you can follow them without running anything.

### Keep condition-level results

These authored outcomes illustrate an aggregate that hides a condition-level difference.

```python
outcomes = {
    "familiar": [True, True, True, True],
    "changed": [True, False, False, False],
}
for condition, rows in outcomes.items():
    print(f"{condition}: {sum(rows)}/{len(rows)}")
all_rows = []
for rows in outcomes.values():
    all_rows.extend(rows)
print(f"pooled: {sum(all_rows) / len(all_rows):.1%}")
```

**Expected output**

```text
familiar: 4/4
changed: 1/4
pooled: 62.5%
```

**Trace one input.** Python counts `True` as 1 and `False` as 0 when summing these lists. The first group contributes four successes, the second one. `extend` copies each group’s rows into the pooled list, giving five successes in eight attempts.

Python counts `True` as one and `False` as zero in this sum. The code is a reporting calculation, not new evidence of robot capability.

### Expose the denominator choice

The scheduled and execution-conditional statistics answer different questions. Neither should silently discard reset errors.

```python
records = ["success"] * 6 + ["task_failure"] * 2 + ["reset_error"] * 2
successes = records.count("success")
executed = 0
for result in records:
    if result != "reset_error":
        executed += 1
print(f"scheduled: {successes}/{len(records)}")
print(f"executed: {successes}/{executed}")
print(f"reset errors: {records.count('reset_error')}")
```

**Expected output**

```text
scheduled: 6/10
executed: 6/8
reset errors: 2
```

**Trace one input.** There are ten scheduled records. The loop counts every record except a reset error as executed, giving eight. Six successes therefore appear over two explicitly different denominators.

The outcome labels encode a declared example protocol. Real records can include other interruption types, so the handling rule must be specified for the actual evaluation.

## Think it through

1. Write an evaluation specification for placing a cup: candidate identity, conditions, success rule, attempts and interruption handling.
2. A method improves its pooled score while its changed-camera score falls. Explain why both facts belong in the report.
3. Design an ablation for a new sensor-fusion component. Name the information and resources that should be controlled.
4. Explain the difference between repeated rollouts from one checkpoint and independent training runs.

### Compare your reasoning

1. Name the checkpoint/program and processing/controller versions, robot and scene conditions, supported-placement rule, scheduled attempt count and treatment of reset errors, timeouts and human interventions. Freeze those choices before reviewing the result.

2. The pooled improvement describes the tested mixture; the changed-camera decline reveals a particular weakness. Averages can change with the mixture and conceal subgroup failures, so retain the condition counts and the overall denominator.

3. Compare fusion with a declared no-fusion baseline under matched starts, available sensor streams, control timing, training data and budgets. If removing fusion also removes a sensor or extra supervision, report that change rather than claiming a single isolated mechanism.

4. Rollouts from one checkpoint sample execution conditions for that candidate. Independent training runs also expose variation in acquisition. Repeating a deterministic start does not create independent evidence about many conditions or training outcomes.

## Check your understanding

1. **Can a single successful attempt establish reliability?** It establishes that observed attempt’s success under its conditions. Reliability needs relevant repeated evidence and an account of uncertainty.
2. **Is a reset error a task failure?** That depends on the declared statistic. It must still be reported; silently removing it is not a neutral choice.
3. **Does a held-out seed establish a held-out embodiment?** No. The seed only changes what the setup defines it to change.
4. **Does a matched final score imply equally effective learning?** No. Acquisition cost, supervision and variation across training runs can differ even when an observed final metric matches.

## Explain it in your own words

Write a short result claim with its scope, denominator, condition-level counts, uncertainty and acquisition cost. Then state one broader conclusion that the evidence would not support.

## Optional deeper reading

[RoboGrade’s recent reading guide](../paper-reading/README.md) considers execution quality beyond binary success. [Gymnasium’s environment interface](https://gymnasium.farama.org/api/env/) illustrates a software distinction between task termination and externally imposed truncation.

[Original extended notes](../../chapters/08-measuring-robot-learning.md) provide additional discussion. The explanation, calculations and questions above stand on their own; software exercises remain separate lab activities.
