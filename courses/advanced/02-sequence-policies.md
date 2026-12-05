# 2. Sequence Policies and Action Interfaces

Analyze action chunks, replanning and controller compatibility.

**Course:** Embodied AI Advanced. **Level:** Advanced.

## What you will learn

By the end, you should be able to analyze action chunks, replanning and controller compatibility.

## The idea

A policy can predict a sequence of actions instead of one command. Executing a longer chunk reduces decision frequency but commits the robot before it incorporates new observations. Chunk length, controller rate and execution horizon jointly determine that tradeoff.

Diffusion and flow-based policies are ways to represent action distributions; they do not define action units or robot compatibility. Examine the observation window, output representation, normalization, execution horizon and runtime cost separately. A successful paper result applies to the tested training data and interfaces, not to every robot that can load the weights.

## Work it through

At a 20 Hz controller, executing ten predicted commands before replanning means a half-second commitment. A newly obstructed path during that interval requires an independent interruption policy if the task demands a faster response.

## Your task

Write an interface review for a sequence policy. Specify a fixed-frequency observation stream, chunk length, execution horizon and intervention rule. Compare one-action replanning with chunk execution under the same latency model. Use [Relate2Act (1 December 2026, v1)](https://arxiv.org/abs/2612.02433v1) as the primary reading; distinguish its relationship tracking from its diffusion decoder.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=sorting). No install or account is required. Run the starter before changing it; **compare an eight-waypoint transfer with stage-conditioned decisions. Specify when replanning can occur.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. A controller-rate and action-horizon analysis; waypoint playback is not a diffusion policy.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

Why is a valid action tensor insufficient for deployment?

**Suggested answer.** Its semantics, scale, reference frame, rate and actuator conventions still need to match the native controller.

## What to submit

A controller-rate and action-horizon analysis; waypoint playback is not a diffusion policy. Include conditions, prediction, result and one limitation; retain excluded attempts.
