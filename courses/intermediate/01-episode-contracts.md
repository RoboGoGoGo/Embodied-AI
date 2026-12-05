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

## Check your understanding

Can a valid manifest establish that a checkpoint can control a new gripper?

**Suggested answer.** No. The controller convention, action semantics and runtime must also match. Shape compatibility is necessary but insufficient.

## What to submit

Submit your prediction, the observed or calculated result, and an explanation of one limitation. Keep the conditions and any excluded attempts with your result. A paper-reading submission must also cite the relevant primary-source location.
