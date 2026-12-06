# Embodied AI Learning Center

Four courses connect first robot concepts to experimental practice and critical paper reading. The source material for the RoboGoGoGo Learning Center lives in this repository.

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

8 weeks · Reading seminar. An 8-week robotics reading seminar with five 2026 papers per week: two close readings, three comparison readings and a weekly evidence synthesis.

Prerequisites: Complete Basics; Intermediate is useful. Read methods, tables and simple mathematical notation.

## Use the courses

On the lab website, open **Resources → Learning Center** at `/resource/learning-center/`. Every course has its own lesson order, prerequisites and learning questions. Basics is an illustrated reading course with static Python examples and supplied outputs; executable coding and simulation practice live in the separate labs. Intermediate, Advanced and Paper Reading include specific browser experiments. The ten Basics lessons instead use photorealistic generated illustrations, 13 explanatory diagrams, worked examples, 20 checked Python snippets with input traces and reflection questions with answer guides. Start with the [robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=reach): eight progressively harder missions, a visible arm, step/replay, collision/drop diagnostics and seeded checks. The four original feedback, recovery, planning and skill-programming labs remain available. The original exercises use Python 3.8+ and the standard library. The Advanced neural labs have a separate optional CPU PyTorch environment, documented in the Advanced syllabus:

```sh
python3 -B -m unittest discover -s labs -v
python3 -B tools/check_basics_snippets.py
python3 -B tools/check_intermediate_snippets.py
python3 -B tools/check_graduate_snippets.py
```

The original [extended book drafts](OUTLINE.md), [research reading list](REFERENCES.md) and existing experiments are retained. They are optional background rather than prerequisites for the Basics course. The advanced and reading courses provide teaching material and proposed experiments, not claims of reproduced frontier-model or physical-robot results.

## Source and publication

`docs/site.json` selects the course lessons and catalog for the lab website. The importer publishes committed, pushed source revisions and checks their content hashes. Course reorganization does not change the labs’ behavior or grant a new reuse license.

## Robot workbench

The environment and mission catalog live in `labs/robot_workbench.mjs`. They are pure JavaScript and run both in Node and in the website’s isolated browser runtime. The website imports the exact committed bytes; normal builds verify their hash. See [the environment contract](docs/robot-workbench.md).

```sh
node --test labs/test_robot_workbench.mjs
```

## Advanced learning references

The [16-week Advanced syllabus](courses/advanced/README.md) adds 32 PNG figures, 32 checked numerical Python examples, formal derivations and CPU PyTorch learning experiments. Its neural trainers and synthetic-data boundaries are documented per week. Native robot experiments and large pretrained-model adaptation remain separately provisioned research extensions.
