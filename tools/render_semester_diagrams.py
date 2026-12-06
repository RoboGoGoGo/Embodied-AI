"""Render exact semester figures and retain the executed CPU reference data.
Optional dependency: tools/requirements-figures.txt. No website/runtime dependency.
"""

from pathlib import Path
import hashlib, json, math, sys, textwrap
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "labs"))
import semester

OUT = ROOT / "assets/intermediate/diagrams"
OUT.mkdir(parents=True, exist_ok=True)
schedule = json.loads((ROOT / "docs/semester-course.json").read_text())
results = {str(week): semester.reference(week) for week in range(1, 17)}
data = {
    "schemaVersion": 1,
    "source": "labs/semester.py",
    "source_sha256": hashlib.sha256(
        (ROOT / "labs/semester.py").read_bytes()
    ).hexdigest(),
    "scope": "executed small CPU teaching models and authored numerical examples; not robot measurements",
    "weeks": results,
}
(OUT / "lab-results.json").write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
BLUE, INK, MUTED, AMBER = "#2563eb", "#152235", "#52718f", "#92400e"
plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 12,
        "text.color": INK,
        "axes.labelcolor": INK,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "savefig.facecolor": "white",
    }
)
records = []


def save(fig, n, kind):
    path = OUT / f"{n:02d}-{kind}.png"
    fig.savefig(
        path, dpi=200, metadata={"Software": "Matplotlib; authored semester figure"}
    )
    plt.close(fig)
    with Image.open(path) as image:
        image.convert("RGB").save(path, optimize=True)
    with Image.open(path) as image:
        w, h = image.size
    records.append(
        dict(
            file=path.name,
            week=n,
            kind=kind,
            description=schedule["weeks"][n - 1]["figures"][
                0 if kind == "mechanism" else 1
            ],
            width=w,
            height=h,
            bytes=path.stat().st_size,
            sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        )
    )


def flow(n, title, nodes, feedback=False):
    h = 1.9 + 1.65 * len(nodes)
    fig, ax = plt.subplots(figsize=(4.8, h * 0.48), dpi=200)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0)
    ax.set(xlim=(0, 10), ylim=(0, h))
    ax.axis("off")
    ax.text(
        5,
        h - 0.65,
        textwrap.fill(title, 34),
        ha="center",
        va="center",
        fontsize=14,
        fontweight="bold",
    )
    ys = []
    for i, node in enumerate(nodes):
        y = h - 2 - i * 1.65
        ys.append(y)
        ax.add_patch(
            Rectangle(
                (1.4, y - 0.57),
                7.5,
                1.14,
                facecolor="#edf3ff",
                edgecolor="#b7c9de",
                lw=1,
            )
        )
        ax.text(
            5.15,
            y,
            textwrap.fill(node, 32),
            ha="center",
            va="center",
            fontsize=12,
            linespacing=1.4,
        )
        if i:
            ax.annotate(
                "",
                xy=(5.15, y + 0.64),
                xytext=(5.15, ys[-2] - 0.64),
                arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.4),
            )
    if feedback:
        ax.plot(
            [1.3, 0.55, 0.55, 1.3], [ys[-1], ys[-1], ys[0], ys[0]], color=BLUE, lw=1.4
        )
        ax.annotate(
            "",
            xy=(1.3, ys[0]),
            xytext=(0.55, ys[0]),
            arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.4),
        )
    save(fig, n, "mechanism")


def plot(title, xlabel="", ylabel="", size=(4.8, 4.6)):
    fig, ax = plt.subplots(figsize=size, dpi=200)
    fig.subplots_adjust(left=0.19, right=0.94, bottom=0.28, top=0.81)
    ax.set_title(textwrap.fill(title, 35), fontsize=13, fontweight="bold", pad=17)
    ax.set_xlabel(xlabel, fontsize=12)
    ax.set_ylabel(ylabel, fontsize=12)
    ax.tick_params(labelsize=11)
    return fig, ax


flows = {
    1: (
        "Follow a command to its evidence",
        [
            "Measurement and timestamp",
            "Estimated object relation",
            "Policy selects action",
            "Controller requests motion",
            "Observe object outcome",
        ],
    ),
    2: (
        "Match the body to the task",
        [
            "Task region, tool and load",
            "Body and contact constraints",
            "Action meaning and units",
            "Controller and timing",
            "Check execution feasibility",
        ],
    ),
    3: (
        "Build a usable robot observation",
        [
            "Cameras, joints and contact",
            "Calibration and frame identity",
            "Capture times and missingness",
            "Causal aligned observation",
            "Estimate task-relevant state",
        ],
    ),
    4: (
        "Advance only after evidence",
        [
            "Check skill precondition",
            "Execute declared procedure",
            "Observe postcondition",
            "Advance, inspect or recover",
        ],
    ),
    5: (
        "Express one point in a new frame",
        [
            "Point in camera coordinates",
            "Rotate its displacement",
            "Add camera origin in table",
            "Point in table coordinates",
        ],
    ),
    6: (
        "Update what the reading supports",
        [
            "Prior information",
            "Observation likelihood model",
            "Condition on the new reading",
            "Normalized updated belief",
            "Choose action or seek information",
        ],
    ),
    7: (
        "Track a motion with feedback",
        [
            "Target minus observed position",
            "Gain times error",
            "Bound the velocity request",
            "Apply through a timestep",
            "Observe next position",
        ],
    ),
    8: (
        "Fit the action predictor",
        [
            "Record observation and command",
            "Split episodes and fit preprocessing",
            "Predict the teacher action",
            "Calculate loss and gradient",
            "Retain an updated weight",
        ],
    ),
    9: (
        "A tiny neural computation",
        [
            "Scalar feature x",
            "Hidden: tanh(w1*x + b1)",
            "Output: w2*hidden + b2",
            "Compare prediction with target",
            "Backpropagate through this graph",
        ],
    ),
    10: (
        "Define the interaction objective",
        [
            "Declared state or observation",
            "Policy selects action",
            "Environment transition",
            "Reward plus next observation",
            "Return under the chosen horizon",
        ],
    ),
    11: (
        "One temporal-difference update",
        [
            "Observe transition and terminal flag",
            "Target: r if terminal; else r + gamma*max next Q",
            "TD error: target minus old Q",
            "Update Q by alpha*error",
        ],
    ),
    12: (
        "Learn the action distribution",
        [
            "Sample a Gaussian action",
            "Observe one-step reward",
            "Score: (action - mean)/variance",
            "Subtract an action-independent baseline",
            "Update mean by ascent",
        ],
    ),
    13: (
        "Learn, predict and replan",
        [
            "Fit response from measured moves",
            "Predict candidate consequences",
            "Choose a constrained plan",
            "Execute the initial part",
            "Observe; replan or separately refit",
        ],
    ),
    14: (
        "A configuration is not an episode",
        [
            "Seed plus declared variation ranges",
            "Generate a configuration",
            "Execute in a declared backend",
            "Record observations and outcomes",
            "Preserve lineage and split",
        ],
    ),
    15: (
        "Build an interpretable comparison",
        [
            "Freeze candidate and protocol",
            "Retain all condition-level outcomes",
            "Report denominators and resources",
            "Use justified uncertainty analysis",
            "Inspect mechanism and limitations",
        ],
    ),
    16: (
        "Make the project reproducible",
        [
            "Preregister a falsifiable question",
            "Collect under declared budgets",
            "Retain exact candidates",
            "Evaluate without hidden updates",
            "Release outcomes, code and scope",
        ],
    ),
}
for n, (title, nodes) in flows.items():
    flow(n, title, nodes, feedback=n in (1, 7, 13))

# 1: capture/action ordering. Times are authored, not a device trace.
fig, ax = plot("Causal observation selection", "Time (s)", "")
ax.set(
    ylim=(-0.8, 1.8),
    yticks=[0, 1],
    yticklabels=["Image capture", "Action decision"],
    xlim=(0.9, 1.1),
)
fig.subplots_adjust(left=0.32)
ax.scatter([0.95, 1.05], [0, 0], s=65, color=BLUE)
ax.scatter([1.0], [1], s=80, marker="s", color=AMBER)
ax.axvline(1.0, color=MUTED, ls="--")
ax.text(0.95, 0.25, "0.95", ha="center", fontsize=11)
ax.text(1.05, 0.25, "1.05", ha="center", fontsize=11)
fig.text(
    0.5,
    0.06,
    "Only the earlier capture can be input\nto the 1.00 s decision.",
    ha="center",
    fontsize=12,
)
save(fig, 1, "example")

fig, ax = plot("An ideal two-link radial workspace", "x (m)", "y (m)")
ax.set_aspect("equal")
ax.add_patch(Circle((0, 0), 0.5, facecolor="#edf3ff", edgecolor=BLUE))
ax.add_patch(Circle((0, 0), 0.1, facecolor="white", edgecolor=BLUE, ls="--"))
ax.plot([0.6], [0], "x", color=AMBER, ms=10, mew=2)
ax.text(0.6, 0.14, "0.60 m", ha="center", fontsize=11)
ax.set(
    xlim=(-0.6, 0.78), ylim=(-0.6, 0.6), xticks=[-0.5, 0, 0.5], yticks=[-0.5, 0, 0.5]
)
fig.text(
    0.5,
    0.05,
    "Radius 0.10–0.50 m; orientation,\nlimits and obstacles may restrict it further.",
    ha="center",
    fontsize=11,
)
save(fig, 2, "example")

fig, ax = plot("Different depths, same image ray", "Depth Z (m)", "Horizontal X (m)")
ax.plot([0, 2.1], [0, 0.21], color=MUTED, ls="--")
ax.plot([1, 2], [0.1, 0.2], "o", color=BLUE, ms=8)
for z, x in [(1, 0.1), (2, 0.2)]:
    ax.annotate(
        f"({x:.2f}, {z:.1f}) m",
        xy=(z, x),
        xytext=(28, 18),
        textcoords="offset points",
        ha="right",
        fontsize=11,
    )
ax.set(xlim=(0, 2.3), ylim=(0, 0.26), xticks=[0, 1, 2])
fig.text(
    0.5,
    0.05,
    "X/Z = 0.10 for both points\nu = 360 pixels under the stated camera.",
    ha="center",
    fontsize=12,
)
save(fig, 3, "example")

fig, ax = plot("Positive vertical clearance needs margin", "", "Height (m)")
ax.add_patch(Rectangle((0.1, 0), 0.7, 0.12, facecolor="#d5dfea", edgecolor=MUTED))
ax.add_patch(Rectangle((1.2, 0.155), 0.7, 0.05, facecolor="#edf3ff", edgecolor=BLUE))
ax.axhline(0.12, color=MUTED, ls="--")
ax.set(
    ylim=(0, 0.24),
    xlim=(-0.1, 2.2),
    xticks=[0.45, 1.55],
    xticklabels=["Divider", "Carried block"],
)
ax.annotate(
    "0.035 m gap",
    xy=(1.2, 0.14),
    xytext=(0.15, 0.185),
    fontsize=11,
    arrowprops=dict(arrowstyle="-", color=AMBER),
    color=AMBER,
)
fig.text(
    0.5,
    0.05,
    "Centre = 0.18 m; block height = 0.05 m\nBottom = 0.155 m; divider = 0.12 m",
    ha="center",
    fontsize=11,
)
save(fig, 4, "example")

fig, ax = plot("Sum the two link vectors", "x (m)", "y (m)")
ax.plot([0, 0.3, 0.3], [0, 0, 0.2], "-o", color=BLUE, lw=3, ms=7)
ax.plot([0, 0.3], [0, 0.2], ls="--", color=MUTED)
ax.annotate(
    "Hand (0.30, 0.20)",
    xy=(0.3, 0.2),
    xytext=(0.04, 0.29),
    fontsize=11,
    arrowprops=dict(arrowstyle="-", color=BLUE),
)
ax.set_aspect("equal")
ax.set(
    xlim=(-0.04, 0.44),
    ylim=(-0.04, 0.35),
    xticks=[0, 0.2, 0.4],
    yticks=[0, 0.1, 0.2, 0.3],
)
fig.text(
    0.5, 0.06, "q1 = 0; q2 = pi/2\nLengths 0.30 m and 0.20 m", ha="center", fontsize=12
)
save(fig, 5, "example")

fig, ax = plot(
    "Fusion under independent errors", "Object position (m)", "Density (1/m)"
)
xs = [0.23 + i * 0.001 for i in range(181)]
est, var = semester.fuse(0.30, 0.0004, 0.34, 0.0016)
for mu, variance, label, style in [
    (0.3, 0.0004, "Sensor 1", "--"),
    (0.34, 0.0016, "Sensor 2", ":"),
    (est, var, "Combined", "-"),
]:
    density = [
        math.exp(-0.5 * (x - mu) ** 2 / variance) / math.sqrt(2 * math.pi * variance)
        for x in xs
    ]
    ax.plot(xs, density, ls=style, label=label)
ax.legend(fontsize=10, frameon=False)
ax.set_xticks([0.26, 0.30, 0.34, 0.38])
fig.text(
    0.5,
    0.055,
    "Combined mean 0.308 m; std 0.0179 m\nUnbiased, independent Gaussian errors assumed.",
    ha="center",
    fontsize=11,
)
save(fig, 6, "example")

fig, ax = plot("Executed bounded feedback traces", "Time (s)", "Position (m)")
for gain in [0.5, 2.0]:
    history = semester.control(gain)
    ax.plot(
        [0] + [(i + 1) * 0.1 for i in range(len(history))],
        [0] + [r["x_m"] for r in history],
        label=f"k = {gain:g} /s",
    )
ax.axhline(1, color=MUTED, ls="--", label="Target")
ax.legend(fontsize=10, frameon=False)
fig.text(
    0.5,
    0.055,
    "Position integrator; dt = 0.1 s\nVelocity limited to 0.5 m/s",
    ha="center",
    fontsize=12,
)
save(fig, 7, "example")

fig, ax = plot(
    "Actual linear-policy training", "Gradient updates", "Mean squared error"
)
history = results["8"]["training"]
ax.plot(
    range(len(history)),
    [max(r["loss"], 1e-18) for r in history],
    color=BLUE,
    marker="o",
    ms=3,
)
ax.set_yscale("log")
ax.set_xticks([0, 5, 10, 15, 20])
fig.text(
    0.5,
    0.05,
    "Authored scalar observation-action pairs\nLoss display floor: 1e-18\nNo image perception or physical rollout",
    ha="center",
    fontsize=10,
)
save(fig, 8, "example")

fig, ax = plot(
    "Actual one-hidden-unit fitting", "Gradient updates", "Mean squared error"
)
history = results["9"]["training"]
ax.plot(range(len(history)), [r["loss"] for r in history], color=BLUE)
ax.set_yscale("log")
fig.text(
    0.5,
    0.055,
    "One tanh unit; four trainable parameters\nInputs are authored scalar features.",
    ha="center",
    fontsize=12,
)
save(fig, 9, "example")

fig, ax = plot(
    "Contributions to the same return", "Reward index k", "Discounted contribution"
)
values = [0.9**k * r for k, r in enumerate([-1, -1, -1, 10])]
ax.bar(range(4), values, color=[MUTED] * 3 + [BLUE])
ax.axhline(0, color=INK, lw=0.8)
ax.set_xticks(range(4))
for k, v in enumerate(values):
    ax.text(k, v + (0.35 if v >= 0 else -0.8), f"{v:.2f}", ha="center", fontsize=11)
ax.set_ylim(-3, 9)
fig.text(
    0.5,
    0.05,
    "gamma = 0.9; total return = 4.58\nAuthored four-step reward sequence",
    ha="center",
    fontsize=12,
)
save(fig, 10, "example")

fig, ax = plot(
    "Executed tabular Q-learning",
    "Training transitions per seed",
    "Greedy reach success",
)
rows = results["11"]["results"]
x = [r["transitions_per_seed"] for r in rows]
y = [r["mean_success"] for r in rows]
sd = [r["seed_std"] for r in rows]
ax.plot(x, y, "o-", color=BLUE)
ax.fill_between(
    x,
    [max(0, m - s) for m, s in zip(y, sd)],
    [min(1, m + s) for m, s in zip(y, sd)],
    color=BLUE,
    alpha=0.15,
)
ax.set(ylim=(-0.04, 1.04), xticks=[0, 240, 600, 1200], yticks=[0, 0.5, 1])
fig.text(
    0.5,
    0.05,
    "8 training seeds; band = seed std\nFully observed finite teaching chain",
    ha="center",
    fontsize=12,
)
save(fig, 11, "example")

fig, ax = plot(
    "Executed Gaussian policy gradients",
    "Updates (64 samples each)",
    "Mean-action squared error",
)
pg = [semester.policy_gradient(seed) for seed in range(8)]
means = [sum(h[i]["mean_action_squared_error"] for h in pg) / 8 for i in range(101)]
std = [
    (sum((h[i]["mean_action_squared_error"] - means[i]) ** 2 for h in pg) / 8) ** 0.5
    for i in range(101)
]
ax.plot(range(101), means, color=BLUE)
ax.fill_between(
    range(101),
    [max(0, m - s) for m, s in zip(means, std)],
    [m + s for m, s in zip(means, std)],
    alpha=0.15,
    color=BLUE,
)
fig.text(
    0.5,
    0.05,
    "8 seeds; band = seed std\nOne-step unbounded teaching displacement",
    ha="center",
    fontsize=11,
)
save(fig, 12, "example")

fig, ax = plot(
    "Fit one response; test another", "Command (dimensionless)", "Travel (cm)"
)
pairs = results["13"]["fit_pairs"]
ax.plot([0, 1], [0, 14], color=BLUE, label="Fitted g = 14")
ax.scatter(
    [p[0] for p in pairs], [p[1] for p in pairs], color=BLUE, label="Fit measurements"
)
ax.scatter([0.75], [7.5], marker="x", s=80, color=AMBER, label="Changed g = 10")
ax.plot([0.75, 0.75], [7.5, 10.5], ls="--", color=AMBER)
ax.legend(fontsize=9, frameon=False)
fig.text(
    0.5,
    0.05,
    "At u = 0.75: predicted 10.5 cm\nChanged-condition observed travel 7.5 cm",
    ha="center",
    fontsize=11,
)
save(fig, 13, "example")

fig, ax = plot(
    "Fresh seeds within the same ranges", "Block x position (m)", "Divider height (m)"
)
for name, marker in [("development", "o"), ("heldout", "x")]:
    rows = results["14"][name]
    ax.scatter(
        [r["block_x_m"] for r in rows],
        [r["divider_height_m"] for r in rows],
        marker=marker,
        s=70,
        label=name,
    )
ax.set(xlim=(0.09, 0.31), ylim=(0.095, 0.145), xticks=[0.1, 0.2, 0.3])
ax.legend(fontsize=10, frameon=False)
fig.text(
    0.5,
    0.05,
    "Configured samples, not executed episodes\nNew seeds do not imply new physics or bodies.",
    ha="center",
    fontsize=11,
)
save(fig, 14, "example")

fig, ax = plot(
    "Limited evidence leaves uncertainty", "Success probability under trial model", ""
)
low, high = semester.wilson(5, 8)
ax.errorbar(
    [5 / 8],
    [0],
    xerr=[[5 / 8 - low], [high - 5 / 8]],
    fmt="o",
    color=BLUE,
    capsize=7,
    lw=2,
)
ax.set(xlim=(0, 1), ylim=(-0.6, 0.6), yticks=[], xticks=[0, 0.25, 0.5, 0.75, 1])
ax.text(0.625, 0.22, "Observed 5/8 = 0.625", ha="center", fontsize=12)
ax.text(0.5, -0.3, f"Wilson bounds: {low:.3f}–{high:.3f}", ha="center", fontsize=12)
fig.text(
    0.5,
    0.055,
    "Authored independent Bernoulli trials\nThis assumption must fit the actual protocol.",
    ha="center",
    fontsize=11,
)
save(fig, 15, "example")

fig, ax = plot("Executed capstone comparison", "", "Mean greedy success")
rows = results["16"]["comparison"]
values = [r["mean_success"] for r in rows]
ax.bar([0, 1], values, color=[MUTED, BLUE])
ax.set(
    ylim=(0, 1.2),
    xticks=[0, 1],
    xticklabels=["No Q updates", "Q updates"],
    yticks=[0, 0.5, 1],
)
for i, v in enumerate(values):
    ax.text(i, v + 0.07, f"{v:.0%}", ha="center", fontsize=13)
fig.text(
    0.5,
    0.04,
    "8 seeds; 1,200 transitions per candidate\nSame fully observed teaching chain",
    ha="center",
    fontsize=11,
)
save(fig, 16, "example")

# Preserve all PG seed traces, not only the representative seed in week 12.
data["policy_gradient_seeds"] = pg
(OUT / "lab-results.json").write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
(OUT / "figures.json").write_text(
    json.dumps(
        {
            "schemaVersion": 1,
            "generator": "tools/render_semester_diagrams.py",
            "matplotlib": matplotlib.__version__,
            "data": "lab-results.json",
            "data_sha256": hashlib.sha256(
                (OUT / "lab-results.json").read_bytes()
            ).hexdigest(),
            "figures": records,
        },
        indent=2,
    )
    + "\n"
)
print(
    "Rendered",
    len(records),
    "semester figures; executed records retained; total PNG bytes",
    sum(r["bytes"] for r in records),
)
