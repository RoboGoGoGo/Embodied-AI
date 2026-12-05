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

## Use a frame, not a guess

Imagine reusing the sorter with a camera that has been turned 90 degrees on its mount. On the old camera view, moving the gripper to the right meant moving right in the table frame. In the rotated view, the same image direction might correspond to moving away from you on the table. Treating a pixel offset as a table-frame command can send a capable arm in the wrong direction. If the camera moves with the wrist, even a mapping that worked at one wrist pose may be wrong at the next.

A robot arm’s **forward kinematics** tells us where its hand is for a set of joint positions. The inverse problem asks which joint positions could place the hand at a desired pose. There may be several solutions or none within the robot’s limits. Kinematics can tell you whether a pose is reachable in a model. You still need to account for obstacles, motion limits, and contact along the path. This is why a shared task-space target makes skills easier to reuse but does not make all bodies interchangeable. [Lynch and Park, *Modern Robotics*, Chapter 6](https://modernrobotics.northwestern.edu/chapters/chapter6/)

## Diagnose from the first disagreement

If the sorter pushes a block away instead of grasping it, find the first point at which its trace diverged from what you expected. A target already off to the side points upstream to perception or to the frame conversion. A sensible target that never reaches the controller points to execution or an interface mismatch. A correct approach followed by a sudden force change points to contact. No single trace proves which mechanism is at fault. It does tell you what to isolate next.

There is a useful controlled comparison here. Keep the high-level policy and scene fixed. Replay the same target first with the frame conversion you used during training, then with the camera deliberately rotated and the conversion corrected. If the behavior only returns after correcting the conversion, you have evidence about the interface. You don’t yet have evidence that the policy has learned to adapt to a camera it has never seen.

## On hardware, touch can change the action

Two containers look the same, but one is full. The images can tell the arm where to grasp. They may not tell it how the object shifts when lifted. A policy that can sense the contact and adjust force has a different action interface from one that can only close the gripper to a preset position.

VTLA-RL couples images of tactile deformation with a policy that issues motion and grip-force targets. The team initializes the policy on mixed real and simulated demonstrations, then uses simulated reinforcement learning before testing on hardware without further real-world fine-tuning. In the highest tested mass tier, the full policy succeeded in 70% of 20 trials pooled across the tested tasks, compared with 35% for its supervised initialization. That is a comparison of the full post-training method against its starting policy. The small test doesn’t tell us that every gain came from touch or that the same policy works with a different gripper. [Wu et al., *VTLA-RL*, §§3.3, 4.4, Table 7](https://arxiv.org/abs/2611.28752v1)

For the sorter, separate two questions. Can the policy **observe** contact changes, and can it **act** on them? Use the same task to compare a policy with and without touch while preserving the available actions. Then compare force-adjusting and position-only actions under the same observations. If you change both interfaces at once, a gain tells you the combined system helped. It won’t say which connection was missing.

For the tabletop sorter in the next chapter, we’ll command skills such as moving, grasping, and releasing. As you watch those skills succeed or fail, keep asking which layer failed. A sound goal can still be handed to the wrong coordinate frame, an unreachable grasp, or a motion controller that has reached its limit.
