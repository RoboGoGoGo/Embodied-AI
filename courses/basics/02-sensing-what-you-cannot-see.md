# 2. Sensing What You Cannot See

Distinguish sensor bias, noise, delay and missing observations.

**Course:** Embodied AI Basics. **Format:** Illustrated reading.

## What you will learn

By the end, you should be able to distinguish sensor bias, noise, delay and missing observations.

## The idea

A sensor converts a physical quantity into a measurement. A camera responds to light; an encoder measures a joint’s rotation. They answer different questions. The robot must interpret and combine the readings to estimate what is happening.

![Six sensor examples: RGB camera, stereo depth camera and tactile fingertip above; rotary encoder, IMU board and microphone below.](../../assets/basics/02-sensor-atlas.webp)

*Six sensor examples: RGB camera, stereo depth camera and tactile fingertip above; rotary encoder, IMU board and microphone below. AI-generated illustration.*

| Sensor | What it can contribute | What its reading does not establish by itself |
| --- | --- | --- |
| RGB camera | Color, texture and visible object appearance | Exact depth, hidden surfaces or a secure grasp |
| Depth or range sensor | Distance along measured rays | Object identity or every surface behind an obstacle |
| Touch or force sensor | Contact, pressure or applied force at the sensor | A complete view of the scene |
| Joint encoder | The position or rotation of a joint | The location of an unrelated object |
| IMU | Acceleration and angular rate | Absolute position without further estimation |
| Microphone | Sound that reaches the microphone | The full physical cause of that sound |

A camera on a wrist moves with the hand. A camera above a table has a different viewpoint. Combining them requires knowing their geometric relationship and when each image was captured. More cameras can reduce occlusion, but they do not automatically fix calibration.

Readings can also be wrong in different ways. **Bias** is a systematic offset; **noise** varies between readings; **delay** means the observation describes an earlier time. A missing reading is missing information, not a measurement of zero.

## Work it through

The true gap is 30 cm. A distance sensor repeatedly reports about 25 cm. That suggests a bias of roughly −5 cm. Readings of 29, 31 and 30 cm suggest variation around the true value instead.

Now suppose an image showed a 40 cm gap before the robot moved an estimated 14 cm. The estimated current gap is 26 cm. That estimate depends on the motion estimate; it is not a new image. If the robot actually moved 10 cm, the gap is 30 cm.

## Think it through

A gripper looks closed in a camera image. Name two additional measurements that would help distinguish a held object from empty fingers. Explain what each measurement adds.

## Check your understanding

If a distance sensor stops reporting, should its last value be treated as a fresh reading?

**Suggested answer.** No. Preserve its timestamp and uncertainty. The world may have changed since that measurement.

## Explain it in your own words

Choose three sensor types from the picture. For each, state what it measures, one useful role and one limitation.

## Optional deeper reading

[Original extended notes](../../chapters/02-sensing-what-you-cannot-see.md) expand the discussion. This lesson’s explanation and questions stand on their own.
