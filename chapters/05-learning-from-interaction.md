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

## Watch a learner optimize the wrong thing

The [interaction lab](../labs/interaction.py) turns the six-action sorter into a small finite-state environment. The learner sees its current state and how many actions remain. It can approach, hover, grasp, carry, wait and release where those actions are defined. The environment supplies the next state and the selected reward. A tabular Q-learning update estimates the return of a state–action choice; exploration sometimes chooses another legal action.

```sh
python3 -B labs/interaction.py
```

The two conditions use the same action interface, twelve training seeds and the same maximum training episodes. Only the reward changes. At each checkpoint, evaluate the greedy policy without exploration or updates. A lucky exploratory release during training is not a successful evaluation policy.

| Training episodes per seed | Greedy placement under proximity reward | Greedy placement under completion reward |
| --- | ---: | ---: |
| 0 | 0/12 | 0/12 |
| 60 | 0/12 | 3/12 |
| 120 | 0/12 | 6/12 |
| 180 | 0/12 | 9/12 |
| 240 | 0/12 | 10/12 |

These are the lab's deterministic seeded results in an authored state machine. A policy either places or fails from its single starting state; the twelve outcomes at a checkpoint come from twelve independently seeded learning runs. They are not twelve new scenes. The proximity-trained policies earn a return of six while failing to place. The completion-trained policies that fail contribute zero to both their greedy return and task success.

There are useful limits here. The environment already exposes symbolic progress states, permits only a few sensible actions, and assumes grasping works when requested from the right state. It removes perception and contact uncertainty. Learning in this world demonstrates the effect of an objective and exploration on a small decision problem, not acquisition of a real grasp from pixels. Training episodes are equal in number but may end at different times; compare actual transitions too before claiming an interaction-efficiency gain. Try reducing the exploration probability and predict which condition loses its rare successful training paths first.

## Make a failed attempt useful

Suppose the task is to slide a block to a marked location. The learner aims for the right end of the tray, but stops the block in the center. For the original goal, the episode failed. For a goal of moving the block to the center, the very same actions would have succeeded.

**Hindsight Experience Replay** (HER) uses this idea to train a goal-conditioned policy. In replay, it can substitute a goal achieved later in the recorded episode for the intended goal and recompute the goal-dependent rewards. The learner still trains from the actual observations and actions. That works here because the goal tells the robot what to achieve without changing the physics of the move. The original evaluation remains a miss. This kind of relabeling needs observable achieved goals and a way to score them from the recorded trajectory. It doesn’t manufacture experience of a skill the robot never attempted. [Andrychowicz et al., *Hindsight Experience Replay*](https://arxiv.org/abs/1707.01495)

An off-policy learner can update from stored transitions even if a different version of the policy collected them. Soft Actor-Critic (SAC) is one such method for continuous control. Its actor-critic design uses a learned estimate of future return to train an action policy, and its objective rewards both return and policy entropy. That can encourage varied actions, but variety alone doesn’t tell the robot where informative experience is. Relabeling and better exploration address different parts of the problem. [Haarnoja et al., *Soft Actor-Critic*](https://proceedings.mlr.press/v80/haarnoja18b.html)

### A fair first learning experiment

Start with a small set of reachable block destinations. Use the same observations, action limits, training interactions, and target goals for two versions of a learner, one with relabeling and one without. If relabeling adds training examples per recorded transition, keep the number of optimizer updates comparable or report the extra compute. Plot independently evaluated success against **new environment interactions**, not the number of replay samples consumed. Count how often the learner moves the block, reaches a substitute goal, and reaches the assigned goal. If it learns to slide toward nearby goals but never reaches the requested one, report that distinction. A replay buffer full of informative data can be progress without producing task competence yet.

## Compare attempts at the same goal

Hindsight replay changes the training goal to make a failed attempt useful. LoopEngine keeps the original goal and compares several attempts from the same deployment condition. It first learns to repeat actions from successes, then uses a second update based on how each attempt’s binary outcome compares with other attempts in its group. It also uses results from the preceding round as a reference, so a group of identical current outcomes can still carry information. The update trains the action expert of an existing policy. It does not need a separate learned model to score whether a rollout looked promising. [Jia et al., *LoopEngine*, §§3.1–3.3](https://arxiv.org/abs/2612.06147v1)

Imagine three attempts on the same tray placement with outcomes `1, 0, 1`. If you use the mean of just the other two outcomes as the reference, the middle attempt gets `0 − 1 = −1`. The two successes each get `1 − 0.5 = +0.5`. This is the within-round part of the comparison, simplified to one score per attempt. It tells us which attempts fared better in the same condition. It doesn’t identify the exact frame where the failed attempt went wrong.

For an experiment, compare success-only updates with success-plus-relative updates using the same starting checkpoint, rollout groups, evaluator, and comparable training budgets. Report whether the robot had usable successes to begin with. If all attempts fail from every state and earlier rounds offer no successes either, a comparison of task outcomes can’t identify a better action. This is a method for extracting more from the deployment traces of an existing policy, not evidence that binary outcomes alone suffice to acquire arbitrary skills from scratch.
