/** Deterministic waypoint and velocity-control teaching worlds. No network, DOM or policy-owned grading. */
// Dynamic missions use the same host-owned trial and replay protocol as the
// waypoint lessons. One decision lasts 100 ms, divided into ten physics steps.
const DT = 0.1,
  SUBSTEPS = 10,
  HALF = 0.025,
  GRAVITY = 9.81;
const clamp = (x, lo, hi) => Math.max(lo, Math.min(hi, x));
const zero = () => [0, 0, 0];
const speed = (v) => Math.hypot(...v);
const dynamicMissions = [
  {
    id: "braking",
    title: "Brake at the marker",
    level: "Intermediate",
    kind: "reach",
    dynamic: true,
    budget: 50,
    goal: "Write a velocity controller. Hold the open hand within 8 mm of the marker at less than 0.015 m/s for 0.4 seconds.",
    hint: "Use the difference between the target and hand positions. Reduce speed as the error shrinks and damp the motion using observation.velocity.",
  },
  {
    id: "conveyor",
    title: "Catch a moving part",
    level: "Intermediate",
    kind: "place",
    dynamic: true,
    belt: true,
    budget: 100,
    goal: "Estimate belt velocity from two observations. Match the part’s motion, close, transport and release it gently on the pad.",
    hint: "Estimate vy from successive block positions divided by settings.dt. Add it to your correction while approaching. Lift before crossing the belt edge.",
  },
  {
    id: "gates",
    title: "Route through two gates",
    level: "Advanced",
    kind: "place",
    dynamic: true,
    gates: true,
    budget: 160,
    goal: "Carry the cube through two offset openings to a raised shelf. The barriers are higher than the hand can reach. Each seed changes the route.",
    hint: "Read observation.obstacles. For each gate find the midpoint between the lower wall’s max[1] and the upper wall’s min[1]. Pass straight through with clearance on both sides.",
  },
  {
    id: "freight",
    title: "Deliver fragile cargo",
    level: "Advanced",
    kind: "place",
    dynamic: true,
    belt: true,
    gates: true,
    fragile: true,
    budget: 180,
    goal: "Intercept a moving carton, navigate both gates and unload on the shelf. Choose a squeeze force that prevents slip without crushing the carton.",
    hint: "Start at mass × gravity / (2 × friction) per finger. Leave headroom for lift acceleration and limit changes in velocity. Brake before releasing.",
  },
];
function dynamicWorld(mission, seed, random) {
  random(); // Skip the correlated first draw of adjacent seeds.
  const side = random() < 0.5 ? -1 : 1;
  const beltSpeed = mission.belt ? side * (0.055 + random() * 0.046) : 0;
  const p = [
    -0.26 + random() * 0.05,
    mission.belt ? -side * (0.14 + random() * 0.04) : random() * 0.32 - 0.16,
    HALF,
  ];
  const g = [
    0.215 + random() * 0.045,
    random() * 0.32 - 0.16,
    mission.gates ? 0.075 : 0,
  ];
  const obstacles = [];
  if (mission.gates) {
    const direction = random() < 0.5 ? -1 : 1;
    for (const [i, x] of [-0.09, 0.09].entries()) {
      const y = (i ? -1 : 1) * direction * (0.065 + 0.08 * random());
      const gap = 0.053 + 0.02 * random();
      obstacles.push(
        {
          id: "gate-" + (i + 1) + "-low",
          min: [x - 0.013, -0.3, 0],
          max: [x + 0.013, y - gap, 0.32],
        },
        {
          id: "gate-" + (i + 1) + "-high",
          min: [x - 0.013, y + gap, 0],
          max: [x + 0.013, 0.3, 0.32],
        },
      );
    }
    obstacles.push({
      id: "shelf",
      min: [g[0] - 0.071, g[1] - 0.071, 0],
      max: [g[0] + 0.071, g[1] + 0.071, g[2]],
    });
  }
  const mass = 0.14 + random() * 0.18,
    friction = 0.32 + random() * 0.29;
  return {
    mission: mission.id,
    seed,
    pose: [-0.31, 0, 0.205],
    grip: 0,
    held: null,
    blocks: { red: p },
    goals: { red: g },
    obstacles,
    events: [],
    error: null,
    travel: 0,
    ticks: 0,
    moves: 0,
    motion: {
      time: 0,
      velocity: zero(),
      acceleration: zero(),
      partVelocity: [0, beltSpeed, 0],
      beltSpeed,
      onBelt: !!mission.belt,
      settled: 0,
      released: false,
      force: 0,
      required: 0,
      peakSpeed: 0,
      peakImpact: 0,
      misses: 0,
      load: mission.fragile
        ? { mass, friction, limit: (1.14 * mass * GRAVITY) / (2 * friction) }
        : null,
    },
  };
}
function dynamicObservation(world) {
  const m = world.motion;
  return {
    time: m.time,
    velocity: m.velocity,
    obstacles: world.obstacles,
    load: m.load,
    force: m.force,
    settled: m.settled,
    released: m.released,
  };
}
function dynamicSettings(mission) {
  return {
    frame: "table",
    units: "metres",
    blockSize: 2 * HALF,
    dt: DT,
    maxSpeed: 0.32,
    maxAccel: 1.55,
    gravity: GRAVITY,
    moveBudget: mission.budget,
    min: [-0.37, -0.25, 0.025],
    max: [0.32, 0.25, 0.255],
    control: "velocity",
  };
}
function dynamicGrade(w) {
  const m = w.motion,
    checks =
      missionFor(w.mission).kind === "reach"
        ? [
            {
              label: "Hold marker for four consecutive samples",
              pass: m.settled >= 4,
            },
          ]
        : [
            {
              label: "Release on target with full support",
              pass:
                m.released &&
                !w.held &&
                !w.grip &&
                distance(w.blocks.red, [
                  w.goals.red[0],
                  w.goals.red[1],
                  w.goals.red[2] + HALF,
                ]) <= 0.025 &&
                supportAt(w, w.blocks.red) === w.goals.red[2],
            },
            { label: "Settled for 0.4 s after release", pass: m.settled >= 4 },
          ];
  checks.push({ label: "Within limits and time budget", pass: !w.error });
  return { success: checks.every((c) => c.pass), checks };
}
function note(w, message) {
  w.events.push(w.motion.time.toFixed(2) + " s · " + message);
}
function fail(w, message) {
  w.error = message;
  note(w, message);
}
// Symmetric two-finger pinch, closing along y. The weaker contact must
// support half the tangential load. The stronger one must stay below limit.
function checkPinch(w) {
  const {
    load,
    acceleration: [ax, ay, az],
    force,
  } = w.motion;
  if (!load) return;
  const imbalance = (load.mass * Math.abs(ay)) / 2;
  const required =
    (load.mass * Math.hypot(ax, GRAVITY + az)) / (2 * load.friction) +
    imbalance;
  w.motion.required = required;
  if (force + imbalance > load.limit)
    fail(w, "Crushed carton. Reduce squeeze or sideways acceleration.");
  else if (force < required)
    fail(w, "Grip slipped. Increase squeeze or reduce acceleration.");
}
function advancePart(w, h) {
  const m = w.motion,
    p = w.blocks.red,
    v = m.partVelocity;
  if (w.held) {
    w.blocks.red = [...w.pose];
    m.partVelocity = [...m.velocity];
    return;
  }
  if (m.onBelt) {
    p[1] += m.beltSpeed * h;
    if (Math.abs(p[1]) > 0.25)
      fail(w, "Part left the conveyor. Intercept earlier.");
    return;
  }
  // A released cube inherits hand velocity. Gravity and sliding friction
  // act until it settles. A hard landing terminates the trial.
  if (!m.released) return;
  p[0] += v[0] * h;
  p[1] += v[1] * h;
  const floor = supportAt(w, p) + HALF;
  if (p[2] > floor + 1e-9 || v[2] > 0) {
    p[2] += v[2] * h - (GRAVITY * h * h) / 2;
    v[2] -= GRAVITY * h;
  }
  if (p[2] <= floor + 1e-9 && v[2] <= 0) {
    const impact = Math.sqrt(
      Math.max(0, v[2] ** 2 - 2 * GRAVITY * Math.max(0, floor - p[2])),
    );
    m.peakImpact = Math.max(m.peakImpact, impact);
    p[2] = floor;
    v[2] = 0;
    if (impact > 0.45) fail(w, "Hard landing. Release closer to the support.");
    const drag = Math.max(
      0,
      1 - (0.32 * GRAVITY * h) / Math.max(1e-9, Math.hypot(v[0], v[1])),
    );
    v[0] *= drag;
    v[1] *= drag;
  }
  if (Math.abs(p[0]) > 0.375 || Math.abs(p[1]) > 0.275)
    fail(w, "Part left the table.");
}
function setGrip(w, grip, force) {
  const m = w.motion;
  if (grip && !w.grip) {
    const dv = distance(m.velocity, m.partVelocity);
    if (distance(w.pose, w.blocks.red) <= 0.013 && dv <= 0.065) {
      w.held = "red";
      m.onBelt = false;
      m.released = false;
      m.settled = 0;
      w.blocks.red = [...w.pose];
      m.partVelocity = [...m.velocity];
      note(w, "Captured part");
      // Acquisition is at the end of this sample, before the next acceleration.
      if (m.load) {
        const previous = m.acceleration;
        m.acceleration = zero();
        m.force = force;
        checkPinch(w);
        m.acceleration = previous;
      }
    } else {
      m.misses++;
      note(
        w,
        dv > 0.065
          ? "Miss · relative speed too high"
          : "Miss · outside 13 mm capture radius",
      );
    }
  } else if (!grip && w.held) {
    w.held = null;
    m.released = true;
    m.required = 0;
    note(w, "Released part");
  }
  w.grip = grip;
  m.force = grip ? force : 0;
}
function dynamicStep(current, action) {
  const mission = missionFor(current.mission),
    s = dynamicSettings(mission);
  if (
    !Array.isArray(action) ||
    action.length !== (mission.fragile ? 5 : 4) ||
    !Array.from(action).every(Number.isFinite) ||
    ![0, 1].includes(action[3]) ||
    (mission.fragile && (action[4] < 0 || action[4] > 20))
  )
    throw Error(
      mission.fragile
        ? "Return [vx, vy, vz, grip, newtons] with finite speeds, grip 0 or 1 and 0–20 N."
        : "Return [vx, vy, vz, grip] with finite speeds and grip 0 or 1.",
    );
  if (current.error || current.moves >= s.moveBudget)
    throw Error("Trial ended. Reset to continue.");
  if (mission.kind === "reach" && action[3] !== 0)
    throw Error("Keep the hand open for this tracking exercise.");
  const w = copy(current),
    m = w.motion,
    frames = [],
    h = DT / SUBSTEPS;
  const [, , , grip, force = 0] = action;
  w.moves++;
  m.acceleration = m.velocity.map((v, i) =>
    clamp(
      (clamp(action[i], -s.maxSpeed, s.maxSpeed) - v) / DT,
      -s.maxAccel,
      s.maxAccel,
    ),
  );
  // A release opens at the end of this sample, so the previous squeeze
  // still supports the load during the final deceleration.
  if (w.held && grip) m.force = force;
  if (w.held) checkPinch(w);
  for (let k = 0; k < SUBSTEPS && !w.error; k++) {
    const old = w.pose;
    w.pose = old.map(
      (p, i) => p + m.velocity[i] * h + (m.acceleration[i] * h * h) / 2,
    );
    m.velocity = m.velocity.map((v, i) => v + m.acceleration[i] * h);
    m.peakSpeed = Math.max(m.peakSpeed, speed(m.velocity));
    w.ticks++;
    m.time = w.ticks * h;
    w.travel += distance(old, w.pose);
    advancePart(w, h);
    if (w.error) break;
    if (w.pose.some((p, i) => p < s.min[i] - 1e-9 || p > s.max[i] + 1e-9)) {
      fail(w, "Workspace limit. Brake before the boundary.");
      break;
    }
    const hit = w.obstacles.find(
      (o) =>
        overlaps(w.pose, w.held ? HALF : 0.012, o) ||
        (m.released && overlaps(w.blocks.red, HALF, o)),
    );
    if (hit)
      fail(
        w,
        "Contact with " + hit.id + ". Replan with clearance for the load.",
      );
  }
  if (!w.error) {
    setGrip(w, grip, force);
    const p = w.blocks.red;
    const stable =
      mission.kind === "reach"
        ? !w.grip &&
          distance(w.pose, [p[0], p[1], p[2] + 0.12]) <= 0.008 &&
          speed(m.velocity) < 0.015
        : m.released &&
          speed(m.partVelocity) < 0.003 &&
          Math.abs(p[2] - supportAt(w, p) - HALF) < 1e-8;
    m.settled = stable ? m.settled + 1 : 0;
    if (w.moves === s.moveBudget && !w.error && !dynamicGrade(w).success)
      fail(w, "Time budget exhausted. Inspect the last position and velocity.");
  }
  frames.push(copy(w));
  return { world: w, frames };
}
function overlaps(p, radius, o) {
  return p.every(
    (x, i) => x + radius > o.min[i] + 1e-6 && x - radius < o.max[i] - 1e-6,
  );
}

function dynamicStarter(mission) {
  if (mission.id === "braking")
    return `// Baseline: full speed until the first crossing.
// TODO: brake using pose AND velocity, control y and z,
// and keep sampling until the hold check passes.
const {pose, velocity, blocks} = observation;
const [x, y, z] = blocks.red;
const target = [x, y, z + 0.12];
const error = target.map((v, i) => v - pose[i]);
if (error[0] <= 0) return null;
return [settings.maxSpeed, 0, 0, 0];`;
  return `// Implement each phase, then compare traces across seeds.
const {pose, velocity, blocks, goals, held, grip,
       obstacles, released} = observation;
const dt = settings.dt;
const part = blocks.red, pad = goals.red;
const previous = history.at(-1)?.observation;

function drive(target, feed = [0,0,0]) {
  // TODO: damp tracking error and bound acceleration.
  return target.map((x,i) => 2 * (x - pose[i]) + feed[i]);
}

function route() {
  ${mission.gates ? "// TODO: compute entry and exit points from obstacle bounds." : "// TODO: lift, translate, then descend."}
  return [[pad[0], pad[1], pad[2] + 0.028]];
}

${mission.fragile ? "// TODO: compute safe squeeze using observation.load.\nconst force = 1;\n" : ""}if (released) return [0,0,0,0${mission.fragile ? ",0" : ""}];
if (!held) {
  ${mission.belt ? "// TODO: estimate motion from previous and predict capture." : "// TODO: close only inside the capture tolerance."}
  const vy = 0;
  if (history.length >= 12) return null;
  return [...drive(part, [0,vy,0]), 0${mission.fragile ? ",0" : ""}];
}
// TODO: follow the route using history, slow down and release.
return [...drive(route()[0]), 1${mission.fragile ? ",force" : ""}];`;
}
function dynamicReference(mission) {
  const force = mission.fragile ? ", force" : "";
  const off = mission.fragile ? ", 0" : "";
  const tracking = `${
    mission.id === "braking"
      ? "const {pose, velocity, blocks, settled} = observation;"
      : `const {pose, velocity, blocks, goals, held, grip,
       obstacles, released, settled} = observation;`
  }
const dt = settings.dt, p = blocks.red;
const norm = v => Math.hypot(...v);
const delta = (a,b) => a.map((x,i) => x-b[i]);
function drive(target, feed = [0,0,0]) {
  // Slow down near the target. Leave room to brake.
  const a = ${mission.fragile ? "0.55" : "settings.maxAccel"};
  return delta(target,pose).map((e,i) => {
    const u = velocity[i] - feed[i];
    const cap = Math.sqrt(0.9 * a * Math.abs(e));
    const v = Math.min(cap, Math.max(-cap, 4*e - 0.2*u));
    const dv = Math.min(a*dt, Math.max(-a*dt, v-u));
    return velocity[i] + dv;
  });
}`;
  if (mission.id === "braking")
    return (
      tracking +
      `
if (settled >= 4) return null;
return [...drive([p[0],p[1],p[2]+0.12]), 0];`
    );
  return (
    tracking +
    `
if (settled >= 4) return null;
if (released) return [0,0,0,0${off}];${
      mission.fragile
        ? `
// Leave margin for accelerating a fragile load.
const {mass, friction, limit} = observation.load;
const minimum = mass*settings.gravity/(2*friction);
const force = minimum + 0.72*(limit - minimum);`
        : ""
    }
if (!held) {
  ${
    mission.belt
      ? `// Estimate the belt speed from successive observations.
  const last = history.at(-1)?.observation;
  if (!last) return [0,0,0,0${off}];
  const vy = (p[1] - last.blocks.red[1])/dt;`
      : "const vy = 0;"
  }
  const feed = [0,vy,0];
  const target = [p[0],p[1],0.028];
  const close = !grip && norm(delta(target,pose)) < 0.007
    && norm(delta(velocity,feed)) < 0.035;
  return [...drive(target,feed), close ? 1 : 0${force}];
}

// Reconstruct the pickup and the waypoints already reached.
const past = history.map(h=>h.observation).filter(o=>o.held);
const pick = past[0]?.pose ?? pose;
const high = 0.15, g = goals.red;
const route = [[pick[0],pick[1],high]];${
      mission.gates
        ? `
for (const n of [1,2]) {
  const wall = end => obstacles.find(o=>o.id==="gate-"+n+"-"+end);
  const low = wall("low"), upper = wall("high");
  const mid = (low.max[1]+upper.min[1])/2;
  route.push([low.min[0]-0.045,mid,high],
             [low.max[0]+0.045,mid,high]);
}`
        : ""
    }
route.push([g[0],g[1],high], [g[0],g[1],g[2]+0.028]);
for (const target of route) {
  const near = o => norm(delta(target,o.pose)) < 0.004
    && norm(o.velocity) < 0.025;
  if (!near(observation) && !past.some(near))
    return [...drive(target),1${force}];
}
return [0,0,0,0${off}];`
  );
}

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
  ...dynamicMissions,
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
  if (mission.dynamic) return dynamicWorld(mission, seed, random);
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
    ...(world.motion ? dynamicObservation(world) : {}),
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
  const mission = missionFor(id);
  if (mission.dynamic) return dynamicSettings(mission);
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
  if (world.motion) return dynamicGrade(world);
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
  if (current.motion) return dynamicStep(current, action);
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
  if (mission.dynamic) return dynamicReference(mission);
  if (mission.kind === "reach")
    return `const p = [...observation.blocks.red];\np[0] -= settings.sensorOffset;\nreturn history.length ? null : [p[0], p[1], p[2] + 0.12, 0];`;
  const ids = mission.two ? ["red", "blue"] : ["red"];
  return `// Each decision returns one Cartesian pose, in metres.\nconst first = history[0]?.observation ?? observation;\nconst moves = [];\nconst carry = 0.22;\nfor (const id of ${JSON.stringify(ids)}) {\n  const p = [...first.blocks[id]];\n  const g = [...first.goals[id]];\n  p[0] -= settings.sensorOffset;\n  g[0] -= settings.sensorOffset;\n  moves.push(\n    [p[0], p[1], carry, 0], // approach above\n    [p[0], p[1], p[2], 0], // lower, open\n    [p[0], p[1], p[2], 1], // close around block\n    [p[0], p[1], carry, 1], // lift before moving\n${mission.kind === "grasp" ? "" : `    [g[0], g[1], carry, 1], // carry\n    [g[0], g[1], g[2] + settings.blockSize / 2, 1],\n    [g[0], g[1], g[2] + settings.blockSize / 2, 0],\n    [g[0], g[1], carry, 0], // retract\n`}  );\n}\nreturn moves[history.length] ?? null;`;
}
export function starterCode(id) {
  if (missionFor(id).dynamic) return dynamicStarter(missionFor(id));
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
  const { moveBudget } = settingsFor(id);
  for (let i = 0; i < moveBudget; i++) {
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
    if (world.error || (world.motion && gradeWorld(world).success)) break;
  }
  return {
    schema: world.motion
      ? "embodied-ai-robot-trial-v2"
      : "embodied-ai-robot-trial-v1",
    mission: id,
    seed,
    actions,
    frames,
    world,
    ...gradeWorld(world),
  };
}
