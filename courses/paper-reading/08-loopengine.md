# 8. Read a Policy-Improvement Loop

Separate a better policy from a learned improvement procedure.

**Background guide.** This individual-paper guide is retained for existing links; it is not a dated weekly issue.

**Course:** Embodied AI Paper Reading. **Level:** Reading seminar.

## What you will learn

By the end, you should be able to separate a better policy from a learned improvement procedure.

## Primary reading

[LoopEngine: Recursive Self-Improvement of Generalist Robot Policies from Deployment Rollouts](https://arxiv.org/abs/2612.06147v1). Published **2026-12-03**, pinned **v1**, checked **2026-12-05**. This is an arXiv preprint; its reported results are author claims, not our independent replication.

## The idea

LoopEngine reuses deployment rollouts through success imitation and comparisons involving failed rollouts, task groups and previous rounds. The updated policy is deployed to produce more experience. Its results concern a repeated post-training system with binary task outcomes.

## Work it through

Draw the collect → classify → update → redeploy loop. Label what is retained between rounds and what determines the update rule. Locate the controls for success-only learning and the comparisons across rounds before attributing improvement to a specific component.

## Your task

Create a resource table for a frozen parent, a fixed update procedure and the proposed loop. Match interaction and optimization budgets. Specify a later-condition test that would distinguish policy improvement from learning a better procedure for future acquisition.

Read the linked methods and evaluation before completing the evidence card. Record the exact section, figure or table supporting each claim; mark absent artifacts and unanswered questions instead of guessing.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=variation). No install or account is required. Run the starter before changing it; **use the browser trace to illustrate the diagnostic question in this lesson. Identify exactly which paper components the exercise omits.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. A trace-backed analogy and one reason it cannot count as a paper reproduction.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

Does every iteration that produces a better checkpoint establish that the improvement algorithm improved?

**Suggested answer.** No. A fixed algorithm can improve policy weights repeatedly. A stronger procedure-learning claim needs a retained procedural change and matched later-learning evidence.

## What to submit

Submit a one-page evidence card: claim, mechanism, supervision, comparison, evaluation split, supporting location and limitation. Include your proposed control and a clear distinction between the authors’ reported result and your own observation.
