# 1. A Robot Is a Loop

Identify observations, actions, goals and feedback.

**Course:** Embodied AI Basics. **Level:** Beginner.

## What you will learn

By the end, you should be able to identify observations, actions, goals and feedback.

## The idea

A robot is an agent whose actions change a world it can observe only partly. A camera image or distance reading is an observation. A motor command is an action. A policy is the rule that chooses an action from the information available. The goal says what should happen; it is not itself a motor command.

Imagine a rover 60 cm from a marker. A full command moves it 20 cm on one floor and 14 cm on another. Three full commands reach the marker on the first floor but leave an 18 cm gap on the second. Nothing in the command sequence notices the difference. A feedback controller reads the gap again before deciding. It can react without changing its policy. That is control; learning requires some retained change based on experience.

## Work it through

At a 32 cm gap, a command of 1 moves 20 cm under the nominal model. The next gap is 12 cm. A command of 0.6 would finish the nominal move. Write the observation → decision → movement → new observation loop on paper.

## Your task

Open the feedback lab. Run the fixed three-move starter on both floors. Replace the move counter with a decision based on the observed gap, then run checks. Save one successful and one unsuccessful trace.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/rover.py --trace
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

An editable **feedback** browser lab is available with this lesson on the website. Run the starter, change one behavior, and inspect a trace before using the reference solution.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=reach). No install or account is required. Run the starter before changing it; **change one coordinate at a time. Predict which axis moves the hand toward the marker.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. A labelled observation → command → movement → observation trace.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

Does correcting a move from a fresh observation prove that learning happened?

**Suggested answer.** No. A fixed feedback rule can react successfully. Look for a model, policy or other retained artifact that changed because of experience.

## What to submit

A labelled observation → command → movement → observation trace. Include conditions, prediction, result and one limitation; retain excluded attempts.

## Optional deeper reading

[Original extended notes](../../chapters/01-a-robot-is-a-loop.md). You can complete the course task without reading the research discussion.
