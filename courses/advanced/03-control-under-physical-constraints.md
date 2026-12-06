# 3. Control Motion Under Physical Constraints

Derive finite-horizon LQR, formulate constrained MPC and diagnose actuator saturation.

**Course:** Embodied AI Advanced. **Week:** 3 of 16. **Level:** Advanced. **Format:** Derivation, numerical checks, CPU lab and research discussion.

## What you will learn

- Linearize robot dynamics about a nominal trajectory.
- Derive a Riccati recursion by completing the square.
- Distinguish a saturated LQR baseline from constrained trajectory optimization.

## The idea

![An unconstrained Riccati solution can violate action bounds; saturation and constrained optimization have different meanings.](../../assets/advanced/diagrams/03-mechanism.png)

*Mechanism diagram: An unconstrained Riccati solution can violate action bounds; saturation and constrained optimization have different meanings.*

### Begin with a motion that cannot be executed

A policy asks an arm to move farther than one control interval permits. Clipping the command may preserve a limit but changes the planned trajectory. Near a table or joint limit, repeatedly issuing infeasible actions can accumulate error. Robot control connects a desired task outcome to feasible commands under dynamics, geometry and timing constraints. A state-space model and a controller period belong in the interface.

A nonlinear robot obeys xnext = f(x,u). Around a nominal state/action trajectory, first-order expansion gives deviations obeying approximately delta-xnext = A delta-x + B delta-u. A contains state derivatives and B contains action derivatives. Check these Jacobians numerically at smooth operating points; contact mode changes can break a single differentiable local approximation.

### Derive finite-horizon LQR

Assume linear dynamics and unconstrained real-valued actions. Penalize state error using positive-semidefinite Q, action using positive-definite R, and final error using Pterminal. Backward dynamic programming posits a quadratic value function. Substituting linear dynamics and completing the square in u yields

$$
K_t=(R+B^\top P_{t+1}B)^{-1}B^\top P_{t+1}A,\qquad u_t=-K_tx_t,
$$

$$
P_t=Q+A^\top P_{t+1}A-A^\top P_{t+1}B(R+B^\top P_{t+1}B)^{-1}B^\top P_{t+1}A.
$$

The inverse notation states the algebra; implement a solve. Positive-definite R makes the action quadratic strictly convex. This derivation gives a unique minimizing action for the unconstrained quadratic subproblem. It does not make a nonlinear contact-rich system globally linear, nor prove that a clipped action remains optimal.

For a scalar integrator with A = 1, B = 0.1, Q = 1, R = 0.05 and final P = 1, the final-stage gain is 1.666667. An error of 0.8 requests action −1.333333, outside the normalized bound. Clipping to −1 executes a different action. Record saturation and the resulting state error rather than hiding clipping inside the environment.

### Formulate constrained receding-horizon control

MPC optimizes a sequence from the current state estimate, executes its first action, observes again and replans. A linear quadratic instance is

$$
\min_{u_{0:H-1}}\;x_H^\top P_fx_H+\sum_{k=0}^{H-1}(x_k^\top Qx_k+u_k^\top Ru_k)
\quad\text{subject to}\quad x_{k+1}=Ax_k+Bu_k,\;u_k\in\mathcal U,\;x_k\in\mathcal X.
$$

Joint limits, velocity limits and collision constraints differ mathematically. Box constraints are convex; obstacle avoidance and contact mode choices are generally not. A successful optimizer termination means it solved the encoded numerical problem to its tolerance. It says nothing about omitted links or an incorrect collision geometry.

Feedback helps correct disturbances, but replanning does not automatically guarantee recursive feasibility or closed-loop stability. Such guarantees need additional assumptions, terminal sets/costs or robust formulations. Under uncertain state, a nominal collision-free path can still have substantial collision probability. A chance constraint must state its distributional assumptions and risk allocation.

### Work it through

The CPU reference performs a backward scalar Riccati recursion, then executes the resulting gains with explicit saturation. It is a useful counterexample: a mathematically correct unconstrained derivation can request an infeasible robot action. Compare that baseline with an independently implemented finite-grid constrained optimizer on a short horizon. Enumerating a small action grid is exact only on that grid, not over all continuous controls.

When moving to a native arm, specify joint order, radians versus metres, controller frequency and which low-level loop interprets actions. A policy that outputs Cartesian deltas cannot be silently connected to torque commands. Test an emergency stop and limits before evaluating task success, then report those engineering checks separately from learned competence.

![A saturated finite-horizon scalar LQR controller reduces observed state error; this is not a constrained-optimal solution.](../../assets/advanced/diagrams/03-example.png)

*Reference figure: Read its axes and scope label. The underlying executed values and source hash are retained in the repository’s figure data.*

## Observation age belongs in the control problem

A policy can receive an accurate image of a state that no longer exists. Let $\tau$ be the age of the observation when an action begins, and suppose an object's speed is bounded by $v_{\max}$ over that interval. A simple displacement bound is

$$
\|x(t+\tau)-x(t)\|\le v_{\max}\tau.
$$

This bounds object displacement under the stated assumption; it is not a collision-safety certificate. Camera capture, transfer, perception, policy inference and command dispatch all contribute to observation age.

**Authored numerical example.** With $v_{\max}=0.08\,\mathrm{m/s}$ and $\tau=0.25\,\mathrm{s}$, the state can move by 0.02 m. A plan with only a 5 mm geometric allowance cannot justify ignoring that 20 mm uncertainty. To keep this displacement term below 5 mm, the corresponding latency bound is

$$
\tau\le\frac{0.005}{0.08}=0.0625\,\mathrm{s}.
$$

Compare a paused-simulation result with a continuously advancing world before treating reasoning time as free. A slower high-level planner may need a separately tested local controller or an explicit stationary-state assumption; increasing a model's reasoning budget alone does not supply either.

[World-as-Prompt](https://arxiv.org/abs/2612.03472v1) is an optional recent case for discussing observation transformation, inference cost and preserved task geometry. It is not evidence that this course implements that method.

## Reference observation

The reference state error decreases under its executed saturated scalar feedback. That trajectory validates the declared calculation/execution path; it does not prove that clipping an LQR action solves a constrained multi-step problem. Compare costs with the exhaustive short-horizon grid control.

## Read the code

These self-contained Python examples need only the standard library. Their expected output is executed and checked during local validation. The separate complete lab uses CPU PyTorch.

### Numerical check 1

```python
a, b, q, r, p = 1.0, 0.1, 1.0, 0.05, 1.0
k = b*p*a/(r+b*b*p)
unconstrained = -k*0.8
executed = max(-1.0,min(1.0,unconstrained))
print(f"K={k:.6f}; requested={unconstrained:.6f}")
print(f"executed={executed:.6f}")
```

**Expected output**

```text
K=1.666667; requested=-1.333333
executed=-1.000000
```

**Trace one input.** The unconstrained optimum exceeds the command bound; saturation changes the applied control.

### Numerical check 2

```python
from itertools import product
x0 = 0.4
def cost(actions):
    x, total = x0, 0.0
    for u in actions:
        total += x*x+0.05*u*u
        x += 0.1*u
    return total+x*x
choices = list(product([-1.0,0.0,1.0],repeat=3))
best = min(choices,key=cost)
print(f"grid-optimal sequence={best}")
print(f"cost={cost(best):.6f}")
```

**Expected output**

```text
grid-optimal sequence=(-1.0, -1.0, 0.0)
cost=0.430000
```

**Trace one input.** Only 27 three-step sequences are considered. This verifies the grid baseline without claiming a continuous MPC solution.

## Your task

Run the saturated LQR reference. Implement the three-step finite-grid optimizer, compare its cost with every sequence, then change the action grid resolution. Derive an arm Jacobian and compare it with finite differences in a smooth configuration. For a native extension, log desired and actual control, period, saturation, joint limits and collision observations separately. No native simulator is launched by the CPU reference.

From the repository root, after the [isolated Advanced lab setup](README.md#cpu-lab-setup):

```sh
python -B labs/graduate.py --week 3 --seed 0 --output runs/graduate/week-03-seed-0.json
```

The command refuses an existing output or checkpoint path. Choose a new name for another attempt. JSON retains conditions and numerical results; the adjacent PyTorch file retains candidate weights and available optimizer states for inspection. It is not a complete training-resume implementation. The lab uses authored synthetic states/data and disclosed reward or target supervision, rather than a native robot simulator.

## Browser experiment

[Open the separate robot workbench](https://robogogogo.com/resource/learning-center/robot-workbench/?mission=clearance). Use a hand-written program to illustrate the lesson’s information, action or evaluation question. Freeze the program before comparing the three declared starts, then export code and traces. Explain which assumptions differ from the Python experiment.

The browser is a deterministic kinematic teaching analogy. It does not run PyTorch, train the neural candidates, perform image perception or reproduce native robot physics. Keep browser results in a separate evidence table.

## Check your understanding

1. Complete the square to recover the scalar Riccati gain.

2. Does clipping LQR solve the multi-step constrained problem? Construct a reason it may not.

3. What additional evidence would support a claim of collision-safe manipulation?

### Compare your reasoning

1. The action quadratic has coefficient r+b²p and linear coefficient 2bpa x; its minimizing action is −bpa x/(r+b²p).

2. No. Clipping ignores how today’s constrained state changes tomorrow’s feasible actions and costs.

3. Use declared full-body geometry and uncertainty, continuous or adequately bounded collision checks, relevant contact conditions, and independently evaluated constraint violations.

## What to submit

A derivation with assumptions, the two numerical checks, the exact executed lab report/candidate, a controlled comparison and a failure analysis. Distinguish the provided baseline from your implemented extension and a proposed native study. Include training/data/evaluation budgets, independent-seed results where appropriate and a claim limited to the tested conditions. Keep unsuccessful attempts.

## Primary reading

[Underactuated Robotics: LQR](https://underactuated.mit.edu/lqr.html) derives quadratic control through robot examples. Compare its continuous-time derivation with the discrete finite-horizon recursion here.

For the reading critique, name its original contribution, reconstruct one method term, identify supervision and target exposure, and propose a mechanism-specific ablation. Foundational method papers support the derivations; the separate Paper Reading seminar supplies the recent November–December 2026 robotics discussion.
