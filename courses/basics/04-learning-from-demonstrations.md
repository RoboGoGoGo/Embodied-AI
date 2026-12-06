# 4. Learning from Demonstrations

Explain what examples teach and why recovery examples matter.

**Course:** Embodied AI Basics. **Format:** Illustrated reading.

## What you will learn

By the end, you should be able to explain what examples teach and why recovery examples matter.

## The idea

A demonstration shows a robot a situation and an action selected by a teacher. The teacher could be a person, another controller or a task program. The resulting data can include images, joint readings, actions and outcomes over time.

![An operator teleoperates a robot arm through a separate controller while camera observations and robot actions are recorded.](../../assets/basics/04-example-coverage.webp)

*An operator teleoperates a robot arm through a separate controller while camera observations and robot actions are recorded. AI-generated illustration.*

## Collecting demonstrations through teleoperation

In **teleoperation**, a person commands the task robot through a separate interface. A leader arm, a motion controller or a keyboard can supply the operator’s input. The operator observes the scene and chooses movements while cameras and robot sensors provide observations. A recording system keeps observations and actions together as an episode.

For example, the operator uses the controller to move the robot’s gripper toward the red block, closes the robot’s gripper, then carries the block to the blue tray. The useful teaching record is the sequence of observations and actions, including corrections when a movement misses its target. It is more than a video of the final successful placement.

Teleoperation collects a teacher’s actions. Training a policy to reproduce suitable actions from observations is a separate step; completing a task under remote control does not by itself mean that the robot learned it.

**Behavior cloning** learns an action rule from these examples. It is similar to learning from worked examples: the learner needs examples relevant to the situations it will encounter. A small movement error changes the next observation, so an initially minor mistake can lead into unfamiliar states.

The image shows teleoperated data collection. A centred block and a closing action can explain an ideal grasp. If the block is shifted left, repeating that same action can close on empty space. A recovery demonstration supplies a correction before closing. Its value comes from the situation and response it adds, rather than from merely being one more row of data.

A learned policy may imitate a teacher without understanding the teacher’s intention in the way a person would. Evaluate what it actually does on new situations. Examples also have a cost: count human interventions, labels and unsuccessful attempts when comparing methods.

## Work it through

Compare two equally sized teaching sets. Set A contains three centred examples that all say “close.” Set B contains one left-offset correction, one centred close and one right-offset correction.

The sets have the same number of examples but cover different situations. A nearest-example rule trained on A has no demonstrated correction for either side. B gives it evidence about both directions, though that still does not establish recovery from a much larger displacement.

## Think it through

Write three observation–action examples for a robot handing over a cup: an ideal approach, an overshoot and a correction. Identify what a teacher must observe to label each action.

## Check your understanding

If a policy improves after receiving ten extra demonstrations, did the choice of examples alone cause the improvement?

**Suggested answer.** Not necessarily. Both the amount and the coverage of data changed. Compare equal data budgets or state both differences.

## Explain it in your own words

Explain the distinction between repeating an ideal example and adding a recovery example.

## Optional deeper reading

[Original extended notes](../../chapters/04-learning-from-demonstrations.md) expand the discussion. This lesson’s explanation and questions stand on their own.

For a concrete collection workflow, see [LeRobot’s imitation-learning guide](https://huggingface.co/docs/lerobot/il_robots), which covers teleoperation, camera observations, episode recording and subsequent policy training.
