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

## Run adaptation and retention separately

The [transfer lab](../labs/transfer.py) makes the retention tradeoff visible with the rover's fitted motion coefficient:

```sh
python3 -B labs/transfer.py
```

The source rover moves 20 cm under a full command; the target moves 26 cm. Each evaluation permits one movement command and checks a 2 cm tolerance at six starting gaps. Adaptation gets one full-command probe from a different starting gap of 60 cm, with exact displacement measurement.

| Method | Target adaptation probes | Source successes | Target successes |
| --- | ---: | ---: | ---: |
| Keep the source coefficient | 0 | 6/6 | 1/6 |
| Overwrite the coefficient with the target fit | 1 | 1/6 | 6/6 |
| Keep one coefficient for each identified rover | 1 | 6/6 | 6/6 |

The last row succeeds because it preserves the source coefficient and routes each rover to the matching model. The rover identity is supplied; discovering which body is attached is not part of the test. The extra memory and that routing information belong in the method description. If the router picks the wrong coefficient, keeping both models won't rescue the command.

This example also shows why an adaptation result can be easier than it sounds. Under a constant-gain model and perfect observations, one probe determines the target coefficient. A learner starting without source experience could fit it from that same probe. The table establishes adaptation and retention under these assumptions; it doesn't establish that source experience reduced the target learning cost. Add noise, nonlinearity or a richer action interface before using it to ask harder questions about useful prior knowledge.

## Choose what to share

Our pose interface shares an explicit skill description, leaving each controller to handle its own joints. Another approach shares learned model parameters and gives the network a representation of the robot’s observations and actions. CrossFormer reports a single set of learned weights used to control multiple represented kinds of robots without manually aligning all observation and action spaces. Sharing parameters across bodies in the training mix is different from executing successfully on a body excluded from that mix. To test the second claim, identify the held-out body before training and record what robot-specific setup you allowed. [Doshi et al., *Scaling Cross-Embodied Learning*](https://arxiv.org/abs/2408.11812)

Domain randomization teaches a system with simulated variations so it depends less on a particular look or set of dynamics. Tobin and colleagues used randomized simulated images to train a detector for real-world object localization and used that detector in a grasping demonstration. That is a useful example of transfer in the perception component. It doesn’t imply that randomizing the rendering also teaches a robot the correct forces under a change of friction. If the sorter that works in simulation fails on a table, vary the camera and the contact conditions separately before deciding what data to collect. [Tobin et al., *Domain Randomization for Transferring Deep Neural Networks from Simulation to the Real World*](https://arxiv.org/abs/1703.06907)

### Read an adaptation curve

Start two learners on the new arm. One gets the source policy. The other gets no source experience. Give both the same target demonstrations in the same order and evaluate on the same untouched trials before training and at intervals afterward. If the transferred learner starts above the other one but ends at the same score, it may still be useful when target data is scarce. If it starts worse but later passes the baseline, the cost at small budgets matters. Report the cost of source pretraining separately. A curve against new target data answers how useful an existing prior is, not which path used fewer resources end to end.

Repeat a source skill after target adaptation. If the prior made the new arm useful sooner but retraining degraded the original arm, the result shows faster acquisition accompanied by a loss of retention. A single average over old and new robots can make that trade disappear. Keep the two outcomes separate.

## Count what moved and what had to change

SeeingTouch offers a clean way to describe a partial transfer. On two tasks tested with two tactile sensors absent from policy training, its predictive variant averaged 65% success, with 20 trials for each task–sensor pairing. The task policies were not fine-tuned for the new sensors. The input was still adapted by mapping each sensor’s measurements into a common display format. That is useful transfer of a fixed policy through a changed interface, not unmodified sensor input or transfer to an arbitrary robot arm. [Zhang et al., *SeeingTouch*, §§III-A, V, Table V](https://arxiv.org/abs/2612.06044v1)

*The Embodiment Gap in Robot Foundation Models* proposes asking two questions together. What structure was reused, and where did work remain to make it execute on the target robot? The authors survey systems and give a qualitative accounting scheme, not a ranking of methods or an experimental estimate of adaptation effort. On our sorter, a skill target can transfer while a coordinate transform needs calibration, a gripper needs a fresh contact test, or a decision rule needs new examples. These changes have different costs and belong in different records. [Domae et al., *The Embodiment Gap in Robot Foundation Models*, §3 and reporting appendix](https://arxiv.org/abs/2608.18433v1)

Add a row to the experiment report for each kind of target-specific work. Name what stayed fixed, what you changed by hand or learned, how much target data it took, and how much setup time it used. Keep evaluation rollouts separate from adaptation rollouts. “Zero-shot with a calibrated adapter” and “adapted with 20 target demonstrations” are both useful descriptions. Neither should be shortened to “the model transfers” if the distinction matters to the next person trying it.
