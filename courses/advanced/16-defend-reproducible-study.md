# 16. Defend a Reproducible Robot-Learning Study

Execute a multi-seed neural baseline, audit exact candidates and defend a controlled research protocol.

**Course:** Embodied AI Advanced. **Week:** 16 of 16. **Level:** Advanced. **Format:** Derivation, numerical checks, CPU lab and research discussion.

## What you will learn

- Distinguish training-seed variation, evaluation uncertainty and task-distribution generalization.
- Retain source, checkpoint and evaluation identities for independent reproduction.
- Design and defend a mechanism-specific native robot extension.

## The idea

![Independent training seeds, evaluation resets and distinct target tasks are separate units of experimental evidence.](../../assets/advanced/diagrams/16-mechanism.png)

*Mechanism diagram: Independent training seeds, evaluation resets and distinct target tasks are separate units of experimental evidence.*

### Turn a promising run into an assessable study

One attractive rollout is a candidate demonstration. A research study needs a falsifiable question, controlled intervention, independent evaluation and enough retained detail for another person to challenge its conclusion. The capstone combines the semester’s learning mechanisms with explicit information and resource accounting. A small well-controlled negative result is a valid outcome; a polished video without a traceable candidate is incomplete.

Choose one mechanism: memory under occlusion, constrained control, PPO/SAC learning, offline support, chunk generation, model-based action selection, adaptation, retention or procedure selection. State what evidence would falsify the proposed explanation. Define the observation/action contract and success/constraint predicates before selecting hyperparameters.

### Separate three sources of variation

Independent training seeds vary acquisition randomness. Multiple evaluation episodes for one fixed candidate estimate that candidate’s performance under a reset distribution. Multiple tasks or bodies test a wider target distribution. These are different sampling units. Thousands of rollouts from one policy do not create thousands of independent training runs.

For training-seed scores xi, report every xi, their mean and a declared dispersion measure. A standard deviation describes between-run variation; a standard error estimates uncertainty in the mean under independence assumptions:

$$
\bar x=\frac1n\sum_i x_i,\qquad s^2=\frac1{n-1}\sum_i(x_i-\bar x)^2,\qquad \operatorname{SE}(\bar x)=s/\sqrt n.
$$

Three seeds are an inexpensive reproducibility pilot, not a strong universal significance guarantee. Confidence intervals need a justified sampling model. For hierarchical tasks and seeds, resample or model at the relevant levels rather than treating correlated episodes as independent. Report failed training runs and selection rules before aggregation.

### Execute the provided capstone baseline

The reference runs PPO from three independent training seeds, with 20 updates per seed. Each candidate is evaluated on 128 fresh resets using a separate evaluation generator. Initial/trained return, final error and success fraction are retained with candidate tensor hashes. The candidates are stored in a checkpoint alongside the report.

The plant is the same one-dimensional finite-horizon integrator used earlier. Fresh resets test same-dynamics performance, not a new robot or unseen physics. The default success predicate is final absolute position error below 0.05 normalized units; dense reward also penalizes intermediate squared error and action magnitude. A policy can improve return without passing this final-error predicate, so report both.

### Identity and reproducibility have practical boundaries

The JSON records source hash, Python/PyTorch versions, seed, candidate tensor identity and checkpoint file hash. Tensor identity is computed from named parameter bytes; serialized checkpoint files can have different bytes while containing equivalent tensors. Compare the intended identity rather than assuming file-byte equality is a universal numerical reproducibility test.

The checkpoint contains models and available optimizer states for inspection. It is not a complete resumable run: replay contents, all random-generator states and every training-loop position are not restored by this teaching CLI. Loading parameters for evaluation is supported through the documented reconstruction example; exact continuation is an assessed engineering extension. Never label an inspection artifact as a fully resumable experiment.

### Work it through

For three training-seed scores 0.4, 0.6 and 0.8, mean is 0.6 and sample standard deviation is 0.2; standard error is about 0.115470. These numbers describe the assumed independent seed sample. If all three are evaluations of one trained checkpoint, they answer a different question. Likewise, selecting the best seed and reporting its mean episode score is not the same as reporting the mean across independently trained candidates.

A study manifest should name data/model/license revisions, preprocessing, environment/controller versions, physical parameters, training budget, evaluation seeds, exact candidates, all attempts and analysis code. Native simulation extensions additionally retain recordings and sensor/action timing. Hardware extensions require actual physical evidence and platform-specific procedures; browser kinematic traces cannot substitute for it.

### Defend the mechanism and its scope

Present a five-minute argument: what failed before, which mechanism changes it, why the control isolates that change, what the result shows and where it stops. Include an ablation that removes the claimed mechanism while preserving relevant resources. Compare learning quality and acquisition cost, then test retained source behavior where relevant.

The final artifact should let a peer rerun one exact comparison and inspect one genuine failure. A recent-paper critique from the separate seminar can motivate the extension, but it does not supply missing reproduction evidence. Distinguish an implemented CPU baseline, a designed native experiment and any actually executed native result in separate result tables.

![Three independently trained neural PPO candidates are compared with their initial actors on fresh same-dynamics scalar resets.](../../assets/advanced/diagrams/16-example.png)

*Reference figure: Read its axes and scope label. The underlying executed values and source hash are retained in the repository’s figure data.*

## Reference observation

The executed PPO study retains all three training seeds and their initial/trained candidates. Each is evaluated on 128 same-dynamics resets. All three improve return in this pilot, while final-error success differs across candidates; the individual bars should not be read as a significance result or cross-robot generalization.

## Read the code

These self-contained Python examples need only the standard library. Their expected output is executed and checked during local validation. The separate complete lab uses CPU PyTorch.

### Numerical check 1

```python
import statistics, math
scores = [0.4,0.6,0.8]
mean = statistics.mean(scores)
sd = statistics.stdev(scores)
print(f"mean={mean:.6f}; sample SD={sd:.6f}")
print(f"standard error={sd/math.sqrt(len(scores)):.6f}")
```

**Expected output**

```text
mean=0.600000; sample SD=0.200000
standard error=0.115470
```

**Trace one input.** The sample standard deviation uses n−1. The standard error assumes the three scores are independent training-run summaries.

### Numerical check 2

```python
import hashlib, json
manifest = {"candidate":"fixed-actor","evaluation_seeds":[10000,10001],"updates_enabled":False}
encoded = json.dumps(manifest,sort_keys=True,separators=(",",":")).encode()
print(f"canonical manifest hash={hashlib.sha256(encoded).hexdigest()}")
print(f"evaluation updates enabled={manifest["updates_enabled"]}")
```

**Expected output**

```text
canonical manifest hash=e63ca170ba2bcdcd9fe5ed238038c6bccda1f3644bf2bbd649c51c8ef86c7754
evaluation updates enabled=False
```

**Trace one input.** The hash identifies these manifest bytes. It does not certify the truth of the evaluation or identify tensors omitted from the manifest.

## Your task

Run the three-seed PPO study. Reconstruct one actor from its checkpoint, verify candidate identity and reproduce frozen evaluation. Plot individual seed results and report all three initial/trained pairs without selecting the best seed. Extend one mechanism with a matched ablation and an independently defined later condition. Submit code, manifests, derivation, failure analysis and a clear implemented/proposed evidence table.

From the repository root, after the [isolated Advanced lab setup](README.md#cpu-lab-setup):

```sh
python -B labs/graduate.py --week 16 --seed 0 --output runs/graduate/week-16-seed-0.json
```

The command refuses an existing output or checkpoint path. Choose a new name for another attempt. JSON retains conditions and numerical results; the adjacent PyTorch file retains candidate weights and available optimizer states for inspection. It is not a complete training-resume implementation. The lab uses authored synthetic states/data and disclosed reward or target supervision, rather than a native robot simulator.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=sorting). Use a hand-written program to illustrate the lesson’s information, action or evaluation question. Freeze the program before comparing the three declared starts, then export code and traces. Explain which assumptions differ from the Python experiment.

The browser is a deterministic kinematic teaching analogy. It does not run PyTorch, train the neural candidates, perform image perception or reproduce native robot physics. Keep browser results in a separate evidence table.

## Check your understanding

1. Why do 128 resets for each of three candidates not imply 384 independent training runs?

2. What is missing from the default checkpoint for exact training continuation?

3. Design a negative result that would reject your capstone’s mechanism claim.

### Compare your reasoning

1. Resets share trained parameters and acquisition history within each candidate; training randomness has only three independent draws.

2. Complete replay/rollout state where needed, RNG states, loop position, environment state and a restoration path are not captured/restored by the CLI.

3. For example: removing the claimed memory mechanism gives the same held-out occlusion performance at matched information and resources, or the apparent benefit vanishes once selection cost is counted.

## What to submit

A derivation with assumptions, the two numerical checks, the exact executed lab report/candidate, a controlled comparison and a failure analysis. Distinguish the provided baseline from your implemented extension and a proposed native study. Include training/data/evaluation budgets, independent-seed results where appropriate and a claim limited to the tested conditions. Keep unsuccessful attempts.

## Primary reading

[Deep Reinforcement Learning That Matters](https://arxiv.org/abs/1709.06560) motivates careful experimental accounting. Connect one concern to your actual retained evidence, then choose a recent robotics paper from the [Paper Reading seminar](../paper-reading/README.md) for the extension critique.

For the reading critique, name its original contribution, reconstruct one method term, identify supervision and target exposure, and propose a mechanism-specific ablation. Foundational method papers support the derivations; the separate Paper Reading seminar supplies the recent November–December 2026 robotics discussion.
