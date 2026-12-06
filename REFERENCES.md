# Recent Research References

## New reading connections · 6 December 2026

- [FINEST: A Benchmark for Submillimeter Robotic Insertion with Exploratory Demonstrations and Force Feedback](https://arxiv.org/abs/2612.04960v1) — connect training behavior, sensing and controlled comparisons. Read alongside Basics 3/8 and Advanced 12.
- [3D Manipulation Sketches Make Robot Data Generation Controllable](https://arxiv.org/abs/2612.01057v1) — connect a visual plan, recovered actions and student learning. Read alongside Intermediate 4/14.
- [World-as-Prompt: Rewriting Robot Observations for Robust Policy Execution](https://arxiv.org/abs/2612.03472v1) — distinguish a frozen policy from an adapted observation pipeline; relate deployment assumptions to Advanced 3/10.
- [Agent as Policy for Robotic Manipulation](https://arxiv.org/abs/2609.12541v1) — distinguish runtime programs and experience reuse from model-weight updates. The official project site includes a December update; the linked paper is its inspected primary version.

These are optional primary readings. Course calculations use authored teaching examples and do not reproduce the papers. The weekly reader keeps its existing five-paper format.


Research checked through **5 December 2026**. This reading list covers the recent papers woven into the chapter text. It is selective, not a survey of every new robotics paper. Dates refer to the arXiv versions linked below. These are preprints. Their reported experiments are not independent replications. Foundational readings remain cited in the chapters.

## December 2026

- **3 Dec · Jia et al.** [*LoopEngine: Recursive Self-Improvement of Generalist Robot Policies from Deployment Rollouts*](https://arxiv.org/abs/2612.06147v1). Read §3 for the two-stage update and §4.4 and Appendix D for the physical-robot tests. The procedure produces a succession of updated policies. The study does not test whether the update rule itself improves. [Interaction](chapters/05-learning-from-interaction.md) · [Improvement](chapters/10-can-a-robot-learn-to-improve.md)
- **3 Dec · Zhang et al.** [*SeeingTouch: Grounding Touch in Vision for Contact-Rich Manipulation*](https://arxiv.org/abs/2612.06044v1). Read §III-A for the sensor adapter and §V and Table V for the hardware comparisons. The target sensors did not require policy fine-tuning, but their readings were mapped into a shared representation. The physical-display comparison does not isolate the value of rendering that representation on the gripper. [Sensing](chapters/02-sensing-what-you-cannot-see.md) · [Transfer](chapters/09-what-survives-a-change-of-robot.md)
- **1 Dec · Ekpo et al.** [*Relate2Act: A Relationship-Conditioned Policy for Long-Horizon Manipulation*](https://arxiv.org/abs/2612.02433v1). Read §7.1 for success by task length and §§7.5–8 for execution failures. Making the active command and its objects explicit helps diagnose progress errors, which still occur during rollouts. [Language and action](chapters/07-language-vision-and-robot-actions.md)

## November 2026

- **30 Nov · Navasardyan et al.** [*RoboGrade: Measuring Robotic Execution Quality Beyond Binary Success*](https://arxiv.org/abs/2611.40931v1). Read §§3–7 for the annotation and scoring scheme, tests of automated judges, and limitations. Video-based completion judgments are more reliable in these tests than judgments of repeated retries and severe events. [Evaluation](chapters/08-measuring-robot-learning.md)
- **25 Nov · Lai et al.** [*Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents*](https://arxiv.org/abs/2611.34778v1). Read §§4.3 and 5.3 for comparisons between closed-loop code, monitor-triggered rescue, and more frequent model calls. Some trigger-based configurations use fewer model calls without losing the benefit of rescue in the reported tests. [Feedback loops](chapters/01-a-robot-is-a-loop.md)
- **21 Nov · Wu et al.** [*VTLA-RL: Learning Visuotactile Policies for Load-Adaptive Grasping*](https://arxiv.org/abs/2611.28752v1). Read §3.3 for the boundary between mixed demonstrations and simulation-only post-training, and §4.4 and Table 7 for mass-tier hardware results. The full system improves on initialization in a small set of physical tests. [Contact](chapters/03-bodies-commands-and-contact.md)
- **20 Nov · Li et al.** [*ManipScope: A Diagnostic Benchmark for Instruction Following and Generalization in Robotic Manipulation*](https://arxiv.org/abs/2611.27305v1). Read §5.3 and Table 4 for target reassignment on identical starts. A simulated task can be completed when the model’s usual object choice happens to match the request, without the robot responding reliably to a changed instruction. [Language and action](chapters/07-language-vision-and-robot-actions.md)
- **18 Nov · Chandra et al.** [*DiWALI: Diffusion Policy Learning in World Models via Latent Action Inference from Human and Robot Play*](https://arxiv.org/abs/2611.24836v1). Read §§IV and V-E and Appendix A.3 for how human video contributes and where action-labeled robot data are still used. The physical experiment reports gains after refinement inside a learned model, with no new physical interaction during that step. [World models](chapters/06-predicting-the-consequences-of-action.md)
- **5 Nov · Bahety et al.** [*OopsieRecover: Learning Transferable VLA Corrections from Semantic Interventions*](https://arxiv.org/abs/2611.08462v1). Read §§III–V for correction inference, tests on novel scenes, and limitations. Ranking candidate trajectories can reuse a correction when a suitable action is among the candidates. It cannot invent a recovery that the proposal policy never offers. [Demonstrations](chapters/04-learning-from-demonstrations.md)

## Earlier 2026 context

- **26 Oct · Yu et al.** [*RoboDoctor: Training-Free Recursive Self-Improvement for Robot Policies*](https://arxiv.org/abs/2610.35604v1). Read §§3 and 5–6 for the frozen-weight setup, simulation cases, and the authors’ distinction between illustrating a mechanism and establishing its causal effect. A matched comparison of persistent and reset experience remains an open test in the paper. [Improvement](chapters/10-can-a-robot-learn-to-improve.md)
- **19 Aug · Domae et al.** [*The Embodiment Gap in Robot Foundation Models*](https://arxiv.org/abs/2608.18433v1). Read §3 and the appendix’s report card as a way to describe what transfers and what still requires target-specific work. This is a qualitative framework, not a controlled comparison of adaptation costs. [Transfer](chapters/09-what-survives-a-change-of-robot.md)

## Additional sources for the worked chapters

- **24 Nov 2026 · Liu et al.** [*ICLWorld: Benchmarking In-Context Learning of Agents from Digital to Physical Worlds*](https://arxiv.org/html/2611.32649v1). Sections 3.4, 4.4 and 6 distinguish changed rules, interpretation questions and simulated execution. [Public code](https://github.com/ICLWorld/ICLWorld). [Chapter 7](chapters/07-language-vision-and-robot-actions.md).
- **ICML 2026 · Chen et al.** [*RoboTwin 2.0*](https://proceedings.mlr.press/v306/chen26j.html). Program generation, simulation verification and downstream learning are different measurements. [Public code](https://github.com/RoboTwin-Platform/RoboTwin). [Chapter 4](chapters/04-learning-from-demonstrations.md).
- **21 Apr 2026 · Jiang et al.** [*RoboWM-Bench*](https://arxiv.org/html/2604.19092v1). Sections 3 and 4 connect generated behavior to embodied execution and examine the intervening pipeline. [Chapter 6](chapters/06-predicting-the-consequences-of-action.md).
- **2023 · Mandlekar et al.** [*MimicGen*](https://mimicgen.github.io/). Demonstration expansion through object-relative motion adaptation. [Public code](https://github.com/NVlabs/mimicgen). [Chapter 4](chapters/04-learning-from-demonstrations.md).

The current pass searched recent robot-learning, world-model and improvement work,
then checked these primary sources alongside the already cited December studies.
It adds selective teaching examples, not a claim to have read every related paper.
The lab results are original toy experiments and do not reproduce the papers’
benchmarks or hardware evaluations.
