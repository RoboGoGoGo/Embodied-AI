# 10. Can a Robot Learn to Improve?

Distinguish improving a policy from improving a learning procedure.

**Course:** Embodied AI Basics. **Level:** Beginner.

## What you will learn

By the end, you should be able to distinguish improving a policy from improving a learning procedure.

## The idea

A better action rule is one kind of improvement. A better way to gather examples, choose experiments or fit a model is another. Both are useful, but they require different comparisons. A policy that learned to stop accurately has not necessarily learned how to learn the next task faster.

For an entry-level example, compare two ways to collect rover motion measurements: repeating a small probe or selecting a more informative probe. Give both methods the same interaction budget. Fit the same model afterward and evaluate on fresh conditions. If the collection rule is chosen using the evaluation results, those results are development evidence rather than an independent final test.

## Work it through

Procedure A collects three small movements. Procedure B collects one larger movement and uses the remaining budget differently. Count total movement and number of observations, not only the number of code lines. A method can gain information by spending more resources.

## Your task

Run the improvement experiment. Identify the fixed baseline, the retained collection rule, the later test conditions and the counterexample. Summarize the evidence in five sentences. Broad recursive improvement remains a research question; this is a bounded teaching example.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/improvement.py
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=variation). No install or account is required. Run the starter before changing it; **record a starter, a revision and a frozen three-seed evaluation. Identify what your edit retained.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. A policy-improvement record without a claim that the robot improved its own learning procedure.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

What would distinguish a reusable learning improvement from a lucky final checkpoint?

**Suggested answer.** Compare learning procedures from matched starts and budgets on later problems, retain failures, and test conditions not used to select the procedure.

## What to submit

A policy-improvement record without a claim that the robot improved its own learning procedure. Include conditions, prediction, result and one limitation; retain excluded attempts.

## Optional deeper reading

[Original extended notes](../../chapters/10-can-a-robot-learn-to-improve.md). You can complete the course task without reading the research discussion.
