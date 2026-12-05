# Embodied AI Intermediate

Specify robot/data interfaces; compare imitation, interaction and model-based baselines; produce a reproducible experiment bundle.

**Level:** Intermediate. **Status:** First teaching edition, open for revision.

## Prerequisites

Complete Basics or explain feedback, episodes, reward and evaluation. Read and edit basic Python.

## How to study

Read a lesson, write a prediction, complete its task and check your explanation. Work at your own pace. The core exercises use a browser, paper or Python 3.8+ and its standard library. No robot or GPU is required. Advanced lessons teach research design; they do not pretend that CPU toy labs reproduce large models.

## Practice path

Use transfer → varied starts → clearance → two-object sorting in the [robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=transfer). Each lesson names a different comparison and submission. First make the contract explicit, then freeze controls, then export every evaluated attempt. The browser is sufficient for the bounded exercises; use the Python labs when studying actual tabular or model-fitting updates.

Do not count a hand-written repair as trained imitation or reward learning. Identify the artifact that changed and the experience used to change it. Separate development starts from evaluation starts before selecting a candidate.

## Lessons

1. [Specify an Episode Before Training](01-episode-contracts.md) — Define compatible observations, actions, timing and outcomes.
2. [Build an Imitation Baseline](02-imitation-baselines.md) — Compare label coverage under matched training and action budgets.
3. [Train from Rewards Without Confusing the Goal](03-reward-and-exploration.md) — Separate reward shaping, interaction cost and independent task checks.
4. [Fit and Validate a Dynamics Model](04-system-identification.md) — Measure prediction error and control usefulness separately.
5. [Create Experience with Task Programs](05-programmatic-experience.md) — Specify skill preconditions, postconditions and diverse scene splits.
6. [Run a Reproducible Comparison](06-reproducible-comparisons.md) — Build an auditable result bundle and a small ablation.

## Completion task

Produce a reproducible comparison bundle for one imitation, reward or dynamics experiment. Include a contract, matched control, held-out split, candidate identity, raw outcomes and resource accounting.

## Assessment rubric

Assess conceptual accuracy, whether the task can be independently followed, whether the comparison controls its claimed mechanism, and whether limitations match the evidence. A polished result without traceable conditions is incomplete. This course issues no accredited certificate or automated mastery claim.
