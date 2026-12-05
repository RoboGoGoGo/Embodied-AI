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

## Check your understanding

What makes an ablation informative?

**Suggested answer.** It isolates a declared intervention under comparable conditions and measures an outcome relevant to the hypothesis. Removing several components at once usually changes several hypotheses.

## What to submit

Submit your prediction, the observed or calculated result, and an explanation of one limitation. Keep the conditions and any excluded attempts with your result. A paper-reading submission must also cite the relevant primary-source location.
