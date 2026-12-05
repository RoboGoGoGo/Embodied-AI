# 8. Measuring Robot Learning

A report says the rover succeeds in 80 percent of trials. If all you want is a headline, you can stop there. If you’re deciding whether to take that rover to a new room, you need to know where it failed, what it got to see, and how the trials were chosen.

A single score is an answer to a particular experiment. Before you can use the score, you need to know the question.

## Decide what success means before the run

For our rover, we can check whether it ends within 2 cm of the marker in at most five movement commands. The evaluator determines the gap independently of the range reading available to the controller. A tabletop experiment could require the correct object to come to rest wholly inside the requested tray, with the gripper released, within a time limit. A successful grasp is useful diagnostic evidence there, but it is not a successful sort.

Declare which conditions you’ll use to design or tune the system and which ones it won’t see until evaluation. A new starting position on a familiar floor is a fresh trial. It is not a new floor. If you tune on a supposedly held-out camera angle after seeing it fail, move that condition to development and find a fresh one for the next evaluation.

## Find the experiment inside the number

Here is a hypothetical report behind the rover’s 80 percent.

| Condition | Status | Successes |
| --- | --- | ---: |
| Familiar floor, fresh starts | Floor used to tune controller | 10 of 10 |
| Different floor, same sensor | Held out | 4 of 5 |
| Familiar floor, altered sensor | Held out | 2 of 5 |

The pooled result is 16 of 20. Across the held-out conditions in this example it’s 6 of 10, and those two kinds of change behave differently. Now imagine a second controller with the same overall score but whose misses are mostly on the new floor. Which controller would you take to a new room? Without the breakdown, you can’t tell whether the headline hides a weakness that matters to your decision. Five trials per changed condition are also too few for a precise estimate. Report the counts and, for larger studies, uncertainty at the level where runs are genuinely independent.

## Try it on paper

Rewrite “The robot learned to generalize with 80 percent success” using only the table. Then list the minimum additional comparisons you’d need to argue that learning caused an improvement.

One accurate summary is “This controller passed 16 of 20 trials, including 6 of 10 under held-out conditions.” The table alone doesn’t say it learned at all. To test that, compare the learned controller with its frozen pre-learning version on the same evaluation scenarios. Repeat training with independent seeds when training can vary, and keep the evaluation data separate from selection. If you claim a particular memory or adaptation mechanism made the difference, compare with that mechanism removed while keeping the resource budget comparable. Count the interactions, demonstrations, human interventions, and compute that each method used. Save traces of failures as well as successes, so a missed marker can be diagnosed rather than left as a number in a table.
