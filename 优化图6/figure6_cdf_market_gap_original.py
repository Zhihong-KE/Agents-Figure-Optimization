from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


OUT_DIR = Path("/NewDisk/sde/luoyechen/Agents/优化图6")
OUT_DIR.mkdir(parents=True, exist_ok=True)

RAW = Path(
    "/NewDisk/NAS/EAT4/新服务器sda1/Land_Use_Change/1.CMIP6_Projection/"
    "price_change_needed_to_offset_climate_change_30°_certain_major_quad_prec/"
    "4.重新计算价格变化30°_certain_major_quad_prec_lrr_big3_with_uncertainty.csv"
)

usecols = [
    "year",
    "id",
    "cert_crop_ma",
    "price_offset_ssp245_2050_share",
    "price_offset_ssp245_2050_share_min",
    "price_offset_ssp245_2050_share_max",
    "price_offset_ssp245_2100_share",
    "price_offset_ssp245_2100_share_min",
    "price_offset_ssp245_2100_share_max",
    "price_offset_ssp585_2050_share",
    "price_offset_ssp585_2050_share_min",
    "price_offset_ssp585_2050_share_max",
    "price_offset_ssp585_2100_share",
    "price_offset_ssp585_2100_share_min",
    "price_offset_ssp585_2100_share_max",
]

parts = []
for chunk in pd.read_csv(RAW, usecols=usecols, chunksize=250000):
    chunk = chunk.loc[chunk["year"] == 2020].copy()
    if not chunk.empty:
        parts.append(chunk)

df = pd.concat(parts, ignore_index=True)
df = df.groupby("id", as_index=False).mean(numeric_only=True)
df = df[df["cert_crop_ma"] > 0].copy()
df.to_csv(OUT_DIR / "Figure6_cdf_input_2020.csv", index=False, encoding="utf-8-sig")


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


curve_specs = [
    ("ssp245", 2050),
    ("ssp245", 2100),
    ("ssp585", 2050),
    ("ssp585", 2100),
]

x_grid = np.linspace(0, 100, 1001)
curves = []
curve_grid_rows = []

for ssp, year in curve_specs:
    mean_col = f"price_offset_{ssp}_{year}_share"
    min_col = f"price_offset_{ssp}_{year}_share_min"
    max_col = f"price_offset_{ssp}_{year}_share_max"

    c_mean = weighted_cdf(df[mean_col] * 100, df["cert_crop_ma"])
    c_mean["scenario"] = ssp
    c_mean["year"] = year
    c_mean["curve_type"] = "mean"
    curves.append(c_mean)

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

cdf_df = pd.concat(curves, ignore_index=True)
cdf_df.to_csv(OUT_DIR / "Figure6_cdf_points.csv", index=False, encoding="utf-8-sig")

cdf_grid_df = pd.concat(curve_grid_rows, ignore_index=True)
cdf_grid_df.to_csv(OUT_DIR / "Figure6_cdf_uncertainty_band.csv", index=False, encoding="utf-8-sig")

fig, axes = plt.subplots(1, 2, figsize=(13.8, 5.35), sharey=True)

style_map = {
    2050: {"color": "#2E86AB", "fill": "#2E86AB"},
    2100: {"color": "#C53A2B", "fill": "#C53A2B"},
}

for ax, ssp, title in zip(
    axes,
    ["ssp245", "ssp585"],
    ["(a) SSP2-4.5", "(b) SSP5-8.5"],
):
    sub_grid = cdf_grid_df[cdf_grid_df["scenario"] == ssp]
    ax.axvspan(5, 10, color="#BDBDBD", alpha=0.22, label="Projected market increase (5-10%)")
    for year in [2050, 2100]:
        g = sub_grid[sub_grid["year"] == year]
        ax.fill_between(
            g["x"],
            g["cdf_lower"],
            g["cdf_upper"],
            color=style_map[year]["fill"],
            alpha=0.16,
            linewidth=0,
            zorder=1,
        )
        ax.plot(
            g["x"],
            g["cdf_mean"],
            color=style_map[year]["color"],
            lw=1.2,
            label=str(year),
            zorder=2,
        )
    ax.text(7.5, 0.08, "5-10%", ha="center", va="bottom", fontsize=8.5, color="0.35")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 1)
    ax.set_xlabel("Required premium (%)")
    ax.set_title(title, loc="left", fontsize=12, fontweight="bold")
    ax.grid(axis="both", color="0.92")
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)

axes[0].set_ylabel("Cumulative share of 2020 cropland")
handles, labels = axes[1].get_legend_handles_labels()
axes[1].legend(handles, labels, frameon=False, loc="center right", fontsize=8.5)

fig.suptitle(
    "Figure 6. CDF of Required Premiums Across U.S. Cropland",
    x=0.06,
    y=0.975,
    ha="left",
    fontsize=14.5,
    fontweight="bold",
)
fig.text(
    0.06,
    0.928,
    "Shaded bands show CMIP6 min-max uncertainty; curves are weighted by 2020 high-confidence cropland.",
    fontsize=9.5,
    ha="left",
)
fig.subplots_adjust(left=0.08, right=0.98, top=0.77, bottom=0.12, wspace=0.12)
fig.savefig(OUT_DIR / "Figure6_cdf_market_gap_original.png", dpi=400, bbox_inches="tight")
fig.savefig(OUT_DIR / "Figure6_cdf_market_gap_original.pdf", bbox_inches="tight")
