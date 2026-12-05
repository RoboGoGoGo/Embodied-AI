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

## Run the changed-floor experiment

The [planning lab](../labs/planning.py) fits the coefficient from two command–distance pairs, executes the first action on the changed floor, and compares three ways to choose the second action:

```sh
python3 -B labs/planning.py
```

| Method | Second command | Final gap on the changed floor |
| --- | ---: | ---: |
| Execute the original plan | 2/7 | 36/7 cm, about 5.14 cm |
| Replan from feedback, keep the old model | 4/7 | 16/7 cm, about 2.29 cm |
| Replan and fit the new coefficient | 4/5 | 0 cm |

All three use two movement commands. The last method gets its new coefficient from the first move and its observed displacement; it isn't handed the floor's coefficient as a model input. This arithmetic world has exact measurements and constant gain. Under those assumptions one nonzero move determines the coefficient. A real rover would need to account for sensor noise, slip, command dead zones and changes during the move.

Repeat the calculation with a biased displacement reading. If a full command actually travels 10 cm but the measurement says 12 cm, the update fits 12. It then commands `8/12` and leaves about 1.33 cm. Updating from experience helped in this case, but the update did not make the sensor correct. Evaluate the final gap with a separate measurement.

## Ask what the model changes in a decision

Two models can make similarly small average errors while choosing very different actions. Suppose one predicts a harmless empty space where the other predicts a collision. Their disagreement near contact matters more than a larger pixel error in a distant background. Test prediction where a choice could change, then execute the chosen action under an independent outcome check.

RoboWM-Bench makes this connection explicit by converting generated manipulation behavior into robot actions and evaluating execution. Its experiments distinguish plausible-looking predictions from behavior that can be realized by the tested robot and reconstruction pipeline. Action extraction and reconstructed physics are part of that measurement, so a failure is not automatically attributable to the video model alone. The useful lesson is to test the prediction-to-action chain rather than treating visual quality as task success. [Jiang et al., *RoboWM-Bench*, §§3.2–3.5 and 4](https://arxiv.org/html/2604.19092v1)

For the sorter, use three checks. First, predict the next observation after a recorded action. Second, ask the model to compare actions that might lead to different outcomes. Third, execute the selected action and measure what happened. A model could pass the first check on familiar trajectories yet miss an important alternative. It could rank alternatives correctly while a faulty controller prevents execution. Log enough to distinguish those cases.

Planning also consumes time. If a sensor frame is already 40 ms old and planning takes another 60 ms, the first action starts from information at least 100 ms old, before transport and execution overhead. More candidate trajectories can improve a search while making its starting state less current. Report prediction accuracy, decision latency and closed-loop outcome together.

## Plan for disagreement between models

The rover is 6 cm from the marker. Its recent motion is compatible with two models. One says a full command moves it 10 cm. The other predicts 14. A half command could move the rover anywhere between 5 and 7 cm under these models. If passing the marker is forbidden, taking the average prediction and commanding a half move would hide the unsafe outcome. A command of `6/14 = 3/7` stops at the marker in the faster model and leaves about 1.7 cm to go in the slower one. It meets a 2 cm tolerance in both without passing the marker, **if** the two models bound what actually happens. An interval from two approximate models is not a guarantee about an unknown floor.

Probabilistic ensembles with trajectory sampling (PETS) use an ensemble of learned dynamics models and sample possible futures through them. That is one way to carry uncertainty farther than a single step. The toy comparison above uses endpoints and a worst-case rule to make the idea visible. It is not the PETS planner. What both illustrations show is why the same average prediction can lead to different decisions once you consider the range of outcomes. [Chua et al., *Deep Reinforcement Learning in a Handful of Trials using Probabilistic Dynamics Models*](https://arxiv.org/abs/1805.12114)

A planner doesn’t always need to predict each raw sensor value. TD-MPC2 plans in a learned internal representation and uses predicted rewards alongside estimates of longer-term value. An internal state can be useful without rendering the next camera frame. But if it discards whether the gripper actually holds the object, it may plan on a distinction the model can no longer make. Judge the representation by the decisions it supports under the conditions you care about. [Hansen et al., *TD-MPC2*](https://arxiv.org/abs/2310.16828)

### Compare the shortcuts

Run the same changed-floor trials with an open-loop plan, a planner that replans with a fixed model, and one that can update the model. Use the feedback rule from Chapter 1 as a non-planning baseline. Keep the movement budget fixed and report model updates and their extra measurements. If replanning helps as much as updating on these trials, you have evidence for using feedback during execution, not for the more expensive learning step.

## Use the model for practice before deployment

A world model can help at training time even if the deployed policy never plans with it. DiWALI learns an internal action representation by asking what change could explain two consecutive frames. Human video can contribute those changes without recording robot commands. A separate decoder, trained on robot play, translates the internal action and current state into commands the robot can execute. This lets the team refine a policy by running it inside the learned model before retesting it on hardware. [Chandra et al., *DiWALI*, §§IV, V-E](https://arxiv.org/abs/2611.24836v1)

The physical experiment is a useful lesson in what “learning from human video” does and doesn’t mean. The humans used the same workspace and objects, the decoder needed robot play, and the physical skills used five robot demonstrations as well as 50 human demonstrations per skill. Across three skills, reported real-robot success rose from 53% to 70% after refinement in the model. No new robot interaction was used **for that refinement step**. The result doesn’t show that the full system was learned without robot data, or that unrelated internet video would produce the same gains. [Chandra et al., *DiWALI*, §V-E, Appendix A.3](https://arxiv.org/abs/2611.24836v1)

Apply the same accounting to the rover. Suppose you learn its motion model from 30 physical commands and use it to try 300 hypothetical approaches to the marker. Keep the cost of those 30 commands in the ledger. Then test the best policy under real observations on a fresh run. A higher score in the model is a reason to run that test, not a reason to skip it.
