/** Deterministic Cartesian teaching world. No network, DOM or policy-owned grading. */
export const missions = [
  {
    id: "reach",
    title: "Reach a marker",
    level: "Basics",
    goal: "Move the open hand above the red block. Read metres in the table frame.",
    hint: "Use the observed block x and y; aim 0.12 m above its centre.",
    kind: "reach",
  },
  {
    id: "grasp",
    title: "Grip, then lift",
    level: "Basics",
    goal: "Approach with open fingers, close around the red block, then lift its centre above 0.14 m.",
    hint: "Closing away from the block grasps empty space. Lift with grip = 1.",
    kind: "grasp",
  },
  {
    id: "transfer",
    title: "Place without dropping",
    level: "Basics",
    goal: "Carry the red block to its pad. Lower it to the surface and release.",
    hint: "A 0.05 m block rests with its centre 0.025 m above the support.",
    kind: "place",
  },
  {
    id: "clearance",
    title: "Clear the divider",
    level: "Basics",
    goal: "Place the red block across a 0.12 m divider without a collision.",
    hint: "The block bottom is 0.025 m below the commanded centre. Raise before moving sideways.",
    kind: "place",
    divider: true,
  },
  {
    id: "shelf",
    title: "Load a raised shelf",
    level: "Intermediate",
    goal: "Place the red block on a 0.10 m shelf across the divider.",
    hint: "Release at shelf height + half the block height. Travel above both obstacles.",
    kind: "place",
    divider: true,
    shelf: true,
  },
  {
    id: "variation",
    title: "Use observations, not coordinates",
    level: "Intermediate",
    goal: "Pass the transfer on three declared scene seeds using the same program.",
    hint: "Read block and goal positions from the first observation instead of memorizing seed 1.",
    kind: "place",
    divider: true,
  },
  {
    id: "precision",
    title: "Calibrate a shifted sensor",
    level: "Basics",
    goal: "Correct the declared 0.025 m sensor offset and move the open hand above the block.",
    hint: "Subtract settings.sensorOffset from observed x values. The hand pose is encoder-derived.",
    kind: "reach",
    bias: 0.025,
  },
  {
    id: "sorting",
    title: "Complete both object goals",
    level: "Advanced",
    goal: "Place red and blue blocks on their matching pads. Preserve the first placement.",
    hint: "Finish and release one object before approaching the next. Check both final states.",
    kind: "place",
    divider: true,
    two: true,
  },
];
export function missionFor(id) {
  const mission = missions.find((row) => row.id === id);
  if (!mission) throw Error("Unknown robot mission");
  return mission;
}
const copy = (value) => structuredClone(value);
const distance = (a, b) => Math.hypot(...a.map((v, i) => v - b[i]));
export function resetWorld(id, seed = 1) {
  const mission = missionFor(id);
  if (!Number.isInteger(seed) || seed < 1 || seed > 99)
    throw Error("Scene seed must be 1–99");
  let value = seed;
  const random = () => {
    value = (value * 1664525 + 1013904223) >>> 0;
    return value / 4294967296;
  };
  const y = (random() - 0.5) * 0.1,
    x = (random() - 0.5) * 0.07;
  const blocks = { red: [-0.19 + x, -0.1 + y, 0.025] };
  const goals = { red: [0.19 - x, -0.1 - y, mission.shelf ? 0.1 : 0] };
  if (mission.two) {
    blocks.blue = [-0.2 - x, 0.13 - y, 0.025];
    goals.blue = [0.2 + x, 0.13 + y, 0];
  }
  const obstacles = [];
  if (mission.divider)
    obstacles.push({
      id: "divider",
      min: [-0.015, -0.26, 0],
      max: [0.015, 0.26, 0.12],
    });
  if (mission.shelf) {
    const [a, b] = goals.red;
    obstacles.push({
      id: "shelf",
      min: [a - 0.065, b - 0.065, 0],
      max: [a + 0.065, b + 0.065, 0.1],
    });
  }
  return {
    mission: id,
    seed,
    pose: [-0.3, 0, 0.23],
    grip: 0,
    held: null,
    blocks,
    goals,
    obstacles,
    events: [],
    error: null,
    travel: 0,
    ticks: 0,
    moves: 0,
  };
}
export function observationFor(world) {
  const result = copy({
    pose: world.pose,
    grip: world.grip,
    held: world.held,
    blocks: world.blocks,
    goals: world.goals,
  });
  const bias = missionFor(world.mission).bias || 0;
  for (const p of [
    ...Object.values(result.blocks),
    ...Object.values(result.goals),
  ])
    p[0] += bias;
  return result;
}
export function settingsFor(id) {
  return {
    frame: "table",
    units: "metres",
    blockSize: 0.05,
    sensorOffset: missionFor(id).bias || 0,
    moveBudget: 24,
  };
}
function supportAt(world, p) {
  return Math.max(
    0,
    ...world.obstacles
      .filter(
        (o) =>
          o.id === "shelf" &&
          p[0] - 0.025 >= o.min[0] &&
          p[0] + 0.025 <= o.max[0] &&
          p[1] - 0.025 >= o.min[1] &&
          p[1] + 0.025 <= o.max[1],
      )
      .map((o) => o.max[2]),
  );
}
export function gradeWorld(world) {
  const mission = missionFor(world.mission),
    checks = [];
  if (mission.kind === "reach") {
    const p = world.blocks.red;
    checks.push({
      label: "Open hand above the red block",
      pass:
        world.grip === 0 &&
        distance(world.pose, [p[0], p[1], p[2] + 0.12]) <= 0.012,
    });
  } else if (mission.kind === "grasp")
    checks.push({
      label: "Red block held above 0.14 m",
      pass: world.held === "red" && world.blocks.red[2] >= 0.14,
    });
  else {
    for (const [id, g] of Object.entries(world.goals)) {
      const p = world.blocks[id];
      checks.push({
        label: `${id} block supported on its pad`,
        pass:
          Math.hypot(p[0] - g[0], p[1] - g[1]) <= 0.025 &&
          Math.abs(p[2] - (g[2] + 0.025)) <= 0.008,
      });
    }
    checks.push({
      label: "Hand released the objects",
      pass: world.held === null && world.grip === 0,
    });
  }
  checks.push({
    label: "No collision or dropped block",
    pass: world.error === null,
  });
  return { success: checks.every((c) => c.pass), checks };
}
/** Sweep the hand and carried block in <=4 mm increments. Arm-link collision/dynamics are excluded. */
export function applyMove(current, action) {
  if (
    !Array.isArray(action) ||
    action.length !== 4 ||
    !action.every(Number.isFinite) ||
    ![0, 1].includes(action[3])
  )
    throw Error(
      "Return [x, y, z, grip], with finite metres and grip 0 or 1; or null to stop.",
    );
  const [x, y, z, grip] = action;
  if (Math.abs(x) > 0.37 || Math.abs(y) > 0.25 || z < 0.025 || z > 0.38)
    throw Error(
      "Pose outside workspace: x ±0.37, y ±0.25, z 0.025–0.38 metres.",
    );
  if (current.error) throw Error("Reset after a collision or drop.");
  if (current.moves >= 24) throw Error("24-move budget reached.");
  const world = copy(current),
    start = [...world.pose],
    target = [x, y, z],
    frames = [];
  const count = Math.max(1, Math.ceil(distance(start, target) / 0.004));
  world.moves++;
  for (let i = 1; i <= count; i++) {
    const p = start.map((v, a) => v + ((target[a] - v) * i) / count),
      radius = world.held ? 0.025 : 0.012;
    const hit = world.obstacles.find(
      (o) =>
        p[0] + radius > o.min[0] + 1e-6 &&
        p[0] - radius < o.max[0] - 1e-6 &&
        p[1] + radius > o.min[1] + 1e-6 &&
        p[1] - radius < o.max[1] - 1e-6 &&
        p[2] - radius < o.max[2] - 1e-6,
    );
    const other = Object.entries(world.blocks).find(
      ([id, b]) =>
        id !== world.held &&
        Math.hypot(p[0] - b[0], p[1] - b[1]) < 0.043 &&
        p[2] < b[2] - 0.015,
    );
    world.travel += distance(world.pose, p);
    world.pose = p;
    world.ticks++;
    if (world.held) world.blocks[world.held] = [...p];
    if (hit || other) {
      world.error = hit
        ? `Collision with ${hit.id}. Raise before crossing.`
        : "Hand moved through a block.";
      world.events.push(world.error);
    }
    if (i % 8 === 0 || i === count || world.error) frames.push(copy(world));
    if (world.error) return { world, frames };
  }
  if (grip !== world.grip) {
    world.grip = grip;
    if (grip === 1) {
      const item = Object.entries(world.blocks).find(
        ([, p]) => distance(p, world.pose) <= 0.016,
      );
      if (item) {
        world.held = item[0];
        world.blocks[item[0]] = [...world.pose];
        world.events.push(`Grasped ${item[0]}`);
      } else world.events.push("Closed on empty space");
    } else if (world.held) {
      const p = world.blocks[world.held],
        support = supportAt(world, p);
      if (p[2] - 0.025 > support + 0.012) {
        world.error = "Dropped block: lower to its support before releasing.";
        world.events.push(world.error);
      }
      p[2] = support + 0.025;
      world.events.push(`Released ${world.held}`);
      world.held = null;
    }
  }
  frames.push(copy(world));
  return { world, frames };
}
export function referenceCode(id) {
  const mission = missionFor(id);
  if (mission.kind === "reach")
    return `const p = [...observation.blocks.red];\np[0] -= settings.sensorOffset;\nreturn history.length ? null : [p[0], p[1], p[2] + 0.12, 0];`;
  const ids = mission.two ? ["red", "blue"] : ["red"];
  return `// Each decision returns one Cartesian pose, in metres.\nconst first = history[0]?.observation ?? observation;\nconst moves = [];\nconst carry = 0.22;\nfor (const id of ${JSON.stringify(ids)}) {\n  const p = [...first.blocks[id]];\n  const g = [...first.goals[id]];\n  p[0] -= settings.sensorOffset;\n  g[0] -= settings.sensorOffset;\n  moves.push(\n    [p[0], p[1], carry, 0], // approach above\n    [p[0], p[1], p[2], 0], // lower, open\n    [p[0], p[1], p[2], 1], // close around block\n    [p[0], p[1], carry, 1], // lift before moving\n${mission.kind === "grasp" ? "" : `    [g[0], g[1], carry, 1], // carry\n    [g[0], g[1], g[2] + settings.blockSize / 2, 1],\n    [g[0], g[1], g[2] + settings.blockSize / 2, 0],\n    [g[0], g[1], carry, 0], // retract\n`}  );\n}\nreturn moves[history.length] ?? null;`;
}
export function starterCode(id) {
  if (id === "reach")
    return "// Aim above the red block. This starter stops short.\nreturn history.length ? null : [-0.30, 0, 0.23, 0];";
  let code = referenceCode(id);
  if (id === "grasp")
    return code.replace("[p[0], p[1], p[2], 1]", "[p[0], p[1], p[2], 0]");
  if (id === "clearance" || id === "shelf")
    return code.replace("const carry = 0.22", "const carry = 0.08");
  if (id === "variation")
    return code.replace(
      "const p = [...first.blocks[id]]",
      "const p = [-0.19, -0.10, 0.025]",
    );
  if (id === "precision")
    return code.replace(
      "p[0] -= settings.sensorOffset;",
      "// TODO: correct the block x reading.",
    );
  if (id === "sorting") return code.replace('["red","blue"]', '["red"]');
  return code.replace("g[2] + settings.blockSize / 2, 0", "carry, 0");
}
export async function runMission(id, seed, decide, onFrame, signal) {
  let world = resetWorld(id, seed);
  const history = [],
    frames = [copy(world)],
    actions = [];
  const emit = async (frame) => {
    frames.push(frame);
    if (onFrame) await onFrame(copy(frame));
    signal?.throwIfAborted();
  };
  for (let i = 0; i < 24; i++) {
    signal?.throwIfAborted();
    const observation = observationFor(world),
      action = await decide(copy(observation), copy(history), settingsFor(id));
    signal?.throwIfAborted();
    if (action === null) break;
    const next = applyMove(world, action);
    history.push({ observation, action: copy(action) });
    actions.push(copy(action));
    world = next.world;
    for (const frame of next.frames) await emit(frame);
    if (world.error) break;
  }
  return {
    schema: "embodied-ai-robot-trial-v1",
    mission: id,
    seed,
    actions,
    frames,
    world,
    ...gradeWorld(world),
  };
}
