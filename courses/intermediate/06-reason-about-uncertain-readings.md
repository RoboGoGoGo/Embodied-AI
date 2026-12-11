# 6. Let a Robot Reason About Uncertain Measurements

Use probability, conditional information and simple fusion to interpret incomplete robot observations.

**Course:** Embodied AI Intermediate. **Week:** 6 of 16. **Format:** Concept session, worked-example session and CPU lab.

## What you will learn

- Distinguish bias, variance and an assumption about independent errors.
- Combine two scalar estimates using their declared uncertainty.
- Explain belief, prediction and measurement under partial observability.

## The idea

Two sensors disagree about the object position. Should the robot average them, trust the newest, or seek more information?

![A prior, likelihood and observation combine to update a hypothesis rather than treating a detector score as certainty.](../../assets/intermediate/diagrams/06-mechanism.png)

*Mechanism diagram: A prior, likelihood and observation combine to update a hypothesis rather than treating a detector score as certainty.*

### Probability describes information under assumptions

A random variable represents uncertain outcomes in a specified model. Its expected value is a probability-weighted average; variance describes expected squared deviation from that mean. Neither quantity automatically accounts for a shared calibration error. Repeating a biased measurement can produce a precise-looking but inaccurate estimate.

Conditional information changes what is plausible. For hypotheses $H$ and observation $z$, Bayes’ rule is

$$
P(H\mid z)=\frac{P(z\mid H)P(H)}{P(z)}.
$$

The prior $P(H)$ describes information before this observation. The likelihood $P(z\mid H)$ describes the observation model under that hypothesis. The denominator normalizes probabilities. It is not generally valid to swap $P(z\mid H)$ with $P(H\mid z)$. The numerical example below makes the base rate visible.

### Fuse independent scalar measurements

Suppose two unbiased measurements $z_1,z_2$ describe the same stationary scalar quantity. Their independent Gaussian errors have known positive variances $v_1,v_2$. With no additional informative prior, inverse-variance weighting gives

$$
v=\left(v_1^{-1}+v_2^{-1}\right)^{-1},\qquad
\hat x=v\left(\frac{z_1}{v_1}+\frac{z_2}{v_2}\right).
$$

Variances have squared measurement units. Standard deviation is $\sqrt v$ and returns to the original unit. The more precise measurement gets more weight; the result is not the unweighted mean unless the variances match. The model assumes the measurements concern the same quantity at an aligned time.

Correlated errors, unknown bias or an incorrect variance estimate can make this formula overconfident. Two cameras using the same faulty transform do not provide independent geometric evidence. Validate uncertainty against appropriate reference observations instead of attaching arbitrary “confidence” labels to a prediction.

### What changes when two cameras share an error?

For an equal-weight average $m=(z_1+z_2)/2$, expand the squared error rather than assuming the cross term vanishes. Let both readings be unbiased, with equal variance $v$, and let their error covariance be $c$. Then

$$
\operatorname{Var}(m)=\frac{v+v+2c}{4}=\frac{v+c}{2}.
$$

Covariance $c$ has units of square metres here. Correlation $\rho=c/v$ is dimensionless for these equal-variance readings. Independence gives $c=0$ and the familiar variance $v/2$. Positive correlation leaves more uncertainty. In the limiting case of identical errors, $c=v$, averaging returns variance $v$: copying a reading has not created a more accurate observation. The formula describes the average; unequal-variance optimal weighting requires a different derivation, developed in Advanced.

Take two sensors with 0.05 m standard deviation each, so $v=0.0025$ m². Let $c=0.0016$ m², corresponding to correlation 0.64. The average has variance 0.00205 m² and standard deviation about 0.0453 m. Pretending independence reports 0.0354 m. Both methods can return the **same position** while making different claims about its uncertainty.

This distinction matters when a grasp needs a small position error. Reporting a narrower interval has not physically reduced that error. Check the model against repeated controlled trials with independent reference positions, and retain camera identity, calibration and timing when diagnosing a mismatch.

### Correlation and fixed bias need different repairs

In a useful synthetic model, each camera error is a fresh shared disturbance plus its own independent noise. Shared disturbances change between independent trials. A fixed calibration bias, in contrast, stays in the same direction. Accounting for random correlation corrects the variance calculation; it does not subtract an unknown fixed offset. Supplying a known correction is additional calibration information and must be reported as such.

### Remember and predict when one observation is insufficient

A partially observed robot may need a distribution over plausible states, often called a belief, rather than one exact state vector. An update combines a prediction from earlier information with a new observation model. A full Kalman filter adds dynamics and covariance propagation; this week’s scalar fusion is a limited building block, not a complete filter.

A history of actions and observations can distinguish “object grasped” from “fingers closed beside object.” Timing remains part of the information. An old pose cannot be treated as a fresh observation merely because the other sensor is missing. Predict forward only under a declared model and keep the associated uncertainty.

### Let uncertainty affect the decision

When possible interpretations require different actions, another view or measurement can be useful. Its information benefit must be balanced against time and interaction cost. A task may remain feasible with one missing sensor if other evidence establishes the needed relationships; a policy architecture must also be prepared to accept that input pattern. An informative estimate and an executable action are separate parts of the system.

## Work it through

Let the first estimate be 0.30 m with standard deviation 0.02 m, so variance is 0.0004 m². The second is 0.34 m with standard deviation 0.04 m, giving variance 0.0016 m². The precision ratio is 4:1. The fused estimate is 0.308 m, variance 0.00032 m² and standard deviation about 0.0179 m under the stated assumptions.

For an authored grasp detector, suppose a valid grasp has prior probability 0.20, the positive rate given a valid grasp is 0.90, and the positive rate without a grasp is 0.10. A positive observation gives 0.18/(0.18 + 0.08), about 69.2%, rather than 90%.

![Independent Gaussian measurements at 0.30 and 0.34 metres combine at 0.308 metres with a narrower stated error distribution.](../../assets/intermediate/diagrams/06-example.png)

*Worked-example figure: Independent Gaussian measurements at 0.30 and 0.34 metres combine at 0.308 metres with a narrower stated error distribution.*

## Read the code

These Python examples are self-contained. Trace the supplied inputs before comparing the expected output; the separate CPU lab provides the complete reference exercise.

### Combine two scalar readings

```python
from math import sqrt
z1, v1 = 0.30, 0.02**2
z2, v2 = 0.34, 0.04**2
variance = 1/(1/v1 + 1/v2)
estimate = variance*(z1/v1 + z2/v2)
print(f"estimate: {estimate:.3f} m")
print(f"standard deviation: {sqrt(variance):.4f} m")
v, shared_covariance = 0.05**2, 0.0016
print(f"equal sensors, independence assumed: {sqrt(v/2):.4f} m")
print(f"equal sensors, shared error modelled: {sqrt((v+shared_covariance)/2):.4f} m")
```

**Expected output**

```text
estimate: 0.308 m
standard deviation: 0.0179 m
equal sensors, independence assumed: 0.0354 m
equal sensors, shared error modelled: 0.0453 m
```

**Trace one input.** The first sensor has four times the precision because its variance is one quarter as large. The weighted estimate lies closer to 0.30 m.

### Update a grasp hypothesis

```python
prior_grasp = 0.20
positive_given_grasp = 0.90
positive_given_no_grasp = 0.10
joint_true = prior_grasp * positive_given_grasp
joint_false = (1-prior_grasp) * positive_given_no_grasp
posterior = joint_true / (joint_true + joint_false)
print(f"grasp given positive: {posterior:.1%}")
```

**Expected output**

```text
grasp given positive: 69.2%
```

**Trace one input.** The denominator includes positive observations from both hypotheses. Ignoring the false-positive contribution would overstate the probability of a valid grasp.

## Your task

Run the reference from the repository root using Python and its standard library. No robot, GPU or external package is required:

```sh
python3 -B labs/semester.py --week 6 --seed 0 --output runs/semester/week-06.json
```

Before running, write a prediction. Then inspect the JSON result, change one declared condition and retain both outputs. A Bayesian calculation, a weighted-fusion derivation and a counterexample involving correlated sensor error.

### Paired uncertainty experiment

The optional standard-library [sensor-fusion exercise](../../labs/sensor_fusion.py) uses the equal-variance model above. Run it separately from the existing semester exercise:

```sh
python3 -B labs/sensor_fusion.py --seed 0 --trials 5000 --output runs/sensor-fusion/seed-0.json
```

The command refuses to replace an existing result. It retains the seed, source hash, assumptions and all scalar errors. Before running, predict whether ignoring correlation changes the average estimate, its declared standard deviation, or both. Compare RMSE with the fraction of true positions contained in the declared mean ± 1.96 standard deviations. That coverage has a nominal 95% interpretation only under the stated Gaussian model. The truth is used by the synthetic generator and evaluator, not supplied to the fusion function.

Repeat with a new seed and a new output path. Do not select the seed with the most attractive coverage. A supplied 0.08 m bias correction is a separate information condition, not a learned calibration result.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=precision). Compare a supplied calibration offset with an inferred uncertainty model. State which missing quantities would be needed to test probabilistic sensor fusion.

The browser provides a separate deterministic kinematic analogy with structured state, swept hand/carried-block checks and seeded starts. It does not execute the Python learner, perform camera perception or simulate full robot dynamics. Keep its outcomes separate from the CPU learning records.

## Check your understanding

1. Why can two agreeing sensors still be inaccurate?

2. What changes if the two measurements share a calibration error?

3. What does a 0.02 m standard deviation mean in the fusion calculation?

4. Why is this two-reading fusion not a complete robot state estimator?

5. Two equal-variance methods return the same mean but report standard deviations of 0.0354 m and 0.0453 m. With shared covariance 0.0016 m², which uncertainty model matches the stated experiment?

### Compare your reasoning

1. Agreement can result from a common bias or correlated error; it does not establish agreement with the physical quantity.

2. The independence and unbiasedness assumptions fail. Treating the readings as independent can underestimate uncertainty.

3. It specifies the assumed error scale of that measurement model; its variance is 0.0004 m². It needs an evidential basis.

4. It omits motion prediction, time alignment, covariance propagation, multiple state variables and possible observation-model errors.

5. The 0.0453 m model includes the cross-covariance term. Matching that formula is necessary but not sufficient: compare its coverage with independent trials, and test fixed bias separately.

## What to submit

A Bayesian calculation, a weighted-fusion derivation and a counterexample involving correlated sensor error. Include the predicted result, executed output, exact source/candidate identity, assumptions and at least one failure or untested condition.
