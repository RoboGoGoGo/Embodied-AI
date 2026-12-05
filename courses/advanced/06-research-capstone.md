# 6. Design an Advanced Research Capstone

Write a feasible preregistered experiment with an auditable evidence plan.

**Course:** Embodied AI Advanced. **Level:** Advanced.

## What you will learn

By the end, you should be able to write a feasible preregistered experiment with an auditable evidence plan.

## The idea

An advanced project should answer one precise question with a comparison you can actually run. Choose a mechanism such as recovery coverage, model-based planning, sensor-history use or retained exploration. Define what observation would falsify your preferred explanation.

Preregister the candidate family, evaluation starts, failure handling, selection rule and resource limits before the final comparison. Save enough evidence to reconstruct both successes and failures. A planned hardware experiment is not a hardware result, and a small simulation exercise is not a benchmark reproduction. State which part is implemented, which is proposed and which depends on unavailable equipment or compute.

## Work it through

A hypothesis says recovery labels help under displaced starts. The key control matches the number of labels; a useful stress condition changes the sign of the displacement. A null result remains informative if the protocol and raw attempts are retained.

## Your task

Submit a two-page protocol and a runnable CPU baseline using one existing lab. Include a data lineage diagram, candidate identities, one ablation, uncertainty/reporting plan, resource ledger and a failure interpretation table. Optional native experiments must name their simulator and artifact contracts.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/evaluation.py
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=sorting). No install or account is required. Run the starter before changing it; **preregister one failure mechanism, a matched control and all three scene starts. Export both successes and failures.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. A bounded capstone bundle with exact code, data and unsupported research claims.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

What makes a capstone complete without access to a robot?

**Suggested answer.** A concrete executable baseline, falsifiable comparison, honest scope and retained evidence. It does not need to imply hardware performance or frontier competence.

## What to submit

A bounded capstone bundle with exact code, data and unsupported research claims. Include conditions, prediction, result and one limitation; retain excluded attempts.
