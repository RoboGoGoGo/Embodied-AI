"""Numerical and learning checks; optional CPU torch dependency, no robot runtime."""

import importlib.util
import math
import unittest

HAS_TORCH = importlib.util.find_spec("torch") is not None
if HAS_TORCH:
    import torch
    import graduate as g


@unittest.skipUnless(
    HAS_TORCH,
    "Install optional labs/requirements-graduate.txt to run neural graduate checks",
)
class GraduateNumerics(unittest.TestCase):
    def test_gae_terminal_and_continuing_boundary(self):
        rewards = torch.tensor([[1.0]])
        value = torch.tensor([[0.2]])
        adv, target = g.gae(
            rewards, value, torch.tensor([8.0]), torch.tensor([[True]]), gamma=0.9
        )
        self.assertAlmostEqual(target.item(), 1.0, places=6)
        _, target = g.gae(
            rewards, value, torch.tensor([8.0]), torch.tensor([[False]]), gamma=0.9
        )
        self.assertAlmostEqual(target.item(), 8.2, places=5)

    def test_signed_clipping_branches_and_zero_saturated_gradient(self):
        ratios = torch.tensor([1.4, 0.6, 1.4], requires_grad=True)
        values = g.clipped_objective(
            ratios.log(), torch.zeros(3), torch.tensor([2.0, -2.0, -2.0])
        )
        torch.testing.assert_close(values, torch.tensor([2.4, -1.6, -2.8]))
        values.sum().backward()
        torch.testing.assert_close(ratios.grad, torch.tensor([0.0, 0.0, -2.0]))

    def test_transformed_density_and_gradient_match_central_difference(self):
        raw = torch.tensor([[0.7]], dtype=torch.float64)
        mean = torch.tensor([[0.2]], dtype=torch.float64, requires_grad=True)
        std = torch.tensor([[math.log(0.5)]], dtype=torch.float64)
        value = g.bounded_log_prob(mean, std, raw)
        expected = torch.distributions.Normal(mean, std.exp()).log_prob(
            raw
        ) - torch.log1p(-raw.tanh().square())
        torch.testing.assert_close(value, expected.sum(-1))
        value.sum().backward()
        eps = 1e-6
        numeric = (
            g.bounded_log_prob(mean.detach() + eps, std, raw)
            - g.bounded_log_prob(mean.detach() - eps, std, raw)
        ) / (2 * eps)
        self.assertAlmostEqual(mean.grad.item(), numeric.item(), places=8)
        self.assertTrue(
            torch.isfinite(
                g.bounded_log_prob(
                    mean.detach(), std, torch.tensor([[30.0]], dtype=torch.float64)
                )
            ).all()
        )

    def test_expectile_weights_and_stationary_two_point_solution(self):
        value = torch.tensor(0.7, dtype=torch.float64, requires_grad=True)
        loss = g.expectile(
            torch.tensor([0.0, 1.0], dtype=torch.float64) - value, 0.7
        ).mean()
        loss.backward()
        self.assertAlmostEqual(value.grad.item(), 0.0, places=12)
        self.assertAlmostEqual(loss.item(), 0.105, places=12)

    def test_target_update_does_not_modify_online_parameters(self):
        online = torch.nn.Linear(1, 1, bias=False)
        target = torch.nn.Linear(1, 1, bias=False)
        with torch.no_grad():
            online.weight.fill_(1)
            target.weight.fill_(0.4)
        g.soft_update(target, online, 0.1)
        self.assertAlmostEqual(target.weight.item(), 0.46, places=6)
        self.assertEqual(online.weight.item(), 1)

    def test_evaluation_preserves_weights_and_global_random_state(self):
        g.initialize(0)
        actor = g.Actor()
        before = g.identity({"actor": actor})
        random = torch.get_rng_state().clone()
        result = g.evaluate(actor)
        self.assertEqual(before, g.identity({"actor": actor}))
        self.assertTrue(torch.equal(random, torch.get_rng_state()))
        self.assertEqual(result, g.evaluate(actor))

    def test_real_neural_ppo_updates_and_reproducible_frozen_candidate(self):
        result, models, _ = g.ppo(0, updates=10)
        g.initialize(0)
        initial = g.Actor()
        self.assertNotEqual(
            g.identity({"actor": initial}), g.identity({"actor": models["actor"]})
        )
        self.assertGreater(result["after"]["return"], result["before"]["return"])
        repeated, again, _ = g.ppo(0, updates=10)
        self.assertEqual(g.identity(models), g.identity(again))
        self.assertEqual(result, repeated)
        self.assertTrue(
            all(math.isfinite(d["value_loss"]) for d in result["diagnostics"])
        )

    def test_offline_no_collection_and_neural_value_fit(self):
        result, models, _ = g.actor_critic(0, offline=True, updates=100)
        self.assertEqual(result["environment_transitions"], 0)
        self.assertEqual(result["dataset_transitions"], 640)
        self.assertIn("value", models)
        self.assertGreater(result["after"]["return"], result["before"]["return"])

    def test_recurrent_cue_and_frozen_adapter(self):
        result, _, _ = g.supervised(4, 0)
        self.assertGreater(result["final_cue_accuracy"], 0.95)
        report, models, _ = g.supervised(10, 0)
        self.assertLess(report["after_mse"], report["before_mse"])
        torch.testing.assert_close(
            models["model"].base.weight, torch.tensor([[0.4, 0.1]]), rtol=0, atol=0
        )
        self.assertFalse(models["model"].base.weight.requires_grad)

    def test_reach_records_true_horizon_and_rejects_invalid_actions(self):
        env = g.Reach()
        obs = env.reset(1)
        self.assertEqual(obs[0, -1].item(), 1)
        with self.assertRaises(ValueError):
            env.step(torch.tensor([[1.1]]))
        for t in range(16):
            following, _, done = env.step(torch.zeros(1, 1))
            self.assertEqual(done, t == 15)
        self.assertEqual(following[0, -1].item(), 0)


if __name__ == "__main__":
    unittest.main()


@unittest.skipUnless(HAS_TORCH, "Install optional graduate CPU dependencies")
class GraduateArtifactTests(unittest.TestCase):
    def test_cli_checkpoint_load_identity_and_existing_output_protection(self):
        import hashlib
        import json
        from pathlib import Path
        import subprocess
        import sys
        import tempfile

        with tempfile.TemporaryDirectory(prefix="graduate-artifact-") as temporary:
            output = Path(temporary) / "adapter.json"
            command = [
                sys.executable,
                "-B",
                str(Path(g.__file__)),
                "--week",
                "10",
                "--seed",
                "0",
                "--output",
                str(output),
            ]
            subprocess.run(command, check=True, capture_output=True, text=True)
            report = json.loads(output.read_text())
            checkpoint = output.with_suffix(".pt")
            original = checkpoint.read_bytes()
            self.assertEqual(
                hashlib.sha256(original).hexdigest(), report["checkpoint_sha256"]
            )
            saved = torch.load(checkpoint, map_location="cpu", weights_only=True)
            self.assertEqual(
                saved["report"]["candidate_sha256"], report["candidate_sha256"]
            )
            self.assertIn("model", saved["models"])
            rejected = subprocess.run(command, capture_output=True, text=True)
            self.assertNotEqual(rejected.returncode, 0)
            self.assertIn("existing experiment preserved", rejected.stderr)
            self.assertEqual(checkpoint.read_bytes(), original)
