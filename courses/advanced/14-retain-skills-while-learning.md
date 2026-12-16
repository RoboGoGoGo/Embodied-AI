# 14. Retain Skills While Learning New Ones

Measure interference and retention, then compare replay with declared memory and optimization costs.

**Course:** Embodied AI Advanced. **Week:** 14 of 16. **Level:** Advanced. **Format:** Derivation, numerical checks, CPU lab and research discussion.

## What you will learn

- Derive the first-order connection between gradient interference and source loss.
- Compute retention and backward-transfer metrics without hiding target performance.
- Train target-only and replay candidates and disclose their resource difference.

## The idea

![Replay and target-only updates can use different example budgets; the retention comparison discloses that difference.](../../assets/advanced/diagrams/14-mechanism.png)

*Mechanism diagram: Replay and target-only updates can use different example budgets; the retention comparison discloses that difference.*

### Learning a second skill can damage the first

After adapting to a new gripper, a robot succeeds on its target objects but fails tasks it previously handled. A single average score can conceal this forgetting. Continual learning treats task order, retained information and future availability as part of the problem. Replay buffers, separate adapters and parameter regularizers retain different kinds of knowledge at different storage and computation costs.

Let Lsource and Ltarget be losses at the current parameters. One target gradient step changes parameters by minus eta times the target gradient. A first-order Taylor expansion gives

$$
\Delta L_{\mathrm{source}}\approx-\eta\nabla L_{\mathrm{source}}^\top\nabla L_{\mathrm{target}}.
$$

A negative gradient inner product predicts increasing source loss for a sufficiently small step. This is a local diagnostic, not a theorem about the whole training trajectory. Large steps, curvature and changing data can overturn the first-order prediction. Measuring only gradient cosine without measuring executed performance is incomplete.

### Retain information explicitly

Replay adds source examples to a target objective. A parameter regularizer instead discourages changes to weights considered important for earlier tasks. Separate modules can preserve old candidates but need a selection mechanism at deployment. Every approach has a memory policy: which examples, statistics, parameters or metadata are retained, and how those artifacts are used later.

$$
\mathcal L_{\mathrm{replay}}=\mathbb E_{D_t}\ell_\theta+\alpha\mathbb E_{M}\ell_\theta,\qquad
\mathcal L_{\mathrm{regularized}}=\mathcal L_t+\lambda\sum_i\Omega_i(\theta_i-\theta_i^{\mathrm{old}})^2.
$$

Alpha and lambda change the stability/plasticity tradeoff. An importance estimate Omega is not automatically a calibrated measure of physical skill importance. Replay quality depends on coverage; retaining only successful nominal examples can omit recovery behavior. Compare buffer identities, selection policy and example budgets as well as byte size.

### Measure a task-by-time matrix

Let Rij be the independently evaluated return on task j after training stage i. A retention matrix makes earlier-task behavior visible after each update stage. Backward transfer compares later performance on previous tasks with performance when they were learned. Forgetting can compare a task’s best previous performance with its final performance:

$$
F_j=\max_{i<T}R_{ij}-R_{Tj}.
$$

State exactly which indices and tasks are included. A negative value can indicate improvement relative to earlier stages; clipping it to zero changes the metric. Avoid averaging across tasks with incompatible reward scales without a declared normalization. Success rates, constraint violations and acquisition cost can be reported alongside return.

### Inspect the implemented retention comparison

The CPU lab reuses the context-conditioned source/target regression task from Week 13. The source model is copied into target-only and source-replay candidates. It measures final source and target mean-squared error and retains both candidates. Keeping context observable avoids creating a mathematically contradictory single-input target assignment.

The replay branch uses more examples per optimizer step. The result intentionally labels this resource mismatch rather than claiming a controlled compute win. Your extension subsamples a fixed-size mixed batch or equalizes total processed examples, then compares independent training seeds. Do not silently overwrite the original record when adding that better control.

### Work it through

For source gradient (1, 0) and target gradient (−0.5, 1), the dot product is −0.5. At eta 0.1, the first-order source loss change is +0.05. This predicts interference locally. If source returns over stages are 0.8, 0.9 and 0.6, forgetting relative to the best earlier score is 0.3, while change relative to first acquisition is −0.2. Both are valid if named correctly.

A real robot retention study must preserve earlier task conditions rather than replacing them with easier variants after adaptation. Freeze the evaluator and report source failures even when target results look promising. Compare retained-data, retained-model and no-retention controls to distinguish useful memory from additional compute or hindsight task selection.

Continual learning is relevant to general robot intelligence, but retaining two synthetic mappings does not establish lifelong autonomy. Treat the small lab as an inspectable interference mechanism and design later studies around diverse tasks, sensing changes and meaningful physical constraints.

![The retained source and target errors compare target-only adaptation with source replay; equal steps do not imply equal processed data.](../../assets/advanced/diagrams/14-example.png)

*Reference figure: Read its axes and scope label. The underlying executed values and source hash are retained in the repository’s figure data.*

## Choose which examples to replay

Two tasks start with reaching for a bowl. One ends at the stove and the other at a drawer. A frame from the shared approach can resemble a new observation without teaching the learner which turn to take. Where would you spend a limited replay budget?

The method in [Memory Anchors, Figure 5 and Table 2](https://arxiv.org/pdf/2608.26545v1) uses the previous policy to identify new examples where similar observations call for different actions. It retrieves nearby earlier examples for rehearsal. On LIBERO-Goal, the authors report the following mean negative backward transfer, a measure of how earlier performance drops as later tasks are learned.

| Replay selection | Mean forgetting, lower is better |
| --- | ---: |
| Random | 0.18 |
| Nearby examples without the disagreement test | 0.13 |
| Nearby examples with the disagreement test | 0.11 |

**Which comparison tests the disagreement rule?** The full method improves on random selection by 0.07. Removing only the disagreement test changes the mean by 0.02. The latter contrast is the relevant one for that rule. The table alone cannot establish that every task order benefits.

**Try a counterexample.** A task scores 0.9 immediately after training, then 0.5 and 0.9 at the next two checkpoints. The final forgetting measure above is zero. The mean drop relative to acquisition across those later checks is (0.4 + 0)/2 = 0.2. If the robot has to serve users between updates, which number would you want to see?

## Reference observation

The retained source and target errors show the consequences of two adaptation paths. Read both outcomes and the example budget together. A replay benefit under unequal examples motivates the equal-example control; it does not replace that control.

## Read the code

These self-contained Python examples need only the standard library. Their expected output is executed and checked during local validation. The separate complete lab uses CPU PyTorch.

### Numerical check 1

```python
source_grad, target_grad = [1.0,0.0],[-0.5,1.0]
dot = sum(a*b for a,b in zip(source_grad,target_grad))
eta = 0.1
print(f"gradient dot product={dot:.6f}")
print(f"first-order source loss change={-eta*dot:+.6f}")
```

**Expected output**

```text
gradient dot product=-0.500000
first-order source loss change=+0.050000
```

**Trace one input.** The sign predicts local loss interference for a sufficiently small update, not the entire later learning curve.

### Numerical check 2

```python
earlier, final = [0.8,0.9], 0.6
forgetting = max(earlier)-final
change = final-earlier[0]
print(f"forgetting from prior best={forgetting:.3f}")
print(f"change from acquisition={change:+.3f}")
```

**Expected output**

```text
forgetting from prior best=0.300
change from acquisition=-0.200
```

**Trace one input.** The reference point determines the meaning; retain the full matrix so a reader can recompute both metrics.

## Your task

Run the target-only/replay comparison and plot source error against target error. Add an equal-example replay control and at least three training seeds. Log memory bytes, example identities, processed examples and updates. Measure a two-task retention matrix before adaptation, during adaptation and after it. Parameter regularization and a separate-adapter route are optional extensions with their own memory accounting.

From the repository root, after the [isolated Advanced lab setup](README.md#cpu-lab-setup):

```sh
python -B labs/graduate.py --week 14 --seed 0 --output runs/graduate/week-14-seed-0.json
```

The command refuses an existing output or checkpoint path. Choose a new name for another attempt. JSON retains conditions and numerical results; the adjacent PyTorch file retains candidate weights and available optimizer states for inspection. It is not a complete training-resume implementation. The lab uses authored synthetic states/data and disclosed reward or target supervision, rather than a native robot simulator.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=transfer). Use a hand-written program to illustrate the lesson’s information, action or evaluation question. Freeze the program before comparing the three declared starts, then export code and traces. Explain which assumptions differ from the Python experiment.

The browser is a deterministic kinematic teaching analogy. It does not run PyTorch, train the neural candidates, perform image perception or reproduce native robot physics. Keep browser results in a separate evidence table.

## Check your understanding

1. Derive the source-loss Taylor approximation and name the omitted terms.

2. Why can replay retain nominal behavior while failing recovery?

3. What must remain fixed when evaluating source retention?

### Compare your reasoning

1. Substitute the target gradient step into the first-order expansion; omitted curvature and higher-order terms matter for large updates.

2. A buffer without perturbed or failed states may not cover recovery decisions, even if nominal examples are well fit.

3. The source task definition, observations, evaluator, success predicate, candidate selection rule and relevant physical conditions.

## What to submit

A derivation with assumptions, the two numerical checks, the exact executed lab report/candidate, a controlled comparison and a failure analysis. Distinguish the provided baseline from your implemented extension and a proposed native study. Include training/data/evaluation budgets, independent-seed results where appropriate and a claim limited to the tested conditions. Keep unsuccessful attempts.

## Primary reading

[Synaptic Intelligence](https://arxiv.org/abs/1703.04200v3) is a primary regularization reference. Compare its retained information with an explicit replay buffer rather than assuming both consume the same memory.

For the reading critique, name its original contribution, reconstruct one method term, identify supervision and target exposure, and propose a mechanism-specific ablation. Foundational method papers support the derivations; the separate Paper Reading seminar supplies the recent November–December 2026 robotics discussion.
