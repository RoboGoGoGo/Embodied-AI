# 7. Read an Execution-Quality Evaluation

Audit judging evidence beyond final success.

**Background guide.** This individual-paper guide is retained for existing links; it is not a dated weekly issue.

**Course:** Embodied AI Paper Reading. **Level:** Reading seminar.

## What you will learn

By the end, you should be able to audit judging evidence beyond final success.

## Primary reading

[RoboGrade: Measuring Robotic Execution Quality Beyond Binary Success](https://arxiv.org/abs/2611.40931v1). Published **2026-11-30**, pinned **v1**, checked **2026-12-05**. This is an arXiv preprint; its reported results are author claims, not our independent replication.

## The idea

RoboGrade evaluates execution using completion, progress, harmful events, retries and recoverability. It proposes an overall quality score and compares evaluation with human preferences. This makes the evaluator itself an object of study rather than treating every generated score as ground truth.

## Work it through

Locate the annotation protocol and judge evaluation. List which events a video can show and which require additional sensors or logs. Compare two successful executions with different retries or harmful events before considering an aggregate score.

## Your task

Annotate one passing and one failing browser trace with completion, collision, drop, move count and travel. Mark unobservable physical harm as unknown. Propose a blinded judge audit with disagreement handling. Do not call this toy checklist an implementation of the paper’s scoring system.

Read the linked methods and evaluation before completing the evidence card. Record the exact section, figure or table supporting each claim; mark absent artifacts and unanswered questions instead of guessing.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=clearance). No install or account is required. Run the starter before changing it; **use the browser trace to illustrate the diagnostic question in this lesson. Identify exactly which paper components the exercise omits.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. A trace-backed analogy and one reason it cannot count as a paper reproduction.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

Can a judge’s confident numerical answer replace missing evidence about contact force?

**Suggested answer.** No. Missing observations remain missing. Judge agreement and relevant sensor coverage need independent validation.

## What to submit

Submit a one-page evidence card: claim, mechanism, supervision, comparison, evaluation split, supporting location and limitation. Include your proposed control and a clear distinction between the authors’ reported result and your own observation.
