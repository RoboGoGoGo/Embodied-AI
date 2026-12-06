# 7. Make a Robot Follow a Motion

Connect tracking error, timestep, bounded commands and simple dynamics to closed-loop robot motion.

**Course:** Embodied AI Intermediate. **Week:** 7 of 16. **Format:** Concept session, worked-example session and CPU lab.

## What you will learn

- Interpret proportional feedback with physical units and limits.
- Predict when an ideal discrete feedback rule contracts its error.
- Distinguish geometric motion, dynamics and contact requirements.

## The idea

The same controller works at one update rate but oscillates after its timing changes. Which mathematical relationship explains the difference?

![Tracking error produces a velocity request that must be interpreted through a timestep, limits and actual actuator response.](../../assets/intermediate/diagrams/07-mechanism.png)

*Mechanism diagram: Tracking error produces a velocity request that must be interpreted through a timestep, limits and actual actuator response.*

### Define the controlled quantity and clock

Suppose a one-dimensional hand coordinate is $x_t$ and the target is $x^\star$, both in metres. Error is $e_t=x^\star-x_t$. A proportional controller asks for velocity based on that error:

$$
v_t=\operatorname{clip}(k e_t,-v_{\max},v_{\max}),\qquad
x_{t+1}=x_t+\Delta t\,v_t.
$$

Gain $k$ has units of inverse seconds; velocity has metres per second; timestep $\Delta t$ has seconds. Clipping limits the requested velocity in this teaching integrator. A real controller must track the request through its actuator dynamics and measurement delays. Multiplying a displacement by the timestep again would produce a different, incorrectly interpreted update.

### Derive one stability condition

Ignore saturation and delay for a moment, and hold the target fixed. Substitute the control rule into the position update:

$$
e_{t+1}=(1-k\Delta t)e_t.
$$

The ideal error contracts in magnitude if $|1-k\Delta t|<1$, or $0<k\Delta t<2$. When the factor is negative, the sign alternates while the magnitude may still shrink. At a factor of −1 the ideal error persists as an oscillation. Outside that interval it grows. This derivation concerns the stated unconstrained integrator; saturation, inertia and delay change the system and require their own analysis.

### Motion geometry is not a force model

Forward kinematics relates joints to poses. Dynamics relates forces and torques to changes in motion. A scalar translating mass obeys $F=ma$ in a simple inertial model. For an arm, the model must account for coupled links, gravity and contacts. A desired hand trajectory does not by itself specify all required actuator torques.

Static friction can resist motion up to a contact-dependent bound; slip and loss of support can change the task state. Carrying an object requires control of that object, not merely tracking the empty hand. A two-arm carry also couples the contact motions and loads. Preserve these distinctions when interpreting an apparently accurate hand trace.

### A path needs feasible timing

A path specifies a geometric route; a trajectory attaches time to it. Joint velocity and acceleration constraints may rule out a fast timing even when the route is clear. Obstacles must be checked against relevant bodies throughout the motion. A state-feedback tracker and a collision-free planner solve different parts of this problem and often work together.

Begin experiments with a declared controller, timestep and limits. Change one factor at a time. A decrease in endpoint error may coexist with extra oscillation, longer completion time or lost object support. Plot the trajectory and action trace alongside the final task outcome rather than reducing every comparison to one last coordinate.

## Work it through

With $k=2$ s⁻¹ and $\Delta t=0.1$ s, the unconstrained error factor is 0.8. Starting from 1 m error, the next errors are 0.8 and 0.64 m. With gain 25 at the same timestep, the factor is −1.5 and the ideal unconstrained error grows while alternating sign.

In the bounded lab, the velocity is capped at 0.5 m/s. Starting at x = 0 with target 1 m, the first position increment is therefore 0.05 m, rather than the uncapped 0.20 m. This does not contradict the ideal calculation: it is a different, explicitly saturated update.

![Executed bounded-integrator position traces compare gains 0.5 and 2.0 under the same timestep and velocity limit.](../../assets/intermediate/diagrams/07-example.png)

*Worked-example figure: Executed bounded-integrator position traces compare gains 0.5 and 2.0 under the same timestep and velocity limit.*

## Read the code

These Python examples are self-contained. Trace the supplied inputs before comparing the expected output; the separate CPU lab provides the complete reference exercise.

### Inspect the ideal error factor

```python
dt = 0.1
for gain in [2.0, 25.0]:
    factor = 1-gain*dt
    print(f"gain {gain:g}: factor {factor:.2f}, contracts {abs(factor) < 1}")
```

**Expected output**

```text
gain 2: factor 0.80, contracts True
gain 25: factor -1.50, contracts False
```

**Trace one input.** For gain 2 the factor magnitude is 0.8. For gain 25 it is 1.5. The latter violates the contraction condition of this ideal unconstrained model.

### Apply a bounded velocity command

```python
x, target, dt, gain = 0.0, 1.0, 0.1, 2.0
requested = gain*(target-x)
velocity = max(-0.5, min(0.5, requested))
x_next = x + dt*velocity
print(f"requested: {requested:.2f} m/s")
print(f"applied: {velocity:.2f} m/s")
print(f"next position: {x_next:.2f} m")
```

**Expected output**

```text
requested: 2.00 m/s
applied: 0.50 m/s
next position: 0.05 m
```

**Trace one input.** The raw request is 2 m/s, which exceeds the supplied bound. Apply 0.5 m/s for 0.1 s to move the teaching coordinate by 0.05 m.

## Your task

Run the reference from the repository root using Python and its standard library. No robot, GPU or external package is required:

```sh
python3 -B labs/semester.py --week 7 --seed 0 --output runs/semester/week-07.json
```

Before running, write a prediction. Then inspect the JSON result, change one declared condition and retain both outputs. A controller derivation, a timestep/gain comparison and trajectory/action plots with model limitations.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=reach). Compare two waypoint spacings or action budgets while keeping starts fixed; distinguish the kinematic teaching steps from the separate velocity-integrator lab.

The browser provides a separate deterministic kinematic analogy with structured state, swept hand/carried-block checks and seeded starts. It does not execute the Python learner, perform camera perception or simulate full robot dynamics. Keep its outcomes separate from the CPU learning records.

## Check your understanding

1. Derive the error factor for k = 5 and dt = 0.1.

2. Why must a gain be interpreted together with the update rate?

3. Does geometric clearance prove that a loaded arm can follow the trajectory?

4. What should be plotted in addition to final position error?

### Compare your reasoning

1. The factor is 1 − 0.5 = 0.5, so the ideal unsaturated error halves each step.

2. The discrete dynamics depend on their product; delays and actuator response also change the effective system.

3. No. Load, contact, actuator capacity and dynamic tracking remain untested by a geometric check.

4. Include position/error over time, commands, saturation, relevant object/contact observations and task outcomes.

## What to submit

A controller derivation, a timestep/gain comparison and trajectory/action plots with model limitations. Include the predicted result, executed output, exact source/candidate identity, assumptions and at least one failure or untested condition.
