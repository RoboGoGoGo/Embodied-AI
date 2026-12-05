# 10. Can a Robot Learn to Improve?

The sorter keeps missing its grasp when the block is nudged. You add recovery examples and train again. Now it catches some of those shifts. That is a useful improvement. But the next time the robot fails at something unfamiliar, who figures out which experience to collect? If the answer is still you, the robot may have learned a skill without getting any better at how it learns.

This is where we draw a second loop. In the first, the robot senses and acts. In the second, a system examines outcomes, chooses an experiment, updates a candidate, and evaluates the change. It can keep a useful candidate, reject a worse one, or change how it chooses the next experiment. The scientific question is whether a retained change makes *later learning* more effective.

## Change the procedure, not just the policy

Suppose an ordinary training routine always collects more nominal grasps. A different routine reads failure traces and can decide to collect corrections near the states where grasps tend to fail. On the nudge problem, it might retain a rule such as “when the success rate drops after a disturbance, spend part of the budget near recoverable off-path states.” That rule changes data collection in a later task. Saving a better grasp checkpoint does not, by itself, change how the system gathers data.

There are several ways to prepare a learner for future tasks. One line of meta-learning trains the initial model parameters so a few updates on a new task are useful. The proposal here changes a different thing, the rule for selecting experience. In either case, you need a test on later tasks that weren’t used to make the change. [Finn, Abbeel, and Levine, *Model-Agnostic Meta-Learning*](https://proceedings.mlr.press/v70/finn17a.html)

## Design a comparison the idea can lose

Give each method the same starting skill and held-out failure conditions. Keep a **frozen policy** to measure what already works without updates. Compare two learners under the same budget. A **fixed procedure** follows a predeclared recipe, such as a uniform mix of trials across permitted conditions. A **revisable procedure** can alter where it gathers experience based on evidence from earlier tasks. Give both learners access to the same kinds of traces, interventions, and compute. Count the earlier development budget too. Otherwise, better later performance could come from extra experience rather than a better rule for choosing it.

Start with the nudged grasp during development. For a later test, use a different task with its own recoverable errors, such as inserting a block into a new bin layout without scraping an edge. Decide in advance what counts as a successful insertion and which starting states are held out. Record both the success reached at a fixed budget and how many interactions each system needed to reach a target level. Retest the original grasp so you can see any tradeoff in what the new system retained.

## Try it on paper

Each learner gets 12 attempts in the later task. Write an experience-selection rule for the fixed procedure and a rule that the revisable procedure might have retained. State what evidence would persuade you that the revision helped. If both reach the same score in the same number of attempts, the result does not favor the revision. If the revisable learner wins only when it gets more expert corrections, the comparison hasn’t isolated the rule. And if its later gains come with a large loss of old skills, report both changes.

No result on this small task would establish open-ended self-improvement. It could establish a valuable, narrower fact. A particular change to how the system learns helped it acquire a new skill from limited experience, under conditions it did not use to design that change. That is the kind of result worth trying to repeat across other tasks and robots.

## Choose a task that teaches something

Easy trials can repeat a skill the sorter already has. At the other extreme, a blocked tray may admit no valid placement. A useful curriculum needs a way to tell a hard but solvable task from an impossible one. In PAIRED, an environment generator is rewarded for creating settings where an antagonist can achieve greater return than the learner. The performance gap encourages challenges that one policy can solve but the learner hasn’t mastered. It is a proxy for usefulness, not a ground-truth measure of what the learner needs. The paper studies zero-shot transfer in its tested settings. It does not establish that a real robot can invent a better learning procedure for itself. [Dennis et al., *Emergent Complexity and Zero-shot Transfer via Unsupervised Environment Design*](https://arxiv.org/abs/2012.02096)

Translate the principle to our sorter without copying the algorithm. Use an independent teacher to test whether a proposed recovery is feasible under the robot’s action limits. Ask the learner to choose among feasible disturbances within a declared budget. Then compare what it selects with a fixed curriculum at the same difficulty range and cost. Otherwise, a result might show that someone removed impossible tasks for one condition, not that the selector made better use of its experience.

## Preserve the rule and see what survives

Suppose the system changes its selector after the nudge task and uses it during bin insertion. We want to know whether the **selector** is responsible for any gain. Save the original and revised selector, the parent policy, and the traces used to make the revision. Start two fresh candidates from the same parent on the later task. Switch only which selector chooses the training trials. Let the evaluator use the same unseen starting conditions for both candidates. A policy checkpoint that was accidentally carried over from an earlier run could otherwise masquerade as a better selector.

There are two useful comparisons here. First, ask whether the whole revisable procedure is worth its cost, including the work required to discover the new rule. Second, ask whether the saved rule helps later runs when the rest of the learner is held fixed. The first comparison tests a workflow. The second tests what the workflow produced. Keep the previous policy and selector available if the candidate fails the independent test or drops an earlier skill. A rejected change is part of the evidence about how well the improvement loop works, not a result to discard.

## Run a bounded improvement experiment

We can test the saved-rule comparison without a robot or a large model. Return to the rover's motion model from Chapter 6. It estimates a coefficient from commanded motion and measured displacement. A **data-selection rule** chooses the size of calibration commands. A **task model** is the coefficient fitted from the resulting measurements. Retaining the first is different from retaining the second.

The [improvement lab](../labs/improvement.py) offers two rules. One uses a command of 0.1 for each probe; the other uses 1.0. Each candidate gets three probes. Their displacement readings contain the same bounded additive noise. Because the model divides displacement by command magnitude, a small command can amplify that measurement error when estimating gain. A larger command can help on this particular constant-gain model, provided that move is permitted and still follows the model.

```sh
python3 -B labs/improvement.py
```

### Discover on one set of conditions

Development uses gains of 14 and 26 cm per full command, eight measurement-noise seeds, both candidate rules and three calibration moves per candidate. That costs `2 × 8 × 2 × 3 = 96` calibration moves. The comparison also uses 96 development evaluation moves. Choose the rule with the higher development task-completion rate, breaking ties in the declared candidate order. Then freeze that rule.

This is a small empirical choice from a menu written by the author. The system does not invent arbitrary Python code or redesign the learner. The development outcome decides which of two collection rules to retain. That is enough to test a narrow claim about reusing an experience-selection choice.

```mermaid
flowchart LR
    D[Development conditions] --> C[Compare two probe rules]
    C --> R[Freeze selected rule]
    P[Fresh parent model] --> L[Fit on three later probes]
    R --> L
    L --> E[Independent later evaluation]
    F[Fixed probe rule] --> B[Separate fresh parent and three probes]
    B --> E
```

### Reset what is not supposed to transfer

Later evaluation uses gains of 12, 16, 24 and 28. None occurs in development. For each gain and each of twelve fresh noise seeds, create a new candidate from the same parent estimate of 20. Fit it from three new probes, then test one-command moves from gaps of 6, 8 and 10 cm. Success means ending within 0.5 cm. Evaluation gets exact physical displacement; the fitter receives noisy measurements. Evaluation moves do not update the candidate.

The retained object is only the rule selecting probe size. No target coefficient, demonstration or later evaluation outcome is carried from one candidate to the next. The paired fixed-rule and selected-rule candidates receive the same measurement-noise seed and the same evaluation starts. Each condition uses 144 later calibration moves and 144 evaluation moves.

With the lab's declared seeds, the output is:

| Later condition | Successful evaluation moves | Later calibration moves |
| --- | ---: | ---: |
| Frozen parent, no adaptation | 0/144 | 0 |
| Fixed small-probe rule | 25/144 | 144 |
| Rule selected during development | 122/144 | 144 |

There are 48 fitted candidates per adapting method, each evaluated at three starting gaps. The 144 outcomes are not 144 independent retrainings. The counts are reproducible results of this authored arithmetic model, not measured robot performance or a replication of a cited paper.

### Count discovery as well as use

The saved large-probe rule helps later fits under a matched later interaction budget. The workflow that found it also spent 96 extra development calibration moves and 96 extra evaluation moves. Across this later batch, its calibration total is 240 moves rather than the fixed rule's 144. Do not label it cheaper overall merely because its later candidates use their probes better.

This experiment answers a conditional question: does a previously selected collection rule help when reused on untouched gains within this model family? It does not establish a better general improvement system. The model family, the two candidate rules and the success tolerance were supplied by the author. Comparing several rule menus after seeing the later results would turn those results into development evidence.

### Make the retained rule fail

The final test changes a hidden assumption. A new actuator has gain 30 for small commands but its travel saturates at 12 cm in one command. With noise disabled, a small probe still estimates gain 30. A full probe observes only 12 cm and fits gain 12. That latter model then asks for too much motion when closing a 6–10 cm gap. The small-probe rule passes all three trials; the selected large-probe rule passes none.

The commands remain legal. What changed is the relationship between command and displacement. A rule that reduced measurement error during development now collects systematically misleading data for the low-command behavior used at evaluation. The counterexample is part of the lab's result. More later data drawn with the same full probe would not remove this model mismatch.

A stronger next experiment would let the learner test whether one coefficient is adequate, while charging both methods for those additional probes. Freeze that revised procedure before testing another actuator family. Keep the saturating actuator as development after using it to design the revision, and find a genuinely new condition for the next test. This is how a failed improvement claim can suggest the next experiment without quietly becoming evidence for it.

## Two meanings of recursive improvement

LoopEngine is a concrete example of **recursive policy improvement**. The updated robot policy becomes the collector for the next round, but the prescribed post-training procedure is applied again. In one PiPER multitask comparison under changed object placements, Long-WAM went from 43.8% to 57.5% mean success across four tasks, while the Nest Dolls task stayed at 0%. Both the higher average and the unsolved task matter. It is not evidence of a revised learning rule that helps later learners acquire different skills. [Jia et al., *LoopEngine*, §§3.3, 4.4 and Appendix D, Table 11](https://arxiv.org/abs/2612.06147v1)

RoboDoctor instead keeps the model weights fixed and changes how the deployed system allocates control, intervenes, and reuses recorded lessons from earlier attempts. That targets a different part of the loop. The paper presents simulation cases of revised behavior, while noting that retrospective selection and differing run histories prevent a causal estimate of the benefit of persistent experience. It proposes comparing persistent and reset experience with matched configurations and interaction budgets. “Training-free” also doesn’t mean cost-free. Inference, policy calls, and interaction still count. [Yu et al., *RoboDoctor*, §§3, 5–6](https://arxiv.org/abs/2610.35604v1)

Taken together, the two studies suggest a sharper test for the book’s sorter. First verify that repeated post-training with a fixed recipe improves its current policy. Separately, compare a saved experience-selection rule with a reset or fixed selector, starting from the same parent on a new task. Measure the cost of discovering the rule and the cost of using it. If the new selector doesn’t change how fast the robot learns the new task, report the policy gain without claiming that the learner got better at learning.
