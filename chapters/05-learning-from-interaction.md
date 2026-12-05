# 5. Learning from Interaction

The sorter has discovered a wonderful trick. It brings its gripper close to the block and leaves it there. The score climbs on every step. The block never moves.

Nobody demonstrated that behavior. The robot found it by trying things and getting scored. The problem is not that it failed to optimize the score. The problem is that the score rewarded something easier than sorting.

## What the learner gets back

In a typical reinforcement-learning setup, the robot acts, the environment changes, and the learner receives a numerical **reward**. A run from reset to completion, failure, or a time limit is an **episode**. The **return** summarizes rewards over a run or a portion of it. Here we’ll just add them up. In other setups, rewards farther in the future may be discounted. The learning algorithm uses experience to make actions with better expected return more likely, directly or indirectly. [Sutton and Barto, *Reinforcement Learning*, Chapter 3](https://web.stanford.edu/class/psych209/Readings/SuttonBartoIPRLBook2ndEd.pdf#page=67)

A reward is an input to learning. A success criterion tells an evaluator whether the task was done. You may choose to align them closely, but don’t mistake one for the other. A proximity reward can be calculated every step, even in a rollout that accomplishes nothing. Conversely, a reward that triggers only on successful placement cannot guide the learner toward a grasp if it has never managed one.

## Two scores for the same trajectories

Allow up to six actions in our toy sorter. Compare an episode that ends after release in the correct tray with one in which the gripper hovers until timeout. The first candidate reward gives one point per step ending near the block’s original location. The second awards one point once, only for verified placement.

| Rollout | Steps spent near the original block location | Proximity return | Placement return | Task outcome |
| --- | ---: | ---: | ---: | --- |
| Approach, grasp, carry, release | 2 | 2 | 1 | Pass |
| Hover near the block until timeout | 6 | 6 | 0 | Miss |

Proximity gives a frequent signal, but this version ranks the miss first. Placement ranks the two outcomes as intended, but now the learner gets a zero for every failed attempt. Suppose it does achieve a placement. Which of its earlier actions made that possible? Exploring enough to see a success and assigning credit to the actions that contributed are separate problems.

## Try it on paper

Combine the two scores by giving one point per near step and a bonus for placement. What is the smallest whole-number bonus that makes the successful rollout strictly better than hovering in this example? Could you now claim the reward is well designed?

Five points gives `2 + 5 = 7`, which beats six. It tells us only that the change fixes this pair of trajectories. A third rollout might spend five steps hovering and then complete the task, beating a more efficient placement. Test the actual goal separately. For a simulation experiment, give competing learners the same interaction budget, retain their timeouts, and compare against a simple hand-written sorter and a random policy. A learner with no demonstrations still has supervision if the simulator supplies rewards.
