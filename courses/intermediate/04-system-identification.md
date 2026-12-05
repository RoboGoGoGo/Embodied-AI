# 4. Fit and Validate a Dynamics Model

Measure prediction error and control usefulness separately.

**Course:** Embodied AI Intermediate. **Level:** Intermediate.

## What you will learn

By the end, you should be able to measure prediction error and control usefulness separately.

## The idea

System identification estimates a transition rule from action-response records. Start with the simplest useful model, such as displacement equals gain times command. Use a separate set of transitions for validation and inspect residuals by condition.

The same prediction error can have different control consequences. An error near a stopping boundary may change success while a larger error far from the goal does not. Compare open-loop rollout predictions with closed-loop control. A planner can exploit model errors by selecting actions that look favorable only inside the model.

## Work it through

Two samples give gains 14 and 18 cm per command. Averaging may be reasonable under measurement noise but misleading if they correspond to different loads. Preserve the condition labels before pooling.

## Your task

Run the planning experiment. Build an identification/evaluation split, calculate one residual by hand, and compare the fixed-plan and updated-model controllers. Submit both prediction and task-outcome tables.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/planning.py
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

An editable **planning** browser lab is available with this lesson on the website. Run the starter, change one behavior, and inspect a trace before using the reference solution.

## Check your understanding

Why should the model used for evaluation not be refitted on the final test outcomes?

**Suggested answer.** Those outcomes would become adaptation data. You can report an online-adaptation protocol, but must then budget and evaluate it as such.

## What to submit

Submit your prediction, the observed or calculated result, and an explanation of one limitation. Keep the conditions and any excluded attempts with your result. A paper-reading submission must also cite the relevant primary-source location.
