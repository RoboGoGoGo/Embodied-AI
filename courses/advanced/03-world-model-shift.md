# 3. World Models Under Distribution Shift

Test whether imagined improvements survive real environment evaluation.

**Course:** Embodied AI Advanced. **Level:** Advanced.

## What you will learn

By the end, you should be able to test whether imagined improvements survive real environment evaluation.

## The idea

A learned model is fitted on some distribution of histories and actions. A planner or policy optimizer can query it elsewhere. Low average prediction error on logged data therefore does not guarantee that model-optimized behavior will work in the environment.

Separate fitting transitions, selecting procedures and final evaluation. Include a direct-interaction baseline and account for real environment steps as well as model calls. Model uncertainty can be useful, but a confidently wrong model remains possible. Multi-step error, reward-model error and termination-model error can produce different failures.

## Work it through

A model predicts unusually large progress for a command combination rarely present in its training data. An optimizer repeatedly selects that sequence. The apparent imagined return rises while actual placement success falls.

## Your task

Create a model-exploitation counterexample using a gain that changes outside a fitted range. Write a test comparing fixed-model planning, online identification and direct feedback. Declare the real interaction budget and do not call the arithmetic model a reproduction of Dreamer.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/planning.py
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

An editable **planning** browser lab is available with this lesson on the website. Run the starter, change one behavior, and inspect a trace before using the reference solution.

## Check your understanding

What evidence would support a model’s value for control?

**Suggested answer.** Fresh task outcomes under declared conditions and resources, alongside prediction diagnostics and relevant controls. Prediction accuracy alone is not the final control result.

## What to submit

Submit your prediction, the observed or calculated result, and an explanation of one limitation. Keep the conditions and any excluded attempts with your result. A paper-reading submission must also cite the relevant primary-source location.
