# 9. Generate Coordinated Action Sequences

Derive denoising and flow objectives, train a conditional chunk generator and budget replanning latency.

**Course:** Embodied AI Advanced. **Week:** 9 of 16. **Level:** Advanced. **Format:** Derivation, numerical checks, CPU lab and research discussion.

## What you will learn

- Compare denoising diffusion and conditional flow objectives.
- Implement a neural velocity field and an explicit sampling integrator.
- Separate chunk-generation error, control latency and task success.

## The idea

![The conditional-flow lab trains a velocity field and samples with an explicit numerical solver; it is not a diffusion reproduction.](../../assets/advanced/diagrams/09-mechanism.png)

*Mechanism diagram: The conditional-flow lab trains a velocity field and samples with an explicit numerical solver; it is not a diffusion reproduction.*

### Coordinate decisions across time

A dual-arm robot must hold a box while moving its lid. Independent per-step predictions can average incompatible futures or switch strategies halfway through. An action chunk represents several future commands jointly. It can improve temporal coordination, but executing a long chunk open-loop also delays feedback. The chunk length, executed prefix and controller period jointly determine how long new information can be ignored.

A squared-error action regressor estimates a conditional mean under its data distribution. If two valid approaches move around opposite sides of an obstacle, their mean can pass through the obstacle. A conditional generative model can represent multiple possibilities, but only if its training data, capacity and sampling procedure actually support them. A generated chunk is still a proposal subject to physical execution constraints.

### Derive two training paths

A common denoising objective corrupts a clean action sequence with known Gaussian noise and predicts that noise:

$$
a_t=\sqrt{\bar\alpha_t}a_0+\sqrt{1-\bar\alpha_t}\epsilon,\qquad \mathcal L_{\mathrm{noise}}=\mathbb E\|\epsilon_\theta(a_t,t,c)-\epsilon\|^2.
$$

Here c is conditioning information and t indexes the noise schedule, not necessarily robot time. Recovering a sample requires a compatible reverse procedure. Mixing a noise-prediction objective with an arbitrary reverse formula is not a diffusion implementation. The lesson derives this denoising relation; the executable reference instead trains a clearly separate straight-line conditional flow.

For noise z and a clean action chunk a, define xt = (1 − t)z + ta with t uniformly sampled between zero and one. Its conditional path velocity is a − z. Fit

$$
\mathcal L_{\mathrm{flow}}=\mathbb E_{z,a,t,c}\|v_\theta(x_t,t,c)-(a-z)\|^2,\qquad \frac{dx}{dt}=v_\theta(x,t,c).
$$

At inference, integrate from sampled noise at t = 0 toward t = 1. A finite-step Euler solver introduces discretization error. Training loss and sampling error are related but not identical; measure samples against a held-out distribution rather than concluding from training loss alone.

### Inspect the implemented generator

The reference trains a two-hidden-layer neural velocity field on authored four-number action chunks conditioned on a scalar target. It samples fresh noise and time on each of 400 updates, then uses 40 Euler steps for sampling at two new target values. The clean synthetic chunks have a simple unimodal structure. This tests conditional generation and numerical integration, not multimodal manipulation, visual diffusion policies or dual-arm coordination.

Retain the sampled noise seed, conditioning, solver steps and output chunk. Compare a direct supervised regressor with the flow model on identical data. Then design a genuinely multimodal target distribution and evaluate mode coverage and invalid averages. That extension must define mode labels or a physical validity predicate rather than relying on an attractive scatterplot.

### Work it through

For scalar noise −1, clean target 0.5 and interpolation time 0.25, the interpolated value is −0.625 and target velocity is 1.5. If a learned field exactly predicts that constant velocity, four Euler steps of size 0.25 take −1 to 0.5. Real learned fields vary with position and time, so solver resolution matters.

For a robot issuing commands at 20 Hz, executing four actions means 0.2 seconds before replanning. If inference takes 0.15 seconds synchronously, effective timing needs an explicit design: pause execution, predict a delayed state, or pipeline chunks with a documented handoff. Report observed end-to-end latency and stale-observation age, not just neural forward-pass time.

A dual-arm native extension also needs joint/action order, synchronization, collision geometry, contact semantics and per-arm force/velocity limits. A four-number CPU chunk does not satisfy those contracts. The purpose of the teaching model is to make the generative objective inspectable before evaluating a real coordinated behavior.

![Conditional flow training loss decreases on authored four-action chunks; separate samples use forty explicit Euler steps.](../../assets/advanced/diagrams/09-example.png)

*Reference figure: Read its axes and scope label. The underlying executed values and source hash are retained in the repository’s figure data.*

## Reference observation

The executed conditional-flow sampler has chunk MSE 0.02847 at the two declared target values using 40 Euler steps. Training loss alone is not this sampling metric. The authored chunks are unimodal and contain no obstacle or robot contact model.

## Read the code

These self-contained Python examples need only the standard library. Their expected output is executed and checked during local validation. The separate complete lab uses CPU PyTorch.

### Numerical check 1

```python
z, target, t = -1.0, 0.5, 0.25
x = (1-t)*z+t*target
velocity = target-z
print(f"interpolated={x:.6f}; velocity={velocity:.6f}")
for _ in range(4): z += velocity/4
print(f"four-step endpoint={z:.6f}")
```

**Expected output**

```text
interpolated=-0.625000; velocity=1.500000
four-step endpoint=0.500000
```

**Trace one input.** This field is exactly constant, so Euler integration is exact here; a learned nonlinear field needs an integration-error study.

### Numerical check 2

```python
hz, executed, inference = 20.0, 4, 0.15
open_loop = executed/hz
print(f"executed prefix={open_loop:.3f} s")
print(f"synchronous cycle={open_loop+inference:.3f} s")
```

**Expected output**

```text
executed prefix=0.200 s
synchronous cycle=0.350 s
```

**Trace one input.** The second duration assumes inference and execution do not overlap. An asynchronous implementation needs a different measured timing model.

## Your task

Train the conditional flow reference, record its loss and sample-chunk error, then repeat sampling with 10, 20 and 40 solver steps while holding initial noise fixed. Add a direct regression baseline and a two-mode extension. Report generation cost, validity and mode coverage separately. A native diffusion policy is optional and must use its own dataset/runtime and evaluation rather than relabel this small flow model.

From the repository root, after the [isolated Advanced lab setup](README.md#cpu-lab-setup):

```sh
python -B labs/graduate.py --week 9 --seed 0 --output runs/graduate/week-09-seed-0.json
```

The command refuses an existing output or checkpoint path. Choose a new name for another attempt. JSON retains conditions and numerical results; the adjacent PyTorch file retains candidate weights and available optimizer states for inspection. It is not a complete training-resume implementation. The lab uses authored synthetic states/data and disclosed reward or target supervision, rather than a native robot simulator.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=transfer). Use a hand-written program to illustrate the lesson’s information, action or evaluation question. Freeze the program before comparing the three declared starts, then export code and traces. Explain which assumptions differ from the Python experiment.

The browser is a deterministic kinematic teaching analogy. It does not run PyTorch, train the neural candidates, perform image perception or reproduce native robot physics. Keep browser results in a separate evidence table.

## Check your understanding

1. Derive the straight-line conditional velocity from the interpolation equation.

2. Why can a lower noise-prediction loss fail to improve executed robot success?

3. What must be logged to compare synchronous and pipelined action chunks?

### Compare your reasoning

1. Differentiate (1−t)z+ta with respect to t, holding z and a fixed, to obtain a−z.

2. The surrogate may not reflect mode validity, solver error, latency, distribution shift or controller compatibility.

3. Capture timestamps, inference start/end, command times, overlap/handoff policy, executed prefix and observed state age.

## What to submit

A derivation with assumptions, the two numerical checks, the exact executed lab report/candidate, a controlled comparison and a failure analysis. Distinguish the provided baseline from your implemented extension and a proposed native study. Include training/data/evaluation budgets, independent-seed results where appropriate and a claim limited to the tested conditions. Keep unsuccessful attempts.

## Primary reading

[Diffusion Policy](https://arxiv.org/abs/2303.04137v5) motivates robot action generation; [Flow Matching](https://arxiv.org/abs/2210.02747v2) supplies the velocity objective. The CPU lab is a conditional-flow mechanism exercise, not either paper’s benchmark reproduction.

For the reading critique, name its original contribution, reconstruct one method term, identify supervision and target exposure, and propose a mechanism-specific ablation. Foundational method papers support the derivations; the separate Paper Reading seminar supplies the recent November–December 2026 robotics discussion.
