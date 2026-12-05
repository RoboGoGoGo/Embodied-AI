# 1. Partial Observability and Sensor Changes

Design a belief-state experiment with sensor ablations.

**Course:** Embodied AI Advanced. **Level:** Advanced.

## What you will learn

By the end, you should be able to design a belief-state experiment with sensor ablations.

## The idea

An observation can correspond to several possible world states. A memoryless policy must choose the same action for those identical observations even when the hidden states require different actions. Histories or learned state estimates can help, but may also carry stale or misleading evidence.

Design sensor comparisons around information, timing and calibration. A missing camera, shifted camera and delayed camera are distinct interventions. Match compute and action budgets when comparing fusion methods, and identify what privileged information the estimator or evaluator sees. A robust average score can hide a specific catastrophic sensor combination.

## Work it through

Two worlds show the same current gap reading: one reading is fresh, the other predates a move. A timestamp and action history can distinguish them only if the timing convention and motion model are reliable.

## Your task

Extend the rover protocol on paper with a missing-observation event. Define estimator inputs, uncertainty handling and stop behavior. Compare memoryless feedback, history compensation and an explicitly privileged state baseline. Submit an intervention matrix and failure taxonomy.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/rover.py --trace
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

An editable **feedback** browser lab is available with this lesson on the website. Run the starter, change one behavior, and inspect a trace before using the reference solution.

## Check your understanding

Can sensor dropout robustness establish robustness to relocated cameras?

**Suggested answer.** No. Missing information and systematically transformed information are different shifts and require separate tests.

## What to submit

Submit your prediction, the observed or calculated result, and an explanation of one limitation. Keep the conditions and any excluded attempts with your result. A paper-reading submission must also cite the relevant primary-source location.
