#!/usr/bin/env python3
"""
plot_generator.py — Academic-Quality Plot Generator for Garden Waste Treatment Research

Generates publication-ready figures with proper styling for environmental science
and engineering journals. Supports common chart types used in waste treatment studies.

Supported plot types:
    - bar      : Bar chart with error bars (treatment comparisons)
    - line     : Line chart with markers (kinetics / time series)
    - scatter  : Scatter plot with regression line (correlations)
    - heatmap  : Heatmap (correlation matrix, removal efficiencies)
    - box      : Box plot (distribution comparison)

Usage Examples:
    python plot_generator.py --file data.csv --type bar --x treatment --y removal_rate --output fig1.png
    python plot_generator.py --file data.csv --type line --x time --y concentration --hue temperature
    python plot_generator.py --file data.csv --type scatter --x pH --y removal_rate --regression
    python plot_generator.py --file data.csv --type heatmap --vars "pH,temp,dose,removal"
    python plot_generator.py --file data.csv --type box --x treatment --y yield --output fig2.tiff

Dependencies: numpy, pandas, matplotlib, seaborn, scipy (for regression)
"""

import argparse
import sys
import textwrap
import warnings
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

try:
    import pandas as pd
except ImportError:
    print("ERROR: 'pandas' is required. Install via: pip install pandas")
    sys.exit(1)

try:
    import matplotlib
    matplotlib.use("Agg")  # Non-interactive backend
    import matplotlib.pyplot as plt
    import matplotlib.ticker as mticker
except ImportError:
    print("ERROR: 'matplotlib' is required. Install via: pip install matplotlib")
    sys.exit(1)

try:
    import seaborn as sns
except ImportError:
    print("ERROR: 'seaborn' is required. Install via: pip install seaborn")
    sys.exit(1)


# ---------------------------------------------------------------------------
# Academic style configuration
# ---------------------------------------------------------------------------

# Journal figure widths (inches): single column ~3.5", double column ~7.0"
FIGURE_PRESETS = {
    "single": (3.5, 2.8),
    "1.5col": (5.5, 4.0),
    "double": (7.0, 5.0),
    "square": (5.0, 5.0),
    "wide":   (7.0, 3.5),
}

# Academic color palette — accessible and print-friendly
ACADEMIC_COLORS = [
    "#2166AC",  # blue
    "#B2182B",  # red
    "#4DAF4A",  # green
    "#FF7F00",  # orange
    "#984EA3",  # purple
    "#A65628",  # brown
    "#F781BF",  # pink
    "#999999",  # grey
]


def apply_academic_style() -> None:
    """
    Configure matplotlib/seaborn for academic publication quality.

    Uses Times New Roman (or serif fallback), appropriate font sizes, and
    clean axis styling suitable for Elsevier / Springer / ACS journals.
    """
    # Try Times New Roman; fall back to generic serif
    try:
        matplotlib.font_manager.findfont("Times New Roman", fallback_to_default=False)
        font_family = "Times New Roman"
    except Exception:
        font_family = "serif"

    style = {
        # Font
        "font.family": font_family if font_family == "serif" else "serif",
        "font.serif": [font_family, "DejaVu Serif", "Times New Roman"],
        "font.size": 10,
        "axes.titlesize": 11,
        "axes.labelsize": 10,
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
        "legend.fontsize": 9,
        # Lines and markers
        "lines.linewidth": 1.5,
        "lines.markersize": 6,
        # Axes
        "axes.linewidth": 0.8,
        "axes.edgecolor": "#333333",
        "axes.labelcolor": "#333333",
        "xtick.color": "#333333",
        "ytick.color": "#333333",
        "xtick.direction": "in",
        "ytick.direction": "in",
        "xtick.major.width": 0.8,
        "ytick.major.width": 0.8,
        "xtick.minor.visible": True,
        "ytick.minor.visible": True,
        # Grid
        "axes.grid": False,
        # Legend
        "legend.frameon": True,
        "legend.framealpha": 0.9,
        "legend.edgecolor": "#cccccc",
        # Figure
        "figure.dpi": 150,
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.05,
    }
    plt.rcParams.update(style)
    sns.set_palette(ACADEMIC_COLORS)


# ---------------------------------------------------------------------------
# Data loading
# ---------------------------------------------------------------------------

def load_data(filepath: str) -> pd.DataFrame:
    """Load CSV or Excel file into a pandas DataFrame."""
    path = Path(filepath)
    if not path.exists():
        print(f"ERROR: File not found: {filepath}")
        sys.exit(1)

    suffix = path.suffix.lower()
    try:
        if suffix == ".csv":
            df = pd.read_csv(path)
        elif suffix in (".xlsx", ".xls"):
            df = pd.read_excel(path)
        else:
            df = pd.read_csv(path)
    except Exception as exc:
        print(f"ERROR: Failed to load data: {exc}")
        sys.exit(1)

    print(f"Loaded {len(df)} rows × {len(df.columns)} columns from {filepath}")
    return df


# ---------------------------------------------------------------------------
# Plot functions
# ---------------------------------------------------------------------------

def plot_bar(df: pd.DataFrame, x: str, y: str, hue: Optional[str],
             figsize: Tuple[float, float], xlabel: str, ylabel: str,
             title: str) -> plt.Figure:
    """
    Bar chart with error bars — ideal for comparing treatment means.

    Error bars represent ± 1 standard deviation. If *hue* is specified,
    grouped bars are drawn.
    """
    fig, ax = plt.subplots(figsize=figsize)

    if hue:
        # Grouped bar chart via seaborn
        sns.barplot(data=df, x=x, y=y, hue=hue, ax=ax,
                    capsize=0.05, errwidth=1.0, edgecolor="black",
                    linewidth=0.6, errorbar="sd")
        ax.legend(title=hue)
    else:
        # Aggregate manually for cleaner control
        agg = df.groupby(x, sort=False)[y].agg(["mean", "std"]).reset_index()
        bars = ax.bar(range(len(agg)), agg["mean"],
                      yerr=agg["std"], capsize=4,
                      color=ACADEMIC_COLORS[:len(agg)],
                      edgecolor="black", linewidth=0.6,
                      error_kw={"elinewidth": 1.0})
        ax.set_xticks(range(len(agg)))
        ax.set_xticklabels(agg[x], rotation=45 if len(agg) > 6 else 0,
                           ha="right" if len(agg) > 6 else "center")

    ax.set_xlabel(xlabel or x)
    ax.set_ylabel(ylabel or y)
    if title:
        ax.set_title(title)
    ax.yaxis.set_minor_locator(mticker.AutoMinorLocator())
    return fig


def plot_line(df: pd.DataFrame, x: str, y: str, hue: Optional[str],
              figsize: Tuple[float, float], xlabel: str, ylabel: str,
              title: str) -> plt.Figure:
    """
    Line chart with markers — ideal for kinetics and time-series data.
    """
    fig, ax = plt.subplots(figsize=figsize)

    markers = ["o", "s", "^", "D", "v", "<", ">", "p"]

    if hue:
        groups = df[hue].unique()
        for idx, group in enumerate(groups):
            sub = df[df[hue] == group].sort_values(x)
            marker = markers[idx % len(markers)]
            ax.errorbar(sub[x], sub[y].values,
                        fmt=f"-{marker}", label=str(group),
                        color=ACADEMIC_COLORS[idx % len(ACADEMIC_COLORS)],
                        markersize=5, markeredgecolor="black",
                        markeredgewidth=0.5, linewidth=1.5)
        ax.legend(title=hue)
    else:
        sorted_df = df.sort_values(x)
        ax.plot(sorted_df[x], sorted_df[y], "-o",
                color=ACADEMIC_COLORS[0],
                markersize=5, markeredgecolor="black",
                markeredgewidth=0.5)

    ax.set_xlabel(xlabel or x)
    ax.set_ylabel(ylabel or y)
    if title:
        ax.set_title(title)
    ax.xaxis.set_minor_locator(mticker.AutoMinorLocator())
    ax.yaxis.set_minor_locator(mticker.AutoMinorLocator())
    return fig


def plot_scatter(df: pd.DataFrame, x: str, y: str, hue: Optional[str],
                 figsize: Tuple[float, float], xlabel: str, ylabel: str,
                 title: str, regression: bool = False) -> plt.Figure:
    """
    Scatter plot — optionally with linear regression line and R² annotation.
    """
    from scipy import stats as sp_stats

    fig, ax = plt.subplots(figsize=figsize)

    if hue:
        groups = df[hue].unique()
        for idx, group in enumerate(groups):
            sub = df[df[hue] == group]
            ax.scatter(sub[x], sub[y], label=str(group),
                       color=ACADEMIC_COLORS[idx % len(ACADEMIC_COLORS)],
                       edgecolors="black", linewidth=0.4, s=40, alpha=0.8)
        ax.legend(title=hue)
    else:
        ax.scatter(df[x], df[y], color=ACADEMIC_COLORS[0],
                   edgecolors="black", linewidth=0.4, s=40, alpha=0.8)

    # Regression line
    if regression:
        x_clean = df[[x, y]].dropna()
        slope, intercept, r, p, se = sp_stats.linregress(x_clean[x], x_clean[y])
        x_range = np.linspace(x_clean[x].min(), x_clean[x].max(), 100)
        ax.plot(x_range, slope * x_range + intercept, "--",
                color="#333333", linewidth=1.2)
        eq_text = f"y = {slope:.4f}x + {intercept:.4f}\nR² = {r**2:.4f}, p = {p:.4g}"
        ax.annotate(eq_text, xy=(0.05, 0.95), xycoords="axes fraction",
                    fontsize=8, verticalalignment="top",
                    bbox=dict(boxstyle="round,pad=0.3", facecolor="white",
                              edgecolor="#cccccc", alpha=0.9))

    ax.set_xlabel(xlabel or x)
    ax.set_ylabel(ylabel or y)
    if title:
        ax.set_title(title)
    ax.xaxis.set_minor_locator(mticker.AutoMinorLocator())
    ax.yaxis.set_minor_locator(mticker.AutoMinorLocator())
    return fig


def plot_heatmap(df: pd.DataFrame, variables: List[str],
                 figsize: Tuple[float, float], title: str,
                 method: str = "pearson") -> plt.Figure:
    """
    Heatmap of correlation matrix for selected numeric variables.
    """
    sub = df[variables].dropna()
    corr = sub.corr(method=method)

    fig, ax = plt.subplots(figsize=figsize)
    mask = np.triu(np.ones_like(corr, dtype=bool), k=1)
    sns.heatmap(corr, mask=mask, annot=True, fmt=".2f",
                cmap="RdBu_r", vmin=-1, vmax=1, square=True,
                linewidths=0.5, ax=ax,
                cbar_kws={"shrink": 0.8, "label": f"{method.title()} r"})
    if title:
        ax.set_title(title)
    return fig


def plot_box(df: pd.DataFrame, x: str, y: str, hue: Optional[str],
             figsize: Tuple[float, float], xlabel: str, ylabel: str,
             title: str) -> plt.Figure:
    """
    Box plot for distribution comparison across groups.
    """
    fig, ax = plt.subplots(figsize=figsize)

    box_kw = dict(
        data=df, x=x, y=y, ax=ax,
        linewidth=0.8, fliersize=3,
        boxprops=dict(edgecolor="black"),
        medianprops=dict(color="#B2182B", linewidth=1.5),
        whiskerprops=dict(color="black"),
        capprops=dict(color="black"),
    )
    if hue:
        box_kw["hue"] = hue

    sns.boxplot(**box_kw)

    # Overlay individual data points
    strip_kw = dict(data=df, x=x, y=y, ax=ax, size=3,
                    color="black", alpha=0.4, jitter=True)
    if hue:
        strip_kw["hue"] = hue
        strip_kw["dodge"] = True
        strip_kw["legend"] = False
    sns.stripplot(**strip_kw)

    ax.set_xlabel(xlabel or x)
    ax.set_ylabel(ylabel or y)
    if title:
        ax.set_title(title)
    ax.yaxis.set_minor_locator(mticker.AutoMinorLocator())
    return fig


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Academic-quality plot generator for garden waste treatment research.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""\
            Figure layout presets (--layout):
              single   3.5 × 2.8 in  (single journal column)
              1.5col   5.5 × 4.0 in  (1.5 column width)
              double   7.0 × 5.0 in  (double/full journal column)
              square   5.0 × 5.0 in
              wide     7.0 × 3.5 in  (panoramic)

            Examples:
              python plot_generator.py --file data.csv --type bar --x treatment --y removal_rate
              python plot_generator.py --file data.csv --type line --x time --y qt --hue temp --layout double
              python plot_generator.py --file data.csv --type scatter --x pH --y yield --regression
              python plot_generator.py --file data.csv --type heatmap --vars "pH,temp,dose,removal"
              python plot_generator.py --file data.csv --type box --x treatment --y yield --output fig.tiff
        """),
    )
    parser.add_argument("--file", "-f", required=True, help="Input data file (CSV/Excel)")
    parser.add_argument("--type", "-t", required=True,
                        choices=["bar", "line", "scatter", "heatmap", "box"],
                        help="Plot type")
    parser.add_argument("--x", help="X-axis column name")
    parser.add_argument("--y", help="Y-axis column name")
    parser.add_argument("--hue", help="Grouping column (for color coding)")
    parser.add_argument("--vars", help="Comma-separated column names (for heatmap)")
    parser.add_argument("--xlabel", default="", help="Custom X-axis label")
    parser.add_argument("--ylabel", default="", help="Custom Y-axis label")
    parser.add_argument("--title", default="", help="Plot title (leave blank for no title)")
    parser.add_argument("--layout", default="1.5col", choices=list(FIGURE_PRESETS.keys()),
                        help="Figure size preset (default: 1.5col)")
    parser.add_argument("--figsize", help="Custom figure size as 'W,H' in inches (overrides --layout)")
    parser.add_argument("--regression", action="store_true",
                        help="Add regression line to scatter plot")
    parser.add_argument("--corr-method", default="pearson",
                        choices=["pearson", "spearman"],
                        help="Correlation method for heatmap (default: pearson)")
    parser.add_argument("--output", "-o", default="figure.png",
                        help="Output file path (default: figure.png). Supports png, pdf, svg, tiff, eps")
    parser.add_argument("--dpi", type=int, default=300,
                        help="Output resolution in DPI (default: 300)")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    # Apply academic style
    apply_academic_style()

    # Load data
    df = load_data(args.file)

    # Figure size
    if args.figsize:
        try:
            w, h = [float(v) for v in args.figsize.split(",")]
            figsize = (w, h)
        except ValueError:
            parser.error("--figsize must be 'width,height' (e.g. '7.0,5.0')")
    else:
        figsize = FIGURE_PRESETS[args.layout]

    print(f"Figure size: {figsize[0]:.1f} × {figsize[1]:.1f} inches @ {args.dpi} DPI")

    # Validate required columns
    if args.type in ("bar", "line", "scatter", "box"):
        if not args.x or not args.y:
            parser.error(f"--x and --y are required for '{args.type}' plots")
        required = [args.x, args.y]
        if args.hue:
            required.append(args.hue)
        missing = [c for c in required if c not in df.columns]
        if missing:
            print(f"ERROR: Column(s) not found: {missing}")
            print(f"  Available: {list(df.columns)}")
            sys.exit(1)

    if args.type == "heatmap":
        if not args.vars:
            parser.error("--vars is required for heatmap (comma-separated column names)")

    # Generate plot
    fig = None
    if args.type == "bar":
        fig = plot_bar(df, args.x, args.y, args.hue, figsize,
                       args.xlabel, args.ylabel, args.title)
    elif args.type == "line":
        fig = plot_line(df, args.x, args.y, args.hue, figsize,
                        args.xlabel, args.ylabel, args.title)
    elif args.type == "scatter":
        fig = plot_scatter(df, args.x, args.y, args.hue, figsize,
                           args.xlabel, args.ylabel, args.title,
                           regression=args.regression)
    elif args.type == "heatmap":
        variables = [v.strip() for v in args.vars.split(",")]
        missing = [v for v in variables if v not in df.columns]
        if missing:
            print(f"ERROR: Column(s) not found: {missing}")
            sys.exit(1)
        fig = plot_heatmap(df, variables, figsize, args.title,
                           method=args.corr_method)
    elif args.type == "box":
        fig = plot_box(df, args.x, args.y, args.hue, figsize,
                       args.xlabel, args.ylabel, args.title)

    if fig is None:
        print("ERROR: No figure generated.")
        sys.exit(1)

    # Save figure
    output_path = Path(args.output)
    # Ensure the output suffix is valid for matplotlib
    valid_formats = {".png", ".pdf", ".svg", ".tiff", ".tif", ".eps", ".jpg", ".jpeg"}
    if output_path.suffix.lower() not in valid_formats:
        output_path = output_path.with_suffix(".png")

    fig.savefig(str(output_path), dpi=args.dpi, bbox_inches="tight",
                pad_inches=0.05, facecolor="white")
    plt.close(fig)
    print(f"Figure saved to {output_path} ({args.dpi} DPI)")


if __name__ == "__main__":
    main()
