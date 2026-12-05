# 2. Sequence Policies and Action Interfaces

Analyze action chunks, replanning and controller compatibility.

**Course:** Embodied AI Advanced. **Level:** Advanced.

## What you will learn

By the end, you should be able to analyze action chunks, replanning and controller compatibility.

## The idea

A policy can predict a sequence of actions instead of one command. Executing a longer chunk reduces decision frequency but commits the robot before it incorporates new observations. Chunk length, controller rate and execution horizon jointly determine that tradeoff.

Diffusion and flow-based policies are ways to represent action distributions; they do not define action units or robot compatibility. Examine the observation window, output representation, normalization, execution horizon and runtime cost separately. A successful paper result applies to the tested training data and interfaces, not to every robot that can load the weights.

## Work it through

At a 20 Hz controller, executing ten predicted commands before replanning means a half-second commitment. A newly obstructed path during that interval requires an independent interruption policy if the task demands a faster response.

## Your task

Write an interface review for a sequence policy. Specify a fixed-frequency observation stream, chunk length, execution horizon and intervention rule. Compare one-action replanning with chunk execution under the same latency model. Use Diffusion Policy as the primary reading.

## Check your understanding

Why is a valid action tensor insufficient for deployment?

**Suggested answer.** Its semantics, scale, reference frame, rate and actuator conventions still need to match the native controller.

## What to submit

Submit your prediction, the observed or calculated result, and an explanation of one limitation. Keep the conditions and any excluded attempts with your result. A paper-reading submission must also cite the relevant primary-source location.
