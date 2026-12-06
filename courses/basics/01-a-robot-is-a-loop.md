# 1. A Robot Is a Loop

Identify observations, actions, goals and feedback.

**Course:** Embodied AI Basics. **Format:** Illustrated reading.

## What you will learn

By the end, you should be able to identify observations, actions, goals and feedback.

## The idea

A robot does something in the physical world and senses what happens. That makes its intelligence **embodied**: the body, its surroundings and the consequences of movement matter. A robot sorting a cupboard needs more than the right answer to a question. Its hand must reach a real object, make contact and leave it in the right place.

![A robot arm reaches toward a red block while wrist and overhead cameras observe the workspace. New observations can reveal the effect of a movement.](../../assets/basics/01-feedback-loop.webp)

*A robot arm reaches toward a red block while wrist and overhead cameras observe the workspace. New observations can reveal the effect of a movement. AI-generated illustration.*

Four terms describe the loop illustrated by the workcell:

| Term | Meaning | Example |
| --- | --- | --- |
| Observation | Information available to the robot | A camera image of a red block |
| Policy | A rule for choosing an action | Move the hand toward the estimated block position |
| Action | A command sent to the body | Move the arm or close the fingers |
| Feedback | New information after acting | The block is closer, held, or still on the table |

The **goal** describes the desired outcome, such as a block resting in a tray. It is different from a command. “Close the fingers” requests a movement; it does not prove that the block was picked up.

A policy can be hand-written or learned. A fixed rule that reads the gap again and corrects the next move already uses feedback. **Learning** requires a retained change based on experience, such as an improved motion model or action rule.

## Work it through

Imagine a delivery robot 60 cm from a marker. It expects each command to move it 20 cm. Three commands should finish the trip. On a different floor, each command moves it only 14 cm: after three moves it has traveled 42 cm, leaving 18 cm.

A fixed three-command sequence misses that difference. A feedback rule asks for another distance measurement before deciding the next move. The robot can correct its movement even if its rule has not learned anything new.

## Think it through

For a robot watering a plant, name an observation, an action and a goal. Then describe the feedback that would reveal that water missed the pot.

## Check your understanding

Does correcting a move from a new observation prove that the robot learned?

**Suggested answer.** No. A fixed feedback rule can correct a move. To establish learning, identify something retained from experience that changed the model or policy.

## Explain it in your own words

Explain the loop using one everyday robot example. Keep the goal, command and observed outcome separate.

## Optional deeper reading

[Original extended notes](../../chapters/01-a-robot-is-a-loop.md) expand the discussion. This lesson’s explanation and questions stand on their own.
