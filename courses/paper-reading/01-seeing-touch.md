# 1. Read a Sensor-Transfer Claim

Distinguish tactile representation, policy training and sensor adaptation.

**Background guide.** This individual-paper guide is retained for existing links; it is not a dated weekly issue.

**Course:** Embodied AI Paper Reading. **Level:** Reading seminar.

## What you will learn

By the end, you should be able to distinguish tactile representation, policy training and sensor adaptation.

## Primary reading

[SeeingTouch: Grounding Touch in Vision for Contact-Rich Manipulation](https://arxiv.org/abs/2612.06044v1). Published **2026-12-03**, pinned **v1**, checked **2026-12-05**. This is an arXiv preprint; its reported results are author claims, not our independent replication.

## The idea

The authors map tactile measurements into a shared contact representation displayed physically on the gripper. A visual policy reads that display through its cameras; a training-time predictive objective supplies additional tactile supervision. The reported transfer question concerns new tactile sensors without policy fine-tuning.

## Work it through

Draw the sensor → adapter → display → camera → policy chain. Mark every component that could need calibration when a sensor changes. Find the paper’s adapter description and compare the display-only and predictive-learning variants before attributing an improvement to either one.

## Your task

Create a four-column ledger: source sensor, target sensor, changed component, evidence location. Separate no policy fine-tuning from no adaptation anywhere. Propose a matched comparison controlling camera view, contact tasks and demonstration count.

Read the linked methods and evaluation before completing the evidence card. Record the exact section, figure or table supporting each claim; mark absent artifacts and unanswered questions instead of guessing.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=precision). No install or account is required. Run the starter before changing it; **use the browser trace to illustrate the diagnostic question in this lesson. Identify exactly which paper components the exercise omits.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. A trace-backed analogy and one reason it cannot count as a paper reproduction.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

Does a frozen policy prove that a new sensor required no engineering?

**Suggested answer.** No. Sensor mapping, display geometry or calibration can change even when policy weights stay fixed. Record those changes explicitly.

## What to submit

Submit a one-page evidence card: claim, mechanism, supervision, comparison, evaluation split, supporting location and limitation. Include your proposed control and a clear distinction between the authors’ reported result and your own observation.
