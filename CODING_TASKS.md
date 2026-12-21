# Live coding tasks

On the lab website, open **Resources → Learning Center → How the coding labs work**, or visit the [separate coding labs](https://robogogogo.com/resource/learning-center/labs/) directly. Four exercises let you edit JavaScript policies and run them against small environments in your browser.

Basics uses illustrated reading, diagrams and static Python examples with supplied outputs. It contains no embedded editor or simulation launch prompts. These optional separate exercises revisit its concepts; Intermediate, Advanced and Paper Reading also include labelled practical activities. The Python experiments remain available for independent runs from this repository.

The browser policy has this interface:

```js
function decide(observation, history, settings) {
  // Return one legal action, or null to stop.
}
```

`history` contains previous observations and returned actions. `settings` contains
declared model parameters or demonstration labels. The environment's true motion
response is not passed to the rover policy. The website owns state transitions
and final scoring. Editing a policy changes its actions; it does not replace the
grader. Code runs only after you select **Run code** or **Run checks**.

## 1. Close the feedback loop

**Concept connection: Basics lessons 1 and 2. This exercise runs in the separate lab.** A rover starts 60 cm from a marker. Its movement
command must be greater than zero and at most one. Return `null` to stop. The
objective is to finish within 2 cm of the marker.

The starter sends three full commands. Run it on the floor that moves 20 cm per
command and then on the floor that moves 14 cm. Change the policy so its next
command depends on `observation.gap`. **Run checks** evaluates both floors with a
five-command budget. Check the returned actions and measured final gap, not just
the color of the result.

After passing those checks, change the sensor bias or delay. `capturedAt` says
which movement state a reading came from. A provided bias correction is extra
calibration information; using it does not show that the robot inferred its own
sensor error. Delay compensation also depends on the motion model used to
predict travel after the reading was captured.

**Explain the result.** Did you change the policy's parameters through learning,
or write a better feedback rule? Which floor and sensor conditions did you
actually test? Find a combination where the rule still fails.

## 2. Teach a correction

**Concept connection: Basics lesson 4. This exercise runs in the separate lab.** The observation is the block's horizontal offset from
the gripper. A `right` action decreases the offset; `left` increases it. A
`grasp` succeeds only when the offset is zero.

The starter copies the action at the nearest labeled offset. The nominal dataset
contains three repeated labels of `grasp` at zero. The recovery dataset contains
one label each at −1, 0 and +1. Both have three labels. Choose the dataset and
inspect how the unchanged learning rule behaves.

**Run checks** tests −1, 0 and +1 with two actions each. It also tests the larger
shifts −2 and +2 with three actions each. Those larger shifts require two moves
followed by a grasp. Test one with a two-action budget and explain why getting
aligned is different from completing the grasp.

**Extend the code.** Replace the nearest-example policy with a different mapping,
then compare at the same label and action budgets. If you hard-code the correct
left/right rule yourself, report the human-written rule as additional knowledge.
Five enumerated offsets do not establish recovery on a physical arm.

## 3. Replan after a surprise

**Concept connection: Basics lesson 6. This exercise runs in the separate lab.** The rover begins 18 cm from its target. The original
model predicts 14 cm per full command. The changed-floor tests use responses of
10, 12 and 16 cm, with a two-command budget and a 2 cm success tolerance.

The starter commits to its original two-command plan. Update the second command
using the latest gap. Then estimate a new response from the preceding command
and observed displacement. Compare replanning with a fixed model against
replanning after updating the model. Preserve the first move when comparing
what information the second decision uses.

The browser exposes exact feedback in the checks. One nonzero move determines a
constant gain under that assumption. A real actuator can have noise, saturation,
contact and time-varying response. Move the true-response slider beyond the
checked conditions and inspect overshoot instead of assuming the fitted model
makes every plan valid.

**Explain the result.** What did the model learn, from which observations, and
when was that update used? Could a simpler feedback controller solve the same
conditions under a different movement budget?

## 4. Program a workcell

**Concept connection: Basics lessons 4 and 7 and the scenario platform. This exercise runs in the separate lab.** Place `red_block` in
`blue_tray` and push `green_block` into `green_zone`. Return one skill object per
decision. Supported skills are `reach`, `pick`, `place` and `push`.

The starter completes only the red placement. Add the missing skill and inspect
the hand state. Placing an object that is not held is an error. Picking another
object while already holding one is also an error. Pushing requires an empty
hand and a flat region. The task check requires both final goals, even if the
program has reached its last instruction.

This is a top-down kinematic teaching model. A skill moves the hand or object
according to explicit rules. It does not simulate grasp contact, friction,
forces, camera images or an arbitrary robot's geometry. Its result tests the
sequence and interface; it is not evidence that a native teacher or learned
policy will solve the task.

After both goals pass, select **Download RoboScenario program** to keep the
objects, goals and ordered steps in a `roboscenario-program-v1` file.
Only the [archived task composer](https://github.com/RoboGoGoGo/RoboScenario/blob/1df2c4c9cc49bb542f69e0b0442953cc75b3a0e3/docs/task-composer.md)
can import this exercise. The current [scene workspace](https://github.com/RoboGoGoGo/RoboScenario/blob/main/docs/robot-sensors.md)
uses its own controllers and recordings. Report browser results and physical
trials separately.

## Velocity control challenges

The [robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=braking) adds four programming problems. Each decision lasts 100 ms of simulated time. A new velocity request takes time to reach. Stepping slowly in the editor gives you more time to inspect the state without changing the dynamics.

| Challenge | Implement | Inspect |
| --- | --- | --- |
| [Brake](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=braking) | A damped three-axis controller | Peak overshoot and four consecutive settled samples |
| [Intercept](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=conveyor) | A belt velocity estimate and a timed grasp | Relative speed and distance when closing |
| [Route](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=gates) | A path through both gate openings | Clearance for the entire carried cube |
| [Deliver](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=freight) | A controller for a moving fragile load | Grip margin, acceleration and landing speed |

For the first three, return `[vx, vy, vz, grip]` in metres per second with grip 0 or 1. Delivery adds a fifth entry for squeeze in newtons per finger. Use the API panel for the contact equations. Try the starter and trace the first failure before loading a reference. Write at least one alternative and compare on the same seeds. The reference is a working controller, with no claim of optimality.

## Keep evidence with the code

Use **Download code** and **Download results** to retain your policy, settings,
actions, observations and outcomes. The replay controls inspect recorded steps;
replaying a trace does not execute a fresh policy or produce another independent
trial. **Run checks** starts a fresh policy runtime for each condition.

Change one condition, write down what you expect, and run again. A failed check
can reveal a missing observation, a model assumption or a mistaken action
interface. A passing check supports the bounded task stated above, not a claim
of general robot intelligence.
