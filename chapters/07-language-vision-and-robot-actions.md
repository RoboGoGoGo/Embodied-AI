# 7. Language, Vision, and Robot Actions

Ask a tabletop robot to put the red object in the left tray. It picks the right object, lifts it, and drops it between the trays. On the next run, it places an object neatly in the left tray, but the object is blue. Both runs fail. The failures tell you different things.

An instruction names a desired outcome. It leaves out facts the robot must obtain from the scene, such as which object the words refer to, where the destination is, what can be grasped, and whether the placement actually happened. Connecting words to the entities and goals they refer to is a grounding problem. Carrying out that goal is also a problem of perception, control, and contact.

## From instruction to motion

One design keeps language separate from control. A selector reads the instruction and the scene, identifies a target and a destination, then calls a pick-and-place skill with those arguments. The interface makes the robot’s interpretation visible. Its limits are visible too. A selector that understands “turn the object over” can’t execute that command if no available skill can turn anything over.

Another design uses a **vision-language-action** policy, or VLA, to map observations and instructions to robot actions. RT-2, for example, expresses robot actions as tokens and trains with robot trajectories as well as vision-language tasks. That is one way to build a VLA, not an instruction to use tokens for every model. Even in a system that generates actions directly, there is still a physical interface underneath. A predicted number needs a meaning such as a joint target or a displacement in a particular frame. [Zitkovich et al., *RT-2*](https://proceedings.mlr.press/v229/zitkovich23a.html)

Timing matters too. A policy might emit a short **action chunk**, a sequence of commands to execute before asking the model again. If it emits five commands and each holds for 20 ms, a system that runs the whole chunk waits 100 ms before consulting the policy again. A local controller may still be reading sensors and enforcing limits during those 100 ms. When comparing two systems, record what gets to react, and when. A larger model that is consulted less often isn’t necessarily seeing a fresher world.

## Try it on paper

Design four test groups by crossing familiar and novel wording with familiar and novel object appearances. Keep the intended sorting rule, permitted motion, and evaluation budget the same. Randomize object positions across groups so the robot can’t rely on “the red object is on the right.” For each rollout, record whether it selected the right object, grasped it, and released it in the right tray. For a system that doesn’t emit an explicit object choice, agree beforehand on how to infer it from the observed interaction and mark ambiguous attempts separately.

If novel wording causes the robot to grasp more wrong objects while valid grasps still place well, the next investigation should focus on interpretation or selection. If it identifies novel objects but drops them more, look at the grasp and placement stages. Both cases may get the same total success rate. Breaking out the stages tells you which capability is failing, which is what you need to decide what to improve next.

## What a pretrained model brings with it

OpenVLA combines pretrained visual and language components with robot trajectory training. Its authors describe fine-tuning it for new robot setups and release checkpoints and training code. That makes it a useful example of starting from a shared policy rather than collecting enough demonstrations to train a large model from scratch. But a fine-tuned result depends on the new data and training budget. It belongs in a different column from a result obtained with the original checkpoint and no target-task updates. [Kim et al., *OpenVLA*](https://arxiv.org/abs/2406.09246)

The π₀.₅ paper combines several kinds of data, including semantic subtask information and low-level robot actions. Its experiments report household manipulation in homes that were new to the evaluated system. That is evidence about holding out environments on the tested tasks and setup. It does not mean a model that can select the next chore has learned to drive arbitrary joints. When a paper says *generalization*, find the unit that was held out. A new instruction, a new object, a new room, and a new robot are different experiments. [Physical Intelligence et al., *π₀.₅*](https://arxiv.org/abs/2504.16054)

### Inspect the action contract

Suppose an action output is `0.5` on the horizontal axis. If your wrapper treats it as half of a 4 cm displacement range, it commands a 2 cm move. If a second system interprets it as half of a 4 cm/s velocity range and holds it for 20 ms, it requests only 0.04 cm of travel during that interval. The numbers match at the model boundary. The motions differ by a factor of 50 even before the hardware responds. Record the processor, camera layout, units, coordinate frames, action scaling and clipping, gripper convention, and action period next to the checkpoint.

You can use the same separation to evaluate the model. Give a skill controller the correct target from an independent annotator to see whether it can perform the motion at all. For a modular system, you can also give the language selector a reliable scene description to isolate the effect of visual grounding. Keep the full end-to-end rollout as the main test. An oracle-input run diagnoses a bottleneck. It does not count as a success under the robot’s normal observations.
