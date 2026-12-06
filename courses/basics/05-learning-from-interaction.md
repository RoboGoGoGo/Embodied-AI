# 5. Learning from Interaction

Separate actions, reward signals and task completion.

**Course:** Embodied AI Basics. **Format:** Illustrated reading.

## What you will learn

By the end, you should be able to separate actions, reward signals and task completion.

## The idea

A robot can learn from interaction: it acts, observes the consequence and receives a feedback signal. In reinforcement learning, **reward** is a number associated with an interaction. **Return** combines rewards over a sequence of interactions. A learning method updates behavior using this experience.

![Left: the block is still held above the tray. Right: the block is supported inside the tray and the gripper has released it.](../../assets/basics/05-reward-and-goal.webp)

*Left: the block is still held above the tray. Right: the block is supported inside the tray and the gripper has released it. AI-generated illustration.*

The reward is designed or supplied by a system. It is not automatically the same thing as a human’s intention. Rewarding a hand for getting close to a tray may encourage hovering near it while still holding the object. Rewarding only a final placement may give little guidance about which earlier movement was useful.

**Exploration** means trying actions to gather useful experience. **Evaluation** asks how a selected policy performs under declared conditions. Count the cost of exploration, including resets and failed attempts. A successful evaluated attempt does not reveal how much experience was needed to obtain that policy.

The two panels show why task success needs an explicit definition. For a simple placement, useful questions include: Is the intended block inside the tray? Is it supported? Has the hand released it? Are any unacceptable events part of the task definition?

## Work it through

Suppose policy A receives reward 9 but drops the block before the attempt ends. Policy B receives reward 7 and leaves the block supported in the tray. If the required goal is a supported placement without dropping, B satisfies that goal and A does not.

The larger reward cannot settle the comparison by itself. It may instead reveal that the reward encourages behavior that differs from the intended goal. These are invented examples for reasoning, not measured robot results.

## Think it through

For “put a cup on a shelf,” propose a helpful feedback signal and a separate completion rule. Describe one way the feedback could be high while the task remains unfinished.

## Check your understanding

Is choosing the better of two hand-written programs already reinforcement learning?

**Suggested answer.** No. A learning claim needs an update mechanism that uses experience. Comparing programs is evaluation unless a learning process is actually involved.

## Explain it in your own words

Explain reward, return, exploration and success using one placement task.

## Optional deeper reading

[Original extended notes](../../chapters/05-learning-from-interaction.md) expand the discussion. This lesson’s explanation and questions stand on their own.
