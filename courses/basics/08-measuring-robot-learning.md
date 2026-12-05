# 8. Measuring Robot Learning

Calculate success rates without hiding failures or changing the test.

**Course:** Embodied AI Basics. **Level:** Beginner.

## What you will learn

By the end, you should be able to calculate success rates without hiding failures or changing the test.

## The idea

A test needs a candidate, conditions and a success rule. The candidate should identify the exact checkpoint or program. Conditions include task, robot, scene, seeds and budgets. Count scheduled attempts according to a policy fixed before seeing the outcomes.

An average can hide where a method fails. Report results by condition and compare methods on matched starts when possible. Distinguish independent training runs from repeated rollouts of one checkpoint. Neither a polished video nor a single favorable seed is an estimate of broad reliability. Use error categories to help decide what to improve next.

## Work it through

Of ten scheduled attempts, six succeed, two fail the task and two cannot reset. Under a declared all-scheduled-attempts protocol, report 6/10. Also report the reset errors separately. Reporting 6/8 without disclosing exclusions changes the question.

## Your task

Run the evaluation experiment and find a pooled number that hides a condition-level difference. Write the denominator, exclusions and per-condition outcome counts. Do not describe the authored example records as measurements from a robot.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/evaluation.py
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=variation). No install or account is required. Run the starter before changing it; **freeze the code and run checks on seeds 1, 17 and 43. Report passes divided by all attempts.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. A three-row evaluation table, including misses.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

Are twenty rollouts of one checkpoint twenty independent training runs?

**Suggested answer.** No. They measure variation in evaluation under that checkpoint. Training variation needs independently trained candidates.

## What to submit

A three-row evaluation table, including misses. Include conditions, prediction, result and one limitation; retain excluded attempts.

## Optional deeper reading

[Original extended notes](../../chapters/08-measuring-robot-learning.md). You can complete the course task without reading the research discussion.
