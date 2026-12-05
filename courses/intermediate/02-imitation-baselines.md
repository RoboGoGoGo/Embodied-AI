# 2. Build an Imitation Baseline

Compare label coverage under matched training and action budgets.

**Course:** Embodied AI Intermediate. **Level:** Intermediate.

## What you will learn

By the end, you should be able to compare label coverage under matched training and action budgets.

## The idea

Begin with a baseline whose inputs, labels and loss are explicit. Split episodes by a meaningful unit such as scene or collection session; random frame splits can put near-identical neighbors on both sides. Establish normalization using training records only.

Loss on held-out examples measures action prediction under that sample distribution. Rollout performance measures sequential behavior. A policy changes the observations it will receive, so the two measurements need not agree. Add recovery coverage as a declared intervention and count every extra teacher label.

## Work it through

A nearest-neighbor rule on nominal offsets can have zero error on central examples and fail at a displaced start. Diagnose state coverage before proposing a larger model.

## Your task

Run the imitation experiment with both label budgets. Write a matrix of demonstration set, initial offset, command budget and outcome. Propose a train/test episode split and a matched-label control for the recovery intervention.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/imitation.py --budget 2 3
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

An editable **recovery** browser lab is available with this lesson on the website. Run the starter, change one behavior, and inspect a trace before using the reference solution.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=variation). No install or account is required. Run the starter before changing it; **compare hardcoded and observation-conditioned pickup under identical seeds and move budgets.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. A matched coverage comparison; do not label hand-written code as a trained imitation policy.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

Why can an excellent frame-level score coexist with poor rollouts?

**Suggested answer.** The learner may visit states absent from the evaluation examples, and its errors influence later observations. Test both prediction and execution.

## What to submit

A matched coverage comparison; do not label hand-written code as a trained imitation policy. Include conditions, prediction, result and one limitation; retain excluded attempts.
