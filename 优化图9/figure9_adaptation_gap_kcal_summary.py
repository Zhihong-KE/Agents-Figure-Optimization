#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np
import pandas as pd


BASE = Path("/NewDisk/sde/luoyechen/Agents")
OUTDIR = BASE / "优化图9"

PREMIUM_MEAN = BASE / "优化图5" / "Figure5_regional_premium_summary_v2_nationalbeta_newgroups.csv"
PREMIUM_UNC = BASE / "优化图5" / "Figure5_regional_premium_summary_v2_nationalbeta_newgroups_uncertainty.csv"
PREMIUM_REGION_BETA = BASE / "优化图5" / "Figure5_regional_premium_summary_v3_regionbeta_uncertainty.csv"
KCAL_TOTAL = BASE / "优化图8" / "Figure8_kcal_loss_dumbbell_data.csv"
KCAL_INPUT = Path(
    "/NewDisk/NAS/EAT4/新服务器sda1/Land_Use_Change/1.CMIP6_Projection/"
    "6.Future_Yield_Implication_certain_major_quad_prec.csv"
)

OUT_CSV = OUTDIR / "Figure9_summary_panel_data.csv"
OUT_PNG = OUTDIR / "Figure9_adaptation_gap_kcal_summary.png"
OUT_PDF = OUTDIR / "Figure9_adaptation_gap_kcal_summary.pdf"
OUT_KCAL_CSV = OUTDIR / "Figure9_kcal_region_uncertainty_cmip6.csv"


REGION_ORDER = [
    "Heartland Core",
    "Western-Southern Belt",
    "Northern & Eastern Periphery",
]

REGION_DISPLAY_LABELS = {
    "Heartland Core": "Heartland Core",
    "Western-Southern Belt": "Western-Southern Belt",
    "Northern & Eastern Periphery": "Northern & Eastern\nPeriphery",
}

REGION_LABEL_MAP = {
    "Heartland and Great Plains": "Heartland Core",
    "Southeast and Delta": "Western-Southern Belt",
    "Northern and Eastern Periphery": "Northern & Eastern Periphery",
}

SCENARIO_ORDER = ["SSP2-4.5", "SSP5-8.5"]
YEAR_ORDER = [2050, 2100]

LRR_BIG3_MAP = {
    "B": "Heartland and Great Plains",
    "F": "Heartland and Great Plains",
    "G": "Heartland and Great Plains",
    "H": "Heartland and Great Plains",
    "M": "Heartland and Great Plains",
    "A": "Southeast and Delta",
    "C": "Southeast and Delta",
    "D": "Southeast and Delta",
    "E": "Southeast and Delta",
    "I": "Southeast and Delta",
    "J": "Southeast and Delta",
    "O": "Southeast and Delta",
    "P": "Southeast and Delta",
    "T": "Southeast and Delta",
    "U": "Southeast and Delta",
    "K": "Northern and Eastern Periphery",
    "L": "Northern and Eastern Periphery",
    "N": "Northern and Eastern Periphery",
    "R": "Northern and Eastern Periphery",
    "S": "Northern and Eastern Periphery",
}

CROP_SPECS = {
    "BARLEY": {"share": "share_gridBARLEY", "yield": "gaez_yield_barley_tpha"},
    "CORN": {"share": "share_gridCORN", "yield": "gaez_yield_corn_maize_tpha"},
    "COTTON": {"share": "share_gridCOTTON", "yield": "gaez_yield_cotton_tpha"},
    "OATS": {"share": "share_gridOATS", "yield": "gaez_yield_other_cereals_oats_rye_tpha"},
    "RICE": {"share": "share_gridRICE", "yield": "gaez_yield_rice_tpha"},
    "RYE": {"share": "share_gridRYE", "yield": "gaez_yield_other_cereals_oats_rye_tpha"},
    "SORGHUM": {"share": "share_gridSORGHUM", "yield": "gaez_yield_sorghum_tpha"},
    "SOYBEANS": {"share": "share_gridSOYBEANS", "yield": "gaez_yield_soybeans_tpha"},
    "WHEAT": {"share": "share_gridWHEAT", "yield": "gaez_yield_wheat_tpha"},
    "PEANUTS": {"share": "share_gridPEANUTS", "yield": "gaez_yield_peanuts_groundnuts_tpha"},
}

KCAL_PER_T = {
    "CORN": 3650.0 * 1000.0,
    "SOYBEANS": 4460.0 * 1000.0,
    "WHEAT": 3270.0 * 1000.0,
    "SORGHUM": 3290.0 * 1000.0,
    "BARLEY": 3520.0 * 1000.0,
    "RICE": 2445.5 * 1000.0,
    "PEANUTS": 4536.0 * 1000.0,
    "COTTON": 3128.7 * 1000.0,
    "OATS": 3890.0 * 1000.0,
    "RYE": 3380.0 * 1000.0,
}

ACRE_TO_HA = 0.40468564224

STYLE_MAP = {
    ("SSP2-4.5", 2050): {"color": "#78B7D6", "marker": "o", "offset": -0.27},
    ("SSP2-4.5", 2100): {"color": "#2C6E9B", "marker": "o", "offset": -0.09},
    ("SSP5-8.5", 2050): {"color": "#F2A199", "marker": "s", "offset": 0.09},
    ("SSP5-8.5", 2100): {"color": "#C73E3A", "marker": "s", "offset": 0.27},
}


def draw_interval(ax: plt.Axes, y: float, low: float, high: float, color: str, lw: float = 2.4, alpha: float = 0.85, cap: float = 0.035) -> None:
    ax.hlines(y, low, high, color=color, lw=lw, alpha=alpha, zorder=2)
    ax.vlines([low, high], y - cap, y + cap, color=color, lw=lw * 0.72, alpha=alpha, zorder=2)


def get_da_series_1000ac(df_in: pd.DataFrame, ssp: str, year: int, variant: str) -> pd.Series:
    base = f"dA_climate_{ssp}_{year}_1000ac"
    if variant == "mean":
        col = base
    elif variant == "high":
        col = f"{base}_high_damage"
    elif variant == "low":
        col = f"{base}_low_damage"
    else:
        raise ValueError("variant must be mean/high/low")
    return pd.to_numeric(df_in[col], errors="coerce")


def compute_loss_ac_from_da(da_1000ac: pd.Series) -> pd.Series:
    return (-da_1000ac * 1000.0).clip(lower=0)


def apply_cap(loss_unc: pd.Series, cap_ac: pd.Series) -> pd.Series:
    out = loss_unc.copy()
    mask = cap_ac.notna() & (cap_ac > 0)
    out.loc[mask] = np.minimum(out.loc[mask], cap_ac.loc[mask])
    return out


def kcal_per_acre_weighted(df_block: pd.DataFrame) -> pd.Series:
    out = pd.Series(0.0, index=df_block.index, dtype="float64")
    for crop, spec in CROP_SPECS.items():
        share = pd.to_numeric(df_block[spec["share"]], errors="coerce")
        yld_tpha = pd.to_numeric(df_block[spec["yield"]], errors="coerce")
        out = out + (share * yld_tpha * ACRE_TO_HA * KCAL_PER_T[crop]).fillna(0.0)
    return out


def build_kcal_uncertainty_summary() -> pd.DataFrame:
    usecols = ["id", "year", "cert_crop_ma", "lrrsym"]
    for ssp in ["ssp245", "ssp585"]:
        for year in YEAR_ORDER:
            for suffix in ["", "_high_damage", "_low_damage"]:
                usecols.append(f"dA_climate_{ssp}_{year}_1000ac{suffix}")
    for spec in CROP_SPECS.values():
        usecols.extend([spec["share"], spec["yield"]])

    df = pd.read_csv(KCAL_INPUT, usecols=usecols)
    df["id"] = pd.to_numeric(df["id"], errors="coerce").astype("Int64")
    df["year"] = pd.to_numeric(df["year"], errors="coerce")
    df["cert_crop_ma"] = pd.to_numeric(df["cert_crop_ma"], errors="coerce")

    cap2020 = (
        df.loc[df["year"] == 2020, ["id", "cert_crop_ma"]]
        .groupby("id")["cert_crop_ma"]
        .max()
    )
    cap0819 = (
        df.loc[df["year"].between(2008, 2019, inclusive="both"), ["id", "cert_crop_ma"]]
        .groupby("id")["cert_crop_ma"]
        .max()
    )
    ids = pd.Index(df["id"].dropna().unique(), name="id")
    cap2020 = cap2020.reindex(ids)
    cap0819 = cap0819.reindex(ids)

    use_2020 = cap2020.notna() & (cap2020 > 0)
    fallback = (~use_2020) & cap0819.notna() & (cap0819 > 0)

    cap_final = pd.Series(np.nan, index=ids, dtype="float64")
    cap_final.loc[use_2020] = cap2020.loc[use_2020].astype(float)
    cap_final.loc[fallback] = cap0819.loc[fallback].astype(float)

    cap_table = pd.DataFrame(
        {
            "id": ids.astype("int64"),
            "cap_cert_crop_ma_1000ac_final": cap_final.values,
        }
    )
    df = df.merge(cap_table, on="id", how="left")

    df_2020 = df[df["year"] == 2020].copy()
    df_base = (
        df_2020.sort_values(["id", "year"]).groupby("id", as_index=False).head(1).copy()
        if not df_2020.empty
        else df.sort_values(["id", "year"]).groupby("id", as_index=False).head(1).copy()
    )
    df_base["lrrsym"] = df_base["lrrsym"].astype(str).str.strip().str.upper()
    df_base["region_raw"] = df_base["lrrsym"].map(LRR_BIG3_MAP)
    df_base["region"] = df_base["region_raw"].map(REGION_LABEL_MAP)

    cap_ac = pd.to_numeric(df_base["cap_cert_crop_ma_1000ac_final"], errors="coerce") * 1000.0
    kcal_ac = kcal_per_acre_weighted(df_base)

    records = []
    for ssp in ["ssp245", "ssp585"]:
        for year in YEAR_ORDER:
            loss_mean = compute_loss_ac_from_da(get_da_series_1000ac(df_base, ssp, year, "mean"))
            loss_high = compute_loss_ac_from_da(get_da_series_1000ac(df_base, ssp, year, "high"))
            loss_low = compute_loss_ac_from_da(get_da_series_1000ac(df_base, ssp, year, "low"))

            loss_min = pd.concat([loss_high, loss_low], axis=1).min(axis=1)
            loss_max = pd.concat([loss_high, loss_low], axis=1).max(axis=1)

            grid_mean = apply_cap(loss_mean, cap_ac) * kcal_ac
            grid_min = apply_cap(loss_min, cap_ac) * kcal_ac
            grid_max = apply_cap(loss_max, cap_ac) * kcal_ac

            tmp = df_base[["region"]].copy()
            tmp["kcal_mean"] = pd.to_numeric(grid_mean, errors="coerce").fillna(0.0)
            tmp["kcal_min"] = pd.to_numeric(grid_min, errors="coerce").fillna(0.0)
            tmp["kcal_max"] = pd.to_numeric(grid_max, errors="coerce").fillna(0.0)

            by = (
                tmp.groupby("region", dropna=False)[["kcal_mean", "kcal_min", "kcal_max"]]
                .sum()
                .reset_index()
            )
            by = by[by["region"].notna()].copy()
            national_total = float(by["kcal_mean"].sum())
            by["scenario"] = {"ssp245": "SSP2-4.5", "ssp585": "SSP5-8.5"}[ssp]
            by["year"] = year
            by["kcal_total_1e13_unc_mean"] = by["kcal_mean"] / 1e13
            by["kcal_total_1e13_unc_low"] = by["kcal_min"] / 1e13
            by["kcal_total_1e13_unc_high"] = by["kcal_max"] / 1e13
            by["kcal_share_of_national_unc"] = by["kcal_mean"] / national_total if national_total > 0 else np.nan
            records.append(
                by[
                    [
                        "region",
                        "scenario",
                        "year",
                        "kcal_total_1e13_unc_mean",
                        "kcal_total_1e13_unc_low",
                        "kcal_total_1e13_unc_high",
                        "kcal_share_of_national_unc",
                    ]
                ]
            )

    kcal_unc = pd.concat(records, ignore_index=True)
    kcal_unc.to_csv(OUT_KCAL_CSV, index=False)
    return kcal_unc


def build_summary() -> pd.DataFrame:
    premium_mean = pd.read_csv(PREMIUM_MEAN)
    premium_unc = pd.read_csv(PREMIUM_UNC)
    kcal_total = pd.read_csv(KCAL_TOTAL)

    # Harmonize legacy "Southern Belt" name to "Western-Southern Belt"
    _rename = {"Southern Belt": "Western-Southern Belt"}
    premium_mean["region"] = premium_mean["region"].replace(_rename)
    premium_unc["region"] = premium_unc["region"].replace(_rename)
    if "LRR_Big3" in kcal_total.columns:
        kcal_total["LRR_Big3"] = kcal_total["LRR_Big3"].replace(_rename)

    kcal_unc = build_kcal_uncertainty_summary()

    premium = premium_unc.merge(
        premium_mean[
            [
                "region",
                "scenario",
                "year",
                "offset_capacity_pct_assuming_10pct_market",
            ]
        ],
        on=["region", "scenario", "year"],
        how="left",
    )

    kcal_total = kcal_total.rename(
        columns={"SSP": "ssp", "Year": "year", "LRR_Big3": "region_raw"}
    )
    kcal_total["scenario"] = kcal_total["ssp"].str.upper().str.replace("SSP", "SSP", regex=False)
    kcal_total["scenario"] = kcal_total["scenario"].replace(
        {
            "SSP245": "SSP2-4.5",
            "SSP585": "SSP5-8.5",
            "SSP126": "SSP1-2.6",
            "SSP370": "SSP3-7.0",
        }
    )
    kcal_total["region"] = kcal_total["region_raw"].map(REGION_LABEL_MAP)
    kcal_total = kcal_total[kcal_total["scenario"].isin(SCENARIO_ORDER)].copy()

    kcal = kcal_total.rename(
        columns={
            "kcal_loss_1e13": "kcal_total_1e13",
            "share_of_national": "kcal_share_of_national",
        }
    ).merge(
        kcal_unc,
        on=["region", "scenario", "year"],
        how="left",
    )

    summary = premium.merge(
        kcal[
            [
                "region",
                "scenario",
                "year",
                "kcal_total_1e13",
                "kcal_share_of_national",
                "kcal_total_1e13_unc_mean",
                "kcal_total_1e13_unc_low",
                "kcal_total_1e13_unc_high",
                "kcal_share_of_national_unc",
            ]
        ],
        on=["region", "scenario", "year"],
        how="left",
    )

    summary["market_benchmark_low"] = 5.0
    summary["market_benchmark_high"] = 10.0
    summary["adaptation_gap_vs_10pct"] = summary["premium_pct_mean"] - 10.0
    summary["panel_key"] = summary["scenario"] + "_" + summary["year"].astype(str)

    summary["region"] = pd.Categorical(summary["region"], REGION_ORDER, ordered=True)
    summary["scenario"] = pd.Categorical(summary["scenario"], SCENARIO_ORDER, ordered=True)
    summary = summary.sort_values(["region", "scenario", "year"]).reset_index(drop=True)
    summary.to_csv(OUT_CSV, index=False)
    return summary


def add_common_y_labels(ax: plt.Axes, region_centers: list[float]) -> None:
    ax.set_yticks(region_centers)
    ax.set_yticklabels([REGION_DISPLAY_LABELS[r] for r in REGION_ORDER], fontsize=20)
    ax.invert_yaxis()


def plot_panel_a(ax: plt.Axes, df: pd.DataFrame, region_centers: dict[str, float]) -> None:
    ax.axvspan(5, 10, color="#2ca02c", alpha=0.2, zorder=0)
    for y_sep in [0.5, 1.5]:
        ax.axhline(y_sep, color="#D9D9D9", lw=0.9, ls=(0, (2.5, 3.5)), zorder=0)
    ax.text(
        25.0,
        -0.42,
        "Projected market\nprice increase\n(5-10%)",
        fontsize=14,
        fontweight="semibold",
        color="#5F7F5F",
        va="top",
        ha="center",
    )

    for _, row in df.iterrows():
        style = STYLE_MAP[(str(row["scenario"]), int(row["year"]))]
        y = region_centers[str(row["region"])] + style["offset"]
        draw_interval(
            ax,
            y,
            row["premium_pct_low_damage"],
            row["premium_pct_high_damage"],
            color=style["color"],
            lw=2.3,
            alpha=0.82,
            cap=0.036,
        )
        ax.scatter(
            row["premium_pct_mean"],
            y,
            s=74,
            color=style["color"],
            marker=style["marker"],
            edgecolor="white",
            linewidth=1.0,
            zorder=3,
        )

    ax.set_title("(a) Required premium with uncertainty", fontsize=19.5, fontweight="bold", pad=11)
    ax.set_xlabel("Required premium (%)", fontsize=22)
    ax.set_xlim(0, 70)
    ax.set_xticks(np.arange(0, 71, 10))
    ax.grid(axis="x", color="#DDDDDD", lw=0.8)


def plot_panel_b(ax: plt.Axes, df: pd.DataFrame, region_centers: dict[str, float]) -> None:
    ax.axvline(100, color="#666666", lw=1.2, ls="--", zorder=1)
    for y_sep in [0.5, 1.5]:
        ax.axhline(y_sep, color="#D9D9D9", lw=0.9, ls=(0, (2.5, 3.5)), zorder=0)
    ax.text(
        100,
        0.5,
        "100% = fully covered",
        fontsize=19,
        color="#666666",
        va="center",
        ha="center",
        transform=ax.get_xaxis_transform(),
    )

    for _, row in df.iterrows():
        style = STYLE_MAP[(str(row["scenario"]), int(row["year"]))]
        y = region_centers[str(row["region"])] + style["offset"]
        coverage = min(float(row["offset_capacity_pct_assuming_10pct_market"]), 100.0)
        ax.scatter(
            coverage,
            y,
            s=92,
            color=style["color"],
            marker=style["marker"],
            edgecolor="white",
            linewidth=1.2,
            zorder=3,
        )
    ax.set_title("(b) Offset capacity under a 10% price increase", fontsize=19.5, fontweight="bold", pad=11)
    ax.set_xlabel("Offset capacity (% of required premium covered)\nunder a 10% projected price increase", fontsize=22)
    ax.set_xlim(0, 103)
    ax.set_xticks(np.arange(0, 101, 20))
    ax.grid(axis="x", color="#DDDDDD", lw=0.8)


def plot_panel_c(ax: plt.Axes, df: pd.DataFrame, region_centers: dict[str, float]) -> None:
    for y_sep in [0.5, 1.5]:
        ax.axhline(y_sep, color="#D9D9D9", lw=0.9, ls=(0, (2.5, 3.5)), zorder=0)
    for _, row in df.iterrows():
        style = STYLE_MAP[(str(row["scenario"]), int(row["year"]))]
        y = region_centers[str(row["region"])] + style["offset"]
        low = row["kcal_total_1e13_unc_low"]
        high = row["kcal_total_1e13_unc_high"]
        x = row["kcal_total_1e13"]
        if pd.notna(low) and pd.notna(high):
            draw_interval(ax, y, low, high, color=style["color"], lw=2.2, alpha=0.82, cap=0.028)
        size = 34 + 95 * float(row["kcal_share_of_national"])
        ax.scatter(
            x,
            y,
            s=size,
            color=style["color"],
            marker=style["marker"],
            edgecolor="white",
            linewidth=1.0,
            zorder=3,
        )

    ax.set_title("(c) Calorie loss and uncertainty", fontsize=19.5, fontweight="bold", pad=11)
    ax.set_xlabel("Calorie loss ($10^{13}$ kcal)", fontsize=22)
    ax.set_xlim(0, 7.4)
    ax.set_xticks(np.arange(0, 7.1, 1))
    ax.grid(axis="x", color="#DDDDDD", lw=0.8)


def make_figure(df: pd.DataFrame) -> None:
    plt.rcParams.update(
        {
            "font.family": "Arial",
            "font.sans-serif": ["Arial", "Liberation Sans", "DejaVu Sans"],
            "font.size": 16.5,
            "axes.spines.top": False,
            "axes.spines.right": False,
        }
    )

    fig, axes = plt.subplots(1, 3, figsize=(20, 7.4), sharey=True)
    region_centers = {region: idx for idx, region in enumerate(REGION_ORDER)}
    region_ticks = [region_centers[r] for r in REGION_ORDER]

    plot_panel_a(axes[0], df, region_centers)
    plot_panel_b(axes[1], df, region_centers)
    plot_panel_c(axes[2], df, region_centers)

    for ax in axes:
        add_common_y_labels(ax, region_ticks)
        ax.tick_params(axis="both", labelsize=20)

    legend_handles = [
        Line2D([0], [0], color="#78B7D6", lw=3.8, marker="o", markersize=10, markerfacecolor="#78B7D6", markeredgecolor="white", markeredgewidth=1.2, label="SSP245, 2050"),
        Line2D([0], [0], color="#2C6E9B", lw=3.8, marker="o", markersize=10, markerfacecolor="#2C6E9B", markeredgecolor="white", markeredgewidth=1.2, label="SSP245, 2100"),
        Line2D([0], [0], color="#F2A199", lw=3.8, marker="s", markersize=10, markerfacecolor="#F2A199", markeredgecolor="white", markeredgewidth=1.2, label="SSP585, 2050"),
        Line2D([0], [0], color="#C73E3A", lw=3.8, marker="s", markersize=10, markerfacecolor="#C73E3A", markeredgecolor="white", markeredgewidth=1.2, label="SSP585, 2100"),
    ]
    fig.legend(
        handles=legend_handles,
        loc="lower center",
        ncol=4,
        frameon=False,
        bbox_to_anchor=(0.535, 0.01),
        fontsize=22,
        handlelength=3.0,
        columnspacing=1.8,
        handletextpad=0.7,
    )

    fig.subplots_adjust(left=0.18, right=0.985, top=0.9, bottom=0.24, wspace=0.28)
    fig.savefig(OUT_PNG, dpi=300)
    fig.savefig(OUT_PDF)
    plt.close(fig)


def main() -> None:
    OUTDIR.mkdir(parents=True, exist_ok=True)
    summary = build_summary()
    make_figure(summary)
    print(f"wrote: {OUT_CSV}")
    print(f"wrote: {OUT_PNG}")
    print(f"wrote: {OUT_PDF}")


if __name__ == "__main__":
    main()
