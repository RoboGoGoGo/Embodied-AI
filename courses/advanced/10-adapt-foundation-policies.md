# 10. Adapt Multimodal Robot Foundation Policies

Audit vision-language-action interfaces and train a low-rank action adapter with a frozen reference path.

**Course:** Embodied AI Advanced. **Week:** 10 of 16. **Level:** Graduate. **Format:** Derivation, numerical checks, CPU lab and research discussion.

## What you will learn

- Specify the processor, observation and action contract of a pretrained policy.
- Derive a low-rank residual update and its parameter count.
- Distinguish a small adapter experiment from foundation-model adaptation.

## The idea

![A low-rank adapter changes a mapping while preserving frozen weights; tensor compatibility alone does not establish robot compatibility.](../../assets/advanced/diagrams/10-mechanism.png)

*Mechanism diagram: A low-rank adapter changes a mapping while preserving frozen weights; tensor compatibility alone does not establish robot compatibility.*

### Compatibility precedes adaptation

A public vision-language-action model outputs numbers, but those numbers do not yet define executable robot commands. The processor may resize and normalize images, tokenize an instruction, order cameras and apply dataset-specific action normalization. A robot may expect joint positions while a checkpoint predicts Cartesian deltas in another frame. A successful tensor shape check can therefore coexist with completely wrong physical behavior.

Write an interface manifest before training: model and processor revision, camera names and extrinsics, capture order/timing, proprioception fields, instruction template, action dimension, units, frame, absolute/delta convention, gripper encoding, normalization statistics and control period. Define what happens when a camera is missing or an instruction names an unavailable object. These are part of the experiment, not informal implementation details.

### Derive a bounded adaptation mechanism

A frozen linear map W can receive a trainable low-rank residual:

$$
y=(W+BA)x,\qquad A\in\mathbb R^{r\times d_{\mathrm{in}}},\quad B\in\mathbb R^{d_{\mathrm{out}}\times r}.
$$

The trainable parameter count is r times the sum of input and output dimensions, compared with their product for a dense update. Initializing B at zero preserves the original function at the first forward pass; initializing both factors at zero can prevent useful gradients because each factor’s gradient depends on the other. Practical variants may use a scaling coefficient and target selected modules, which must be documented.

For supervised action adaptation, a basic objective is squared error on normalized actions. Tokenized action models instead use a token likelihood; continuous flow or diffusion policies use their own generative objective. A shared phrase such as “fine-tuning” does not make those objectives interchangeable.

$$
\mathcal L_{\mathrm{adapt}}=\frac1N\sum_i\|f_{W,A,B}(o_i,\ell_i)-a_i\|^2,\qquad W\text{ frozen}.
$$

This expression assumes aligned supervision and a suitable action loss. Ambiguous multimodal targets can make mean-squared error inadequate. Physical action scaling must be applied consistently at evaluation; fitting normalized outputs is not evidence that their denormalized motion is safe or useful.

### What the CPU lab actually trains

The executable baseline uses two authored scalar features, a frozen linear base and a rank-one residual. It learns a synthetic target action mapping. The base is not a pretrained vision-language model; there are no images, instruction tokens, robot episodes or claims of VLA capability. It is a transparent test of frozen-weight integrity, adapter gradients and action-map adaptation.

Compare the frozen base, adapter and a dense update with identical target data. Count trainable parameters, updates and held-out target error. Then specify a real public-model extension: exact public revision/license, required accelerator memory, data provenance, processor configuration, adaptation budget and native evaluation contract. The reference never silently downloads a large model or allocates a GPU.

### Work it through

For a 512-input, 256-output layer and rank 8, the adapter has 6,144 trainable parameters rather than 131,072 dense entries. That count excludes biases and any additional modules. It predicts neither total model memory nor speedup: frozen weights still occupy memory, activations may dominate training memory, and low-rank matrix multiplies have hardware-dependent latency.

If a normalized action of 0.5 maps from [−1,1] to a physical interval [−0.1,0.1] metres, the intended delta is 0.05 m. Interpreting 0.5 as metres gives a tenfold error. Quantile-based normalization, clipping and mixed absolute/delta fields need more than this affine example. Use a frozen input fixture to compare raw output, decoded output and actual native-controller action.

Pretraining exposure belongs in the analysis. A familiar task or robot may already appear in model training, normalization data or adaptation validation. State whether a result tests interface portability, few-shot adaptation or genuinely held-out transfer. Prompt edits and hand-authored action corrections are human assistance and should be recorded, even when no gradient update occurs.

![A rank-one adapter learns an authored action mapping while base weights stay frozen; no pretrained vision-language model is used.](../../assets/advanced/diagrams/10-example.png)

*Reference figure: Read its axes and scope label. The underlying executed values and source hash are retained in the repository’s figure data.*

## Reference observation

The synthetic adapter reduces mapping MSE from 0.06278 to 0.000140, while its frozen base remains unchanged. This is an action-map fitting result on authored features, not evidence of vision-language-action understanding.

## Read the code

These self-contained Python examples need only the standard library. Their expected output is executed and checked during local validation. The separate complete lab uses CPU PyTorch.

### Numerical check 1

```python
din, dout, rank = 512, 256, 8
low_rank = rank*(din+dout)
dense = din*dout
print(f"adapter={low_rank}; dense={dense}")
print(f"trainable fraction={low_rank/dense:.6f}")
```

**Expected output**

```text
adapter=6144; dense=131072
trainable fraction=0.046875
```

**Trace one input.** The ratio counts one layer’s matrix parameters only; it does not measure full-model runtime or memory.

### Numerical check 2

```python
normalized, lower, upper = 0.5, -0.1, 0.1
physical = lower+(normalized+1)*(upper-lower)/2
print(f"decoded displacement={physical:.6f} m")
print(f"incorrect direct displacement={normalized:.6f} m")
```

**Expected output**

```text
decoded displacement=0.050000 m
incorrect direct displacement=0.500000 m
```

**Trace one input.** The manifest must declare this affine mapping and metre units; output dimension alone cannot establish compatibility.

## Your task

Train the synthetic rank-one adapter and verify that the frozen base is bitwise unchanged while adapter parameters update. Compare against a dense action-map fit on the same authored features. Prepare a public pretrained-policy integration manifest as a separate deliverable. Running a real VLA is optional and requires a separately provisioned environment, public model identity and native task evaluation; it is not implemented by this CPU adapter.

From the repository root, after the [isolated graduate lab setup](README.md#cpu-lab-setup):

```sh
python -B labs/graduate.py --week 10 --seed 0 --output runs/graduate/week-10-seed-0.json
```

The command refuses an existing output or checkpoint path. Choose a new name for another attempt. JSON retains conditions and numerical results; the adjacent PyTorch file retains candidate weights and available optimizer states for inspection. It is not a complete training-resume implementation. The lab uses authored synthetic states/data and disclosed reward or target supervision, rather than a native robot simulator.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=transfer). Use a hand-written program to illustrate the lesson’s information, action or evaluation question. Freeze the program before comparing the three declared starts, then export code and traces. Explain which assumptions differ from the Python experiment.

The browser is a deterministic kinematic teaching analogy. It does not run PyTorch, train the neural candidates, perform image perception or reproduce native robot physics. Keep browser results in a separate evidence table.

## Check your understanding

1. Derive gradients with respect to A and B and explain zero-factor initialization.

2. Which interface fields distinguish two equally shaped action tensors?

3. What result would justify calling an adapter study cross-robot transfer?

### Compare your reasoning

1. For output gradient g, gradients are Btranspose g xtranspose for A and g(Ax)transpose for B. If both factors start at zero, both gradients vanish.

2. Units, order, frame, absolute/delta convention, normalization, gripper semantics, controller mode and period.

3. Declare source and target embodiments and exposure, use a compatible native controller, compare adaptation budgets and test both target competence and source retention.

## What to submit

A derivation with assumptions, the two numerical checks, the exact executed lab report/candidate, a controlled comparison and a failure analysis. Distinguish the provided baseline from your implemented extension and a proposed native study. Include training/data/evaluation budgets, independent-seed results where appropriate and a claim limited to the tested conditions. Keep unsuccessful attempts.

## Primary reading

[OpenVLA’s public implementation](https://github.com/openvla/openvla) provides processor/action and adaptation context; [LoRA](https://arxiv.org/abs/2106.09685) is the primary low-rank reference. Audit a specific revision before a real-model extension.

For the reading critique, name its original contribution, reconstruct one method term, identify supervision and target exposure, and propose a mechanism-specific ablation. Foundational method papers support the derivations; the separate Paper Reading seminar supplies the recent November–December 2026 robotics discussion.
