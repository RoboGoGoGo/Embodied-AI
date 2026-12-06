# 4. Transfer, Adaptation and Retention

Define target exposure and evaluate both new and old capabilities.

**Course:** Embodied AI Advanced. **Level:** Advanced.

## What you will learn

By the end, you should be able to define target exposure and evaluate both new and old capabilities.

## The idea

Transfer experiments need a precise account of what crossed from source to target: weights, representations, action adapters, demonstrations, calibration or a learning procedure. Names such as zero-shot and few-shot are incomplete without that account.

Compare source-only, target-only and adapted candidates under a declared target budget. Include engineering effort that changes the interface. Re-evaluate source behavior to reveal forgetting. A collection of successful target demonstrations does not establish broad transfer unless the chosen conditions and failures are also visible.

## Work it through

A target adapter gets five measurements before evaluation. A competitor is tested without those measurements. The difference combines adaptation information with algorithm choice; a matched-exposure comparison is needed to isolate the latter.

## Your task

Run the transfer lab and design a source/target/held-out matrix with frozen and adapted candidates. Add a changed-camera condition and a changed-dynamics condition. State why their remedies might differ. Relate your protocol to [SeeingTouch (3 December 2026, v1)](https://arxiv.org/abs/2612.06044v1), distinguishing sensor adaptation from policy fine-tuning, without claiming a reproduction.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/transfer.py
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=shelf). No install or account is required. Run the starter before changing it; **compare table and shelf placement formulas, then recheck the source task. Separate interface adaptation from weight learning.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. A source/target exposure ledger and retention test.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

What does a source-retention test add?

**Suggested answer.** It distinguishes target gains from retained reusable capability and exposes tradeoffs or forgetting that target-only reporting misses.

## What to submit

A source/target exposure ledger and retention test. Include conditions, prediction, result and one limitation; retain excluded attempts.
