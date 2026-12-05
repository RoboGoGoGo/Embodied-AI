# 3. Train from Rewards Without Confusing the Goal

Separate reward shaping, interaction cost and independent task checks.

**Course:** Embodied AI Intermediate. **Level:** Intermediate.

## What you will learn

By the end, you should be able to separate reward shaping, interaction cost and independent task checks.

## The idea

Reinforcement learning optimizes an expected return under an environment and policy class. Before comparing algorithms, inspect reset distributions, action limits, reward terms and termination. Small environment changes can make a reward much easier without improving the intended task.

A useful experiment compares the same learner under a proxy reward and an outcome-based reward while retaining trajectories. Record failed attempts and evaluator interventions. If a task checker uses hidden simulator state, keep that state out of the policy’s observation unless privileged access is part of the declared setup.

## Work it through

A reward grants one point near a tray on every step. Waiting beside it may outscore a prompt placement that terminates the episode. This is a reward-definition problem, not proof that the optimizer is malfunctioning.

## Your task

Run the interaction lab and annotate a reward-hacking example. Specify an independent success predicate and a fresh evaluation distribution. Estimate the interaction cost of collecting 100 attempts including resets and failures.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/interaction.py
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=transfer). No install or account is required. Run the starter before changing it; **define a reach-based reward proxy and compare it with supported-placement success on an incomplete program.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. Reward and native teaching-world success as separate columns.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

When can hidden simulator state legitimately be used?

**Suggested answer.** For an explicitly privileged teacher or evaluator, with that boundary documented. It must not silently become an input to a claimed deployment policy.

## What to submit

Reward and native teaching-world success as separate columns. Include conditions, prediction, result and one limitation; retain excluded attempts.
