# 5. Read an Instruction-Following Diagnostic

Distinguish completing a familiar routine from following the requested goal.

**Background guide.** This individual-paper guide is retained for existing links; it is not a dated weekly issue.

**Course:** Embodied AI Paper Reading. **Level:** Reading seminar.

## What you will learn

By the end, you should be able to distinguish completing a familiar routine from following the requested goal.

## Primary reading

[ManipScope: A Diagnostic Benchmark for Instruction Following and Generalization in Robotic Manipulation](https://arxiv.org/abs/2611.27305v1). Published **2026-11-20**, pinned **v1**, checked **2026-12-05**. This is an arXiv preprint; its reported results are author claims, not our independent replication.

## The idea

ManipScope evaluates changed manipulation requests using RoboTwin resources. It reassigns targets in matched initial states to test whether behavior follows the instruction or a preferred object. Its diagnostic design separates target choice from execution ability.

## Work it through

Locate the target-reassignment experiment and its instruction-blind control. Write down which initial-state quantities are matched. Track the original policy training data separately from the held-out diagnostic scenes; evaluation-only does not mean the policy never used demonstrations.

## Your task

Design two requests for an identical two-object state. Predict an instruction-blind policy’s behavior and define the all-requests success criterion. Record target selection and placement separately. Specify how ambiguous instructions and failed grasps would be classified.

Read the linked methods and evaluation before completing the evidence card. Record the exact section, figure or table supporting each claim; mark absent artifacts and unanswered questions instead of guessing.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=sorting). No install or account is required. Run the starter before changing it; **use the browser trace to illustrate the diagnostic question in this lesson. Identify exactly which paper components the exercise omits.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. A trace-backed analogy and one reason it cannot count as a paper reproduction.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

Does moving the red object successfully prove instruction following when every instruction requests red?

**Suggested answer.** No. Reassign the target under matched starts and test whether the chosen object follows the changed request.

## What to submit

Submit a one-page evidence card: claim, mechanism, supervision, comparison, evaluation split, supporting location and limitation. Include your proposed control and a clear distinction between the authors’ reported result and your own observation.
