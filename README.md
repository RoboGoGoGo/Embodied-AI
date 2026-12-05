# Embodied AI Learning Center

Four courses connect first robot concepts to experimental practice and critical paper reading. The source material for the RoboGoGoGo Learning Center lives in this repository.

## [Embodied AI Basics](courses/basics/README.md)

10 lessons · Beginner. Identify the observation–action loop; diagnose sensor and control failures; run small experiments and report honest outcomes.

Prerequisites: No robotics or machine-learning background. Basic arithmetic; coding is optional at first.

## [Embodied AI Intermediate](courses/intermediate/README.md)

6 lessons · Intermediate. Specify robot/data interfaces; compare imitation, interaction and model-based baselines; produce a reproducible experiment bundle.

Prerequisites: Complete Basics or explain feedback, episodes, reward and evaluation. Read and edit basic Python.

## [Embodied AI Advanced](courses/advanced/README.md)

6 lessons · Advanced. Design controlled studies of sensing, sequence policies, models, transfer and learning procedures, with explicit resource and evidence boundaries.

Prerequisites: Complete Intermediate. Comfort with probability, vectors, model fitting and reading learning-system diagrams.

## [Embodied AI Paper Reading](courses/paper-reading/README.md)

8 lessons · Reading seminar. Extract claims, methods, assumptions and evidence from primary papers; design an honest bounded reproduction proposal.

Prerequisites: Complete Basics; Intermediate is useful. Read methods, tables and simple mathematical notation.

## Use the courses

On the lab website, open **Resources → Learning Center** at `/resource/learning-center/`. Every course has its own lesson order, prerequisites, exercises and completion task. Browser coding labs are optional companions. Python exercises use Python 3.8+ and the standard library:

```sh
python3 -B -m unittest discover -s labs -v
```

The original [extended book drafts](OUTLINE.md), [research reading list](REFERENCES.md) and existing experiments are retained. They are optional background rather than prerequisites for the Basics course. The advanced and reading courses provide teaching material and proposed experiments, not claims of reproduced frontier-model or physical-robot results.

## Source and publication

`docs/site.json` selects the course lessons and catalog for the lab website. The importer publishes committed, pushed source revisions and checks their content hashes. Course reorganization does not change the labs’ behavior or grant a new reuse license.
