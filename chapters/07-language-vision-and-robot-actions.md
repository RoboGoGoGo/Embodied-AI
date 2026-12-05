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
