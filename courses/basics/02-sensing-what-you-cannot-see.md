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

## Check your understanding

Can two camera views automatically remove calibration errors?

**Suggested answer.** No. Views must be related through timestamps and coordinate frames, and they may share a systematic error. More measurements are useful only when interpreted correctly.

## What to submit

Submit your prediction, the observed or calculated result, and an explanation of one limitation. Keep the conditions and any excluded attempts with your result. A paper-reading submission must also cite the relevant primary-source location.

## Optional deeper reading

[Original extended notes](../../chapters/02-sensing-what-you-cannot-see.md). You can complete the course task without reading the research discussion.
