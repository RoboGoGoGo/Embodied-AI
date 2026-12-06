# Embodied AI Paper Reading

An 8-week robotics reading seminar with five 2026 papers per week: two close readings, three comparison readings and a weekly evidence synthesis.

**Level:** Reading seminar. **Duration:** 8 weeks. **Reading load:** 5 papers each week, 40 distinct papers total. **Selection:** 2026 research; sources checked through **6 December 2026**. Each week starts from a November–December lead paper and compares it with related 2026 work. Older foundational reading remains optional background.

## Prerequisites

Complete Basics; Intermediate is useful. Be comfortable reading a method diagram, experimental table and simple mathematical notation. Advanced can be taken alongside this seminar. Reading requires no robot or GPU; reproductions have paper-specific requirements.

## How to study

This is a weekly research seminar, not one lesson per paper. All five papers contribute to the shared question. Read the first two closely, including methods and a relevant ablation; read the other three through their targeted comparison prompts. The numbered order builds the discussion rather than ranking scientific quality.

Allow about six preparation hours and a two-hour meeting per week. Produce two detailed evidence cards and a five-row comparison matrix, then revise one claim after discussion. Team presentation roles may rotate, but everyone should understand all five comparison rows. Self-study learners can use the discussion prompts and answer guide as a written debate.

## Weekly schedule

| Week | Shared robot question | Close readings | Weekly load |
| --- | --- | --- | --- |
| 1 | [Sensing, Touch and Transferable Representations](01-sensing-touch-and-representations.md) | SeeingTouch + LingBot-Touch | Five papers |
| 2 | [Recovery, Correction and Retention](02-recovery-correction-and-retention.md) | OopsieRecover + RePO-VLA | Five papers |
| 3 | [World Models and Executable Actions](03-world-models-and-executable-actions.md) | DiWALI + SimPWM | Five papers |
| 4 | [Long-Horizon and Coordinated Control](04-long-horizon-and-coordinated-control.md) | Relate2Act + PILOT | Five papers |
| 5 | [Instruction Fidelity and Robot Benchmarks](05-instruction-fidelity-and-benchmarks.md) | ManipScope + RoboInF | Five papers |
| 6 | [In-Context Robot Learning and Memory](06-in-context-learning-and-memory.md) | ICLWorld + RoboScript / WICL | Five papers |
| 7 | [Reward Models and Trustworthy Evaluation](07-reward-models-and-evaluation.md) | RoboGrade + RoboReward | Five papers |
| 8 | [Autonomous Improvement and Research Claims](08-autonomous-improvement-and-research.md) | LoopEngine + ReSkill | Five papers |

Each weekly page includes all five primary-source links, exact titles, first-submission dates, pinned revisions, reading roles and individual evidence questions. The eight earlier lead-paper URLs and their previous aliases still redirect to the corresponding weekly guide.

## Reading scope and recency

The forty selected papers were first submitted between January and December 2026. The eight lead readings are from November–December; companion readings provide same-year context rather than a historical syllabus. The visible dates distinguish an early-2026 companion from a December lead. This is a dated reviewed selection, not an automatically refreshed or exhaustive feed.

The syllabus pins arXiv v1 so section references and discussion remain stable; a later revision may exist. “arXiv preprint” describes the linked document and does not assert peer-review status. Bibliographic title/date checks are recorded separately from a full methodological review. Learners must inspect the linked methods/evaluation and supply exact evidence locations; the course does not claim independent replication of these results.

## Evidence-card template

- **Claim and location:** one falsifiable statement with a section, figure, table or appendix pointer.
- **Mechanism:** inputs, changed component, outputs and retained artifact.
- **Supervision and exposure:** demonstrations, labels, rewards, target data and human assistance.
- **Comparison:** baseline, split, budget and mechanism-specific ablation.
- **Observed evidence:** distinguish author reports, inspected artifacts and your own measurements.
- **Limitations:** missing information, alternative explanation and the result that would falsify your interpretation.
- **Reproduction scope:** available code/data/model revisions, runtime, resources and partial-reproduction boundary.

## Five-paper synthesis

A weekly synthesis answers one common question instead of concatenating five abstracts. Use a common ledger, reconstruct a key mechanism and explain at least one pair that cannot be ranked fairly because its conditions differ. Include an explicit negative result, missing artifact or unresolved ambiguity. Headline scores without a compatible evaluator are not a comparison.

Browser diagnostics remain optional, separate kinematic analogies. Native simulation, hardware and full model reproductions require their own setup and evidence. Nothing in the reading course changes the user’s robot runtimes or claims a reviewed method has been implemented locally.

## Completion task

Submit eight weekly matrices covering all 40 papers, sixteen close-reading evidence cards and eight brief syntheses. The final submission connects two weeks under one falsifiable research question and proposes a bounded reproduction with an artifact-availability audit and resource estimate. A carefully justified negative result or partial reproduction is acceptable.

## Assessment rubric

Weekly comparison matrices and syntheses: 40%. Close-reading evidence cards: 35%. Final cross-week reproduction proposal: 25%. Assess mechanism accuracy, supporting locations, exposure/resource accounting and whether the control could reject the preferred claim. No accredited certificate or automated mastery claim is issued.
