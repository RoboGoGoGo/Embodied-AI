# 4. Read a Long-Horizon Policy

Separate object grounding, progress tracking and physical control.

**Background guide.** This individual-paper guide is retained for existing links; it is not a dated weekly issue.

**Course:** Embodied AI Paper Reading. **Level:** Reading seminar.

## What you will learn

By the end, you should be able to separate object grounding, progress tracking and physical control.

## Primary reading

[Relate2Act: A Relationship-Conditioned Policy for Long-Horizon Manipulation](https://arxiv.org/abs/2612.02433v1). Published **2026-12-01**, pinned **v1**, checked **2026-12-05**. This is an arXiv preprint; its reported results are author claims, not our independent replication.

## The idea

Relate2Act predicts an active command and its source and destination objects. A relationship encoder estimates completion and updates grounding, while object geometry and the requested relation condition an action decoder. The study tests sequential manipulation and combinations of familiar objects and relations.

## Work it through

For one multi-stage task, write a state machine with the active relation, source, destination and completion test. Locate the paper’s full-task evaluation and compare it with any stage-level result. An early stage can succeed while the final task still fails.

## Your task

Construct a failure taxonomy: wrong object, premature stage switch, correct relation but failed motion, and lost earlier progress. Specify a matched control that changes the relationship component while retaining the same action decoder and data budget.

Read the linked methods and evaluation before completing the evidence card. Record the exact section, figure or table supporting each claim; mark absent artifacts and unanswered questions instead of guessing.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=sorting). No install or account is required. Run the starter before changing it; **use the browser trace to illustrate the diagnostic question in this lesson. Identify exactly which paper components the exercise omits.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. A trace-backed analogy and one reason it cannot count as a paper reproduction.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

Can higher stage success alone establish reliable long-horizon completion?

**Suggested answer.** No. The stages must compose without invalidating earlier goals; report full-task completion and stage-conditioned failures separately.

## What to submit

Submit a one-page evidence card: claim, mechanism, supervision, comparison, evaluation split, supporting location and limitation. Include your proposed control and a clear distinction between the authors’ reported result and your own observation.
