# 14. Practice Across Different Situations

Generate traceable task variations and distinguish coverage, curricula, adaptation and simulation evidence.

**Course:** Embodied AI Intermediate. **Week:** 14 of 16. **Format:** Concept session, worked-example session and CPU lab.

## What you will learn

- Specify seeded variation and preserve generation lineage.
- Separate configuration generation from executed episode evidence.
- Measure transfer cost and earlier-skill retention under declared changes.

## The idea

A generator creates thousands of scene files. Has the robot acquired thousands of useful demonstrations, or only thousands of configurations?

![Seeded configurations, executable behavior, recorded episodes and learning updates are distinct stages with explicit lineage.](../../assets/intermediate/diagrams/14-mechanism.png)

*Mechanism diagram: Seeded configurations, executable behavior, recorded episodes and learning updates are distinct stages with explicit lineage.*

### Separate task, environment, body and experience

A reusable experience pipeline should name a task goal, environment configuration, robot/controller interface, executable behavior and recording contract. Changing a camera pose differs from changing friction, an instruction or the body. Give each axis an explicit parameter and retain its value with the result. A filename alone does not say what varied.

A scene configuration is not an executed episode. To produce experience, a declared backend must reset that configuration, execute commands and record observations and outcomes. A camera render is not automatically a teacher action label. A successful task program may generate demonstrations, but its designed knowledge and any privileged simulator state are part of the supervision supplied.

### Make variation inspectable

A random seed makes a specified generator repeatable; it does not define the semantic distribution by itself. State the ranges, sampling rules and coupled constraints. For an object x-coordinate drawn uniformly from limits a and b,

$$
x=a+(b-a)U,\qquad U\sim\mathrm{Uniform}(0,1).
$$

The generator in this week samples object x from 0.10–0.30 m and divider height from 0.10–0.14 m. It outputs configurations only. The browser supplies a separate executable kinematic activity. Neither reference claims friction or full robot dynamics that it does not simulate.

### Define splits before selecting a candidate

Development and held-out seed sets should be disjoint:

$$
S_{\mathrm{dev}}\cap S_{\mathrm{test}}=\varnothing.
$$

This prevents exact seed reuse under the same generator. It does not establish new objects, dynamics, tasks or bodies. If the test asks about a new camera mounting, explicitly hold out that mounting relationship rather than relying on a new random integer. Preserve collection-session groups and failures so later selection does not hide the actual acquisition cost.

A curriculum changes the experience distribution over training. It can make difficult stages more accessible, but the curriculum schedule is additional design information. Record when task difficulty, reset rules or intervention policy changes. Compare budgets in environment interactions and other meaningful resources rather than only naming a number of “rounds.”

### Evaluate reuse and adaptation separately

A frozen policy, a supplied calibration, a trained input adapter and policy fine-tuning are different interventions. Declare what was allowed to observe and change in the target setting. Target success alone can hide forgetting on earlier conditions. Recheck relevant source capability and report both gains and losses.

Domain randomization can expose a learner to a declared family of simulated conditions. It does not prove that this family covers real sensor or physical variation. Simulation-to-reality claims need corresponding evidence. Treat discrepancies as diagnostic information: an object-placement error may reflect perception, geometry, dynamics or an interface mismatch rather than one generic “domain gap.”

### Preserve a useful generated record

At minimum retain task/configuration identity, seed, backend and controller versions, observation/action semantics, behavior source, intervention records and outcomes. Keep rejected or incomplete attempts with a reason. A large successful-only dataset can hide recovery gaps and the cost of generating its accepted portion.

## Work it through

Generate development seeds 0,1,2 and held-out seeds 100,101,102 from the same stated ranges. Their identifiers are disjoint, but they still test the same generator family. Plot the resulting object position and divider height rather than calling one group a new environment.

If 100 scheduled attempts produce 70 completed recordings, 20 task failures and 10 reset errors, report all 100 statuses. Whether the 20 failures are useful training data depends on their contents and objective; they do not disappear from the collection-cost denominator.

![Development and held-out seeds sample the same declared object-position and divider-height ranges; fresh seeds alone do not establish a new embodiment.](../../assets/intermediate/diagrams/14-example.png)

*Worked-example figure: Development and held-out seeds sample the same declared object-position and divider-height ranges; fresh seeds alone do not establish a new embodiment.*

## Read the code

These Python examples are self-contained. Trace the supplied inputs before comparing the expected output; the separate CPU lab provides the complete reference exercise.

### Generate reproducible configurations

```python
import random

def scene(seed):
    rng = random.Random(seed)
    return round(rng.uniform(0.10, 0.30), 4)

print(scene(7) == scene(7))
print(0.10 <= scene(7) <= 0.30)
```

**Expected output**

```text
True
True
```

**Trace one input.** A local seeded generator reproduces its own draw without altering global random state. The range check concerns only one configured parameter, not executed robot behavior.

### Check seed separation

```python
development = {0, 1, 2}
heldout = {100, 101, 102}
print("disjoint:", development.isdisjoint(heldout))
accepted, failures, reset_errors = 70, 20, 10
print("scheduled:", accepted + failures + reset_errors)
```

**Expected output**

```text
disjoint: True
scheduled: 100
```

**Trace one input.** The sets have no shared identifiers, but their semantic distribution can still match. Adding all attempt categories keeps the collection denominator visible.

## Successful-only data can change the problem

The following numbers are an authored arithmetic example, not a measured experiment. Request 80 easy layouts and 20 difficult layouts. Suppose the teacher succeeds on 72 easy layouts and four difficult layouts.

| Layout group | Requested attempts | Successful teacher episodes |
|---|---:|---:|
| Easy | 80 | 72 |
| Difficult | 20 | 4 |
| Total | 100 | 76 |

Difficult layouts were 20% of the requested practice but only about 5.3% of the successful episodes. Keeping only successful demonstrations therefore changes the learning distribution. Saving the 24 unsuccessful attempts still matters for understanding that change, even when their actions are not imitation targets.

**Work it through.** A student succeeds on 90% of easy test layouts and 30% of difficult ones. With equally common groups, success is

$$
0.5(0.9)+0.5(0.3)=0.60.
$$

If a test instead uses the teacher's successful-layout proportions, the same student appears to achieve

$$
\frac{72}{76}(0.9)+\frac{4}{76}(0.3)\approx0.868.
$$

The policy did not change. The test distribution did. Report collection yield by condition and test on the intended deployment distribution, rather than using the successful training pool as the final benchmark.

## Your task

Run the reference from the repository root using Python and its standard library. No robot, GPU or external package is required:

```sh
python3 -B labs/semester.py --week 14 --seed 0 --output runs/semester/week-14.json
```

Before running, write a prediction. Then inspect the JSON result, change one declared condition and retain both outputs. A generator specification, disjoint development/test groups, complete collection statuses and a source/target adaptation protocol.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=sorting). Execute the declared two-object program across the three teaching seeds, export outcomes and distinguish its episodes from the CPU configuration samples.

The browser provides a separate deterministic kinematic analogy with structured state, swept hand/carried-block checks and seeded starts. It does not execute the Python learner, perform camera perception or simulate full robot dynamics. Keep its outcomes separate from the CPU learning records.

## Check your understanding

1. What is missing when a repository contains scene configurations but no trajectories?

2. Does a new seed establish a new robot body?

3. What should accompany a curriculum comparison?

4. Why evaluate source conditions after target adaptation?

### Compare your reasoning

1. It lacks executed observations/actions, timing, intervention records and outcomes under a declared backend.

2. No. It changes only the quantities the generator defines; body changes must be specified explicitly.

3. Record the schedule, reset/task changes, interactions, interventions and fixed-control comparison.

4. Target gains can coincide with loss of earlier capability, so retention needs its own evidence.

## What to submit

A generator specification, disjoint development/test groups, complete collection statuses and a source/target adaptation protocol. Include the predicted result, executed output, exact source/candidate identity, assumptions and at least one failure or untested condition.
