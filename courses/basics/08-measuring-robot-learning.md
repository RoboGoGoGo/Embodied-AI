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

## Check your understanding

Are twenty rollouts of one checkpoint twenty independent training runs?

**Suggested answer.** No. They measure variation in evaluation under that checkpoint. Training variation needs independently trained candidates.

## What to submit

Submit your prediction, the observed or calculated result, and an explanation of one limitation. Keep the conditions and any excluded attempts with your result. A paper-reading submission must also cite the relevant primary-source location.

## Optional deeper reading

[Original extended notes](../../chapters/08-measuring-robot-learning.md). You can complete the course task without reading the research discussion.
