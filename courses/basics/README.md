# Embodied AI Basics

Identify the observation–action loop; diagnose sensor and control failures; run small experiments and report honest outcomes.

**Level:** Beginner. **Status:** First teaching edition, open for revision.

## Prerequisites

No robotics or machine-learning background. Basic arithmetic; coding is optional at first.

## How to study

Read a lesson, write a prediction, complete its task and check your explanation. Work at your own pace. The core exercises use a browser, paper or Python 3.8+ and its standard library. No robot or GPU is required. Advanced lessons teach research design; they do not pretend that CPU toy labs reproduce large models.

## Your first 15 minutes

Start with [Reach a marker](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=reach). Run the starter, notice the gap, then replace the fixed x/y values with the observed block position. Step through the command and compare your prediction with the scene. No Python setup is needed.

Read the first three lessons in order. Learn one coordinate, one grasp and one outcome check before tackling a whole transfer. Use the hint after an attempt; load the reference only after writing down what failed. Code is JavaScript in the browser, with an API card beside the editor. The existing Python labs remain optional extensions.

**Vocabulary:** an observation is measured information; an action is a command; a policy chooses commands; an episode is one reset-to-outcome attempt; success is a declared world-state condition. A run that reaches a target without learning is still useful control practice.

## Lessons

1. [A Robot Is a Loop](01-a-robot-is-a-loop.md) — Identify observations, actions, goals and feedback.
2. [Sensing What You Cannot See](02-sensing-what-you-cannot-see.md) — Distinguish sensor bias, noise, delay and missing observations.
3. [Bodies, Commands, and Contact](03-bodies-commands-and-contact.md) — Read units and coordinate frames before issuing a command.
4. [Learning from Demonstrations](04-learning-from-demonstrations.md) — Explain what examples teach and why recovery examples matter.
5. [Learning from Interaction](05-learning-from-interaction.md) — Separate actions, reward signals and task completion.
6. [Predicting the Consequences of Action](06-predicting-the-consequences-of-action.md) — Fit a simple motion model and use feedback to replan.
7. [Language, Vision, and Robot Actions](07-language-vision-and-robot-actions.md) — Turn an instruction into observable object-state goals.
8. [Measuring Robot Learning](08-measuring-robot-learning.md) — Calculate success rates without hiding failures or changing the test.
9. [What Survives a Change of Robot?](09-what-survives-a-change-of-robot.md) — Separate interface compatibility, adaptation and retained skill.
10. [Can a Robot Learn to Improve?](10-can-a-robot-learn-to-improve.md) — Distinguish improving a policy from improving a learning procedure.

## Completion task

Choose one rover or workcell task. Predict a failure, change one condition, repair the behavior, and report the result with a trace or calculation. Explain the difference between feedback, learning and task success.

## Assessment rubric

Assess conceptual accuracy, whether the task can be independently followed, whether the comparison controls its claimed mechanism, and whether limitations match the evidence. A polished result without traceable conditions is incomplete. This course issues no accredited certificate or automated mastery claim.
