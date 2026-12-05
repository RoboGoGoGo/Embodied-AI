# 5. Learning from Interaction

Separate actions, reward signals and task completion.

**Course:** Embodied AI Basics. **Level:** Beginner.

## What you will learn

By the end, you should be able to separate actions, reward signals and task completion.

## The idea

An agent can learn by trying actions and receiving feedback. In reinforcement learning, reward is a number supplied by the task designer. A return combines rewards across an episode. The learning algorithm tries to find behavior with higher expected return. That does not make the reward a perfect description of what a person wants.

Consider moving a block into a tray. Rewarding proximity alone may encourage hovering beside the tray. Rewarding a detected placement can still fail if a dropped object counts as placed. Write a separate task-success check based on the required final state and any important intermediate events. Exploration also has a cost: count failed attempts and resets, not only the successful episodes retained for training.

## Work it through

Policy A gets reward 9 but drops the object before the episode ends. Policy B gets reward 7 and leaves the object in the tray. Which is preferable depends on the actual task definition; the larger scalar alone does not answer it.

## Your task

Run the interaction experiment. Identify the proxy reward and the placement reward. Make a table of reward versus task success. Describe one behavior the proxy could encourage that you would not accept as a completed task.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/interaction.py
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

## Check your understanding

Can a higher training return be reported as a higher deployment success rate?

**Suggested answer.** No. They are different measurements. Evaluate the saved candidate on fresh attempts with the declared task-success rule.

## What to submit

Submit your prediction, the observed or calculated result, and an explanation of one limitation. Keep the conditions and any excluded attempts with your result. A paper-reading submission must also cite the relevant primary-source location.

## Optional deeper reading

[Original extended notes](../../chapters/05-learning-from-interaction.md). You can complete the course task without reading the research discussion.
