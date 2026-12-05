# 2. Sensing What You Cannot See

The rover sees the marker 16 centimeters away. While the reading travels from the sensor to the controller, the wheels move six centimeters. The number on the screen is still 16. At the moment you act on it, the true gap is 10.

The sensor was right. The controller was answering a different question.

In Chapter 1, we read the sensor just after each movement stopped. Physical systems don’t always give us that clean order. A camera may deliver an old frame, a wheel encoder may report rotation while the tire slips, and an object can disappear behind the robot’s own hand. To decide what to do now, the robot often needs an estimate of something it cannot directly observe now.

## A reading needs a timestamp

Four readings can all be wrong for different reasons. A biased sensor consistently reads short. A noisy one changes even when the rover is still. A delayed one describes the wrong instant. A missing reading describes nothing at all. Averaging several samples might help with some noise. It will not remove a constant offset or tell you when an old sample was taken.

Suppose a measurement captured at step 0 arrives at step 2. It reports 16 centimeters. In those two steps, the controller sent commands expected to move the rover three centimeters each. Under that motion model, the present gap is estimated at `16 − 3 − 3 = 10 cm`. But if the wheels slipped and each move covered two centimeters, it would be 12. Keeping a timestamp and a command history lets us make the estimate. It doesn’t make the estimate exact.

## Predict, then correct

A simple estimator alternates between two jobs. First, **predict** where the robot is after the latest command. Then, when a new reading arrives, **correct** the prediction using that reading. The prediction fills the gaps between measurements. The measurements keep an imperfect model from drifting unchecked.

Say the rover’s prediction is 10 cm and a fresh, calibrated reading says 12 cm. Taking the midpoint gives 11 cm. That rule is easy to try, but there is no general reason to trust the model and sensor equally. When the rover’s wheels are slipping, its movement model may be the weaker source. When the marker is partly hidden, the range reading may be weaker instead. If the two sources fail in the same way, agreement can be misleading. The controller should also know when its estimate is too uncertain to justify another full move.

### Give uncertainty units

Take the same prediction and reading. Suppose the errors are independent and centered at zero, with predicted-gap variance of 4 cm² and measurement variance of 1 cm². In the scalar Kalman update, the correction weight is `4 / (4 + 1) = 0.8`. Move 80 percent of the way from the prediction to the reading and the estimate becomes `10 + 0.8 × (12 − 10) = 11.6 cm`. The update treats the fresh reading as the more precise source. If its variance were larger than the prediction’s, the weight would be less than one half. A Kalman filter repeats this update alongside a prediction that carries forward uncertainty. [Welch and Bishop, *An Introduction to the Kalman Filter*](https://www.cs.utexas.edu/~pstone/Courses/393Rfall15/readings/Welch%2BBishop-TR-95.pdf)

None of that corrects a persistent four-centimeter bias by itself. If you keep seeing that shift at several known distances, model or calibrate it instead of describing it as random noise. Likewise, when readings are delayed, first account for *when* you measured. Combining a precise old reading with a precise current prediction as if they described the same instant will make you confidently wrong.

### Make the delay visible

Run the [rover lab](../labs/rover.py) with `--trace`. On the first floor, a one-step delay makes the rover act four times rather than three. By the time it receives the reading that said zero, it is 20 cm past the marker. The delay-aware policy subtracts the travel predicted since that reading was captured. It stops correctly on that floor. Run that same correction with `gain=14` and the nominal 20 cm model subtracts too much travel. Timing compensation and a correct motion model are separate requirements. The trace gives you a way to test them separately.

### An observation can be designed

Imagine the gripper’s fingertips contain a touch sensor, but its policy only accepts images and robot state. One option is to retrain the policy with a new touch input. SeeingTouch takes another route. It maps the sensor’s output to a common contact representation and displays it on a small light panel in the robot’s camera view. The model can learn to see where contact is strongest without having a separate tactile input. This is an engineered change to what the camera observes. It does not mean the robot inferred touch from ordinary images alone. [Zhang et al., *SeeingTouch*, §§III–IV](https://arxiv.org/abs/2612.06044v1)

Think of this as changing the instrument rather than changing the filter. The map preserves where the sensor reports the strongest contact. Its colors are not calibrated pressures, and a small display might lose fine cues that signal slip. The authors compared the display with digital versions, but their controls did not isolate the contribution of using a physical display. A follow-up could feed the same contact stream through both paths and match update rate and view before scoring an insertion task. A difference would then be easier to attribute to the way the measurement was presented. [Zhang et al., *SeeingTouch*, §§III-A, V–VI](https://arxiv.org/abs/2612.06044v1)

## Try it on paper

Suppose the 16 cm sample is one move old, and that move could have covered anywhere from 2 to 4 cm. What is the range of plausible current gaps? Would you issue another full command if it might move 14 cm? Then ask a different question. If a stationary rover reads 4 cm short at every known test distance, would you tune the motor gain or correct the measurement?

The old sample puts the gap between 12 and 14 cm, so a full command could overshoot. The stationary test points to a constant offset across the distances checked. Fixing motor gain would leave that offset in place. That’s the payoff of separating sensing from control. The same bad stop calls for different fixes depending on what went wrong.

Further reading. [Russ Tedrake, *Output Feedback*](https://underactuated.csail.mit.edu/output_feedback.html)
