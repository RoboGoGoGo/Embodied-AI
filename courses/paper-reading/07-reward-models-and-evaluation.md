# 7. Reward Models and Trustworthy Evaluation

What decision can a learned score reliably support: ranking, completion, progress or control?

**Course:** Embodied AI Paper Reading. **Week:** 7 of 8. **Level:** Reading seminar. **Reading load:** Five papers: two close readings and three targeted comparison readings.

## What you will learn

- Explain the week’s robot problem and the information each method receives.
- Compare all five readings using a common mechanism, supervision and evaluation ledger.
- Defend one causal comparison with evidence locations, resource accounting and a falsifying result.

## Primary readings

Read in the numbered order. Papers 1–2 are close readings of methods, evaluation and ablations. Papers 3–5 are required comparison readings: study their framing and the method/evaluation sections named below. Every paper has a direct primary-source link, first-submission date and pinned revision. Dates refer to the original arXiv submission, not a claim of peer-reviewed publication. Sources checked **2026-12-06**; newer revisions may exist.

| Order | Paper | First submitted · revision | Reading mode |
| --- | --- | --- | --- |
| 1 | [RoboGrade: Measuring Robotic Execution Quality Beyond Binary Success](https://arxiv.org/abs/2611.40931v1) | 2026-11-30 · v1 | Close reading |
| 2 | [RoboReward: General-Purpose Vision-Language Reward Models for Robotics](https://arxiv.org/abs/2601.00675v1) | 2026-01-02 · v1 | Close reading |
| 3 | [Robotic Reward Models in the Foundation-Model Era](https://arxiv.org/abs/2611.20741v1) | 2026-11-16 · v1 | Comparison reading |
| 4 | [Intrinsic Robot Rewarding: Reusing VLA Representations for Autonomous Evaluation and Policy Improvement](https://arxiv.org/abs/2609.17115v1) | 2026-09-15 · v1 | Comparison reading |
| 5 | [ReCoVLA: VLM-Guided Reward Compilation for Failure Recovery in Vision-Language-Action Policies](https://arxiv.org/abs/2606.09630v1) | 2026-06-08 · v1 | Comparison reading |

## The idea

Quality scoring, reward-model training, a reward taxonomy, feature reuse and semantic reward compilation address different measurement problems. Classify the native output before discussing how it enters learning. Agreement with human rankings does not by itself establish accurate dense rewards or reliable constraint detection.

The purpose of the group is a comparison under one question, rather than five disconnected summaries. Begin with the robot information/action loop, then locate each paper’s changed component. Keep the authors’ reports separate from your own observations and from a proposed reproduction. A promising abstract establishes what to inspect; it does not fill in missing protocol details.

## Reading guide

### 1. RoboGrade

**Why it is here.** Execution quality separates completion, progress, harm, retries and recoverability.

**Read for evidence.** Inspect annotation dimensions and the aggregate score. Compare component judgments with pairwise human preferences.

**Bring to discussion.** Can a single scalar rank conceal a decisive harmful event?

### 2. RoboReward

**Why it is here.** A reusable reward model needs failure and partial-progress supervision.

**Read for evidence.** Trace negative/near-miss construction and reward-model splits. Separate offline scoring accuracy from actual policy-learning gains.

**Bring to discussion.** Could temporally clipped successful videos fail to represent real physical failure modes?

### 3. RRM taxonomy and benchmark

**Why it is here.** Different reward outputs answer different measurement questions.

**Read for evidence.** Use the semantic taxonomy to classify all five readings. Inspect the task-state versus chronology contrasts and missing-view tests.

**Bring to discussion.** Can good whole-episode ranking justify dense step-by-step credit assignment?

### 4. Intrinsic Robot Rewarding

**Why it is here.** Reusing frozen policy features changes evaluator cost and assumptions.

**Read for evidence.** Locate the reference bank and scoring rule. Separate a proposed improvement pathway from an executed closed-loop learning experiment.

**Bring to discussion.** Which task changes break an endpoint-similarity reward even when image features are stable?

### 5. ReCoVLA

**Why it is here.** A semantic reward compiler can train a separate recovery controller.

**Read for evidence.** Trace the failure descriptor, reward mask, residual-policy training and deployment interface. Identify privileged simulator signals.

**Bring to discussion.** Does freezing the base VLA mean the recovery system itself is training-free?

## Work it through

Use this common comparison ledger for all five papers: **score meaning; label/negative source; reference data; missing evidence; temporal bias; calibration; downstream decision; independent outcome checker**. Add an exact section, figure, table or appendix location for every factual entry. Use “not reported” when the reviewed revision does not supply an answer. Do not infer artifact availability from a sentence promising a future release.

Work through this case before seminar: **A reward model gives higher scores to later frames of a failed attempt. Design a counterexample that distinguishes elapsed time from physical task progress.** First write a predicted diagnosis without looking at the answer guide. Then choose two readings whose mechanisms suggest different explanations. State an intervention that would distinguish them and the observation needed to decide between those explanations.

**Proposed controlled comparison.** Construct contrast pairs that decouple chronology from actual progress, remove the decisive view and include failures absent from success-heavy data. Evaluate both score validity and the separately trained policy that consumes it.

This comparison is a study design, not a result we have executed. It need not reproduce every component of a large paper to be useful, but it must identify what is held fixed, what changes and which narrower mechanism it can test. Resource differences such as pretraining, extra cameras, human labels, simulator access or repeated model calls should appear as columns rather than disappearing into “implementation details.”

## Weekly rhythm

1. **Before the meeting:** spend about three hours on papers 1–2 and about two hours on the targeted sections of papers 3–5. Record a disagreement or uncertainty for every reading.
2. **Prepare the synthesis:** allow about one hour to complete the five-row comparison matrix and two full evidence cards. The cards cover the close readings; the matrix covers all five.
3. **Two-hour seminar:** use 20 minutes to establish the shared robot question, 35 minutes for the close-reading contrast, 35 minutes for the other three comparisons, 20 minutes for counterexamples and 10 minutes to freeze a proposed test.
4. **After discussion:** revise one causal claim and state which evidence changed your view. Keep the earlier interpretation so the revision is inspectable.

These are planning estimates, not a speed-reading requirement. Workloads vary with background and paper length. You can divide presentation roles across a study group, but each learner remains responsible for all five comparison rows.

## Your task

Submit one five-row comparison matrix, two close-reading evidence cards and a short synthesis addressing **“What decision can a learned score reliably support: ranking, completion, progress or control?”**. Include one figure or objective reconstructed in your own words, one mechanism-specific control and one result that would reject your preferred explanation. Avoid comparing numerical scores across incompatible tasks or evaluators.

Each evidence card records claim, mechanism, supervision/target exposure, baseline, evaluation split, supporting paper location, artifact status and a limitation. Mark whether a statement comes from the abstract, detailed methods or an inspected artifact. For a reproduction proposal, specify the exact paper/model/data revision, needed runtime, expected resources and the criterion for calling it partial rather than complete.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=precision). Use it only as an optional 15–30 minute counterexample for the week’s reasoning question. Freeze a hand-written program, compare the three declared starts, and export its code and trace. Identify the paper components that are absent from the exercise.

This browser is a deterministic kinematic teaching model. It does not execute the reviewed methods, learn policy weights, perform image/tactile perception or reproduce native robot dynamics. Its trace may illustrate a measurement mistake; it cannot validate a paper’s robot-learning claim. Keep it separate from the reading evidence and any actual native reproduction.

## Check your understanding

1. A reward model gives higher scores to later frames of a failed attempt. Design a counterexample that distinguishes elapsed time from physical task progress.
2. Which two readings make the closest mechanism comparison, and which information or resource difference still prevents a fair ranking?
3. What would falsify the week’s preferred explanation, and what can the optional browser exercise actually establish?

### Compare your reasoning

1. Hold task state fixed while varying frame order/time, and compare genuine progress with later but regressed states. Use independent state labels rather than the same judge as ground truth.
2. There is no universal winning pair. Defend your choice using the ledger and exact method/evaluation locations; equal words such as “transfer,” “recovery” or “zero-shot” do not establish equivalent conditions.
3. Name a mechanism-specific intervention and an independent observed outcome. The browser establishes only its declared kinematic/code behavior; a reviewed method needs its own artifacts, runtime and evaluation.

## What to submit

Five paper-comparison rows, two detailed evidence cards, one synthesis and one falsifiable study protocol. Include all five primary URLs/revisions, supporting locations and unresolved questions. An optional browser export or a separately executed reproduction is a distinct artifact, not a replacement for reading the papers.
