# Embodied AI Basics

Learn robot sensing, control, learning, planning and evaluation through illustrated lessons, explanatory diagrams, worked calculations, annotated Python and answer guides.

**Level:** Beginner. **Format:** Illustrated reading with code examples. **Study time:** About 5–7 hours across ten lessons and a synthesis exercise; self-paced. **Status:** First teaching edition.

![A robot arm, wheeled robot, quadruped and humanoid illustrate different bodies and ways to move.](../../assets/basics/03-robot-bodies.webp)

*The same observation–action loop can appear in very different bodies. AI-generated illustration of generic body types, not a hardware comparison.*

## Prerequisites

No robotics, programming or machine-learning background. Basic arithmetic is enough. You will meet functions, small tables of data and simple calculations; each code example includes its inputs, expected output and explanation. No installation is required to study these pages.

## What you will learn

By the end, you should be able to trace an observation through a decision and a physical outcome; distinguish sensing errors from control errors; explain how demonstrations, rewards and predictive models supply different learning signals; and judge what an evaluation actually establishes. You will also distinguish using feedback, adapting a policy and improving a learning procedure.

These ideas apply across arms, mobile robots, quadrupeds and humanoids. The numerical examples stay deliberately small so that you can inspect their assumptions rather than treating a complex implementation as evidence that something works.

## How to study

Allow about 25–40 minutes per lesson. First read the goals and inspect the illustration and the mechanism diagrams. Follow the mechanism sections, work through the arithmetic, then trace the two Python examples. Answer the thinking questions before reading the explained answers. Finish by explaining the mechanism in your own words and naming one way it can fail.

The course has three connected parts:

- **Sensing and physical action, lessons 1–3:** How a robot observes, chooses commands and interacts through a particular body.
- **Ways to learn and plan, lessons 4–6:** What demonstrations teach, what rewards teach and how predictions can guide decisions.
- **Grounding and evidence, lessons 7–10:** What instructions mean physically, how to test results, what transfers and what would count as improving a learner.

The examples use authored numbers and conditions. Their outputs illustrate mechanisms; they are not measured robot results. Optional deeper readings support each lesson without being required to understand it.

## How to read the code

Python reads these examples from top to bottom. A name such as `gap_cm` holds a value; its suffix states the unit. A list such as `[1, 2, 3]` holds several values. A dictionary such as `{"gap_cm": 12}` gives a value a named field, and `observation["gap_cm"]` reads that field. A dictionary of fields is a convenient teaching representation, not automatically a complete robot data standard.

`def` introduces a function: a reusable calculation with named inputs. Indented lines belong to that function or to a decision or loop. `return` hands a result back to the caller; `print` displays it. A line beginning with `#` is an explanatory comment. `if` chooses a branch and `for` repeats an operation for supplied values. `None` means there is no available value; it is different from a measured zero. `True` and `False` represent a yes/no condition. Comparisons such as `<=` ask whether one value is less than or equal to another.

Read one input through the function, then compare your result with **Expected output**.

A pair such as `(4, 5)` is a tuple: `[0]` selects its first item and `[1]` its second. `+=` adds to a running total and `*=` multiplies a running value. A string beginning with `f` inserts values in braces; `:.2f` displays two decimal places and `:.1%` displays a percentage. You do not need to memorize the syntax. Every snippet has a “Trace one input” walkthrough; follow that before interpreting the complete output. Units, assumptions and what the calculation cannot establish matter as much as the syntax. A few lines that calculate a command or check a supplied flag do not constitute an autonomous robot.

## Lessons

1. [A Robot Is a Loop](01-a-robot-is-a-loop.md) — Trace state, observation, estimate, policy, controller and feedback; distinguish control from learning.
2. [Sensing What You Cannot See](02-sensing-what-you-cannot-see.md) — Reason about sensor coverage, calibration, noise, bias, missing values and time alignment.
3. [Bodies, Commands, and Contact](03-bodies-commands-and-contact.md) — Explain joints, kinematics, units, coordinate frames, trajectory clearance and physical contact.
4. [Learning from Demonstrations](04-learning-from-demonstrations.md) — Follow teleoperation records into a supervised objective; diagnose coverage, timing and recovery failures.
5. [Learning from Interaction](05-learning-from-interaction.md) — Calculate returns, follow a simple reward-estimate update and separate reward from task completion.
6. [Predicting the Consequences of Action](06-predicting-the-consequences-of-action.md) — Fit a simple response model, compare uncertain predictions and explain replanning.
7. [Language, Vision, and Robot Actions](07-language-vision-and-robot-actions.md) — Connect instructions to objects, relations, stages, action interfaces and observable completion.
8. [Measuring Robot Learning](08-measuring-robot-learning.md) — Specify candidates and conditions; inspect denominators, leakage, uncertainty and matched controls.
9. [What Survives a Change of Robot?](09-what-survives-a-change-of-robot.md) — Separate interface adaptation from learned transfer and measure both target gains and source retention.
10. [Can a Robot Learn to Improve?](10-can-a-robot-learn-to-improve.md) — Identify retained changes and design a comparison that tests a learning procedure on later problems.

## Synthesis: diagnose a cup-placement system

A robot must put a cup on a shelf and release it. Its wrist camera is sometimes blocked by the hand. Commands move the hand in the robot-base frame, but the target is detected in the camera frame. Demonstrations show only successful approaches from one side. A reward increases when the hand approaches the cup. Evaluation reports eight successes in ten executed trials, excluding two scheduled trials whose resets failed. The robot is then given a longer tool, and only the new shelf task is rechecked.

Write a one-page diagnosis that answers these questions:

1. What observations, action units and coordinate transformations must be declared? How could an extra viewpoint help, and what would it still leave uncertain?
2. Why does a correct target detection not guarantee a correct movement? What does the longer tool change about reach, collision and command interpretation?
3. What is missing from the demonstration coverage? Why could low action-prediction error coexist with failed placement?
4. How could the robot collect approach reward without completing the task? Define a separate completion check that requires release and supported placement.
5. What are the scheduled and executed denominators? Which task conditions, failures and resource costs should accompany the result?
6. What would you freeze, adapt and re-evaluate after the tool change? What evidence would be needed for a claim about a better learning procedure?

### Compare your reasoning

A strong answer identifies camera-to-base calibration, timestamps and action units before attributing errors to learning. It explains that another viewpoint may reduce occlusion but does not remove calibration or contact uncertainty. The tool change affects the relationship between robot joints and the working tip, and may alter physical interaction. Recovery examples or a learning method that addresses unfamiliar states are needed; repeating the same successful approach adds little coverage.

Approach reward can be earned while the cup remains on the table or in the hand. Completion requires evidence about the cup, its support and release, under a declared tolerance and observation period. The executed rate is 8/10; the scheduled rate is 8/12, about 66.7%, with two reset errors reported separately. Source-task checks must accompany target adaptation, and a better policy on one task does not establish a better improvement procedure. The latter needs a retained procedural change tested against a matched fixed procedure on later problems.

## Learning check

You are ready to continue when you can explain the synthesis without relying only on terms such as “more data” or “a better model.” Name the missing information, how an update would use it, what would be retained and what independent observation would test the result. Revisit the relevant lesson if you cannot connect one of those steps.

## Illustrations and diagrams

Ten scene illustrations are photorealistic AI-generated educational assets. Thirteen additional technical diagrams explain mechanisms, timing, coordinates and evaluation with exact authored labels and calculations. These diagrams are reproducible plots, not generated photographs. On smaller screens, diagrams scroll horizontally and link to full-size versions. Captions and prose explain the concepts without relying on text inside the image. [Image provenance and prompts](../../assets/basics/README.md) accompany the assets. The images illustrate scenarios rather than documenting measured robot experiments.
