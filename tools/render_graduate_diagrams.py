"""Render 32 lossless graduate PNG figures from retained executed reference data.

Install tools/requirements-figures.txt. Generate source data with
CPU PyTorch: python tools/run_graduate_reference.py. Rendering does not need torch.
"""

from pathlib import Path
import hashlib
import json
import textwrap
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets/advanced/diagrams"
raw = (OUT / "lab-results.json").read_bytes()
data = json.loads(raw)
assert (
    data["source_sha256"]
    == hashlib.sha256((ROOT / "labs/graduate.py").read_bytes()).hexdigest()
), "Reference source changed; regenerate executed data first"
schedule = json.loads((ROOT / "docs/graduate-course.json").read_text())["weeks"]
plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 12,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.labelcolor": "#334155",
        "xtick.color": "#475569",
        "ytick.color": "#475569",
        "savefig.facecolor": "white",
    }
)
BLUE, AMBER, INK = "#2563eb", "#b45309", "#132236"
records = []


def save(fig, week, kind):
    p = OUT / f"{week:02d}-{kind}.png"
    fig.savefig(
        p, dpi=200, metadata={"Software": "Matplotlib; graduate teaching figure"}
    )
    plt.close(fig)
    with Image.open(p) as image:
        image.save(p, optimize=True)
        width, height = image.size
    records.append(
        {
            "week": week,
            "file": p.name,
            "width": width,
            "height": height,
            "bytes": p.stat().st_size,
            "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
            "description": schedule[week - 1]["figures"][
                0 if kind == "mechanism" else 1
            ],
        }
    )


def note(fig, text):
    fig.text(
        0.12, 0.035, textwrap.fill(text, 58), fontsize=10, color="#475569", va="bottom"
    )


for w in schedule:
    n = w["week"]
    r = data["weeks"][str(n)]["result"]
    fig, ax = plt.subplots(figsize=(5.2, 4.7))
    ax.axis("off")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    for i, label in enumerate(w["mechanism"]):
        y = 0.78 - i * 0.29
        box = FancyBboxPatch(
            (0.06, y - 0.1),
            0.88,
            0.20,
            boxstyle="round,pad=0.018",
            facecolor="#eff6ff" if i != 1 else "#fff7ed",
            edgecolor=BLUE if i != 1 else AMBER,
            linewidth=1.4,
        )
        ax.add_patch(box)
        ax.text(
            0.5,
            y,
            textwrap.fill(label, 30),
            ha="center",
            va="center",
            fontsize=14,
            color=INK,
        )
        if i < 2:
            ax.annotate(
                "",
                xy=(0.5, y - 0.17),
                xytext=(0.5, y - 0.12),
                arrowprops={"arrowstyle": "->", "lw": 1.8, "color": INK},
            )
    ax.text(
        0.5,
        1.01,
        f"Week {n} · mechanism",
        ha="center",
        fontsize=15,
        fontweight="bold",
        color=INK,
    )
    fig.subplots_adjust(left=0.08, right=0.92, bottom=0.15, top=0.9)
    note(
        fig,
        "Read with the lesson assumptions; this diagram is an authored explanation, not a robot measurement.",
    )
    save(fig, n, "mechanism")
    fig, ax = plt.subplots(figsize=(5.2, 4.7))
    fig.subplots_adjust(left=0.18, right=0.95, bottom=0.27, top=0.88)
    footer = "Executed CPU teaching reference; seed 0. No native robot result."
    if n == 1:
        ys = [0.5] + r["belief_trace"]
        ax.plot(range(len(ys)), ys, "o-", color=BLUE)
        ax.set(
            xlabel="Independent readings received",
            ylabel="Posterior P(hidden bit = 1)",
            ylim=(0, 1.05),
        )
        ax.set_xticks(range(len(ys)))
    elif n == 2:
        ys = r["filter"]
        ax.errorbar(
            range(1, 5),
            [p["mean"] for p in ys],
            yerr=[p["variance"] ** 0.5 for p in ys],
            fmt="o-",
            color=BLUE,
            capsize=4,
        )
        ax.set(xlabel="Filter update", ylabel="Estimated scalar position")
        footer = "Executed scalar filter; bars are posterior ±1 SD under its Gaussian model, not empirical coverage."
    elif n == 3:
        ys = r["bounded_execution"]
        ax.plot(range(len(ys)), ys, "o-", color=BLUE, markersize=3)
        ax.set(xlabel="Executed time step", ylabel="Scalar state error")
        footer = "Executed saturated LQR baseline; clipping is not a constrained-optimal MPC solution."
    elif n in (4, 9, 10, 11):
        curve = r["curve"]
        ax.plot([v[0] for v in curve], [max(v[1], 1e-12) for v in curve], color=BLUE)
        ax.set_yscale("log")
        ax.set(
            xlabel="Optimization update", ylabel="Reference training loss (log scale)"
        )
        if n == 11:
            ax.clear()
            ax.plot(
                r["nominal_trajectory"],
                "o-",
                label="gain 0.20",
                color=BLUE,
                markersize=3,
            )
            ax.plot(
                r["shifted_trajectory"],
                "s--",
                label="gain 0.06",
                color=AMBER,
                markersize=3,
            )
            ax.set(xlabel="Replanned execution step", ylabel="Observed scalar state")
            ax.legend(fontsize=10)
            footer = "Frozen learned latent model; executed nominal/shifted scalar dynamics, seed 0. One-step grid planner."
        elif n == 4:
            footer = f'Executed six-step cue training, seed 0. Final cue accuracy {r["final_cue_accuracy"]:.2f}; only two repeated patterns.'
        elif n == 9:
            footer = f'Executed synthetic flow training, seed 0; 40-step samples have MSE {r["sample_chunk_mse"]:.4f}. Not a diffusion benchmark.'
        else:
            footer = "Executed synthetic rank-one adapter training, seed 0; authored frozen features, no pretrained VLA. Loss floor 1e-12."
    elif n in (5, 6, 7, 8):
        curve = r["curve"]
        key = "transitions" if n in (5, 6) else "updates"
        xs = [0] + [p[key] for p in curve]
        ys = [r["before"]["return"]] + [p["return"] for p in curve]
        ax.plot(xs, ys, "o-", color=BLUE, markersize=4)
        ax.set(
            xlabel="Environment transitions" if n in (5, 6) else "Optimization updates",
            ylabel="Frozen-evaluation mean return",
        )
        footer = "Executed neural learner; one training seed, 128 same-dynamics evaluation resets. No confidence band."
    elif n == 12:
        ys = r["posterior"]
        ax.plot(range(1, 7), [p["variance"] for p in ys], "o-", color=BLUE)
        ax.set_yscale("log")
        ax.set(xlabel="Authored probe number", ylabel="Posterior gain variance")
        footer = "Executed scalar gain inference; first two probes 0.1, later probes 1.0. Probe selection is authored."
    elif n in (13, 14):
        names = list(r["controls"])
        x = range(len(names))
        source = [r["controls"][v]["source_mse"] for v in names]
        target = [r["controls"][v]["target_mse"] for v in names]
        ax.bar(
            [i - 0.17 for i in x], source, width=0.32, label="source error", color=AMBER
        )
        ax.bar(
            [i + 0.17 for i in x], target, width=0.32, label="target error", color=BLUE
        )
        ax.set_xticks(list(x), ["Target only", "Source replay"])
        ax.set(ylabel="Mean squared prediction error")
        ax.legend(fontsize=10)
        footer = "Executed context-conditioned regression, seed 0. Equal gradient steps; replay uses twice as many examples per step."
    elif n == 15:
        later = r["later_conditions"]
        x = range(len(later))
        ax.bar(
            [i - 0.17 for i in x],
            [v["fixed"] for v in later],
            width=0.32,
            label="fixed rate",
            color=AMBER,
        )
        ax.bar(
            [i + 0.17 for i in x],
            [v["selected"] for v in later],
            width=0.32,
            label="earlier-selected rate",
            color=BLUE,
        )
        ax.set_xticks(list(x), [f'Later gain {v["gain"]}' for v in later])
        ax.set(ylabel="Later-task fitted MSE")
        ax.legend(fontsize=10)
        footer = "Executed one-stage rate selection, seed 0; 90 earlier selection updates must also be counted. Not robot RSI."
    else:
        study = r["study"]
        x = range(len(study))
        ax.bar(
            [i - 0.17 for i in x],
            [p["before"]["return"] for p in study],
            width=0.32,
            label="initial actor",
            color=AMBER,
        )
        ax.bar(
            [i + 0.17 for i in x],
            [p["after"]["return"] for p in study],
            width=0.32,
            label="trained actor",
            color=BLUE,
        )
        ax.set_xticks(list(x), [f'Seed {p["seed"]}' for p in study])
        ax.set(ylabel="Frozen-evaluation mean return")
        ax.legend(fontsize=10)
        footer = "Three executed PPO training seeds; 128 same-dynamics resets per candidate. Individual results, no significance claim."
    ax.set_title(f"Week {n} · executed reference", fontsize=15, color=INK, pad=14)
    ax.grid(axis="y", alpha=0.15)
    note(fig, footer)
    save(fig, n, "example")
(OUT / "figures.json").write_text(
    json.dumps(
        {
            "schemaVersion": 1,
            "data_sha256": hashlib.sha256(raw).hexdigest(),
            "generator_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "figures": records,
        },
        indent=2,
    )
    + "\n"
)
print("Rendered", len(records), "lossless graduate PNG figures")
