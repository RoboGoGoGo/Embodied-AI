# Embodied AI Book Outline

**Reader.** A programmer or curious newcomer who wants to understand how robot behavior is built and how claims about learning are tested. The first examples need only arithmetic. Later examples can grow into small Python simulations without requiring a robot or a GPU.

**Throughline.** Build a robot that can use feedback, then give it ways to learn, and finally test whether its experience helps when something changes. A wheeled rover makes sensing and dynamics easy to isolate. A tabletop sorter adds contact, demonstrations, and instructions. Neither task is meant as a benchmark for general intelligence. Both let us ask controlled questions about mechanisms we could reuse elsewhere.

**Chapter pattern.** Start with a failure the reader can picture. Introduce one useful abstraction. Work through a small example, then change one condition and ask what the result establishes. Readings connect those examples to published work. The first two chapters share a runnable Python lab. Chapters 4, 5, 6, 8, 9 and 10 also include standard-library labs, with worked results, assumptions and counterexamples. Chapters 3 and 7 currently use paper exercises. Research discussions distinguish published findings from the book’s own toy experiments.

## Part I. Sensing and acting

### 1. A Robot Is a Loop

- Start with identical motor commands producing different motion on two floors.
- Name state, observation, action, and policy. Compare a fixed sequence with closed-loop feedback.
- Bias the range sensor and distinguish what the controller thinks from what the evaluator measures.
- Separate reacting to feedback, updating a model from experience, and reusing that update later.

**Reader exercise.** Predict stopping positions under a common command limit and explain the apparent success of the biased controller.

### 2. Sensing What You Cannot See

- Tell bias, noise, delay, and missing data apart by their effects on the rover.
- Show why timestamps and recent commands can make an old observation useful.
- Predict between readings and correct when a new reading arrives. Track uncertainty when neither source is reliable.
- Introduce calibration and sensor fusion before later treatments of filtering and active perception.

**Reader exercise.** Reconstruct the current gap from a delayed measurement. Compare a sensor correction with a change in control gain.

### 3. Bodies, Commands, and Contact

- Separate a task goal, a controller target, and an actuator command. Specify units, coordinate frame, update rate, and limits.
- Use a toy contact model to show why the same position target can create very different forces.
- Diagnose failure by logging requested motion, executed motion, and contact events.
- Connect the lesson to real arms, reachable poses, compliant behavior, and local limits.

**Reader exercise.** Compare two surfaces under the same push target and calculate where a force limit first matters.

## Part II. Learning what to do

### 4. Learning from Demonstrations

- Turn a demonstration episode into observation–action pairs and build a behavior-cloning baseline.
- Show why successful traces can omit the very corrections a learned policy needs.
- Compare adding more nominal demonstrations with adding targeted recovery examples. Introduce expert labeling of learner-visited states.
- Split by episode or scene before checking closed-loop task success.

**Reader exercise.** Give a toy sorter a nudge at execution time and compare nominal-only training data with a matched recovery-data condition.

### 5. Learning from Interaction

- Define an episode, a reward, and return. Distinguish the learning signal from the task outcome.
- Use competing sorter trajectories to show how a proxy can reward failure.
- Introduce exploration, delayed credit, and sparse feedback before choosing an algorithm.
- Keep a fixed interaction budget and compare with simple hand-written and random baselines.

**Reader exercise.** Score the same trajectories under proximity and task-completion rewards. Predict which behavior each objective favors.

### 6. Predicting the Consequences of Action

- Learn a one-step motion model from observations and known commands.
- Use that model to evaluate candidate actions. Execute the first action and replan from a fresh reading.
- Compare one-step prediction with multi-step error and closed-loop success.
- Reject unsupported predictions or collect new evidence when the dynamics change.

**Reader exercise.** Fit the rover’s command-to-motion coefficient, plan a short move, and test the plan where the fit no longer holds.

### 7. Language, Vision, and Robot Actions

- Separate selecting a goal from executing the motion that achieves it.
- Compare a modular instruction-to-skill system with a vision-language-action policy.
- Explain action chunks, timing, and why action representation and robot interfaces still matter with pretrained models.
- Evaluate instruction grounding independently of grasping and placement, then test them together.

**Reader exercise.** Label a small factorial test of instruction familiarity and object familiarity, then diagnose failures by stage.

## Part III. Evidence, transfer, and improvement

### 8. Measuring Robot Learning

- Turn a claim into a protocol with independent success criteria and clear resource limits.
- Separate tuning conditions, evaluation resets, and held-out conditions. Count interactions and human help.
- Report run-to-run variation, task-level results, and representative failures rather than only a pooled rate.
- Compare against a frozen baseline and use ablations to test whether the proposed mechanism mattered.

**Reader exercise.** Audit a convincing-looking summary and rewrite it as a claim the evidence actually supports.

### 9. What Survives a Change of Robot?

- Classify changes in goals, scenes, dynamics, sensors, and bodies. Separate structural impossibility from a learnable mismatch.
- Reuse intent or task-space skills through an explicit observation and action interface.
- Measure zero-shot performance, cost of adaptation, and retention of earlier capabilities separately.
- Look for negative transfer, including cases where starting from prior experience is worse than learning from scratch.

**Reader exercise.** Design sensor-only, body-only, and combined holdouts. Decide what an adapter may know before the test and what counts as adaptation data.

### 10. Can a Robot Learn to Improve?

- Distinguish updating a task policy from changing how the next policy is learned.
- Design a bounded loop that diagnoses failures, chooses experience, evaluates changes, and can roll back.
- Compare a frozen policy, a fixed learning procedure, and a revisable procedure under matched resources.
- Test whether a retained change helps on a later failure the system did not use to design that change.

**Reader exercise.** Write a preregistered comparison for an experience-selection rule that can be revised. State what result would count against the claim.
