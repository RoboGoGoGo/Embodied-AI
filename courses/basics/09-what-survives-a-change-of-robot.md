# 9. What Survives a Change of Robot?

Separate interface compatibility, adaptation and retained skill.

**Course:** Embodied AI Basics. **Level:** Beginner.

## What you will learn

By the end, you should be able to separate interface compatibility, adaptation and retained skill.

## The idea

Transfer asks what learned on one setting remains useful in another. A changed camera, gripper, task or floor can alter both the information available and the meaning of an action. First check the interface. Passing an incompatible action vector to a new robot is not a useful test of intelligence.

Once the interface is defined, compare a frozen source policy with an adapted one. Report the target observations, labels, interactions and engineering changes used for adaptation. Then test the source setting again. Improving the target while losing the source is a tradeoff, not automatic evidence of reusable knowledge. A small toy environment makes this accounting visible without requiring a physical robot.

## Work it through

A policy uses 20 cm per command on its source floor. On a 14 cm floor, an adapter estimates a new gain. Record the measurements used to estimate it and test on a fresh start; do not count fitting data as an unseen test.

## Your task

Run the transfer experiment. Create a source/target table before and after adaptation. Describe which parameters were changed and whether the original behavior was retained. List what this arithmetic experiment does not test about a new physical robot.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/transfer.py
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=shelf). No install or account is required. Run the starter before changing it; **change the support height in the placement calculation. State which interface and geometry assumptions remain fixed.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. A table-frame action and a list of assumptions needed on another robot.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

Can a method be zero-shot if you calibrated it using target outcomes?

**Suggested answer.** It depends on the declared definition, but the target exposure must be disclosed. Do not present calibrated evaluation as an untouched target test.

## What to submit

A table-frame action and a list of assumptions needed on another robot. Include conditions, prediction, result and one limitation; retain excluded attempts.

## Optional deeper reading

[Original extended notes](../../chapters/09-what-survives-a-change-of-robot.md). You can complete the course task without reading the research discussion.
