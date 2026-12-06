"""CPU reference exercises for the 16-week Intermediate course (standard library).

Every environment here is a declared small teaching model. No image perception,
rigid-body simulator, hardware controller or foundation-model inference is run.
"""

from __future__ import annotations
import argparse
import hashlib
import json
import math
from pathlib import Path
import random
from statistics import mean, pstdev

ACTIONS = (-1, 1)
HORIZON = 6
GOAL = 3


def project(point, focal=400.0, principal=(320.0, 240.0)):
    x, y, z = point
    if z <= 0:
        raise ValueError("Point must be in front of the camera")
    return (focal * x / z + principal[0], focal * y / z + principal[1])


def fk(q1, q2, lengths=(0.3, 0.2)):
    l1, l2 = lengths
    return (
        l1 * math.cos(q1) + l2 * math.cos(q1 + q2),
        l1 * math.sin(q1) + l2 * math.sin(q1 + q2),
    )


def fuse(first, variance_first, second, variance_second):
    if variance_first <= 0 or variance_second <= 0:
        raise ValueError("Positive independent measurement variances required")
    variance = 1 / (1 / variance_first + 1 / variance_second)
    estimate = variance * (first / variance_first + second / variance_second)
    return estimate, variance


def control(gain=2.0, dt=0.1, steps=30):
    """Position integrator x_next = x + dt*v; not an arm dynamics model."""
    if gain < 0 or dt <= 0 or steps < 0:
        raise ValueError("Use nonnegative gain/steps and a positive timestep")
    x, target, history = 0.0, 1.0, []
    for _ in range(steps):
        velocity = max(-0.5, min(0.5, gain * (target - x)))
        x += dt * velocity
        history.append({"x_m": x, "error_m": target - x, "velocity_m_s": velocity})
    return history


def fit_linear(steps=20, rate=0.1):
    pairs = [(1.0, 0.5), (2.0, 1.0), (3.0, 1.5)]
    w, history = 0.0, []
    for update in range(steps + 1):
        loss = mean((w * x - y) ** 2 for x, y in pairs)
        history.append({"weight": w, "loss": loss})
        if update == steps:
            break
        gradient = 2 * mean(x * (w * x - y) for x, y in pairs)
        w -= rate * gradient
    return history


def neural_loss_gradient(weights, pairs):
    """One hidden tanh unit, scalar input and scalar output; analytic backprop."""
    w1, b1, w2, b2 = weights
    loss, gradients = 0.0, [0.0] * 4
    for x, y in pairs:
        hidden = math.tanh(w1 * x + b1)
        error = w2 * hidden + b2 - y
        doutput = 2 * error / len(pairs)
        dhidden = doutput * w2 * (1 - hidden * hidden)
        for i, value in enumerate([dhidden * x, dhidden, doutput * hidden, doutput]):
            gradients[i] += value
        loss += error * error / len(pairs)
    return loss, gradients


def fit_neural(steps=300):
    pairs = [(0.0, 0.0), (0.5, 0.2), (1.0, 0.4)]
    weights = [0.3, 0.0, 0.4, 0.0]
    history = []
    for update in range(steps + 1):
        loss, gradient = neural_loss_gradient(weights, pairs)
        history.append({"loss": loss, "weights": list(weights)})
        if update == steps:
            break
        weights = [w - 0.2 * g for w, g in zip(weights, gradient)]
    return history


def discounted_return(rewards, gamma=0.9):
    return sum(gamma**t * r for t, r in enumerate(rewards))


def td_target(reward, gamma, next_values, terminated):
    # An external interruption is not a terminal state of a continuing task.
    return reward if terminated else reward + gamma * max(next_values)


def step(position, action):
    if action not in ACTIONS or not 0 <= position < GOAL:
        raise ValueError("Invalid nonterminal state or action")
    new_position = max(0, min(GOAL, position + action))
    return new_position, (1.0 if new_position == GOAL else -0.1)


def greedy(q, position, remaining):
    # Stable ties choose left, intentionally making the zero-table control weak.
    return max(ACTIONS, key=lambda action: q.get((position, remaining, action), 0.0))


def evaluate_q(q, starts=(0, 1, 2)):
    records = []
    for start in starts:
        position, rewards, actions = start, [], []
        for remaining in range(HORIZON, 0, -1):
            action = greedy(q, position, remaining)
            position, reward = step(position, action)
            actions.append(action)
            rewards.append(reward)
            if position == GOAL:
                break
        records.append(
            {
                "start": start,
                "success": position == GOAL,
                "actions": actions,
                "return": discounted_return(rewards, 0.95),
            }
        )
    return records


def train_q(seed=0, budget=1200, learn=True):
    """Fixed transition budget, with time-to-go included in the tabular state."""
    rng = random.Random(seed)
    q = {}
    position, remaining = 0, HORIZON
    for _ in range(budget):
        action = (
            rng.choice(ACTIONS)
            if rng.random() < 0.25
            else greedy(q, position, remaining)
        )
        next_position, reward = step(position, action)
        terminal = next_position == GOAL or remaining == 1
        if learn:
            future = (
                []
                if terminal
                else [q.get((next_position, remaining - 1, a), 0.0) for a in ACTIONS]
            )
            target = td_target(reward, 0.95, future, terminal)
            key = (position, remaining, action)
            q[key] = q.get(key, 0.0) + 0.3 * (target - q.get(key, 0.0))
        if terminal:
            position, remaining = rng.choice((0, 1)), HORIZON
        else:
            position, remaining = next_position, remaining - 1
    return q


def q_study(seeds=8, budgets=(0, 60, 240, 1200)):
    records = []
    for budget in budgets:
        rates = [
            mean(row["success"] for row in evaluate_q(train_q(seed, budget)))
            for seed in range(seeds)
        ]
        records.append(
            {
                "transitions_per_seed": budget,
                "seed_success_rates": rates,
                "mean_success": mean(rates),
                "seed_std": pstdev(rates),
            }
        )
    return records


def policy_gradient(seed=0, updates=100, batch_size=64):
    """REINFORCE on an unbounded one-step Gaussian reach model, fixed sigma.

    Actions are scalar displacements in a declared abstract coordinate, not
    commands sent to hardware. Previous-batch baseline is independent of each
    current action conditional on the training history. No clipping is applied.
    """
    if updates < 0 or batch_size < 1:
        raise ValueError("Use nonnegative updates and a positive batch size")
    rng = random.Random(seed)
    mu, sigma, target, baseline = -0.5, 0.25, 0.6, 0.0
    history = []
    for update in range(updates + 1):
        history.append(
            {
                "update": update,
                "mean": mu,
                "mean_action_squared_error": (mu - target) ** 2,
                "expected_stochastic_return": -((mu - target) ** 2 + sigma * sigma),
            }
        )
        if update == updates:
            break
        batch = []
        for _ in range(batch_size):
            action = rng.gauss(mu, sigma)
            reward = -((action - target) ** 2)
            score = (action - mu) / (sigma * sigma)
            batch.append((reward, score))
        gradient = mean((reward - baseline) * score for reward, score in batch)
        mu += 0.05 * gradient
        baseline = mean(reward for reward, _ in batch)
    return history


def fit_gain(pairs):
    denominator = sum(u * u for u, _ in pairs)
    if denominator == 0:
        raise ValueError("Need a nonzero command")
    return sum(u * d for u, d in pairs) / denominator


def scene(seed):
    rng = random.Random(seed)
    return {
        "seed": seed,
        "block_x_m": round(rng.uniform(0.1, 0.3), 4),
        "block_height_m": 0.05,
        "divider_height_m": round(rng.uniform(0.10, 0.14), 4),
    }


def wilson(successes, attempts, z=1.96):
    if attempts <= 0 or not 0 <= successes <= attempts:
        raise ValueError("Use positive attempts and 0 <= successes <= attempts")
    p = successes / attempts
    denominator = 1 + z * z / attempts
    centre = (p + z * z / (2 * attempts)) / denominator
    margin = (
        z
        * math.sqrt(p * (1 - p) / attempts + z * z / (4 * attempts * attempts))
        / denominator
    )
    return centre - margin, centre + margin


def export_q(q):
    rows = [
        {"position": s, "remaining": h, "action": a, "value": v}
        for (s, h, a), v in sorted(q.items())
    ]
    return {
        "sha256": hashlib.sha256(json.dumps(rows, sort_keys=True).encode()).hexdigest(),
        "rows": rows,
    }


def skill_trace(missed_grasp=False):
    """Symbolic skill contracts; no continuous motion or contact physics."""
    state = {
        "aligned": False,
        "holding": False,
        "above_destination": False,
        "supported": True,
        "released": True,
        "on_destination": False,
    }
    trace = []
    for action in ["approach", "grasp", "lift", "carry", "release", "verify"]:
        if action in ("lift", "carry", "release") and not state["holding"]:
            trace.append(
                {
                    "action": action,
                    "status": "blocked precondition",
                    "state": dict(state),
                }
            )
            return {
                "success": False,
                "trace": trace,
                "model": "symbolic skill contracts",
            }
        if action == "approach":
            state["aligned"] = True
        elif action == "grasp":
            state.update(holding=not missed_grasp, released=False)
        elif action == "lift":
            state["supported"] = False
        elif action == "carry":
            state["above_destination"] = True
        elif action == "release":
            state.update(
                holding=False, supported=True, released=True, on_destination=True
            )
        trace.append({"action": action, "status": "observed", "state": dict(state)})
    success = (
        state["on_destination"]
        and state["supported"]
        and state["released"]
        and not state["holding"]
    )
    return {"success": success, "trace": trace, "model": "symbolic skill contracts"}


def reference(week, seed=0):
    if week == 1:
        flags = {"correct_object": True, "supported": True, "released": True}
        return {
            "completion": all(flags.values()),
            "checks": flags,
            "episode_end": "task success",
        }
    if week == 2:
        return {
            "link_lengths_m": [0.3, 0.2],
            "radial_reach_bounds_m": [0.1, 0.5],
            "test_target_radius_m": 0.6,
            "reachable": False,
            "action_units": "joint angles in radians",
        }
    if week == 3:
        return {
            "pixel": project((0.1, 0.05, 1.0)),
            "depth_m": 1.0,
            "observation_age_s": 0.1,
        }
    if week == 4:
        return {"nominal": skill_trace(), "missed_grasp": skill_trace(True)}
    if week == 5:
        return {
            "hand_xy_m": fk(0.0, math.pi / 2),
            "camera_point_m": [0.1, 0.0],
            "table_point_m": [0.2, 0.2],
        }
    if week == 6:
        estimate, variance = fuse(0.30, 0.0004, 0.34, 0.0016)
        return {
            "estimate_m": estimate,
            "variance_m2": variance,
            "std_m": math.sqrt(variance),
        }
    if week == 7:
        return {"model": "bounded velocity position integrator", "history": control()}
    if week == 8:
        return {"training": fit_linear(), "heldout_x": 1.5, "heldout_target": 0.75}
    if week == 9:
        return {"input_kind": "authored scalar feature", "training": fit_neural()}
    if week == 10:
        return {
            "rewards": [-1, -1, -1, 10],
            "gamma": 0.9,
            "return": discounted_return([-1, -1, -1, 10]),
        }
    if week == 11:
        return {
            "model": "fully observed 4-position teaching chain, 6-action horizon",
            "results": q_study(),
            "candidate": export_q(train_q(seed)),
        }
    if week == 12:
        return {
            "model": "unbounded one-step Gaussian displacement, not actuator control",
            "history": policy_gradient(seed),
        }
    if week == 13:
        pairs = [(0.25, 3.5), (0.5, 7.0), (1.0, 14.0)]
        return {
            "gain_cm_per_command": fit_gain(pairs),
            "fit_pairs": pairs,
            "heldout_command": 0.75,
            "prediction_cm": 10.5,
        }
    if week == 14:
        return {
            "development": [scene(i) for i in range(3)],
            "heldout": [scene(i) for i in range(100, 103)],
            "physics": "no contact dynamics simulated",
        }
    if week == 15:
        return {
            "authored_successes": 5,
            "attempts": 8,
            "rate": 5 / 8,
            "wilson_95": wilson(5, 8),
            "assumption": "independent comparable Bernoulli trials",
        }
    if week == 16:
        result = []
        for learn in [False, True]:
            rates = [
                mean(row["success"] for row in evaluate_q(train_q(i, 1200, learn)))
                for i in range(8)
            ]
            result.append(
                {
                    "update_enabled": learn,
                    "transitions_per_seed": 1200,
                    "seeds": 8,
                    "mean_success": mean(rates),
                    "seed_rates": rates,
                    "candidates": [export_q(train_q(i, 1200, learn)) for i in range(8)],
                }
            )
        return {
            "comparison": result,
            "generalization": "same chain dynamics, fresh resets; not new tasks or bodies",
        }
    raise ValueError("Week must be in 1..16")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--week", type=int, choices=range(1, 17), required=True)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = {
        "schema": "embodied-ai-semester-exercise-v1",
        "week": args.week,
        "seed": args.seed,
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "result": reference(args.week, args.seed),
    }
    text = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text)
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
