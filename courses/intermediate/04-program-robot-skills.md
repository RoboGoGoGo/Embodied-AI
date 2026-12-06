# 4. Program Reach, Grasp, Move and Release

Build a traceable programmed baseline with skill preconditions, postconditions and recovery.

**Course:** Embodied AI Intermediate. **Week:** 4 of 16. **Format:** Concept session, worked-example session and CPU lab.

## What you will learn

- Compose a task from skills with explicit contracts.
- Distinguish stage transitions from action acknowledgements.
- Retain failure evidence and identify recovery entry conditions.

## The idea

A scripted routine reaches the tray with empty fingers after a missed grasp. Which stage should have stopped or recovered?

![A skill transition requires a meaningful postcondition, with inspection or recovery when evidence is missing.](../../assets/intermediate/diagrams/04-mechanism.png)

*Mechanism diagram: A skill transition requires a meaningful postcondition, with inspection or recovery when evidence is missing.*

### A skill is more than a movement name

A skill has an input situation, a requested effect and an execution procedure. “Grasp” should state what object it concerns, which observations it requires and how its result is checked. A closed gripper is an actuator condition; holding the intended object is a relation between robot and object. A reliable task program must distinguish them.

Write each skill as a precondition, a procedure and a postcondition. For carrying, a precondition might be that the correct object is controlled. Its postcondition concerns moving that object while retaining control, not only moving the hand. For release, require a suitable support and check the object after the fingers open.

### Compose stages through evidence

If skill $i$ has precondition $P_i$ and postcondition $Q_i$, a simple sequential composition requires the established result to support the next precondition:

$$
Q_i\Rightarrow P_{i+1}.
$$

The arrow means implication: evidence that the first condition holds should justify starting the next skill. In practice, observations are uncertain and a postcondition check may be unknown. Make this visible. A stage identifier such as “transport” is not evidence that its prerequisites were satisfied.

A state machine can express approach, grasp, lift, carry, release and verification, together with retry or stop branches. A behavior tree offers another control structure; neither structure guarantees that its predicates correctly reflect the world. The important questions are what information triggers a transition and what happens when that information is unavailable.

### Check paths and carried-object geometry

A valid destination is not enough. The moving hand, attached object and real robot links can meet obstacles between endpoints. A kinematic teaching environment can check swept hand/object clearance while omitting full arm geometry and forces. Declare which bodies and paths the checker considers. A successful renderer animation alone does not establish the omitted interactions.

For a carried block, its lower surface matters when crossing a divider. Its centre must account for half the object height as well as the divider height. Include tracking and geometry uncertainty when those bounds are known. Contact and load checks require a model or measurements beyond a geometric drawing.

### Make the baseline useful for later learning

First execute the program unchanged and preserve its code and trial trace. Vary one start condition, observe the first failed predicate and decide whether recovery is reachable within the remaining budget. A retry consumes time and interaction; do not count only successful collection attempts.

This baseline can later generate experience, supply a comparison or expose where learning is needed. A person writing a better correction supplies additional knowledge. That can be valuable without being described as a policy trained from examples. In the next weeks we will attach explicit mathematical models and learning updates to these interfaces.

## Work it through

Suppose the grasp command returns, but the object remains on the table. “Correct object controlled” is false, so the carry skill’s precondition is not satisfied. A reasonable program can retry alignment, seek another observation or stop with a recorded failed grasp. Proceeding to carry hides the failure rather than completing a useful stage.

For a 0.05 m tall block and a 0.12 m divider, the ideal centre height must be strictly greater than 0.145 m to give positive vertical clearance. A centre at exactly 0.145 m supplies zero margin. This calculation does not check the whole arm or the physical grasp.

![A five-centimetre carried block needs its centre above 0.145 metres to clear a twelve-centimetre divider geometrically.](../../assets/intermediate/diagrams/04-example.png)

*Worked-example figure: A five-centimetre carried block needs its centre above 0.145 metres to clear a twelve-centimetre divider geometrically.*

## Read the code

These Python examples are self-contained. Trace the supplied inputs before comparing the expected output; the separate CPU lab provides the complete reference exercise.

### Gate a stage transition

```python
def next_stage(holding_correct_object, observation_known):
    if not observation_known:
        return "inspect"
    if not holding_correct_object:
        return "retry grasp"
    return "carry"

print(next_stage(False, True))
print(next_stage(True, True))
```

**Expected output**

```text
retry grasp
carry
```

**Trace one input.** The false holding predicate selects recovery. The true holding predicate permits carry. Unknown evidence takes a separate branch instead of becoming false or true silently.

### Check carried-block clearance

```python
block_height_m = 0.05
divider_height_m = 0.12
for centre_m in [0.145, 0.18]:
    margin = centre_m - block_height_m/2 - divider_height_m
    print(f"centre {centre_m:.3f}: margin {margin:.3f} m")
```

**Expected output**

```text
centre 0.145: margin 0.000 m
centre 0.180: margin 0.035 m
```

**Trace one input.** At 0.145 m the lower surface is at the divider top. At 0.18 m it is 0.035 m higher under the ideal dimensions.

## From a teacher program to a learned student

Consider a block-placement teacher that knows the exact object coordinates. It can propose a grasp, approach, close, verify lifting, transport, release and check settling. The simulator determines what actually happens through contact. Saving only the requested object positions would describe a plan; a demonstration needs the executed observations and commands.

Separate three questions before collecting a batch:

1. **Teacher information:** Which exact poses, collision queries and task rules does the program use?
2. **Student information:** Which cameras and robot-state fields will the learner receive?
3. **Independent outcome:** What physical state establishes that the released block is inside the destination?

A student does not acquire the teacher's privileged pose access just because its actions were generated by that teacher. Test the student using its declared inputs on layouts that were not used to tune the program.

**A useful failure:** the teacher finishes its command sequence but the block falls after release. Preserve the attempt as a failed physical outcome. Finishing the script and solving the task are different events.

[Sketch](https://arxiv.org/abs/2612.01057v1) is an optional recent example of connecting generated visual interactions to recovered robot actions. Use it to ask where a proposed movement becomes an executable trajectory; it is not a required software dependency.

## Your task

Run the reference from the repository root using Python and its standard library. No robot, GPU or external package is required:

```sh
python3 -B labs/semester.py --week 4 --seed 0 --output runs/semester/week-04.json
```

Before running, write a prediction. Then inspect the JSON result, change one declared condition and retain both outputs. A stage diagram, one successful and one failed trace, predicate definitions and a budgeted recovery rule.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=clearance). Write grasp and carry preconditions, inspect a missed grasp or clearance failure, and export the frozen program with the event trace.

The browser provides a separate deterministic kinematic analogy with structured state, swept hand/carried-block checks and seeded starts. It does not execute the Python learner, perform camera perception or simulate full robot dynamics. Keep its outcomes separate from the CPU learning records.

## Check your understanding

1. What is the difference between closing fingers and establishing a grasp postcondition?

2. When should an unknown predicate cause inspection rather than advancing?

3. Why can an endpoint-only clearance check miss a collision?

4. What information does a hand-written recovery program contribute to a later experiment?

### Compare your reasoning

1. Closing is a command or actuator state; the postcondition concerns control of the intended object and needs relevant evidence.

2. When the next skill requires that relationship and available observations do not establish it. State a timeout or stop rule as well.

3. An intermediate hand, carried object or arm link can intersect an obstacle even when the endpoint is clear.

4. It contributes designed task knowledge and potentially recovery actions or labels. Count that assistance rather than treating it as autonomous discovery.

## What to submit

A stage diagram, one successful and one failed trace, predicate definitions and a budgeted recovery rule. Include the predicted result, executed output, exact source/candidate identity, assumptions and at least one failure or untested condition.
