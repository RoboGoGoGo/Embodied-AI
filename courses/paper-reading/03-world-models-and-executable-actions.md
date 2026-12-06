# 3. World Models and Executable Actions

When does predicting a plausible future help a robot choose a useful physical action?

**Course:** Embodied AI Paper Reading. **Week:** 3 of 8. **Level:** Reading seminar. **Reading load:** Five papers: two close readings and three targeted comparison readings.

## What you will learn

- Explain the week’s robot problem and the information each method receives.
- Compare all five readings using a common mechanism, supervision and evaluation ledger.
- Defend one causal comparison with evidence locations, resource accounting and a falsifying result.

## Primary readings

Read in the numbered order. Papers 1–2 are close readings of methods, evaluation and ablations. Papers 3–5 are required comparison readings: study their framing and the method/evaluation sections named below. Every paper has a direct primary-source link, first-submission date and pinned revision. Dates refer to the original arXiv submission, not a claim of peer-reviewed publication. Sources checked **2026-12-06**; newer revisions may exist.

| Order | Paper | First submitted · revision | Reading mode |
| --- | --- | --- | --- |
| 1 | [DiWALI: Diffusion Policy Learning in World Models via Latent Action Inference from Human and Robot Play](https://arxiv.org/abs/2611.24836v1) | 2026-11-18 · v1 | Close reading |
| 2 | [Simulator-as-Proxy World Model for Robot Manipulation](https://arxiv.org/abs/2611.32786v1) | 2026-11-24 · v1 | Close reading |
| 3 | [Qwen-RobotWorld Technical Report: Unifying Embodied World Modeling through Language-Conditioned Video Generation](https://arxiv.org/abs/2606.17030v1) | 2026-06-15 · v1 | Comparison reading |
| 4 | [Entangle: Scaling Human-Video In-Context World-Action Models across Unseen Tasks and Contexts](https://arxiv.org/abs/2611.28732v1) | 2026-11-21 · v1 | Comparison reading |
| 5 | [World Action Models are Zero-shot Policies](https://arxiv.org/abs/2602.15922v1) | 2026-02-17 · v1 | Comparison reading |

## The idea

The group contrasts latent actions, explicit proxy simulation, language-conditioned futures, human-video context and joint world/action prediction. Separate visual realism from controllability and action alignment. A model that forecasts a pickup is not automatically a model whose actions can cause that pickup.

The purpose of the group is a comparison under one question, rather than five disconnected summaries. Begin with the robot information/action loop, then locate each paper’s changed component. Keep the authors’ reports separate from your own observations and from a proposed reproduction. A promising abstract establishes what to inspect; it does not fill in missing protocol details.

## Reading guide

### 1. DiWALI

**Why it is here.** Human play and latent actions connect video supervision to executable robot commands.

**Read for evidence.** Separate the inverse model, action decoder, world-model training and imagined policy updates. Mark every source of robot action labels.

**Bring to discussion.** Which part of the system remains action-supervised even when the human video is action-free?

### 2. SimPWM

**Why it is here.** Explicit proxy state makes a causal intervention on generated videos possible.

**Read for evidence.** Inspect the frozen-object intervention and compare simulated state with the rendered video. Identify what the video model can ignore.

**Bring to discussion.** Can a plausible pickup video be inconsistent with the supplied object-state trajectory?

### 3. Qwen-RobotWorld

**Why it is here.** Language-conditioned video generation exposes an action-interface question.

**Read for evidence.** Inspect the language/action encoding and separate video quality, evaluation proxies and downstream control experiments.

**Bring to discussion.** When is a language-conditioned future a controllable simulator rather than a plausible forecast?

### 4. Entangle

**Why it is here.** Aligned human-video context tests whether actions follow the supplied demonstration.

**Read for evidence.** Read the paired-data construction and contrastive context objective. Inspect tests that change context while avoiding a task-identity shortcut.

**Bring to discussion.** Would a policy that recognizes the task but ignores the demonstrated variation pass the reported test?

### 5. DreamZero

**Why it is here.** Joint video/action prediction connects a world model to closed-loop execution.

**Read for evidence.** Trace observations to video/action outputs and inspect execution frequency, target exposure and adaptation conditions.

**Bring to discussion.** What evidence distinguishes zero-shot task generalization from few-shot embodiment adaptation?

## Work it through

Use this common comparison ledger for all five papers: **conditioning action; prediction target; robot-action supervision; state interface; intervention test; planning role; execution frequency; native evaluation**. Add an exact section, figure, table or appendix location for every factual entry. Use “not reported” when the reviewed revision does not supply an answer. Do not infer artifact availability from a sentence promising a future release.

Work through this case before seminar: **A generated video shows the object lifted while the proxy object state is held fixed. Explain why image plausibility alone cannot establish action-conditioned physical consistency.** First write a predicted diagnosis without looking at the answer guide. Then choose two readings whose mechanisms suggest different explanations. State an intervention that would distinguish them and the observation needed to decide between those explanations.

**Proposed controlled comparison.** Keep the observed scene fixed and intervene on an action or explicit object proxy. Compare the predicted physical consequence with an independent environment transition, then evaluate actions selected using the model.

This comparison is a study design, not a result we have executed. It need not reproduce every component of a large paper to be useful, but it must identify what is held fixed, what changes and which narrower mechanism it can test. Resource differences such as pretraining, extra cameras, human labels, simulator access or repeated model calls should appear as columns rather than disappearing into “implementation details.”

## Weekly rhythm

1. **Before the meeting:** spend about three hours on papers 1–2 and about two hours on the targeted sections of papers 3–5. Record a disagreement or uncertainty for every reading.
2. **Prepare the synthesis:** allow about one hour to complete the five-row comparison matrix and two full evidence cards. The cards cover the close readings; the matrix covers all five.
3. **Two-hour seminar:** use 20 minutes to establish the shared robot question, 35 minutes for the close-reading contrast, 35 minutes for the other three comparisons, 20 minutes for counterexamples and 10 minutes to freeze a proposed test.
4. **After discussion:** revise one causal claim and state which evidence changed your view. Keep the earlier interpretation so the revision is inspectable.

These are planning estimates, not a speed-reading requirement. Workloads vary with background and paper length. You can divide presentation roles across a study group, but each learner remains responsible for all five comparison rows.

## Your task

Submit one five-row comparison matrix, two close-reading evidence cards and a short synthesis addressing **“When does predicting a plausible future help a robot choose a useful physical action?”**. Include one figure or objective reconstructed in your own words, one mechanism-specific control and one result that would reject your preferred explanation. Avoid comparing numerical scores across incompatible tasks or evaluators.

Each evidence card records claim, mechanism, supervision/target exposure, baseline, evaluation split, supporting paper location, artifact status and a limitation. Mark whether a statement comes from the abstract, detailed methods or an inspected artifact. For a reproduction proposal, specify the exact paper/model/data revision, needed runtime, expected resources and the criterion for calling it partial rather than complete.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=clearance). Use it only as an optional 15–30 minute counterexample for the week’s reasoning question. Freeze a hand-written program, compare the three declared starts, and export its code and trace. Identify the paper components that are absent from the exercise.

This browser is a deterministic kinematic teaching model. It does not execute the reviewed methods, learn policy weights, perform image/tactile perception or reproduce native robot dynamics. Its trace may illustrate a measurement mistake; it cannot validate a paper’s robot-learning claim. Keep it separate from the reading evidence and any actual native reproduction.

## Check your understanding

1. A generated video shows the object lifted while the proxy object state is held fixed. Explain why image plausibility alone cannot establish action-conditioned physical consistency.
2. Which two readings make the closest mechanism comparison, and which information or resource difference still prevents a fair ranking?
3. What would falsify the week’s preferred explanation, and what can the optional browser exercise actually establish?

### Compare your reasoning

1. The renderer may infer a familiar outcome from robot motion rather than honor the intervened object state. Inspect the explicit state and execute the action independently.
2. There is no universal winning pair. Defend your choice using the ledger and exact method/evaluation locations; equal words such as “transfer,” “recovery” or “zero-shot” do not establish equivalent conditions.
3. Name a mechanism-specific intervention and an independent observed outcome. The browser establishes only its declared kinematic/code behavior; a reviewed method needs its own artifacts, runtime and evaluation.

## What to submit

Five paper-comparison rows, two detailed evidence cards, one synthesis and one falsifiable study protocol. Include all five primary URLs/revisions, supporting locations and unresolved questions. An optional browser export or a separately executed reproduction is a distinct artifact, not a replacement for reading the papers.
