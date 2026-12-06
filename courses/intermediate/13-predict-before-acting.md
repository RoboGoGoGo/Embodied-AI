# 13. Predict What Will Happen Before Acting

Fit a response model, validate its predictions and separate replanning from model learning.

**Course:** Embodied AI Intermediate. **Week:** 13 of 16. **Format:** Concept session, worked-example session and CPU lab.

## What you will learn

- Derive a least-squares proportional dynamics fit.
- Use fresh observations in a receding-horizon plan.
- Identify model exploitation and condition-dependent prediction errors.

## The idea

A planned movement should leave 14 cm to the target, but the new observation says 16 cm. Which quantities should the next decision revise?

![Observed action-response records fit a dynamics model; planning objectives and fresh feedback have separate roles.](../../assets/intermediate/diagrams/13-mechanism.png)

*Mechanism diagram: Observed action-response records fit a dynamics model; planning objectives and fresh feedback have separate roles.*

### Begin with an explicit response model

A dynamics model predicts later state from current state and action. A simple displacement approximation is $d_i\approx g u_i$, where command $u_i$ is dimensionless and travel $d_i$ is measured in centimetres. Gain g therefore has centimetres per unit command. This model fixes the intercept at zero and ignores effects such as load, contact, acceleration and direction.

Choose parameters by minimizing a declared prediction objective. For N measurements,

$$
L(g)=\frac{1}{N}\sum_i(g u_i-d_i)^2.
$$

Differentiate with respect to g, set the derivative to zero and collect terms. Provided at least one command is nonzero,

$$
\hat g=\frac{\sum_i u_i d_i}{\sum_i u_i^2}.
$$

This is a least-squares fit through the origin. It is not generally the unweighted average of individual ratios, because command magnitudes contribute differently. A zero-command dataset cannot identify the response gain from this model. Preserve the assumed representation and units with the fitted value.

### Validate predictions by condition

A residual is observed travel minus predicted travel. Examine it on measurements not used for the fit and by relevant condition, such as load or surface. Pooling records from two distinct dynamics can create an average model that matches neither well. Small errors in frequently visited easy states can coexist with a decisive error near a stopping or contact boundary.

A nonlinear learned world model can predict features, images or object motion. Its representation determines which errors can be checked directly. A visually plausible future is not automatically tied to executable actions, and correct hand prediction does not prove the carried object stays held.

### Plan with an objective and constraints

A simple finite-horizon planner compares candidate action sequences using predicted states:

$$
\min_{a_{0:H-1}}\sum_{t=0}^{H-1} c(\hat s_t,a_t)+c_T(\hat s_H),
\qquad \hat s_{t+1}=f_\theta(\hat s_t,a_t).
$$

The stage cost c, terminal cost $c_T$, horizon H and constraints specify what the planner prefers. The fitted predictor $f_\theta$ supplies consequences rather than goals. If a cost ignores dropping the object, an accurate model alone does not make the selected plan a good manipulation strategy.

Receding-horizon control executes an initial portion, receives a fresh observation and plans again. Replanning can improve behavior while the model stays fixed. Updating model parameters is a separate intervention. Compare fixed-model replanning against updated-model replanning under the same observation and interaction budget before attributing a gain to learning.

### Test success outside the predictor

Long imagined rollouts compound model errors. Optimization can find sequences that exploit those errors and score well only in prediction. Keep fresh execution outcomes, exact selected candidates and relevant physical diagnostics. The CPU response-fit and planning examples are small calculations; they do not establish contact-rich world-model control or hardware performance.

## Work it through

Measurements (u,d) = (0.25,3.5), (0.5,7), (1,14) give numerator 18.375 and denominator 1.3125, hence gain 14 cm per command. At a held-out command 0.75, the prediction is 10.5 cm. If a changed condition produces 7.5 cm, its residual is −3 cm.

For an 18 cm gap on a true gain-10 condition, a nominal gain-14 planner first sends a full command. Fresh gap is 8 cm. A fixed original two-command plan uses 4/14 for its second command and ends about 5.14 cm away. Fixed-model replanning uses 8/14 and ends about 2.29 cm away. Fitting gain 10 from the first observed move permits a second command 0.8 and predicts zero remaining gap in this exact noiseless model.

![The authored command-travel pairs fit gain 14, while a held-out command under gain 10 reveals a minus-three-centimetre residual.](../../assets/intermediate/diagrams/13-example.png)

*Worked-example figure: The authored command-travel pairs fit gain 14, while a held-out command under gain 10 reveals a minus-three-centimetre residual.*

## Read the code

These Python examples are self-contained. Trace the supplied inputs before comparing the expected output; the separate CPU lab provides the complete reference exercise.

### Fit and test a response gain

```python
pairs = [(0.25, 3.5), (0.5, 7.0), (1.0, 14.0)]
gain = sum(u*d for u,d in pairs)/sum(u*u for u,d in pairs)
predicted = gain*0.75
observed = 7.5
print(f"gain: {gain:.1f} cm/command")
print(f"held-out prediction: {predicted:.1f} cm")
print(f"changed-condition residual: {observed-predicted:.1f} cm")
```

**Expected output**

```text
gain: 14.0 cm/command
held-out prediction: 10.5 cm
changed-condition residual: -3.0 cm
```

**Trace one input.** The proportional fit predicts 10.5 cm, but the supplied changed-condition outcome is 7.5 cm. Keeping that condition label prevents the residual from disappearing into a pooled average.

### Separate plan and model changes

```python
measured_gap, actual_gain, nominal_gain = 8.0, 10.0, 14.0
for label, second_command in [("fixed plan", 4/14),
                              ("replan", 8/14),
                              ("updated model", 8/10)]:
    remaining = measured_gap - actual_gain*second_command
    print(f"{label}: {remaining:.2f} cm")
```

**Expected output**

```text
fixed plan: 5.14 cm
replan: 2.29 cm
updated model: 0.00 cm
```

**Trace one input.** The fresh observation changes the second command in fixed-model replanning. The updated-model case changes the assumed gain as well. The calculation assumes exact proportional motion.

## Your task

Run the reference from the repository root using Python and its standard library. No robot, GPU or external package is required:

```sh
python3 -B labs/semester.py --week 13 --seed 0 --output runs/semester/week-13.json
```

Before running, write a prediction. Then inspect the JSON result, change one declared condition and retain both outputs. A model-fit derivation, held-out residuals, the three-controller comparison and a model-exploitation failure hypothesis.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=clearance). Predict block clearance, freeze candidate heights and inspect actual teaching-world outcomes; keep geometric checks separate from the scalar response-fitting exercise.

The browser provides a separate deterministic kinematic analogy with structured state, swept hand/carried-block checks and seeded starts. It does not execute the Python learner, perform camera perception or simulate full robot dynamics. Keep its outcomes separate from the CPU learning records.

## Check your understanding

1. Why can an unweighted average of travel/command ratios differ from the least-squares gain?

2. What control isolates the benefit of updating a model?

3. How can a correct predictor still support an undesirable plan?

4. Why is a high imagined reward not independent validation?

### Compare your reasoning

1. Least squares weights ratio contributions by squared command magnitude when the intercept is fixed at zero.

2. Use replanning with the original fixed model under the same observations, constraints and budgets.

3. The objective or constraints can prefer an outcome that misses the human-intended task, even if its consequence is predicted accurately.

4. The optimizer can exploit approximation errors in the same predictor; fresh relevant execution supplies different evidence.

## What to submit

A model-fit derivation, held-out residuals, the three-controller comparison and a model-exploitation failure hypothesis. Include the predicted result, executed output, exact source/candidate identity, assumptions and at least one failure or untested condition.
