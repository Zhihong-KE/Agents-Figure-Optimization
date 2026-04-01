from pathlib import Path

import matplotlib as mpl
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


x_grid = np.linspace(-10, 100, 1101)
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
csv_out = OUT_DIR / "Figure6_cdf_plot_data_v4.csv"
cdf_grid_df.to_csv(csv_out, index=False)
print(f"Data exported to {csv_out}")
