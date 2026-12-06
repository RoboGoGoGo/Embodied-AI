# 5. Instruction Fidelity and Robot Benchmarks

Does a successful rollout show that the robot followed the requested instruction?

**Course:** Embodied AI Paper Reading. **Week:** 5 of 8. **Level:** Reading seminar. **Reading load:** Five papers: two close readings and three targeted comparison readings.

## What you will learn

- Explain the week’s robot problem and the information each method receives.
- Compare all five readings using a common mechanism, supervision and evaluation ledger.
- Defend one causal comparison with evidence locations, resource accounting and a falsifying result.

## Primary readings

Read in the numbered order. Papers 1–2 are close readings of methods, evaluation and ablations. Papers 3–5 are required comparison readings: study their framing and the method/evaluation sections named below. Every paper has a direct primary-source link, first-submission date and pinned revision. Dates refer to the original arXiv submission, not a claim of peer-reviewed publication. Sources checked **2026-12-06**; newer revisions may exist.

| Order | Paper | First submitted · revision | Reading mode |
| --- | --- | --- | --- |
| 1 | [ManipScope: A Diagnostic Benchmark for Instruction Following and Generalization in Robotic Manipulation](https://arxiv.org/abs/2611.27305v1) | 2026-11-20 · v1 | Close reading |
| 2 | [RoboInF: A Benchmark for Instruction Fidelity in Robotic Manipulation](https://arxiv.org/abs/2611.30555v1) | 2026-11-23 · v1 | Close reading |
| 3 | [RobotWorld: Benchmarking Multimodal Agents for Robot Use Across Diverse Tasks and Embodiments](https://arxiv.org/abs/2610.10409v1) | 2026-10-07 · v1 | Comparison reading |
| 4 | [RoboARCade: Benchmarking Agentic Robot Control](https://arxiv.org/abs/2611.08209v1) | 2026-11-05 · v1 | Comparison reading |
| 5 | [Auditing Instruction-Trajectory Mismatches in Multimodal Robot Demonstrations](https://arxiv.org/abs/2608.07895v1) | 2026-08-08 · v1 | Comparison reading |

## The idea

The readings separate final goal completion, procedural compliance, interface-dependent agent control and instruction/data alignment. A strong benchmark changes one explanatory variable at a time and records enough behavior to distinguish target choice, planning, execution and false completion claims.

The purpose of the group is a comparison under one question, rather than five disconnected summaries. Begin with the robot information/action loop, then locate each paper’s changed component. Keep the authors’ reports separate from your own observations and from a proposed reproduction. A promising abstract establishes what to inspect; it does not fill in missing protocol details.

## Reading guide

### 1. ManipScope

**Why it is here.** Changed instructions can test whether a policy follows the goal or a familiar routine.

**Read for evidence.** Read the same-state target reassignment and failure diagnostics. Separate task completion, target choice and motor capability.

**Bring to discussion.** What result would rule out a simple instruction-blind object preference?

### 2. RoboInF

**Why it is here.** Instruction fidelity includes procedure and manipulation details, not just final state.

**Read for evidence.** Inspect instruction branches and the trajectory/contact checkers. Identify criteria that cannot be decided from the final image.

**Bring to discussion.** Can two successful trajectories differ in whether they followed the requested procedure?

### 3. RobotWorld

**Why it is here.** A broad robot-use testbed connects interfaces, budgets and execution traces.

**Read for evidence.** Choose its manipulation subset for this comparison. Inspect tool access, reset conditions, success checks and interaction budgets.

**Bring to discussion.** Could an agent appear stronger simply because its interface supplies more useful state or control primitives?

### 4. RoboARCade

**Why it is here.** Agentic control benchmarks make interface cost and false completion claims visible.

**Read for evidence.** Inspect embodiment coverage, interface comparisons and task traces. Separate stated completion from executable success checks.

**Bring to discussion.** What control isolates memory/reasoning from a more informative or more expensive interface?

### 5. Instruction–trajectory auditing

**Why it is here.** Mislabelled successful demonstrations can corrupt an instruction-following evaluation.

**Read for evidence.** Inspect mismatch detection, multimodal evidence and counterfactual evaluation. Separate training-data quality from policy capability.

**Bring to discussion.** Would a visually successful but wrongly labelled demonstration pass a success-only data filter?

## Work it through

Use this common comparison ledger for all five papers: **instruction intervention; fixed initial state; available tools/sensors; goal checker; trajectory checker; dataset labels; evaluation budget; failure taxonomy**. Add an exact section, figure, table or appendix location for every factual entry. Use “not reported” when the reviewed revision does not supply an answer. Do not infer artifact availability from a sentence promising a future release.

Work through this case before seminar: **Two trajectories end with the correct object in the bin; one first moved a forbidden distractor. Explain how a success-only evaluator would misclassify their instruction fidelity.** First write a predicted diagnosis without looking at the answer guide. Then choose two readings whose mechanisms suggest different explanations. State an intervention that would distinguish them and the observation needed to decide between those explanations.

**Proposed controlled comparison.** Use paired instructions on identical initial states and require different valid behaviors. Retain trajectory/contact constraints and compare an instruction-blind control. Audit the data labels before interpreting a language-conditioning failure.

This comparison is a study design, not a result we have executed. It need not reproduce every component of a large paper to be useful, but it must identify what is held fixed, what changes and which narrower mechanism it can test. Resource differences such as pretraining, extra cameras, human labels, simulator access or repeated model calls should appear as columns rather than disappearing into “implementation details.”

## Weekly rhythm

1. **Before the meeting:** spend about three hours on papers 1–2 and about two hours on the targeted sections of papers 3–5. Record a disagreement or uncertainty for every reading.
2. **Prepare the synthesis:** allow about one hour to complete the five-row comparison matrix and two full evidence cards. The cards cover the close readings; the matrix covers all five.
3. **Two-hour seminar:** use 20 minutes to establish the shared robot question, 35 minutes for the close-reading contrast, 35 minutes for the other three comparisons, 20 minutes for counterexamples and 10 minutes to freeze a proposed test.
4. **After discussion:** revise one causal claim and state which evidence changed your view. Keep the earlier interpretation so the revision is inspectable.

These are planning estimates, not a speed-reading requirement. Workloads vary with background and paper length. You can divide presentation roles across a study group, but each learner remains responsible for all five comparison rows.

## Your task

Submit one five-row comparison matrix, two close-reading evidence cards and a short synthesis addressing **“Does a successful rollout show that the robot followed the requested instruction?”**. Include one figure or objective reconstructed in your own words, one mechanism-specific control and one result that would reject your preferred explanation. Avoid comparing numerical scores across incompatible tasks or evaluators.

Each evidence card records claim, mechanism, supervision/target exposure, baseline, evaluation split, supporting paper location, artifact status and a limitation. Mark whether a statement comes from the abstract, detailed methods or an inspected artifact. For a reproduction proposal, specify the exact paper/model/data revision, needed runtime, expected resources and the criterion for calling it partial rather than complete.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=sorting). Use it only as an optional 15–30 minute counterexample for the week’s reasoning question. Freeze a hand-written program, compare the three declared starts, and export its code and trace. Identify the paper components that are absent from the exercise.

This browser is a deterministic kinematic teaching model. It does not execute the reviewed methods, learn policy weights, perform image/tactile perception or reproduce native robot dynamics. Its trace may illustrate a measurement mistake; it cannot validate a paper’s robot-learning claim. Keep it separate from the reading evidence and any actual native reproduction.

## Check your understanding

1. Two trajectories end with the correct object in the bin; one first moved a forbidden distractor. Explain how a success-only evaluator would misclassify their instruction fidelity.
2. Which two readings make the closest mechanism comparison, and which information or resource difference still prevents a fair ranking?
3. What would falsify the week’s preferred explanation, and what can the optional browser exercise actually establish?

### Compare your reasoning

1. The terminal predicate credits both, but a trajectory-level procedure or contact predicate separates them. Report completion and compliance independently.
2. There is no universal winning pair. Defend your choice using the ledger and exact method/evaluation locations; equal words such as “transfer,” “recovery” or “zero-shot” do not establish equivalent conditions.
3. Name a mechanism-specific intervention and an independent observed outcome. The browser establishes only its declared kinematic/code behavior; a reviewed method needs its own artifacts, runtime and evaluation.

## What to submit

Five paper-comparison rows, two detailed evidence cards, one synthesis and one falsifiable study protocol. Include all five primary URLs/revisions, supporting locations and unresolved questions. An optional browser export or a separately executed reproduction is a distinct artifact, not a replacement for reading the papers.
