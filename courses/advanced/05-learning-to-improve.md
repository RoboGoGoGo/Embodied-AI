# 5. Evaluate a Learning-to-Improve Claim

Distinguish policy selection, procedure learning and evaluation leakage.

**Course:** Embodied AI Advanced. **Level:** Advanced.

## What you will learn

By the end, you should be able to distinguish policy selection, procedure learning and evaluation leakage.

## The idea

A learning procedure may choose exploration actions, training examples or update rules. Testing whether experience improves that procedure requires later learning problems, not just a final policy score. Hold initial learner conditions and relevant resources comparable, and distinguish development from final evaluation.

Retain the procedure itself as an artifact. Record which episodes were used to choose it and which were reserved for later tests. Include a counterexample or stress condition that probes the mechanism. Recursive improvement and general robot intelligence remain research objectives; a bounded procedure comparison should not be promoted into either claim.

## Work it through

Choosing the best of twenty collection rules using a final test suite consumes that suite for development. Reusing its score as independent evidence hides selection effects even when every rule has an equal rollout budget.

## Your task

Run the improvement lab. Specify a matched-start baseline, an interaction-cost model, a later-problem split and a retained collection artifact. Identify how the changed actuator condition challenges the learned rule. Write a falsifiable claim that fits this experiment’s scope.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/improvement.py
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

## Check your understanding

What should be held fixed when comparing improvement procedures?

**Suggested answer.** Declare matched learner starts, resources, task exposure and evaluation rules. If any differs, report the difference and limit the causal claim.

## What to submit

Submit your prediction, the observed or calculated result, and an explanation of one limitation. Keep the conditions and any excluded attempts with your result. A paper-reading submission must also cite the relevant primary-source location.
