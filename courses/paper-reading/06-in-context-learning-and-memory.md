# 6. In-Context Robot Learning and Memory

What changes when a robot learns from context without updating its action-policy weights?

**Course:** Embodied AI Paper Reading. **Week:** 6 of 8. **Level:** Reading seminar. **Reading load:** Five papers: two close readings and three targeted comparison readings.

## What you will learn

- Explain the week’s robot problem and the information each method receives.
- Compare all five readings using a common mechanism, supervision and evaluation ledger.
- Defend one causal comparison with evidence locations, resource accounting and a falsifying result.

## Primary readings

Read in the numbered order. Papers 1–2 are close readings of methods, evaluation and ablations. Papers 3–5 are required comparison readings: study their framing and the method/evaluation sections named below. Every paper has a direct primary-source link, first-submission date and pinned revision. Dates refer to the original arXiv submission, not a claim of peer-reviewed publication. Sources checked **2026-12-06**; newer revisions may exist.

| Order | Paper | First submitted · revision | Reading mode |
| --- | --- | --- | --- |
| 1 | [ICLWorld: Benchmarking In-Context Learning of Agents from Digital to Physical Worlds](https://arxiv.org/abs/2611.32649v1) | 2026-11-24 · v1 | Close reading |
| 2 | [World In-Context Learning for Agentic Robot Manipulation](https://arxiv.org/abs/2611.12885v1) | 2026-11-09 · v1 | Close reading |
| 3 | [MXI-MemICL: Towards In-Context Robot Manipulation through Self-Retrieved Interaction Memory](https://arxiv.org/abs/2611.32564v1) | 2026-11-24 · v1 | Comparison reading |
| 4 | [Zero-WAM: In-Context World-Action Modeling from Human Videos for Open-Ended Task Generalization](https://arxiv.org/abs/2608.26103v1) | 2026-08-26 · v1 | Comparison reading |
| 5 | [In-context Robot Learning Made Simple: A Democratized Recipe for Manipulation Tasks](https://arxiv.org/abs/2609.38173v1) | 2026-09-29 · v1 | Comparison reading |

## The idea

This week compares a benchmark of rule following with simulator rehearsal, retrieved experience, human-video prompts and an explicit ICL task definition. Track context construction and prior training. No parameter update during one evaluation does not mean no learning, no target exposure or no expensive preparation.

The purpose of the group is a comparison under one question, rather than five disconnected summaries. Begin with the robot information/action loop, then locate each paper’s changed component. Keep the authors’ reports separate from your own observations and from a proposed reproduction. A promising abstract establishes what to inspect; it does not fill in missing protocol details.

## Reading guide

### 1. ICLWorld

**Why it is here.** Rule recognition and acting under changed rules are different outcomes.

**Read for evidence.** Compare no-context controls, rule variants and transfer levels. Inspect robot tasks rather than importing digital-agent scores.

**Bring to discussion.** Can correct answers about the rule coexist with failed physical execution?

### 2. RoboScript / WICL

**Why it is here.** Simulator rehearsal can retain experience in context instead of policy weights.

**Read for evidence.** Trace demonstration, rehearsal feedback and frozen task memory. Audit what deployment inputs remain available outside simulation.

**Bring to discussion.** Does no gradient update mean no task-specific learning cost or target exposure?

### 3. MXI-MemICL

**Why it is here.** Retrieved interaction memory introduces learned retrieval and conditioning components.

**Read for evidence.** Locate the causal encoder, intention query and memory gate. Distinguish training of those components from inference-time memory use.

**Bring to discussion.** Which parameters or artifacts are fixed when the paper calls an evaluation in-context?

### 4. Zero-WAM

**Why it is here.** Human-video prompts specify task behavior to a world-action model.

**Read for evidence.** Inspect paired human/robot data generation and the future-chunk objective. Compare prompt-following with task recognition.

**Bring to discussion.** What happens when a visually similar prompt requests a different action order or object role?

### 5. SimpleICL

**Why it is here.** A precise definition of the demonstration-following target helps compare ICL methods.

**Read for evidence.** Read the prompt-ambiguity definition and discrimination tests. Identify which action, semantic, composition or affordance change is evaluated.

**Bring to discussion.** Are the five papers testing the same meaning of in-context learning?

## Work it through

Use this common comparison ledger for all five papers: **prompt semantics; demonstration source; training exposure; context construction; retrieval training; simulator rehearsal; frozen artifact; deployment information**. Add an exact section, figure, table or appendix location for every factual entry. Use “not reported” when the reviewed revision does not supply an answer. Do not infer artifact availability from a sentence promising a future release.

Work through this case before seminar: **An agent answers every rule question correctly but fails the robot task. Explain why a comprehension score and task execution are separate outcomes.** First write a predicted diagnosis without looking at the answer guide. Then choose two readings whose mechanisms suggest different explanations. State an intervention that would distinguish them and the observation needed to decide between those explanations.

**Proposed controlled comparison.** Change the rule or prompt while holding the physical scene fixed, include a no-context control and test independently generated task instances. Count rehearsal and memory-construction interactions before evaluating a frozen memory.

This comparison is a study design, not a result we have executed. It need not reproduce every component of a large paper to be useful, but it must identify what is held fixed, what changes and which narrower mechanism it can test. Resource differences such as pretraining, extra cameras, human labels, simulator access or repeated model calls should appear as columns rather than disappearing into “implementation details.”

## Weekly rhythm

1. **Before the meeting:** spend about three hours on papers 1–2 and about two hours on the targeted sections of papers 3–5. Record a disagreement or uncertainty for every reading.
2. **Prepare the synthesis:** allow about one hour to complete the five-row comparison matrix and two full evidence cards. The cards cover the close readings; the matrix covers all five.
3. **Two-hour seminar:** use 20 minutes to establish the shared robot question, 35 minutes for the close-reading contrast, 35 minutes for the other three comparisons, 20 minutes for counterexamples and 10 minutes to freeze a proposed test.
4. **After discussion:** revise one causal claim and state which evidence changed your view. Keep the earlier interpretation so the revision is inspectable.

These are planning estimates, not a speed-reading requirement. Workloads vary with background and paper length. You can divide presentation roles across a study group, but each learner remains responsible for all five comparison rows.

## Your task

Submit one five-row comparison matrix, two close-reading evidence cards and a short synthesis addressing **“What changes when a robot learns from context without updating its action-policy weights?”**. Include one figure or objective reconstructed in your own words, one mechanism-specific control and one result that would reject your preferred explanation. Avoid comparing numerical scores across incompatible tasks or evaluators.

Each evidence card records claim, mechanism, supervision/target exposure, baseline, evaluation split, supporting paper location, artifact status and a limitation. Mark whether a statement comes from the abstract, detailed methods or an inspected artifact. For a reproduction proposal, specify the exact paper/model/data revision, needed runtime, expected resources and the criterion for calling it partial rather than complete.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=variation). Use it only as an optional 15–30 minute counterexample for the week’s reasoning question. Freeze a hand-written program, compare the three declared starts, and export its code and trace. Identify the paper components that are absent from the exercise.

This browser is a deterministic kinematic teaching model. It does not execute the reviewed methods, learn policy weights, perform image/tactile perception or reproduce native robot dynamics. Its trace may illustrate a measurement mistake; it cannot validate a paper’s robot-learning claim. Keep it separate from the reading evidence and any actual native reproduction.

## Check your understanding

1. An agent answers every rule question correctly but fails the robot task. Explain why a comprehension score and task execution are separate outcomes.
2. Which two readings make the closest mechanism comparison, and which information or resource difference still prevents a fair ranking?
3. What would falsify the week’s preferred explanation, and what can the optional browser exercise actually establish?

### Compare your reasoning

1. Knowing the rule does not establish perception, planning, precise control or recovery. Retain both measurements and use intervention-specific diagnostics to locate the gap.
2. There is no universal winning pair. Defend your choice using the ledger and exact method/evaluation locations; equal words such as “transfer,” “recovery” or “zero-shot” do not establish equivalent conditions.
3. Name a mechanism-specific intervention and an independent observed outcome. The browser establishes only its declared kinematic/code behavior; a reviewed method needs its own artifacts, runtime and evaluation.

## What to submit

Five paper-comparison rows, two detailed evidence cards, one synthesis and one falsifiable study protocol. Include all five primary URLs/revisions, supporting locations and unresolved questions. An optional browser export or a separately executed reproduction is a distinct artifact, not a replacement for reading the papers.
