# 6. Predicting the Consequences of Action

Explain how predictions and new observations guide action.

**Course:** Embodied AI Basics. **Format:** Illustrated reading.

## What you will learn

By the end, you should be able to explain how predictions and new observations guide action.

## The idea

A world model predicts a consequence of an action. It can be a small rule, such as “one full command moves the rover 20 cm,” or a much richer learned system. A **planner** uses predictions to choose an action or sequence of actions that should help reach the goal.

![A wheeled robot meets a change from smooth floor to carpet. A motion model may need new measurements when conditions change.](../../assets/basics/06-prediction-and-observation.webp)

*A wheeled robot meets a change from smooth floor to carpet. A motion model may need new measurements when conditions change. AI-generated illustration.*

The floor transition in the image is an example of why a model’s expectation can differ from an observation. Neither a confident prediction nor a detailed generated image establishes what will actually happen. Friction, load, contact and sensing can differ from the assumptions used to make the prediction.

A robot can use new measurements to revise an estimate. It can also **replan**: choose the next action using the updated information. These are distinct changes. A fixed model can be used with feedback and replanning; learning a model changes the predictor itself.

A useful model should be tested beyond the examples used to fit it. A single measurement might be noisy, and a rule valid for a small movement might fail at a different speed or with a carried object.

## Work it through

A command of 0.5 leads to an observed 7 cm movement. Under a simple proportional model, the estimated full-command response is 7 ÷ 0.5 = 14 cm. With a 28 cm gap, two full commands are predicted to finish the movement.

After the first command, a fresh reading says the gap is 16 cm rather than the predicted 14 cm. Replanning uses the fresh reading for the next decision. The discrepancy is also evidence that the estimate is imperfect; it is not a reason to replace the reading with the prediction.

## Think it through

A robot predicts that pushing a box will move it 10 cm, but observes only 4 cm. List two possible explanations and one additional measurement that could help distinguish them.

## Check your understanding

Does updating the next plan always mean the robot learned a better model?

**Suggested answer.** No. A planner can use fresh observations with an unchanged model. Identify whether the prediction rule itself was updated and retained.

## Explain it in your own words

Describe the difference between predicting, measuring, replanning and learning a model.

## Optional deeper reading

[Original extended notes](../../chapters/06-predicting-the-consequences-of-action.md) expand the discussion. This lesson’s explanation and questions stand on their own.
