# 6. Design an Advanced Research Capstone

Write a feasible preregistered experiment with an auditable evidence plan.

**Course:** Embodied AI Advanced. **Level:** Advanced.

## What you will learn

By the end, you should be able to write a feasible preregistered experiment with an auditable evidence plan.

## The idea

An advanced project should answer one precise question with a comparison you can actually run. Choose a mechanism such as recovery coverage, model-based planning, sensor-history use or retained exploration. Define what observation would falsify your preferred explanation.

Preregister the candidate family, evaluation starts, failure handling, selection rule and resource limits before the final comparison. Save enough evidence to reconstruct both successes and failures. A planned hardware experiment is not a hardware result, and a small simulation exercise is not a benchmark reproduction. State which part is implemented, which is proposed and which depends on unavailable equipment or compute.

## Work it through

A hypothesis says recovery labels help under displaced starts. The key control matches the number of labels; a useful stress condition changes the sign of the displacement. A null result remains informative if the protocol and raw attempts are retained.

## Your task

Submit a two-page protocol and a runnable CPU baseline using one existing lab. Include a data lineage diagram, candidate identities, one ablation, uncertainty/reporting plan, resource ledger and a failure interpretation table. Optional native experiments must name their simulator and artifact contracts.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/evaluation.py
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

## Check your understanding

What makes a capstone complete without access to a robot?

**Suggested answer.** A concrete executable baseline, falsifiable comparison, honest scope and retained evidence. It does not need to imply hardware performance or frontier competence.

## What to submit

Submit your prediction, the observed or calculated result, and an explanation of one limitation. Keep the conditions and any excluded attempts with your result. A paper-reading submission must also cite the relevant primary-source location.
