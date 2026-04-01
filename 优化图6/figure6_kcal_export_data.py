import numpy as np
import pandas as pd
from pathlib import Path
from scipy.interpolate import interp1d

OUT_DIR = Path("/NewDisk/sde/luoyechen/Agents/优化图6")
OUT_DIR.mkdir(parents=True, exist_ok=True)

RAW = Path(
    "/NewDisk/NAS/EAT4/新服务器sda1/Land_Use_Change/1.CMIP6_Projection/Yield_change_certain_major_quad_prec/"
    "6.Future_Yield_Implication_withKcalChangeSigned.csv"
)

ssps = ["ssp126", "ssp245", "ssp370", "ssp585"]
years = [2050, 2100]

usecols = ["year", "id", "cert_crop_ma"]
for ssp in ssps:
    for yr in years:
        usecols.extend([
            f"kcal_change_total_{ssp}_{yr}_mean",
            f"kcal_change_total_{ssp}_{yr}_min",
            f"kcal_change_total_{ssp}_{yr}_max",
        ])

parts = []
# It's a large file, read in chunks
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

# Transform into Billions of Kcal (10^9)
for col in [c for c in df.columns if "kcal_change_total_" in c]:
    df[col] = df[col] / 1e9

# X_grid ranges from -0.5 to 7.5 Billion Kcal
x_grid = np.linspace(-0.5, 7.5, 8001)
curve_grid_rows = []

for ssp in ssps:
    for year in years:
        mean_col = f"kcal_change_total_{ssp}_{year}_mean"
        min_col = f"kcal_change_total_{ssp}_{year}_min"
        max_col = f"kcal_change_total_{ssp}_{year}_max"

        y_mean = cdf_on_grid(df[mean_col], df["cert_crop_ma"], x_grid)
        y_min = cdf_on_grid(df[min_col], df["cert_crop_ma"], x_grid)
        y_max = cdf_on_grid(df[max_col], df["cert_crop_ma"], x_grid)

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
csv_out = OUT_DIR / "Figure6_kcal_cdf_plot_data.csv"
cdf_grid_df.to_csv(csv_out, index=False)
print(f"Data exported to {csv_out}")
