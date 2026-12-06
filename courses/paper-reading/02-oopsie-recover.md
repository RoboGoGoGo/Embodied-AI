# 2. Read a Recovery Mechanism

Track corrective supervision and test where a correction transfers.

**Background guide.** This individual-paper guide is retained for existing links; it is not a dated weekly issue.

**Course:** Embodied AI Paper Reading. **Level:** Reading seminar.

## What you will learn

By the end, you should be able to track corrective supervision and test where a correction transfers.

## Primary reading

[OopsieRecover: Learning Transferable VLA Corrections from Semantic Interventions](https://arxiv.org/abs/2611.08462v1). Published **2026-11-05**, pinned **v1**, checked **2026-12-05**. This is an arXiv preprint; its reported results are author claims, not our independent replication.

## The idea

The study infers reasons for corrective demonstrations and represents them with spatial information and conditional costs that steer behavior. It investigates reusing corrections across objects and scene variations. The demonstrations and the inference machinery remain part of the supervision budget.

## Work it through

Locate the method’s correction representation and how it changes action selection. Trace one failure through a demonstration, inferred reason, conditional cost and executed action. Identify which component generates possible actions and which component changes their desirability.

## Your task

Build a recovery-transfer matrix with rows for object, pose and task changes. For each row, record what was demonstrated, what was held out and where the outcome is reported. Design a control with the same corrective data but without the inferred semantic representation.

Read the linked methods and evaluation before completing the evidence card. Record the exact section, figure or table supporting each claim; mark absent artifacts and unanswered questions instead of guessing.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=grasp). No install or account is required. Run the starter before changing it; **use the browser trace to illustrate the diagnostic question in this lesson. Identify exactly which paper components the exercise omits.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. A trace-backed analogy and one reason it cannot count as a paper reproduction.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

If a correction steers a policy away from a bad action, has the policy necessarily learned a new motor skill?

**Suggested answer.** No. Steering can change selection among existing behaviors. Inspect whether new behaviors become available and whether the correction survives the declared changes.

## What to submit

Submit a one-page evidence card: claim, mechanism, supervision, comparison, evaluation split, supporting location and limitation. Include your proposed control and a clear distinction between the authors’ reported result and your own observation.
