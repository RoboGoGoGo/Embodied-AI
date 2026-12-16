# Embodied AI Intermediate

A 16-week robot-first semester: sensing, bodies and skills lead into geometry, control, neural learning, reinforcement learning, world models and reproducible experiments.

**How Robots Sense, Move and Learn** · 16-week semester · First teaching edition.

## Prerequisites

Complete Basics; algebra and basic Python. Vectors, probability and derivatives are introduced through robot problems. No calculus course, robot hardware or GPU is assumed. Optional extensions develop the derivations further; the main path combines algebra, numerical examples and explained Python.

## How the semester works

Plan for about three guided hours and three to five independent hours each week. Use one concept session, one worked-example session and one lab. Keep reference files unchanged during experiments: use a separate driver or copy under `runs/semester/`, and record its source identity. The first four weeks establish a task, body, observation interface and programmed skill baseline. From week five, introduce mathematical tools as answers to those concrete robot problems.

A recurring manipulation task connects sensing, grasping, carrying and supported release. A small reaching task isolates feedback and learning updates. Do not assume that success in one teaching model establishes capability in another body or environment.

Each week includes learning goals, two explanatory diagrams, equations with defined symbols, a numerical example, two annotated Python snippets with checked outputs and input traces, a complete CPU reference exercise, a separate browser analogy and questions with answer guides. Later learning curves are generated from executed seeded runs and identify the model and budget.

## Semester schedule

| Week | Robot problem | Focus |
| --- | --- | --- |
| 1 | [Give a Robot a Task](01-give-a-robot-a-task.md) | Turn a manipulation request into observable goals, action contracts and an auditable episode. |
| 2 | [Choose a Body and Its Capabilities](02-choose-a-body.md) | Relate joints, reach, tools, action units and coordinated bodies to the task a robot can execute. |
| 3 | [Help a Robot See Its Workspace](03-see-the-workspace.md) | Connect camera measurements, depth, calibration and timestamps to usable robot observations. |
| 4 | [Program Reach, Grasp, Move and Release](04-program-robot-skills.md) | Build a traceable programmed baseline with skill preconditions, postconditions and recovery. |
| 5 | [Describe Where the Robot and Objects Are](05-describe-robot-motion.md) | Use vectors, rotations and kinematics to connect sensor coordinates to robot motion. |
| 6 | [Let a Robot Reason About Uncertain Measurements](06-reason-about-uncertain-readings.md) | Use probability, conditional information and simple fusion to interpret incomplete robot observations. |
| 7 | [Make a Robot Follow a Motion](07-follow-a-motion.md) | Connect tracking error, timestep, bounded commands and simple dynamics to closed-loop robot motion. |
| 8 | [Teach a Robot Through Demonstrations](08-learn-from-demonstrations.md) | Fit an action predictor from recorded robot experience and test its coverage in execution. |
| 9 | [Learn Useful Features from Robot Experience](09-learn-useful-features.md) | Understand neural prediction, backpropagation and representation objectives through a small executable model. |
| 10 | [Teach a Robot Using Rewards](10-teach-using-rewards.md) | Define a robot reinforcement-learning problem through states, observations, policies, returns and value. |
| 11 | [Improve Actions Through Trial and Error](11-improve-actions-through-experience.md) | Implement temporal-difference updates, exploration and finite-horizon tabular Q-learning. |
| 12 | [Learn Smooth, Continuous Robot Actions](12-learn-continuous-actions.md) | Derive a small stochastic-policy update and distinguish sampled actions, mean actions and executable control. |
| 13 | [Predict What Will Happen Before Acting](13-predict-before-acting.md) | Fit a response model, validate its predictions and separate replanning from model learning. |
| 14 | [Practice Across Different Situations](14-practice-across-situations.md) | Generate traceable task variations and distinguish coverage, curricula, adaptation and simulation evidence. |
| 15 | [Find Out Whether the Robot Actually Learned](15-evaluate-robot-learning.md) | Use independent evidence, uncertainty, matched comparisons and clear denominators to evaluate robot learning. |
| 16 | [Present a Reproducible Robot-Learning Project](16-present-a-learning-project.md) | Assemble a complete comparison connecting robot interfaces, learning mechanisms and retained evidence. |

## The mathematical progression

Coordinate vectors answer where a robot should move. Probability answers what a sensor observation supports. Derivatives explain tracking and parameter updates. Bellman relationships connect actions to delayed outcomes. Statistics explains what repeated evidence can establish. Every equation should be read together with its variables, units, assumptions and code example.

Keep a notation sheet: s is model state; o is available observation; a is a declared action; r is reward after an action; pi is a policy; gamma discounts later rewards; theta collects trainable parameters. A time index in an episode differs from an optimizer-update index. The lessons introduce each symbol locally rather than requiring this list to be memorized first.

## CPU exercises and separate browser practice

The reference [semester exercises](../../labs/semester.py) use Python’s standard library. Select `--week 1` through `--week 16`. The `--seed` argument controls the single-run policy-gradient trace and exported Q candidate; multi-seed studies deliberately use seeds 0–7, and configuration groups use their listed seeds. Use `--output` to preserve a JSON record containing the source hash, seed and result. Weeks 8–9 fit small predictors, week 11 updates Q tables and week 12 trains a Gaussian policy using sampled rewards. These are actual updates in explicitly small teaching models, not native manipulation or image-perception results.

The [separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/) includes waypoint exercises and timed feedback control with moving objects. Each week links a relevant comparison. Its editor does not execute the Python reference learner or establish full robot physics. Existing feedback, recovery, planning and workcell labs remain available, and saved browser drafts are preserved.

## Sensor-fusion extension

The standard-library [paired sensing exercise](../../labs/sensor_fusion.py) connects the two semesters: Intermediate derives the effect of shared error on averaging; Advanced derives covariance-aware weights and tests statistical consistency. It compares independence assumptions, correlated Gaussian noise, fixed bias and a supplied correction on identical synthetic trials. No robot, camera, PyTorch environment or model download is required. Outputs preserve assumptions, source identity and all scalar errors, and existing result paths are refused.

## Assessment

A suggested weighting is 40% weekly calculations, code and reasoning; 20% the week-8 baseline project; 30% the final comparison bundle; and 10% the final explanation and peer reproduction. Teachers can adapt the weighting. There is no accredited certificate or automated mastery claim.

The week-8 project must establish an episode contract, programmed baseline, small fitted predictor, split and failure analysis. The final project must isolate one learning or planning mechanism under declared resources, retain exact candidates and all outcomes, and explain what remains untested. Negative results can receive full credit when the protocol and reasoning are sound.

## Completion task

Submit a reproducible bundle containing task and robot interfaces, hypothesis, code/source revision, data split, seeds, budgets, exact candidates, raw outcomes, figures and a limitation statement. The week-16 exercise provides an inspectable example with equal transition budgets and frozen evaluation. Its tiny-chain success is not a demonstration of general robot intelligence.

## Progression to Advanced

Intermediate establishes explicit interfaces and small implementations of imitation, temporal-difference learning, policy gradients and model fitting/planning. The 16-week Advanced course develops neural actor–critic algorithms (PPO/SAC), offline IQL, deeper estimation and control, action generation, latent models and cross-task adaptation. It includes isolated CPU PyTorch reference labs, derivations and research comparisons; native robot and pretrained-model extensions have separate evidence requirements.
