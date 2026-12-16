# 10. Teach a Robot Using Rewards

Define a robot reinforcement-learning problem through states, observations, policies, returns and value.

**Course:** Embodied AI Intermediate. **Week:** 10 of 16. **Format:** Concept session, worked-example session and CPU lab.

## What you will learn

- Specify an MDP and identify when observation history is required.
- Calculate discounted return and interpret a Bellman relation.
- Keep reward design, task completion and acquisition resources distinct.

## The idea

A robot earns reward by staying close to the tray but never releases the object. What objective has the learning system actually been given?

![A policy interacts through actions, transitions and rewards under an explicitly defined state and observation interface.](../../assets/intermediate/diagrams/10-mechanism.png)

*Mechanism diagram: A policy interacts through actions, transitions and rewards under an explicitly defined state and observation interface.*

### Formalize the interaction problem

A Markov decision process specifies states $s$, actions $a$, transition probabilities $P(s'\mid s,a)$, a reward rule and an episode or continuing-task convention. The Markov assumption says the declared state contains the information needed to predict the next transition under an action. It does not say that one camera frame is a complete state.

A policy $\pi(a\mid s)$ assigns action probabilities given the state in a fully observed model. A robot with partial observations may use history or an estimated belief instead. Reward computation may use evaluator information that the policy does not receive; report that privileged training signal. Reset rules, action limits and time horizons are part of the learning problem rather than background implementation choices.

### Define return before optimizing it

For an episode ending at time T, return from decision t is

$$
G_t=\sum_{k=0}^{T-t-1}\gamma^k r_{t+k+1}.
$$

The discount $\gamma$ is between zero and one, inclusive for this finite sum. Reward $r_{t+1}$ is observed after taking the action at t. This indexing convention keeps action and consequence aligned. Discounting changes how delayed outcomes are valued; it does not make a mistaken reward definition equivalent to the intended task.

A finite task may require remaining time in the state. If two otherwise identical situations have one versus five actions remaining, their future opportunities differ. A terminal task state has no future reward inside that episode. An external interruption of a continuing task is different; week 11 will connect that distinction to value targets.

### Value predicts policy-dependent future reward

The state value of a fixed policy is expected return:

$$
V^\pi(s)=\mathbb E_\pi[G_t\mid s_t=s].
$$

The expectation averages over the policy’s action choices and any environment randomness. It is not one sampled return. Splitting immediate reward from the future gives the Bellman relationship

$$
V^\pi(s)=\mathbb E_\pi[r_{t+1}+\gamma V^\pi(s_{t+1})\mid s_t=s].
$$

This relation concerns a particular policy and a stated termination convention. Optimizing action values will introduce a maximum over candidate next actions; it is a different target from evaluating a fixed stochastic policy. Neither a value estimate nor accumulated reward is automatically a probability of task completion.

### Reward is task information

A sparse completion reward can leave many failures indistinguishable. Intermediate feedback such as distance reduction can make exploration easier, but it may also change the behavior that maximizes return. Repeated nearness reward can favor waiting. The success criterion should separately establish the correct object, support, release and relevant intermediate constraints.

“No target-task demonstrations” does not mean no supervision. Rewards, privileged object state, resets, curricula and human interventions all contribute information or resources. Count them. Compare acquisition under declared budgets and evaluate the resulting fixed candidate on fresh starts, preserving failures and unexpected outcomes.

### Reuse a failed attempt without changing what happened

Suppose the gripper leaves an object at horizontal position 0.20 m when its requested goal was 0.30 m. A goal test accepts distances at most 0.02 m. The attempt fails for the requested goal, but the same transition can teach a goal-conditioned learner about reaching 0.20 m.

For this example, define the reward after a transition as

$$
r(s',g)=-\mathbf 1(|x(s')-g|>0.02).
$$

The recorded outcome receives reward −1 for goal 0.30 and 0 for achieved goal 0.20. Relabeling changes the learning question; it does not move the object, create a new physical attempt, or turn the original request into a success. To perform this calculation, the learner needs a declared goal representation and a reward rule that can be recomputed.

This is the central idea behind [Hindsight Experience Replay](https://arxiv.org/abs/1707.01495v3), an optional foundational reading. It is learning with supplied goal/reward semantics, even though no target movement demonstration is required. Advanced week 8 revisits the conditions under which replay can be relabeled.

## Work it through

For rewards −1, −1, −1, +10 and gamma 0.9, G0 = −1 − 0.9 − 0.81 + 7.29 = 4.58. The undiscounted sum is 7. Both describe the same authored sequence under different objectives.

If an action gives immediate reward 0.2 and leads deterministically to a state whose fixed-policy value is 0.5, a one-step backed-up value at gamma 0.9 is 0.2 + 0.9 × 0.5 = 0.65. A terminal transition instead has no within-episode future term.

![The four authored reward contributions at discount 0.9 are minus 1, minus 0.9, minus 0.81 and plus 7.29, summing to 4.58.](../../assets/intermediate/diagrams/10-example.png)

*Worked-example figure: The four authored reward contributions at discount 0.9 are minus 1, minus 0.9, minus 0.81 and plus 7.29, summing to 4.58.*

### Count practice and reset help

Suppose a robot has to put a toy tiger in a drawer. Once it succeeds, the toy is inside. Who puts it back for the next attempt? A policy that learns the reverse task can create more opportunities to practice the forward task.

In [ARIEL, Sections 4 and 5.1 and Table 1](https://proceedings.mlr.press/v205/walke23a/walke23a.pdf), the robot started from scripted experience on other tasks. A vision system supplied rewards. For the drawer task it received no target demonstration. People still intervened to reset the scene roughly every 20 to 30 trials.

| Training completed | Successful placements in ten fresh tests |
| --- | --- |
| Offline training only | 2 |
| 100 practice trials | 4 |
| 600 practice trials | 9 |

**Check your estimate.** If the reported reset frequency held for 600 trials, how many external resets would you budget? Dividing 600 by 30 and by 20 gives roughly 20 to 30 resets. This estimate describes the support needed during practice. The final success rate is 9/10, since only ten tests measured the final policy.

The same paper reports 10/10 on ring insertion after 100 trials. That task received about 40 teleoperated demonstrations. Can we credit those demonstrations for faster learning? The task also changed. To isolate their contribution, compare two groups learning the same task with the same reset help and practice budget.

## Read the code

These Python examples are self-contained. Trace the supplied inputs before comparing the expected output; the separate CPU lab provides the complete reference exercise.

### Compute reward-to-go

```python
rewards = [-1, -1, -1, 10]
gamma = 0.9
for start in [0, 2]:
    value = sum(gamma**k*r for k,r in enumerate(rewards[start:]))
    print(f"G{start}: {value:.2f}")
```

**Expected output**

```text
G0: 4.58
G2: 8.00
```

**Trace one input.** The exponent starts at zero for the first reward after each selected decision. From t = 2, the remaining sequence is −1 then +10, giving 8.

### Separate a terminal target

```python
reward, gamma, next_value = 0.2, 0.9, 0.5
continuing_target = reward + gamma*next_value
terminal_target = reward
print(f"continuing: {continuing_target:.2f}")
print(f"terminal: {terminal_target:.2f}")
```

**Expected output**

```text
continuing: 0.65
terminal: 0.20
```

**Trace one input.** The terminal convention removes future return from this episode. It does not replace the immediate reward or redefine the physical goal.

## Your task

Run the reference from the repository root using Python and its standard library. No robot, GPU or external package is required:

```sh
python3 -B labs/semester.py --week 10 --seed 0 --output runs/semester/week-10.json
```

Before running, write a prediction. Then inspect the JSON result, change one declared condition and retain both outputs. A declared MDP/observation interface, hand-calculated returns, a reward shortcut and a separate success rule.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=transfer). Define a proximity reward and an independent placement predicate, then inspect a program that reaches the tray without completing supported release.

The browser provides a separate deterministic kinematic analogy with structured state, swept hand/carried-block checks and seeded starts. It does not execute the Python learner, perform camera perception or simulate full robot dynamics. Keep its outcomes separate from the CPU learning records.

## Check your understanding

1. What information might be missing if a single image is treated as a Markov state?

2. Why can waiting maximize a poorly designed proximity reward?

3. Is a value estimate the same as observed success rate?

4. Which costs should accompany a claim of learning without demonstrations?

### Compare your reasoning

1. Hidden velocity, occluded contacts, earlier actions and remaining task time can affect the next outcome.

2. Repeated intermediate reward may accumulate without the supported-release condition, especially if successful placement ends the episode.

3. No. Value estimates expected return under a reward and policy definition; success rate uses a separate event criterion.

4. Count interactions, resets, reward/evaluator information, prior data, computation and human interventions.

## What to submit

A declared MDP/observation interface, hand-calculated returns, a reward shortcut and a separate success rule. Include the predicted result, executed output, exact source/candidate identity, assumptions and at least one failure or untested condition.

## Optional deeper reading

[Spinning Up’s RL concepts](https://spinningup.openai.com/en/latest/spinningup/rl_intro.html) provides optional terminology and formalism.
