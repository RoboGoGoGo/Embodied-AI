import { test } from "node:test";
import assert from "node:assert/strict";
import {
  missions,
  observationFor,
  settingsFor,
  resetWorld,
  applyMove,
  gradeWorld,
  referenceCode,
  starterCode,
  runMission,
} from "./robot_workbench.mjs";
const policy = (code) =>
  new Function("observation", "history", "settings", code);
test("all references pass the declared scene checks; each starter exposes its intended failure", async () => {
  for (const m of missions)
    for (const seed of [1, 17, 43]) {
      assert.equal(
        (await runMission(m.id, seed, policy(referenceCode(m.id)))).success,
        true,
        `${m.id}:${seed}`,
      );
      assert.equal(
        (await runMission(m.id, seed, policy(starterCode(m.id)))).success,
        false,
        `${m.id}:${seed} starter`,
      );
    }
});
test("a path crossing a divider collides even when both endpoints are clear", () => {
  const world = resetWorld("clearance");
  world.pose = [-0.1, 0, 0.08];
  const { world: after, frames } = applyMove(world, [0.1, 0, 0.08, 0]);
  assert.match(after.error, /divider/);
  assert(after.pose[0] < 0.1);
  assert(frames.length > 0);
  assert.equal(world.pose[0], -0.1);
});
test("holding and release require the right geometry; a drop on the goal still fails", async () => {
  let world = resetWorld("transfer");
  const p = world.blocks.red;
  world = applyMove(world, [...p, 0]).world;
  assert.equal(world.held, null);
  world = applyMove(world, [...p, 1]).world;
  assert.equal(world.held, "red");
  world = applyMove(world, [p[0], p[1], 0.22, 1]).world;
  const g = world.goals.red;
  world = applyMove(world, [g[0], g[1], 0.22, 1]).world;
  world = applyMove(world, [g[0], g[1], 0.22, 0]).world;
  assert.match(world.error, /Dropped/);
  assert.equal(gradeWorld(world).success, false);
});
test("copied observations cannot modify the scene or award a pass", async () => {
  const trial = await runMission("transfer", 1, async (observation) => {
    observation.blocks.red = [...observation.goals.red];
    observation.held = null;
    return null;
  });
  assert.equal(trial.success, false);
  assert(trial.world.blocks.red[0] < 0);
});
test("seeds replay exactly; invalid actions, nonfinite poses and cancellation are rejected", async () => {
  const a = await runMission("sorting", 43, policy(referenceCode("sorting")));
  const b = await runMission("sorting", 43, policy(referenceCode("sorting")));
  assert.deepEqual(a, b);
  for (const action of [
    [NaN, 0, 0.2, 0],
    [0, 0, 0.2, 2],
    [0, 0, 0.2],
    [1, 0, 0.2, 0],
    { success: true },
  ])
    assert.throws(() => applyMove(resetWorld("reach"), action));
  assert.throws(() => resetWorld("reach", 0));
  assert.throws(() => resetWorld("unknown"));
  const controller = new AbortController();
  controller.abort();
  await assert.rejects(
    runMission("reach", 1, async () => null, undefined, controller.signal),
    { name: "AbortError" },
  );
});

test("dynamic controllers finish across 99 layout and load seeds", () => {
  for (const m of missions.filter((m) => m.dynamic)) {
    const decide = policy(referenceCode(m.id));
    const settings = settingsFor(m.id);
    for (let seed = 1; seed <= 99; seed++) {
      let w = resetWorld(m.id, seed);
      const history = [];
      while (
        !w.error &&
        !gradeWorld(w).success &&
        w.moves < settings.moveBudget
      ) {
        const observation = observationFor(w);
        const action = decide(observation, history, settings);
        if (!action) break;
        history.push({ observation, action });
        w = applyMove(w, action).world;
      }
      assert(gradeWorld(w).success, m.id + " / " + seed + " " + w.error);
      assert(w.motion.settled >= 4);
      assert(w.motion.time <= settings.dt * settings.moveBudget);
    }
  }
});
test("limited acceleration, stopping distance, workspace and time budget", () => {
  const w = resetWorld("braking");
  const first = applyMove(w, [1, 0, 0, 0]).world;
  assert(Math.abs(first.pose[0] - w.pose[0] - 0.00775) < 1e-9);
  assert(Math.abs(first.motion.velocity[0] - 0.155) < 1e-9);
  const next = applyMove(first, [0, 0, 0, 0]).world;
  assert(next.pose[0] > first.pose[0]);
  assert.equal(w.motion.time, 0);
  assert.throws(() => applyMove(w, [1, 0, NaN, 0]));
  assert.throws(() => applyMove(w, [0, 0, 0, 1]));
  w.pose[0] = -0.369;
  assert.match(applyMove(w, [-1, 0, 0, 0]).world.error, /Workspace/);
  w.moves = 49;
  assert.match(applyMove(w, [0, 0, 0, 0]).world.error, /budget/);
});
test("a moving part requires speed matching and can leave the belt", () => {
  let w = resetWorld("conveyor", 1);
  const o = observationFor(w);
  assert.equal(o.beltSpeed, undefined);
  assert.equal(o.partVelocity, undefined);
  w.pose = [...w.blocks.red];
  w = applyMove(w, [0, 0, 0, 1]).world;
  assert.equal(w.held, null);
  assert.equal(w.motion.misses, 1);
  assert.notEqual(w.blocks.red[1], o.blocks.red[1]);
  while (!w.error && w.moves < 100) w = applyMove(w, [0, 0, 0, 0]).world;
  assert.match(w.error, /left the conveyor/);
});
test("cube clearance exceeds empty-hand clearance and wall contact stops motion", () => {
  const w = resetWorld("gates", 17);
  const low = w.obstacles[0];
  w.pose = [low.min[0] - 0.035, low.max[1] + 0.02, 0.15];
  w.motion.velocity[0] = 0.32;
  assert.equal(applyMove(w, [0.32, 0, 0, 0]).world.error, null);
  w.held = "red";
  w.grip = 1;
  assert.match(applyMove(w, [0.32, 0, 0, 1]).world.error, /gate-1-low/);
});
test("grip force must account for acceleration and crush limit", () => {
  const w = resetWorld("freight", 17);
  const { load } = w.motion;
  const staticForce = (load.mass * 9.81) / (2 * load.friction);
  w.grip = 1;
  w.held = "red";
  w.motion.onBelt = false;
  assert.throws(() => applyMove(w, [0, 0, 0, 1]));
  assert.equal(applyMove(w, [0, 0, 0, 1, staticForce]).world.error, null);
  assert.match(
    applyMove(w, [0, 0, 0.3, 1, staticForce]).world.error,
    /slipped/,
  );
  assert.match(
    applyMove(w, [0, 0, 0, 1, load.limit + 0.01]).world.error,
    /Crushed/,
  );
  const o = observationFor(w);
  o.load.limit = 0;
  o.obstacles[0].max[2] = 0;
  assert(w.motion.load.limit > 0 && w.obstacles[0].max[2] > 0);
});
test("a release inherits momentum, falls, slides and needs time to settle", () => {
  const w = resetWorld("gates", 43);
  const [x, y, z] = w.goals.red;
  w.held = "red";
  w.grip = 1;
  w.pose = [x, y, z + 0.028];
  w.motion.velocity[0] = 0.09;
  const released = applyMove(w, [0.09, 0, 0, 0]).world;
  assert(!gradeWorld(released).success);
  const landed = applyMove(released, [0, 0, 0, 0]).world;
  assert(landed.blocks.red[0] > released.blocks.red[0]);
  assert(landed.motion.peakImpact > 0 && !landed.error);
  w.pose[2] = 0.19;
  const dropped = applyMove(w, [0, 0, 0, 0]).world;
  const falling = applyMove(dropped, [0, 0, 0, 0]).world;
  assert(
    Math.abs(falling.blocks.red[2] - (0.19 - (9.81 * 0.1 ** 2) / 2)) < 1e-8,
  );
  assert.equal(falling.error, null);
  assert.match(applyMove(falling, [0, 0, 0, 0]).world.error, /Hard landing/);
});
