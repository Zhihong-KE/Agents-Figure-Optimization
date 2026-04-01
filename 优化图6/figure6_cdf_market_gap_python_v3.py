from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

mpl.rcParams["font.family"] = "Arial"
mpl.rcParams["font.size"] = 16

OUT_DIR = Path("/NewDisk/sde/luoyechen/Agents/优化图6")
OUT_DIR.mkdir(parents=True, exist_ok=True)

RAW = Path(
    "/NewDisk/NAS/EAT4/新服务器sda1/Land_Use_Change/1.CMIP6_Projection/"
    "price_change_needed_to_offset_climate_change_30°_certain_major_quad_prec/"
    "4.重新计算价格变化30°_certain_major_quad_prec_lrr_big3_with_uncertainty.csv"
)

# All 4 SSP scenarios
ssps = ["ssp126", "ssp245", "ssp370", "ssp585"]
years = [2050, 2100]

usecols = ["year", "id", "cert_crop_ma"]
for ssp in ssps:
    for yr in years:
        usecols.extend([
            f"price_offset_{ssp}_{yr}_share",
            f"price_offset_{ssp}_{yr}_share_min",
            f"price_offset_{ssp}_{yr}_share_max",
        ])

parts = []
for chunk in pd.read_csv(RAW, usecols=usecols, chunksize=250000):
    chunk = chunk.loc[chunk["year"] == 2020].copy()
    if not chunk.empty:
        parts.append(chunk)

df = pd.concat(parts, ignore_index=True)
df = df.groupby("id", as_index=False).mean(numeric_only=True)
df = df[df["cert_crop_ma"] > 0].copy()


def weighted_cdf(values, weights):
    arr = pd.DataFrame({"x": values, "w": weights}).replace([np.inf, -np.inf], np.nan).dropna()
    arr = arr[arr["w"] > 0].copy()
    arr["x"] = arr["x"].clip(lower=0)
    arr = arr.sort_values("x")
    arr["cdf"] = arr["w"].cumsum() / arr["w"].sum()
    return arr


def cdf_on_grid(values, weights, x_grid):
    c = weighted_cdf(values, weights)
    if c.empty:
        return np.zeros_like(x_grid, dtype=float)
    xp = c["x"].to_numpy(dtype=float)
    fp = c["cdf"].to_numpy(dtype=float)
    y = np.interp(x_grid, xp, fp, left=0.0, right=1.0)
    return y


x_grid = np.linspace(0, 100, 1001)
curve_grid_rows = []

for ssp in ssps:
    for year in years:
        mean_col = f"price_offset_{ssp}_{year}_share"
        min_col = f"price_offset_{ssp}_{year}_share_min"
        max_col = f"price_offset_{ssp}_{year}_share_max"

        y_mean = cdf_on_grid(df[mean_col] * 100, df["cert_crop_ma"], x_grid)
        y_min = cdf_on_grid(df[min_col] * 100, df["cert_crop_ma"], x_grid)
        y_max = cdf_on_grid(df[max_col] * 100, df["cert_crop_ma"], x_grid)

        y_lower = np.minimum(y_min, y_max)
        y_upper = np.maximum(y_min, y_max)

        curve_grid_rows.append(
            pd.DataFrame(
                {
                    "scenario": ssp,
                    "year": year,
                    "x": x_grid,
                    "cdf_mean": y_mean,
                    "cdf_lower": y_lower,
                    "cdf_upper": y_upper,
                }
            )
        )

cdf_grid_df = pd.concat(curve_grid_rows, ignore_index=True)

# ── 1×2 layout ──────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(15, 6.5), sharey=True, sharex=True)

# Modified coloring to match specified requirements
style_map = {
    "ssp126": {"color": "#2ca02c", "label": "SSP1-2.6"}, # Green
    "ssp245": {"color": "#9467bd", "label": "SSP2-4.5"}, # Purple (used in first reference pic)
    "ssp370": {"color": "#1f77b4", "label": "SSP3-7.0"}, # Blue (used in first reference pic)
    "ssp585": {"color": "#d62728", "label": "SSP5-8.5"}  # Red (used in first reference pic)
}

panel_info = [
    (2050, "(a) 2050", axes[0]),
    (2100, "(b) 2100", axes[1]),
]

for year, title, ax in panel_info:
    sub_grid_year = cdf_grid_df[cdf_grid_df["year"] == year]
    
    # OECD rectangle removed
    for ssp in ssps:
        g = sub_grid_year[sub_grid_year["scenario"] == ssp]
        
        # Plot uncertainty band
        ax.fill_between(
            g["x"], g["cdf_lower"], g["cdf_upper"],
            color=style_map[ssp]["color"], alpha=0.16, linewidth=0, zorder=1,
        )
        # Plot mean curve
        ax.plot(
            g["x"], g["cdf_mean"],
            color=style_map[ssp]["color"], lw=1.5, label=style_map[ssp]["label"], zorder=2,
        )
        
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 1)
    ax.set_title(title, loc="left", fontsize=19, fontweight="bold")
    ax.tick_params(axis="both", labelsize=15)
    ax.grid(axis="both", color="0.92")
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)

# Add title to axes[1]
for ax in axes:
    ax.set_xlabel("Required premium (%)", fontsize=18, fontweight="bold", labelpad=10)

axes[0].set_ylabel("Cumulative share of 2020 cropland", fontsize=18, fontweight="bold", labelpad=10)

# Extract legend from axes[0]
handles, labels = axes[0].get_legend_handles_labels()
# To ensure order is aligned with ssps list
# By default order of plottings should be ordered as in ssps
fig.legend(
    handles, labels,
    loc="lower center",
    ncol=4,
    frameon=False,
    fontsize=16,
    bbox_to_anchor=(0.5, -0.05),
)

fig.subplots_adjust(left=0.08, right=0.98, top=0.9, bottom=0.15, wspace=0.10)
fig.savefig(OUT_DIR / "Figure6_cdf_market_gap_python_v3.png", dpi=400, bbox_inches="tight")
fig.savefig(OUT_DIR / "Figure6_cdf_market_gap_python_v3.pdf", bbox_inches="tight")
print("Done ✓")
