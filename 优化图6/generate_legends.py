import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

DIVISION_COLORS = {
    "Corn belt": "#3E8FBF",
    "Lake states & Northern Plains": "#6AAE7A",
    "Southern Plains": "#C15D5A",
    "South East Central": "#8F74BC",
    "West: Mountain & Pacific": "#D1A21A",
    "Atlantic": "#C98D62",
    "Northeast": "#95A3B8",
}

SSP_COLORS = {
    "SSP1-2.6": "#52A958",
    "SSP2-4.5": "#A466B9",
    "SSP3-7.0": "#3C93C2",
    "SSP5-8.5": "#E32X1D"
}

# The true SSP colors extracted from R script:
# "#51B952", "#9A50A1", "#4293C4", "#E32A26"
SSP_TRUE_COLORS = {
    "SSP1-2.6": "#51B952",
    "SSP2-4.5": "#9A50A1",
    "SSP3-7.0": "#4293C4",
    "SSP5-8.5": "#E32A26"
}

def create_region_legend():
    fig = plt.figure(figsize=(32, 2.0))
    ax = fig.add_subplot(111)
    ax.axis("off")
    
    handles = [
        mpatches.Patch(color=color, label=region.replace("\n", " ").replace(":", ""))
        for region, color in DIVISION_COLORS.items()
    ]
    ax.legend(
        handles=handles,
        loc="center",
        ncol=len(DIVISION_COLORS),
        frameon=False,
        fontsize=35,
        handlelength=2.0,
        handleheight=2.0,
        columnspacing=1.5
    )
    fig.savefig("Master_Legend_Regions.png", dpi=400, bbox_inches="tight", pad_inches=0.1)
    print("Saved Region Legend.")

import matplotlib.lines as mlines

class RibbonHandler:
    def legend_artist(self, legend, orig_handle, fontsize, handlebox):
        x0, y0 = handlebox.xdescent, handlebox.ydescent
        width, height = handlebox.width, handlebox.height
        color = orig_handle
        # Background ribbon with 15% alpha shadow and partial height
        ribbon_h = height * 0.8
        ribbon_y = y0 + (height - ribbon_h) / 2
        rect = mpatches.Rectangle([x0, ribbon_y], width, ribbon_h, facecolor=color, alpha=0.15, edgecolor='none')
        handlebox.add_artist(rect)
        # Center solid line
        line = mlines.Line2D([x0, x0+width], [y0+height/2, y0+height/2], color=color, lw=8)
        handlebox.add_artist(line)
        return [rect, line]

def create_ssp_legend():
    fig = plt.figure(figsize=(42, 3.5))
    ax = fig.add_subplot(111)
    ax.axis("off")
    
    handles = [color for ssp, color in SSP_TRUE_COLORS.items()]
    labels = list(SSP_TRUE_COLORS.keys())
    
    ax.legend(
        handles=handles,
        labels=labels,
        loc="center",
        ncol=len(SSP_TRUE_COLORS),
        frameon=False,
        fontsize=48,
        handlelength=3.0,
        columnspacing=3.0,
        handler_map={str: RibbonHandler()}
    )
    fig.savefig("Master_Legend_SSPs.png", dpi=400, bbox_inches="tight", pad_inches=0.1)
    print("Saved SSP Legend.")

if __name__ == "__main__":
    plt.rcParams["font.family"] = "Arial"
    plt.rcParams["font.sans-serif"] = ["Arial", "Liberation Sans", "DejaVu Sans"]
    create_region_legend()
    create_ssp_legend()
