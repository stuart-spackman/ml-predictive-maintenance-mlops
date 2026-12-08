"""Render the retained Phase 3.1 fixed-recipe comparison for the README."""
from pathlib import Path
import csv
import math

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "reports/phase_31_handoff_model_comparison.csv"
OUTPUT = ROOT / "docs/assets/model_performance.png"


def main():
    with SOURCE.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    expected = {"incumbent": "RandomForestRegressor", "challenger": "ExtraTreesRegressor"}
    if len(rows) != 2 or {r["lifecycle_role"] for r in rows} != set(expected):
        raise ValueError("Expected exactly one incumbent and one challenger.")
    by_role = {r["lifecycle_role"]: r for r in rows}
    for role, family in expected.items():
        row = by_role[role]
        if (row["model_family"] != family or row["training_objective"] != "unweighted_rows"
                or int(row["feature_count"]) != 36):
            raise ValueError(f"Unexpected model recipe for {role}; inspect comparison evidence.")
    metrics = ("pooled_oof_rmse", "pooled_oof_mae")
    rf = [float(by_role["incumbent"][m]) for m in metrics]
    et = [float(by_role["challenger"][m]) for m in metrics]
    if not all(math.isfinite(v) and v >= 0 for v in rf + et) or min(rf) <= 0:
        raise ValueError("Expected finite nonnegative errors and positive benchmark errors.")
    reduction = [(a - b) / a * 100 for a, b in zip(rf, et)]

    fig, ax = plt.subplots(figsize=(10, 5.4), facecolor="white")
    fig.subplots_adjust(left=.10, right=.97, bottom=.23, top=.72)
    fig.text(.10, .94, "Model comparison | FD001", fontsize=22, weight="bold", color="#172b45")
    fig.text(.10, .875, "Engine-grouped cross-validation · pooled out-of-fold errors · fixed recipes",
             fontsize=11, color="#43556b")
    fig.text(.10, .81, f"Relative error reductions: RMSE {reduction[0]:.2f}%  |  MAE {reduction[1]:.2f}%",
             fontsize=12, weight="bold", color="#146e70")
    x = [0, 1]
    w = .30
    bars_rf = ax.bar([i-w/2 for i in x], rf, width=w, color="#344d6b", label="Random Forest benchmark")
    bars_et = ax.bar([i+w/2 for i in x], et, width=w, color="#168582", label="Extra Trees challenger")
    for bars in (bars_rf, bars_et):
        ax.bar_label(bars, fmt="%.3f", padding=4, fontsize=11, color="#172b45")
    ax.set_xticks(x, ["RMSE (primary)", "MAE (supporting)"])
    ax.set_ylabel("Error (cycles)")
    ax.set_ylim(0, max(rf+et)*1.20)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#e2e8f0", linewidth=.8)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.spines["left"].set_color("#9ba9b8")
    ax.spines["bottom"].set_color("#9ba9b8")
    ax.legend(loc="upper center", bbox_to_anchor=(.5,-.16), ncol=2, frameon=False, fontsize=10)
    fig.text(.10, .065, "Lower is better. Development-set comparison; no claim of statistical significance or deployment.",
             fontsize=10, color="#43556b")
    fig.text(.10, .025, "Source: reports/phase_31_handoff_model_comparison.csv", fontsize=9, color="#43556b")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT, dpi=180, facecolor="white")
    plt.close(fig)
    print(f"RMSE reduction: {reduction[0]:.4f}%")
    print(f"MAE reduction: {reduction[1]:.4f}%")
    print(f"Saved {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
