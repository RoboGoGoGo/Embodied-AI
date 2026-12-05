# 7. Language, Vision, and Robot Actions

Turn an instruction into observable object-state goals.

**Course:** Embodied AI Basics. **Level:** Beginner.

## What you will learn

By the end, you should be able to turn an instruction into observable object-state goals.

## The idea

A language instruction expresses a task, but execution needs objects, relations and feasible actions. “Put the red block in the blue tray” requires identifying the red block, locating the tray, planning an achievable movement and checking the final relationship. Answering a question about the instruction is not the same as carrying it out.

A vision-language-action model connects visual or other observations and language to action outputs. It still needs a compatible robot interface. Camera layouts, action units, controller rate and gripper conventions matter. A larger model does not erase these contracts. For a first exercise, use symbolic object names and explicit skills so that grounding and execution can be inspected separately.

## Work it through

The instruction asks for both a red-block placement and a green-block push. A program that completes only the placement has understood part of the request but has not satisfied the conjunction of goals.

## Your task

Use the workcell lab. Write the required final relation for each object before coding. Run an incomplete program, identify the missing goal, then repair it. Explain why checking both goals is better than checking that four commands ran.

An editable **workcell** browser lab is available with this lesson on the website. Run the starter, change one behavior, and inspect a trace before using the reference solution.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=sorting). No install or account is required. Run the starter before changing it; **translate “red on red, blue on blue” into two final-state predicates. Complete both without undoing the first.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. Both object positions and a note about instruction grounding.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

What observation would distinguish a finished placement from an executed place command?

**Suggested answer.** Inspect the intended object’s final relation to the target and relevant grasp/drop state. A completed action call alone cannot establish those facts.

## What to submit

Both object positions and a note about instruction grounding. Include conditions, prediction, result and one limitation; retain excluded attempts.

## Optional deeper reading

[Original extended notes](../../chapters/07-language-vision-and-robot-actions.md). You can complete the course task without reading the research discussion.
