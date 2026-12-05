# 6. Predicting the Consequences of Action

The rover has 18 centimeters left before the marker. One full command won’t get it there. Two full commands will go too far. How should it decide what to do in between? A controller can map the gap straight to a command. A planner can ask another question first. What will happen if I try this action, and what will still be possible afterward?

To ask that question, the planner needs a **model**. In this chapter the model is a single number, how far the rover moves for a full command. It’s enough to show why prediction is useful, and what happens when a confident model is wrong.

## Fit a model, then use it

On the rover’s second floor, record two trials with an accurate range sensor. A half command closes the gap by 7 cm. A full command closes it by 14 cm. The measurements fit a toy model in which displacement is `14 cm × command`. It agrees with the observations. We haven’t learned from two trials whether the rule will still hold for much smaller commands, near an obstacle, or on another surface.

From a gap of 18 cm, a plan of two full commands predicts 28 cm of travel, which overshoots by 10 cm. A full command followed by a `2/7` command predicts `14 + 4 = 18 cm`. Both sequences are legal under the command limits. The model lets us compare their consequences before choosing one. A more serious planner would compare many more sequences and reject ones that violate constraints along the way.

## Replan after the first move

The rover crosses onto a floor where a full command moves only 10 cm. If it blindly executes the two commands from the earlier plan, it travels a little under 13 cm and stops more than 5 cm short. If it instead executes the first command and checks the sensor, it discovers the remaining gap is 8 cm, not the predicted 4.

At this point there are two different repairs. **Replanning** starts from the new reading, even if the old model is unchanged. Using the old coefficient gives a next command of `8/14`, which actually travels about 5.7 cm and still leaves about 2.3 cm. **Updating the model** uses the observed discrepancy as evidence about the floor. If the new coefficient really is 10 cm per full command, a `0.8` command should close the gap. One observation gives a useful clue, not a guarantee that the new response will persist. A fixed-length plan followed by another plan from the next observation is the basic idea behind receding-horizon control. [Russ Tedrake, *Trajectory Optimization*](https://underactuated.csail.mit.edu/trajopt.html)

## Try it on paper

Imagine a model that overpredicts travel by 1 cm on every full command. How far apart are its predicted and actual positions after five such commands without replanning? What would you log on real rollouts to distinguish a bad one-step model from a bad plan that used an accurate model?

The positions differ by 5 cm in this simple example. Log the predicted next observation and what actually arrived after each executed command, not just the planned endpoint. Then score whether the robot reached the goal. Prediction error tells us how surprising an outcome was. It does not, by itself, tell us whether the planner chose a useful goal or whether the robot got there.
