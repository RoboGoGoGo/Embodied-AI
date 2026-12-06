"""Inspectable CPU graduate labs. Units normalized unless a lesson says otherwise.

This is authored teaching code: no simulator, downloaded model or hardware result.
Install labs/requirements-graduate.txt in a separate Python 3.12 virtualenv.
"""

import argparse
import copy
import hashlib
import json
import math
from pathlib import Path
import platform

import torch
from torch import nn
from torch.distributions import Normal
from torch.nn import functional as F

torch.set_num_threads(1)


def initialize(seed):
    torch.manual_seed(seed)
    torch.use_deterministic_algorithms(True)


def network(inputs, outputs):
    return nn.Sequential(
        nn.Linear(inputs, 32),
        nn.Tanh(),
        nn.Linear(32, 32),
        nn.Tanh(),
        nn.Linear(32, outputs),
    )


def identity(models):
    h = hashlib.sha256()
    for label, model in sorted(models.items()):
        for name, tensor in sorted(model.state_dict().items()):
            h.update(
                (label + name + str(tuple(tensor.shape)) + str(tensor.dtype)).encode()
            )
            h.update(
                bytes(
                    tensor.detach()
                    .cpu()
                    .contiguous()
                    .view(torch.uint8)
                    .flatten()
                    .tolist()
                )
            )
    return h.hexdigest()


def bounded_log_prob(mean, log_std, raw):
    """Density of tanh(Normal), stable even near action saturation; sum last axis."""
    normal = Normal(mean, log_std.exp())
    jacobian = 2 * (math.log(2) - raw - F.softplus(-2 * raw))
    return (normal.log_prob(raw) - jacobian).sum(-1)


class Actor(nn.Module):
    def __init__(self):
        super().__init__()
        self.mean = network(3, 1)
        self.log_std = nn.Parameter(torch.tensor([-0.7]))

    def sample(self, obs, deterministic=False):
        mean = self.mean(obs)
        log_std = self.log_std.clamp(-5, 1).expand_as(mean)
        raw = mean if deterministic else mean + log_std.exp() * torch.randn_like(mean)
        return raw.tanh(), bounded_log_prob(mean, log_std, raw), raw

    def density(self, obs, raw):
        mean = self.mean(obs)
        return bounded_log_prob(mean, self.log_std.clamp(-5, 1).expand_as(mean), raw)


class Reach:
    """Finite-horizon 1-D position integrator; state (x, goal, remaining/H).

    dx = 0.2 * action, action in [-1,1]; all 16 moves belong to the task.
    It has no inertia, collision, gripper or visual perception.
    """

    horizon = 16

    def reset(self, count, generator=None):
        self.x = torch.rand(count, 1, generator=generator) * 1.2 - 0.6
        self.goal = torch.rand(count, 1, generator=generator) * 1.2 - 0.6
        self.time = 0
        return self.observe()

    def observe(self):
        return torch.cat(
            [self.x, self.goal, torch.full_like(self.x, 1 - self.time / self.horizon)],
            -1,
        )

    def step(self, action):
        if not torch.all(action.abs() <= 1 + 1e-6):
            raise ValueError("Action violates normalized bound")
        self.x = self.x + 0.2 * action
        self.time += 1
        reward = -(self.x - self.goal).square().squeeze(
            -1
        ) - 0.01 * action.square().squeeze(-1)
        return self.observe(), reward, self.time == self.horizon


@torch.no_grad()
def evaluate(actor, seed=10000):
    env = Reach()
    obs = env.reset(128, torch.Generator().manual_seed(seed))
    total = torch.zeros(128)
    for _ in range(env.horizon):
        action, _, _ = actor.sample(obs, deterministic=True)
        obs, reward, _ = env.step(action)
        total += reward
    return {
        "return": total.mean().item(),
        "final_error": (env.x - env.goal).abs().mean().item(),
        "success_fraction": ((env.x - env.goal).abs() < 0.05).float().mean().item(),
        "evaluation_resets": 128,
        "evaluation_seed": seed,
    }


def gae(rewards, values, next_value, terminal, gamma=0.97, lam=0.95):
    """All shapes T,B. terminal marks genuine task end, not collector truncation."""
    adv = torch.zeros_like(rewards)
    running = torch.zeros_like(next_value)
    for t in reversed(range(len(rewards))):
        following = next_value if t == len(rewards) - 1 else values[t + 1]
        mask = (~terminal[t]).to(rewards.dtype)
        delta = rewards[t] + gamma * mask * following - values[t]
        running = delta + gamma * lam * mask * running
        adv[t] = running
    return adv, adv + values


def clipped_objective(log_new, log_old, advantages, epsilon=0.2):
    ratio = (log_new - log_old).exp()
    return torch.minimum(
        ratio * advantages, ratio.clamp(1 - epsilon, 1 + epsilon) * advantages
    )


def ppo(seed=0, updates=40):
    initialize(seed)
    actor, critic = Actor(), network(3, 1)
    optimizer = torch.optim.Adam(
        list(actor.parameters()) + list(critic.parameters()), lr=0.002
    )
    before = evaluate(actor)
    curve, diagnostics = [], []
    env = Reach()
    for update in range(updates):
        obs = env.reset(32)
        observations, raws, logs, values, rewards, ends = [], [], [], [], [], []
        with torch.no_grad():
            for t in range(env.horizon):
                action, log, raw = actor.sample(obs)
                observations.append(obs)
                raws.append(raw)
                logs.append(log)
                values.append(critic(obs).squeeze(-1))
                obs, reward, terminal = env.step(action)
                rewards.append(reward)
                ends.append(torch.full((32,), terminal, dtype=torch.bool))
            advantage, target = gae(
                torch.stack(rewards),
                torch.stack(values),
                critic(obs).squeeze(-1),
                torch.stack(ends),
            )
            advantage = advantage.flatten()
            advantage = (advantage - advantage.mean()) / (
                advantage.std(unbiased=False) + 1e-8
            )
        x, u, old, target = (
            torch.cat(observations),
            torch.cat(raws),
            torch.cat(logs),
            target.flatten(),
        )
        for epoch in range(4):
            log = actor.density(x, u)
            ratio = (log - old).exp()
            approximate_kl = ((ratio - 1) - (log - old)).mean()
            if approximate_kl.item() > 0.03:
                break
            policy_loss = -clipped_objective(log, old, advantage).mean()
            value_loss = F.mse_loss(critic(x).squeeze(-1), target)
            optimizer.zero_grad()
            (policy_loss + 0.5 * value_loss).backward()
            grad = nn.utils.clip_grad_norm_(
                list(actor.parameters()) + list(critic.parameters()), 0.5
            )
            optimizer.step()
        diagnostics.append(
            {
                "update": update + 1,
                "policy_loss": policy_loss.item(),
                "value_loss": value_loss.item(),
                "approximate_kl": approximate_kl.item(),
                "gradient_norm_before_clip": float(grad),
            }
        )
        if (update + 1) % 5 == 0:
            curve.append(
                {"transitions": (update + 1) * 32 * env.horizon, **evaluate(actor)}
            )
    return (
        {
            "algorithm": "PPO-Clip; bounded Gaussian actor, GAE and fitted neural critic",
            "before": before,
            "after": evaluate(actor),
            "curve": curve,
            "diagnostics": diagnostics,
            "environment_transitions": updates * 32 * env.horizon,
        },
        {"actor": actor, "critic": critic},
        {"optimizer": optimizer},
    )


def expectile(residual, tau=0.7):
    return (tau - (residual < 0).to(residual.dtype)).abs() * residual.square()


def soft_update(target, source, rate=0.01):
    with torch.no_grad():
        for destination, origin in zip(
            target.parameters(), source.parameters(), strict=True
        ):
            destination.lerp_(origin, rate)


def replay_data(episodes=40):
    env = Reach()
    obs = env.reset(episodes)
    rows = []
    for t in range(env.horizon):
        action = torch.tanh(
            3 * (obs[:, 1:2] - obs[:, 0:1]) + 0.6 * torch.randn(episodes, 1)
        )
        following, reward, terminal = env.step(action)
        rows.append(
            (
                obs,
                action,
                reward[:, None],
                following,
                torch.full((episodes, 1), terminal),
            )
        )
        obs = following
    return tuple(torch.cat([row[j] for row in rows]) for j in range(5))


def actor_critic(seed=0, offline=False, updates=600):
    initialize(seed)
    actor, q1, q2 = Actor(), network(4, 1), network(4, 1)
    target1, target2 = copy.deepcopy(q1), copy.deepcopy(q2)
    value = network(3, 1)
    optimizers = {
        "actor": torch.optim.Adam(actor.parameters(), lr=0.001),
        "q": torch.optim.Adam(list(q1.parameters()) + list(q2.parameters()), lr=0.002),
        "value": torch.optim.Adam(value.parameters(), lr=0.002),
    }
    data = replay_data() if offline else None
    before = evaluate(actor)
    curve, losses = [], []
    env = Reach()
    current = env.reset(16)
    # Replay is bounded by this fixed teaching run; old rows remain immutable.
    replay = []
    for step in range(updates):
        if not offline:
            with torch.no_grad():
                action = (
                    torch.rand(16, 1) * 2 - 1 if step < 20 else actor.sample(current)[0]
                )
                following, reward, done = env.step(action)
                replay.append(
                    (
                        current,
                        action,
                        reward[:, None],
                        following,
                        torch.full((16, 1), done),
                    )
                )
                current = env.reset(16) if done else following
            if step < 20:
                continue
            # Draw transitions uniformly, including both within-batch indices.
            transition = torch.randint(len(replay) * 16, (64,))
            batch = tuple(
                torch.stack([replay[int(i) // 16][j][int(i) % 16] for i in transition])
                for j in range(5)
            )
        else:
            indices = torch.randint(len(data[0]), (64,))
            batch = tuple(part[indices] for part in data)
        obs, action, reward, following, done = batch
        if offline:
            with torch.no_grad():
                target_q = torch.minimum(
                    target1(torch.cat([obs, action], -1)),
                    target2(torch.cat([obs, action], -1)),
                )
            value_loss = expectile(target_q - value(obs)).mean()
            optimizers["value"].zero_grad()
            value_loss.backward()
            optimizers["value"].step()
            with torch.no_grad():
                target = reward + 0.97 * (~done).float() * value(following)
        else:
            with torch.no_grad():
                next_action, log_next, _ = actor.sample(following)
                next_q = torch.minimum(
                    target1(torch.cat([following, next_action], -1)),
                    target2(torch.cat([following, next_action], -1)),
                )
                target = reward + 0.97 * (~done).float() * (
                    next_q - 0.05 * log_next[:, None]
                )
        q_loss = F.mse_loss(q1(torch.cat([obs, action], -1)), target) + F.mse_loss(
            q2(torch.cat([obs, action], -1)), target
        )
        optimizers["q"].zero_grad()
        q_loss.backward()
        optimizers["q"].step()
        # Freeze critics during the actor backward; preserve dQ/da.
        for q in (q1, q2):
            q.requires_grad_(False)
        if offline:
            with torch.no_grad():
                advantage = torch.minimum(
                    target1(torch.cat([obs, action], -1)),
                    target2(torch.cat([obs, action], -1)),
                ) - value(obs)
                weight = (3 * advantage).exp().clamp(max=20).squeeze(-1)
            raw = torch.atanh(action.clamp(-1 + 1e-6, 1 - 1e-6))
            actor_loss = -(weight * actor.density(obs, raw)).mean()
        else:
            sampled, log, _ = actor.sample(obs)
            minimum = torch.minimum(
                q1(torch.cat([obs, sampled], -1)), q2(torch.cat([obs, sampled], -1))
            ).squeeze(-1)
            actor_loss = (0.05 * log - minimum).mean()
        optimizers["actor"].zero_grad()
        actor_loss.backward()
        optimizers["actor"].step()
        for q in (q1, q2):
            q.requires_grad_(True)
        soft_update(target1, q1)
        soft_update(target2, q2)
        losses.append(
            {
                "update": step + 1,
                "critic_loss": q_loss.item(),
                "actor_loss": actor_loss.item(),
            }
        )
        if (step + 1) % 100 == 0:
            curve.append({"updates": step + 1, **evaluate(actor)})
    models = {
        "actor": actor,
        "q1": q1,
        "q2": q2,
        "target1": target1,
        "target2": target2,
    }
    if offline:
        models["value"] = value
    return (
        {
            "algorithm": "IQL" if offline else "SAC (fixed alpha=0.05)",
            "before": before,
            "after": evaluate(actor),
            "curve": curve,
            "diagnostics": losses,
            "environment_transitions": 0 if offline else updates * 16,
            "dataset_transitions": len(data[0]) if offline else 0,
            "replay_transitions": 0 if offline else len(replay) * 16,
        },
        models,
        optimizers,
    )


def fit(model, x, y, steps=250, rate=0.005):
    opt = torch.optim.Adam(model.parameters(), lr=rate)
    curve = []
    for step in range(steps):
        prediction = model(x)
        loss = F.mse_loss(prediction, y)
        opt.zero_grad()
        loss.backward()
        opt.step()
        if step % 25 == 0 or step == steps - 1:
            curve.append([step + 1, loss.item()])
    return curve, opt


def supervised(week, seed):
    initialize(seed)
    grid = torch.linspace(-1, 1, 128)[:, None]
    models = {}
    optimizers = {}
    if week == 4:
        # Only the first cue identifies the hidden bit; all later inputs are zero.
        class Memory(nn.Module):
            def __init__(self):
                super().__init__()
                self.gru = nn.GRU(1, 8, batch_first=True)
                self.head = nn.Linear(8, 1)

            def forward(self, x):
                return self.head(self.gru(x)[0][:, -1])

        x = torch.zeros(128, 6, 1)
        x[:, 0, 0] = torch.where(torch.arange(128) % 2 == 0, 1.0, -1.0)
        y = x[:, 0, :].clone()
        model = Memory()
        curve, opt = fit(model, x, y)
        with torch.no_grad():
            accuracy = ((model(x) > 0) == (y > 0)).float().mean().item()
        result = {
            "curve": curve,
            "final_cue_accuracy": accuracy,
            "memoryless_balanced_accuracy": 0.5,
            "scope": "six-step balanced hidden-bit sequences; no visual representation benchmark",
        }
    elif week == 9:
        # Conditional straight-line flow for a four-action synthetic chunk.
        context = torch.rand(512, 1) * 2 - 1
        data = context.repeat(1, 4) * torch.tensor(
            [0.4, 0.3, 0.2, 0.1]
        ) + 0.03 * torch.randn(512, 4)
        model = network(6, 4)
        opt = torch.optim.Adam(model.parameters(), lr=0.003)
        curve = []
        for step in range(400):
            noise = torch.randn_like(data)
            time = torch.rand(512, 1)
            interpolated = (1 - time) * noise + time * data
            loss = F.mse_loss(
                model(torch.cat([interpolated, time, context], -1)), data - noise
            )
            opt.zero_grad()
            loss.backward()
            opt.step()
            if step % 25 == 0:
                curve.append([step + 1, loss.item()])
        with torch.no_grad():
            target = torch.tensor([[-0.7], [0.7]]).repeat(64, 1)
            state = torch.randn(128, 4)
            for k in range(40):
                state += (
                    model(torch.cat([state, torch.full((128, 1), k / 40), target], -1))
                    / 40
                )
            mse = F.mse_loss(
                state, target.repeat(1, 4) * torch.tensor([0.4, 0.3, 0.2, 0.1])
            ).item()
        result = {
            "curve": curve,
            "sample_chunk_mse": mse,
            "ode_steps": 40,
            "scope": "conditional flow matching on authored four-number chunks; no diffusion-policy reproduction",
        }
    elif week == 10:
        # A frozen authored feature extractor + learned rank-one residual adapter.
        feature = torch.cat([grid, torch.sin(grid * 2)], -1)
        base = nn.Linear(2, 1, bias=False)
        with torch.no_grad():
            base.weight.copy_(torch.tensor([[0.4, 0.1]]))
        base.requires_grad_(False)

        class Adapter(nn.Module):
            def __init__(self):
                super().__init__()
                self.base = base
                self.down = nn.Linear(2, 1, bias=False)
                self.up = nn.Linear(1, 1, bias=False)
                nn.init.zeros_(self.up.weight)

            def forward(self, x):
                return self.base(x) + self.up(self.down(x))

        model = Adapter()
        y = 0.7 * grid + 0.2 * torch.sin(grid * 2)
        before = F.mse_loss(model(feature), y).item()
        curve, opt = fit(model, feature, y)
        result = {
            "curve": curve,
            "before_mse": before,
            "after_mse": F.mse_loss(model(feature), y).item(),
            "frozen_base": base.weight.detach().tolist(),
            "scope": "rank-one action adapter on synthetic features; no images, language or pretrained VLA",
        }
    elif week == 11:
        # Learn a latent transition AND decoder, with observation reconstruction.
        state = torch.rand(512, 1) * 2 - 1
        action = torch.rand(512, 1) * 2 - 1
        following = 0.85 * state + 0.2 * action

        class Dynamics(nn.Module):
            def __init__(self):
                super().__init__()
                self.encoder = network(1, 4)
                self.transition = network(5, 4)
                self.decoder = network(4, 1)

            def forward(self, xa):
                z = self.encoder(xa[:, :1])
                zn = self.transition(torch.cat([z, xa[:, 1:]], -1))
                return self.decoder(zn)

        model = Dynamics()
        opt = torch.optim.Adam(model.parameters(), lr=0.003)
        curve = []
        for step in range(400):
            z = model.encoder(state)
            target_z = model.encoder(following).detach()
            pred_z = model.transition(torch.cat([z, action], -1))
            loss = (
                F.mse_loss(model.decoder(z), state)
                + F.mse_loss(model.decoder(pred_z), following)
                + 0.1 * F.mse_loss(pred_z, target_z)
            )
            opt.zero_grad()
            loss.backward()
            opt.step()
            if step % 25 == 0:
                curve.append([step + 1, loss.item()])

        def plan(gain):
            true = torch.tensor([[0.7]])
            trajectory = [0.7]
            actions = []
            for t in range(10):
                with torch.no_grad():
                    candidates = torch.linspace(-1, 1, 41)[:, None]
                    prediction = model(torch.cat([true.repeat(41, 1), candidates], -1))
                    choice = (
                        prediction.square() + 0.005 * candidates.square()
                    ).argmin()
                    a = candidates[choice : choice + 1]
                    true = 0.85 * true + gain * a
                trajectory.append(true.item())
                actions.append(a.item())
            return trajectory, actions

        nominal, controls = plan(0.2)
        shifted, _ = plan(0.06)
        result = {
            "curve": curve,
            "nominal_trajectory": nominal,
            "shifted_trajectory": shifted,
            "selected_actions": controls,
            "scope": "learned 4-D latent transition with reconstruction; one-step discrete planner on scalar dynamics",
        }
    elif week == 12:
        # Linear-Gaussian identification, with exact posterior covariance.
        precision = 1.0
        eta = 0.0
        variance = 1.0
        history = []
        for probe in [0.1, 0.1, 1.0, 1.0, 1.0, 1.0]:
            measurement = 0.6 * probe + 0.1 * torch.randn(()).item()
            precision += probe**2 / 0.01
            eta += probe * measurement / 0.01
            variance = 1 / precision
            history.append(
                {"probe": probe, "mean": eta / precision, "variance": variance}
            )
        return (
            {
                "posterior": history,
                "scope": "Bayesian scalar action-gain identification; probes authored, no autonomous skill discovery",
            },
            models,
            optimizers,
        )
    elif week in (13, 14, 15):
        # Context indicates source vs target body. Retention is therefore feasible.
        context = torch.cat([grid, torch.zeros_like(grid)], -1)
        target = torch.cat([grid, torch.ones_like(grid)], -1)
        source_y = 0.7 * grid
        target_y = -0.5 * grid
        initial = network(2, 1)
        _, _ = fit(initial, context, source_y, 150)
        frozen = copy.deepcopy(initial)
        controls = {}
        budget = 120
        for name, replay in [("target_only", False), ("source_replay", True)]:
            candidate = copy.deepcopy(initial)
            x = torch.cat([target, context]) if replay else target
            y = torch.cat([target_y, source_y]) if replay else target_y
            curve, opt = fit(candidate, x, y, budget)
            controls[name] = {
                "source_mse": F.mse_loss(candidate(context), source_y).item(),
                "target_mse": F.mse_loss(candidate(target), target_y).item(),
                "curve": curve,
                "optimization_steps": budget,
                "examples_per_step": len(x),
            }
            models[name] = candidate
            optimizers[name] = opt
        result = {
            "controls": controls,
            "frozen_target_mse": F.mse_loss(frozen(target), target_y).item(),
            "scope": "context-conditioned synthetic action regression; replay uses twice as many examples per step, so gradient steps are matched but example/compute budgets are not",
        }
        if week == 15:
            # Select rate on an earlier target, then freeze procedure for later tasks.
            rates = [0.001, 0.005, 0.02]
            scores = []
            for rate in rates:
                candidate = copy.deepcopy(frozen)
                fit(candidate, target, target_y, 30, rate)
                scores.append(F.mse_loss(candidate(target), target_y).item())
            selected = rates[min(range(3), key=scores.__getitem__)]
            later = []
            for gain in [-0.2, 0.3]:
                pair = {}
                for label, rate in [("fixed", 0.005), ("selected", selected)]:
                    candidate = copy.deepcopy(frozen)
                    fit(candidate, target, gain * grid, 30, rate)
                    pair[label] = F.mse_loss(candidate(target), gain * grid).item()
                    models[f"later_{gain}_{label}"] = candidate
                later.append({"gain": gain, **pair})
            result.update(
                {
                    "selected_learning_rate": selected,
                    "earlier_selection_scores": scores,
                    "selection_gradient_steps": 90,
                    "later_conditions": later,
                    "scope": "one bounded earlier-task learning-rate selection with later scalar regression tasks; not recursive self-improvement",
                }
            )
        return result, models, optimizers
    else:
        raise ValueError(week)
    models["model"] = model
    optimizers["optimizer"] = opt
    return result, models, optimizers


def analytical(week, seed):
    initialize(seed)
    if week == 1:
        belief = 0.5
        trace = []
        for observation in [1, 1, 0, 1]:
            likelihood = 0.8 if observation else 0.2
            belief = (
                likelihood
                * belief
                / (likelihood * belief + (1 - likelihood) * (1 - belief))
            )
            trace.append(belief)
        return {
            "belief_trace": trace,
            "assumptions": "fixed hidden bit, conditionally independent sensor accuracy .8; no process transition",
        }
    if week == 2:
        mean, variance = 0.0, 1.0
        trace = []
        for observation in [0.4, 0.6, 0.5, 0.45]:
            predicted = variance + 0.01
            gain = predicted / (predicted + 0.04)
            mean += gain * (observation - mean)
            variance = (1 - gain) ** 2 * predicted + gain**2 * 0.04
            trace.append({"mean": mean, "variance": variance, "gain": gain})
        return {
            "filter": trace,
            "assumptions": "scalar random walk, independent Gaussian noises Q=.01 R=.04",
        }
    if week == 3:
        p = 1.0
        gains = []
        for _ in range(15):
            gain = 0.1 * p / (0.05 + 0.01 * p)
            p = 1 + p - 0.1 * p * gain
            gains.append(gain)
        x = 0.8
        trace = [x]
        for gain in reversed(gains):
            x += 0.1 * max(-1, min(1, -gain * x))
            trace.append(x)
        return {
            "lqr_gains_backward": gains,
            "bounded_execution": trace,
            "assumptions": "finite-horizon scalar LQR; post-hoc saturation is not a constrained optimal solution",
        }
    raise ValueError(week)


def run(week, seed=0):
    if week in (1, 2, 3):
        result, models, optimizers = analytical(week, seed), {}, {}
    elif week in (5, 6):
        result, models, optimizers = ppo(seed, updates=8 if week == 5 else 40)
    elif week in (7, 8):
        result, models, optimizers = actor_critic(seed, offline=week == 8)
    elif week == 16:
        runs = []
        models = {}
        optimizers = {}
        for training_seed in [seed, seed + 1, seed + 2]:
            report, candidates, _ = ppo(training_seed, updates=20)
            runs.append(
                {
                    "seed": training_seed,
                    "before": report["before"],
                    "after": report["after"],
                    "candidate_sha256": identity(candidates),
                }
            )
            models.update({f"{training_seed}_{k}": v for k, v in candidates.items()})
        result = {
            "study": runs,
            "scope": "three independent PPO seeds; fresh same-dynamics resets; no robot transfer claim",
        }
    else:
        result, models, optimizers = supervised(week, seed)
    report = {
        "schemaVersion": 1,
        "week": week,
        "seed": seed,
        "python": platform.python_version(),
        "torch": str(torch.__version__),
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "candidate_sha256": identity(models),
        "evidence": "CPU teaching experiment; no native simulator or physical robot",
        "result": result,
    }
    return report, models, optimizers


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--week", type=int, choices=range(1, 17), required=True)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument(
        "--output",
        type=Path,
        required=True,
        help="New JSON output; refuses to overwrite existing data",
    )
    args = parser.parse_args()
    checkpoint = args.output.with_suffix(".pt")
    if args.output.exists() or checkpoint.exists():
        parser.error("Choose a new output path; existing experiment preserved")
    report, models, optimizers = run(args.week, args.seed)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    torch.save(
        {
            "report": report,
            "models": {k: v.state_dict() for k, v in models.items()},
            "optimizers": {k: v.state_dict() for k, v in optimizers.items()},
        },
        checkpoint,
    )
    report["checkpoint_file"] = checkpoint.name
    report["checkpoint_sha256"] = hashlib.sha256(checkpoint.read_bytes()).hexdigest()
    args.output.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    print(
        json.dumps(
            {
                "week": args.week,
                "output": str(args.output),
                "candidate_sha256": report["candidate_sha256"],
                "result": report["result"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
