# 16. Present a Reproducible Robot-Learning Project

Assemble a complete comparison connecting robot interfaces, learning mechanisms and retained evidence.

**Course:** Embodied AI Intermediate. **Week:** 16 of 16. **Format:** Concept session, worked-example session and CPU lab.

## What you will learn

- Write a falsifiable question and preregister a feasible comparison.
- Preserve data, code, candidate identities, budgets and unsuccessful outcomes.
- Explain what the evidence establishes and what remains untested.

## The idea

Your robot-learning demo works once. What evidence would let another student reproduce the result and assess its explanation?

![A capstone connects a falsifiable question to matched conditions, exact candidates, raw outcomes and a reproducible report.](../../assets/intermediate/diagrams/16-mechanism.png)

*Mechanism diagram: A capstone connects a falsifiable question to matched conditions, exact candidates, raw outcomes and a reproducible report.*

### Choose one question that the available system can answer

A capstone can compare imitation coverage, a reward definition, a Q update, a planning intervention or a representation choice. Select a mechanism and an outcome rather than combining every method into an uninterpretable demonstration. State the robot or teaching model, observations, action semantics, task and success criterion first.

Write a hypothesis that could fail. For example: “Enabling the stated Q-learning update improves frozen-policy reach success over the non-updating control after an equal transition budget in the same fully observed chain.” This is narrower than a claim about learning general manipulation. It also identifies a concrete control and a candidate-freezing boundary.

### Define the comparison before looking at final outcomes

For methods A and B, a basic interaction-budget condition is

$$
B_{\mathrm{env}}^{A}=B_{\mathrm{env}}^{B}.
$$

The equality compares environment transitions, not every resource. A method may still use more labels, optimization, model queries or human assistance. Report those quantities individually and justify the control. Equal “rounds” need not have equal experience.

For paired training-seed summaries, a descriptive difference is

$$
\overline\Delta=\frac{1}{K}\sum_{j=1}^{K}\big(\hat p_{A,j}-\hat p_{B,j}\big).
$$

Here K counts independent training seeds and each rate has its own declared evaluation denominator. Matching seed identifiers does not automatically make trajectories identical: different actions and episode lengths change which random draws are consumed. State what pairing actually controls and avoid treating all nested rollouts as independent training results.

### Use the supplied reference as an example, not a mandatory conclusion

The CPU reference gives both the updating learner and non-updating control 1,200 transitions per seed. Both collect with the same epsilon-greedy rule definition; only the learner retains Q updates. Their behavior and resulting experience can diverge as a consequence. After collection, freeze each table and evaluate greedily on starts 0,1,2 with no updates.

Across the eight declared seeds, the supplied implementation’s updating tables reach all three starts and the non-updating tables reach none. The figure is generated from those executed records. The exact tables and SHA-256 identities are retained in the report. This establishes the observed mechanism in that tiny deterministic chain; it does not establish new-task transfer, image perception or real-arm competence.

Your own comparison may fail or reveal a boundary. Keep that outcome. A fixed programmed rightward rule already solves this chain, so Q-learning is an inspectable learning exercise rather than evidence that learning is always the best engineering choice. Human-written task knowledge and learned acquisition answer different questions.

### Submit a bundle another person can inspect

Include the task/episode contract, hypothesis, conditions and split, baseline, algorithm, preprocessing, seeds, budgets, exact candidates, raw evaluation rows and source revision. Provide commands that reproduce the artifact and figures. Keep interruptions and rejected candidates with reasons. A hash identifies bytes; interpreting those bytes still needs the interface and protocol.

End with a short defense of the causal claim: what changed, what was controlled, what evidence supports the mechanism and which alternative explanations remain. A future hardware extension should name its required observations and runtime rather than implying the CPU result already qualifies it.

## Work it through

The provided capstone has eight training seeds and three deterministic evaluation starts per candidate. With updating success rate 1 and control rate 0 for every seed, the descriptive mean paired difference is one, or 100 percentage points, in this exact teaching study. The 24 rollouts are nested within eight trained candidates; they are not 24 independent training runs.

Create the report with the week-16 command below. Its candidate rows permit independent re-evaluation; the source hash and seed/budget definitions permit regeneration. Change one element—such as the transition budget—only in a new declared study, then retain both reports.

![The executed eight-seed toy-chain comparison shows success for updated tables and failure for frozen zero tables under equal 1,200-transition collection budgets.](../../assets/intermediate/diagrams/16-example.png)

*Worked-example figure: The executed eight-seed toy-chain comparison shows success for updated tables and failure for frozen zero tables under equal 1,200-transition collection budgets.*

## Read the code

These Python examples are self-contained. Trace the supplied inputs before comparing the expected output; the separate CPU lab provides the complete reference exercise.

### Describe a paired seed comparison

```python
learned = [1.0]*8
control = [0.0]*8
differences = [a-b for a,b in zip(learned, control)]
print("training seeds:", len(differences))
print(f"mean difference: {sum(differences)/len(differences):.1%}")
```

**Expected output**

```text
training seeds: 8
mean difference: 100.0%
```

**Trace one input.** Each input is a per-training-seed success rate from the declared reference result. The descriptive calculation does not establish uncertainty or transfer beyond the tested setup.

### Identify an exact small candidate

```python
import hashlib
import json
candidate = {"gain": 14.0, "units": "cm per command"}
first = json.dumps(candidate, sort_keys=True).encode()
second = json.dumps(dict(reversed(list(candidate.items()))), sort_keys=True).encode()
print("same identity:", hashlib.sha256(first).hexdigest() == hashlib.sha256(second).hexdigest())
```

**Expected output**

```text
same identity: True
```

**Trace one input.** Sorting the keys makes these two equivalent dictionary serializations identical under this convention. Save the actual candidate and decoding convention, not only the hash.

## Your task

Run the reference from the repository root using Python and its standard library. No robot, GPU or external package is required:

```sh
python3 -B labs/semester.py --week 16 --seed 0 --output runs/semester/week-16.json
```

Before running, write a prediction. Then inspect the JSON result, change one declared condition and retain both outputs. A reproducible bundle and presentation containing the contract, hypothesis, code, candidates, raw outcomes, budget table, figures and limitation statement.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=sorting). Choose one declared intervention, freeze the program, retain every teaching-world seed result and defend the scope of the comparison.

The browser provides a separate deterministic kinematic analogy with structured state, swept hand/carried-block checks and seeded starts. It does not execute the Python learner, perform camera perception or simulate full robot dynamics. Keep its outcomes separate from the CPU learning records.

## Check your understanding

1. Why is an equal transition budget not a complete resource comparison?

2. What is the independent training unit in the reference capstone?

3. Can a failed comparison still satisfy the capstone?

4. What additional evidence is needed for a real-arm claim?

### Compare your reasoning

1. Labels, compute, resets, optimization and human help can still differ; document relevant resources separately.

2. One seeded training run produces one candidate; its multiple evaluation starts are nested observations.

3. Yes, if the hypothesis, control, code and evidence are sound and the failure is retained and explained.

4. Use a qualified body/controller/sensor interface, relevant executed tasks, physical outcome measurements and an appropriate independent protocol.

## What to submit

A reproducible bundle and presentation containing the contract, hypothesis, code, candidates, raw outcomes, budget table, figures and limitation statement. Include the predicted result, executed output, exact source/candidate identity, assumptions and at least one failure or untested condition.
