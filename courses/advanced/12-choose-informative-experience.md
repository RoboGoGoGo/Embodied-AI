# 12. Choose Informative Robot Experience

Compute information gain for a robot probe and separate identification from unsupervised skill discovery.

**Course:** Embodied AI Advanced. **Week:** 12 of 16. **Level:** Advanced. **Format:** Derivation, numerical checks, CPU lab and research discussion.

## What you will learn

- Derive a linear-Gaussian parameter posterior and information gain.
- Trade informative action amplitude against a declared physical cost.
- Design exploration comparisons with equal interaction and supervision budgets.

## The idea

![A larger probe increases Gaussian-model information but also consumes a separately declared physical or interaction cost.](../../assets/advanced/diagrams/12-mechanism.png)

*Mechanism diagram: A larger probe increases Gaussian-model information but also consumes a separately declared physical or interaction cost.*

### Sometimes the best action asks a question

A robot receives a new gripper. Before attempting a delicate grasp, it can test how far the fingers move for a small command. This probe may not complete the task, but it changes knowledge about the actuator. Active identification chooses actions partly for information. The difficulty is that informative actions can consume time, wear or risk, and the model can be wrong about what is informative.

Suppose an unknown scalar gain g maps a command a to observed displacement y = ga + noise. With prior Normal mean m and variance P, independent Gaussian measurement noise variance R gives

$$
P_{\mathrm{new}}^{-1}=P^{-1}+a^2/R,\qquad
m_{\mathrm{new}}=P_{\mathrm{new}}(P^{-1}m+ay/R).
$$

Derive this by expanding the exponent of prior times likelihood and collecting the quadratic and linear terms in g. A larger absolute command increases precision in this linear model. It may also leave the linear regime or violate a physical limit, invalidating the assumed observation relation.

### Derive expected information gain

The entropy of a scalar Gaussian is one half log(2 pi e P). Under this conjugate model, the posterior variance depends on the chosen action, not the realized measurement. Expected information gain is therefore

$$
\operatorname{IG}(a)=\tfrac12\log(P/P_{\mathrm{new}})=\tfrac12\log(1+Pa^2/R).
$$

Its units are nats when the natural logarithm is used. A simple decision objective subtracts an action cost, IG(a) − c a², under an admissible action set. This cost is a modeling choice, not an automatic safety guarantee. With biased sensing or unmodeled backlash, a shrinking posterior can become confidently wrong.

Active sensing chooses viewpoints or measurements; exploration changes the visited state/action distribution; unsupervised skill discovery often maximizes an intrinsic or diversity objective without a target-task reward. These are related but different mechanisms. A method can have no target-task demonstrations while still receiving simulator state, hand-designed resets, contact labels or a shaped reward. Name each supervision source.

### Inspect the reference probe sequence

The CPU lab uses a fixed true gain 0.6 and measurement noise standard deviation 0.1. It updates an exact scalar posterior after two small probes and four larger probes. The probe sequence is authored, so this baseline demonstrates information accumulation, not autonomous probe optimization. Choosing probes from an information-cost objective is your extension.

Compare fixed small probes, fixed large probes and an adaptive policy under the same total interaction and declared cost budget. Repeatedly choosing the largest allowed probe can maximize information under the conjugate model but be inappropriate on a real actuator. Include a condition in which the linear model fails and test posterior predictive calibration rather than merely final posterior variance.

### Work it through

With prior variance 1 and noise variance 0.01, an action 0.1 gives posterior variance 0.5 and information gain about 0.346574 nats. Action 1 gives posterior variance about 0.009901 and information gain 2.307560 nats. The hundredfold precision contribution comes from the square of action amplitude. A tenfold larger command is not a free improvement: its physical cost must be specified.

Information about one gain does not establish a reusable grasp skill. To study skill acquisition, define a policy class, feedback and a downstream held-out task. Evaluate whether the learned information or skill lowers later acquisition cost compared with a fixed procedure. Retained experience, model updates and selection overhead all belong in the budget.

For a native robot extension, use supported simulation limits first and record actual displacement, command timing and contact. Physical deployment needs platform-specific handling and evidence. The CPU posterior exercise does not certify a probe as safe, identify a multi-joint body or demonstrate unsupervised manipulation. Its contribution is an inspectable link between action choice and uncertainty reduction.

![Posterior action-gain variance shrinks under an authored sequence of two small probes and four larger linear-Gaussian probes.](../../assets/advanced/diagrams/12-example.png)

*Reference figure: Read its axes and scope label. The underlying executed values and source hash are retained in the repository’s figure data.*

## Selection changes the experience distribution

A teacher that accepts only successful episodes can unintentionally remove the conditions where a learner most needs practice. Let $q(x)$ be the requested scene distribution and $v(x)$ the teacher's probability of producing an accepted episode. The accepted distribution is

$$
q_{\mathrm{accepted}}(x)=\frac{q(x)v(x)}{\int q(x')v(x')\,dx'}.
$$

An intrinsic objective, teacher competence and acceptance rule therefore play different roles. An informative scene may have high epistemic uncertainty but very low teacher yield. High accepted-episode throughput can also come from repeatedly selecting easy scenes.

**Proposed ablation.** Hold the teacher and student fixed. Compare uniform scene requests, uncertainty-driven requests, and a curriculum constrained to preserve coverage of difficult strata. Report all requested episodes, accepted yield within each stratum, student learning curves and independent final outcomes. Equal accepted data counts should be accompanied by total collection cost; equal requested attempts answer a different resource question.

A new camera or force channel is another intervention. Keep it fixed when comparing collection strategies. [FINEST](https://arxiv.org/abs/2612.04960v1) and [Sketch](https://arxiv.org/abs/2612.01057v1) offer recent optional contexts for distinguishing how experience is generated from what an eventual student can observe. Their results are not reproduced by the scalar probing lab below.

## A better view has a cost

Information-seeking actions also arise when navigating toward an image-defined goal. [C-WARP](https://arxiv.org/abs/2612.13812v1), first submitted on 8 December 2026, connects confidence in a goal-position estimate to the choice between pursuing that estimate and collecting better visual evidence. Its learned confidence and navigation system are different from the scalar Gaussian identification model in this lesson. The connection is the decision to spend an action on information that can change a later action.

Consider an authored belief over two candidate goal locations, each with prior probability 0.5. Its entropy is $\log 2=0.693147$ nats. For a simple symmetric observation channel, a correct indication with probability $p$ leaves expected posterior entropy $-p\log p-(1-p)\log(1-p)$. Assume the probabilities in this example are known and calibrated. Subtract a declared cost in the same utility units:

| Candidate | Observation accuracy | Expected entropy | Information gain | Cost penalty | Gain minus cost |
| --- | --- | --- | --- | --- | --- |
| Remain still | 0.50 | 0.693147 | 0.000000 | 0.00 | 0.000000 |
| Small advance | 0.70 | 0.610864 | 0.082283 | 0.02 | 0.062283 |
| Change viewpoint | 0.90 | 0.325083 | 0.368064 | 0.08 | 0.288064 |
| Larger detour | 0.95 | 0.198515 | 0.494632 | 0.30 | 0.194632 |

The viewpoint change has the highest stated utility even though the larger detour provides more information. If all cost penalties are multiplied by five, every moving candidate has negative utility and remaining still wins this one-step calculation. That result exposes a limitation of the objective: it can prefer inaction without completing a task. A full decision problem must account for task progress, deadlines and later decisions. Hard motion constraints also remain constraints; a positive score does not make an inadmissible action executable.

**Work the counterfactual.** Why not use the estimated accuracy as a guaranteed success rate? It describes an observation model, not task completion, and calibration may fail after a camera or scene change. Check whether probability bins match held-out outcomes, then evaluate the resulting action policy separately. Compare methods with the same observation opportunities and count the time and motion used to acquire them. The numbers above are a teaching calculation, not a reproduction of C-WARP's evaluation.

## Reference observation

The first two authored low-amplitude probes reduce posterior variance less than the later large probes. This follows the linear-Gaussian precision contribution a²/R. The experiment does not autonomously select probes and does not include a physical cost or nonlinear actuator model.

## Read the code

These self-contained Python examples need only the standard library. Their expected output is executed and checked during local validation. The separate complete lab uses CPU PyTorch.

### Numerical check 1

```python
import math
prior, noise = 1.0, 0.01
for action in [0.1,1.0]:
    posterior = 1/(1/prior+action*action/noise)
    gain = 0.5*math.log(prior/posterior)
    print(f"action={action:.1f}; variance={posterior:.6f}; IG={gain:.6f} nats")
```

**Expected output**

```text
action=0.1; variance=0.500000; IG=0.346574 nats
action=1.0; variance=0.009901; IG=2.307560 nats
```

**Trace one input.** Information gain uses natural-log entropy and assumes the same independent Gaussian observation model at both amplitudes.

### Numerical check 2

```python
prior_mean, prior_var, action, y, noise = 0.0, 1.0, 0.5, 0.3, 0.01
post_var = 1/(1/prior_var+action**2/noise)
post_mean = post_var*(prior_mean/prior_var+action*y/noise)
print(f"posterior mean={post_mean:.6f}")
print(f"posterior variance={post_var:.6f}")
```

**Expected output**

```text
posterior mean=0.576923
posterior variance=0.038462
```

**Trace one input.** The finite prior precision shrinks the posterior mean slightly below the single-measurement gain estimate y/action.

## Your task

Run the authored probe sequence and retain posterior means and variances. Implement candidate-action selection using information gain minus a declared quadratic cost. Compare fixed and adaptive probing on repeated independently generated noise sequences under matched costs. Add a nonlinear actuator condition to test misspecification. State explicitly that the supplied baseline chooses no probes autonomously and learns no manipulation skill.

From the repository root, after the [isolated Advanced lab setup](README.md#cpu-lab-setup):

```sh
python -B labs/graduate.py --week 12 --seed 0 --output runs/graduate/week-12-seed-0.json
```

The command refuses an existing output or checkpoint path. Choose a new name for another attempt. JSON retains conditions and numerical results; the adjacent PyTorch file retains candidate weights and available optimizer states for inspection. It is not a complete training-resume implementation. The lab uses authored synthetic states/data and disclosed reward or target supervision, rather than a native robot simulator.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=variation). Use a hand-written program to illustrate the lesson’s information, action or evaluation question. Freeze the program before comparing the three declared starts, then export code and traces. Explain which assumptions differ from the Python experiment.

The browser is a deterministic kinematic teaching analogy. It does not run PyTorch, train the neural candidates, perform image perception or reproduce native robot physics. Keep browser results in a separate evidence table.

## Check your understanding

1. Derive posterior precision by completing the square.

2. Under which assumptions is expected information gain independent of the realized measurement?

3. Design a downstream test that separates identification quality from skill acquisition.

### Compare your reasoning

1. The coefficient of g² combines prior precision and a²/R; the linear coefficient combines m/P and ay/R.

2. Linear observation, Gaussian independent noise with known variance, and a Gaussian prior give a deterministic posterior covariance for a fixed action.

3. Freeze the estimated model, test prediction/calibration, then compare later policy acquisition against a matched fixed-model procedure on held-out tasks.

## What to submit

A derivation with assumptions, the two numerical checks, the exact executed lab report/candidate, a controlled comparison and a failure analysis. Distinguish the provided baseline from your implemented extension and a proposed native study. Include training/data/evaluation budgets, independent-seed results where appropriate and a claim limited to the tested conditions. Keep unsuccessful attempts.

## Primary reading

[VIME](https://arxiv.org/abs/1605.09674) studies information-seeking exploration; [DIAYN](https://arxiv.org/abs/1802.06070) studies unsupervised skill discovery. Identify which objective and supervision each uses before applying the term “unsupervised” to a robot experiment.

For the reading critique, name its original contribution, reconstruct one method term, identify supervision and target exposure, and propose a mechanism-specific ablation. Foundational method papers support the derivations; the separate Paper Reading seminar supplies the recent November–December 2026 robotics discussion.
