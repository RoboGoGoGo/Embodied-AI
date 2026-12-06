# 11. Improve Actions Through Trial and Error

Implement temporal-difference updates, exploration and finite-horizon tabular Q-learning.

**Course:** Embodied AI Intermediate. **Week:** 11 of 16. **Format:** Concept session, worked-example session and CPU lab.

## What you will learn

- Calculate a Bellman target, temporal-difference error and Q update.
- Separate behavior and target policies and handle terminal transitions correctly.
- Evaluate actual trained tables across independent training seeds.

## The idea

A learner repeatedly chooses the same unhelpful movement because every untried action initially has the same value. How does exploration create useful evidence?

![An observed transition produces a reward-plus-next-value target, followed by a retained action-value update.](../../assets/intermediate/diagrams/11-mechanism.png)

*Mechanism diagram: An observed transition produces a reward-plus-next-value target, followed by a retained action-value update.*

### Store values for decisions, not only states

An action-value table Q assigns an estimated future return to a state–action pair. In the finite-horizon teaching chain, the state includes position and remaining actions. The fully observed chain has positions 0 through 3, a goal at 3 and actions −1 or +1. Boundaries clip position. Reaching the goal earns +1; other moves earn −0.1. Six actions define the task horizon.

This is a deliberately small control problem. It exposes the full position and has no camera perception, contact dynamics or real robot embodiment. It lets us inspect every value update and preserve the exact table. The later physical question is whether an appropriate algorithm and representation work under a relevant robot interface, not whether this chain looks like a workcell.

### Derive the temporal-difference update

For a nonterminal transition, Q-learning uses target y and error delta:

$$
y=r+\gamma\max_{a'}Q(s',a'),\qquad
\delta=y-Q(s,a),\qquad
Q(s,a)\leftarrow Q(s,a)+\alpha\delta.
$$

The observed next state is $s'$, learning rate is $\alpha$ and discount is $\gamma$. The target combines an observed reward with an estimated future value; using that estimate is **bootstrapping**. For a terminal transition set y = r. Including a future value after genuine termination would add reward that the task cannot deliver.

An arbitrary collector cutoff in a continuing task is not automatically genuine termination. If the objective continues, preserve the final next observation and bootstrap under the appropriate model. The reference chain instead has a true finite horizon with remaining time in its state, so its final action legitimately has no within-task future value.

### Explore while defining the target policy

An epsilon-greedy behavior policy chooses a random legal action with probability epsilon and otherwise a greedy action. With two actions and epsilon 0.25, a uniquely greedy action is selected with probability 0.75 + 0.25/2 = 0.875. The other is selected with probability 0.125.

Q-learning’s maximum evaluates a greedy target even when the behavior used to collect experience explores. This is an off-policy distinction. An on-policy SARSA target instead uses the actual next action selected by the behavior policy. “Off-policy” does not mean arbitrary data are sufficient: missing state/action coverage can prevent useful learning.

### Inspect acquisition and evaluate without updating

The CPU lab uses fixed transition budgets, seeded exploration and a stable tie rule. Before training, ties choose left and the zero table fails the reach task. After updates, evaluate greedily with no table mutation. Multiple training seeds measure variation in acquisition; deterministic resets of one table are not independent training runs.

Constant learning rate and a finite budget do not supply a general convergence guarantee. Preserve the observed learning curve and unsuccessful seeds. Repeatedly selecting settings from the same evaluation conditions turns them into development information. The chart reports the exact small-chain results, with variation across eight seeds; it does not establish transfer to a new robot or unseen dynamics.

## Work it through

Suppose Q(s,a) = 0.2, reward = 1, gamma = 0.9 and the largest next value is 0.8. Then y = 1.72, delta = 1.52 and a learning rate of 0.3 produces Qnew = 0.656. If that transition is terminal, y = 1 and Qnew = 0.44 instead.

The reference compares budgets of 0, 60, 240 and 1,200 environment transitions for eight training seeds. Evaluation starts include a position not used as a training reset but visited along training trajectories. This tests fresh resets in the same chain, not an unseen-state or new-environment claim.

![The executed tabular learner is evaluated at fixed transition budgets across eight seeds; shading denotes between-seed standard deviation, not a confidence interval.](../../assets/intermediate/diagrams/11-example.png)

*Worked-example figure: The executed tabular learner is evaluated at fixed transition budgets across eight seeds; shading denotes between-seed standard deviation, not a confidence interval.*

## Read the code

These Python examples are self-contained. Trace the supplied inputs before comparing the expected output; the separate CPU lab provides the complete reference exercise.

### Compute two TD updates

```python
old, reward, gamma, alpha = 0.2, 1.0, 0.9, 0.3
for terminal in [False, True]:
    target = reward if terminal else reward + gamma*0.8
    updated = old + alpha*(target-old)
    print(f"terminal={terminal}: Q={updated:.3f}")
```

**Expected output**

```text
terminal=False: Q=0.656
terminal=True: Q=0.440
```

**Trace one input.** The same observed immediate reward produces different targets depending on whether future task return is possible. Do not zero the whole target at termination.

### Calculate exploration probabilities

```python
epsilon = 0.25
actions = 2
p_greedy = (1-epsilon) + epsilon/actions
p_other = epsilon/actions
print(f"greedy action: {p_greedy:.3f}")
print(f"other action: {p_other:.3f}")
```

**Expected output**

```text
greedy action: 0.875
other action: 0.125
```

**Trace one input.** The random branch can also choose the greedy action. Adding that contribution gives 0.875 rather than 0.75.

## Your task

Run the reference from the repository root using Python and its standard library. No robot, GPU or external package is required:

```sh
python3 -B labs/semester.py --week 11 --seed 0 --output runs/semester/week-11.json
```

Before running, write a prediction. Then inspect the JSON result, change one declared condition and retain both outputs. A hand-worked TD update, a seeded learning curve, exact Q-table identities and evaluation with updates disabled.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=reach). Use a frozen hand-written reach program as an execution comparison; keep its design assistance separate from the CPU Q-learning experiment.

The browser provides a separate deterministic kinematic analogy with structured state, swept hand/carried-block checks and seeded starts. It does not execute the Python learner, perform camera perception or simulate full robot dynamics. Keep its outcomes separate from the CPU learning records.

## Check your understanding

1. Why include remaining actions in the finite-horizon state?

2. How does the Q-learning target differ from a SARSA target?

3. What happens if every goal transition is treated as continuing?

4. What does success on fresh chain resets establish?

### Compare your reasoning

1. Future opportunity depends on remaining time, so identical positions with different time left need not have equal values.

2. Q-learning maximizes over next action values; SARSA uses the next action drawn under the behavior policy.

3. Bootstrapping can assign impossible post-goal return and distort the learned values.

4. It establishes the tested table’s behavior under those reset conditions and chain dynamics, not a new robot or visual-control capability.

## What to submit

A hand-worked TD update, a seeded learning curve, exact Q-table identities and evaluation with updates disabled. Include the predicted result, executed output, exact source/candidate identity, assumptions and at least one failure or untested condition.

## Optional deeper reading

[Gymnasium’s time-limit explanation](https://gymnasium.farama.org/tutorials/gymnasium_basics/handling_time_limits/) distinguishes termination from collector truncation.
