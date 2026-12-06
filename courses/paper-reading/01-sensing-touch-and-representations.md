# 1. Sensing, Touch and Transferable Representations

What information must cross a sensor interface for contact-aware behavior to transfer?

**Course:** Embodied AI Paper Reading. **Week:** 1 of 8. **Level:** Reading seminar. **Reading load:** Five papers: two close readings and three targeted comparison readings.

## What you will learn

- Explain the week’s robot problem and the information each method receives.
- Compare all five readings using a common mechanism, supervision and evaluation ledger.
- Defend one causal comparison with evidence locations, resource accounting and a falsifying result.

## Primary readings

Read in the numbered order. Papers 1–2 are close readings of methods, evaluation and ablations. Papers 3–5 are required comparison readings: study their framing and the method/evaluation sections named below. Every paper has a direct primary-source link, first-submission date and pinned revision. Dates refer to the original arXiv submission, not a claim of peer-reviewed publication. Sources checked **2026-12-06**; newer revisions may exist.

| Order | Paper | First submitted · revision | Reading mode |
| --- | --- | --- | --- |
| 1 | [SeeingTouch: Grounding Touch in Vision for Contact-Rich Manipulation](https://arxiv.org/abs/2612.06044v1) | 2026-12-03 · v1 | Close reading |
| 2 | [Learning Heterogeneous Tactile Representation for General Dexterous Manipulation](https://arxiv.org/abs/2611.12806v1) | 2026-11-09 · v1 | Close reading |
| 3 | [Tacinf: A Unified Tactile Infrastructure for Robot Manipulation](https://arxiv.org/abs/2611.29240v1) | 2026-11-22 · v1 | Comparison reading |
| 4 | [Ego2Contact: Predicting Touch from Egocentric Human Video for Contact-Rich Robot Manipulation](https://arxiv.org/abs/2610.22932v1) | 2026-10-16 · v1 | Comparison reading |
| 5 | [T-Rex: Tactile-Reactive Dexterous Manipulation](https://arxiv.org/abs/2606.17055v1) | 2026-06-15 · v1 | Comparison reading |

## The idea

Compare physical tactile displays, shared tactile encoders, integrated force-aware stacks, predicted touch and temporal tactile control. These papers change different parts of the perception–action chain. A shared success label does not make their sensor inputs, calibration effort or controller timing equivalent.

The purpose of the group is a comparison under one question, rather than five disconnected summaries. Begin with the robot information/action loop, then locate each paper’s changed component. Keep the authors’ reports separate from your own observations and from a proposed reproduction. A promising abstract establishes what to inspect; it does not fill in missing protocol details.

## Reading guide

### 1. SeeingTouch

**Why it is here.** A tactile-to-visual interface makes contact available to a vision policy. Compare the sensor adapter and the policy separately.

**Read for evidence.** Trace the tactile display path and the training-only predictive objective. Mark which components change for a new sensor.

**Bring to discussion.** Would a frozen-policy result survive if display calibration or camera placement had to be redone?

### 2. LingBot-Touch

**Why it is here.** A shared tactile representation supplies a contrasting route to sensor heterogeneity.

**Read for evidence.** Locate how heterogeneous sensor measurements enter the representation, then inspect a policy integration and a sensor-transfer comparison.

**Bring to discussion.** Which invariance is learned, and which alignment is supplied by engineering or sensor metadata?

### 3. Tacinf

**Why it is here.** A full tactile stack joins collection, simulation, force-conditioned policies and deployment.

**Read for evidence.** Draw the data paths between collection, synthetic data, policy training and evaluation. Separate force compliance from task completion.

**Bring to discussion.** Does agreement in average simulator/robot ranking establish accurate force control on each task?

### 4. Ego2Contact

**Why it is here.** Predicted touch from human video changes where tactile supervision comes from.

**Read for evidence.** Track measured glove signals, predicted contact and robot-policy inputs. Identify where the human-to-robot mapping is learned or calibrated.

**Bring to discussion.** What control isolates useful tactile prediction from merely adding another visual feature?

### 5. T-Rex

**Why it is here.** Reactive tactile control raises a timing question that a static encoder comparison can miss.

**Read for evidence.** Inspect the temporal representation, action update rate and tactile ablation. Compare latency and contact response with visual task success.

**Bring to discussion.** Does the reported benefit come from information content, reaction speed or both?

## Work it through

Use this common comparison ledger for all five papers: **sensor stream; measured versus predicted contact; representation; training supervision; changed adapter; policy update; latency; target-sensor exposure**. Add an exact section, figure, table or appendix location for every factual entry. Use “not reported” when the reviewed revision does not supply an answer. Do not infer artifact availability from a sentence promising a future release.

Work through this case before seminar: **A policy uses a frozen encoder after a camera shift, but the gripper display was recalibrated by hand. State which parts transferred and where target engineering entered.** First write a predicted diagnosis without looking at the answer guide. Then choose two readings whose mechanisms suggest different explanations. State an intervention that would distinguish them and the observation needed to decide between those explanations.

**Proposed controlled comparison.** Hold the task, camera views and control rate fixed while removing one contact-information path. Compare against both an information-matched model and an explicitly privileged measurement baseline. Test missing, relocated and replaced sensors separately.

This comparison is a study design, not a result we have executed. It need not reproduce every component of a large paper to be useful, but it must identify what is held fixed, what changes and which narrower mechanism it can test. Resource differences such as pretraining, extra cameras, human labels, simulator access or repeated model calls should appear as columns rather than disappearing into “implementation details.”

## Weekly rhythm

1. **Before the meeting:** spend about three hours on papers 1–2 and about two hours on the targeted sections of papers 3–5. Record a disagreement or uncertainty for every reading.
2. **Prepare the synthesis:** allow about one hour to complete the five-row comparison matrix and two full evidence cards. The cards cover the close readings; the matrix covers all five.
3. **Two-hour seminar:** use 20 minutes to establish the shared robot question, 35 minutes for the close-reading contrast, 35 minutes for the other three comparisons, 20 minutes for counterexamples and 10 minutes to freeze a proposed test.
4. **After discussion:** revise one causal claim and state which evidence changed your view. Keep the earlier interpretation so the revision is inspectable.

These are planning estimates, not a speed-reading requirement. Workloads vary with background and paper length. You can divide presentation roles across a study group, but each learner remains responsible for all five comparison rows.

## Your task

Submit one five-row comparison matrix, two close-reading evidence cards and a short synthesis addressing **“What information must cross a sensor interface for contact-aware behavior to transfer?”**. Include one figure or objective reconstructed in your own words, one mechanism-specific control and one result that would reject your preferred explanation. Avoid comparing numerical scores across incompatible tasks or evaluators.

Each evidence card records claim, mechanism, supervision/target exposure, baseline, evaluation split, supporting paper location, artifact status and a limitation. Mark whether a statement comes from the abstract, detailed methods or an inspected artifact. For a reproduction proposal, specify the exact paper/model/data revision, needed runtime, expected resources and the criterion for calling it partial rather than complete.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=precision). Use it only as an optional 15–30 minute counterexample for the week’s reasoning question. Freeze a hand-written program, compare the three declared starts, and export its code and trace. Identify the paper components that are absent from the exercise.

This browser is a deterministic kinematic teaching model. It does not execute the reviewed methods, learn policy weights, perform image/tactile perception or reproduce native robot dynamics. Its trace may illustrate a measurement mistake; it cannot validate a paper’s robot-learning claim. Keep it separate from the reading evidence and any actual native reproduction.

## Check your understanding

1. A policy uses a frozen encoder after a camera shift, but the gripper display was recalibrated by hand. State which parts transferred and where target engineering entered.
2. Which two readings make the closest mechanism comparison, and which information or resource difference still prevents a fair ranking?
3. What would falsify the week’s preferred explanation, and what can the optional browser exercise actually establish?

### Compare your reasoning

1. Frozen weights establish only that those weights did not change. Recalibration, adapters, timing and demonstration exposure still belong in the target-resource ledger.
2. There is no universal winning pair. Defend your choice using the ledger and exact method/evaluation locations; equal words such as “transfer,” “recovery” or “zero-shot” do not establish equivalent conditions.
3. Name a mechanism-specific intervention and an independent observed outcome. The browser establishes only its declared kinematic/code behavior; a reviewed method needs its own artifacts, runtime and evaluation.

## What to submit

Five paper-comparison rows, two detailed evidence cards, one synthesis and one falsifiable study protocol. Include all five primary URLs/revisions, supporting locations and unresolved questions. An optional browser export or a separately executed reproduction is a distinct artifact, not a replacement for reading the papers.
