# 4. Long-Horizon and Coordinated Control

Which mechanism keeps a robot on the correct stage over a long manipulation task?

**Course:** Embodied AI Paper Reading. **Week:** 4 of 8. **Level:** Reading seminar. **Reading load:** Five papers: two close readings and three targeted comparison readings.

## What you will learn

- Explain the week’s robot problem and the information each method receives.
- Compare all five readings using a common mechanism, supervision and evaluation ledger.
- Defend one causal comparison with evidence locations, resource accounting and a falsifying result.

## Primary readings

Read in the numbered order. Papers 1–2 are close readings of methods, evaluation and ablations. Papers 3–5 are required comparison readings: study their framing and the method/evaluation sections named below. Every paper has a direct primary-source link, first-submission date and pinned revision. Dates refer to the original arXiv submission, not a claim of peer-reviewed publication. Sources checked **2026-12-06**; newer revisions may exist.

| Order | Paper | First submitted · revision | Reading mode |
| --- | --- | --- | --- |
| 1 | [Relate2Act: A Relationship-Conditioned Policy for Long-Horizon Manipulation](https://arxiv.org/abs/2612.02433v1) | 2026-12-01 · v1 | Close reading |
| 2 | [PILOT: Guiding Long-Horizon World-Model Planning for Robot Manipulation with Visual Subgoals and Policy Priors](https://arxiv.org/abs/2610.14335v1) | 2026-10-09 · v1 | Close reading |
| 3 | [LAMP: Long-Horizon Adaptive Manipulation Planning for Multi-Robot Collaboration in Cluttered Space](https://arxiv.org/abs/2606.29358v1) | 2026-06-28 · v1 | Comparison reading |
| 4 | [Temporally Coherent Imitation Learning via Latent Action Flow Matching for Robotic Manipulation](https://arxiv.org/abs/2601.23087v1) | 2026-01-30 · v1 | Comparison reading |
| 5 | [VLCP: Vision Language Control Policy Closed-Loop Code Replanning for Robot Manipulation](https://arxiv.org/abs/2608.16978v1) | 2026-08-17 · v1 | Comparison reading |

## The idea

Relations, visual subgoals, coupled multi-robot search, latent action trajectories and code replanning operate at different temporal and representational levels. Map each method to task progress, action proposal, low-level execution and correction. Do not compare raw success percentages across unrelated task suites.

The purpose of the group is a comparison under one question, rather than five disconnected summaries. Begin with the robot information/action loop, then locate each paper’s changed component. Keep the authors’ reports separate from your own observations and from a proposed reproduction. A promising abstract establishes what to inspect; it does not fill in missing protocol details.

## Reading guide

### 1. Relate2Act

**Why it is here.** Object relations and progress tracking make stage changes explicit.

**Read for evidence.** Identify the active command, source/destination grounding and relation checker. Inspect a novel-combination comparison.

**Bring to discussion.** Can correct geometry with the wrong active relation still produce a plausible action?

### 2. PILOT

**Why it is here.** Subgoals and policy-initialized search introduce two separate planning aids.

**Read for evidence.** Separate visual-subgoal generation, policy initialization and action-conditioned optimization. Compare the corresponding ablations at equal sampling budgets.

**Bring to discussion.** Which gain persists when optimization is given the same initial action proposals?

### 3. LAMP

**Why it is here.** Multi-robot planning exposes coupled contact and collision assumptions.

**Read for evidence.** Inspect the coupled object/robot search and the deferred-evaluation variant. Identify where a learned manipulation model replaces physical computation.

**Bring to discussion.** Which claim depends on the learned surrogate being accurate in cluttered contact configurations?

### 4. CoLA-Flow

**Why it is here.** Latent action trajectories separate temporal coordination from raw action generation.

**Read for evidence.** Compare continuous latent flow with the discrete/no-latent variants. Inspect execution smoothness and inference time independently.

**Bring to discussion.** Could lower action jitter make progress slower or hide delayed corrections?

### 5. VLCP

**Why it is here.** Closed-loop code replanning offers a different interface to a foundation model.

**Read for evidence.** Trace generated code, measured feedback and replanning boundaries. Count external calls and time spent between corrections.

**Bring to discussion.** Is the task solved by the model, an engineered control interface or their combination?

## Work it through

Use this common comparison ledger for all five papers: **task-stage state; object grounding; subgoal source; action horizon; replanning period; search budget; collision/contact assumptions; latency**. Add an exact section, figure, table or appendix location for every factual entry. Use “not reported” when the reviewed revision does not supply an answer. Do not infer artifact availability from a sentence promising a future release.

Work through this case before seminar: **A robot reaches the right object pose but is executing a relation from the previous task stage. Identify a measurement that distinguishes control error from progress-tracking error.** First write a predicted diagnosis without looking at the answer guide. Then choose two readings whose mechanisms suggest different explanations. State an intervention that would distinguish them and the observation needed to decide between those explanations.

**Proposed controlled comparison.** Separate stage selection from low-level execution using an oracle-stage diagnostic, then remove the oracle for the main comparison. Match planner samples and observation access when evaluating policy initialization or replanning.

This comparison is a study design, not a result we have executed. It need not reproduce every component of a large paper to be useful, but it must identify what is held fixed, what changes and which narrower mechanism it can test. Resource differences such as pretraining, extra cameras, human labels, simulator access or repeated model calls should appear as columns rather than disappearing into “implementation details.”

## Weekly rhythm

1. **Before the meeting:** spend about three hours on papers 1–2 and about two hours on the targeted sections of papers 3–5. Record a disagreement or uncertainty for every reading.
2. **Prepare the synthesis:** allow about one hour to complete the five-row comparison matrix and two full evidence cards. The cards cover the close readings; the matrix covers all five.
3. **Two-hour seminar:** use 20 minutes to establish the shared robot question, 35 minutes for the close-reading contrast, 35 minutes for the other three comparisons, 20 minutes for counterexamples and 10 minutes to freeze a proposed test.
4. **After discussion:** revise one causal claim and state which evidence changed your view. Keep the earlier interpretation so the revision is inspectable.

These are planning estimates, not a speed-reading requirement. Workloads vary with background and paper length. You can divide presentation roles across a study group, but each learner remains responsible for all five comparison rows.

## Your task

Submit one five-row comparison matrix, two close-reading evidence cards and a short synthesis addressing **“Which mechanism keeps a robot on the correct stage over a long manipulation task?”**. Include one figure or objective reconstructed in your own words, one mechanism-specific control and one result that would reject your preferred explanation. Avoid comparing numerical scores across incompatible tasks or evaluators.

Each evidence card records claim, mechanism, supervision/target exposure, baseline, evaluation split, supporting paper location, artifact status and a limitation. Mark whether a statement comes from the abstract, detailed methods or an inspected artifact. For a reproduction proposal, specify the exact paper/model/data revision, needed runtime, expected resources and the criterion for calling it partial rather than complete.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=sorting). Use it only as an optional 15–30 minute counterexample for the week’s reasoning question. Freeze a hand-written program, compare the three declared starts, and export its code and trace. Identify the paper components that are absent from the exercise.

This browser is a deterministic kinematic teaching model. It does not execute the reviewed methods, learn policy weights, perform image/tactile perception or reproduce native robot dynamics. Its trace may illustrate a measurement mistake; it cannot validate a paper’s robot-learning claim. Keep it separate from the reading evidence and any actual native reproduction.

## Check your understanding

1. A robot reaches the right object pose but is executing a relation from the previous task stage. Identify a measurement that distinguishes control error from progress-tracking error.
2. Which two readings make the closest mechanism comparison, and which information or resource difference still prevents a fair ranking?
3. What would falsify the week’s preferred explanation, and what can the optional browser exercise actually establish?

### Compare your reasoning

1. Record active command, grounded objects and relation/postcondition evidence at the stage boundary, alongside actual motion. Correct pose alone does not identify the selected task stage.
2. There is no universal winning pair. Defend your choice using the ledger and exact method/evaluation locations; equal words such as “transfer,” “recovery” or “zero-shot” do not establish equivalent conditions.
3. Name a mechanism-specific intervention and an independent observed outcome. The browser establishes only its declared kinematic/code behavior; a reviewed method needs its own artifacts, runtime and evaluation.

## What to submit

Five paper-comparison rows, two detailed evidence cards, one synthesis and one falsifiable study protocol. Include all five primary URLs/revisions, supporting locations and unresolved questions. An optional browser export or a separately executed reproduction is a distinct artifact, not a replacement for reading the papers.
