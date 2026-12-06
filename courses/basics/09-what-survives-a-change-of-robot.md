# 9. What Survives a Change of Robot?

Separate interface compatibility, adaptation and retained skill.

**Course:** Embodied AI Basics. **Format:** Illustrated reading. **Study time:** about 25–40 minutes, including the questions.

## What you will learn

- Separate changes in appearance, geometry, sensing, dynamics, task and robot body.
- Distinguish interface adaptation, context conditioning and parameter learning.
- Interpret target exposure, transfer cost and source-skill retention.

## The idea

Adaptation helps on a new robot but makes an earlier task worse. What must be measured before calling the capability reusable?

A robot that solves a task in one setup may rely on regularities that change elsewhere. A moved camera changes the observation geometry; a new gripper changes contact; a moving base changes the relationship between the room and the arm. Transfer asks which knowledge remains useful and what must change to make it useful in the target setting.

![A fixed arm and a mobile manipulator illustrate a shared manipulation goal with different movement and sensing requirements.](../../assets/basics/09-transfer-and-bodies.webp)

*A fixed arm and a mobile manipulator illustrate a shared manipulation goal with different movement and sensing requirements. AI-generated illustration.*

### First name the change

“New environment” can mean several different things. A different background, a shifted object, a new instruction and a new robot body do not pose the same problem. A system can handle one axis while failing another.

| Change | What may stop matching | Example question |
| --- | --- | --- |
| Appearance | Visual features or object identification | Is the red object recognized under new lighting? |
| Camera pose or mounting | Viewpoint and coordinate relationships | Can an estimated object pose be transformed correctly? |
| Dynamics | Action response, load or contact behavior | Does the same command still produce useful movement? |
| Task or instruction | Goal selection and required composition | Are familiar skills reused for the changed request? |
| Body or end effector | Reach, action meaning and grasp geometry | Can useful knowledge be grounded in the new interface? |
| Missing sensor | Information available to the policy | Is the remaining evidence sufficient for this task? |

A camera relocation is not necessarily a new physical task. A new gripper can require a different grasp even if the camera view looks almost identical. Diagnose the changed relationship before selecting a remedy.

### What can be shared across bodies?

A placement goal can be expressed in object-relative terms: cup supported on shelf. Visual object knowledge or a task-stage representation may also remain useful. Joint commands, gripper-force assumptions and reachability are more tightly tied to the body and controller.

A fixed arm reaches relative to its base. A mobile manipulator may first drive, localize and choose a base pose, then express the object location in an arm-compatible frame. Copying a joint vector from one to the other does not preserve a meaningful action merely because both systems accept numbers.

Dual-arm coordination adds further relationships. Two bodies might share a “carry box” goal while differing in hand spacing, joint limits or how forces are distributed. Reusing the goal representation is useful, but it does not establish compatible coordinated control.

### Adapters and learning are different interventions

An **interface adapter** can change units, transform coordinates or map a declared action representation to a controller. **Calibration** can estimate a geometric or sensor relationship. **Fine-tuning** changes learned parameters using additional experience or labels. **Context conditioning** changes a model’s output through supplied information without necessarily updating its weights.

Each can help, but they use different information and leave different retained artifacts. A fixed camera transform supplied by an engineer should not be credited as a policy discovering the new geometry. A trained adapter is learned, even if the main policy weights remain frozen; describe the full system.

### Frozen transfer and adaptation cost

A frozen source policy tested on a target setting provides one reference. An adapted candidate provides another. Report target data, interactions, labels, human engineering and compute. A target improvement obtained with substantial new demonstrations answers a different question from immediate deployment with no target examples.

“Zero-shot” needs a scope. A method may use no target-task demonstrations while using a large pretrained model, related source tasks and new calibration. That does not make it an untrained system or establish that every target-relevant fact was absent from pretraining.

The opposite mistake is to dismiss all prior knowledge as cheating. The useful question is what exposure and assistance the comparison permits and whether both candidates receive comparable resources.

### Retention is part of reusable capability

After adaptation, test the source setting again. **Retention** asks which earlier capabilities remain. A method that fits the new floor by changing one global response parameter may become inaccurate on the old floor unless it can recognize which parameter applies.

**Negative transfer** describes cases where transferred knowledge or adaptation harms performance relative to the relevant comparison. It is different from merely finding the target difficult. Specify the baseline used to make that judgment.

A conditional policy or a collection of reusable skills can sometimes preserve multiple behaviors. Memory can also retain experience, models or interface knowledge. Storing a file is not enough: the system must retrieve and use the right retained information on a later problem.

### Evaluate the axes separately

Start with a source/target matrix and record what was allowed to change. If appearance, camera geometry, dynamics and body all change at once, a result may show useful end-to-end adaptation but provide limited diagnosis of its cause.

Testing one axis at a time can identify failure mechanisms; combined changes then test whether the remedies compose. A correction that works alone can interfere with another correction. Both controlled studies and integrated tests have a role.

## Work it through

![Frozen source and adapted candidates score four versus two successes on source trials and one versus four on target trials, each out of five.](../../assets/basics/diagrams/09-transfer-retention.png)

*Solid bars are the frozen source policy; hatched bars are the adapted candidate. Read both groups: target success rises by 60 percentage points while source success falls by 40. These small authored counts are descriptive examples, not established performance estimates.*

A source rover model uses 20 cm per full command. A target floor responds at 14 cm. Updating the gain can improve target predictions, but using 14 everywhere makes the source prediction wrong. Recognizing the condition or preserving separate applicable models is different from overwriting one number.

For a separate authored evaluation, compare five source and five target attempts:

| Candidate | Source successes | Target successes |
| --- | --- | --- |
| Frozen source policy | 4/5 | 1/5 |
| Adapted candidate | 2/5 | 4/5 |

The target improved while source performance fell in this small example. Reporting only 4/5 target success conceals the retention tradeoff. It also leaves uncertainty because the sample is small. Record the adaptation budget before comparing it with another method.

Now relocate a camera while leaving the block on the table. Its image coordinates change even though its table position does not. A calibrated transform can address this geometric relationship. It does not repair a weaker gripper’s inability to hold the same load; those are different axes.

## Read the code

These short Python examples are explained on the page. Their inputs and outputs are provided, so you can follow them without running anything.

### Retain condition-specific models

This dictionary is supplied prior knowledge, not a model learned by this snippet. It shows how retaining two responses differs from overwriting one global value.

```python
response_models = {"source": 20.0, "target": 14.0}

def predict_travel(condition, command):
    if condition not in response_models:
        raise ValueError("Unknown condition; do not invent its response")
    return response_models[condition] * command

print(predict_travel("source", 1.0))
print(predict_travel("target", 1.0))
```

**Expected output**

```text
20.0
14.0
```

**Trace one input.** The source key selects gain 20 and the target key selects 14. Multiplying either by a full command of 1.0 returns that supplied travel estimate. The function raises an error instead of silently inventing a model for an unknown key.

The remaining problem is identifying which condition applies and obtaining valid estimates. A lookup table does not establish perception, autonomous adaptation or cross-body control.

### Report improvement and forgetting together

Use the authored five-attempt source/target example. Changes below are percentage points, not relative percentages.

```python
before = {"source": (4, 5), "target": (1, 5)}
after = {"source": (2, 5), "target": (4, 5)}
for condition in ["source", "target"]:
    old = before[condition][0] / before[condition][1]
    new = after[condition][0] / after[condition][1]
    print(f"{condition}: {(new - old) * 100:+.0f} percentage points")
```

**Expected output**

```text
source: -40 percentage points
target: +60 percentage points
```

**Trace one input.** For source, the rate changes from 4/5 = 0.8 to 2/5 = 0.4, giving (0.4 − 0.8) × 100 = −40 percentage points. Target changes from 0.2 to 0.8, giving +60. Tuple position `[0]` is successes and `[1]` is attempts.

The target gain does not cancel the need to report source loss. These tiny samples also leave uncertainty; the calculation is a descriptive summary, not a significance test.

## Think it through

1. For a camera relocation, weaker gripper and changed instruction, identify the affected relationship and one type of intervention worth investigating.
2. A frozen policy uses a newly trained sensor adapter. Explain which parameters were frozen and which information was learned.
3. A new body accepts the original action file. List three properties needed before treating that as evidence of executable skill transfer.
4. Design a source/target evaluation that could reveal forgetting after adaptation.

### Compare your reasoning

1. Camera relocation changes viewpoint and frame geometry: inspect extrinsic calibration. A weaker gripper changes contact/load capability: inspect grasp choice and load-dependent control. A changed instruction changes the requested goal: inspect grounding and skill selection.

2. The policy weights stayed fixed, but adapter parameters changed using some target information. The combined system adapted. Disclose the adapter’s data and update budget rather than calling the whole system unchanged.

3. Check action units and scaling, coordinate/controller semantics and whether the body can physically execute the motion within its limits. Then test relevant task outcomes: accepting a file only checks part of the interface.

4. Freeze source and target evaluation conditions, measure both before adaptation, declare the target exposure budget, then recheck both with the adapted candidate. Keep the frozen source candidate as a control and report source losses alongside target gains.

## Check your understanding

1. **Does “same goal” imply “same motor command”?** No. The goal can be shared while the body-specific realization differs.
2. **Does compatible file loading establish transfer?** No. It establishes an interface property. Relevant execution and comparison evidence are still needed.
3. **Does no target-task demonstration imply no prior task information?** No. Related pretraining, calibration, task definitions and other assistance can remain. State the target exposure boundary.
4. **Why test the source again?** Target-only improvement can hide loss of an earlier capability. Reuse requires knowing what remains available and when it applies.

## Explain it in your own words

Describe one transfer claim through the changed axis, shared knowledge, action interface, allowed target information, retained artifact, adaptation cost and source-retention evidence.

## Optional deeper reading

The [SeeingTouch reading guide](../paper-reading/01-sensing-touch-and-representations.md) provides a recent example for examining sensor adaptation separately from policy fine-tuning. Its claims apply to its reported pipeline and evaluations, not every change of robot body.

[Original extended notes](../../chapters/09-what-survives-a-change-of-robot.md) provide additional discussion. The explanation, calculations and questions above stand on their own; software exercises remain separate lab activities.
