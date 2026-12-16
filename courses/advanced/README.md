# Embodied AI Advanced

A 16-week advanced semester on robot decision-making under uncertainty, estimation, control, neural RL, action generation, world models, transfer and reproducible research.

**Learning and Controlling Robots Under Uncertainty.** **Level:** Advanced. **Duration:** 16 weeks. **Workload:** about 3 guided hours and 6–9 independent hours per week. First teaching edition, open for revision; no accredited certificate.

## Prerequisites and bridge work

Complete Intermediate; linear algebra, multivariable calculus, probability and Python. Basic PyTorch is useful; bridge exercises and an isolated CPU setup are provided.

Before week 1, solve a small linear system and compute a matrix Jacobian; derive a Gaussian posterior by completing the square; differentiate a two-layer network; and train a tiny PyTorch regressor with a detached validation path. Review the Intermediate geometry, uncertainty, neural learning and policy-gradient weeks if any step is unfamiliar. The course starts with robot decisions and introduces mathematical tools at the problem that needs them.

## Semester schedule

| Week | Robot question | Main work |
| --- | --- | --- |
| 1 | [Make Decisions with Incomplete Robot Observations](01-decide-with-incomplete-observations.md) | Derive a belief update and identify which observations are available when a robot acts. |
| 2 | [Estimate Robot State from Imperfect Sensors](02-estimate-state-from-sensors.md) | Derive Gaussian filtering, linearize a nonlinear sensor and test consistency under calibration error. |
| 3 | [Control Motion Under Physical Constraints](03-control-under-physical-constraints.md) | Derive finite-horizon LQR, formulate constrained MPC and diagnose actuator saturation. |
| 4 | [Learn Representations That Support Robot Decisions](04-learn-decision-representations.md) | Train recurrent state on a hidden-cue task and separate prediction, representation and control evidence. |
| 5 | [Stabilize Neural Robot Learning](05-stabilize-neural-learning.md) | Derive actor–critic estimators, implement GAE and diagnose neural optimization before scaling. |
| 6 | [Improve a Robot Policy with PPO](06-improve-policy-with-ppo.md) | Train a bounded neural policy with PPO-Clip, a value critic and on-policy rollout diagnostics. |
| 7 | [Learn Continuous Robot Control with SAC](07-learn-control-with-sac.md) | Train an entropy-regularized actor with replay, twin critics and slowly updated target networks. |
| 8 | [Learn from Previously Collected Robot Experience](08-learn-from-collected-experience.md) | Fit IQL value, critic and policy objectives while auditing dataset support and evaluation exposure. |
| 9 | [Generate Coordinated Action Sequences](09-generate-action-sequences.md) | Derive denoising and flow objectives, train a conditional chunk generator and budget replanning latency. |
| 10 | [Adapt Multimodal Robot Foundation Policies](10-adapt-foundation-policies.md) | Audit vision-language-action interfaces and train a low-rank action adapter with a frozen reference path. |
| 11 | [Learn Predictive Models for Robot Planning](11-learn-models-for-planning.md) | Train a latent transition with reconstruction, plan through its predictions and test changed dynamics. |
| 12 | [Choose Informative Robot Experience](12-choose-informative-experience.md) | Compute information gain for a robot probe and separate identification from unsupervised skill discovery. |
| 13 | [Transfer Skills Across Robots and Environments](13-transfer-between-robots.md) | Declare embodiment changes, adaptation budgets and target exposure before claiming transfer. |
| 14 | [Retain Skills While Learning New Ones](14-retain-skills-while-learning.md) | Measure interference and retention, then compare replay with declared memory and optimization costs. |
| 15 | [Evaluate Autonomous Improvement Procedures](15-evaluate-improvement-procedures.md) | Freeze a procedure selected on earlier experience, test later acquisition and account for selection overhead. |
| 16 | [Defend a Reproducible Robot-Learning Study](16-defend-reproducible-study.md) | Execute a multi-seed neural baseline, audit exact candidates and defend a controlled research protocol. |

## How a teaching week works

Read the robot problem, write assumptions, follow the derivation and check the numerical examples. Each week has two PNG figures, two checked standard-library Python examples, a complete CPU reference command, three proof/design questions with answer guides, a primary reading and a research extension. A suggested three-hour session is 50 minutes of robot problem/derivation, 50 minutes of worked checks and 60 minutes of lab discussion. Independent work covers the implemented lab and critique.

The executable core includes a recurrent hidden-cue learner, PPO with GAE and a neural critic, fixed-temperature SAC with twin critics/replay/targets, IQL, a conditional-flow chunk generator, a low-rank action adapter, a learned latent transition/planner and source/target retention comparisons. Estimation/control labs provide exact small numerical baselines. Some full comparisons and extensions are assessed work rather than supplied results: full EKF/MPC, matched BC/CQL controls, multimodal chunk benchmarks, real VLA adaptation and native cross-body studies are explicitly named in their weeks.

## CPU lab setup

Use a separate Python 3.12 environment from the course repository root. The direct numerical snippets require only the standard library; the full neural reference requires the CPU dependencies below. No robot, account, GPU, native simulator or pretrained model download is required for the core. Installation needs package-network access and enough space for the CPU wheel and environment.

```sh
python3.12 -m venv .venv-graduate
. .venv-graduate/bin/activate
python -m pip install -r labs/requirements-graduate.txt
python -B labs/graduate.py --week 6 --seed 0 --output runs/graduate/ppo-seed-0.json
python -B -m unittest discover -s labs -q
python -B tools/check_graduate_snippets.py
```

The qualified reference uses Linux x86-64, Python 3.12, PyTorch 2.9.1 CPU and NumPy 2.3.5. The requirements select the CPU wheel; another platform may need its corresponding PyTorch package. Dependencies live in this optional environment, not in the website or existing robot runtimes. The lab fixes one CPU thread and deterministic PyTorch algorithms, but numerical identity across different library versions or hardware is not guaranteed.

Every run writes a new JSON and adjacent `.pt` inspection checkpoint. Existing paths are refused. Source and candidate tensor hashes identify the reference and weights; the JSON additionally hashes its checkpoint file. The checkpoint retains model/available optimizer states, not complete replay, RNG, environment and loop state. It is not a resumable training system.

For a PPO actor inspection from an artifact you generated yourself, run this from the repository root using the same environment:

```sh
python -c 'import sys,torch; sys.path.insert(0,"labs"); import graduate as g; c=torch.load("runs/graduate/ppo-seed-0.pt",map_location="cpu",weights_only=True); a=g.Actor(); a.load_state_dict(c["models"]["actor"]); print(g.evaluate(a))'
```

The original standard-library labs and browser workbench remain independent. The browser experiments include velocity tracking, constrained routing and grip-force control and do not execute the Python learners. Separate browser, CPU synthetic, native-simulator and physical-robot evidence in every report.

## Evidence and resource boundaries

PPO/SAC optimize dense reward on a fully observed one-dimensional finite-horizon integrator. IQL uses a fixed authored reach dataset. The flow lab generates simple synthetic chunks; the adapter has authored features and no vision/language/pretrained model. The latent model uses scalar dynamics with a four-dimensional representation and a one-step grid planner. Transfer/replay use context-conditioned regression and disclose that equal gradient steps can consume unequal examples. The procedure-selection lab performs one bounded earlier learning-rate choice followed by later tests; it does not implement recursive robot improvement.

A robot or large-model extension needs its own dataset/model/license revisions, controller/sensor contracts, resource requirements and independently executed evaluation. A design document is not a reproduced result. Keep the provided initial-policy controls distinct from additional matched baselines you implement.

## Sensor-fusion extension

The standard-library [paired sensing exercise](../../labs/sensor_fusion.py) connects the two semesters: Intermediate derives the effect of shared error on averaging; Advanced derives covariance-aware weights and tests statistical consistency. It compares independence assumptions, correlated Gaussian noise, fixed bias and a supplied correction on identical synthetic trials. No robot, camera, PyTorch environment or model download is required. Outputs preserve assumptions, source identity and all scalar errors, and existing result paths are refused.

## Assessment and milestones

- Derivation and numerical-check portfolio: 20%. State assumptions and verify gradients/Jacobians where applicable.
- Implemented lab comparisons: 35%. Preserve exact candidates, budgets and failures; add the requested controls.
- Primary-reading critiques: 15%. Connect the objective, supervision and evidence to the robot question.
- Research capstone and defense: 30%. Submit a reproducible mechanism study, ablation and later-condition protocol.

At week 4, defend an information/estimation model. At week 8, submit a neural learning comparison. At week 12, audit generative or predictive model execution. At week 16, reproduce one exact candidate and defend the capstone. A negative result with correct controls can receive full credit; unsupported claims cannot.

## Figures and reproduction

The 32 lossless PNG figures are generated with `tools/render_graduate_diagrams.py`. Exact executed reference data and source/candidate hashes are retained in `assets/advanced/diagrams/lab-results.json`; `figures.json` records image hashes. To regenerate data, run `python tools/run_graduate_reference.py` in the CPU environment. Rendering additionally needs the optional `tools/requirements-figures.txt`. Learning plots show their actual seed count; a single-seed curve has no implied uncertainty band. Old six-lesson URLs redirect to the corresponding semester topics on the website.
