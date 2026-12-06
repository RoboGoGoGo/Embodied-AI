# 8. Autonomous Improvement and Research Claims

What changes and transfers when a robot system improves over repeated experience?

**Course:** Embodied AI Paper Reading. **Week:** 8 of 8. **Level:** Reading seminar. **Reading load:** Five papers: two close readings and three targeted comparison readings.

## What you will learn

- Explain the week’s robot problem and the information each method receives.
- Compare all five readings using a common mechanism, supervision and evaluation ledger.
- Defend one causal comparison with evidence locations, resource accounting and a falsifying result.

## Primary readings

Read in the numbered order. Papers 1–2 are close readings of methods, evaluation and ablations. Papers 3–5 are required comparison readings: study their framing and the method/evaluation sections named below. Every paper has a direct primary-source link, first-submission date and pinned revision. Dates refer to the original arXiv submission, not a claim of peer-reviewed publication. Sources checked **2026-12-06**; newer revisions may exist.

| Order | Paper | First submitted · revision | Reading mode |
| --- | --- | --- | --- |
| 1 | [LoopEngine: Recursive Self-Improvement of Generalist Robot Policies from Deployment Rollouts](https://arxiv.org/abs/2612.06147v1) | 2026-12-03 · v1 | Close reading |
| 2 | [ReSkill: Selective Self-Improvement for Robot Manipulation](https://arxiv.org/abs/2611.10510v1) | 2026-11-07 · v1 | Close reading |
| 3 | [Why Stop at Software? Recursive Self-Improvement Reaches Robot Hardware](https://arxiv.org/abs/2611.39816v1) | 2026-11-29 · v1 | Comparison reading |
| 4 | [How Far Can a Robot Agent Recursively Improve Its Own Harness?](https://arxiv.org/abs/2611.39595v1) | 2026-11-29 · v1 | Comparison reading |
| 5 | [What Stops Recursive Self-Improvement in Robotics? Lessons from 123 Rounds of Agentic Skill Discovery](https://arxiv.org/abs/2609.31760v1) | 2026-09-23 · v1 | Comparison reading |

## The idea

The final group contrasts rollout post-training, skill-program revision, hardware redesign, harness adaptation and a prolonged failure report. Classify each retained artifact and distinguish improved task policies from evidence that the process of producing later policies improved. The negative findings are central discussion material.

The purpose of the group is a comparison under one question, rather than five disconnected summaries. Begin with the robot information/action loop, then locate each paper’s changed component. Keep the authors’ reports separate from your own observations and from a proposed reproduction. A promising abstract establishes what to inspect; it does not fill in missing protocol details.

## Reading guide

### 1. LoopEngine

**Why it is here.** Repeated rollout post-training tests how successes and failures become update signals.

**Read for evidence.** Inspect grouped outcome comparisons and previous-round feedback. Track collection, optimization and evaluator access across rounds.

**Bring to discussion.** Does improved policy performance show that the improvement procedure itself became better?

### 2. ReSkill

**Why it is here.** Selective program revision and retained skills differ from weight post-training.

**Read for evidence.** Trace task-graph failure localization, candidate revisions and adoption tests. Separate development-set gains from later-task reuse.

**Bring to discussion.** Can local test passes accumulate without improving full-task execution?

### 3. HardwareRSI

**Why it is here.** Changing a mechanism or sensor broadens the retained artifact beyond software.

**Read for evidence.** Identify the hardware-design representation, feedback loop and family-level reuse tests. Count redesign and physical evaluation cost.

**Bring to discussion.** Does repeated redesign establish a generally improved redesign procedure?

### 4. Harness improvement

**Why it is here.** A restricted editable harness supports a sharply bounded improvement claim.

**Read for evidence.** Inspect proposer rules, adoption gates, held-out task families and uncertainty across runs. Read the unresolved or negative findings.

**Bring to discussion.** Is an apparent gain due to body knowledge, request economy or procedure improvement?

### 5. 123-round failure report

**Why it is here.** An extended failure investigation challenges success-driven improvement narratives.

**Read for evidence.** Reconstruct evaluator weaknesses, early-stage evidence concentration and retained-memory failure. Track the final task outcome.

**Bring to discussion.** Which full-task check would have detected that many locally accepted changes were not adding up?

## Work it through

Use this common comparison ledger for all five papers: **editable artifact; proposer; adoption gate; evaluator access; data/search/compute cost; later-task split; source retention; failed changes**. Add an exact section, figure, table or appendix location for every factual entry. Use “not reported” when the reviewed revision does not supply an answer. Do not infer artifact availability from a sentence promising a future release.

Work through this case before seminar: **An improver adopts many locally successful patches, but the full task never succeeds. Explain which evidence should govern the claimed improvement.** First write a predicted diagnosis without looking at the answer guide. Then choose two readings whose mechanisms suggest different explanations. State an intervention that would distinguish them and the observation needed to decide between those explanations.

**Proposed controlled comparison.** Compare a frozen parent, fixed improvement procedure and equal-search-budget control. Freeze procedure selection before later tasks, account for earlier selection effort and retain harmful or unsuccessful changes in the audit.

This comparison is a study design, not a result we have executed. It need not reproduce every component of a large paper to be useful, but it must identify what is held fixed, what changes and which narrower mechanism it can test. Resource differences such as pretraining, extra cameras, human labels, simulator access or repeated model calls should appear as columns rather than disappearing into “implementation details.”

## Weekly rhythm

1. **Before the meeting:** spend about three hours on papers 1–2 and about two hours on the targeted sections of papers 3–5. Record a disagreement or uncertainty for every reading.
2. **Prepare the synthesis:** allow about one hour to complete the five-row comparison matrix and two full evidence cards. The cards cover the close readings; the matrix covers all five.
3. **Two-hour seminar:** use 20 minutes to establish the shared robot question, 35 minutes for the close-reading contrast, 35 minutes for the other three comparisons, 20 minutes for counterexamples and 10 minutes to freeze a proposed test.
4. **After discussion:** revise one causal claim and state which evidence changed your view. Keep the earlier interpretation so the revision is inspectable.

These are planning estimates, not a speed-reading requirement. Workloads vary with background and paper length. You can divide presentation roles across a study group, but each learner remains responsible for all five comparison rows.

## Your task

Submit one five-row comparison matrix, two close-reading evidence cards and a short synthesis addressing **“What changes and transfers when a robot system improves over repeated experience?”**. Include one figure or objective reconstructed in your own words, one mechanism-specific control and one result that would reject your preferred explanation. Avoid comparing numerical scores across incompatible tasks or evaluators.

Each evidence card records claim, mechanism, supervision/target exposure, baseline, evaluation split, supporting paper location, artifact status and a limitation. Mark whether a statement comes from the abstract, detailed methods or an inspected artifact. For a reproduction proposal, specify the exact paper/model/data revision, needed runtime, expected resources and the criterion for calling it partial rather than complete.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=variation). Use it only as an optional 15–30 minute counterexample for the week’s reasoning question. Freeze a hand-written program, compare the three declared starts, and export its code and trace. Identify the paper components that are absent from the exercise.

This browser is a deterministic kinematic teaching model. It does not execute the reviewed methods, learn policy weights, perform image/tactile perception or reproduce native robot dynamics. Its trace may illustrate a measurement mistake; it cannot validate a paper’s robot-learning claim. Keep it separate from the reading evidence and any actual native reproduction.

## Check your understanding

1. An improver adopts many locally successful patches, but the full task never succeeds. Explain which evidence should govern the claimed improvement.
2. Which two readings make the closest mechanism comparison, and which information or resource difference still prevents a fair ranking?
3. What would falsify the week’s preferred explanation, and what can the optional browser exercise actually establish?

### Compare your reasoning

1. Local tests identify only their own predicates. Full-task and later-task evaluation determine the broader claim; retain the failed task and investigate coverage, evaluator errors and memory quality.
2. There is no universal winning pair. Defend your choice using the ledger and exact method/evaluation locations; equal words such as “transfer,” “recovery” or “zero-shot” do not establish equivalent conditions.
3. Name a mechanism-specific intervention and an independent observed outcome. The browser establishes only its declared kinematic/code behavior; a reviewed method needs its own artifacts, runtime and evaluation.

## What to submit

Five paper-comparison rows, two detailed evidence cards, one synthesis and one falsifiable study protocol. Include all five primary URLs/revisions, supporting locations and unresolved questions. An optional browser export or a separately executed reproduction is a distinct artifact, not a replacement for reading the papers.
