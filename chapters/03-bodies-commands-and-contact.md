# 3. Bodies, Commands, and Contact

A robot arm lowers a part into a tray. In free space, the hand follows its target. On the tray, it stops moving even though the target is still farther down. If you watch only the position trace, it looks as if the arm is ignoring the command. It may be doing exactly what its controller asks while building up force against the tray.

Contact changes what a command means in practice. That matters to a hand-written controller and a learned policy alike. Neither can reason reliably about action if its interface hides what actually gets executed.

## Three descriptions of one action

“Place the part in the tray” is a task goal. “Move the gripper two centimeters down relative to the table” is a motion target. The motor-level commands that attempt that motion are something else again. You can keep the task goal fixed while changing the controller or even the robot body. But swapping devices does not automatically preserve the motion or the force.

A useful action specification answers questions a phrase like *move down* leaves open. Is down defined in the table’s frame or the gripper’s frame? Is the input a displacement or a velocity? How long does one command apply? What happens if the target is unreachable or a limit intervenes? Log both the requested action and the action the controller actually applies. Without that distinction, a clipped command can look like an error in learning.

## What changes when the hand touches

Imagine a toy arm moving straight down onto a pad. Below the point of first contact, model the pad as a spring. Every additional millimeter of compression on a soft pad produces 0.5 newtons of force. On a firmer pad it produces 2 newtons. This is a static arithmetic model, not a model of impact or of a physical robot’s stopping behavior.

Give the position controller a target 8 mm past first contact. If it reaches the target, the soft pad pushes back with 4 N. The firm pad pushes back with 16 N. The desired displacement was identical. The resulting force was not. An arm can use a different control objective during contact, such as maintaining a measured force or behaving compliantly rather than insisting on a fixed position. [Lynch and Park, *Modern Robotics*, Chapter 11](https://modernrobotics.northwestern.edu/chapters/chapter11/)

## Try it on paper

Add an idealized rule that stops compression at the first point where contact force reaches 6 N. Which pad reaches the full 8 mm target? Where does the other one stop?

The soft pad reaches the target at 4 N. The firm pad reaches 6 N at 3 mm, before its target. If the trace ends at 3 mm, the position error alone makes the controller look worse than it is. The force reading and limit event reveal why it stopped. In a real system, sensing delay, momentum, and the actual controller matter, so the calculation tells us nothing about a guaranteed peak force.

For the tabletop sorter in the next chapter, we’ll command skills such as moving, grasping, and releasing. As you watch those skills succeed or fail, keep asking which layer failed. A sound goal can still be handed to the wrong coordinate frame, an unreachable grasp, or a motion controller that has reached its limit.
