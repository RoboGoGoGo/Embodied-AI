# 3. Train from Rewards Without Confusing the Goal

Separate reward shaping, interaction cost and independent task checks.

**Course:** Embodied AI Intermediate. **Level:** Intermediate.

## What you will learn

By the end, you should be able to separate reward shaping, interaction cost and independent task checks.

## The idea

Reinforcement learning optimizes an expected return under an environment and policy class. Before comparing algorithms, inspect reset distributions, action limits, reward terms and termination. Small environment changes can make a reward much easier without improving the intended task.

A useful experiment compares the same learner under a proxy reward and an outcome-based reward while retaining trajectories. Record failed attempts and evaluator interventions. If a task checker uses hidden simulator state, keep that state out of the policy’s observation unless privileged access is part of the declared setup.

## Work it through

A reward grants one point near a tray on every step. Waiting beside it may outscore a prompt placement that terminates the episode. This is a reward-definition problem, not proof that the optimizer is malfunctioning.

## Your task

Run the interaction lab and annotate a reward-hacking example. Specify an independent success predicate and a fresh evaluation distribution. Estimate the interaction cost of collecting 100 attempts including resets and failures.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/interaction.py
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

## Check your understanding

When can hidden simulator state legitimately be used?

**Suggested answer.** For an explicitly privileged teacher or evaluator, with that boundary documented. It must not silently become an input to a claimed deployment policy.

## What to submit

Submit your prediction, the observed or calculated result, and an explanation of one limitation. Keep the conditions and any excluded attempts with your result. A paper-reading submission must also cite the relevant primary-source location.
