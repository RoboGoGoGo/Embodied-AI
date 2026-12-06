# 2. Estimate Robot State from Imperfect Sensors

Derive Gaussian filtering, linearize a nonlinear sensor and test consistency under calibration error.

**Course:** Embodied AI Advanced. **Week:** 2 of 16. **Level:** Graduate. **Format:** Derivation, numerical checks, CPU lab and research discussion.

## What you will learn

- Derive the Kalman gain and Joseph covariance update.
- Linearize a range observation and reason about local observability.
- Separate stochastic sensor noise from persistent calibration error.

## The idea

![The filter propagates uncertainty under a declared noise model; biased calibration is a different error source.](../../assets/advanced/diagrams/02-mechanism.png)

*Mechanism diagram: The filter propagates uncertainty under a declared noise model; biased calibration is a different error source.*

### Why a confident estimate can be wrong

A robot combines joint encoders, a moving wrist camera and a stationary camera. Agreement is meaningful only after coordinate transforms and capture times are aligned. A consistent 4 cm calibration error does not disappear by collecting more frames. If a filter assumes independent zero-mean noise, repeated biased readings can make its covariance shrink while the actual error persists. State estimation must model the source of uncertainty rather than merely average sensors.

For a linear Gaussian model, let motion obey xnext = Ax + Bu + process noise and measurement obey z = Hx + measurement noise. Noises are independent, zero mean, with covariances Q and R. A Gaussian prior stays Gaussian. Prediction gives

$$
\hat x^-_{t+1}=A\hat x_t+Bu_t,\qquad P^-_{t+1}=AP_tA^\top+Q.
$$

The measurement residual is z minus the predicted measurement. Its covariance S includes both uncertain state and measurement noise. The update is

$$
S=HP^-H^\top+R,\quad K=P^-H^\top S^{-1},\quad \hat x=\hat x^-+K(z-H\hat x^-).
$$

### Derive rather than memorize the gain

Write estimation error after an affine correction. Its covariance is (I − KH)Pminus(I − KH)transpose + KRKtranspose. Differentiating its trace with respect to K and setting the derivative to zero gives K S = Pminus Htranspose. Solve that linear system instead of explicitly forming a matrix inverse in production numerical code. The two covariance terms are the **Joseph form**, which preserves symmetry and positive semidefiniteness better under floating-point roundoff.

$$
P=(I-KH)P^-(I-KH)^\top+KRK^\top.
$$

Small R means trusting measurements, not that measurements actually deserve trust. A misspecified R can produce a visually smooth but statistically inconsistent estimate. Check normalized innovation squared, residual autocorrelation and coverage against known state in a controlled simulation. The statistic residualtranspose Sinverse residual has a chi-square interpretation only under the appropriate Gaussian/model assumptions.

### Nonlinear sensing and observability

A range sensor measures the Euclidean distance from a landmark. Linearizing a differentiable observation h around the predicted mean produces Jacobian H. At a nonzero planar position relative to the landmark, the range Jacobian is [x/r, y/r]. One range constrains radial displacement but not the tangential direction locally. Motion and later measurements may resolve the ambiguity. A small covariance is not evidence that an unobservable quantity became observable.

The extended Kalman filter propagates local linear approximations. Large uncertainty, multimodal hypotheses and near-singular geometry can make that approximation unreliable. Particle filtering represents multiple weighted hypotheses at additional computation cost. Neither method automatically solves unknown association between an image detection and an object identity.

### Work it through

With scalar predicted variance 0.09 and measurement variance 0.01, the gain is 0.9. A predicted mean of 0.4 m and measurement of 0.5 m give corrected mean 0.49 m. Joseph covariance is 0.009 square metres. The standard deviation is about 0.0949 m; variance and standard deviation have different units. If the camera is systematically shifted, augment the state with a bias only if the task and sensing provide enough information to distinguish bias from physical position.

The reference uses a scalar random walk with Q = 0.01 and R = 0.04. It records every gain, mean and variance. This validates a filter calculation under declared assumptions. It does not validate the extrinsics, synchronization or noise model of a real multi-camera robot.

![Four executed scalar Kalman updates show posterior means and model-based plus-or-minus-one-standard-deviation bars.](../../assets/advanced/diagrams/02-example.png)

*Reference figure: Read its axes and scope label. The underlying executed values and source hash are retained in the repository’s figure data.*

## Reference observation

The reference retains four scalar filter steps, including posterior mean, variance and gain. The figure bars are model-based posterior standard deviations; they are not empirical confidence intervals from repeated physical trials. Test consistency separately under generated noise and bias.

## Read the code

These self-contained Python examples need only the standard library. Their expected output is executed and checked during local validation. The separate complete lab uses CPU PyTorch.

### Numerical check 1

```python
predicted, measurement = 0.4, 0.5
p, r = 0.09, 0.01
k = p/(p+r)
mean = predicted+k*(measurement-predicted)
cov = (1-k)**2*p + k*k*r
print(f"gain={k:.3f}; mean={mean:.3f} m")
print(f"variance={cov:.6f} m^2")
```

**Expected output**

```text
gain=0.900; mean=0.490 m
variance=0.009000 m^2
```

**Trace one input.** The residual is 0.1 m. Multiplying by gain 0.9 adds 0.09 m; covariance has squared units.

### Numerical check 2

```python
import math
x, y, eps = 0.3, 0.4, 1e-6
analytic = x/math.hypot(x,y)
numeric = (math.hypot(x+eps,y)-math.hypot(x-eps,y))/(2*eps)
print(f"analytic={analytic:.6f}; finite difference={numeric:.6f}")
print(f"absolute error < 1e-8: {abs(analytic-numeric)<1e-8}")
```

**Expected output**

```text
analytic=0.600000; finite difference=0.600000
absolute error < 1e-8: True
```

**Trace one input.** A central finite difference checks the radial Jacobian at a nonsingular point; the origin needs separate handling.

## Your task

Run the scalar filter and retain its covariance trace. Implement a two-dimensional EKF extension and compare its analytic measurement Jacobian with central differences. Generate independent-noise and constant-bias conditions separately, then compare empirical squared error with reported covariance. Test covariance symmetry and positive semidefiniteness after every update. The supplied scalar lab is the executable baseline, not a full EKF implementation.

From the repository root, after the [isolated graduate lab setup](README.md#cpu-lab-setup):

```sh
python -B labs/graduate.py --week 2 --seed 0 --output runs/graduate/week-02-seed-0.json
```

The command refuses an existing output or checkpoint path. Choose a new name for another attempt. JSON retains conditions and numerical results; the adjacent PyTorch file retains candidate weights and available optimizer states for inspection. It is not a complete training-resume implementation. The lab uses authored synthetic states/data and disclosed reward or target supervision, rather than a native robot simulator.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=precision). Use a hand-written program to illustrate the lesson’s information, action or evaluation question. Freeze the program before comparing the three declared starts, then export code and traces. Explain which assumptions differ from the Python experiment.

The browser is a deterministic kinematic teaching analogy. It does not run PyTorch, train the neural candidates, perform image perception or reproduce native robot physics. Keep browser results in a separate evidence table.

## Check your understanding

1. Derive K by minimizing scalar posterior variance and identify the independence assumption.

2. Why can repeated biased observations reduce covariance without reducing actual error?

3. Construct a locally unobservable range-only perturbation at (0.3, 0.4).

### Compare your reasoning

1. Differentiate (1−k)^2p + k^2r to get k = p/(p+r); correlated errors require cross-covariance terms.

2. The assumed model treats repeated errors as fresh independent evidence. A shared calibration error violates that model.

3. The Jacobian is (0.6, 0.8), so a perturbation proportional to (−0.8, 0.6) has zero first-order range change.

## What to submit

A derivation with assumptions, the two numerical checks, the exact executed lab report/candidate, a controlled comparison and a failure analysis. Distinguish the provided baseline from your implemented extension and a proposed native study. Include training/data/evaluation budgets, independent-seed results where appropriate and a claim limited to the tested conditions. Keep unsuccessful attempts.

## Primary reading

[RoboticsBook](https://www.roboticsbook.org/) supplies probabilistic estimation and geometry context. Re-derive one filtering step using its notation; document any differences in whether a measurement is indexed before or after an action.

For the reading critique, name its original contribution, reconstruct one method term, identify supervision and target exposure, and propose a mechanism-specific ablation. Foundational method papers support the derivations; the separate Paper Reading seminar supplies the recent November–December 2026 robotics discussion.
