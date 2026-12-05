# 1. A Robot Is a Loop

Suppose you’re building a little wheeled robot that has to stop beside a marker. On your workbench, three short bursts of motor power put it in exactly the right spot. You take the same robot to a smoother floor and send the same three commands. This time it stops well short.

The commands were identical. The motion wasn’t.

Before tuning a new sequence for the second floor, ask what the robot can measure after each move. How could it use that measurement to choose the next one? That question turns a sequence of commands into a feedback loop. It’s also where we’ll start learning how to build and evaluate embodied AI systems.

## What the robot can know

Give the robot a range sensor aimed at the marker. At the start of each step, it reads the distance, decides what to do, and sends a motor command. The robot moves, and the next reading tells it something about what happened. Every action changes the situation the robot will face next.

```text
read the sensor → choose a command → move → read the sensor again
```

It helps to name the pieces of that loop.

| Term | In our example |
| --- | --- |
| **State** | The facts needed to describe what happens next in this model, including the robot’s true position and how far a full command moves it on the current floor. |
| **Observation** | The distance reported by the sensor. The report can be wrong, and even a perfect reading doesn’t tell the robot how much traction it has. |
| **Action** | The motor command. A full command is a request to the motors, not a guarantee of a particular displacement. |
| **Policy** | The rule for choosing what to do. A policy can be as simple as “move less when the marker is close.” It does not have to be learned. |

Two robots can report the same distance and make the same decision, yet move different distances because their wheels or floors differ. A sequence of observations can reveal something that a single observation cannot. If the sensor is accurate, the difference between two readings tells us how much the last command actually moved the robot. For a deeper treatment of control from measurements, see [Russ Tedrake’s chapter on output feedback](https://underactuated.csail.mit.edu/output_feedback.html).

## Try it on paper

Use a one-dimensional model so you can see the loop without a simulator. The robot starts at position 0 and the marker is at 0.60 m. To succeed, the robot must finish within 0.02 m of the marker after at most five movement commands. The evaluator uses the robot’s true position. The controller only gets the sensor reading, which initially is exact.

A full command moves the robot 0.20 m on the first floor and 0.14 m on the second. The controller is designed around 0.20 m and isn’t told which floor it’s on. Commands range from 0 to 1. In this model, half a command moves the robot exactly half as far as a full command. Each move finishes before the next reading, so there’s no coasting to account for.

Compare two controllers on both floors.

- **Fixed sequence.** Send three full commands and stop. This is *open-loop control* because the sequence does not depend on the sensor readings.
- **Feedback.** Stop if the reported distance is 0.02 m or less. Otherwise, divide the reported distance by 0.20 m and cap the command at 1. For example, a reading of 0.10 m gives a half command. If the controller reaches the five-command limit, end the trial there.

Before checking the results, work out where each controller stops. Will the feedback controller need the same number of commands on both floors?

| Floor | Controller | Movement commands | Final position | True distance from marker | Result |
| --- | --- | ---: | ---: | ---: | --- |
| First | Fixed sequence | 3 | 0.60 m | 0 m | Pass |
| First | Feedback | 3 | 0.60 m | 0 m | Pass |
| Second | Fixed sequence | 3 | 0.42 m | 0.18 m | Miss |
| Second | Feedback | 5 | 0.5838 m | 0.0162 m | Pass |

On the second floor, the feedback controller is also at 0.42 m after three commands. The difference is what it does next. It reads a gap of 0.18 m and sends a 0.9 command. That moves it 0.126 m, leaving 0.054 m to go. It sends a 0.27 command and finishes within tolerance. The rule did not change, but the sensor readings changed the sequence of actions it produced.

## When the robot thinks it succeeded

Keep the second floor and change only the sensor. Now it reports a distance 0.04 m shorter than the true distance. Predict whether the feedback controller will still pass.

After five commands, it reports a gap of 0.0126 m, inside the controller’s stopping threshold. But the true gap is 0.0526 m, so the evaluator records a miss. If you scored the trial using the same sensor as the controller, you’d call this a success. The independent check catches a failure the robot can’t see.

When you read about a robot experiment, ask what the robot gets to observe and what the evaluator uses to judge success. In this example, the simulator’s true position is useful for scoring the robot. Giving it to the controller would quietly remove the very sensing problem we’re trying to study.

## Run the loop yourself

The [rover lab](../labs/rover.py) reproduces both floors and the biased sensor. It uses only Python’s standard library. From the repository root, run:

```sh
python3 -B labs/rover.py --trace
```

Read the trace as two records side by side. The controller sees a distance reading, the step when it was captured, and its own earlier commands. The recorder also shows the true gap. A negative true gap in this one-dimensional model means the rover passed the marker. This simulated signed measurement is a simplification. An actual forward range sensor may lose sight of the target once it passes it.

The rollout also records *why it ended*. On the first floor the feedback controller deliberately stops. On the second it reaches the command limit. Both can pass, because success asks where the rover finished, not why it stopped. That distinction becomes important when training. An artificial cutoff and a terminal state defined by the task can require different treatment when estimating future reward. [Gymnasium, *Handling Time Limits*](https://gymnasium.farama.org/tutorials/gymnasium_basics/handling_time_limits/)

Try changing the five-command budget to four for both policies on the second floor. The feedback controller still ends closer at 0.546 m, but now both miss the success tolerance. Report the final gap alongside the binary score. At this budget, the feedback policy improves the approach without completing the task. These are both useful observations. Treating them as the same claim would hide why the result changed.

## Which part of a larger robot closes the loop?

A robot can use a slow model to decide which skill to try and a faster controller to decide how to move while doing it. Suppose the sorter gets the instruction “put the red block away.” The slow model identifies the block and calls a grasp skill. The fast controller tracks the target and updates from fresh sensor readings. If the block drops, a monitor can detect that the skill is no longer making progress and ask the slow model to reconsider. The slow model doesn’t need to issue each motor command for the robot to respond to feedback.

A November 2026 study by Lai and colleagues makes this split observable. On the RoboMME benchmark, they compare fixed plans with executable plans that check live observations. In another comparison, they let a monitor call a vision-language model when execution stalls rather than asking the model to intervene throughout the episode. Their results show when trigger-based recovery can match more frequent consultation with fewer calls. The comparison depends on the task, monitor, and base policy. It does not show that delaying every model call helps, or that a monitor can always detect a failure. [Lai et al., *Toward Agentic Robotics*, §§4.3, 5.3](https://arxiv.org/abs/2611.34778v1)

Draw the rover loop again with two clocks. Put the sensor and motor commands on the fast clock. On the slower clock, put the decision about what to do if the rover keeps coming up short. Then ask which event makes the slow clock run. A fixed timer, a missed marker, and a sequence of observations that disagrees with the rover’s model would give you three different systems.

## Where learning enters

On the second floor, the feedback controller responds to what it sees. It never revises its assumption about how far a command will move it. A different controller could use the change in the distance reading after a full command to estimate how far such a command moves the robot on the current floor. It could then use that estimate on the next step. That would be **online adaptation** because the controller updates its estimate from experience during the trial. For a formal introduction to learning from interaction, see [Sutton and Barto’s discussion of the agent–environment interface](https://web.stanford.edu/class/psych209/Readings/SuttonBartoIPRLBook2ndEd.pdf#page=67).

Now imagine saving that estimate and using it with a different starting distance the next time the robot runs. To find out whether reuse helps, compare it with a robot that starts with the original estimate and gets the same number of commands. If you move to a new floor or swap the wheels, the saved estimate may hurt rather than help. Keep that result, too. Knowing *when not to reuse* what you learned is part of building a robot that can handle change.

Those are different things to test. Can the robot correct its motion as it goes? Can it use experience to update its behavior? And does what it learned still help on a trial it hasn’t seen? We’ll come back to those questions as the robots and tasks get more complicated.
