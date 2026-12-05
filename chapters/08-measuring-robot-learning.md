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

## Run the audit before trusting the headline

The [evaluation lab](../labs/evaluation.py) reconstructs the table from authored example records:

```sh
python3 -B labs/evaluation.py
```

Its output gives 16/20 overall and 6/10 under changed conditions. These records illustrate arithmetic and bookkeeping; they are not observations from a trained robot. The script also preserves the difference between repeated evaluation of one policy and independently training several policies.

Now compare a parent and an updated policy on four matched scenes:

| Scene | Parent | Updated |
| --- | --- | --- |
| A | Pass | Pass |
| B | Pass | Miss |
| C | Miss | Pass |
| D | Miss | Pass |

The update gains one success overall. The paired record tells us more: two scenes improve, one regresses, and one is unchanged. That regression may matter if scene B requires a skill the robot must retain. Save the scene identity so someone can inspect that particular loss. Four selected scenes still cannot establish how frequently the regression occurs elsewhere.

### A reset failure belongs somewhere

Schedule ten attempts. One reset fails before the robot acts, and six of the remaining nine complete the task. The result is 6/10 under a protocol that scores every scheduled attempt. It is 6/9 task successes plus 1/10 reset failures under a protocol that separates execution eligibility from infrastructure availability. Both can be informative if declared in advance. Quietly deleting the failed reset makes the experiment harder to interpret and impossible to pair faithfully with another method.

This lab chooses the first convention: a reset error remains an unsuccessful scheduled attempt, with its reason reported separately. It rejects duplicate trial identities and refuses a paired comparison if one side is missing a scheduled attempt. That does not force every benchmark to choose the same denominator. It makes this experiment's denominator explicit.

Missing evidence also needs its own value. If a camera loses sight of the block, you may know the task finished while being unable to tell whether it was dropped. Do not turn “drop unobserved” into “no drop.” The lab stores that uncertainty separately from both true and false event labels.

## Keep training runs and test trials separate

Imagine you train the same sorter three times. On the same ten held-out scenes, the resulting policies pass nine, six, and three trials. The pooled count of 18 successes out of 30 trials hides a fact you’ll care about if you train the model again. One training run produced a much weaker policy than the others. These are ten tests of each of three training runs, not 30 independent retrainings. If you repeat scenes across policies, keep the pairing when computing differences. Don’t treat views or frames from a single rollout as independent task outcomes.

Agarwal and colleagues studied how a few training runs can make aggregate deep RL comparisons unstable. They propose reporting interval estimates and performance profiles, which show how often results reach different performance levels. The lesson for our small example comes before choosing a statistic. Write down what you are repeating. If you can afford only one training run, you can report its behavior across scenes. You can’t tell how reliably the training procedure produces another policy like it. [Agarwal et al., *Deep Reinforcement Learning at the Edge of the Statistical Precipice*](https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html)

## Make comparisons someone else can rerun

Write the claim and protocol while there is still a chance your favorite method will lose. For “recovery examples improve sorting under block shifts,” record how the shifts are generated, which ones are held out, how many labels each method receives, and what counts as a completed sort. Match starting scenarios across policies. Then keep each rollout’s condition, training run, checkpoint, final outcome, and failure stage with the trace. If one reset fails before a command is sent, record that as a reset failure instead of silently dropping it from the file. Whether it enters the main task score follows the declared protocol.

There is precedent for building a benchmark around *what* transfers instead of reporting only a broad success score. LIBERO provides multiple simulation task suites and studies factors such as the type of knowledge transferred and the order in which tasks are learned. A suite can organize a question well without answering every broader question about real robots. For example, evaluating in new simulated layouts is not the same test as replacing the camera on physical hardware. [Liu et al., *LIBERO*](https://papers.neurips.cc/paper_files/paper/2023/hash/8c3c666820ea055a77726d66fc7d447f-Abstract-Datasets_and_Benchmarks.html)

## Keep success and quality side by side

Two sorters both put the block in the right tray. One places it cleanly. The other drops it on the table, then grasps and places it on a second attempt. The same binary result is correct for a task that only checks the final placement, but it hides a retry that matters if the object is fragile.

RoboGrade supplies a useful example of a broader scoring scheme. It annotates video for completion, progress, harmful events, retries, and whether a failed state can be recovered. Its composite score makes the tradeoffs explicit, but the authors found that vision-language judges that recognized completion comparatively well still struggled to identify severe events and repeated retries. The video-evaluation protocol also has limited access to things like hidden contact forces. If you care about a force limit or the consequences of a drop, keep that measurement independent of what a video judge thinks it saw. [Navasardyan et al., *RoboGrade*, §§3–7](https://arxiv.org/abs/2611.40931v1)

Try writing two public results for the sorter. Report a task-completion rate under the original success rule. Next to it, report the rate of completion without a drop, and state what counts as a drop and how you observed it. Keep “uncertain” separate from “no event.” Readers can then decide whether a method that retries more often is actually better for their use, without having to reverse-engineer a single weighted score.
