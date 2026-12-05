# 1. Read a Sequential Learning Argument

DAgger: how learner actions change the state distribution.

**Course:** Embodied AI Paper Reading. **Level:** Reading seminar.

## What you will learn

By the end, you should be able to dAgger: how learner actions change the state distribution.

## Primary reading

[DAgger: how learner actions change the state distribution.](https://proceedings.mlr.press/v15/ross11a.html)

Primary landing page verified on 5 December 2026. Read the linked paper itself before completing the assignment. These notes are a reading guide, not a full paper review or a reproduced result.

## The idea

DAgger studies sequential imitation when the learner’s actions influence later observations. Its central lesson for this course is that ordinary held-out action loss under an expert distribution does not by itself characterize learner rollouts. The reduction’s guarantees depend on its stated assumptions; they are not a general safety guarantee.

## Work it through

Read the problem setup, the dataset aggregation algorithm and the assumptions behind the guarantees. Draw where the expert is queried and where the learner acts. Keep surrogate prediction loss separate from task cost.

## Your task

Use the recovery lab to construct a nominal-coverage failure and a matched-label comparison. Explain which part resembles the paper’s motivation and which parts of its algorithm or assumptions you did not implement.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/imitation.py --budget 2 3
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

## Check your understanding

What result would distinguish the paper’s stated claim from a broader claim it does not test?

**Suggested answer.** A strong answer separates the paper’s reported evidence, your interpretation and your proposed experiment. Cite the exact paper version and the relevant figure, table or algorithm; missing information remains unknown.

## What to submit

Submit your prediction, the observed or calculated result, and an explanation of one limitation. Keep the conditions and any excluded attempts with your result. A paper-reading submission must also cite the relevant primary-source location.
