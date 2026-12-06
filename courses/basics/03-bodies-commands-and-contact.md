# 3. Bodies, Commands, and Contact

Read units and coordinate frames before issuing a command.

**Course:** Embodied AI Basics. **Format:** Illustrated reading.

## What you will learn

By the end, you should be able to read units and coordinate frames before issuing a command.

## The idea

An embodiment is the robot’s body together with its sensors and ways of acting. The same task can demand different actions from different embodiments.

![A fixed arm, wheeled robot, quadruped and humanoid illustrate different bodies, sensors and ways of moving.](../../assets/basics/03-robot-bodies.webp)

*A fixed arm, wheeled robot, quadruped and humanoid illustrate different bodies, sensors and ways of moving. AI-generated illustration.*

A fixed **robot arm** reaches within a limited region around its base. A **wheeled robot** can travel across a floor but may not be able to manipulate an object. A **quadruped** coordinates four legs and contacts with the ground. A **humanoid** must coordinate balance, stepping and any manipulation it performs. A mobile manipulator combines a moving base with an arm. An appearance alone does not tell you what a robot can reliably do.

Actions need an agreed meaning. A command might specify a joint angle, a gripper opening, a hand position or a desired base velocity. Those are different interfaces. A position also needs units and a reference frame: “right” in the camera image need not be the robot’s right.

Contact adds another layer. A hand can reach the correct position yet miss a grasp. A carried object can collide, slip or be released too high. Separate the requested command, the motion of the body and the resulting state of the object.

## Work it through

A coordinate of 0.30 m means 30 cm. Reading it as 0.30 cm would request a very different movement.

For a block 5 cm tall resting on a table at height zero, its centre is 2.5 cm above the table. If its centre passes over a 12 cm divider, the centre must be higher than 14.5 cm for the bottom to clear it; an actual motion also needs a suitable clearance margin. Reaching a coordinate is not enough to establish a collision-free whole-body movement.

## Think it through

Choose two bodies in the picture. Explain how each could approach a closed door, what it could observe and which additional capability it might need to open it.

## Check your understanding

Does a robot with two arms automatically know how to use them together?

**Suggested answer.** No. Coordinated control, sensing, training or programming, and suitable evaluation are still needed. The body creates possibilities and constraints, not a guarantee of competence.

## Explain it in your own words

Describe one task using a goal, a suitable body, relevant sensors and an action interface with clear units.

## Optional deeper reading

[Original extended notes](../../chapters/03-bodies-commands-and-contact.md) expand the discussion. This lesson’s explanation and questions stand on their own.
