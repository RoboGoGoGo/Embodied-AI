# 3. Bodies, Commands, and Contact

Read units and coordinate frames before issuing a command.

**Course:** Embodied AI Basics. **Level:** Beginner.

## What you will learn

By the end, you should be able to read units and coordinate frames before issuing a command.

## The idea

“Move right” is incomplete. Right relative to the camera, the table or the robot base? A position also needs units. A number meaning centimeters is very different from a number meaning meters. A controller contract describes the command representation, reference frame, update rate and limits.

Robots have reachable regions and joint limits. An object may be visible but unreachable. Contact adds another distinction: requesting a gripper position does not guarantee that an object was grasped. A gripper can close beside a block, collide with a tray or lose an object while moving. Separate requested action, executed movement and measured outcome. A simulated skill should be checked in the simulator’s physics before its result is described as a successful manipulation.

## Work it through

A target of x = 0.30 in meters equals 30 cm. A camera shifted 10 cm changes its reported coordinates even when the block has not moved in the table frame. Draw both frames and label the transform you would need.

## Your task

In the programmable workcell, reach for the red block, pick it, place it in the blue tray and push the green block to its zone. Inspect each skill’s preconditions. Export the program. The browser sketch is a teaching environment; native replay is a separate test.

An editable **workcell** browser lab is available with this lesson on the website. Run the starter, change one behavior, and inspect a trace before using the reference solution.

## Check your understanding

Is “the gripper closed” a sufficient success condition for picking?

**Suggested answer.** No. Check that the intended object is held and remains controlled during the required movement. A command-completion flag is not an object-state measurement.

## What to submit

Submit your prediction, the observed or calculated result, and an explanation of one limitation. Keep the conditions and any excluded attempts with your result. A paper-reading submission must also cite the relevant primary-source location.

## Optional deeper reading

[Original extended notes](../../chapters/03-bodies-commands-and-contact.md). You can complete the course task without reading the research discussion.
