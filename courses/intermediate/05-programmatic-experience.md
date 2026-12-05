# 5. Create Experience with Task Programs

Specify skill preconditions, postconditions and diverse scene splits.

**Course:** Embodied AI Intermediate. **Level:** Intermediate.

## What you will learn

By the end, you should be able to specify skill preconditions, postconditions and diverse scene splits.

## The idea

A scripted teacher can generate useful experience without a human demonstration for every episode. The teacher still contains human choices: object relationships, skill logic, retry rules and simulator state access. Record those assumptions as supervision.

Use scene variation that changes relevant geometry or dynamics, and separate development and evaluation seeds. A task program is an intent, not a success certificate. A reach skill can terminate at the requested pose while the subsequent grasp fails. Keep postcondition checks at both the skill and episode levels.

## Work it through

For pick-and-place, require the object to be graspable before pick, held before transport, and inside the intended tray after release. Vary an object pose while leaving identity labels unchanged to distinguish geometry failures from instruction failures.

## Your task

Write a workcell program completing both goals. Export it, identify its native replay contract, and design a ten-scene collection split plus a held-out split. Mark which observations the scripted teacher is privileged to use.

An editable **workcell** browser lab is available with this lesson on the website. Run the starter, change one behavior, and inspect a trace before using the reference solution.

## Check your understanding

Why retain failed generated episodes?

**Suggested answer.** They expose coverage gaps, contact failures and misleading success checks, and can support recovery learning. Dropping them can hide the actual collection cost.

## What to submit

Submit your prediction, the observed or calculated result, and an explanation of one limitation. Keep the conditions and any excluded attempts with your result. A paper-reading submission must also cite the relevant primary-source location.
