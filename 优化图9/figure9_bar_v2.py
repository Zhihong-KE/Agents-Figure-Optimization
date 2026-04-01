#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Figure 9 — Bar-chart version (v2)
柱状图 + 误差棒，参考 BatSkills 风格
Panel A: Required premium with uncertainty
Panel B: Offset capacity with uncertainty (从 Panel A 传递)
Panel C: Calorie loss with uncertainty
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


# ── paths ────────────────────────────────────────────────────────────────
BASE = Path("/NewDisk/sde/luoyechen/Agents")
OUTDIR = BASE / "优化图9"
IN_CSV = OUTDIR / "Figure9_summary_panel_data.csv"

OUT_PNG = OUTDIR / "Figure9_bar_v2.png"
OUT_PDF = OUTDIR / "Figure9_bar_v2.pdf"

# ── constants ────────────────────────────────────────────────────────────
REGION_ORDER = [
    "Heartland Core",
    "Western-Southern Belt",
    "Northern & Eastern Periphery",
]
REGION_SHORT = {
    "Heartland Core": "Heartland\nCore",
    "Western-Southern Belt": "Western-\nSouthern Belt",
    "Northern & Eastern Periphery": "Northern &\nEastern Periphery",
}

SCENARIO_YEAR_ORDER = [
    ("SSP2-4.5", 2050),
    ("SSP2-4.5", 2100),
    ("SSP5-8.5", 2050),
    ("SSP5-8.5", 2100),
]

COLORS = {
    ("SSP2-4.5", 2050): "#78B7D6",
    ("SSP2-4.5", 2100): "#2C6E9B",
    ("SSP5-8.5", 2050): "#F2A199",
    ("SSP5-8.5", 2100): "#C73E3A",
}

LABELS = {
    ("SSP2-4.5", 2050): "SSP2-4.5, 2050",
    ("SSP2-4.5", 2100): "SSP2-4.5, 2100",
    ("SSP5-8.5", 2050): "SSP5-8.5, 2050",
    ("SSP5-8.5", 2100): "SSP5-8.5, 2100",
}


# ── BatSkills-style error-bar helper ─────────────────────────────────────
def draw_errbar(
    ax: plt.Axes,
    cx: float,
    mean_val: float,
    y_low: float,
    y_high: float,
    half_w: float = 0.06,
    lw_main: float = 1.8,
    lw_stem: float = 1.2,
    color: str = "black",
) -> None:
    """Draw a custom error bar (horizontal caps + vertical stem)."""
    if np.isnan(mean_val):
        return
    ax.hlines(
        [y_low, y_high],
        cx - half_w,
        cx + half_w,
        colors=color,
        linewidths=lw_main,
        linestyles="-",
        zorder=5,
    )
    ax.vlines(cx, y_low, y_high, colors=color, linewidths=lw_stem, zorder=5)


# ── data loading ─────────────────────────────────────────────────────────
def load_data() -> pd.DataFrame:
    df = pd.read_csv(IN_CSV)
    # compute offset uncertainty from premium uncertainty
    # offset = 10 / premium * 100
    # premium_high => offset_low, premium_low => offset_high
    df["offset_mean"] = df["offset_capacity_pct_assuming_10pct_market"]
    df["offset_low"] = 10.0 / df["premium_pct_high_damage"] * 100.0
    df["offset_high"] = 10.0 / df["premium_pct_low_damage"] * 100.0
    return df


# ── panel drawing functions ──────────────────────────────────────────────
def _bar_positions(n_regions: int = 3, n_groups: int = 4, bar_width: float = 0.16):
    """Return x-positions for grouped bars."""
    x_base = np.arange(n_regions)
    offsets = (np.arange(n_groups) - (n_groups - 1) / 2) * bar_width
    return x_base, offsets, bar_width


def plot_panel_a(ax: plt.Axes, df: pd.DataFrame) -> None:
    """Required premium with uncertainty — bar chart."""
    x_base, offsets, bw = _bar_positions()

    # market benchmark band
    ax.axhspan(5, 10, color="#2ca02c", alpha=0.15, zorder=0)
    ax.text(
        len(REGION_ORDER) - 0.15,
        7.5,
        "Market\noutlook\n(5–10%)",
        fontsize=14,
        fontweight="semibold",
        color="#4a7a4a",
        va="center",
        ha="left",
    )

    for j, (ssp, yr) in enumerate(SCENARIO_YEAR_ORDER):
        vals, lo, hi = [], [], []
        for region in REGION_ORDER:
            row = df[(df["region"] == region) & (df["scenario"] == ssp) & (df["year"] == yr)]
            if row.empty:
                vals.append(0); lo.append(0); hi.append(0)
                continue
            r = row.iloc[0]
            m = r["premium_pct_mean"]
            vals.append(m)
            lo.append(m - r["premium_pct_low_damage"])
            hi.append(r["premium_pct_high_damage"] - m)

        xpos = x_base + offsets[j]
        bars = ax.bar(
            xpos, vals, bw * 0.88,
            color=COLORS[(ssp, yr)],
            edgecolor="white",
            linewidth=0.6,
            zorder=3,
            label=LABELS[(ssp, yr)],
        )
        # error bars
        ax.errorbar(
            xpos, vals,
            yerr=[lo, hi],
            fmt="none",
            ecolor="black",
            elinewidth=1.2,
            capsize=3,
            capthick=1.2,
            zorder=5,
        )

    ax.set_xticks(x_base)
    ax.set_xticklabels([REGION_SHORT[r] for r in REGION_ORDER], fontsize=17)
    ax.set_ylabel("Required premium (%)", fontsize=20)
    ax.set_title("(a) Required premium", fontsize=21, fontweight="bold", pad=10)
    ax.set_xlim(-0.5, len(REGION_ORDER) - 0.3)
    ax.grid(axis="y", color="#E0E0E0", lw=0.7, zorder=0)


def plot_panel_b(ax: plt.Axes, df: pd.DataFrame) -> None:
    """Offset capacity with uncertainty — bar chart."""
    x_base, offsets, bw = _bar_positions()
    YMAX_B = 100  # cap y-axis at 100%

    # 100% reference
    ax.axhline(100, color="#666666", lw=1.2, ls="--", zorder=1)

    for j, (ssp, yr) in enumerate(SCENARIO_YEAR_ORDER):
        vals, lo, hi, raw_vals = [], [], [], []
        for region in REGION_ORDER:
            row = df[(df["region"] == region) & (df["scenario"] == ssp) & (df["year"] == yr)]
            if row.empty:
                vals.append(0); lo.append(0); hi.append(0); raw_vals.append(0)
                continue
            r = row.iloc[0]
            m = r["offset_mean"]
            raw_vals.append(m)
            display_m = min(m, YMAX_B)
            vals.append(display_m)
            unc_lo = min(r["offset_low"], YMAX_B)
            unc_hi = min(r["offset_high"], YMAX_B)
            lo.append(max(display_m - unc_lo, 0))
            hi.append(max(unc_hi - display_m, 0))

        xpos = x_base + offsets[j]
        ax.bar(
            xpos, vals, bw * 0.88,
            color=COLORS[(ssp, yr)],
            edgecolor="white",
            linewidth=0.6,
            zorder=3,
        )
        ax.errorbar(
            xpos, vals,
            yerr=[lo, hi],
            fmt="none",
            ecolor="black",
            elinewidth=1.2,
            capsize=3,
            capthick=1.2,
            zorder=5,
        )
        # annotate real values for bars exceeding 100%
        for k, rv in enumerate(raw_vals):
            if rv > YMAX_B:
                ax.annotate(
                    f"{rv:.0f}%",
                    xy=(xpos[k], 95),
                    fontsize=10.5,
                    fontweight="bold",
                    ha="center",
                    va="center",
                    color="white",
                    rotation=0,
                    zorder=6,
                )

    ax.set_ylim(0, YMAX_B)
    ax.set_xticks(x_base)
    ax.set_xticklabels([REGION_SHORT[r] for r in REGION_ORDER], fontsize=17)
    ax.set_ylabel("Offset capacity (%)", fontsize=20)
    ax.set_title("(b) Offset capacity (10% price increase)", fontsize=21, fontweight="bold", pad=10)
    ax.set_xlim(-0.5, len(REGION_ORDER) - 0.3)
    ax.grid(axis="y", color="#E0E0E0", lw=0.7, zorder=0)


def plot_panel_c(ax: plt.Axes, df: pd.DataFrame) -> None:
    """Calorie loss with uncertainty — bar chart."""
    x_base, offsets, bw = _bar_positions()

    for j, (ssp, yr) in enumerate(SCENARIO_YEAR_ORDER):
        vals, lo, hi = [], [], []
        for region in REGION_ORDER:
            row = df[(df["region"] == region) & (df["scenario"] == ssp) & (df["year"] == yr)]
            if row.empty:
                vals.append(0); lo.append(0); hi.append(0)
                continue
            r = row.iloc[0]
            m = r["kcal_total_1e13"]
            vals.append(m)
            unc_lo = r.get("kcal_total_1e13_unc_low", np.nan)
            unc_hi = r.get("kcal_total_1e13_unc_high", np.nan)
            if pd.notna(unc_lo) and pd.notna(unc_hi):
                lo.append(max(m - unc_lo, 0))
                hi.append(max(unc_hi - m, 0))
            else:
                lo.append(0)
                hi.append(0)

        xpos = x_base + offsets[j]
        ax.bar(
            xpos, vals, bw * 0.88,
            color=COLORS[(ssp, yr)],
            edgecolor="white",
            linewidth=0.6,
            zorder=3,
        )
        ax.errorbar(
            xpos, vals,
            yerr=[lo, hi],
            fmt="none",
            ecolor="black",
            elinewidth=1.2,
            capsize=3,
            capthick=1.2,
            zorder=5,
        )

    ax.set_xticks(x_base)
    ax.set_xticklabels([REGION_SHORT[r] for r in REGION_ORDER], fontsize=17)
    ax.set_ylabel("Calorie loss (10$^{13}$ kcal)", fontsize=20)
    ax.set_title("(c) Calorie loss", fontsize=21, fontweight="bold", pad=10)
    ax.set_xlim(-0.5, len(REGION_ORDER) - 0.3)
    ax.grid(axis="y", color="#E0E0E0", lw=0.7, zorder=0)


# ── main figure ──────────────────────────────────────────────────────────
def make_figure(df: pd.DataFrame) -> None:
    plt.rcParams.update(
        {
            "font.family": "Arial",
            "font.sans-serif": ["Arial", "Liberation Sans", "DejaVu Sans"],
            "font.size": 18,
            "axes.spines.top": False,
            "axes.spines.right": False,
        }
    )

    fig, axes = plt.subplots(1, 3, figsize=(21, 7.5))

    plot_panel_a(axes[0], df)
    plot_panel_b(axes[1], df)
    plot_panel_c(axes[2], df)

    for ax in axes:
        ax.tick_params(axis="both", labelsize=18)
        for spine in ["left", "bottom"]:
            ax.spines[spine].set_linewidth(1.5)
            ax.spines[spine].set_color("black")

    # shared legend at bottom
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="upper center",
        ncol=4,
        frameon=False,
        bbox_to_anchor=(0.5, 0.12),
        fontsize=20,
        handlelength=2.0,
        columnspacing=1.8,
        handletextpad=0.6,
    )

    fig.subplots_adjust(left=0.06, right=0.97, top=0.94, bottom=0.18, wspace=0.28)
    fig.savefig(OUT_PNG, dpi=300)
    fig.savefig(OUT_PDF)
    plt.close(fig)


def main() -> None:
    OUTDIR.mkdir(parents=True, exist_ok=True)
    df = load_data()
    make_figure(df)
    print(f"wrote: {OUT_PNG}")
    print(f"wrote: {OUT_PDF}")


if __name__ == "__main__":
    main()
