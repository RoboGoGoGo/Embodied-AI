# 3. Read a Video-to-Action Learning System

Audit action supervision and distinguish imagined improvement from fresh execution.

**Background guide.** This individual-paper guide is retained for existing links; it is not a dated weekly issue.

**Course:** Embodied AI Paper Reading. **Level:** Reading seminar.

## What you will learn

By the end, you should be able to audit action supervision and distinguish imagined improvement from fresh execution.

## Primary reading

[DiWALI: Diffusion Policy Learning in World Models via Latent Action Inference from Human and Robot Play](https://arxiv.org/abs/2611.24836v1). Published **2026-11-18**, pinned **v1**, checked **2026-12-05**. This is an arXiv preprint; its reported results are author claims, not our independent replication.

## The idea

DiWALI uses inverse dynamics to infer latent actions between video frames. A world model learns from human and robot play; a separate decoder trained on robot play grounds latent actions in robot commands. Policies initialized from human demonstrations are improved through reinforcement learning in imagination.

## Work it through

Draw separate paths for world-model training, robot-action decoding and policy improvement. Label where action labels, demonstrations and rewards enter. Locate an experiment that evaluates an improved policy in an actual environment rather than only within its learned model.

## Your task

Write a supervision ledger for each dataset and module. Then propose a matched world-model comparison that holds total play data fixed while varying its source. List the native trials needed to establish that an imagined gain survives execution.

Read the linked methods and evaluation before completing the evidence card. Record the exact section, figure or table supporting each claim; mark absent artifacts and unanswered questions instead of guessing.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=variation). No install or account is required. Run the starter before changing it; **use the browser trace to illustrate the diagnostic question in this lesson. Identify exactly which paper components the exercise omits.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. A trace-backed analogy and one reason it cannot count as a paper reproduction.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

Does training one module on action-free video make the whole robot system free of action supervision?

**Suggested answer.** No. The robot-command decoder and other stages can use robot actions. The correct claim depends on the full pipeline.

## What to submit

Submit a one-page evidence card: claim, mechanism, supervision, comparison, evaluation split, supporting location and limitation. Include your proposed control and a clear distinction between the authors’ reported result and your own observation.
