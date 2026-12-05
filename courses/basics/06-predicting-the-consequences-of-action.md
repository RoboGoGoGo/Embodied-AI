# 6. Predicting the Consequences of Action

Fit a simple motion model and use feedback to replan.

**Course:** Embodied AI Basics. **Level:** Beginner.

## What you will learn

By the end, you should be able to fit a simple motion model and use feedback to replan.

## The idea

A world model predicts what might happen after an action. It can be as small as “one full rover command moves 20 cm.” A planner uses the model to choose actions that are predicted to reach a goal. The prediction can be wrong.

One simple improvement is to estimate movement from experience. If a command of 0.5 produced a 7 cm displacement, an estimated gain is 7 / 0.5 = 14 cm per full command. Replanning means using the new observation and model for the next decision. Do not call the estimate ground truth. A single measurement can be noisy, and contact, speed or load can change the response. Test the model on observations not used to fit it.

## Work it through

With a 28 cm remaining gap and an estimated gain of 14, two full moves are predicted to finish. After the first move, read the gap again instead of blindly executing the second.

## Your task

Compare the fixed-plan and fitted-model policies in the planning lab. Keep command budgets equal. Change the floor after observing the nominal case. Save the trace that explains why replanning helped or failed.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/planning.py
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

An editable **planning** browser lab is available with this lesson on the website. Run the starter, change one behavior, and inspect a trace before using the reference solution.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=clearance). No install or account is required. Run the starter before changing it; **predict the block bottom at a carry height of 0.14 m. Test it, then choose a clearance margin.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. Predicted and observed collision boundary, keeping the failed trace.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

Does a perfect one-step fit prove that a long predicted trajectory will be accurate?

**Suggested answer.** No. Errors accumulate and the model may be queried outside its fitted conditions. Check actual outcomes as well as prediction error.

## What to submit

Predicted and observed collision boundary, keeping the failed trace. Include conditions, prediction, result and one limitation; retain excluded attempts.

## Optional deeper reading

[Original extended notes](../../chapters/06-predicting-the-consequences-of-action.md). You can complete the course task without reading the research discussion.
