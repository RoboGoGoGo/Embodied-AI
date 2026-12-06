# 9. What Survives a Change of Robot?

Separate interface compatibility, adaptation and retained skill.

**Course:** Embodied AI Basics. **Format:** Illustrated reading.

## What you will learn

By the end, you should be able to separate interface compatibility, adaptation and retained skill.

## The idea

Transfer asks what remains useful when the task, environment, body or sensors change. Some knowledge is about a goal, such as placing a cup on a support. Some is about visual appearance. Some is closely tied to a particular controller or body.

![A fixed arm and a mobile manipulator illustrate a shared manipulation goal with different movement and sensing requirements.](../../assets/basics/09-transfer-and-bodies.webp)

*A fixed arm and a mobile manipulator illustrate a shared manipulation goal with different movement and sensing requirements. AI-generated illustration.*

A fixed arm may reach an object relative to a stationary base. A mobile manipulator may first need to drive, estimate its position and transform the object location into the arm’s frame. Copying the same list of joint angles across them would not preserve the meaning of the movement.

An **adapter** can translate an interface or correct a known calibration. **Adaptation** can also include updating model or policy parameters using target experience. Record which form was used; successful installation or compatible tensor shapes alone are not evidence of transferred skill.

After adapting to a target setting, test the original setting again. **Retention** asks what earlier capability remains. An improvement on a new setting can come with a loss on the old one. The amount of target data, human engineering and interaction belongs in the comparison.

## Work it through

A source controller expects 20 cm of travel per command. A new floor produces 14 cm. Changing the gain estimate may help the new setting, but it does not show that the controller would work with a different gripper, camera geometry or balance requirement.

Now imagine moving a camera without moving the block. Its image coordinates change while the block’s table coordinates stay the same. A coordinate transform can repair that geometric mismatch without retraining the whole policy. A failed grasp caused by a weaker gripper is a different problem.

## Think it through

For a camera relocation, a new gripper and a changed floor, name one affected assumption in each case. Explain why a single universal correction may not address all three.

## Check your understanding

If the new robot accepts the same file, has cross-robot transfer been demonstrated?

**Suggested answer.** No. File compatibility establishes an interface property. Skill transfer requires successful execution under a declared target setup and comparison.

## Explain it in your own words

Separate shared goals, body-specific actions, adaptation costs and retained earlier capability.

## Optional deeper reading

[Original extended notes](../../chapters/09-what-survives-a-change-of-robot.md) expand the discussion. This lesson’s explanation and questions stand on their own.
