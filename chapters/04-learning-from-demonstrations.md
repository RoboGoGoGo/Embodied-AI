# 4. Learning from Demonstrations

You show a tabletop robot how to pick up a block. Every demonstration begins neatly aligned over it. The gripper closes, lifts, and puts the block in the tray. The learner scores well when asked to predict actions on a recording. Then the block shifts a little to the left. The robot closes on air.

What was missing from the lesson? No one ever showed it how to get back on track.

## From a trace to a policy

A demonstration records a sequence of observations and actions. At the simplest level, **behavior cloning** turns the sequence into examples of what to do given what the robot saw. Train on those examples, then put the learned policy in the loop. In a recording, the next observation comes from the demonstrator’s action. In a real rollout, it comes from the learner’s. A small mistake can send the learner somewhere its training examples never reached.

Good data has more than images and commands. Record episode boundaries, the instruction or goal, timestamps, and what eventually happened. Keep the observation paired with the action chosen from it. If you split consecutive frames from a single demonstration across training and evaluation, nearly identical views can land on both sides. Split whole episodes first. If the claim is about new scenes, hold out entire scenes.

## Teach the correction

Start with a tiny version of the grasp. The observation is the block’s horizontal offset relative to the gripper. In this toy scene it can be −1, 0, or +1, where positive means the block is to the right. One *move right* command reduces the offset by one, and one *move left* increases it by one. A *grasp* succeeds only at zero. Give the learner at most two actions. Use a nearest-example policy that copies the action from the recorded offset closest to the current one.

If the only examples say *grasp* at zero, the policy also grasps at +1. Add a labeled example of *move right* at +1 and it can move, observe zero, and grasp. No part of the grasp changed. The learner gained a correction that the clean demonstrations didn’t contain. Repeating a clean grasp gives you more examples but doesn’t teach this particular correction.

In a bigger setting, you can let the learner visit new situations and ask an expert what to do there. DAgger is an example of this idea. It adds expert labels on observations encountered under policies that increasingly use the learner’s own decisions. It requires access to an expert during data collection, so count those labels and interventions when comparing it with fixed demonstrations. [Ross, Gordon, and Bagnell, *A Reduction of Imitation Learning and Structured Prediction to No-Regret Online Learning*](https://proceedings.mlr.press/v15/ross11a.html)

## Try it on paper

Give one learner three labels at offset zero. Give another three labels too, one at zero and one at each nonzero offset. Test each at offsets −1, 0, and +1 with the same two-action budget. Which results follow immediately from the toy setup? What would you need to test before claiming that recovery training helps on a real tabletop?

The first learner passes only at zero. The second passes at all three offsets. Those are results about coverage of an enumerated toy problem. A real test would need fresh perturbations and rollouts, a comparison at matched labeling effort, and an independent check that the object was placed successfully. A plausible next step is to make the corrections vary in size, then test a size the learner never saw.

## Who has to demonstrate?

A person is one possible teacher. A program can also attempt a task and record the observations and actions it actually produced. For a block on a table, the program might find a grasp, approach, close the gripper, lift, move above the tray, and release. If the simulator executes those commands, its recording can become demonstration data for another policy.

Keep three quantities separate: programs proposed, attempts completed, and successful episodes accepted for training. A program that compiles can still miss the object. A grasp can succeed while the final placement fails. A system that retries until one placement works has used all the failed attempts too, even if its final training set contains only successes.

MimicGen starts from a small set of source demonstrations and adapts object-relative motion segments to new task instances. That is demonstration expansion. It still relies on source demonstrations and task structure. RoboTwin 2.0 uses generated expert programs, simulation feedback and structured variation for dual-arm data generation. Its published study includes downstream learning and real-world tests; those tests are separate from whether the generator can execute an expert program. Neither approach makes arbitrary tasks solvable by changing a scene description. [MimicGen project and paper](https://mimicgen.github.io/), [Chen et al., *RoboTwin 2.0*, ICML 2026](https://proceedings.mlr.press/v306/chen26j.html)

### Make the teacher's information visible

Imagine a teacher that reads the block's exact simulator pose. The learner sees only a camera image. This is a useful training arrangement, provided you declare the difference. The teacher's position estimate is not an observation the learner will receive at deployment. A learner could imitate the teacher well in a bright empty scene and still fail when another object hides the block.

Write down the information at each boundary:

| Boundary | Toy sorting example | What to check |
| --- | --- | --- |
| Teacher input | Exact object and gripper poses | Is this information available only during generation? |
| Learner input | Named camera frames and robot state | Are timestamps and camera orientation consistent? |
| Executed action | Controller displacement and gripper command | Did the recorder save what was applied after clipping? |
| Outcome | Object settled inside the tray after release | Is this measured independently of the teacher's final step? |
| Split | Training layouts and unseen evaluation conditions | Does the evaluation change more than the random seed? |

The same pose-based teacher might be excellent at collecting nominal placements and poor at recovery. Randomizing the starting block position won't show the learner how to act after a grasp slips halfway through the task. To collect those corrections, introduce a declared disturbance during execution, observe whether the teacher can recover, and retain the resulting states and actions. Record the disturbance and any privileged assistance beside the episode.

### A small data-generation experiment

Prepare two datasets with the same number of accepted episodes. In one, vary only the initial layout. In the other, reserve part of the collection budget for recoverable mid-trajectory disturbances. Count every attempted rollout, not just accepted demonstrations. Train the same learner under the same update budget, then evaluate both on untouched nominal and disturbed scenes.

If the recovery dataset takes three times as many attempts to collect, its benefit has a cost. If it improves disturbed trials but weakens nominal placements, report both. If the teacher prevents every disturbance before the learner would observe it, the extra data may contain no corrective behavior at all. Inspect a few actual observation–action traces before increasing the batch size.

## Run the demonstration lab

The [imitation lab](../labs/imitation.py) implements the nearest-example sorter from this chapter without a simulator or a machine-learning library:

```sh
python3 -B labs/imitation.py --budget 2 3
```

Both datasets contain three labels. At a two-action limit, the recovery policy succeeds at all three taught offsets, while the nominal policy succeeds only at zero. A start at −2 requires two left moves and a grasp. It therefore fails with two actions and succeeds with three. The same learned mapping can look stronger when the evaluator quietly gives it more time. Keep the action budget beside the data comparison.

## When two demonstrations are both right

Add an obstacle between the block and the tray. One person always carries the block around the left side. Another always goes right. From the same starting view, their first moves have equal forward speed and opposite sideways speeds. A model trained to minimize squared error on these two equally likely commands can do well by averaging them. The average sends the gripper straight ahead, on a path no one demonstrated.

This is a different failure from missing a recovery example. Here the demonstrations contain two valid choices. If the difference comes from a fact the learner can’t see, such as a preference in the instruction, give it that information. If either route is truly fine, a policy can instead represent several plausible ways to act and commit to one. Choosing a new route independently at every step can cause hesitation. Predicting a short sequence gives the policy a way to express a consistent choice across several actions.

Action Chunking with Transformers (ACT) learns a generative model over action sequences from teleoperated demonstrations. Diffusion Policy uses a diffusion model to produce action sequences conditioned on observations, then executes with a receding horizon. Both illustrate how a model can represent a trajectory rather than only a point estimate for the next action. Neither representation guarantees recovery if the demonstrations don’t cover the relevant situations. [Zhao et al., *Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware*](https://arxiv.org/abs/2304.13705), [Chi et al., *Diffusion Policy*](https://arxiv.org/abs/2303.04137)

### Test the data before blaming the model

Set aside two separate evaluations. In the first, a shifted block requires a correction the clean demonstrations lack. In the second, a blocker admits two valid routes. Compare nominal and recovery demonstrations at the same labeling effort. Then compare a point-action baseline with a sequence policy trained on the same data. Log recovery and route completion separately. If the sequence policy solves the obstacle but still grasps at the wrong offset, the architecture helped with one problem and the missing experience still matters for the other.

## Teach the reason for a correction

In a demonstration, you might move the gripper to the right to avoid a handle. What should the robot learn? “Move right in this image” is a faithful description of the action. “Keep the mug clear of the handle” is a hypothesis about why you did it. The second applies if the handle moves, provided the robot can find it and predict whether the mug will hit it.

OopsieRecover infers a candidate correction from annotated human interventions and checks it against the recorded segments. At deployment it locates the relevant objects, decides whether the correction applies, and ranks a finite set of trajectories proposed by a frozen policy. In one controlled test, a correction learned from one episode prevented the same targeted failure in ten new scenes after the authors deliberately steered the robot toward it. That measures prevention of a particular failure under an induced challenge, not independent success at the full task in arbitrary scenes. The authors also note that ranking cannot find a recovery if none of the sampled trajectories contains one. [Bahety et al., *OopsieRecover*, §§III–V](https://arxiv.org/abs/2611.08462v1)

Try adapting this comparison to the toy sorter. Teach the same rightward correction to two policies. At test time put the obstacle on the right in half the scenes. One policy replays the demonstrated motion. The other gets a rule that ranks candidate moves by clearance from the obstacle, regardless of side. Record whether the rule detects the problem, whether a viable alternative was offered, and whether the block arrives in the tray. An improvement in avoidance is worth reporting even if neither policy gets better at release.
