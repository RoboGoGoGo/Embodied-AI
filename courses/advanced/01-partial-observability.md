# 1. Partial Observability and Sensor Changes

Design a belief-state experiment with sensor ablations.

**Course:** Embodied AI Advanced. **Level:** Advanced.

## What you will learn

By the end, you should be able to design a belief-state experiment with sensor ablations.

## The idea

An observation can correspond to several possible world states. A memoryless policy must choose the same action for those identical observations even when the hidden states require different actions. Histories or learned state estimates can help, but may also carry stale or misleading evidence.

Design sensor comparisons around information, timing and calibration. A missing camera, shifted camera and delayed camera are distinct interventions. Match compute and action budgets when comparing fusion methods, and identify what privileged information the estimator or evaluator sees. A robust average score can hide a specific catastrophic sensor combination.

## Work it through

Two worlds show the same current gap reading: one reading is fresh, the other predates a move. A timestamp and action history can distinguish them only if the timing convention and motion model are reliable.

## Your task

Extend the rover protocol on paper with a missing-observation event. Define estimator inputs, uncertainty handling and stop behavior. Compare memoryless feedback, history compensation and an explicitly privileged state baseline. Submit an intervention matrix and failure taxonomy.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/rover.py --trace
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

An editable **feedback** browser lab is available with this lesson on the website. Run the starter, change one behavior, and inspect a trace before using the reference solution.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=precision). No install or account is required. Run the starter before changing it; **compare uncorrected and calibrated observations. Explain how a known offset differs from an inferred belief state.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. A sensor-ablation protocol that names the information supplied to each policy.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

Can sensor dropout robustness establish robustness to relocated cameras?

**Suggested answer.** No. Missing information and systematically transformed information are different shifts and require separate tests.

## What to submit

A sensor-ablation protocol that names the information supplied to each policy. Include conditions, prediction, result and one limitation; retain excluded attempts.
