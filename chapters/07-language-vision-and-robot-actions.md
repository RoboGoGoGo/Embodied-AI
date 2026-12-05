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

### Hold the scene fixed and change the request

Place a red block and a blue block on the same table. Ask for the red block, reset to the same initial state, then ask for the blue one. A policy that always chooses the red block can pass the first trial without following the instruction. Passing both is stronger evidence that the request changes what it does. Use the same reset to avoid giving away the answer through the scene itself.

ManipScope applies this test in simulation. The authors report that ten evaluated checkpoints followed every applicable target reassignment in just 39 of 1,000 starting-state evaluations pooled across those checkpoints. They also use gripper records and source-task tests to distinguish a wrong selection from an incidental touch or a missing manipulation skill. Two other evaluated checkpoints did follow color in a specific scene. The result is evidence about those checkpoints and tasks, not a claim that every language-conditioned policy ignores text. [Li et al., *ManipScope*, §5.3, Table 4](https://arxiv.org/abs/2611.27305v1)

## Change the rule, not only the wording

“Put red in the left tray” and “Put the red block on the left” can name the same rule. Passing both tells us something about wording. Now give the robot a different rule: red belongs on the right. The scene, permitted actions and object appearances can stay fixed. A robot that repeats its familiar sorting habit will fail even if it recognizes every word and every object.

Use two rules and two layouts. In layout A, the red block starts near the left tray. In layout B, it starts near the right tray. Cross both layouts with both rules. A shortcut based on the nearest tray cannot satisfy every cell. Agree beforehand on how to identify the selected object and destination; do not infer a correct interpretation just because the robot touched the requested color on its way elsewhere.

ICLWorld tests agents with different task rules supplied through text or demonstration videos. Its diagnostic ablation asks a rule question before the corresponding execution. The evaluated agents can answer that question correctly yet fail to carry out the task. Its robot-use trials are simulated, and its published limitations restrict the scope of the benchmark. The result motivates separate interpretation and execution checks; it does not establish that verbal answers reveal every relevant internal representation. [Liu et al., *ICLWorld*, §§3.4, 4.4 and 6](https://arxiv.org/html/2611.32649v1), [public code](https://github.com/ICLWorld/ICLWorld)

For our sorter, save the supplied rule, any stated interpretation, the actions and the final object locations. Compare a fixed rule, a rule that changes between episodes, and a missing-rule control. Give each method the same opportunity to observe the rule. Changing model weights, storing a corrected rule in context, and manually rewriting the skill program are three different interventions. A successful run alone won't tell you which one happened.

### Do not let the instruction disappear during the task

Suppose the robot correctly says that red belongs on the right, then a recovery routine places every dropped block in the left tray. The initial grounding can be right while a later component loses the goal. Pass the desired object and destination through the recovery interface, and check them again at completion. This is one reason to retain an explicit task description alongside the motion program, even when a learned policy produces the actions.

## What a pretrained model brings with it

OpenVLA combines pretrained visual and language components with robot trajectory training. Its authors describe fine-tuning it for new robot setups and release checkpoints and training code. That makes it a useful example of starting from a shared policy rather than collecting enough demonstrations to train a large model from scratch. But a fine-tuned result depends on the new data and training budget. It belongs in a different column from a result obtained with the original checkpoint and no target-task updates. [Kim et al., *OpenVLA*](https://arxiv.org/abs/2406.09246)

The π₀.₅ paper combines several kinds of data, including semantic subtask information and low-level robot actions. Its experiments report household manipulation in homes that were new to the evaluated system. That is evidence about holding out environments on the tested tasks and setup. It does not mean a model that can select the next chore has learned to drive arbitrary joints. When a paper says *generalization*, find the unit that was held out. A new instruction, a new object, a new room, and a new robot are different experiments. [Physical Intelligence et al., *π₀.₅*](https://arxiv.org/abs/2504.16054)

### Inspect the action contract

Suppose an action output is `0.5` on the horizontal axis. If your wrapper treats it as half of a 4 cm displacement range, it commands a 2 cm move. If a second system interprets it as half of a 4 cm/s velocity range and holds it for 20 ms, it requests only 0.04 cm of travel during that interval. The numbers match at the model boundary. The motions differ by a factor of 50 even before the hardware responds. Record the processor, camera layout, units, coordinate frames, action scaling and clipping, gripper convention, and action period next to the checkpoint.

You can use the same separation to evaluate the model. Give a skill controller the correct target from an independent annotator to see whether it can perform the motion at all. For a modular system, you can also give the language selector a reliable scene description to isolate the effect of visual grounding. Keep the full end-to-end rollout as the main test. An oracle-input run diagnoses a bottleneck. It does not count as a success under the robot’s normal observations.

## Track which step the instruction is on

“Put the red block in the tray, then close the drawer” demands more than identifying red. Once the block is in the tray, the system needs to infer that the next instruction is active. Relate2Act predicts the active command and the objects playing the source and destination roles, then gives their geometry to a motion policy. Its authors report 63.3% full-task success versus 23.3% for 3D Diffuser Actor on their real-world three-subtask group. On the shorter groups, results were much closer. Their failure analysis still finds mistakes in recognizing which command is active, as well as failures that can follow from missing detections or drifting object tracks. An explicit interface makes those mistakes easier to see, not impossible. [Ekpo et al., *Relate2Act*, §§7.1, 7.5–8](https://arxiv.org/abs/2612.02433v1)

For our sorter, log the instruction the system believes is active before every replan. If the robot opens the drawer again after putting the block away, the motion may be excellent and the progress estimate wrong. Compare full-task completion with completion of each next step *given* that the previous step succeeded. That tells you whether the sequence breaks early or whether a useful primitive isn’t being called at the right time.
