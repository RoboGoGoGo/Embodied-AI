# 9. What Survives a Change of Robot?

Two arms stand beside the same table. One learned to place a block in a tray. The other arm is shorter and has a wrist camera rather than a fixed overhead camera. Copy the first arm’s joint commands and the second arm may not even reach the block. Yet it might benefit from knowing where to grasp it, how to approach the tray, or when to release. What, exactly, could carry over?

That question is more useful than asking whether a whole policy transfers. It lets us say which parts depend on the old body, and which are candidates for reuse.

## Move the boundary, not just the weights

Suppose a reusable skill expresses its goal as a gripper pose relative to the object. The target is not “joint 3 should be at a particular angle.” Each arm has its own controller that tries to realize the pose within its limits. Each camera also needs a way to put object estimates in a frame the controller understands. That interface creates a place for reuse. It doesn’t guarantee that every pose is reachable or that one hand can use the other’s grasp.

Consider a jaw gripper whose opening is 6 cm and a block that is 8 cm wide across the demonstrated grasp faces. More experience cannot make that particular grasp fit. Another orientation, a different strategy, or a different gripper could make the task possible. If the experiment quietly changes the task to make the demonstrated grip fit, it has not shown that the old skill transferred unchanged. Test that the target task is physically feasible, then test how much the prior experience helps with it.

## Distinguish three kinds of success

**Zero-shot performance** asks what works on the new condition without target-task adaptation. Specify what setup information was available, including calibration or a hardware specification. **Adaptation** asks how much target experience is needed to reach a defined level. Compare with a learner that starts without the source experience, and count extra information and interactions. **Retention** checks whether the updated system still performs earlier skills. A new result can improve while an old skill regresses.

Reuse can also hurt. A policy trained only with an overhead camera might rely on a view of the tray edge that the wrist camera rarely sees. Starting with those features could make adaptation slower than starting fresh. Cross-robot co-training is a way to try to get useful prior experience, not a guarantee. Open X-Embodiment reports positive transfer in some tested settings and also a setting where one cross-robot model did not outperform its robot-specific baseline. [Open X-Embodiment Collaboration, *Robotic Learning Datasets and RT-X Models*](https://arxiv.org/abs/2310.08864)

## Try it on paper

Design three held-out tests for a sorter trained with arm A and an overhead camera. In one, change only the camera. In another, change only the arm. In the third, change both. Fix the intended task and verify reachability for both arms. Run the unadapted skill, then allow each method the same target data budget. Finally, return to the source setup and check what it still does.

Write down which information an adapter may use before the trial. A camera transform provided with the system is a different source of information from a transform estimated from new task rollouts. The more clearly you describe that boundary, the more useful the result will be to someone deciding what they can reuse on their own robot.
