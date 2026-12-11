# 2. Sensing What You Cannot See

Distinguish sensor bias, noise, delay and missing observations.

**Course:** Embodied AI Basics. **Format:** Illustrated reading. **Study time:** about 25–40 minutes, including the questions.

## What you will learn

- Explain what six sensor families measure and which important facts each leaves unknown.
- Distinguish calibration, viewpoint, timing and measurement uncertainty.
- Use simple calculations to reason about bias and delayed observations.

## The idea

Two cameras observe the same workcell, but one sees the cup and the other sees only a finger. What information is actually available to the robot?

A robot cannot make a measurement useful merely by having more sensors. It needs to know what each reading means, where it was measured and when it was captured. A camera facing away from the gripper’s working area can produce a sharp image that contains none of the evidence needed for a grasp. Sensing begins with the task-relevant question, not with a sensor count.

![Six sensor examples: RGB camera, stereo depth camera and tactile fingertip above; rotary encoder, IMU board and microphone below.](../../assets/basics/02-sensor-atlas.webp)

*Six sensor examples: RGB camera, stereo depth camera and tactile fingertip above; rotary encoder, IMU board and microphone below. AI-generated illustration.*

### Physical quantity, measurement and interpretation

A sensor responds to a physical quantity. An RGB camera measures patterns of light; software may interpret those patterns as “red cup.” The interpretation is not directly read from a wire. A joint encoder measures motion or position associated with a joint; a model can use joint readings to estimate the hand pose. Neither measurement automatically locates an unrelated object.

| Sensor | Useful measurement or signal | Important limit |
| --- | --- | --- |
| RGB camera | Color, texture and visible appearance | Depth and hidden surfaces are not directly given by one image |
| Depth or range sensor | Distance along measured rays | Surfaces can be missing, occluded or difficult to measure |
| Touch or force sensor | Contact, pressure or applied force at the sensor | It does not provide a complete view of the room |
| Joint encoder | Joint position or rotation | Hand pose still depends on the body model and calibration |
| IMU | Acceleration and angular rate | It is not an absolute-position sensor by itself |
| Microphone | Sound reaching the microphone | The physical source and meaning need interpretation |

Different sensors can answer different parts of one question. A camera can help identify which object is between the fingers. Gripper width and contact sensing can help assess whether the fingers encountered something. Subsequent motion and observations help establish whether the intended object moved with the hand.

### Viewpoint and occlusion

![An overhead camera has a clear ray to the cup while a finger blocks the wrist-camera ray in a schematic side view.](../../assets/basics/diagrams/02-sensor-visibility.png)

*The cup is present in both views. A blocked ray explains missing information before we assume a recognition failure.*

An overhead camera can show a broad work area while missing contact behind an object. A wrist camera moves with the hand and can provide close views, but the hand or fingers may block it. A useful camera placement needs field of view, focus and orientation appropriate to the action. Moving the camera can reveal a hidden handle; it also changes the geometry relating pixels to the table.

**Active sensing** means selecting an action partly to obtain information. Looking around the side of a cup before choosing a grasp is different from moving straight toward an uncertain target. The sensing action has a cost and can change the scene, so information gathering belongs inside the observation–action loop.

### Calibration has more than one meaning

For a camera, **intrinsic calibration** describes how its imaging geometry maps rays to pixels, including effects such as focal length and lens distortion. **Extrinsic calibration** describes its pose relative to another frame, such as the robot base or a second camera. Correcting lens distortion does not by itself locate the camera on the robot.

For a scalar sensor, calibration may estimate a bias or a scale factor. These are different from changing a learned visual model. Keep the source of a correction explicit: a supplied calibration value is additional information, not evidence that a policy inferred the correction independently.

### Noise, bias, delay and missing data

![Repeated readings near 25 centimetres share an offset from a true 30 centimetre gap; a second set varies around 30 centimetres.](../../assets/basics/diagrams/02-bias-and-noise.png)

*The dashed line marks the supplied true gap. Averaging the first set leaves a 5 cm bias; averaging the second set gives 30 cm. These are authored teaching data.*

A systematic offset is **bias**. Variation across repeated comparable readings is **noise**. A delayed reading describes an earlier time. Missing data means no usable reading arrived. None of these should silently be replaced with an exact current value.

Averaging can reduce some independent zero-mean noise, but it does not remove a shared bias. Two cameras can agree and both be geometrically miscalibrated. A smooth estimate can also lag behind movement, so smoothing is not a universal repair.

### Count sources of evidence, not just outputs

Imagine that two object-position estimates agree. The first comes from an overhead camera. The second could come from another camera, another program reading the *same* image, or a copy of the first estimate. Those arrangements do not provide the same amount of new information.

| Arrangement | What may be new | What may still be shared |
| --- | --- | --- |
| Two separately captured views | Another visible surface or viewing direction | Camera calibration, clock error and the object being tracked |
| Two models reading one image | A different interpretation of the image | Occlusion, blur, missing depth and capture time |
| One estimate copied into two fields | No additional measurement | The complete original error |

**Correlated errors** tend to vary together. Even when neither camera has a fixed bias, their errors can share a component. For example, a moving support can shift both viewpoints together. Treating their agreement as two independent confirmations can make a robot too confident. A second estimate is useful only to the extent that its information and errors add something the first did not already contain.

Before combining observations, ask four questions: Do they describe the same physical quantity? Are they expressed in a common coordinate frame? Do they refer to compatible times? Which parts of their errors could be shared? A disagreement is a reason to investigate these assumptions; it does not tell us automatically which sensor is wrong.

### Uncertainty can be checked against outcomes

An estimate can be wrong while its stated uncertainty is reasonable. Suppose a method states an interval intended to cover the true object position in about 95 out of 100 comparable independent trials. If it covers only 70, the method is overconfident under those test conditions. An interval that always contains the target but spans the whole table may be unhelpfully wide. We need both the size of the error and the size and coverage of the interval.

The true positions must come from a suitable independent reference. A second copy of the same detector is not that reference. A synthetic exercise can supply exact truth to the evaluator, while keeping it unavailable to the estimator. That makes the calculation testable; it does not establish that a physical camera has the same noise distribution.

Intermediate develops a numerical fusion example. Advanced compares independent-error assumptions, correlated noise and a supplied bias correction using the same authored measurements.

### Time is part of an observation

![A 40 centimetre captured gap is corrected by 14 centimetres of estimated later travel to give a 26 centimetre current estimate.](../../assets/basics/diagrams/02-observation-timing.png)

*Read downward in event order. Subtracting movement updates an old observation, but the estimate is only as accurate as the assumed movement. The diagram is not drawn to a time scale.*

Suppose a camera captures at one time, an encoder at another and the policy receives both later. Calling them “the current observation” does not make them simultaneous. A timestamp helps connect a reading to the actions and movement since its capture. The estimate of what happened afterward still depends on the motion model.

This matters when combining sensors. A discrepancy between two views could come from geometry, different capture times, a moving object or measurement error. Fusion should represent these possibilities instead of treating every disagreement as one sensor being broken.

### An estimate should carry uncertainty

An estimate such as “about 30 cm away, within roughly 2 cm under these assumptions” supports a different decision from an exact 30 cm. The interval must have an evidential basis; it is not a confidence decoration. The robot may need another view, a slower approach or a contact observation before making a more precise decision.

A missing wrist camera does not necessarily make every task impossible. It removes information the policy may depend on. Whether another sensor can replace it depends on coverage, geometry, timing and what the policy was prepared to use.

## Work it through

**Bias versus noise.** The true gap in an authored example is 30 cm. Readings 24.8, 25.2 and 25.0 cm have a mean of 25 cm. Repeating the measurement has not removed the roughly −5 cm bias. Readings 29, 31 and 30 cm instead vary around 30 cm. The same averaging operation has different implications in the two cases.

**Delay.** An image records a 40 cm gap. Since capture, the robot estimates that it moved 14 cm. Its estimated current gap is 26 cm. If it actually moved 10 cm, the current gap is 30 cm: the estimate is wrong by 4 cm. A timestamp allowed compensation; it did not make the motion model exact.

**Distance traveled during latency.** At a constant 0.20 m/s, 0.10 seconds corresponds to 0.02 m, or 2 cm. This is a scale calculation, not a recommended operating speed. It explains why a small time mismatch can matter when the geometric clearance is also only a few centimetres.

## Read the code

These short Python examples are explained on the page. Their inputs and outputs are provided, so you can follow them without running anything.

### Keep bias and travel separate

Assume the bias is defined as measured value minus true value. This is a calculation on supplied measurements.

```python
def current_gap(reading_cm, bias_cm, travel_since_capture_cm):
    corrected_at_capture = reading_cm - bias_cm
    return corrected_at_capture - travel_since_capture_cm

print(f"{current_gap(25.0, -5.0, 0.0):.1f} cm")
print(f"{current_gap(40.0, 0.0, 14.0):.1f} cm")
```

**Expected output**

```text
30.0 cm
26.0 cm
```

**Trace one input.** The first call subtracts a negative bias: 25 − (−5) = 30 cm. The second has no bias correction, then subtracts 14 cm of later travel from 40 cm. These are two distinct corrections.

Subtracting a negative bias adds the missing distance. Subtracting estimated travel addresses elapsed motion, not sensor calibration. If the bias or travel is wrong, the returned estimate can still be wrong.

### Reject missing or stale information

All timestamps below are seconds on the same clock. `None` represents unavailable information, rather than a distance of zero.

```python
def fresh_value(packet, now, max_age):
    age = now - packet["captured_at"]
    if packet["value"] is None or not 0 <= age <= max_age:
        return None
    return packet["value"]

recent = {"value": 30.0, "captured_at": 9.9}
old = {"value": 30.0, "captured_at": 8.0}
missing = {"value": None, "captured_at": 9.9}
for packet in [recent, old, missing]:
    print(fresh_value(packet, now=10.0, max_age=0.2))
```

**Expected output**

```text
30.0
None
None
```

**Trace one input.** For `recent`, age is 10.0 − 9.9 ≈ 0.1 seconds, inside the 0.2-second limit. For `old`, age is 2 seconds, so it returns `None`. `missing` also returns `None`, regardless of its fresh timestamp.

The condition rejects future timestamps too. A threshold does not correct clock synchronization: the shared-clock assumption must hold before this age calculation is meaningful.

## Think it through

1. The top camera sees a cup, but the wrist camera sees only a gripper finger. Name a likely information-coverage problem before proposing a new learning algorithm.
2. Two distance sensors both read 25 cm for a known 30 cm gap. Explain why agreement does not establish accuracy.
3. An encoder reading is fresh but the camera image is 200 ms old. List the information needed before combining them into one hand–object relationship.

4. Two programs produce the same cup position from the same image. Does that provide the same evidence as two independently captured, calibrated views? Explain what errors could be shared.

### Compare your reasoning

1. A finger likely occludes the wrist camera’s view. The overhead camera supplies different coverage. Inspect the ray, field of view and relative timing before concluding that a learning algorithm failed.

2. Both sensors can share a −5 cm bias or the same faulty calibration. Agreement concerns consistency between measurements; accuracy concerns their relationship with the known 30 cm gap.

3. You need capture times on a common clock, the camera-to-body geometry and an estimate of body/object motion during the 200 ms interval. Align information to a chosen time and preserve the uncertainty in the intervening-motion estimate.

4. No. The programs may share occlusion, blur, missing depth and timing errors from their one source image. Even two real views may share calibration errors. Record the source of each estimate before deciding how much independent information it supplies.

## Check your understanding

1. **Can an RGB image be used to estimate depth?** Yes, with additional assumptions, multiple views or a learned model. The distinction is that depth is inferred rather than directly supplied as an exact measurement by a single RGB image.
2. **Does recalibrating camera geometry repair every perception failure?** No. Calibration addresses specific geometric or measurement relationships. Occlusion, wrong object identification and missing coverage can remain.
3. **Does an IMU report absolute room position?** Not by itself. Estimating position from inertial signals requires additional assumptions and integration, and errors can accumulate.
4. **Why is an old value not a substitute for a missing new reading?** It may still be useful historical information, but the scene could have changed. Preserve its age and distinguish observation from prediction.

## Explain it in your own words

For a cup-grasp task, choose a camera placement and two other measurements. Explain what each contributes, what remains hidden and how you would recognize stale or inconsistent evidence.

## Optional deeper reading

[OpenCV’s camera-calibration guide](https://docs.opencv.org/4.x/dc/dbb/tutorial_py_calibration.html) provides an optional mathematical treatment of intrinsic geometry, distortion and extrinsics. The implementation section is not required for this lesson.

[Original extended notes](../../chapters/02-sensing-what-you-cannot-see.md) provide additional discussion. The explanation, calculations and questions above stand on their own; software exercises remain separate lab activities.
