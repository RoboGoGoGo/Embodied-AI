# 1. A Robot Is a Loop

Identify observations, actions, goals and feedback.

**Course:** Embodied AI Basics. **Format:** Illustrated reading. **Study time:** about 25–40 minutes, including the questions.

## What you will learn

- Trace how an action changes the next observation, rather than treating robot decisions as independent answers.
- Distinguish physical state, observation, internal estimate, policy and controller.
- Explain feedback, memory and learning with a numerical example.

## The idea

A robot closes its hand, announces a completed grasp, and leaves the cup on the table. Which link between sensing, choosing and acting could explain the mismatch?

Imagine asking a robot to put a cup on a shelf. A useful answer is not a sentence saying where the cup belongs. The cup must actually move, stay supported and end in the requested place. The robot’s body, sensing and interaction with its surroundings determine whether its decisions work. This connection between decisions and consequences is the starting point of embodied AI.

![A robot arm reaches toward a red block while wrist and overhead cameras observe the workspace. New observations can reveal the effect of a movement.](../../assets/basics/01-feedback-loop.webp)

*A robot arm reaches toward a red block while wrist and overhead cameras observe the workspace. New observations can reveal the effect of a movement. AI-generated illustration.*

### A task is a change in the world

Describe the task before discussing a model. For the cup task, the desired result might be “the cup rests on the specified shelf and the hand has released it.” The starting conditions include the cup’s position, nearby objects, the robot’s reach and what its sensors can see. The result is different from an intermediate command such as “close the gripper.” Fingers can close without holding anything.

A task also has an attempt boundary. An **episode** is one sequence from a declared start to a stopping condition. It can finish with success, failure or an interruption. If a person moves the cup halfway through, that intervention is part of the history. A clean definition of an episode lets us explain what happened rather than judging only the last image.

### State is not the same as observation

The **state** describes relevant properties of the world: robot joints and motion, object positions, contact, whether the cup is slipping and other quantities that influence what happens next. An **observation** is information available to the robot, such as images, joint readings or a force measurement. The state can contain facts absent from the observation. An image may show the cup but hide the fingers touching its far side.

An **estimate** is the robot’s interpretation of its information: “the cup is probably held” or “the object is about 30 cm away.” This estimate can combine recent readings, previous actions and a model. It can be useful without being certain. Treating an estimate as an exact measurement conceals the possibility of a mistake.

### Policy, controller and environment

![Sensors supply measurements to an estimate, a policy chooses an action, a controller tracks it, and the changed world supplies new feedback.](../../assets/basics/diagrams/01-feedback-loop.png)

*Follow the arrows from a measurement to its physical consequence and back. The return arrow supplies feedback; it does not by itself change policy parameters.*

A **policy** selects an action using the information it has. The action might be a desired hand displacement. A lower-level **controller** then tries to produce that motion through the motors. A larger system may also have a task planner that decides which subgoal comes next. These are roles in a system; some architectures combine them in one learned component.

| Role | Question it answers | Cup example |
| --- | --- | --- |
| Task planner | What should happen next? | Reach, grasp, lift, carry, release |
| Policy | What action should be selected now? | Move the hand 2 cm toward the handle |
| Controller | How should actuators track that request? | Adjust joint commands using joint feedback |
| Environment | What actually changes? | The hand moves; the cup may remain, move or slip |
| Estimator | What probably happened? | Combine camera and gripper readings to assess the grasp |

The environment is not paused while the policy thinks. Objects can move and readings can become old. A correct action chosen from an outdated estimate can therefore arrive too late. Update frequency, sensing delay and action duration are part of the loop, not merely implementation details.

### Why closing the loop matters

An **open-loop** sequence commits to commands without correcting them from their observed effects. A closed-loop system reads relevant feedback and adjusts. Open-loop movement can work when the assumptions remain accurate; feedback becomes especially useful when motion or contact differs from the prediction.

Feedback is not identical to learning. A thermostat can react to temperature with a fixed rule. Similarly, a robot can correct its hand position with an unchanged policy. Learning requires a retained change based on experience: a modified model, policy, skill or other artifact that can affect later behavior.

### Memory can resolve an ambiguous observation

A single picture of a cup between closed fingers might fit two histories: the robot just grasped it, or it closed beside it while the cup stayed on the table. Previous observations, commanded motion and contact measurements help distinguish them. A **history-dependent policy** uses information across time; a purely reactive policy uses only its current input. More history is not automatically better if it includes stale or incorrectly aligned measurements.

This is why a robot episode is more informative than a collection of unrelated pictures. The sequence connects what was observed, what was requested and what changed afterward.

## Work it through

A rover starts 60 cm from a marker. Its motion model predicts 20 cm per full command. On a changed floor, the actual response is 14 cm. The numbers below are an authored reasoning example.

| Commands completed | Predicted remaining gap | Actual remaining gap |
| --- | --- | --- |
| 0 | 60 cm | 60 cm |
| 1 | 40 cm | 46 cm |
| 2 | 20 cm | 32 cm |
| 3 | 0 cm | 18 cm |

The open-loop sequence stops after three commands because its original calculation said that would be enough. A feedback rule sees the remaining 18 cm and can choose another action. Its correction might still be imperfect: feedback does not make the motion model exact.

Suppose the rover then retains a revised response estimate of 14 cm per full command and uses it on a later trip. Now something was learned. If it merely reread the gap and applied its existing rule, it used feedback without updating the model.

For the cup task, write the same causal chain: observation → estimated cup location → chosen hand movement → motor response → new observation. A failed placement can originate in any link. Calling every failure “the policy was bad” hides the distinction between a wrong object estimate, a mismatched controller and a slipping grasp.

## Read the code

These short Python examples are explained on the page. Their inputs and outputs are provided, so you can follow them without running anything.

### A fixed feedback rule

Each supplied gap is a separate observation. The function chooses an action; it does not advance a simulated world.

```python
def choose_command(observation, model_gain=20.0):
    gap = observation["gap_cm"]
    if gap <= 2.0:
        return 0.0
    return min(1.0, gap / model_gain)

for gap in [60.0, 12.0, 1.0]:
    command = choose_command({"gap_cm": gap})
    print(f"gap={gap:.0f} cm -> command={command:.2f}")
```

**Expected output**

```text
gap=60 cm -> command=1.00
gap=12 cm -> command=0.60
gap=1 cm -> command=0.00
```

**Trace one input.** With a 12 cm gap, the stopping test is false. Dividing by the supplied gain gives 12/20 = 0.6, below the full-command limit of 1.0. `min` selects the smaller number. At 1 cm the function returns zero before the division.

The dictionary stores one observed quantity. `return` gives the selected value to a caller. The threshold and gain stay fixed, so the rule uses feedback without learning a parameter. A zero command here means stop; a real controller would need an explicit compatible action contract.

### Judge the outcome, not the last command

These two authored observation records distinguish closed fingers from a completed placement.

```python
def placed(observation):
    return (observation["correct_object_in_tray"]
            and observation["object_supported"]
            and observation["hand_empty"])

still_held = {"correct_object_in_tray": True,
              "object_supported": False, "hand_empty": False}
released = {"correct_object_in_tray": True,
            "object_supported": True, "hand_empty": True}
print(placed(still_held))
print(placed(released))
```

**Expected output**

```text
False
True
```

**Trace one input.** For `still_held`, the first condition is true but support and an empty hand are false. `and` requires all three conditions, so the result is false. For `released`, all three are true.

`and` requires every listed condition to hold. The flags must come from suitable evidence; writing this function does not solve perception or establish that its inputs are reliable.

## Think it through

1. A robot reports “grasp complete,” but the cup remains on the table. Identify the command, the desired outcome and one observation that could distinguish a grasp from empty fingers.
2. A door opens between two camera frames. Explain why the most recent image does not necessarily describe the world when a motor command is executed.
3. A rover rereads its distance after every movement but never changes its parameters. Decide whether this establishes feedback, learning, both or neither.

### Compare your reasoning

1. The close command requests finger movement. The desired outcome is control of the cup, followed eventually by supported placement. Observe whether the cup moves with the hand and whether contact or width supports a grasp interpretation; a command acknowledgement alone is insufficient.

2. The frame describes its capture time. Capture-to-decision and decision-to-actuation delays allow the door to move before execution. Check timestamps and intervening motion rather than treating the newest available frame as the current world.

3. It demonstrates feedback: each new reading can change the next command. With no retained parameter, model or other artifact changing from experience, it does not establish learning.

## Check your understanding

1. **Why is a correct language answer insufficient?** The physical task is judged by changes in the world. A description can be correct while movement, contact or final placement fails.
2. **Can a policy be hand-written?** Yes. “Policy” describes the action-selection role. It does not specify whether the rule was learned, programmed or obtained by search.
3. **Does feedback guarantee success?** No. The observation, estimate, selected action or actuator response can still be wrong. Feedback supplies an opportunity to correct, not a proof of correctness.
4. **What would make the rover example learning?** A retained change, such as an updated response estimate used in later decisions, supported by experience. Merely observing another gap is not that change.

## Explain it in your own words

Explain the cup task as a complete loop. Name what is hidden, what is measured, what is estimated, what is commanded and what evidence would establish completion. Then identify a change that would count as learning.

## Optional deeper reading

[Gymnasium’s environment interface](https://gymnasium.farama.org/api/env/) is a concrete software example of observations, actions, rewards and episode endings. Its API is an optional reference; no execution is needed here.

[Original extended notes](../../chapters/01-a-robot-is-a-loop.md) provide additional discussion. The explanation, calculations and questions above stand on their own; software exercises remain separate lab activities.
