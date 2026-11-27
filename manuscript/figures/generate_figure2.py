#!/usr/bin/env python3
"""
Figure 2: Conceptual monitoring dashboard for judicial AI governance.
Four panels (Fairness, Intelligibility, Human Oversight, Drift) with status lights,
metric names, current illustrative values, thresholds, and default triggered actions.

Academic style; navy/gold/neutral palette consistent with figure1_v3.
Typography recalibrated for Springer single-column reproduction (~6 inches wide).
"""

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle
from matplotlib.lines import Line2D

# --- Palette ---
NAVY = "#1F3A5F"
GOLD = "#C19A3D"
INK = "#111111"
LIGHT = "#F4F1EA"
GREEN = "#2E8B57"   # within threshold
AMBER = "#D9932B"   # review required
RED = "#B33A3A"     # critical action
GREY = "#5A5A5A"

# --- Panel content (illustrative) ---
panels = [
    {
        "title": "Fairness",
        "guarantee": "Guarantee 4 \u2014 Equality",
        "metrics": [
            ("DIR", "0.74", "threshold  \u2265 0.80", "Review required", AMBER),
            ("EOD", "0.12", "threshold  |EOD| \u2264 0.10", "Corrective action", RED),
        ],
    },
    {
        "title": "Intelligibility",
        "guarantee": "Guarantee 1 \u2014 Intelligibility",
        "metrics": [
            ("IEP coverage (Tier 3)", "4 / 6", "threshold  6 / 6", "Package incomplete", RED),
            ("Source citation cov.", "78 %", "threshold  \u2265 95 %", "Review retrieval corpus", AMBER),
        ],
    },
    {
        "title": "Human Oversight",
        "guarantee": "Guarantee 3 \u2014 Decisional Reserve",
        "metrics": [
            ("HITL Override Rate", "2.1 %", "alert  < 5 %  |  critical  < 1 %", "Automation Bias Alert", AMBER),
            ("Refutation Log cov.", "100 %", "threshold  100 %", "Within range", GREEN),
        ],
    },
    {
        "title": "Drift",
        "guarantee": "Guarantee 1 + governance",
        "metrics": [
            ("PSI (prod. vs. baseline)", "0.29", "threshold  \u2264 0.25", "Emergency drift audit", RED),
            ("Accuracy degradation", "3.2 pp", "threshold  \u2264 5 pp", "Within range", GREEN),
        ],
    },
]


def draw_panel(ax, panel):
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis("off")

    # Panel frame
    frame = FancyBboxPatch(
        (0.1, 0.1), 9.8, 9.8,
        boxstyle="round,pad=0.02,rounding_size=0.22",
        linewidth=1.2, edgecolor=NAVY, facecolor=LIGHT
    )
    ax.add_patch(frame)

    # Header band
    header = FancyBboxPatch(
        (0.1, 8.15), 9.8, 1.75,
        boxstyle="round,pad=0.0,rounding_size=0.22",
        linewidth=0, facecolor=NAVY
    )
    ax.add_patch(header)
    ax.text(0.45, 9.35, panel["title"],
            fontsize=17, fontweight="bold", color="white", va="center")
    ax.text(0.45, 8.55, panel["guarantee"],
            fontsize=11, color=GOLD, va="center", style="italic")

    # Metric rows
    y_top = 7.5
    row_h = 3.55
    for i, (name, value, thr, action, colour) in enumerate(panel["metrics"]):
        y = y_top - i * row_h

        # Status light (circle)
        ax.add_patch(Circle((0.95, y - 1.15), 0.42, facecolor=colour, edgecolor=INK, linewidth=0.9))

        # Metric name
        ax.text(1.85, y - 0.25, name, fontsize=13, fontweight="bold", color=INK, va="top")
        # Current value (large)
        ax.text(1.85, y - 1.05, value, fontsize=22, fontweight="bold", color=NAVY, va="top")
        # Threshold
        ax.text(1.85, y - 2.1, thr, fontsize=11, color=GREY, va="top", style="italic")
        # Action
        ax.text(1.85, y - 2.85, "Next: " + action, fontsize=11.5, color=INK, va="top")

        # Horizontal separator between rows
        if i == 0:
            ax.plot([0.4, 9.6], [y - 3.25, y - 3.25],
                    color=GREY, linewidth=0.6, linestyle=(0, (2, 2)))


def main():
    fig, axes = plt.subplots(2, 2, figsize=(8.5, 8.0))
    fig.patch.set_facecolor("white")

    for ax, panel in zip(axes.flat, panels):
        draw_panel(ax, panel)

    # Global legend for status lights
    legend_handles = [
        Line2D([0], [0], marker="o", color="white", markerfacecolor=GREEN,
               markeredgecolor=INK, markersize=13, label="Within threshold"),
        Line2D([0], [0], marker="o", color="white", markerfacecolor=AMBER,
               markeredgecolor=INK, markersize=13, label="Review required"),
        Line2D([0], [0], marker="o", color="white", markerfacecolor=RED,
               markeredgecolor=INK, markersize=13, label="Critical non-conformity"),
    ]
    fig.legend(handles=legend_handles, loc="lower center", ncol=3,
               frameon=False, fontsize=11.5, bbox_to_anchor=(0.5, -0.012))

    plt.tight_layout(rect=[0, 0.04, 1, 1])
    fig.savefig("figure2_dashboard_B.pdf", dpi=300, bbox_inches="tight")
    fig.savefig("figure2_dashboard_B.png", dpi=200, bbox_inches="tight")
    print("Saved figure2_dashboard_B.pdf and figure2_dashboard_B.png")


if __name__ == "__main__":
    main()
