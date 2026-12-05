# 4. Learning from Demonstrations

Explain what examples teach and why recovery examples matter.

**Course:** Embodied AI Basics. **Level:** Beginner.

## What you will learn

By the end, you should be able to explain what examples teach and why recovery examples matter.

## The idea

A demonstration pairs a situation with an action chosen by a teacher. Behavior cloning learns a rule that imitates these pairs. It can fail in situations absent from the examples. Small errors matter because an action changes which observation arrives next.

Suppose all examples show a block centered between the fingers. A learned policy may look accurate on those examples yet have no sensible action when the block starts to the left. Recovery demonstrations show how to return from a mistake. They are useful information, not free improvement: count the extra labels and the situations from which they were collected. Compare equal label budgets when asking whether the choice of examples helped.

## Work it through

A controller sees offsets −1, 0 and +1 cm. Examples only at 0 cm cannot establish the correction for both signs. A nearest-example rule will reuse the central action even when a left or right correction is needed.

## Your task

Run the recovery coding lab with nominal examples, then with recovery examples. Keep the action budget fixed. Record the label set, initial offset and outcome. Explain which states became covered rather than claiming that every unseen case is solved.

From the repository root, run the standard-library exercise:

```sh
python3 -B labs/imitation.py --budget 2 3
```

The lab is a small teaching environment or authored record set, not a physical-robot result.

An editable **recovery** browser lab is available with this lesson on the website. Run the starter, change one behavior, and inspect a trace before using the reference solution.

## Check your understanding

If you add ten recovery labels, is a better score evidence that label selection alone improved?

**Suggested answer.** Not by itself. You also increased the label budget. Compare methods with matched resources or explicitly report both changes.

## What to submit

Submit your prediction, the observed or calculated result, and an explanation of one limitation. Keep the conditions and any excluded attempts with your result. A paper-reading submission must also cite the relevant primary-source location.

## Optional deeper reading

[Original extended notes](../../chapters/04-learning-from-demonstrations.md). You can complete the course task without reading the research discussion.
