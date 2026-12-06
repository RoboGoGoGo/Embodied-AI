# 1. Give a Robot a Task

Turn a manipulation request into observable goals, action contracts and an auditable episode.

**Course:** Embodied AI Intermediate. **Week:** 1 of 16. **Format:** Concept session, worked-example session and CPU lab.

## What you will learn

- Separate a task goal from a command and a measurement.
- Declare reset conditions, timing, permitted information and completion evidence.
- Locate a failure in the sensing–decision–control chain.

## The idea

A robot closes its gripper and announces success, but the requested cup remains on the table. What exactly should the system have checked?

![The measurement, estimate, policy, controller and physical outcome have distinct roles in a feedback system.](../../assets/intermediate/diagrams/01-mechanism.png)

*Mechanism diagram: The measurement, estimate, policy, controller and physical outcome have distinct roles in a feedback system.*

### Start with an observable change

The semester follows a small manipulation task: move the requested object to a support and release it. A mobile reaching example will help isolate control and learning calculations. Begin by describing the physical result, not by choosing a model. The object, destination, permitted contacts and observation period all change what counts as completion. A cup held above a shelf and a cup resting on it are different states.

Write a **task contract** with a start distribution, observation interface, action interface, outcome rule and attempt boundary. A reset may sample an object position rather than supply one fixed start. An episode is one attempt, not one camera frame or one optimizer step. Distinguish a task failure from a timeout, missing observation or unsuccessful reset, and keep the corresponding record.

### Trace the robot system

A sensor produces a measurement; an estimator interprets it; a policy selects an action; a controller attempts to realize it. The world then changes and produces another observation. A task planner may select the next stage. These are functional roles rather than a requirement for five independent software packages. A learned policy can combine roles, but their information and physical meanings still need to be inspected.

The command is a request. The measured response is evidence about execution. An action acknowledgement is neither a contact observation nor an object-state measurement. Logs should connect these quantities through timestamps and stable episode identifiers. Record the selected candidate and controller conventions so a later reader can interpret the numbers.

### Define completion without pretending to observe everything

For a simple teaching task, let $C$, $S$ and $R$ be Boolean checks for the correct object, supported placement and release. The declared predicate is

$$
\mathrm{success}=C\land S\land R.
$$

The symbol $\land$ means all conditions must hold. These flags must come from an available measurement or a declared evaluator. In a simulator the evaluator may inspect hidden object state while the policy receives cameras. Document that asymmetry. A visibility gap should produce an unknown judgment when support cannot actually be established, rather than a confidently invented flag.

### Keep programmed and learned behavior distinct

Your first controller can be hand-written. It is a useful baseline and a way to diagnose the contract. Later we will change parameters from experience and identify what was retained. Correcting a command from fresh feedback does not by itself establish learning. Keep an unmodified baseline available when testing the effect of a later update.

Use the same habit throughout the semester: identify the information available at decision time, the requested action, the observed consequence and the criterion used to judge it. This is the bridge between readable code and interpretable robot behavior.

## Work it through

Consider a six-stage attempt: approach, grasp, lift, carry, release and verify. The gripper closes at 1.00 s, the cup is observed on the table at 1.10 s, and the hand rises at 1.20 s. The close command returned normally, but object motion did not support a successful grasp. The earliest unsupported stage transition is grasp → lift.

A camera image captured at 0.95 s can inform a command at 1.00 s. A frame captured at 1.05 s cannot causally be that command’s input. It can instead be subsequent feedback. Preserve capture time and decision time rather than calling both “step 3.”

![A capture before the decision is a possible input; a later capture is feedback rather than causal training input.](../../assets/intermediate/diagrams/01-example.png)

*Worked-example figure: A capture before the decision is a possible input; a later capture is feedback rather than causal training input.*

## Read the code

These Python examples are self-contained. Trace the supplied inputs before comparing the expected output; the separate CPU lab provides the complete reference exercise.

### Check a declared outcome

```python
def success(correct_object, supported, released):
    return correct_object and supported and released

print(success(True, False, False))
print(success(True, True, True))
```

**Expected output**

```text
False
True
```

**Trace one input.** The first attempt lacks support and release, so all conditions do not hold. The second passes all three supplied checks. The function does not acquire the observations that establish the flags.

### Check causal image selection

```python
decision_s = 1.00
captures_s = [0.95, 1.05]
usable = [time for time in captures_s if time <= decision_s]
print(usable)
print(f"age: {decision_s - usable[-1]:.2f} s")
```

**Expected output**

```text
[0.95]
age: 0.05 s
```

**Trace one input.** Only 0.95 s is at or before the decision. Its age is 0.05 s. This checks one clock domain; synchronization between devices remains a separate requirement.

## Your task

Run the reference from the repository root using Python and its standard library. No robot, GPU or external package is required:

```sh
python3 -B labs/semester.py --week 1 --seed 0 --output runs/semester/week-01.json
```

Before running, write a prediction. Then inspect the JSON result, change one declared condition and retain both outputs. A task contract, one annotated episode and a failure diagnosis distinguishing command, response and outcome.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=transfer). Specify the observation/action contract, then export a starter trial and identify which observations establish grasp and supported release.

The browser provides a separate deterministic kinematic analogy with structured state, swept hand/carried-block checks and seeded starts. It does not execute the Python learner, perform camera perception or simulate full robot dynamics. Keep its outcomes separate from the CPU learning records.

## Check your understanding

1. A close command succeeds but the object does not move. Which recorded signals would you inspect?

2. Write a completion rule for a shelf placement that cannot be satisfied by hovering.

3. An episode times out before release. How should it appear in a result table?

4. Why can a correct JSON shape still describe an incompatible controller?

### Compare your reasoning

1. Compare the commanded gripper action, measured width/contact and time-aligned object motion. Locate whether the mismatch concerns execution or the inferred grasp.

2. Require the specified object to remain supported on the specified shelf after release over a declared observation period; choose tolerances before evaluation.

3. Retain the attempt with its timeout status, observed stage and declared denominator treatment. Do not silently remove it.

4. The values can have different units, frames, scaling and control semantics despite matching dimensions.

## What to submit

A task contract, one annotated episode and a failure diagnosis distinguishing command, response and outcome. Include the predicted result, executed output, exact source/candidate identity, assumptions and at least one failure or untested condition.
