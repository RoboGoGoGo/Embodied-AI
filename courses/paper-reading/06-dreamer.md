# 6. Read a World-Model Learning System

Dreamer: distinguish imagined optimization from environment evidence.

**Course:** Embodied AI Paper Reading. **Level:** Reading seminar.

## What you will learn

By the end, you should be able to dreamer: distinguish imagined optimization from environment evidence.

## Primary reading

[Dreamer: distinguish imagined optimization from environment evidence.](https://arxiv.org/abs/2301.04104)

Primary landing page verified on 5 December 2026. Read the linked paper itself before completing the assignment. These notes are a reading guide, not a full paper review or a reproduced result.

## The idea

This world-model study combines learning a model with learning behavior using imagined trajectories. The course focuses on the evidence boundary: predictions and imagined returns are internal quantities, while environment outcomes are external tests. The simple rover identification lab does not reproduce the full system.

## Work it through

Trace observation encoding, transition prediction, reward prediction and behavior learning. Identify where real environment interactions enter and how they are counted. Read domain coverage and per-domain results before describing the method as general.

## Your task

Create a diagram marking real and imagined data flows. Propose a model-exploitation counterexample and a fixed-budget baseline. Use the planning lab to explain the concept while explicitly listing the learned representation and policy optimization components it omits.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/planning.py
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

## Check your understanding

What result would distinguish the paper’s stated claim from a broader claim it does not test?

**Suggested answer.** A strong answer separates the paper’s reported evidence, your interpretation and your proposed experiment. Cite the exact paper version and the relevant figure, table or algorithm; missing information remains unknown.

## What to submit

Submit your prediction, the observed or calculated result, and an explanation of one limitation. Keep the conditions and any excluded attempts with your result. A paper-reading submission must also cite the relevant primary-source location.
