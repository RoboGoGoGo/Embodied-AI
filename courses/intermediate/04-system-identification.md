# 4. Fit and Validate a Dynamics Model

Measure prediction error and control usefulness separately.

**Course:** Embodied AI Intermediate. **Level:** Intermediate.

## What you will learn

By the end, you should be able to measure prediction error and control usefulness separately.

## The idea

System identification estimates a transition rule from action-response records. Start with the simplest useful model, such as displacement equals gain times command. Use a separate set of transitions for validation and inspect residuals by condition.

The same prediction error can have different control consequences. An error near a stopping boundary may change success while a larger error far from the goal does not. Compare open-loop rollout predictions with closed-loop control. A planner can exploit model errors by selecting actions that look favorable only inside the model.

## Work it through

Two samples give gains 14 and 18 cm per command. Averaging may be reasonable under measurement noise but misleading if they correspond to different loads. Preserve the condition labels before pooling.

## Your task

Run the planning experiment. Build an identification/evaluation split, calculate one residual by hand, and compare the fixed-plan and updated-model controllers. Submit both prediction and task-outcome tables.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/planning.py
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

An editable **planning** browser lab is available with this lesson on the website. Run the starter, change one behavior, and inspect a trace before using the reference solution.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=clearance). No install or account is required. Run the starter before changing it; **sweep carry heights 0.13, 0.145 and 0.18 m. Predict clearance using the block half-size before running.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. A model-error and collision table with boundary conventions.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

Why should the model used for evaluation not be refitted on the final test outcomes?

**Suggested answer.** Those outcomes would become adaptation data. You can report an online-adaptation protocol, but must then budget and evaluate it as such.

## What to submit

A model-error and collision table with boundary conventions. Include conditions, prediction, result and one limitation; retain excluded attempts.
