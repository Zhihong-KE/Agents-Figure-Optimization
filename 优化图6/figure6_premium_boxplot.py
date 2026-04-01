#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import matplotlib.ticker as ticker

# ---------------------------------------------------------
# Figure 6 Unified Font System (Matched to R CDF aesthetics)
# Title: 18 bold
# Axis Title: 16 bold 
# Tick marks: 14
# X-axis Regional names: 14
# ---------------------------------------------------------
plt.rcParams["font.family"] = "Arial"
plt.rcParams["font.sans-serif"] = ["Arial", "Liberation Sans", "DejaVu Sans"]

INPUT_CSV = Path("/NewDisk/NAS/EAT4/新服务器sda1/Land_Use_Change/1.CMIP6_Projection/price_change_needed_to_offset_climate_change_30°_certain_major_quad_prec/4.重新计算价格变化30°_certain_major_quad_prec_lrr_big3_with_uncertainty.csv")
REG_CSV = Path("/NewDisk/NAS/EAT4/新服务器sda1/Land_Use_Change/4.Factor_induced_change/regression_sample_final.csv")
OUT_DIR = Path("/NewDisk/sde/luoyechen/Agents/优化图6")

DIVISION_ORDER = [
    "Corn belt",
    "Lake states & Northern Plains",
    "Southern Plains",
    "South East Central",
    "West: Mountain & Pacific",
    "Atlantic",
    "Northeast",
]

DIVISION_LABELS = {
    "Corn belt": "Corn\nBelt",
    "Lake states & Northern Plains": "Lake States\n& Northern\nPlains",
    "Southern Plains": "Southern\nPlains",
    "South East Central": "South East\nCentral",
    "West: Mountain & Pacific": "West\nMountain\n& Pacific",
    "Atlantic": "Atlantic",
    "Northeast": "Northeast",
}

DIVISION_COLORS = {
    "Corn belt": "#3E8FBF",
    "Lake states & Northern Plains": "#6AAE7A",
    "Southern Plains": "#C15D5A",
    "South East Central": "#8F74BC",
    "West: Mountain & Pacific": "#D1A21A",
    "Atlantic": "#C98D62",
    "Northeast": "#95A3B8",
}

SSP_LIST = ["ssp126", "ssp245", "ssp370", "ssp585"]
YEARS = [2050, 2100]
SSP_LABELS = {
    "ssp126": "SSP1-2.6",
    "ssp245": "SSP2-4.5",
    "ssp370": "SSP3-7.0",
    "ssp585": "SSP5-8.5",
}

def load_data() -> pd.DataFrame:
    df_reg = pd.read_csv(REG_CSV, usecols=["id", "division"]).drop_duplicates(subset=["id"])
    df_reg["division"] = df_reg["division"].astype(str).str.strip().replace({"Altlantic": "Atlantic"})
    
    usecols = ["year", "id"]
    for ssp in SSP_LIST:
        for yr in YEARS:
            usecols.append(f"price_offset_{ssp}_{yr}_share")
            
    parts = []
    # Load in chunks to save memory
    for chunk in pd.read_csv(INPUT_CSV, usecols=usecols, chunksize=250000):
        chunk = chunk.loc[chunk["year"] == 2020].copy()
        if not chunk.empty:
            parts.append(chunk)

    df_fut = pd.concat(parts, ignore_index=True).drop_duplicates(subset=["id"])
    
    df = df_fut.merge(df_reg, on="id", how="inner")
    df = df[df["division"].isin(DIVISION_ORDER)].copy()
    
    # Premium data given as fraction (e.g. 0.1), convert to % for consistency with X-axis of Figure 6
    for ssp in SSP_LIST:
        for yr in YEARS:
            col = f"price_offset_{ssp}_{yr}_share"
            df[col] = df[col] * 100.0
            
    return df

def compute_driver_ylim(df: pd.DataFrame, target_ssp: str = "ssp585") -> tuple[tuple[float, float], list[float]]:
    # Compute full envelope based on ssp585 (limit negative bound explicitly to -10)
    ext_col = f"price_offset_{target_ssp}_2100_share"
    arr = pd.to_numeric(df[ext_col], errors="coerce").dropna().to_numpy()
    if arr.size == 0:
        return (0.0, 100.0), [0, 50, 100]

    q98 = np.quantile(arr, 0.98)
    pos_lim = float(q98) * 1.10

    if pos_lim <= 50:
        step = 25
    elif pos_lim <= 100:
        step = 50
    elif pos_lim <= 200:
        step = 50
    else:
        step = 100

    pos_lim = float(np.ceil(pos_lim / step) * step)
    
    # Tick marks intentionally include exactly 0, and step-based positives
    ticks = np.arange(0, pos_lim + 0.1, step).tolist()
    return (0.0, pos_lim), ticks

def trimmed_values(vals: pd.Series, lower_q: float = 0.02, upper_q: float = 0.98) -> np.ndarray:
    arr = pd.to_numeric(vals, errors="coerce").dropna().to_numpy()
    if arr.size == 0:
        return arr
    lo = np.quantile(arr, lower_q)
    hi = np.quantile(arr, upper_q)
    return arr[(arr >= lo) & (arr <= hi)]

def draw_one_ssp(df: pd.DataFrame, ssp: str, ylim: tuple, yticks: list) -> None:
    # Use 10x7 canvas which scales perfectly for reading text in a dual-panel arrangement
    fig, axes = plt.subplots(2, 1, figsize=(10.0, 7.0), sharex=True, sharey=True)
    positions = np.arange(1, len(DIVISION_ORDER) + 1)

    for ax, year in zip(axes, YEARS):
        col = f"price_offset_{ssp}_{year}_share"
        
        violin_datasets = []
        violin_colors = []
        for division in DIVISION_ORDER:
            d_vals = df.loc[df["division"] == division, col]
            violin_datasets.append(trimmed_values(d_vals, lower_q=0.02, upper_q=0.98))
            violin_colors.append(DIVISION_COLORS[division])

        if any(len(v) > 0 for v in violin_datasets):
            violin = ax.violinplot(
                [v if len(v) > 0 else [0] for v in violin_datasets],
                positions=positions,
                widths=0.72,
                bw_method=0.5,
                showmeans=False,
                showmedians=False,
                showextrema=False,
            )
            for body, color in zip(violin["bodies"], violin_colors):
                body.set_facecolor(color)
                body.set_edgecolor("none")
                body.set_alpha(0.15)

            for pos, division, d_arr in zip(positions, DIVISION_ORDER, violin_datasets):
                if len(d_arr) == 0: continue
                box = ax.boxplot(
                    [d_arr],
                    positions=[pos],
                    widths=0.34,
                    patch_artist=True,
                    showfliers=False,
                    whis=(5, 95),
                    medianprops={"color": DIVISION_COLORS[division], "linewidth": 1.8},
                    whiskerprops={"color": DIVISION_COLORS[division], "linewidth": 1.1},
                    capprops={"color": DIVISION_COLORS[division], "linewidth": 1.1},
                    boxprops={"facecolor": "white", "edgecolor": DIVISION_COLORS[division], "linewidth": 1.6},
                )
                for patch in box["boxes"]:
                    patch.set_facecolor("white")
                    patch.set_edgecolor(DIVISION_COLORS[division])

        # Compute National Average
        national_mean = df[col].mean()
        
        # Draw national average dashed line
        ax.axhline(national_mean, color="black", linestyle="--", linewidth=2.5, zorder=3, alpha=0.9)
        
        # Floating Label with offset
        y_offset = (ylim[1] - ylim[0]) * 0.25
        ax.text(
            len(DIVISION_ORDER) + 0.4, 
            national_mean + y_offset, 
            f"National Avg: {national_mean:.1f}", 
            color="black", 
            fontsize=22, 
            fontweight="normal", 
            ha="right", 
            va="bottom", 
            zorder=4
        )

        ax.axhline(0, color="#4A4A4A", linewidth=1.0, zorder=0)
        ax.grid(axis="y", color="#ECECEC", linewidth=0.55)
        ax.set_xlim(0.5, len(DIVISION_ORDER) + 0.5)
        ax.set_xticks(positions)
        ax.tick_params(axis="x", length=0, pad=10)
        
        # Consistent Y-axis tick mark fontsize = 14 -> 20 -> 21 -> 25
        ax.tick_params(axis="y", labelsize=25)
        
        # Consistent Plot Title fontsize = 18 -> 24 -> 28 -> 30, bold, lowered slightly
        ax.set_title(f"{SSP_LABELS[ssp]} ({year})", fontsize=30, fontweight="bold", pad=4)
        
        ax.set_ylim(ylim)
        ax.set_yticks(yticks)

        for spine in ["top", "right"]:
            ax.spines[spine].set_visible(False)
        ax.spines["left"].set_linewidth(1.0)
        ax.spines["bottom"].set_linewidth(1.0) 

    axes[0].set_ylabel("")
    # Consistent X-axis Regional Names fontsize = 14 -> Hidden per request
    axes[1].set_xticklabels([])
    
    # Consistent Global Y-axis Title Fontsize = 16 -> 22, bold
    fig.supylabel(
        "Required premium (%)",
        fontsize=27,
        fontweight="bold",
        x=0.01,
    )
    fig.subplots_adjust(left=0.10, right=0.98, top=0.92, bottom=0.15, hspace=0.18)

    outfile = f"Figure6_Premium_Distribution_Box_{ssp}"
    out_pdf = OUT_DIR / f"{outfile}.pdf"
    out_png = OUT_DIR / f"{outfile}.png"
    fig.savefig(out_pdf)
    fig.savefig(out_png, dpi=400)
    plt.close(fig)

def main() -> None:
    print("Loading premium data...")
    df = load_data()
    print("Computing unified Y-axis limits on ssp585 2100...")
    ylim, yticks = compute_driver_ylim(df, "ssp585")
    print(f"Symmetric Y-axis limits: {ylim}")
    
    print("Generating violin/box plots for Premium...")
    for ssp in SSP_LIST:
        draw_one_ssp(df, ssp, ylim, yticks)
        print(f"Saved {ssp} plots.")
        
    print(f"All Premium panel distributions completed in {OUT_DIR}")

if __name__ == "__main__":
    main()
