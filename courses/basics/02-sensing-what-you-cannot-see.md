# 2. Sensing What You Cannot See

Distinguish sensor bias, noise, delay and missing observations.

**Course:** Embodied AI Basics. **Level:** Beginner.

## What you will learn

By the end, you should be able to distinguish sensor bias, noise, delay and missing observations.

## The idea

The world has a state, such as the rover’s actual position. A sensor reports a measurement of part of that state. Treating the measurement as the world itself can make a controller confidently wrong. Bias is a systematic offset; noise varies between readings; delay means a reading describes an earlier time. Missing data means there is no fresh measurement. These are different problems.

If a sensor under-reports a gap by 5 cm, adjusting the controller’s speed does not remove that offset. Calibration estimates the offset. If a reading is old, use its timestamp and the commands issued since it was captured to estimate what has changed. That estimate still depends on the motion model. Mark it as an estimate rather than pretending it is a fresh observation.

## Work it through

A reading says 40 cm. Since it was captured, one move traveled an estimated 14 cm. The estimated current gap is 26 cm. If the actual travel was 10 cm, the estimate is wrong by 4 cm: time compensation did not make the motion model exact.

## Your task

Change bias and delay separately in the feedback lab. Write the predicted effect before each run. Record which correction helps each failure. Use the same floor and command budget for the comparison.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/rover.py --trace
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

An editable **feedback** browser lab is available with this lesson on the website. Run the starter, change one behavior, and inspect a trace before using the reference solution.

## Browser experiment

[Open the robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=precision). No install or account is required. Run the starter before changing it; **run the uncorrected program, then subtract the provided sensor offset. Explain why this is calibration rather than learning.**

1. Predict the first failure or final state before pressing Run.
2. Edit one part of `decide(observation, history, settings)`. Return one `[x, y, z, grip]` waypoint per call, or `null` to stop. Coordinates are metres in the table frame; grip is 0 (open) or 1 (closed).
3. Use Step or replay to inspect the hand, object and event log. Run checks on all three declared seeds after freezing the code.
4. Export your code and trial JSON. Biased and corrected x readings, in metres, with both outcomes.

This is a deterministic kinematic teaching model: it checks swept hand/carried-block clearance, grasps and supported release. It does not model robot-link dynamics, contact forces, perception from images or a learned policy. Passing it is not evidence of native simulation or physical-robot competence.

## Check your understanding

Can two camera views automatically remove calibration errors?

**Suggested answer.** No. Views must be related through timestamps and coordinate frames, and they may share a systematic error. More measurements are useful only when interpreted correctly.

## What to submit

Biased and corrected x readings, in metres, with both outcomes. Include conditions, prediction, result and one limitation; retain excluded attempts.

## Optional deeper reading

[Original extended notes](../../chapters/02-sensing-what-you-cannot-see.md). You can complete the course task without reading the research discussion.
