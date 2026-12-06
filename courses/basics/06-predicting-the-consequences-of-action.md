# 6. Predicting the Consequences of Action

Explain how predictions and new observations guide action.

**Course:** Embodied AI Basics. **Format:** Illustrated reading. **Study time:** about 25–40 minutes, including the questions.

## What you will learn

- Separate a model’s prediction from an observation and from the goal used by a planner.
- Estimate a simple action response and explain what its validation establishes.
- Reason about planning horizon, replanning, uncertainty and model exploitation.

## The idea

A movement should leave a 14 cm gap, but the new measurement says 16 cm. Should the robot change its next plan, its model, or both?

Before moving, a robot can ask what an action is likely to cause. A model answers a prediction question; a planner uses such predictions to compare choices. This is useful only when the predictions are adequate for the decision. A detailed imagined scene can still omit the contact or response that determines whether the real task succeeds.

![A wheeled robot meets a change from smooth floor to carpet. A motion model may need new measurements when conditions change.](../../assets/basics/06-prediction-and-observation.webp)

*A wheeled robot meets a change from smooth floor to carpet. A motion model may need new measurements when conditions change. AI-generated illustration.*

### What a dynamics model predicts

A **dynamics model** relates a current situation and action to a later situation. A simple version might predict displacement from a motor command. A larger model can predict learned features, images, object motion or several possible outcomes. The output representation determines which errors can be checked directly.

A model can be analytical, learned from experience or a mixture. An analytical model still has assumptions and parameters. A learned model still needs data and an objective. Calling either one a “world model” does not establish that it captures every relevant part of the world.

For the cup task, predicting where the hand moves is different from predicting whether the cup stays in the grasp. Object contact, load and friction may matter even if the hand trajectory is accurately predicted.

### A planner also needs a goal and constraints

Predictions alone do not specify what the robot should prefer. A **planner** compares candidate actions using an objective, such as reaching a target, and constraints, such as permitted poses or contact conditions. The selected plan depends on both the model and the objective.

A model could accurately predict that an action drops the cup. If the planner values only fast hand motion, it may still choose that action. This is a goal-design failure rather than evidence that prediction was inaccurate. Diagnose the predictor, objective and execution separately.

### Fitting a response from experience

For a proportional approximation, let command u produce travel approximately equal to gain g multiplied by u. If a half command moves 7 cm, the estimate from that example is g = 7 / 0.5 = 14 cm per full command.

The word “approximately” matters. A constant-gain model ignores effects such as starting speed, load, direction and contact. Multiple measurements can reveal whether the approximation is useful in the intended range. A model fitted on gentle motion should not be assumed valid during a collision or a heavy lift.

**System identification** is estimating aspects of a system from observed inputs and responses. A calibration supplied by a person and a parameter inferred from new interaction can produce the same final number while using different information. Report which happened.

### One-step accuracy and multi-step planning

A model can predict the next short movement well while accumulating error over a longer plan. Later predictions are based on earlier predicted states, so an early mistake can change every subsequent input. A long planning horizon can consider delayed benefits, but it can also rely on less trustworthy forecasts.

**Receding-horizon control** plans ahead, executes an initial part and replans from new information. The shorter commitment lets observations correct a mistaken forecast. It also requires sensing and planning to finish in time. A fixed model can be used this way without learning any new parameters.

### Updating the plan versus updating the model

There are at least three different systems:

| System | What changes after a fresh observation? |
| --- | --- |
| Fixed open-loop plan | Neither the selected sequence nor the model is revised |
| Replanning with a fixed model | The next plan changes; the predictor stays the same |
| Replanning with an updated model | Both the estimate of response and the next plan can change |

An improvement in one comparison does not establish the benefit of the other mechanism. To attribute a gain to model learning, compare it with suitable replanning that receives the same observations and keeps the original model.

### Uncertainty can change which experiment is useful

If two gain estimates remain plausible, a small probe may distinguish them before a longer movement. The probe uses interaction and can fail to be informative when the sensor is noisy. Choosing a more informative action is different from receiving an exact hidden parameter from the evaluator.

A prediction interval can help reveal where the model is uncertain, provided the interval is validated. An incorrectly confident model can be worse for planning than a simpler model whose limits are known. When observations contradict the model, preserve the discrepancy instead of replacing the observation with the preferred forecast.

### Why success in imagination is insufficient

An optimizer can discover action sequences that exploit a model’s errors. Predicted reward can rise because the policy found unrealistic transitions, not because the real robot improved. This is one form of **model exploitation**.

The necessary check is execution in the relevant environment under declared conditions, with the exact selected candidate and resource budget. If an image-predicting model produces a plausible future video, also ask whether the predicted actions are grounded in executable robot commands. Visual plausibility and controllability are separate properties.

## Work it through

![A rover starts 28 centimetres away, predicts 14 centimetres remaining after one command, observes 16, and can replan or separately update its response model.](../../assets/basics/diagrams/06-replanning.png)

*Solid arrows follow action and fresh observation. The dashed branch proposes a model update from the measured 12 cm movement. Replanning from 16 cm can also keep the original model; distinguish those changes.*

Fit the gain from three authored measurements: command 0.25 gives 3.5 cm, 0.5 gives 7 cm and 1 gives 14 cm. Each yields 14 cm per full command. Agreement supports the proportional approximation on those measurements; an additional held-out movement tests it beyond its fitting rows.

A rover now has a 28 cm gap. Its gain estimate is 14, so the plan predicts that two full commands will finish. After the first, a fresh measurement shows a 16 cm gap. Actual travel was 12 cm rather than the predicted 14 cm.

A fixed two-command sequence commits to its second full command anyway. Replanning with the old model uses the 16 cm gap but retains gain 14. Updating the model from the latest move proposes gain 12, although that single estimate may be noisy. Neither update makes a large command automatically correct; the current uncertainty and action limits still matter.

For a simple planning check, suppose a 6 cm gap and two plausible gains, 10 and 14. A command 6/14 predicts zero gap under gain 14 and leaves about 1.71 cm under gain 10. A command 6/10 predicts zero under gain 10 but overshoots by 2.4 cm under gain 14. Which is preferable depends on the declared tolerance and cost of overshoot, not just on choosing one favorite model.

## Read the code

These short Python examples are explained on the page. Their inputs and outputs are provided, so you can follow them without running anything.

### Fit a proportional response

Here command and travel are supplied data. Fit travel approximately equal to gain times command, with zero intercept.

```python
def fit_gain(pairs):
    numerator = 0.0
    denominator = 0.0
    for command, travel in pairs:
        numerator += command * travel
        denominator += command ** 2
    if denominator == 0:
        raise ValueError("Need at least one nonzero command")
    return numerator / denominator

measurements = [(0.25, 3.5), (0.5, 7.0), (1.0, 14.0)]
gain = fit_gain(measurements)
print(f"fitted response: {gain:.1f} cm per full command")
print(f"prediction for command 0.5: {gain * 0.5:.1f} cm")
```

**Expected output**

```text
fitted response: 14.0 cm per full command
prediction for command 0.5: 7.0 cm
```

**Trace one input.** The loop adds command × travel to the numerator: 0.875 + 3.5 + 14 = 18.375. It adds command² to the denominator: 0.0625 + 0.25 + 1 = 1.3125. Their ratio is 14. This is a fit constrained to predict zero travel at zero command.

The ratio of sums minimizes squared travel error for this one-parameter, zero-intercept model. The fit is not a validation result. Different loads, starting velocities or held-out commands can reveal that the model is inadequate.

### Compare predictions under two models

Treat 10 and 14 cm per full command as two supplied plausible responses. Compare predicted gaps for the same proposed action.

```python
gap = 6.0
command = gap / 14.0
for possible_gain in [10.0, 14.0]:
    predicted_gap = gap - possible_gain * command
    print(f"gain={possible_gain:.0f}: gap={predicted_gap:.2f} cm")
```

**Expected output**

```text
gain=10: gap=1.71 cm
gain=14: gap=0.00 cm
```

**Trace one input.** The chosen command is 6/14 ≈ 0.429. At gain 10 it predicts about 4.29 cm travel and 1.71 cm remaining. At gain 14 it predicts 6 cm travel and zero remaining. Both are predictions for the same command.

These are two predictions, not two observed trials. Choosing which action is preferable also requires a tolerance, costs and model-validity assumptions.

## Think it through

1. A pushing model predicts 10 cm of box travel but the box moves 4 cm. Give one possible model failure, one sensing explanation and one additional observation that could help distinguish them.
2. A planner succeeds more often after receiving fresh camera frames. What control is needed before attributing the gain to model learning?
3. A policy obtains high predicted reward but fails fresh physical trials. Explain why repeating optimization in the same model is not independent validation.
4. A robot is given the exact floor-response parameter by the test harness. Is that evidence that it identified the parameter from experience?

### Compare your reasoning

1. The model may ignore friction or load, or the measured box pose may be biased or delayed. An independently calibrated, time-aligned before/after pose measurement helps distinguish real short travel from an observation error.

2. Use a replanning control with the same fresh frames and the original fixed model. Only a comparison that isolates the model update can attribute an additional gain to learning that model.

3. Optimization repeatedly queries the same approximation and can exploit its errors. It supplies no new evidence that predicted transitions occur in the relevant environment; fresh execution under a frozen candidate is needed.

4. No. The harness supplied the parameter as extra information. Identification requires estimating it from declared inputs and observed responses, with its collection cost and error reported.

## Check your understanding

1. **Does a more realistic-looking prediction guarantee better control?** No. The errors relevant to action choice, such as contact and executable response, can remain hidden by visual detail.
2. **Does replanning imply learning?** No. New observations can change a plan while the predictor stays fixed.
3. **Why hold out measurements?** Fitting error and predictive performance on other relevant conditions are different evidence. Reusing fitting rows cannot test that distinction.
4. **Can an accurate model produce a bad plan?** Yes. An unsuitable objective or an infeasible execution interface can undermine an otherwise accurate forecast.

## Explain it in your own words

Explain a model-based movement using the model’s inputs and outputs, fitting data, uncertainty, planning objective, execution horizon and independent outcome check. Identify the control needed to isolate model learning.

## Optional deeper reading

[MuJoCo’s computation documentation](https://mujoco.readthedocs.io/en/stable/computation/) is an optional technical reference for physical modeling. The [recent world-model reading guide](../paper-reading/03-world-models-and-executable-actions.md) examines a much larger learning system; this lesson’s arithmetic does not reproduce it.

[Original extended notes](../../chapters/06-predicting-the-consequences-of-action.md) provide additional discussion. The explanation, calculations and questions above stand on their own; software exercises remain separate lab activities.
