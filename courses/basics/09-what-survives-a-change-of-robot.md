# 9. What Survives a Change of Robot?

Separate interface compatibility, adaptation and retained skill.

**Course:** Embodied AI Basics. **Level:** Beginner.

## What you will learn

By the end, you should be able to separate interface compatibility, adaptation and retained skill.

## The idea

Transfer asks what learned on one setting remains useful in another. A changed camera, gripper, task or floor can alter both the information available and the meaning of an action. First check the interface. Passing an incompatible action vector to a new robot is not a useful test of intelligence.

Once the interface is defined, compare a frozen source policy with an adapted one. Report the target observations, labels, interactions and engineering changes used for adaptation. Then test the source setting again. Improving the target while losing the source is a tradeoff, not automatic evidence of reusable knowledge. A small toy environment makes this accounting visible without requiring a physical robot.

## Work it through

A policy uses 20 cm per command on its source floor. On a 14 cm floor, an adapter estimates a new gain. Record the measurements used to estimate it and test on a fresh start; do not count fitting data as an unseen test.

## Your task

Run the transfer experiment. Create a source/target table before and after adaptation. Describe which parameters were changed and whether the original behavior was retained. List what this arithmetic experiment does not test about a new physical robot.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/transfer.py
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

## Check your understanding

Can a method be zero-shot if you calibrated it using target outcomes?

**Suggested answer.** It depends on the declared definition, but the target exposure must be disclosed. Do not present calibrated evaluation as an untouched target test.

## What to submit

Submit your prediction, the observed or calculated result, and an explanation of one limitation. Keep the conditions and any excluded attempts with your result. A paper-reading submission must also cite the relevant primary-source location.

## Optional deeper reading

[Original extended notes](../../chapters/09-what-survives-a-change-of-robot.md). You can complete the course task without reading the research discussion.
