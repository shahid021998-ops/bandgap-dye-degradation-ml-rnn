"""Validate reported summaries and rebuild the results figure, without training models."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent
TARGETS = [("logk", "Log rate constant"), ("removal", "Final removal"),
           ("gap", "Band gap")]


def read_table(name, key, count):
    table = pd.read_csv(ROOT / "data" / (name + ".csv"))
    if len(table) != count or not table[key].is_unique or table.isna().any().any():
        raise ValueError(f"Check row count, duplicate identifiers or missing data in {name}")
    return table.set_index(key)


def main():
    materials = read_table("materials", "material", 6)
    scores = read_table("cross_study", "model", 6)
    gru = read_table("forecast_summary", "model", 1).loc["GRU"]
    if not materials.final_removal_pct.between(0, 100).all():
        raise ValueError("Removal must be in [0, 100].")
    if gru.materials != len(materials) or not gru.min_mae_pp <= gru.mean_mae_pp <= gru.max_mae_pp:
        raise ValueError("Inconsistent forecast summary.")
    models = scores.drop(index="Training mean")
    plt.rcParams.update({"svg.fonttype": "none", "svg.hashsalt": "bandgap",
                         "axes.spines.top": False, "axes.spines.right": False})
    fig, axes = plt.subplots(1, 3, figsize=(12, 5), sharey=True)
    for ax, (key, title) in zip(axes, TARGETS):
        col = key + "_r2"
        sd = scores[key + "_sd"]
        if (sd < 0).any() or (scores[col] > 1).any():
            raise ValueError(f"Invalid R-squared summary for {title}")
        best = models[col].idxmax()
        print(f"{title}: {best}, mean R2 = {models.at[best, col]:.2f}")
        ax.axvline(0, color="#778599", ls="--", lw=1)
        for y, (label, value) in enumerate(scores[col].items()):
            color = "#8a5260" if label == "Training mean" else "#007771"
            ax.errorbar(value, y, xerr=sd[label], fmt="o", color=color, capsize=4)
            ax.text(0.24, y, f"{value:.2f}", va="center", ha="right", color=color)
        ax.set(yticks=range(len(scores)), yticklabels=scores.index,
               xlim=(-0.8, 0.28), xticks=[-0.8, -0.6, -0.4, -0.2, 0.0])
        ax.set_title(title, pad=12, weight="bold")
    axes[0].set_ylim(len(scores)-0.5, -0.5)
    fig.suptitle("Held-out studies  |  Mean R² ± one SD across five repetitions", fontsize=16)
    note = (f"Separate GRU forecast  •  {gru.materials:.0f} materials  •  "
            f"{gru.input_min:.0f} min of input  •  {gru.training_runs:.0f} runs  •  "
            f"mean R² {gru.mean_r2:.2f}  •  MAE {gru.mean_mae_pp:.1f} percentage points")
    print(note)
    fig.text(0.5, 0.04, note, ha="center", fontsize=11, color="#243e61")
    fig.tight_layout(rect=(0, 0.09, 1, 0.98), pad=1.3)
    (ROOT / "figures").mkdir(exist_ok=True)
    fig.savefig(ROOT / "figures/results.svg", metadata={"Date": None})
    plt.close(fig)


if __name__ == "__main__":
    main()
