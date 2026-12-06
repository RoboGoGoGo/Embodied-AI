# 3. Help a Robot See Its Workspace

Connect camera measurements, depth, calibration and timestamps to usable robot observations.

**Course:** Embodied AI Intermediate. **Week:** 3 of 16. **Format:** Concept session, worked-example session and CPU lab.

## What you will learn

- Distinguish image coordinates from physical coordinates.
- Explain intrinsic and extrinsic calibration and multi-camera alignment.
- Detect stale or unavailable observations before using them.

## The idea

The wrist camera sees a blocked handle while an overhead camera sees the object clearly. How should these two measurements enter the robot’s decision?

![Appearance, depth, joint sensing and contact provide different information that requires geometric and temporal alignment.](../../assets/intermediate/diagrams/03-mechanism.png)

*Mechanism diagram: Appearance, depth, joint sensing and contact provide different information that requires geometric and temporal alignment.*

### Choose information for the task

An RGB image contains appearance information. A depth sensor supplies range along its measurement rays, subject to its own limitations. Joint encoders describe robot configuration; a body model relates those readings to link poses. Touch and force readings reveal interaction near their sensors. A useful observation combines information relevant to the decision rather than treating every available channel as equally informative.

The robot needs both object identity and geometry. Identifying “the red block” does not establish an exact grasp pose. A wrist camera can provide a close view but may be blocked by the hand; an overhead view can lose contact detail. Selecting another view is an action with an information-gathering purpose. It can also alter the scene or cost time.

### A camera maps rays to pixels

In an ideal distortion-free pinhole model, a point $(X,Y,Z)$ in the camera frame projects to pixel coordinates $(u,v)$:

$$
u=f_x\frac{X}{Z}+c_x,\qquad v=f_y\frac{Y}{Z}+c_y,\quad Z>0.
$$

The focal lengths $f_x,f_y$ and principal point $(c_x,c_y)$ are in pixels. The physical coordinates share a length unit. The ratios $X/Z$ and $Y/Z$ explain why one pixel can correspond to multiple depths. Calibration estimates the imaging relationship; inferring depth from a single RGB image additionally needs assumptions or learned information.

**Intrinsic calibration** concerns imaging geometry such as focal length and distortion. **Extrinsic calibration** concerns camera pose relative to a robot, table or another camera. Correcting lens distortion does not locate the camera on the robot. In week 5, coordinate transformations will express the relationship explicitly.

### Build a time-aligned observation

Two cameras may capture at 30 Hz while a policy acts at 20 Hz. Their packets do not become simultaneous because they arrive together. Record capture times, a common clock relationship, decision times and missingness. A causal selector must avoid using a frame captured after the action it is paired with during training.

The age of a reading is decision time minus capture time. Decide what age is acceptable for the task and keep uncertainty about motion since capture. A missing frame is not a measured zero. Reusing the last available frame can be useful, but its age should remain visible to the system.

### Define what the policy actually receives

Separate policy observations from evaluator information. The teaching workbench exposes object coordinates and state flags; it does not run image perception. A native simulator may render images and separately compute reward from privileged object state. Both setups can be useful, but they test different observation interfaces.

Before increasing the number of cameras, ask which unresolved relationship the additional view measures. More channels also require calibration, timing and training coverage. If a model has never been prepared for a missing channel, simply dropping it can produce an incompatible input rather than graceful recovery.

## Work it through

Let $f_x=f_y=400$ pixels and $(c_x,c_y)=(320,240)$ pixels. A point $(0.10,0.05,1.0)$ m projects to $(360,260)$ pixels. The point $(0.20,0.10,2.0)$ m produces the same pixel because both coordinate ratios are unchanged. A pixel alone has not identified depth.

An image captured at 9.90 s and used at 10.00 s is 0.10 s old. If an object moves at a known constant 0.20 m/s during that interval, its displacement is 0.02 m. This is an illustrative timing calculation, not a universal compensation rule.

![Two differently scaled three-dimensional points project to the same pixel in the ideal pinhole camera model.](../../assets/intermediate/diagrams/03-example.png)

*Worked-example figure: Two differently scaled three-dimensional points project to the same pixel in the ideal pinhole camera model.*

## Read the code

These Python examples are self-contained. Trace the supplied inputs before comparing the expected output; the separate CPU lab provides the complete reference exercise.

### Project two different-depth points

```python
def pixel(x, y, z):
    if z <= 0:
        raise ValueError("Point must be in front of camera")
    return 400*x/z + 320, 400*y/z + 240

print(pixel(0.1, 0.05, 1.0))
print(pixel(0.2, 0.10, 2.0))
```

**Expected output**

```text
(360.0, 260.0)
(360.0, 260.0)
```

**Trace one input.** Both points have X/Z = 0.1 and Y/Z = 0.05, so they share a pixel. This calculation assumes the supplied ideal camera geometry.

### Measure observation age

```python
capture_s, decision_s = 9.90, 10.00
age_s = decision_s - capture_s
speed_m_s = 0.20
print(f"age: {age_s:.2f} s")
print(f"travel during age: {speed_m_s * age_s:.3f} m")
```

**Expected output**

```text
age: 0.10 s
travel during age: 0.020 m
```

**Trace one input.** Subtract capture from decision time, then multiply by the supplied constant speed. Unknown acceleration or clock error would change the estimate.

## Your task

Run the reference from the repository root using Python and its standard library. No robot, GPU or external package is required:

```sh
python3 -B labs/semester.py --week 3 --seed 0 --output runs/semester/week-03.json
```

Before running, write a prediction. Then inspect the JSON result, change one declared condition and retain both outputs. A sensor/timing table, a hand-worked projection and a missing-camera handling rule with its assumptions.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=precision). Compare the declared sensor-offset exercise with real image calibration; list which quantities the teaching workbench supplies directly.

The browser provides a separate deterministic kinematic analogy with structured state, swept hand/carried-block checks and seeded starts. It does not execute the Python learner, perform camera perception or simulate full robot dynamics. Keep its outcomes separate from the CPU learning records.

## Check your understanding

1. Why can two points at different depths project to the same pixel?

2. Which calibration changes when a camera is moved without changing its lens?

3. What should a dataset record when one camera frame is absent?

4. Does success using simulator object coordinates establish visual perception?

### Compare your reasoning

1. Pinhole projection depends on coordinate ratios. Scaling X, Y and Z together preserves those ratios.

2. The extrinsic camera-to-world/robot relationship changes. Intrinsics need rechecking if imaging settings also changed.

3. Record missingness, channel identity, capture timing and the declared treatment. Do not silently manufacture a fresh measurement.

4. No. It establishes results under that coordinate-based observation interface; image interpretation remains untested.

## What to submit

A sensor/timing table, a hand-worked projection and a missing-camera handling rule with its assumptions. Include the predicted result, executed output, exact source/candidate identity, assumptions and at least one failure or untested condition.

## Optional deeper reading

[OpenCV’s camera model](https://docs.opencv.org/4.13.0/d9/d0c/group__calib3d.html) gives a practical reference for projection and calibration.
