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
