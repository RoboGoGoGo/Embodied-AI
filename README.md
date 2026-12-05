# Embodied AI

*A working title for a hands-on book about how robots sense, act, and learn.*

A robot moves toward a marker. It works on one floor and comes up short on another. Was the command wrong, did the wheels slip, or did the sensor give the robot the wrong idea about where it was? The answer matters because each failure calls for a different fix.

This book starts with small experiments like that one. It builds toward a larger question. How can robots reuse what they learn when the task, environment, sensors, or body change? Along the way, we’ll use simple controllers as baselines, build learning systems on top of them, and test what actually carries over.

The book is for curious programmers and robotics newcomers. The chapters use arithmetic, paper exercises, and short experiment designs, with readings that connect the examples to research. No robot or GPU is required. The [book outline](OUTLINE.md) maps out what each chapter is meant to teach.

The [recent research references](REFERENCES.md) point to the papers and the specific experiments discussed in the book. The latest literature pass covers work available through 5 December 2026.

## Run the rover lab

The [Python lab](labs/rover.py) reproduces the first two chapters’ examples of feedback, sensor bias, and sensor delay. From the repository root, run it with Python 3.8 or newer. There are no third-party dependencies.

```sh
python3 -B labs/rover.py --trace
python3 -B -m unittest discover -s labs -v
```

## Start reading

### Part I. Sensing and acting

1. [A Robot Is a Loop](chapters/01-a-robot-is-a-loop.md)
2. [Sensing What You Cannot See](chapters/02-sensing-what-you-cannot-see.md)
3. [Bodies, Commands, and Contact](chapters/03-bodies-commands-and-contact.md)

### Part II. Learning what to do

4. [Learning from Demonstrations](chapters/04-learning-from-demonstrations.md)
5. [Learning from Interaction](chapters/05-learning-from-interaction.md)
6. [Predicting the Consequences of Action](chapters/06-predicting-the-consequences-of-action.md)
7. [Language, Vision, and Robot Actions](chapters/07-language-vision-and-robot-actions.md)

### Part III. Evidence, transfer, and improvement

8. [Measuring Robot Learning](chapters/08-measuring-robot-learning.md)
9. [What Survives a Change of Robot?](chapters/09-what-survives-a-change-of-robot.md)
10. [Can a Robot Learn to Improve?](chapters/10-can-a-robot-learn-to-improve.md)

All ten chapters are in draft. The later experiments are proposals for what to test, not claims that the book’s examples have demonstrated transfer or self-improvement.
