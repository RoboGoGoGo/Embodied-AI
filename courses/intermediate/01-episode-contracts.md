# 1. Specify an Episode Before Training

Define compatible observations, actions, timing and outcomes.

**Course:** Embodied AI Intermediate. **Level:** Intermediate.

## What you will learn

By the end, you should be able to define compatible observations, actions, timing and outcomes.

## The idea

A dataset row is not yet a training example. Establish what observation time the action responds to, how actions are represented, and when the next observation was captured. An episode also needs reset conditions, a termination rule and a distinction between task failure and infrastructure failure.

Write the contract before collecting or converting records. A joint target in radians, an end-effector displacement in meters and a normalized policy output are different objects even when all are arrays of numbers. Include camera calibration, controller rate and missing-sensor handling. A schema validates shape and identity; it does not prove physical compatibility.

## Work it through

Consider two cameras at 30 Hz and a controller at 20 Hz. One nearest-frame match can use an image captured after the chosen action. That leaks future information into training. Select a causal alignment policy and record observation ages.

## Your task

Design a ten-row episode with timestamps, observations, actions and outcomes. Add one dropped camera frame and one timeout. State whether each row remains usable and why. Submit the contract and an alignment table.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=transfer). No install or account is required. Run the starter before changing it; **write the observation/action contract, then export a trial and identify the command, swept frames and final-state checks.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. A schema and timing note that distinguishes waypoints from physics timesteps.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

Can a valid manifest establish that a checkpoint can control a new gripper?

**Suggested answer.** No. The controller convention, action semantics and runtime must also match. Shape compatibility is necessary but insufficient.

## What to submit

A schema and timing note that distinguishes waypoints from physics timesteps. Include conditions, prediction, result and one limitation; retain excluded attempts.
