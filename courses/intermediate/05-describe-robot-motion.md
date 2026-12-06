# 5. Describe Where the Robot and Objects Are

Use vectors, rotations and kinematics to connect sensor coordinates to robot motion.

**Course:** Embodied AI Intermediate. **Week:** 5 of 16. **Format:** Concept session, worked-example session and CPU lab.

## What you will learn

- Express positions and displacements in named frames with consistent units.
- Calculate a two-dimensional rigid transform and planar forward kinematics.
- Explain why inverse kinematics may have multiple solutions or none.

## The idea

The camera detects the correct point, but the robot moves along the wrong table axis. How do we express the point in the controller’s frame?

![A rotated camera frame and translated origin express one physical point in two coordinate systems.](../../assets/intermediate/diagrams/05-mechanism.png)

*Mechanism diagram: A rotated camera frame and translated origin express one physical point in two coordinate systems.*

### Give every vector a frame

A position vector lists coordinates relative to an origin and axes. A displacement describes a change and does not depend on the same origin choice as an absolute point. Attaching a frame name prevents a silent assumption that camera x means robot x. Write positions in a consistent length unit and joint angles in radians when using trigonometric functions.

In two dimensions a rotation through angle $\theta$ is represented by

$$
R(\theta)=\begin{bmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{bmatrix}.
$$

The columns tell where the original basis directions point after rotation. A rigid transform from camera frame C to table frame T has rotation $R$ and camera-origin translation $t$ expressed in T:

$$
p_T=R p_C+t.
$$

Here $p_C$ and $p_T$ describe the same physical point. Translation changes the origin; rotation changes directions. For a displacement, use $\Delta p_T=R\Delta p_C$ without adding the origin again. A valid rotation preserves vector lengths and angles. A scale conversion such as centimetres to metres is a separate operation.

### Work from joints to the hand

For a planar two-link arm, let $q_1$ be shoulder angle, $q_2$ the relative elbow angle and $l_1,l_2$ the link lengths. Adding the two link vectors gives

$$
x=l_1\cos q_1+l_2\cos(q_1+q_2),\qquad
y=l_1\sin q_1+l_2\sin(q_1+q_2).
$$

This is **forward kinematics**. The second link’s global direction is $q_1+q_2$, not $q_2$ alone. Hand orientation in this planar model is also that sum. In a spatial robot, positions have three coordinates and orientation needs an appropriate three-dimensional representation; simply appending three arbitrary numbers does not define their convention.

### The inverse problem is constrained

Inverse kinematics asks which joint configurations realize a requested pose. A common planar geometric relation is

$$
\cos q_2=\frac{x^2+y^2-l_1^2-l_2^2}{2l_1l_2}.
$$

The right side must lie between −1 and 1 for a real elbow angle. Even then, the positive and negative elbow choices may yield different configurations. Joint limits and obstacles can remove otherwise geometric solutions. Near a fully extended arm, small changes in task coordinates can require poorly conditioned joint changes; treat this as a prompt for more careful control, not an excuse to issue arbitrarily large commands.

### Connect geometry to the policy interface

A policy may output a joint target, a hand displacement or another representation. Its decoder and controller need the matching frame and body model. Pose calculations alone do not determine how quickly the robot should move or how much torque contact requires. Those questions need timing and dynamics. The purpose here is to establish correct geometry before adding learning complexity.

## Work it through

Rotate the camera frame by +90° and place its origin at (0.20, 0.10) m in the table frame. Camera point (0.10, 0) m rotates to displacement (0, 0.10) m, then translates to table point (0.20, 0.20) m.

For $l_1=0.30$ m, $l_2=0.20$ m, $q_1=0$ and $q_2=\pi/2$, forward kinematics gives (0.30, 0.20) m. The hand points at +90° in this planar model. A pose request must account for that orientation as well as position.

![A two-link planar arm with lengths 0.30 and 0.20 metres reaches (0.30, 0.20) metres at shoulder zero and elbow pi over two.](../../assets/intermediate/diagrams/05-example.png)

*Worked-example figure: A two-link planar arm with lengths 0.30 and 0.20 metres reaches (0.30, 0.20) metres at shoulder zero and elbow pi over two.*

## Read the code

These Python examples are self-contained. Trace the supplied inputs before comparing the expected output; the separate CPU lab provides the complete reference exercise.

### Rotate before translating

```python
from math import cos, sin, pi
point = (0.10, 0.00)
origin = (0.20, 0.10)
angle = pi/2
x = cos(angle)*point[0] - sin(angle)*point[1] + origin[0]
y = sin(angle)*point[0] + cos(angle)*point[1] + origin[1]
print(f"table point: ({x:.2f}, {y:.2f}) m")
```

**Expected output**

```text
table point: (0.20, 0.20) m
```

**Trace one input.** At a quarter turn, the original camera x displacement points along table y. Add the table-frame camera origin only after rotating that displacement.

### Compute the two-link hand position

```python
from math import cos, sin, pi
l1, l2 = 0.30, 0.20
q1, q2 = 0.0, pi/2
x = l1*cos(q1) + l2*cos(q1+q2)
y = l1*sin(q1) + l2*sin(q1+q2)
print(f"hand: ({x:.2f}, {y:.2f}) m")
print(f"orientation: {q1+q2:.3f} rad")
```

**Expected output**

```text
hand: (0.30, 0.20) m
orientation: 1.571 rad
```

**Trace one input.** The first link points along x and the second along y. Their vector sum is (0.30, 0.20) m; the relative elbow angle contributes to the second link’s global direction.

## Your task

Run the reference from the repository root using Python and its standard library. No robot, GPU or external package is required:

```sh
python3 -B labs/semester.py --week 5 --seed 0 --output runs/semester/week-05.json
```

Before running, write a prediction. Then inspect the JSON result, change one declared condition and retain both outputs. A labelled frame drawing, two hand-worked transforms, one forward-kinematics example and a rejected unreachable request.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=reach). Transform a target between declared frames on paper, then inspect the teaching waypoints; distinguish its hand coordinates from the planar joint model.

The browser provides a separate deterministic kinematic analogy with structured state, swept hand/carried-block checks and seeded starts. It does not execute the Python learner, perform camera perception or simulate full robot dynamics. Keep its outcomes separate from the CPU learning records.

## Check your understanding

1. Why is translation omitted when transforming a displacement?

2. Calculate the same arm’s hand position at q1 = 0 and q2 = 0.

3. An inverse-kinematics calculation produces cos(q2) = 1.2. What does that mean?

4. Two configurations realize the same hand position. What else must a controller consider?

### Compare your reasoning

1. A displacement is a difference of points; the same origin translation cancels in that difference. Rotation still changes its coordinate components.

2. Both links align along x, so the hand is at (0.50, 0) m in this model.

3. No real elbow angle has that cosine. The specified point or model is incompatible under the assumed geometry; do not silently treat it as reachable.

4. Orientation, limits, whole-body clearance, path continuity and motion timing remain relevant.

## What to submit

A labelled frame drawing, two hand-worked transforms, one forward-kinematics example and a rejected unreachable request. Include the predicted result, executed output, exact source/candidate identity, assumptions and at least one failure or untested condition.

## Optional deeper reading

[Modern Robotics](https://modernrobotics.northwestern.edu/chapters/chapter2/) provides optional configuration-space context.
