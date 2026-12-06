# 7. Language, Vision, and Robot Actions

Turn an instruction into observable object-state goals.

**Course:** Embodied AI Basics. **Format:** Illustrated reading.

## What you will learn

By the end, you should be able to turn an instruction into observable object-state goals.

## The idea

A language instruction expresses a goal, often with useful context. It does not specify every motor command. To act on “put the red block in the blue tray,” a robot must connect words to the current scene and to actions its body can perform. This connection is often called **grounding**.

![A red target, green distractor and blue destination make object selection and the requested placement relation distinct questions.](../../assets/basics/07-language-grounding.webp)

*A red target, green distractor and blue destination make object selection and the requested placement relation distinct questions. AI-generated illustration.*

The instruction has several parts: the target object is the red block, the destination is the blue tray and the desired relation is “in.” The green block is a distractor. Even a policy that can pick up any block can fail by choosing the wrong one.

Perception may be uncertain. A red object can be partly hidden, lighting can change its appearance and two trays may look similar. A useful system keeps track of uncertainty and the information needed to resolve ambiguity. An extra view can help, but it does not itself decide the correct goal.

A vision–language–action model connects visual observations and language to action outputs. The term describes a class of interfaces and methods; it does not guarantee instruction following, physical skill or transfer to an arbitrary body. The actions still need to match the robot’s controller.

## Work it through

Keep the scene unchanged and compare two instructions: “put the red block in the blue tray” and “put the green block in the blue tray.” A robot that always picks red might appear successful on the first request while ignoring the words.

Separate three questions: Did it identify the requested target? Did it execute the movement? Did the final object–tray relation satisfy the request? One combined success flag can conceal the source of a failure.

## Think it through

For “put the cup next to the plate,” identify the target, reference object and spatial relation. Name an ambiguity that should be resolved before acting.

## Check your understanding

Does an action system’s fluent explanation establish that it executed the requested placement?

**Suggested answer.** No. Inspect the intended object and its final relation to the destination. A plausible description and a successful physical action are separate evidence.

## Explain it in your own words

Explain grounding with one instruction, one possible distractor and an observable completion condition.

## Optional deeper reading

[Original extended notes](../../chapters/07-language-vision-and-robot-actions.md) expand the discussion. This lesson’s explanation and questions stand on their own.
