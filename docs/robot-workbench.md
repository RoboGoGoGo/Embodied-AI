# Robot workbench: teaching contract

The learning environment uses a generic articulated-arm visualization and deterministic Cartesian models for waypoint and velocity control. It is authored for the courses; no BrowserFun code or assets are copied. BrowserFun’s robot courses informed the teaching pattern: a concrete goal, visible state, an intentionally incomplete starter and fast feedback.

## Missions 1–8 · waypoint control

Eight missions progress through reach, grasp/lift, supported release, divider clearance, shelf placement, scene variation, declared sensor calibration and two-object completion. Reset uses an integer seed 1–99. Checks use declared seeds 1, 17 and 43; these are transparent curriculum checks, not a secret test set or a generalization benchmark.

`decide(observation, history, settings)` returns `[x, y, z, grip]` or null. Poses use metres in the table frame, table top z=0; grip is 0/1. Each waypoint executes a straight line, swept at increments no larger than 4 mm. Grip changes at the waypoint endpoint. There are at most 24 waypoints. Readings expose hand encoders, object/goal coordinates and held-object state; the calibration mission adds a documented x offset to object/goal readings only.

The host owns the world and final-state checks. Policies receive copies and cannot grade themselves. A grasp needs an open-to-closed transition within 16 mm of the block centre. Carried blocks have a 25 mm half-size. Releasing too far above the support is a drop and fails the trial. Shelf support requires the full footprint. Goals check actual final positions, support height and released hand, with independent collision/drop status.

## Missions 9–12 · feedback control

The policy commands [vx, vy, vz, grip] every 0.1 seconds. The simulation limits each velocity component to ±0.32 m/s and changes each by at most 0.155 m/s per decision. It integrates constant acceleration over ten 10 ms substeps. Positions use metres. The open hand has a 12 mm collision half-width. The carried cube has a 25 mm half-width. Gate openings vary by seed, and the shelf must support the full cube footprint.

- **Brake at the marker** requires four consecutive samples inside an 8 mm ball with speed below 0.015 m/s. The target is 0.12 m above the cube. The hand stays open.
- **Catch a moving part** varies the signed conveyor speed. The policy can estimate velocity from observed positions. Grasp requires a closing edge within 13 mm and at most 0.065 m/s relative speed. A miss requires reopening. The part leaves the belt at |y| above 0.25 m.
- **Route through two gates** changes gap positions and widths. A waypoint above the barriers would exceed the hand workspace. Plan the entire crossing including the carried volume.
- **Deliver fragile cargo** combines both problems with a fifth action component for squeeze per finger in newtons. The observation supplies mass m, friction coefficient μ and a per-contact crush limit. For a pinch along y, the two normal forces differ from commanded squeeze by ±m|ay|/2. We require each contact to support half the tangential load. Minimum squeeze is m hypot(ax, 9.81 + az)/(2μ) + m|ay|/2. Maximum squeeze is the crush limit minus m|ay|/2. A closed grip uses the requested force during motion. An opening command retains the previous force until the endpoint.

Released objects inherit hand velocity. The model applies gravity, inelastic landing and sliding friction with coefficient 0.32. Vertical impacts above 0.45 m/s fail. The cube must be released within 25 mm of the target and rest for four samples below 0.003 m/s. Return zero velocities while waiting. Returning null ends the trial immediately. The time budgets are 5, 10, 16 and 18 simulated seconds respectively.

## Limits

The arm illustrates the hand pose. The first eight missions use geometric sweeps. The four velocity missions approximate a Cartesian actuator, a translating cube without rotation and a symmetric pinch. Slip, crushing and wall contact end the trial. Joint dynamics, link contact, camera inference and deformation are outside the model. The reference controllers are hand-written. Seed checks measure behavior in these authored scenes only.

## Evidence and publication

Exports retain schema, mission, seed, exact code, actions, frames, events and final-state checks. The website adds the source commit. Saving progress means “passed these checks,” not mastery. Drafts stay on the current browser; no account or remote execution is required. Old coding-lab drafts keep their existing storage keys.

Primary teaching references reviewed 5 December 2026: [BrowserFun robot catalog](https://browserfun.com/tags/robots) and its public Python Robot Arms lessons. Existing Python control/learning labs retain their own independently tested behavior. Paper Reading selects November–December 2026 preprints; none of these browser missions is advertised as a paper reproduction.
