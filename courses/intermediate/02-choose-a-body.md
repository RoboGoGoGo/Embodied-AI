# 2. Choose a Body and Its Capabilities

Relate joints, reach, tools, action units and coordinated bodies to the task a robot can execute.

**Course:** Embodied AI Intermediate. **Week:** 2 of 16. **Format:** Concept session, worked-example session and CPU lab.

## What you will learn

- Compare configuration, hand pose and controllable action variables.
- Identify reach and contact constraints before selecting a learning method.
- Explain how mobile and coordinated bodies alter the action contract.

## The idea

A policy produces the right-shaped action array for a new arm, yet the target remains unreachable. What did the interface check leave out?

![The body, controller, task and sensing interface jointly determine what a requested action can mean.](../../assets/intermediate/diagrams/02-mechanism.png)

*Mechanism diagram: The body, controller, task and sensing interface jointly determine what a requested action can mean.*

### The body is part of the problem

A fixed arm changes hand position through connected links and joints. A mobile base changes where the arm can operate. A two-arm system may control the same object at two contact points. A robot body determines more than the number of output values: it changes feasible motions, contact relationships, limits and sensing geometry.

Distinguish a **configuration**, which describes the joint and base variables, from the **pose** of a particular link or tool. Pose includes orientation. The hand may reach the same point with two elbow arrangements, and their paths can collide with different obstacles. A motor count alone does not establish independent degrees of freedom because mechanisms can couple motion.

### Ask what the controller accepts

An interface might request joint position in radians, joint velocity in radians per second, Cartesian displacement in metres or actuator torque. A normalized scalar has no physical meaning until its conversion is declared. State whether an action is absolute or relative, which frame defines its axes, how often it is applied and what saturation does.

For a two-link planar arm with positive link lengths $l_1$ and $l_2$, the ideal unconstrained radial reach satisfies

$$
|l_1-l_2|\leq r\leq l_1+l_2.
$$

Here $r$ is distance from the shoulder to the requested point, and all three lengths share a unit. This is a geometric bound, not a certificate that a pose is feasible. Joint limits, orientation, collision and obstacles may further restrict it. We will derive the hand position from angles in week 5.

### Contact and load change the requirements

A tool can extend geometric reach while increasing load and changing the working tip. A static load of mass $m$ at horizontal lever arm $r$ contributes a gravitational moment approximately $m g r$ about the relevant horizontal axis. This simple relation introduces why the same pose can require different effort. It omits other link masses, acceleration and controller details; those must be included in a complete dynamics calculation.

A two-arm grasp introduces a shared constraint: the contact-point relationship must remain compatible with the object. Two independently reasonable commands may pull against each other when both hands hold one rigid box. Likewise a mobile manipulator needs a declared relationship between base pose and arm coordinates. Extra actuators add capabilities and coordination requirements together.

### Compare bodies through task requirements

For each candidate body, list the required work region, tool orientation, load, support contacts and observations. Then distinguish “not physically feasible,” “feasible but not well controlled” and “controlled but not yet learned.” Data collection cannot repair an unreachable request. A body that can perform a teleoperated attempt still needs evidence that an autonomous policy can repeat it.

Use the browser exercise to inspect waypoint and hand/object relations. Its kinematic hand model does not expose real arm joint torques or establish the reach of a particular hardware robot. The geometric calculations in this week supply a separate small body model.

## Work it through

With $l_1=0.30$ m and $l_2=0.20$ m, the ideal radial range is 0.10–0.50 m. A target 0.60 m from the shoulder lies outside that range. A target 0.40 m away passes this one necessary check, but its orientation and route remain untested.

For an isolated 0.5 kg point load at a 0.20 m horizontal lever arm, use $g=9.81$ m/s². The gravitational moment is 0.981 N·m. Doubling the lever arm doubles that contribution even though the load mass is unchanged.

![The two-link radial workspace extends from 0.10 to 0.50 metres; a target at 0.60 metres is outside the ideal range.](../../assets/intermediate/diagrams/02-example.png)

*Worked-example figure: The two-link radial workspace extends from 0.10 to 0.50 metres; a target at 0.60 metres is outside the ideal range.*

## Read the code

These Python examples are self-contained. Trace the supplied inputs before comparing the expected output; the separate CPU lab provides the complete reference exercise.

### Check ideal radial reach

```python
l1, l2 = 0.30, 0.20
for radius in [0.40, 0.60]:
    reachable = abs(l1 - l2) <= radius <= l1 + l2
    print(f"{radius:.2f} m: {reachable}")
```

**Expected output**

```text
0.40 m: True
0.60 m: False
```

**Trace one input.** The link lengths give a 0.10–0.50 m radial interval. The Boolean result concerns this necessary geometric condition only.

### Compute one load contribution

```python
mass_kg = 0.5
gravity_m_s2 = 9.81
for lever_m in [0.20, 0.40]:
    torque = mass_kg * gravity_m_s2 * lever_m
    print(f"load moment: {torque:.3f} N m")
```

**Expected output**

```text
load moment: 0.981 N m
load moment: 1.962 N m
```

**Trace one input.** For the first lever arm, multiply 0.5 × 9.81 × 0.20. The second doubles the moment. This is not the complete actuator torque of an arm.

## Your task

Run the reference from the repository root using Python and its standard library. No robot, GPU or external package is required:

```sh
python3 -B labs/semester.py --week 2 --seed 0 --output runs/semester/week-02.json
```

Before running, write a prediction. Then inspect the JSON result, change one declared condition and retain both outputs. A comparison of two body/action interfaces, a radial-reach calculation and a list of physical constraints not tested by that calculation.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=reach). Inspect the teaching hand workspace and units, then distinguish its waypoint contract from a real arm joint-space model.

The browser provides a separate deterministic kinematic analogy with structured state, swept hand/carried-block checks and seeded starts. It does not execute the Python learner, perform camera perception or simulate full robot dynamics. Keep its outcomes separate from the CPU learning records.

## Check your understanding

1. What additional facts are needed after a point passes the radial reach check?

2. Why does a longer tool affect both geometry and dynamics?

3. Can two single-arm policies necessarily carry a box together?

4. A command 0.5 is accepted by two robots. What must match before comparing execution?

### Compare your reasoning

1. Check requested orientation, joint limits, whole-body path, obstacles, self-collision and relevant load/contact constraints.

2. It changes the working-tip transform and can change lever arms, inertia and contact geometry.

3. No. Their contact motions, timing and loads must be compatible with the shared object. Independent action validity is insufficient.

4. Declare physical scaling, units, frame, absolute/relative meaning, update rate and controller conventions.

## What to submit

A comparison of two body/action interfaces, a radial-reach calculation and a list of physical constraints not tested by that calculation. Include the predicted result, executed output, exact source/candidate identity, assumptions and at least one failure or untested condition.

## Optional deeper reading

[Modern Robotics, configuration space](https://modernrobotics.northwestern.edu/chapters/chapter2/) is optional foundational reading; it is not a recent-paper assignment.
