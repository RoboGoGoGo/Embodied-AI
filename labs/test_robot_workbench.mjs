import { test } from "node:test";
import assert from "node:assert/strict";
import {
  missions,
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
