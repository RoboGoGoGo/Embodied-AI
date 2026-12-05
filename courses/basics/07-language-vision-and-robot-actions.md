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

## Check your understanding

What observation would distinguish a finished placement from an executed place command?

**Suggested answer.** Inspect the intended object’s final relation to the target and relevant grasp/drop state. A completed action call alone cannot establish those facts.

## What to submit

Submit your prediction, the observed or calculated result, and an explanation of one limitation. Keep the conditions and any excluded attempts with your result. A paper-reading submission must also cite the relevant primary-source location.

## Optional deeper reading

[Original extended notes](../../chapters/07-language-vision-and-robot-actions.md). You can complete the course task without reading the research discussion.
