# 5. Create Experience with Task Programs

Specify skill preconditions, postconditions and diverse scene splits.

**Course:** Embodied AI Intermediate. **Level:** Intermediate.

## What you will learn

By the end, you should be able to specify skill preconditions, postconditions and diverse scene splits.

## The idea

A scripted teacher can generate useful experience without a human demonstration for every episode. The teacher still contains human choices: object relationships, skill logic, retry rules and simulator state access. Record those assumptions as supervision.

Use scene variation that changes relevant geometry or dynamics, and separate development and evaluation seeds. A task program is an intent, not a success certificate. A reach skill can terminate at the requested pose while the subsequent grasp fails. Keep postcondition checks at both the skill and episode levels.

## Work it through

For pick-and-place, require the object to be graspable before pick, held before transport, and inside the intended tray after release. Vary an object pose while leaving identity labels unchanged to distinguish geometry failures from instruction failures.

## Your task

Write a workcell program completing both goals. Export it, identify its native replay contract, and design a ten-scene collection split plus a held-out split. Mark which observations the scripted teacher is privileged to use.

An editable **workcell** browser lab is available with this lesson on the website. Run the starter, change one behavior, and inspect a trace before using the reference solution.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=sorting). No install or account is required. Run the starter before changing it; **write preconditions and postconditions for grasp, carry and release; generate episodes over three seeds.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. Programs, scene seeds, raw trial JSON and unsuccessful attempts.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

Why retain failed generated episodes?

**Suggested answer.** They expose coverage gaps, contact failures and misleading success checks, and can support recovery learning. Dropping them can hide the actual collection cost.

## What to submit

Programs, scene seeds, raw trial JSON and unsuccessful attempts. Include conditions, prediction, result and one limitation; retain excluded attempts.
