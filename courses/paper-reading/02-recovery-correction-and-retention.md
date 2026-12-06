# 2. Recovery, Correction and Retention

What evidence separates recovery learning from a retry or a better recovery trigger?

**Course:** Embodied AI Paper Reading. **Week:** 2 of 8. **Level:** Reading seminar. **Reading load:** Five papers: two close readings and three targeted comparison readings.

## What you will learn

- Explain the week’s robot problem and the information each method receives.
- Compare all five readings using a common mechanism, supervision and evaluation ledger.
- Defend one causal comparison with evidence locations, resource accounting and a falsifying result.

## Primary readings

Read in the numbered order. Papers 1–2 are close readings of methods, evaluation and ablations. Papers 3–5 are required comparison readings: study their framing and the method/evaluation sections named below. Every paper has a direct primary-source link, first-submission date and pinned revision. Dates refer to the original arXiv submission, not a claim of peer-reviewed publication. Sources checked **2026-12-06**; newer revisions may exist.

| Order | Paper | First submitted · revision | Reading mode |
| --- | --- | --- | --- |
| 1 | [OopsieRecover: Learning Transferable VLA Corrections from Semantic Interventions](https://arxiv.org/abs/2611.08462v1) | 2026-11-05 · v1 | Close reading |
| 2 | [RePO-VLA: Recovery-Driven Policy Optimization for Vision-Language-Action Models](https://arxiv.org/abs/2605.09410v1) | 2026-05-10 · v1 | Close reading |
| 3 | [Imagining Recovery: Inference-Time Counterfactual Realignment for Vision-Language-Action Models](https://arxiv.org/abs/2608.14822v1) | 2026-08-14 · v1 | Comparison reading |
| 4 | [RECALL: Recovery Experience Collection for Active Lifelong Learning in Vision-Language-Action Models](https://arxiv.org/abs/2606.23617v1) | 2026-06-22 · v1 | Comparison reading |
| 5 | [Back to the Familiar Future: Failure Recovery for VLA Policies via Pre-Imagined Milestone Selection](https://arxiv.org/abs/2606.09258v1) | 2026-06-08 · v1 | Comparison reading |

## The idea

Recovery methods differ in what they retain: semantic costs, policy updates, imagined realignments, actively collected demonstrations or milestone banks. Compare the failure detector and intervention timing before attributing improved outcomes to the corrective mechanism.

The purpose of the group is a comparison under one question, rather than five disconnected summaries. Begin with the robot information/action loop, then locate each paper’s changed component. Keep the authors’ reports separate from your own observations and from a proposed reproduction. A promising abstract establishes what to inspect; it does not fill in missing protocol details.

## Reading guide

### 1. OopsieRecover

**Why it is here.** Semantic corrections offer one way to reuse a small amount of recovery supervision.

**Read for evidence.** Trace corrective examples into the retained costs or representations. Distinguish corrective data, semantic inference and policy changes.

**Bring to discussion.** What new failure would falsify the claimed transfer of a correction?

### 2. RePO-VLA

**Why it is here.** Success, failure and corrective trajectories play different roles in post-training.

**Read for evidence.** Inspect recovery-aware slicing, progress supervision and policy refinement. Write down which trajectory prefixes and suffixes enter each objective.

**Bring to discussion.** Could a gain be explained by more corrective data rather than the proposed training mechanism?

### 3. CoRe

**Why it is here.** Inference-time realignment contrasts with changing the policy weights.

**Read for evidence.** Track the trigger, imagined continuation and physical realignment action. Count model calls and the observations used to decide recovery.

**Bring to discussion.** What remains autonomous if the trigger or viable state is supplied externally?

### 4. RECALL

**Why it is here.** Targeted recovery collection introduces an explicit retention problem.

**Read for evidence.** Inspect uncertainty-guided demonstration selection and the source-task checks after adaptation. Compare replay and regularization budgets.

**Bring to discussion.** Can better target recovery coexist with worse overall robot capability?

### 5. B2FF

**Why it is here.** A precomputed milestone bank makes recovery selection and timing inspectable.

**Read for evidence.** Locate milestone construction and the recoverability selector. Check the evaluation protocol for injected failure timing.

**Bring to discussion.** Would the same comparison hold with an independently learned failure detector?

## Work it through

Use this common comparison ledger for all five papers: **failure distribution; trigger source; correction supervision; policy change; retained artifact; recovery timing; human effort; old-task retention**. Add an exact section, figure, table or appendix location for every factual entry. Use “not reported” when the reviewed revision does not supply an answer. Do not infer artifact availability from a sentence promising a future release.

Work through this case before seminar: **A method succeeds after an injected miss, but it receives the exact injection time. Propose an additional experiment before claiming autonomous online failure detection.** First write a predicted diagnosis without looking at the answer guide. Then choose two readings whose mechanisms suggest different explanations. State an intervention that would distinguish them and the observation needed to decide between those explanations.

**Proposed controlled comparison.** Inject the same declared deviations and compare identical trigger timing before studying end-to-end detection. Match correction data and recovery action budgets, then evaluate both recovered tasks and previously learned tasks.

This comparison is a study design, not a result we have executed. It need not reproduce every component of a large paper to be useful, but it must identify what is held fixed, what changes and which narrower mechanism it can test. Resource differences such as pretraining, extra cameras, human labels, simulator access or repeated model calls should appear as columns rather than disappearing into “implementation details.”

## Weekly rhythm

1. **Before the meeting:** spend about three hours on papers 1–2 and about two hours on the targeted sections of papers 3–5. Record a disagreement or uncertainty for every reading.
2. **Prepare the synthesis:** allow about one hour to complete the five-row comparison matrix and two full evidence cards. The cards cover the close readings; the matrix covers all five.
3. **Two-hour seminar:** use 20 minutes to establish the shared robot question, 35 minutes for the close-reading contrast, 35 minutes for the other three comparisons, 20 minutes for counterexamples and 10 minutes to freeze a proposed test.
4. **After discussion:** revise one causal claim and state which evidence changed your view. Keep the earlier interpretation so the revision is inspectable.

These are planning estimates, not a speed-reading requirement. Workloads vary with background and paper length. You can divide presentation roles across a study group, but each learner remains responsible for all five comparison rows.

## Your task

Submit one five-row comparison matrix, two close-reading evidence cards and a short synthesis addressing **“What evidence separates recovery learning from a retry or a better recovery trigger?”**. Include one figure or objective reconstructed in your own words, one mechanism-specific control and one result that would reject your preferred explanation. Avoid comparing numerical scores across incompatible tasks or evaluators.

Each evidence card records claim, mechanism, supervision/target exposure, baseline, evaluation split, supporting paper location, artifact status and a limitation. Mark whether a statement comes from the abstract, detailed methods or an inspected artifact. For a reproduction proposal, specify the exact paper/model/data revision, needed runtime, expected resources and the criterion for calling it partial rather than complete.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=grasp). Use it only as an optional 15–30 minute counterexample for the week’s reasoning question. Freeze a hand-written program, compare the three declared starts, and export its code and trace. Identify the paper components that are absent from the exercise.

This browser is a deterministic kinematic teaching model. It does not execute the reviewed methods, learn policy weights, perform image/tactile perception or reproduce native robot dynamics. Its trace may illustrate a measurement mistake; it cannot validate a paper’s robot-learning claim. Keep it separate from the reading evidence and any actual native reproduction.

## Check your understanding

1. A method succeeds after an injected miss, but it receives the exact injection time. Propose an additional experiment before claiming autonomous online failure detection.
2. Which two readings make the closest mechanism comparison, and which information or resource difference still prevents a fair ranking?
3. What would falsify the week’s preferred explanation, and what can the optional browser exercise actually establish?

### Compare your reasoning

1. Use an independent detector or naturally occurring failures, retain missed/false alarms and compare under the same action and observation budget. Recovery conditioned on an oracle trigger is a narrower result.
2. There is no universal winning pair. Defend your choice using the ledger and exact method/evaluation locations; equal words such as “transfer,” “recovery” or “zero-shot” do not establish equivalent conditions.
3. Name a mechanism-specific intervention and an independent observed outcome. The browser establishes only its declared kinematic/code behavior; a reviewed method needs its own artifacts, runtime and evaluation.

## What to submit

Five paper-comparison rows, two detailed evidence cards, one synthesis and one falsifiable study protocol. Include all five primary URLs/revisions, supporting locations and unresolved questions. An optional browser export or a separately executed reproduction is a distinct artifact, not a replacement for reading the papers.
