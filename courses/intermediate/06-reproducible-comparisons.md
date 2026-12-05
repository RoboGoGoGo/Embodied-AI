# 6. Run a Reproducible Comparison

Build an auditable result bundle and a small ablation.

**Course:** Embodied AI Intermediate. **Level:** Intermediate.

## What you will learn

By the end, you should be able to build an auditable result bundle and a small ablation.

## The idea

A reproducible comparison binds results to a candidate, environment, data and protocol. Save the exact program or checkpoint identity, source revision, configuration, seeds, attempt records and failure categories. A chart without those records is difficult to audit.

Choose one mechanism to test. For example, compare nominal and recovery labels while fixing the action budget, learner and evaluation starts. Changing model size, labels and budget together cannot identify which change caused an improvement. Report per-condition outcomes before aggregate summaries.

## Work it through

If a candidate wins on easy starts but loses on displaced starts, a pooled score depends on how often each start appears. Report both rates and the schedule rather than describing the pooled number as a universal ranking.

## Your task

Use the evaluation lab to audit an aggregate claim. Then design a capstone bundle for your imitation, reward or model experiment: hypothesis, control, resources, immutable candidate, held-out conditions, raw outcomes and a limitation paragraph.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/evaluation.py
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=variation). No install or account is required. Run the starter before changing it; **freeze two programs before the checks. Report success, distance and move count without tuning on test seeds.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. A reproducible comparison with selection/test roles and a limitation statement.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

What makes an ablation informative?

**Suggested answer.** It isolates a declared intervention under comparable conditions and measures an outcome relevant to the hypothesis. Removing several components at once usually changes several hypotheses.

## What to submit

A reproducible comparison with selection/test roles and a limitation statement. Include conditions, prediction, result and one limitation; retain excluded attempts.
