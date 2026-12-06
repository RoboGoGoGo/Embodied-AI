# 9. Learn Useful Features from Robot Experience

Understand neural prediction, backpropagation and representation objectives through a small executable model.

**Course:** Embodied AI Intermediate. **Week:** 9 of 16. **Format:** Concept session, worked-example session and CPU lab.

## What you will learn

- Trace a forward pass and apply the chain rule to trainable weights.
- Distinguish supervised and self-supervised targets.
- Explain how multimodal inputs and action representations connect to a VLA interface.

## The idea

Two images show the same object under different lighting. Which features should a robot policy preserve, and how can an objective encourage that?

![A neural predictor maps an authored feature through a hidden tanh activation to an action-like scalar output, with gradients following the computation backward.](../../assets/intermediate/diagrams/09-mechanism.png)

*Mechanism diagram: A neural predictor maps an authored feature through a hidden tanh activation to an action-like scalar output, with gradients following the computation backward.*

### Features connect observations to predictions

A feature is a representation of information used by a model. Robot inputs can include image arrays, joint readings, language and recent actions. A model must know each channel’s identity, shape, scaling and timing. Concatenating values does not ensure that their geometric or temporal meanings agree.

A learned representation is shaped by an objective and the available data. Predicting an object position, reconstructing a future observation and predicting a teacher action are different objectives. A feature useful for one need not preserve everything required for another. A representation that ignores contact-relevant changes can hurt manipulation even when it recognizes the object category correctly.

### Build a tiny neural predictor

For a scalar authored feature $x$, consider one hidden unit and one output:

$$
z=w_1x+b_1,\qquad h=\tanh z,\qquad \hat y=w_2h+b_2.
$$

Weights $w_1,w_2$ and biases $b_1,b_2$ are trainable. The nonlinearity makes the model more than one combined linear multiplication. For one label $y$, use loss $\ell=(\hat y-y)^2$. The full training objective averages this loss across examples. This scalar model demonstrates neural computation; it does not process camera pixels.

### Backpropagation applies the chain rule

The output’s error influences earlier parameters through the intermediate computations. With $e=\hat y-y$,

$$
\frac{\partial\ell}{\partial w_2}=2eh,\qquad
\frac{\partial\ell}{\partial w_1}=2e\,w_2(1-h^2)x.
$$

The derivative of $\tanh z$ is $1-h^2$. Bias derivatives follow the same paths without the corresponding input multiplier. For a batch, average each contribution before updating the weights. Compute gradients using the same pre-update parameter values; changing one weight halfway through the backward pass would differentiate a different computation.

Automatic differentiation performs this bookkeeping for larger graphs. It does not choose the dataset, loss or interpretation of outputs. We verify the reference implementation’s analytic gradient against finite differences, which approximate the loss slope by a small positive and negative parameter perturbation. The approximation needs a suitable perturbation scale and tolerance.

### Self-supervision changes where targets come from

In supervised imitation, target actions are supplied by a teacher record. In a self-supervised next-observation objective, future observations can provide training targets without a person labeling every row. For example, a predictor $f_\theta(o_t,a_t)$ can be fitted to $o_{t+1}$ under a declared representation and alignment rule.

The experience is still selected through an environment, behavior policy, sensors and collection process. Self-supervised training is not automatically task learning or an absence of all supervision. A representation can predict background appearance well while failing to preserve a small object’s motion. Check usefulness on the downstream robot question, not only the pretext loss.

### Ground multimodal outputs in control

A vision-language model may describe a scene; a vision-language-action system additionally produces an action representation. That output still needs a decoder, units, frame, rate and compatible controller. An action chunk is a sequence of future requests, not proof that all of them remain appropriate after an unexpected event. Intermediate introduces these interfaces; training a large VLA or diffusion policy belongs to later work with explicit data and compute requirements.

## Work it through

Let x = 1, w1 = 0.3, b1 = 0, w2 = 0.4 and b2 = 0. The hidden value is tanh(0.3), about 0.2913, and the prediction is about 0.1165. For target 0.4 the error is negative. The derivative with respect to w2 is therefore negative, so a small gradient-descent step increases w2 and raises the prediction locally.

The CPU lab trains all four parameters on the authored scalar feature pairs (0, 0), (0.5, 0.2) and (1, 0.4). Its plotted objective is real computed training loss. It supplies no evidence about image features or robot grasp success.

![The CPU one-hidden-unit model reduces its measured training loss on scalar feature pairs; this is not an image-perception experiment.](../../assets/intermediate/diagrams/09-example.png)

*Worked-example figure: The CPU one-hidden-unit model reduces its measured training loss on scalar feature pairs; this is not an image-perception experiment.*

## Read the code

These Python examples are self-contained. Trace the supplied inputs before comparing the expected output; the separate CPU lab provides the complete reference exercise.

### Trace a hidden unit and gradient

```python
from math import tanh
x, target = 1.0, 0.4
w1, w2 = 0.3, 0.4
hidden = tanh(w1*x)
prediction = w2*hidden
gradient_w2 = 2*(prediction-target)*hidden
print(f"hidden: {hidden:.4f}")
print(f"prediction: {prediction:.4f}")
print(f"gradient w2: {gradient_w2:.4f}")
```

**Expected output**

```text
hidden: 0.2913
prediction: 0.1165
gradient w2: -0.1652
```

**Trace one input.** The hidden unit applies tanh before the output multiplication. The negative output-weight gradient reflects an underprediction with a positive hidden value.

### Form a target from later observations

```python
next_observation = [0.2, 0.4]
predicted_next = [0.1, 0.3]
loss = sum((p-t)**2 for p,t in zip(predicted_next, next_observation))/2
print(f"next-observation loss: {loss:.3f}")
```

**Expected output**

```text
next-observation loss: 0.010
```

**Trace one input.** Each prediction differs by 0.1, so each squared error is 0.01. These supplied later observations act as targets; the snippet does not collect them or establish a useful learned representation.

## Your task

Run the reference from the repository root using Python and its standard library. No robot, GPU or external package is required:

```sh
python3 -B labs/semester.py --week 9 --seed 0 --output runs/semester/week-09.json
```

Before running, write a prediction. Then inspect the JSON result, change one declared condition and retain both outputs. A forward/backward calculation, the small neural training curve and a proposed representation test with an explicit target source.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=variation). Identify the structured features supplied by the browser and compare them with the observations an image-based learner would need to infer.

The browser provides a separate deterministic kinematic analogy with structured state, swept hand/carried-block checks and seeded starts. It does not execute the Python learner, perform camera perception or simulate full robot dynamics. Keep its outcomes separate from the CPU learning records.

## Check your understanding

1. Why compute all gradients before updating the parameters?

2. Does low next-frame prediction loss establish a useful manipulation representation?

3. What distinguishes self-supervised targets from teleoperated action labels?

4. What additional conventions turn a VLA output array into a usable action?

### Compare your reasoning

1. The derivatives must refer to one consistent forward computation and parameter setting.

2. No. Inspect what information is preserved and measure downstream decision or task usefulness.

3. The first can be constructed from the experience stream itself; the second directly supplies teacher action supervision. Collection choices and other prior information still matter.

4. Specify decoding, normalization, units, frame, control timing, gripper convention and body/controller compatibility.

## What to submit

A forward/backward calculation, the small neural training curve and a proposed representation test with an explicit target source. Include the predicted result, executed output, exact source/candidate identity, assumptions and at least one failure or untested condition.
