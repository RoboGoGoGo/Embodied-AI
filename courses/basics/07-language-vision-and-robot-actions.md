# 7. Language, Vision, and Robot Actions

Turn an instruction into observable object-state goals.

**Course:** Embodied AI Basics. **Format:** Illustrated reading. **Study time:** about 25–40 minutes, including the questions.

## What you will learn

- Translate an instruction into target objects, relations, stages and observable completion conditions.
- Distinguish language understanding, perception, action representation and physical execution.
- Explain what VLM and VLA interfaces do, including the limits of fluent explanations and action chunks.

## The idea

The instruction changes from red block to green block, but the robot repeats its old routine. What would genuine instruction following need to change?

“Put the red block in the blue tray” is a compact instruction. It leaves the robot to identify the correct block, locate a suitable destination, choose a feasible grasp and execute several movements. Language, visual interpretation and control are connected, but success in one of them does not establish success in the others.

![A red target, green distractor and blue destination make object selection and the requested placement relation distinct questions.](../../assets/basics/07-language-grounding.webp)

*A red target, green distractor and blue destination make object selection and the requested placement relation distinct questions. AI-generated illustration.*

### Grounding connects words to a particular situation

**Grounding** connects a description to the objects, relations and actions relevant in the current world. In the pictured scene, “red block” should select the red object rather than the green distractor. “Blue tray” identifies a destination. “In” describes a desired relation, not a motor direction.

A useful task representation can separate the target object, reference or destination object, requested relation, current stage and completion condition. This decomposition is an explanation tool, not a requirement that every model implement five separate modules.

For a mobile robot told to “bring the cup to the person by the door,” grounding must also identify the person, door, cup and destination context. The same word can refer to different objects across scenes. The robot needs current evidence, not only an association learned from a common training arrangement.

### Ambiguity is information that still needs resolving

“Put it there” can depend on pointing, dialogue or a previous instruction. Two visually similar cups can make “the cup” ambiguous. A robot might request clarification, inspect another view or use available context. Guessing a referent can complete a familiar routine while failing the user’s actual request.

Uncertainty also exists after the words are resolved. The red block can be partly hidden, depth can be inaccurate and the tray can move. A representation should keep object identity distinct from its estimated pose. Identifying the correct object does not make its coordinates exact.

### VLMs and VLAs describe interfaces, not guarantees

A **vision–language model**, or VLM, relates visual and language information, often producing language or another interpreted output. A **vision–language–action model**, or VLA, uses visual and language information to produce an action representation. An action representation might be joint commands, hand displacements, action tokens or another form subsequently decoded for a controller.

An action token is not meaningful to an actuator until its interpretation is defined. Normalization, coordinate frames, control rate and gripper conventions still matter. A model can produce a correctly shaped output for a physically incompatible interface.

A VLA can be part of a larger system with state estimation, planning, low-level control and checks. A separate task planner can also choose object or stage goals for a lower-level policy. Whether these roles are combined or modular, inspect the information flow and the actual execution evidence.

### From a sentence to a sequence

![The instruction selects a red block over a green distractor, names a blue tray destination, and requires grasp, transport, supported placement and release.](../../assets/basics/diagrams/07-language-grounding.png)

*Object identity, destination and physical completion are separate checks. Change the request to green in the same scene to test whether the target selection actually follows the instruction.*

For the red-block task, a possible stage structure is:

| Stage | What should change | Evidence needed before advancing |
| --- | --- | --- |
| Approach | Hand becomes suitably aligned | Relevant relative pose and clearance |
| Grasp | Intended block becomes controlled | Contact/width and object motion consistent with holding |
| Transport | Block moves toward the tray | Continued control, not just hand movement |
| Place and release | Block becomes supported in the tray | Final object relation and released hand |

A stage-completion flag can be wrong. If “grasped” is inferred merely because the close command returned, the rest of the sequence may carry empty fingers. If a stage switches too early, a good low-level controller can execute the wrong objective faithfully.

Long tasks also need retention of earlier relations. A second placement that knocks the first object out of its tray invalidates the complete goal even if the second stage succeeds.

### Action chunks and feedback

A sequence policy can predict several future commands together. If a controller runs at 20 Hz and executes ten commands before accepting a fresh policy decision, that commitment spans 10/20 = 0.5 seconds. Predicting a long sequence and executing only its first command is a different feedback pattern from executing the whole sequence.

A longer chunk can make actions more temporally coherent or reduce decision overhead. It can also delay reaction to an unexpected movement. The controller’s own feedback may still operate during the chunk, so distinguish low-level correction from a new task-level action decision.

### Separate failures before choosing a repair

A wrong-object failure can arise from grounding even if the grasping skill is strong. A correct-object failed grasp can arise from geometry, contact or control. A correct physical placement with the wrong destination can reflect a misinterpreted relation. These failures call for different evidence and potentially different interventions.

Fluent reasoning does not establish that the selected motor actions implemented the reasoning. Likewise, an attractive predicted future video can agree with a policy about the wrong target. Measure instruction dependence and physical outcomes rather than treating verbal consistency as sufficient evidence.

## Work it through

Keep the same two-block scene and change only the requested target:

- Request A: put the red block in the blue tray.
- Request B: put the green block in the blue tray.

A policy that always moves red passes A and fails B. If the evaluation contains only A, a successful routine can be mistaken for instruction following. Reassigning the target under the same initial state helps separate instruction dependence from a preferred-object habit.

Now decompose a failed B attempt. If the robot reaches for red, investigate target selection. If it reaches green but closes beside it, investigate the estimated pose and grasp. If it holds green but releases outside the tray, investigate transport, destination grounding and placement. Report the observed error before selecting a preferred explanation.

For a two-stage instruction, “place red in the tray, then place green beside it,” write two final predicates: red remains supported in the tray, and green rests in the specified relation to it. The task is not complete merely because the second action sequence ended.

## Read the code

These short Python examples are explained on the page. Their inputs and outputs are provided, so you can follow them without running anything.

### Make the requested object explicit

Use authored object-state records to examine a completion predicate. The records stand in for evidence; this code does not interpret camera pixels or natural language.

```python
def placement_success(objects, target, destination):
    state = objects[target]
    return (state["inside"] == destination
            and state["supported"] and not state["held"])

objects = {
    "red": {"inside": "blue_tray", "supported": True, "held": False},
    "green": {"inside": None, "supported": True, "held": False},
}
print(placement_success(objects, "red", "blue_tray"))
print(placement_success(objects, "green", "blue_tray"))
```

**Expected output**

```text
True
False
```

**Trace one input.** `objects[target]` selects a named record. Red has the requested destination, support and no held flag, so all checks pass. Green is supported but has no inside destination, so the same rule returns false.

The world record stays the same while the requested target changes. One completed red placement cannot satisfy every instruction. Reliable perception and grounding must supply the identities and relations used here.

### Calculate an execution horizon

The rate and number of executed commands are declared interface settings.

```python
def commitment_seconds(commands_executed, controller_hz):
    if controller_hz <= 0:
        raise ValueError("Controller rate must be positive")
    return commands_executed / controller_hz

for count in [2, 10]:
    horizon = commitment_seconds(count, 20)
    print(f"{count} commands: {horizon:.2f} s")
```

**Expected output**

```text
2 commands: 0.10 s
10 commands: 0.50 s
```

**Trace one input.** Two commands at 20 per second take 2/20 = 0.10 seconds; ten take 10/20 = 0.50 seconds. The function rejects a zero or negative rate before division.

This is time committed before the next policy decision under the stated convention. It does not tell you whether lower-level motor feedback continues or how much computation and sensing latency is added.

## Think it through

1. Parse “put the cup next to the plate” into target, reference object and relation. Name an ambiguity about “next to.”
2. A VLA predicts ten 20 Hz commands. Compare executing two commands with executing all ten before replanning.
3. A robot describes the correct target but acts on a distractor. What further observations could locate the failure between description and execution?
4. Design two instructions for an identical scene that could expose an instruction-independent routine.

### Compare your reasoning

1. Target: cup. Reference: plate. Relation: next to. The required side and distance may be unspecified, and several cups or plates could make object identity ambiguous. Resolve the task definition or request clarification.

2. At 20 Hz, two commands commit for 0.10 seconds and ten for 0.50 seconds before the next policy decision. Low-level controller feedback can still run during either chunk; that is different from replanning the task action.

3. Inspect the selected object identifier and pose, the policy’s action representation, controller decoding and the resulting hand/object motion with timestamps. Correct text does not establish that the action path used the same target.

4. In the same two-block scene request “put red in the blue tray” and “put green in the blue tray.” A routine that always moves red cannot satisfy both. Keep initial states and the relevant completion rules matched.

## Check your understanding

1. **Does a correct explanation establish grounding in action?** No. Check which object was acted on and whether its final relation satisfies the actual request.
2. **Does a VLA name guarantee robot compatibility?** No. Its action semantics, data assumptions and execution interface still need to match the robot and controller.
3. **Can a perfect grasping skill solve every instruction?** No. It can still be directed at the wrong object or toward the wrong relation.
4. **Does stage success establish long-horizon success?** No. Stages must compose, preserve earlier goals and meet the final task definition.

## Explain it in your own words

Explain one language-conditioned task from instruction to observable final state. Include an ambiguous referent, one sensing uncertainty, an action interface, a stage transition and a test of instruction dependence.

## Optional deeper reading

The [ManipScope reading guide](../paper-reading/05-instruction-fidelity-and-benchmarks.md) studies instruction-following diagnostics, while [Relate2Act](../paper-reading/04-long-horizon-and-coordinated-control.md) examines relationships and task progress. These are optional recent-paper connections, not prerequisites for the Basics questions.

[Original extended notes](../../chapters/07-language-vision-and-robot-actions.md) provide additional discussion. The explanation, calculations and questions above stand on their own; software exercises remain separate lab activities.
