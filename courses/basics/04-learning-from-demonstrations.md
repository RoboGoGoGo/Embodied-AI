# 4. Learning from Demonstrations

Explain what examples teach and why recovery examples matter.

**Course:** Embodied AI Basics. **Format:** Illustrated reading. **Study time:** about 25–40 minutes, including the questions.

## What you will learn

- Explain teleoperation records and distinguish collection, training and autonomous evaluation.
- Describe how an imitation objective changes a policy and why ambiguous examples can cause problems.
- Reason about coverage, corrections, time alignment and data splits.

## The idea

A robot copies clean centred grasps but closes beside a slightly shifted block. What did the demonstrations fail to teach?

A demonstration is a sequence of situations and actions selected by a teacher. The teacher may be an operator, another controller or a task program. Learning from demonstrations asks how to turn those examples into a policy that can choose useful actions when the teacher is no longer controlling the robot.

![An operator teleoperates a robot arm through a separate controller while camera observations and robot actions are recorded.](../../assets/basics/04-example-coverage.webp)

*An operator teleoperates a robot arm through a separate controller while camera observations and robot actions are recorded. AI-generated illustration.*

### Collecting demonstrations through teleoperation

In **teleoperation**, a person commands the task robot through a separate interface. A leader arm, motion controller or keyboard can supply that input. The operator sees the scene and chooses movements; a recording system stores observations and action information over time. Teleoperation can supply demonstrations without a person physically guiding the task arm.

The pictured operator uses a separate controller. The wrist camera faces the manipulation area, and the workstation illustrates recording rather than autonomous policy execution. A real collection system must establish which signals are recorded and how their timestamps relate; a convincing image of a controller is not evidence of a usable dataset.

### What belongs in an episode?

| Record | Why it matters |
| --- | --- |
| Camera observations and timestamps | Show what the policy could observe at each decision |
| Joint or other robot-state readings | Describe the body configuration and available feedback |
| Action command and its meaning | Supply the teacher’s action label with units, frame and timing |
| Task or instruction | Distinguish what the operator was trying to achieve |
| Outcome and interventions | Separate completed tasks, mistakes and human assistance |
| Robot, controller and calibration identity | Make the same numbers interpretable later |

The command and the measured response are different records. If a controller requests a 2 cm hand movement but the hand moves 1 cm, replacing the command label with measured motion changes the learning question. Either can be useful when the dataset defines its meaning clearly.

A video can provide valuable visual experience, but it does not necessarily contain the robot’s action commands. Standard action-supervised behavior cloning needs observation–action pairs. Learning actions from video may require additional inference, robot data or another learning objective; the missing information does not disappear because the video is clear.

### How behavior cloning changes a policy

**Behavior cloning** fits a rule that maps available observations, and possibly history and an instruction, to teacher actions. During training, the learner predicts an action, compares it with the recorded action using a loss and adjusts parameters to reduce that discrepancy over training examples.

For a simple continuous action, squared error is one possible loss. If the teacher’s one-axis correction is +2 cm and the prediction is +0.5 cm, the error is −1.5 cm and its square is 2.25 cm². A smaller loss means closer agreement under that objective; it does not directly measure task success. A learner can match many easy “keep still” labels while missing a rare correction that determines whether a grasp works.

The trained policy must later operate from its own inputs. A teacher watching an extra camera or using physical intuition may have information absent from the policy’s observation. If the missing information changes the correct action, copying the labels can become ambiguous even with many examples.

### Why coverage matters after the first mistake

![Teleoperated observation-action pairs train a policy, while two authored teaching sets produce different nearest-example actions at a minus-one-centimetre offset.](../../assets/basics/diagrams/04-demonstration-coverage.png)

*Follow collection → fitting → autonomous execution. The two lower boxes use the exact −1 cm query from the code: centred-only labels choose close; recovery labels choose left.*

An action changes the next situation. A slight miss can put the robot in a state the teacher’s successful demonstrations rarely visited. Applying the nearest familiar action may make the deviation larger. This difference between the situations in the training data and those encountered during execution is a form of distribution shift.

Recovery examples teach what to do after an error, such as realigning with an offset block before closing. Their benefit depends on which states and corrections they cover. Repeating the same centred grasp is not equivalent to demonstrating both left and right corrections.

Corrections are supervision with a cost. If one method receives ten additional interventions and another does not, a gain cannot be attributed to the selection strategy alone. Record the number of labels, collection attempts and teacher interventions.

### Ambiguity and action sequences

There may be several valid actions from a similar observation. A robot could go around an obstacle on either side. Averaging a left route and a right route can produce a movement into the obstacle. A policy that represents alternative action sequences addresses a different problem from one that predicts only a single mean action; it still needs evidence that its selected sequence works.

A policy can also output an **action chunk**, a sequence of future commands. Executing a longer chunk reduces how often a new decision is needed but delays incorporation of new observations. Action prediction, controller rate and how much of a chunk is executed must be interpreted together.

### Data quality before model complexity

A camera frame matched to the wrong action can teach a false association. Mixing metres and centimetres or absolute and relative positions can make coherent-looking labels incompatible. Normalize or transform data only with a declared interpretation; a convenient numerical range is not a physical contract.

Training and evaluation should be separated at meaningful boundaries. Adjacent video frames from the same demonstration are strongly related. A frame-wise random split can make a test look novel while showing almost the same situation as training. Splitting complete episodes helps with this problem; testing new objects or scenes requires further separation on those factors.

Collection, training and evaluation are three stages. Completing a task under teleoperation establishes that the operator–robot system completed that attempt. It does not establish that a learned autonomous policy can repeat it.

## Work it through

Compare two equally sized teaching sets for a gripper-relative block offset. Define negative offset as “block left of the hand.” All rows are authored examples.

| Dataset | Offset labels | Teacher actions |
| --- | --- | --- |
| A | 0, 0, 0 cm | close, close, close |
| B | −1, 0, +1 cm | move left, close, move right |

Both sets contain three labels. A nearest-example learner using A has no demonstrated correction for either sign. B gives evidence about both sides. However, a −3 cm offset may need several corrections before closing, and a short action budget may still prevent completion. Coverage and available execution time are separate factors.

Now imagine B’s camera frame is delayed by one action: an image with a −1 cm offset is paired with the later close command after the hand was already corrected. The stored row can falsely suggest closing while misaligned. Adding more rows with the same time-alignment mistake does not fix it.

Finally, compare a low held-out action error with task outcomes. A prediction error of 1 mm on many unimportant movements can coexist with a wrong gripper-open command during transport. The loss and the episode-level success check answer different questions.

## Read the code

These short Python examples are explained on the page. Their inputs and outputs are provided, so you can follow them without running anything.

### Compare label coverage

The first coordinate is the block offset relative to the hand. Negative means the block is to the left.

```python
nominal = [(0, "close"), (0, "close"), (0, "close")]
recovery = [(-1, "left"), (0, "close"), (1, "right")]

def nearest_action(offset, examples):
    best_offset, best_action = examples[0]
    best_distance = abs(best_offset - offset)
    for recorded_offset, action in examples:
        distance = abs(recorded_offset - offset)
        if distance < best_distance:
            best_distance = distance
            best_action = action
    return best_action

for offset in [-1, 0, 1]:
    print(offset, nearest_action(offset, nominal),
          nearest_action(offset, recovery))
```

**Expected output**

```text
-1 close left
0 close close
1 close right
```

**Trace one input.** At offset −1, every nominal row is one centimetre away and labelled close. In recovery data, the −1 row is an exact match, so its left label wins. Each loop row unpacks into a recorded offset and an action; `abs` makes the distance nonnegative.

The loop keeps the row whose recorded offset is nearest; ties keep the earlier row. This fits no neural network; it is a small supervised lookup baseline. It exposes what the supplied labels cover without pretending to demonstrate physical recovery.

### Read an imitation loss

Compare predicted one-axis corrections with teacher labels, both in centimetres.

```python
def mean_squared_error(predicted, teacher):
    if len(predicted) != len(teacher) or not teacher:
        raise ValueError("Need equally sized, nonempty action lists")
    total = 0.0
    for prediction, label in zip(predicted, teacher):
        total += (prediction - label) ** 2
    return total / len(teacher)

print(mean_squared_error([0.5], [2.0]))
print(mean_squared_error([1.0, -1.0], [2.0, -2.0]))
# Averaging incompatible left/right actions can erase both strategies.
print(sum([-1.0, 1.0]) / 2)
```

**Expected output**

```text
2.25
1.0
0.0
```

**Trace one input.** For the first call, the error is 0.5 − 2 = −1.5 and its square is 2.25. `zip` pairs each prediction with its teacher value; the loop adds squared errors, then divides by the number of labels.

The loss measures label agreement under this objective. The final average illustrates a potential ambiguity, not a generally correct policy update. Actual training must specify a model, data split and optimization process.

## Think it through

1. Describe an episode containing an approach, a missed grasp, a correction and a supported placement. Specify what should be recorded at the correction.
2. A dataset has video but no action commands. Explain what is missing for standard action-supervised behavior cloning and name a useful role the video could still have.
3. A policy receives one camera, but its teleoperator used two cameras. Explain a possible ambiguity in the teaching data.
4. Two datasets have the same number of frames. List two reasons their effective task coverage can differ.

### Compare your reasoning

1. Record the missed-grasp observation, the correction command, its units/frame and timestamp, subsequent observations and the eventual outcome. Keep interventions and controller identity so the recorded correction can be interpreted later.

2. The video lacks a directly recorded robot action label for each observation, which standard action-supervised behavior cloning requires. It may still help learn visual representations or support a method that explicitly infers missing actions using additional assumptions or data.

3. Two states can look identical through the policy camera while the extra teacher view reveals different correct actions. The same visible input can then receive conflicting labels; more copies of those labels do not resolve the missing information.

4. Adjacent frames can repeat almost the same state, and one dataset can include varied starts and recoveries while another contains only successful centred approaches. Timing errors or incompatible command meanings can further reduce usable coverage.

## Check your understanding

1. **Does a small training loss establish autonomous competence?** No. It measures agreement on training examples under a chosen objective. Fresh episode outcomes test whether the resulting actions compose into task completion.
2. **Why not average all successful actions?** Valid strategies can be incompatible when averaged. A mean between two collision-free routes can cross the obstacle.
3. **Does an episode split establish object generalization?** Only if the object condition is also separated as required. New episode identifiers can contain the same objects and nearly identical starts.
4. **Are recovery labels free experience?** No. They add information and can require human time or additional attempts. Match or report those resources when comparing methods.

## Explain it in your own words

Explain teleoperation → timestamped episode → imitation objective → trained candidate → independent autonomous evaluation. Identify one coverage failure and one recording error that could prevent learning.

## Optional deeper reading

[LeRobot’s imitation-learning guide](https://huggingface.co/docs/lerobot/il_robots) connects teleoperation, recording and training in a current practical workflow. [LeRobotDataset documentation](https://huggingface.co/docs/lerobot/lerobot-dataset-v3) is an optional example of organizing episode data. The lesson requires no installation.

[Original extended notes](../../chapters/04-learning-from-demonstrations.md) provide additional discussion. The explanation, calculations and questions above stand on their own; software exercises remain separate lab activities.
