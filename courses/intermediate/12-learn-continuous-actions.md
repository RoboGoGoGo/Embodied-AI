# 12. Learn Smooth, Continuous Robot Actions

Derive a small stochastic-policy update and distinguish sampled actions, mean actions and executable control.

**Course:** Embodied AI Intermediate. **Week:** 12 of 16. **Format:** Concept session, worked-example session and CPU lab.

## What you will learn

- Explain why a continuous action cannot be enumerated in a small Q table.
- Derive a Gaussian score-function update and an action-independent baseline.
- Introduce actor–critic roles without claiming a full deep-RL implementation.

## The idea

A robot needs a real-valued movement rather than a choice between left and right. How can reward change the distribution of those movements?

![A stochastic action distribution receives a score-weighted reward update; the action transform and baseline are part of the definition.](../../assets/intermediate/diagrams/12-mechanism.png)

*Mechanism diagram: A stochastic action distribution receives a score-weighted reward update; the action transform and baseline are part of the definition.*

### Parameterize a distribution over actions

A continuous action might request a hand displacement or velocity, but its units, frame and controller mapping still matter. For an inspectable one-step teaching task, sample an unconstrained scalar displacement from a Gaussian policy:

$$
a\sim\mathcal N(\mu,\sigma^2).
$$

The policy mean $\mu$ is trainable and standard deviation $\sigma=0.25$ is fixed in the reference lab. The scalar coordinate is abstract; samples are not sent to a hardware controller. An actual bounded actuator interface requires a declared action distribution and transformation. Clipping samples while pretending their likelihood is unchanged can invalidate a gradient calculation.

### Connect reward to parameter changes

For a finite undiscounted episodic objective, write $J(\theta)=\mathbb E_\theta[\sum_t r_{t+1}]$. A score-function estimator uses the derivative of the sampled action’s log probability. In the one-step Gaussian case with fixed sigma,

$$
\frac{\partial\log\pi_\mu(a)}{\partial\mu}=\frac{a-\mu}{\sigma^2}.
$$

The sampled reward need not be differentiable through the environment for this estimator. That differs from directly differentiating a known reward formula through an analytical dynamics model. In our lab the learner uses sampled rewards and policy scores; it is not handed the reward’s direct derivative with respect to the mean.

For M independent samples under the current mean, an ascent update is

$$
\hat g=\frac{1}{M}\sum_i(r_i-b)\frac{a_i-\mu}{\sigma^2},\qquad
\mu\leftarrow\mu+\eta\hat g.
$$

The plus sign reflects maximizing return. Baseline b must be independent of the current action conditional on the policy input/history for the usual expectation argument. Its contribution then has zero expected score gradient while potentially changing estimator variance. The reference uses the previous batch’s mean reward; it does not secretly subtract a current sample from itself.

### Distinguish mean execution from stochastic performance

The authored reward is $r=-(a-a^\star)^2$ for target displacement $a^\star=0.6$. The expected stochastic return is

$$
\mathbb E[r]=-\big((\mu-a^\star)^2+\sigma^2\big).
$$

Even when the mean equals the target, random actions retain expected squared error $\sigma^2$. Executing the mean deterministically is a different policy from sampling the distribution. Report which policy is evaluated and keep its action transformation with the candidate.

### From this example to actor–critic methods

An actor parameterizes actions. A critic estimates values that can support a baseline or advantage estimate. Longer episodes require temporal credit assignment, and neural policies introduce function approximation and optimization issues. This week establishes the basic mechanism; PPO, SAC, learned critics, replay and target networks need deeper treatment in Advanced.

Inspect the actual eight-seed CPU curves and declare the number of samples per update. A smooth curve can hide stochastic variation and extra interaction. The reference uses 64 sampled one-step interactions per update; 100 updates consume 6,400 such interactions per training seed.

## Work it through

For one supplied sample a = 0.8, mean 0.5 and sigma 0.2, the score is (0.8 − 0.5)/0.04 = 7.5. With reward −0.04 and baseline −0.10, the advantage-like difference is +0.06. Their product is 0.45, so ascent rate 0.1 gives new mean 0.545. This one noisy sample does not prove an expected improvement.

At the target mean 0.6 with sigma 0.25, the mean-action squared error is zero but expected stochastic return is −0.0625. Report both quantities correctly.

![Actual Gaussian policy-gradient runs reduce mean-action error across eight seeds; the fixed sampling variance remains part of expected stochastic return.](../../assets/intermediate/diagrams/12-example.png)

*Worked-example figure: Actual Gaussian policy-gradient runs reduce mean-action error across eight seeds; the fixed sampling variance remains part of expected stochastic return.*

## Read the code

These Python examples are self-contained. Trace the supplied inputs before comparing the expected output; the separate CPU lab provides the complete reference exercise.

### Trace one Gaussian score update

```python
action, mu, sigma = 0.8, 0.5, 0.2
reward, baseline, rate = -0.04, -0.10, 0.1
score = (action-mu)/(sigma*sigma)
gradient = (reward-baseline)*score
new_mu = mu + rate*gradient
print(f"score: {score:.2f}")
print(f"updated mean: {new_mu:.3f}")
```

**Expected output**

```text
score: 7.50
updated mean: 0.545
```

**Trace one input.** The sampled action lies above the mean and has reward above the supplied baseline, so this sample pushes the mean upward. Other samples can push it differently.

### Compare mean and sampled-policy error

```python
target, sigma = 0.6, 0.25
for mu in [0.0, 0.6]:
    mean_error = (mu-target)**2
    expected_return = -(mean_error + sigma*sigma)
    print(f"mu={mu:.1f}: mean error={mean_error:.4f}, expected return={expected_return:.4f}")
```

**Expected output**

```text
mu=0.0: mean error=0.3600, expected return=-0.4225
mu=0.6: mean error=0.0000, expected return=-0.0625
```

**Trace one input.** At mu = 0.6 the deterministic mean reaches the authored target, but sampling still adds the Gaussian variance to expected squared error.

## Your task

Run the reference from the repository root using Python and its standard library. No robot, GPU or external package is required:

```sh
python3 -B labs/semester.py --week 12 --seed 0 --output runs/semester/week-12.json
```

Before running, write a prediction. Then inspect the JSON result, change one declared condition and retain both outputs. A Gaussian gradient calculation, sample-budget accounting, eight-seed curves and a declared deterministic-versus-stochastic evaluation policy.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=reach). Specify how a bounded robot command would differ from the Gaussian teaching action; inspect the browser’s waypoint contract without calling it a trained policy.

The browser provides a separate deterministic kinematic analogy with structured state, swept hand/carried-block checks and seeded starts. It does not execute the Python learner, perform camera perception or simulate full robot dynamics. Keep its outcomes separate from the CPU learning records.

## Check your understanding

1. Why is there a plus sign in the policy update rather than the imitation update’s minus?

2. Can a baseline depend on the current sampled action without changing the estimator?

3. Why must mean-action error be separated from stochastic return?

4. Does this one-step lab implement SAC or a neural robot actor–critic?

### Compare your reasoning

1. This update maximizes expected reward; the imitation example minimizes a loss. Both signs depend on the stated objective.

2. Not in general. The usual zero-expected-score argument relies on appropriate action independence; use a valid baseline construction.

3. The sampled distribution has variance even when its mean is correct, so they evaluate different execution policies.

4. No. It implements a fixed-variance Gaussian score-function update in an abstract one-step task.

## What to submit

A Gaussian gradient calculation, sample-budget accounting, eight-seed curves and a declared deterministic-versus-stochastic evaluation policy. Include the predicted result, executed output, exact source/candidate identity, assumptions and at least one failure or untested condition.

## Optional deeper reading

[Spinning Up’s policy-gradient derivation](https://spinningup.openai.com/en/latest/spinningup/rl_intro3.html) is optional deeper reading.
