# Robot workbench: teaching contract

The learning environment uses a generic articulated-arm visualization and a deterministic Cartesian model, not a qualified Panda or native dynamics simulator. It is authored for the courses; no BrowserFun code or assets are copied. BrowserFun’s robot courses informed the teaching pattern: a concrete goal, visible state, an intentionally incomplete starter and fast feedback.

## Scene and actions

Eight missions progress through reach, grasp/lift, supported release, divider clearance, shelf placement, scene variation, declared sensor calibration and two-object completion. Reset uses an integer seed 1–99. Checks use declared seeds 1, 17 and 43; these are transparent curriculum checks, not a secret test set or a generalization benchmark.

`decide(observation, history, settings)` returns `[x, y, z, grip]` or null. Poses use metres in the table frame, table top z=0; grip is 0/1. Each waypoint executes a straight line, swept at increments no larger than 4 mm. Grip changes at the waypoint endpoint. There are at most 24 waypoints. Readings expose hand encoders, object/goal coordinates and held-object state; the calibration mission adds a documented x offset to object/goal readings only.

The host owns the world and final-state checks. Policies receive copies and cannot grade themselves. A grasp needs an open-to-closed transition within 16 mm of the block centre. Carried blocks have a 25 mm half-size. Releasing too far above the support is a drop and fails the trial. Shelf support requires the full footprint. Goals check actual final positions, support height and released hand, with independent collision/drop status.

## Limits

The environment does not model joint limits, arm-link collisions, force, torque, rigid-body dynamics, friction, slip or visual perception. The arm drawing is explanatory; the hand/carried-block sweep is the modeled geometry. No learning is performed by the environment. A reference program is a hand-written solution. For native physics or policy training, use the separate RoboScenario, RoboGoGoGo and RoboPolicy interfaces and evaluate them independently.

## Evidence and publication

Exports retain schema, mission, seed, exact code, actions, frames, events and final-state checks. The website adds the source commit. Saving progress means “passed these checks,” not mastery. Drafts stay on the current browser; no account or remote execution is required. Old coding-lab drafts keep their existing storage keys.

Primary teaching references reviewed 5 December 2026: [BrowserFun robot catalog](https://browserfun.com/tags/robots) and its public Python Robot Arms lessons. Existing Python control/learning labs retain their own independently tested behavior. Paper Reading selects November–December 2026 preprints; none of these browser missions is advertised as a paper reproduction.
