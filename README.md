# Embodied AI Learning Center

Four courses connect first robot concepts to experimental practice and critical paper reading. This repository contains the Learning Center materials for [RoboGoGoGo](https://robogogogo.com/), a research project on robot intelligence.

**Practice.** Try a policy evaluation exercise. Suppose two controllers each succeed on eight of ten identical starting conditions. One fixes two previous failures but loses two earlier successes. Which four trials would you replay, and what evidence would help distinguish a changed grasp from a changed reset?

## [Embodied AI Basics](courses/basics/README.md)

10 lessons · Beginner. Learn robot sensing, control, learning, planning and evaluation through illustrated lessons, explanatory diagrams, worked calculations, annotated Python and answer guides.

Prerequisites: No robotics, programming or machine-learning background. Basic arithmetic is enough.

## [Embodied AI Intermediate](courses/intermediate/README.md)

16 weeks · Intermediate. A 16-week robot-first semester: sensing, bodies and skills lead into geometry, control, neural learning, reinforcement learning, world models and reproducible experiments.

Prerequisites: Complete Basics; algebra and basic Python. Vectors, probability and derivatives are introduced through robot problems.

## [Embodied AI Advanced](courses/advanced/README.md)

16 weeks · Advanced. A 16-week advanced semester on robot decision-making under uncertainty, estimation, control, neural RL, action generation, world models, transfer and reproducible research.

Prerequisites: Complete Intermediate; linear algebra, multivariable calculus, probability and Python. Basic PyTorch is useful; bridge exercises and an isolated CPU setup are provided.

## [Embodied AI Paper Reading](courses/paper-reading/README.md)

Weekly reading · Five recent papers per entry, with one paragraph summarizing each paper. The [14–20 December selection](courses/paper-reading/03-week-of-2026-12-14.md) asks how to tell what changed when a robot improves. Earlier weeks remain available.

Prerequisites: Read directly; other courses provide optional technical background.

## Use the courses

On robogogogo.com, open **Resources → Learning Center** at `/resource/learning-center/`. Every course has its own lesson order, prerequisites and learning questions. Basics is an illustrated reading course with static Python examples and supplied outputs; executable coding and simulation practice live in the separate labs. Intermediate and Advanced include specific browser experiments. Paper Reading publishes dated research summaries. The ten Basics lessons instead use photorealistic generated illustrations, 13 explanatory diagrams, worked examples, 20 checked Python snippets with input traces and reflection questions with answer guides. Start with the [robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=reach): eight waypoint missions and four timed control challenges, a visible arm, step/replay, collision/drop diagnostics and seeded checks. The four original feedback, recovery, planning and skill-programming labs remain available. The original exercises use Python 3.8+ and the standard library. The Advanced neural labs have a separate optional CPU PyTorch environment, documented in the Advanced syllabus:

```sh
python3 -B -m unittest discover -s labs -v
python3 -B tools/check_basics_snippets.py
python3 -B tools/check_intermediate_snippets.py
python3 -B tools/check_graduate_snippets.py
```

The original [extended book drafts](OUTLINE.md), [research reading list](REFERENCES.md) and existing experiments are retained. They are optional background rather than prerequisites for the Basics course. The advanced and reading courses provide teaching material and proposed experiments, not claims of reproduced frontier-model or physical-robot results.

## Sensing and uncertainty exercise

The optional [paired sensor-fusion experiment](labs/sensor_fusion.py) connects Basics lesson 2, Intermediate week 6 and Advanced week 2. It shows why two agreeing cameras can still produce an overconfident estimate, and separates correlated random errors from fixed calibration bias. Run `python3 -B labs/sensor_fusion.py --seed 0 --trials 5000 --output runs/sensor-fusion/seed-0.json`; preserve a new output for each attempt. It uses authored scalar observations and the standard library, with no browser simulation or physical sensing claim.

## Source and publication

`docs/site.json` selects the course lessons and catalog for robogogogo.com. The importer publishes committed, pushed source revisions and checks their content hashes. Course reorganization does not change the labs’ behavior or grant a new reuse license.

## Robot workbench

The environment and mission catalog live in `labs/robot_workbench.mjs`. They are pure JavaScript and run both in Node and in the website’s isolated browser runtime. The website imports the exact committed bytes; normal builds verify their hash. See [the environment contract](docs/robot-workbench.md).

```sh
node --test labs/test_robot_workbench.mjs
```

## Advanced learning references

The [16-week Advanced syllabus](courses/advanced/README.md) adds 32 PNG figures, 32 checked numerical Python examples, formal derivations and CPU PyTorch learning experiments. Its neural trainers and synthetic-data boundaries are documented per week. Native robot experiments and large pretrained-model adaptation remain separately provisioned research extensions.

## Licensing of original work

Original software is available under [Apache-2.0](LICENSE); original
documentation and media are available under [CC BY 4.0](LICENSE-CONTENT).
See [LICENSING.md](LICENSING.md) for scope, existing licenses and third-party
exceptions.
