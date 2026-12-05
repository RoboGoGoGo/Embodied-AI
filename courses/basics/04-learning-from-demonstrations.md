# 4. Learning from Demonstrations

Explain what examples teach and why recovery examples matter.

**Course:** Embodied AI Basics. **Level:** Beginner.

## What you will learn

By the end, you should be able to explain what examples teach and why recovery examples matter.

## The idea

A demonstration pairs a situation with an action chosen by a teacher. Behavior cloning learns a rule that imitates these pairs. It can fail in situations absent from the examples. Small errors matter because an action changes which observation arrives next.

Suppose all examples show a block centered between the fingers. A learned policy may look accurate on those examples yet have no sensible action when the block starts to the left. Recovery demonstrations show how to return from a mistake. They are useful information, not free improvement: count the extra labels and the situations from which they were collected. Compare equal label budgets when asking whether the choice of examples helped.

## Work it through

A controller sees offsets −1, 0 and +1 cm. Examples only at 0 cm cannot establish the correction for both signs. A nearest-example rule will reuse the central action even when a left or right correction is needed.

## Your task

Run the recovery coding lab with nominal examples, then with recovery examples. Keep the action budget fixed. Record the label set, initial offset and outcome. Explain which states became covered rather than claiming that every unseen case is solved.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/imitation.py --budget 2 3
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

An editable **recovery** browser lab is available with this lesson on the website. Run the starter, change one behavior, and inspect a trace before using the reference solution.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=variation). No install or account is required. Run the starter before changing it; **compare a fixed pickup coordinate with one read from the observation. Explain which new examples would cover the failed starts.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. All three seed outcomes and a proposal for recovery demonstrations.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

If you add ten recovery labels, is a better score evidence that label selection alone improved?

**Suggested answer.** Not by itself. You also increased the label budget. Compare methods with matched resources or explicitly report both changes.

## What to submit

All three seed outcomes and a proposal for recovery demonstrations. Include conditions, prediction, result and one limitation; retain excluded attempts.

## Optional deeper reading

[Original extended notes](../../chapters/04-learning-from-demonstrations.md). You can complete the course task without reading the research discussion.
