# 5. Learning from Interaction

Separate actions, reward signals and task completion.

**Course:** Embodied AI Basics. **Format:** Illustrated reading. **Study time:** about 25–40 minutes, including the questions.

## What you will learn

- Describe interaction, reward, return, value estimates and policy updates as different parts of learning.
- Explain exploration, delayed credit and sparse versus shaped rewards.
- Diagnose why a higher return can coexist with a failed task.

## The idea

A robot earns a large approach reward while never releasing the cup on the shelf. What has the learning signal encouraged?

A robot can acquire experience by acting and observing consequences instead of receiving a correct action for every situation. That leaves a new question: how can a consequence tell the learner which behavior to change? Reinforcement learning supplies one framework for connecting action choices to future rewards.

![Left: the block is still held above the tray. Right: the block is supported inside the tray and the gripper has released it.](../../assets/basics/05-reward-and-goal.webp)

*Left: the block is still held above the tray. Right: the block is supported inside the tray and the gripper has released it. AI-generated illustration.*

### The learning signal is different from a demonstration

A demonstration says, in effect, “this was the teacher’s action here.” A reward says something about the interaction’s desirability under a chosen task signal. It usually does not specify the correct next action. The learner must connect its action choices to later outcomes and update a policy or supporting estimates.

The interaction record can be described as a current observation, an action, a reward and a next observation, together with whether an episode ended. The physical world may have hidden state, so a practical policy may need history or an estimate rather than treating one sensor reading as the full situation.

Rewards may depend on information not supplied to the deployed policy. For example, a simulator can use object state to compute a placement reward while the policy receives images. This is additional training supervision; it should be reported instead of calling the complete system free of labels or task information.

### Return looks beyond the immediate result

![Actions produce consequences and rewards for learning; the four-step reward sequence minus one, minus one, minus one, plus ten sums to seven.](../../assets/basics/diagrams/05-reward-learning.png)

*The upper loop shows where experience can produce a retained update. The lower timeline is the supplied return example: 7 without discounting and 4.58 with gamma 0.9. Neither number alone establishes successful placement.*

A **return** combines rewards over a sequence. A **discount factor**, often called gamma, can reduce the weight of rewards farther in the future. A finite undiscounted return simply adds the rewards within its declared horizon. The definition determines which choices are favored.

Reaching toward a cup might initially incur a movement cost yet enable a later placement reward. An action that looks worse immediately can be useful over the full episode. This delayed connection is the **credit-assignment** problem: which earlier choices helped produce the eventual outcome?

The horizon matters. If an episode stops just after lifting, the learner receives no evidence about whether transport and release would have worked. Changing the episode boundary changes the learning problem.

### Value estimates and policies

A **value estimate** predicts future return under specified conditions. It is an estimate, not a measured guarantee. Some methods learn action values and use them to select actions. Others update a policy more directly, and many combine a policy with a value estimator. These are algorithm families, not different definitions of success.

Learning involves a retained update. A log of attempts is experience, but merely recording it does not change a policy. Choosing one of two hand-written controllers is a comparison unless a defined learning process changes or selects behavior from experience.

For a terminal, one-step choice, a simple value update can move an estimate partway toward an observed reward. Longer sequential problems also need to account for what can happen after the next state. The small arithmetic example below illustrates updating an estimate, not a complete manipulation learner.

### Exploration has a budget

**Exploration** tries behavior to gather useful experience; **exploitation** uses what currently appears useful. An action can be informative without immediately completing a task. Repeating a known easy action may yield reward without teaching how to solve a missing stage.

Useful exploration depends on the starting states, action possibilities and feedback. A learner that almost never encounters a successful grasp may have little evidence for later carrying and release. Resets, practice curricula and teacher assistance can make experience more informative, but they change the resources and supervision supplied.

Count attempts, resets, environment interaction and interventions. Two methods that end with the same success rate can differ greatly in how much experience they required. This matters when asking whether a robot is easier to teach or adapt.

### Sparse rewards, shaping and the real goal

A **sparse reward** may arrive only when a placement is complete. It closely reflects one outcome but can leave many unsuccessful attempts indistinguishable. **Reward shaping** supplies intermediate feedback, such as reduced distance to the target. It can guide learning while introducing preferences that need to be checked against the intended task.

A robot rewarded for nearness might hover over a tray. A rule that checks only the last object position could count a dropped or mishandled object as placed, depending on the task definition. Conversely, a high-quality attempt can take a temporarily less rewarding route around an obstacle.

Write the task-success criterion separately from the reward. For placement, the criterion could involve the correct object, support, release and allowed intermediate events. The criterion is itself a design choice; specify it before interpreting a number as competence.

### Learning and evaluation ask different questions

During learning, the system uses experience to update candidates. During an evaluation of a fixed candidate, record outcomes without silently changing that candidate in response to the test. Online adaptation can also be evaluated, but its allowed updates and experience budget must be part of the protocol.

A rising training curve can reflect repeated familiar conditions, a reward shortcut or an increasingly favorable value estimate. Fresh task outcomes and relevant condition changes test what was actually acquired. A policy that uses privileged object positions should not be described as having learned visual perception.

## Work it through

**Return with delayed reward.** Consider an authored four-step episode with rewards −1, −1, −1 and +10. Its undiscounted return is 7. With gamma = 0.9, the return from the beginning is −1 + 0.9 × (−1) + 0.9² × (−1) + 0.9³ × 10 = 4.58. The same physical attempt has different numerical return under a different definition.

**Updating an estimate.** For a terminal one-step action, suppose its estimated reward is 2 and the observed reward is 10. Updating halfway toward the observation gives 2 + 0.5 × (10 − 2) = 6. One successful sample does not prove the expected reward is 6 or 10. Further outcomes, including failures, can change the estimate.

**Proxy versus goal.** Policy A receives a proximity reward of 9 while still holding the object above the tray. Policy B receives 7 and leaves it supported inside the tray after release. If supported placement is the declared goal, B completes it and A does not. These invented numbers illustrate different measurements; they are not reported robot results.

## Read the code

These short Python examples are explained on the page. Their inputs and outputs are provided, so you can follow them without running anything.

### Compute a return

This function adds a supplied reward sequence with decreasing weights. It does not collect experience or train a robot.

```python
def discounted_return(rewards, gamma):
    total = 0.0
    weight = 1.0
    for reward in rewards:
        total += weight * reward
        weight *= gamma
    return total

rewards = [-1, -1, -1, 10]
print(f"undiscounted: {discounted_return(rewards, 1.0):.2f}")
print(f"gamma=0.9: {discounted_return(rewards, 0.9):.2f}")
```

**Expected output**

```text
undiscounted: 7.00
gamma=0.9: 4.58
```

**Trace one input.** With gamma 0.9, successive weights are 1, 0.9, 0.81 and 0.729. Multiplying them by the four rewards gives −1, −0.9, −0.81 and 7.29, which sum to 4.58. Updating `weight` affects the next reward.

The loop carries the weight from one reward to the next. Changing the discount changes the numerical objective for the same authored attempt.

### Update a terminal reward estimate

For a one-step terminal choice, move the estimate partway toward one observed reward.

```python
def update_estimate(old, observed_reward, learning_rate):
    return old + learning_rate * (observed_reward - old)

estimate = 2.0
estimate = update_estimate(estimate, 10.0, 0.5)
print(estimate)
estimate = update_estimate(estimate, 0.0, 0.5)
print(estimate)
```

**Expected output**

```text
6.0
3.0
```

**Trace one input.** Starting at 2, the error to reward 10 is 8. Half of that error adds 4, giving 6. The next observed reward is 0, so half of the new error is −3 and the retained estimate becomes 3.

A successful sample raises the estimate; a later zero reward lowers it. This arithmetic exposes a retained update and sampling variation. It omits the future-state term needed by many multi-step value-learning methods.

## Think it through

1. Propose a completion rule and an intermediate feedback signal for putting a cup on a shelf. Explain a behavior that could exploit the feedback while missing the goal.
2. A learner practices only the first half of a task. What can its experience establish, and what remains untested?
3. Two methods reach 70% success after 100 and 1,000 attempts respectively. Identify a capability comparison and an acquisition-cost comparison.
4. A policy uses ground-truth simulator object coordinates during learning and evaluation. Explain why its success alone does not establish image-based control.

### Compare your reasoning

1. Completion can require the correct cup supported on the shelf after release for a specified observation period. Distance-to-cup can supply intermediate feedback. Hovering nearby while still holding the cup can earn that feedback without completing placement.

2. It can provide evidence about the practiced starts and early stages. Transport, release, later-state recovery and full-episode success remain untested; an early-stage reward curve does not establish them.

3. The observed final rates are equal in those tests. Reaching the rate after 100 rather than 1,000 attempts uses fewer collection attempts, but compare task conditions and count human help, compute and other supervision before attributing acquisition efficiency.

4. The policy received object coordinates rather than having to infer them from images. Its outcomes test control under that privileged observation interface; visual sensing and its errors were not established by the result.

## Check your understanding

1. **Is reward a correct action label?** Usually not. It evaluates an interaction under the chosen signal; the learner still needs to connect choices to future consequences.
2. **Can a useful action have negative immediate reward?** Yes. A movement cost can precede a larger later benefit. The return and horizon determine the comparison.
3. **Does a value estimate establish success probability?** Not without a definition connecting the estimated quantity to that probability and suitable validation. A return estimator and a task-success estimator need not be the same.
4. **Does “no demonstrations” mean no supervision?** No. Designed rewards, success checks, privileged state, resets and human interventions can all supply useful task information.

## Explain it in your own words

Describe an interaction-learning system by its observations, actions, reward, return, update mechanism, exploration budget and independent success rule. State exactly what changed because of experience.

## Optional deeper reading

[Gymnasium’s environment API](https://gymnasium.farama.org/api/env/) provides concrete names for rewards and episode endings. [Spinning Up’s RL concepts](https://spinningup.openai.com/en/latest/spinningup/rl_intro.html) is optional foundational terminology, not a required research-paper session.

[Original extended notes](../../chapters/05-learning-from-interaction.md) provide additional discussion. The explanation, calculations and questions above stand on their own; software exercises remain separate lab activities.
