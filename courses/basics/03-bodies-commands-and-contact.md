# 3. Bodies, Commands, and Contact

Read units and coordinate frames before issuing a command.

**Course:** Embodied AI Basics. **Format:** Illustrated reading. **Study time:** about 25–40 minutes, including the questions.

## What you will learn

- Explain links, joints, degrees of freedom and the difference between joint configuration and hand pose.
- Interpret position, velocity and force-related action interfaces with units and frames.
- Reason about reach, path clearance, contact and coordinated bodies.

## The idea

A camera reports the correct cup coordinates, yet the hand moves sideways. How can correct numbers still become the wrong movement?

A robot’s body determines which actions are physically possible and how a command changes the world. “Move to the cup” could require several arm joints, a moving base, two coordinated hands or a change in balance. A useful action interface must express the requested motion in a form that the particular body and controller can interpret.

![A fixed arm, wheeled robot, quadruped and humanoid illustrate different bodies, sensors and ways of moving.](../../assets/basics/03-robot-bodies.webp)

*A fixed arm, wheeled robot, quadruped and humanoid illustrate different bodies, sensors and ways of moving. AI-generated illustration.*

### Links, joints and degrees of freedom

A **link** is a body segment; a **joint** constrains how connected segments can move. A revolute joint rotates around an axis, while a prismatic joint translates along an axis. A **degree of freedom** is an independent way a configuration can vary. Counting motors and counting independent motions are not always the same exercise because mechanisms can have coupling or other constraints.

A robot’s **joint configuration**, often written q, collects the relevant joint positions. An arm’s hand **pose** includes its position and orientation. A point in three-dimensional space has three position coordinates; describing the orientation of a freely rotating rigid object requires three rotational degrees of freedom locally. Position alone does not tell the hand which way its fingers face.

### Forward and inverse kinematics

**Forward kinematics** uses a body model and joint configuration to calculate a hand pose. **Inverse kinematics** asks for joint configurations that can achieve a requested pose. The inverse question may have several solutions or no solution. Two elbow arrangements may put the hand at the same point while producing very different clearances around a shelf.

A pose can be geometrically reachable yet unsuitable in context. Joint limits, nearby obstacles, self-collision and the path from the current configuration matter. A point that is valid at the end does not establish that every intervening link can pass through the scene.

### Bodies change the action problem

| Body | Capabilities to reason about | Constraints to check |
| --- | --- | --- |
| Fixed arm | Hand position, orientation and grasp | Workspace, joint limits and whole-arm clearance |
| Wheeled base | Planar travel and heading | Surface contact, turning geometry and localization |
| Quadruped | Foot placement and body motion | Support, balance, joint limits and terrain |
| Humanoid | Walking, balance and manipulation | Coupled whole-body motion and contact changes |
| Mobile manipulator | Base placement plus arm motion | Coordinate transforms and base–arm coordination |
| Dual-arm robot | Two hands and object relations | Inter-arm collision, shared loads and coordinated timing |

Two arms are not simply two independent copies of a one-arm problem. If both hold the same object, their requested poses must be consistent with that object’s geometry. One arm moving while the other resists can produce an unwanted interaction. A humanoid reaching also needs to maintain a feasible relationship with its supports.

### What does an action command mean?

A position command specifies a target. A velocity command specifies a rate of change. A torque or force-related command asks for an actuator effect under a particular controller and model. These are not interchangeable numbers. The policy’s output must match the controller’s interpretation, update timing, limits and conventions.

A Cartesian hand displacement also differs from an absolute hand position. A value of 0.02 m could mean “move 2 cm from here” or “go to coordinate 2 cm,” depending on the interface. A normalized number such as 0.5 has no physical interpretation until its scaling is known.

A **trajectory** describes motion over time. A path describes a geometric route, while timing affects velocity, acceleration and dynamic behavior. Moving through the same points more quickly can change contact and tracking errors.

### Frames make coordinates meaningful

![Camera x points along table y and camera y against table x; camera point (0.10, 0) metres maps to table point (0.20, 0.20) metres.](../../assets/basics/diagrams/03-coordinate-frames.png)

*Both frames describe the same point P. Rotate the displacement, then add the camera origin. These are the same coordinates used by `camera_to_table` below.*

A coordinate frame supplies an origin and axes. Table, camera, robot-base and hand frames need not coincide. Transforming a point between frames usually involves both rotation and translation. Adding a fixed offset works only for the special case where the relevant axes already align.

For a two-dimensional example, imagine camera x pointing along table y and camera y pointing against table x: a quarter-turn rotation. A camera-frame displacement of (0.10, 0) m then corresponds to a table-frame displacement of (0, 0.10) m. Treating the camera numbers as table numbers would move in the wrong direction even though the units match.

### Contact changes what geometry alone can predict

**Kinematics** describes motion geometry. **Dynamics** relates motion to forces, torques, mass and inertia. Contact introduces effects such as support, friction, deformation and slip. Touching an object is not the same as controlling it through the required movement.

A grasp may need an appropriate contact arrangement and sufficient grip relative to the load. Raising an empty gripper proves little about object control. A supported placement needs the object to remain on the intended support after release. Observe the object as well as the hand.

These distinctions explain why a rendered movement, a valid pose request and successful manipulation are different evidence. A drawing of a body does not establish its dynamics or controller compatibility.

## Work it through

![A five-centimetre block has its lowest possible bottom at 13.5 centimetres above a divider whose maximum height is 13 centimetres.](../../assets/basics/diagrams/03-clearance.png)

*The half-centimetre gap follows from the stated error bounds: 16.5 − 0.5 − 2.5 − (12 + 1) = 0.5 cm. Only this vertical geometric check is depicted.*

**Units.** A target of 0.30 m equals 30 cm. If an interface interprets the number as centimetres, it requests 0.30 cm, a factor of 100 smaller. Correct arithmetic cannot repair an unspecified unit convention.

**Block clearance.** A 5 cm-tall block has its centre 2.5 cm above its bottom. To clear a 12 cm-high divider, its centre must be strictly higher than 14.5 cm in the ideal geometric model. At exactly 14.5 cm the bottom merely touches the divider height; it has no positive clearance.

Suppose the estimated divider height could be up to 1 cm higher and the actual centre could be up to 0.5 cm lower than intended. A commanded centre of 16.5 cm then leaves a worst-case geometric margin of 16.5 − 0.5 − 2.5 − 13 = 0.5 cm under those stated bounds. This is an arithmetic illustration, not a qualified physical operating margin. The rest of the arm, the path, object orientation and tracking still need consideration.

### Worked example: knowing a correction and sensing when to use it

Imagine inserting a square peg into a matching opening. A demonstration can show a useful recovery: withdraw slightly, change alignment and try again. A force sensor can reveal that the peg is currently pressing against an edge. These are different sources of help.

| Source | What it supplies | What it does not supply by itself |
|---|---|---|
| A recovery demonstration | An example of an action sequence that worked | A measurement of the contact happening now |
| A force measurement | Evidence about current interaction | The complete action sequence that will solve the task |
| Both together | An opportunity to select a learned correction using current evidence | A guarantee of success on every shape or clearance |

**Try it.** A robot has watched many successful insertions, but its camera cannot see the contact point. What extra information could distinguish gentle contact from a jam?

**Reasoning.** A suitably interpreted force/torque measurement can help distinguish those conditions. The controller still needs an appropriate response and a completion check. Adding data and adding a sensor address different parts of the problem.

## The same joint angles can put the hand somewhere else

Imagine two arms fixed to the same table, with their base frames aligned. The first has links of 60 cm and 40 cm; the second has links of 45 cm and 35 cm. Point the first link straight up and bend the second link so that it points horizontally right. The first arm's hand is then 40 cm right and 60 cm up from its base. Copying those joint angles to the second arm puts its hand 35 cm right and 45 cm up. The numbers sent to the joints agree, but the hands differ by 5 cm horizontally and 15 cm vertically: about 15.8 cm overall.

If both arms must reach the same cup, the second arm needs different joint angles. That requires a body model and a reachable target. A third arm with 30 cm and 20 cm links can reach at most 50 cm from its base, while the cup is about 72.1 cm away. No change of joint angles can solve that geometry. Moving the cup to a nearer location changes the task; it does not show that the shorter arm reached the original cup.

A geometrically valid pose also needs time to execute. A controller limited to 0.5 radians per second can change a joint by at most 0.05 radians in a 0.1-second interval. A command that asks for 0.2 radians in that interval exceeds that rate even if the final pose is reachable. Giving the controller more time addresses this rate limit, while leaving contact, balance and collision questions to be checked separately.

**Try the reasoning.** Which intervention preserves the same task: changing the target arm's joint angles, moving the cup closer, or allowing a longer deadline? Changing joint angles can preserve the target. Moving the cup changes it. Allowing more time preserves the endpoint but changes the timing requirement, so a time-critical task must report that change.

Recent [EMR research](https://arxiv.org/abs/2612.03948v1) studies retargeting human motion to robot bodies. The small example here teaches the underlying distinction between a motion reference and a robot's ability to execute it; no installation or paper reproduction is needed.

## Read the code

These short Python examples are explained on the page. Their inputs and outputs are provided, so you can follow them without running anything.

### Rotate and translate a point

For this example only, the camera frame is rotated a quarter turn relative to the table. Coordinates are metres.

```python
def camera_to_table(point, camera_origin):
    x_camera, y_camera = point
    # A 90-degree rotation gives (-y, x), then add the origin.
    return (camera_origin[0] - y_camera,
            camera_origin[1] + x_camera)

x, y = camera_to_table((0.10, 0.00), (0.20, 0.10))
print(f"table x={x:.2f} m, y={y:.2f} m")
```

**Expected output**

```text
table x=0.20 m, y=0.20 m
```

**Trace one input.** The pair assigns 0.10 to `x_camera` and 0 to `y_camera`. Rotation produces (0, 0.10). Adding origin (0.20, 0.10) yields (0.20, 0.20), the labelled point in the diagram.

The rotation changes direction; the translation changes the origin. This two-dimensional special case illustrates a transform. It is not a general three-dimensional camera-calibration implementation.

### Calculate a bounded geometric margin

All values here are centimetres. The uncertainty bounds are supplied assumptions, not quantities inferred by the function.

```python
def clearance(centre, centre_error, block_height,
              divider_height, divider_error):
    lowest_bottom = centre - centre_error - block_height / 2
    highest_divider = divider_height + divider_error
    return lowest_bottom - highest_divider

margin = clearance(16.5, 0.5, 5.0, 12.0, 1.0)
print(f"worst-case geometric clearance: {margin:.1f} cm")
```

**Expected output**

```text
worst-case geometric clearance: 0.5 cm
```

**Trace one input.** The lowest bottom is 16.5 − 0.5 − 5/2 = 13.5 cm. The highest divider is 12 + 1 = 13 cm. Returning their difference gives the depicted 0.5 cm gap.

The result concerns this block-height calculation only. Whole-arm geometry, orientation, execution error outside the stated bounds and contact dynamics remain separate questions.

## Think it through

1. A six-joint arm reaches the correct hand position but points the gripper sideways. Explain which part of pose was omitted.
2. Two inverse-kinematics solutions give the same hand pose. Describe one reason to prefer one configuration over the other in a cupboard.
3. Two hands hold a rigid box. Explain why requesting unrelated hand movements can be inconsistent with the shared object.

### Compare your reasoning

1. Hand orientation was omitted or tracked incorrectly. A pose contains orientation as well as position; reaching one point does not determine which way the fingers face.

2. Prefer a solution whose elbow and other links clear the cupboard throughout the movement and respect joint limits. Equal final hand poses do not imply equal whole-arm paths.

3. A rigid box constrains the relationship between the grasp points. Inconsistent hand requests can pull against each other or lose the grasp. Coordinated commands must respect the shared object and its contacts.

## Check your understanding

1. **Does a reachable endpoint imply a feasible movement?** No. The route, intermediate configurations, timing and constraints matter for the entire body.
2. **Is a 0.5 action portable across robots?** Only if the action semantics, scaling, frame and controller conventions are compatible. The number alone is insufficient.
3. **Does contact establish a grasp?** No. Contact can occur without secure control of the intended object; later motion can reveal slip or loss.
4. **Why separate kinematics from dynamics?** A geometric solution says where parts can be placed. It does not by itself determine the forces or dynamic response needed to execute and maintain the motion.

## Explain it in your own words

Describe one complete cup-placement movement: body, joint versus hand representation, units, reference frame, orientation, path and contact assumptions. Identify which facts would still need physical evidence.

## Optional deeper reading

[Modern Robotics: configuration space](https://modernrobotics.northwestern.edu/chapters/chapter2/) is an optional foundational textbook resource. [MuJoCo’s computation documentation](https://mujoco.readthedocs.io/en/stable/computation/) gives a more technical treatment of dynamics and contact. Neither is a required paper-reading assignment.

[Original extended notes](../../chapters/03-bodies-commands-and-contact.md) provide additional discussion. The explanation, calculations and questions above stand on their own; software exercises remain separate lab activities.
