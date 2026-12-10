# 15. Evaluate Autonomous Improvement Procedures

Freeze a procedure selected on earlier experience, test later acquisition and account for selection overhead.

**Course:** Embodied AI Advanced. **Week:** 15 of 16. **Level:** Advanced. **Format:** Derivation, numerical checks, CPU lab and research discussion.

## What you will learn

- Define policy improvement separately from procedure improvement.
- Construct earlier/later task splits and fixed-procedure controls.
- Interpret a bounded learning-rate selection experiment without an RSI claim.

## The idea

![A retained learning-rate choice is tested later with its selection overhead included; it is not recursive robot improvement.](../../assets/advanced/diagrams/15-mechanism.png)

*Mechanism diagram: A retained learning-rate choice is tested later with its selection overhead included; it is not recursive robot improvement.*

### Improving a checkpoint is not the whole question

A robot trains a better policy on a familiar task. That is policy improvement. A stronger learning-to-improve hypothesis asks whether retained experience changes the process that produces future policies, so that later acquisition improves under a declared resource budget. The distinction matters because selecting the best checkpoint from more attempts can look like autonomous progress without making later learning more effective.

Represent the improvement procedure by psi. Earlier experience can update psi; then freeze it before evaluating later acquisition. A task-distribution objective is

$$
\psi^*=\arg\max_\psi\mathbb E_{\tau\sim P_{\mathrm{later}}}\left[R_\tau(\mathcal A_\psi(D_\tau;B))\right].
$$

This notation defines a research question, not an implemented solution. The actual procedure could retain an initialization, curriculum, optimizer choice, world-model prior, diagnostic rule or program. Its retained artifact and update path must be identifiable. If an experiment only changes policy weights on the same task, its evidence supports that narrower claim.

### Match the right controls

Compare a frozen parent policy, a fixed learning procedure, the proposed adapted procedure and a search-over-candidates control. Match or disclose target interactions, optimizer work, offline data, earlier selection cost, human edits and retained memory. Give the fixed procedure a reasonable development budget; an intentionally poor default is not a convincing control.

The later task set must remain independent of earlier selection. Repeatedly reviewing later scores and modifying the procedure leaks evaluation information. Predeclare when the procedure freezes, what candidate is selected and how failed attempts are counted. A procedure that autonomously chooses experiments still needs a fixed external evaluator for scientific comparison.

### Inspect the bounded executable experiment

The CPU reference starts with a source-trained synthetic action regressor. On one earlier target mapping, it compares three learning rates for 30 gradient steps each, selects one by earlier-task fit and freezes that choice. It then compares the selected rate with a fixed rate on two later scalar target mappings. Each later branch starts from the same frozen source weights and receives the same number of updates.

This is an implemented one-stage procedure-selection mechanism with later evaluation. It is not recursive self-improvement, not a learned optimizer and not a robot autonomy result. The three-choice selection costs 90 earlier gradient steps, plus the retained source training. Those costs must not disappear when reporting later efficiency. The fixed and selected procedures may coincide or have mixed outcomes; report the observed result rather than choosing only a favorable later task.

### Derive a budget-aware comparison

Suppose selecting a procedure costs Csetup additional units, then reduces later per-task acquisition from Cfixed to Cadapted. Ignoring uncertainty and assuming identical task requirements, the simple break-even task count satisfies

$$
N(C_{\mathrm{fixed}}-C_{\mathrm{adapted}})>C_{\mathrm{setup}}.
$$

This calculation does not prove the savings recur. Later tasks may differ, success thresholds may not be reached and retained source competence may degrade. Plot acquisition curves and threshold failures, report final quality and include setup cost. If two methods achieve different success levels, comparing raw update counts alone can be misleading.

### Work it through

If selection costs 90 updates and later savings are 10 updates per task, more than nine successful comparable tasks are needed to amortize the setup under that simplified accounting. Two later tasks are insufficient for a total-cost advantage even if each individually improves. If the selected procedure merely uses a bigger batch, savings in update count can coexist with increased processed-example cost.

For a native robot study, define later tasks by meaningful goals or physical changes, not merely reset seeds. Preserve target exposure boundaries and count automated synthetic data generation, simulators and evaluator calls as resources. A retained rule should be inspectable and reusable beyond a single demonstration. Evaluate retained source skills and relevant failure/constraint outcomes alongside later acquisition.

This course supports the long-term research direction while keeping evidence precise. An honest negative result that identifies failed transfer or costly selection is more useful than renaming a small hyperparameter sweep as a general self-improving robot.

![A learning rate selected on an earlier mapping helps one later mapping and hurts another relative to the fixed-rate control.](../../assets/advanced/diagrams/15-example.png)

*Reference figure: Read its axes and scope label. The underlying executed values and source hash are retained in the repository’s figure data.*

## Count complete tasks as well as individual operations

Suppose an assembly has twenty required operations. If each succeeds independently with probability $p$, and there are no retries or recoveries, complete-assembly success is $p^{20}$. At $p=0.99$, that is about 0.817907; at $p=0.999$, it is about 0.980189. A high operation success rate can therefore coexist with a much lower rate of finished products. These are authored calculations under explicit assumptions, not observations from a factory.

Independence is an assumption to test, not a property supplied by multiplication. Miscalibrating a camera can affect many operations in the same episode; repeated attempts on one easy scene can share a different source of dependence. In those settings, use observed complete-task outcomes and an analysis that respects the grouping, rather than treating every step as an independent robot trial. Report attempts, complete successes, intervention and recovery rules, timeouts and the physical or simulated conditions. If a recovery counts as success, retain the resulting time and intervention cost.

The new [motion-transfer exercise](../../labs/motion_transfer.py) provides a related evaluation trap. Its short-arm scaled-goal condition has negligible error against a revised goal but remains about 0.361 m from the original task goal. A four-second trajectory reaches a point that the one-second trajectory misses. Those results answer different questions about goal preservation and time budgets. Keep both conditions in the report instead of selecting whichever endpoint or deadline makes an adapter appear successful.

For your improvement-procedure study, write a small outcome ledger before selection: the original task, allowed duration, candidate or reference version, preparation and adaptation budgets, requested trials, finished tasks, failures and recoveries. Use independent held-out tasks to test the selected procedure and retain unsuccessful selection attempts. Faster reference generation, fewer numerical violations and better task completion can each be useful, but they are different outcomes. A procedure that improves a geometric score has not yet demonstrated faster acquisition of a physical manipulation skill.

## Reference observation

The earlier selection chooses learning rate 0.02. It improves fitted error on one later mapping but worsens it on the other relative to the fixed rate. Keep that mixed outcome: one earlier choice does not establish a generally better improver, and its 90 selection updates still cost resources.

## Read the code

These self-contained Python examples need only the standard library. Their expected output is executed and checked during local validation. The separate complete lab uses CPU PyTorch.

### Numerical check 1

```python
setup, fixed, adapted = 90, 50, 40
for tasks in [2,9,10]:
    saving = tasks*(fixed-adapted)-setup
    print(f"later tasks={tasks}; net update saving={saving:+d}")
```

**Expected output**

```text
later tasks=2; net update saving=-70
later tasks=9; net update saving=+0
later tasks=10; net update saving=+10
```

**Trace one input.** The arithmetic assumes equal achieved quality and repeatable savings; it includes earlier selection overhead.

### Numerical check 2

```python
earlier_scores = [0.12,0.08,0.10]
rates = [0.001,0.005,0.02]
selected = rates[min(range(len(rates)),key=earlier_scores.__getitem__)]
print(f"frozen rate selected on earlier task={selected:.3f}")
print("later evaluation cannot change this selection")
```

**Expected output**

```text
frozen rate selected on earlier task=0.005
later evaluation cannot change this selection
```

**Trace one input.** The selection inputs contain no later-task scores. Using those scores to revise the choice would require a new evaluation set.

## Your task

Run the earlier-selection/later-task reference. Report all earlier scores, selected rate, 90 selection updates, later fixed/selected errors and source exposure. Repeat with independent source training seeds. Add an equal-search-budget fixed-procedure control and an acquisition-threshold analysis. State that the reference performs one bounded selection stage and does not implement a recursive autonomous robot loop.

From the repository root, after the [isolated Advanced lab setup](README.md#cpu-lab-setup):

```sh
python -B labs/graduate.py --week 15 --seed 0 --output runs/graduate/week-15-seed-0.json
```

The command refuses an existing output or checkpoint path. Choose a new name for another attempt. JSON retains conditions and numerical results; the adjacent PyTorch file retains candidate weights and available optimizer states for inspection. It is not a complete training-resume implementation. The lab uses authored synthetic states/data and disclosed reward or target supervision, rather than a native robot simulator.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=variation). Use a hand-written program to illustrate the lesson’s information, action or evaluation question. Freeze the program before comparing the three declared starts, then export code and traces. Explain which assumptions differ from the Python experiment.

The browser is a deterministic kinematic teaching analogy. It does not run PyTorch, train the neural candidates, perform image perception or reproduce native robot physics. Keep browser results in a separate evidence table.

## Check your understanding

1. What retained artifact changes in the reference, and what remains fixed on later tasks?

2. Why can selecting the best of many policies inflate an improvement claim?

3. What additional experiment is needed for a recursive improvement claim?

### Compare your reasoning

1. A selected learning rate is retained; source initialization, later update budgets and the frozen selection stay fixed during later evaluation.

2. Additional search attempts and evaluator feedback can improve the selected score without improving the underlying acquisition procedure.

3. Specify how the procedure updates itself again, retain that change, and show repeatable later acquisition gains over matched fixed/search controls with full resource and retention accounting.

## What to submit

A derivation with assumptions, the two numerical checks, the exact executed lab report/candidate, a controlled comparison and a failure analysis. Distinguish the provided baseline from your implemented extension and a proposed native study. Include training/data/evaluation budgets, independent-seed results where appropriate and a claim limited to the tested conditions. Keep unsuccessful attempts.

## Primary reading

[MAML](https://arxiv.org/abs/1703.03400) supplies a primary learning-to-learn objective. Contrast its gradient-based meta-training with this bounded rate-selection lab; neither a name nor a better checkpoint establishes robot RSI.

For the reading critique, name its original contribution, reconstruct one method term, identify supervision and target exposure, and propose a mechanism-specific ablation. Foundational method papers support the derivations; the separate Paper Reading seminar supplies the recent November–December 2026 robotics discussion.
