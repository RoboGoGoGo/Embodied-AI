# 6. Read an In-Context Learning Benchmark

Separate rule recognition, contextual adaptation and successful action.

**Background guide.** This individual-paper guide is retained for existing links; it is not a dated weekly issue.

**Course:** Embodied AI Paper Reading. **Level:** Reading seminar.

## What you will learn

By the end, you should be able to separate rule recognition, contextual adaptation and successful action.

## Primary reading

[ICLWorld: Benchmarking In-Context Learning of Agents from Digital to Physical Worlds](https://arxiv.org/abs/2611.32649v1). Published **2026-11-24**, pinned **v1**, checked **2026-12-05**. This is an arXiv preprint; its reported results are author claims, not our independent replication.

## The idea

ICLWorld supplies task-specific rules through text or video and evaluates agents across digital and robot-use settings. It varies rules and tests replay, changed instances and new environments. A central diagnostic asks whether agents that can identify a rule can also execute it.

## Work it through

Locate the rule-question and task-execution comparisons. Draw a matrix with context format on one axis and generalization level on the other. Mark a no-rule control and explain what it can reveal about familiar defaults.

## Your task

Write two conflicting rules for the same tabletop state, then a no-rule condition. Keep the action interface and attempt budget fixed. Define separate scores for stating the rule, selecting its target and completing the physical goal. Identify which part the small browser exercise cannot assess.

Read the linked methods and evaluation before completing the evidence card. Record the exact section, figure or table supporting each claim; mark absent artifacts and unanswered questions instead of guessing.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=variation). No install or account is required. Run the starter before changing it; **use the browser trace to illustrate the diagnostic question in this lesson. Identify exactly which paper components the exercise omits.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. A trace-backed analogy and one reason it cannot count as a paper reproduction.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

Is successful context-conditioned action evidence that model weights changed?

**Suggested answer.** No. An unchanged model can condition on context. Distinguish inference-time information from retained parameter or procedure changes.

## What to submit

Submit a one-page evidence card: claim, mechanism, supervision, comparison, evaluation split, supporting location and limitation. Include your proposed control and a clear distinction between the authors’ reported result and your own observation.
