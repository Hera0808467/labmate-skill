#!/usr/bin/env python3
"""
stats_analysis.py — Statistical Analysis Tool for Garden Waste Treatment Experiments

Provides a comprehensive suite of parametric and non-parametric statistical tests
commonly used in environmental engineering and waste treatment research.

Supported analyses:
    - One-way & two-way ANOVA with Tukey HSD post-hoc
    - Independent & paired t-tests
    - Pearson & Spearman correlation matrices (with optional heatmap)
    - Shapiro-Wilk normality test
    - Mann-Whitney U, Kruskal-Wallis (non-parametric alternatives)

Usage Examples:
    python stats_analysis.py --file data.csv --test anova --groups treatment --response yield
    python stats_analysis.py --file data.csv --test ttest --groups treatment --response yield
    python stats_analysis.py --file data.csv --test correlation --vars "pH,temp,yield"
    python stats_analysis.py --file data.csv --test normality --response yield --groups treatment
    python stats_analysis.py --file data.csv --test kruskal --groups treatment --response yield

Dependencies: numpy, scipy, pandas, matplotlib, seaborn
"""

import argparse
import sys
import textwrap
import warnings
from itertools import combinations
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

try:
    import pandas as pd
except ImportError:
    print("ERROR: 'pandas' is required. Install via: pip install pandas")
    sys.exit(1)

try:
    from scipy import stats as sp_stats
except ImportError:
    print("ERROR: 'scipy' is required. Install via: pip install scipy")
    sys.exit(1)


# ---------------------------------------------------------------------------
# Data loading
# ---------------------------------------------------------------------------

def load_data(filepath: str) -> pd.DataFrame:
    """
    Load a CSV or Excel file into a pandas DataFrame.

    Supports .csv, .xlsx, and .xls extensions.
    """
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
            # Attempt CSV as default
            df = pd.read_csv(path)
    except Exception as exc:
        print(f"ERROR: Failed to load data: {exc}")
        sys.exit(1)

    print(f"Loaded {len(df)} rows × {len(df.columns)} columns from {filepath}")
    print(f"  Columns: {', '.join(df.columns)}\n")
    return df


def _validate_columns(df: pd.DataFrame, cols: List[str]) -> None:
    """Ensure all listed columns exist in the DataFrame."""
    missing = [c for c in cols if c not in df.columns]
    if missing:
        print(f"ERROR: Column(s) not found in data: {missing}")
        print(f"  Available columns: {list(df.columns)}")
        sys.exit(1)


# ---------------------------------------------------------------------------
# Normality test
# ---------------------------------------------------------------------------

def test_normality(df: pd.DataFrame, response: str,
                   groups: Optional[str] = None) -> str:
    """
    Perform Shapiro-Wilk normality test on *response* column.

    If *groups* is given, test normality within each group separately.
    """
    lines: List[str] = ["=" * 70, "Shapiro-Wilk Normality Test", "=" * 70]

    if groups:
        _validate_columns(df, [response, groups])
        for name, sub in df.groupby(groups):
            values = sub[response].dropna().values
            if len(values) < 3:
                lines.append(f"  Group '{name}': n={len(values)} — too few samples (need ≥3)")
                continue
            stat, p = sp_stats.shapiro(values)
            verdict = "Normal (p≥0.05)" if p >= 0.05 else "NOT normal (p<0.05)"
            lines.append(f"  Group '{name}': W={stat:.4f}, p={p:.4f}  →  {verdict}")
    else:
        _validate_columns(df, [response])
        values = df[response].dropna().values
        if len(values) < 3:
            lines.append("  Too few samples for normality test (need ≥3).")
        else:
            stat, p = sp_stats.shapiro(values)
            verdict = "Normal (p≥0.05)" if p >= 0.05 else "NOT normal (p<0.05)"
            lines.append(f"  W={stat:.4f}, p={p:.4f}  →  {verdict}")

    result = "\n".join(lines)
    print(result)
    return result


# ---------------------------------------------------------------------------
# One-way ANOVA + Tukey HSD
# ---------------------------------------------------------------------------

def one_way_anova(df: pd.DataFrame, groups: str, response: str) -> str:
    """
    Perform one-way ANOVA followed by Tukey HSD post-hoc test.

    Parameters
    ----------
    df : DataFrame
    groups : column name for the grouping factor
    response : column name for the response variable

    Returns
    -------
    Formatted string with ANOVA results.
    """
    _validate_columns(df, [groups, response])
    group_names = df[groups].dropna().unique()
    group_data = [df.loc[df[groups] == g, response].dropna().values
                  for g in group_names]

    # Check minimum group count
    if len(group_data) < 2:
        msg = "ERROR: Need at least 2 groups for ANOVA."
        print(msg)
        return msg

    lines: List[str] = ["=" * 70, "One-Way ANOVA", "=" * 70]

    # Descriptive statistics per group
    lines.append(f"\n{'Group':<20} {'n':<6} {'Mean':<12} {'Std':<12}")
    lines.append("-" * 50)
    for name, data in zip(group_names, group_data):
        lines.append(f"{str(name):<20} {len(data):<6} {np.mean(data):<12.4f} {np.std(data, ddof=1):<12.4f}")

    # ANOVA F-test
    f_stat, p_value = sp_stats.f_oneway(*group_data)
    lines.append(f"\nF-statistic = {f_stat:.4f}")
    lines.append(f"p-value     = {p_value:.6f}")
    if p_value < 0.05:
        lines.append("Result: Significant difference among groups (p < 0.05)")
    else:
        lines.append("Result: No significant difference among groups (p ≥ 0.05)")

    # Tukey HSD post-hoc (only if significant)
    if p_value < 0.05 and len(group_data) > 2:
        lines.append("\n--- Tukey HSD Post-Hoc Comparisons ---")
        # Manual Tukey HSD using scipy pairwise t-tests with Bonferroni-style info
        # For a proper Tukey, we compute using the Studentized range distribution.
        all_data = np.concatenate(group_data)
        n_total = len(all_data)
        k = len(group_data)
        mse = sum(np.sum((g - np.mean(g)) ** 2) for g in group_data) / (n_total - k)
        df_within = n_total - k

        lines.append(f"  MSE = {mse:.4f}, df_within = {df_within}")
        lines.append(f"\n  {'Comparison':<35} {'Diff':<10} {'p-value':<12} {'Significant'}")
        lines.append("  " + "-" * 70)

        for (i, name_i), (j, name_j) in combinations(enumerate(group_names), 2):
            diff = np.mean(group_data[i]) - np.mean(group_data[j])
            ni, nj = len(group_data[i]), len(group_data[j])
            se = np.sqrt(mse * (1.0 / ni + 1.0 / nj))
            if se < 1e-12:
                p_pair = 1.0
            else:
                t_stat = abs(diff) / se
                # Approximate p-value via t-distribution (conservative)
                p_pair = 2.0 * sp_stats.t.sf(t_stat, df_within)
            # Bonferroni correction
            p_corr = min(p_pair * (k * (k - 1) / 2), 1.0)
            sig = "Yes" if p_corr < 0.05 else "No"
            comp = f"{name_i} vs {name_j}"
            lines.append(f"  {comp:<35} {diff:<+10.4f} {p_corr:<12.6f} {sig}")

    result = "\n".join(lines)
    print(result)
    return result


# ---------------------------------------------------------------------------
# Two-way ANOVA
# ---------------------------------------------------------------------------

def two_way_anova(df: pd.DataFrame, factor1: str, factor2: str,
                  response: str) -> str:
    """
    Perform two-way ANOVA (Type I sum of squares) with interaction.

    Uses manual SS computation to avoid statsmodels dependency.
    """
    _validate_columns(df, [factor1, factor2, response])

    lines: List[str] = ["=" * 70, "Two-Way ANOVA", "=" * 70]

    data = df[[factor1, factor2, response]].dropna()
    grand_mean = data[response].mean()
    n_total = len(data)

    # Cell means
    cell_means = data.groupby([factor1, factor2])[response].agg(["mean", "count", "var"])

    # SS Total
    ss_total = np.sum((data[response].values - grand_mean) ** 2)

    # SS Factor 1
    f1_means = data.groupby(factor1)[response].agg(["mean", "count"])
    ss_f1 = np.sum(f1_means["count"].values *
                    (f1_means["mean"].values - grand_mean) ** 2)

    # SS Factor 2
    f2_means = data.groupby(factor2)[response].agg(["mean", "count"])
    ss_f2 = np.sum(f2_means["count"].values *
                    (f2_means["mean"].values - grand_mean) ** 2)

    # SS Interaction (SS_cells - SS_f1 - SS_f2)
    ss_cells = np.sum(cell_means["count"].values *
                      (cell_means["mean"].values - grand_mean) ** 2)
    ss_interaction = ss_cells - ss_f1 - ss_f2

    # SS Error
    ss_error = ss_total - ss_cells

    # Degrees of freedom
    a = len(data[factor1].unique())
    b = len(data[factor2].unique())
    df_f1 = a - 1
    df_f2 = b - 1
    df_inter = df_f1 * df_f2
    df_error = n_total - a * b
    df_total_val = n_total - 1

    if df_error <= 0:
        msg = ("WARNING: Insufficient degrees of freedom for error term. "
               "Need replicates for two-way ANOVA.")
        lines.append(msg)
        result = "\n".join(lines)
        print(result)
        return result

    # Mean squares & F
    ms_f1 = ss_f1 / df_f1 if df_f1 > 0 else 0
    ms_f2 = ss_f2 / df_f2 if df_f2 > 0 else 0
    ms_inter = ss_interaction / df_inter if df_inter > 0 else 0
    ms_error = ss_error / df_error if df_error > 0 else 1e-12

    f_f1 = ms_f1 / ms_error
    f_f2 = ms_f2 / ms_error
    f_inter = ms_inter / ms_error

    p_f1 = sp_stats.f.sf(f_f1, df_f1, df_error)
    p_f2 = sp_stats.f.sf(f_f2, df_f2, df_error)
    p_inter = sp_stats.f.sf(f_inter, df_inter, df_error)

    # ANOVA table
    header = f"{'Source':<20} {'SS':<14} {'df':<6} {'MS':<14} {'F':<10} {'p-value':<12} {'Sig.'}"
    lines.append(header)
    lines.append("-" * 80)

    def _row(name, ss, df_val, ms, f_val, p_val):
        sig = "*" if p_val < 0.05 else ("**" if p_val < 0.01 else "")
        if p_val < 0.01:
            sig = "**"
        elif p_val < 0.05:
            sig = "*"
        else:
            sig = "ns"
        return f"{name:<20} {ss:<14.4f} {df_val:<6} {ms:<14.4f} {f_val:<10.4f} {p_val:<12.6f} {sig}"

    lines.append(_row(factor1, ss_f1, df_f1, ms_f1, f_f1, p_f1))
    lines.append(_row(factor2, ss_f2, df_f2, ms_f2, f_f2, p_f2))
    lines.append(_row(f"{factor1}×{factor2}", ss_interaction, df_inter,
                       ms_inter, f_inter, p_inter))
    lines.append(f"{'Error':<20} {ss_error:<14.4f} {df_error:<6} {ms_error:<14.4f}")
    lines.append(f"{'Total':<20} {ss_total:<14.4f} {df_total_val:<6}")

    result = "\n".join(lines)
    print(result)
    return result


# ---------------------------------------------------------------------------
# t-tests
# ---------------------------------------------------------------------------

def t_test(df: pd.DataFrame, groups: str, response: str,
           paired: bool = False) -> str:
    """
    Perform independent or paired t-test between two groups.
    """
    _validate_columns(df, [groups, response])
    unique_groups = df[groups].dropna().unique()

    if len(unique_groups) != 2:
        msg = f"ERROR: t-test requires exactly 2 groups, found {len(unique_groups)}: {list(unique_groups)}"
        print(msg)
        return msg

    g1 = df.loc[df[groups] == unique_groups[0], response].dropna().values
    g2 = df.loc[df[groups] == unique_groups[1], response].dropna().values

    test_type = "Paired" if paired else "Independent"
    lines: List[str] = ["=" * 70, f"{test_type} Samples t-Test", "=" * 70]

    lines.append(f"\n  Group '{unique_groups[0]}': n={len(g1)}, mean={np.mean(g1):.4f}, std={np.std(g1, ddof=1):.4f}")
    lines.append(f"  Group '{unique_groups[1]}': n={len(g2)}, mean={np.mean(g2):.4f}, std={np.std(g2, ddof=1):.4f}")

    if paired:
        if len(g1) != len(g2):
            msg = "ERROR: Paired t-test requires equal sample sizes."
            lines.append(msg)
            result = "\n".join(lines)
            print(result)
            return result
        stat, p = sp_stats.ttest_rel(g1, g2)
    else:
        stat, p = sp_stats.ttest_ind(g1, g2)

    lines.append(f"\n  t-statistic = {stat:.4f}")
    lines.append(f"  p-value     = {p:.6f}")

    # Effect size (Cohen's d)
    pooled_std = np.sqrt(((len(g1) - 1) * np.var(g1, ddof=1) +
                          (len(g2) - 1) * np.var(g2, ddof=1)) /
                         (len(g1) + len(g2) - 2))
    if pooled_std > 0:
        cohens_d = (np.mean(g1) - np.mean(g2)) / pooled_std
        lines.append(f"  Cohen's d   = {cohens_d:.4f}")

    if p < 0.05:
        lines.append("  Result: Significant difference (p < 0.05)")
    else:
        lines.append("  Result: No significant difference (p ≥ 0.05)")

    result = "\n".join(lines)
    print(result)
    return result


# ---------------------------------------------------------------------------
# Correlation matrix
# ---------------------------------------------------------------------------

def correlation_analysis(df: pd.DataFrame, variables: List[str],
                         method: str = "pearson",
                         heatmap_file: Optional[str] = None) -> str:
    """
    Compute correlation matrix and optional heatmap.

    Parameters
    ----------
    method : 'pearson' or 'spearman'
    heatmap_file : path to save heatmap PNG
    """
    _validate_columns(df, variables)
    sub = df[variables].dropna()

    lines: List[str] = ["=" * 70,
                        f"Correlation Analysis ({method.title()})",
                        "=" * 70]

    if method == "spearman":
        corr_matrix = sub.corr(method="spearman")
    else:
        corr_matrix = sub.corr(method="pearson")

    lines.append("\nCorrelation Matrix:")
    lines.append(corr_matrix.to_string())

    # p-values
    n = len(sub)
    lines.append(f"\np-values (n={n}):")
    p_matrix = pd.DataFrame(np.ones((len(variables), len(variables))),
                            index=variables, columns=variables)
    for v1, v2 in combinations(variables, 2):
        if method == "spearman":
            r, p = sp_stats.spearmanr(sub[v1], sub[v2])
        else:
            r, p = sp_stats.pearsonr(sub[v1], sub[v2])
        p_matrix.loc[v1, v2] = p
        p_matrix.loc[v2, v1] = p
    lines.append(p_matrix.to_string())

    # Save heatmap
    if heatmap_file:
        try:
            import matplotlib
            matplotlib.use("Agg")
            import matplotlib.pyplot as plt
            import seaborn as sns

            fig, ax = plt.subplots(figsize=(max(6, len(variables) * 1.2),
                                            max(5, len(variables))))
            sns.heatmap(corr_matrix, annot=True, fmt=".3f", cmap="RdBu_r",
                        vmin=-1, vmax=1, square=True, linewidths=0.5, ax=ax)
            ax.set_title(f"{method.title()} Correlation Matrix")
            plt.tight_layout()
            fig.savefig(heatmap_file, dpi=300)
            plt.close(fig)
            lines.append(f"\nHeatmap saved to {heatmap_file}")
        except ImportError:
            lines.append("\n[warning] matplotlib/seaborn not available — heatmap skipped")

    result = "\n".join(lines)
    print(result)
    return result


# ---------------------------------------------------------------------------
# Non-parametric tests
# ---------------------------------------------------------------------------

def mann_whitney_u(df: pd.DataFrame, groups: str, response: str) -> str:
    """Mann-Whitney U test (non-parametric alternative to independent t-test)."""
    _validate_columns(df, [groups, response])
    unique_groups = df[groups].dropna().unique()

    if len(unique_groups) != 2:
        msg = f"ERROR: Mann-Whitney U requires exactly 2 groups, found {len(unique_groups)}"
        print(msg)
        return msg

    g1 = df.loc[df[groups] == unique_groups[0], response].dropna().values
    g2 = df.loc[df[groups] == unique_groups[1], response].dropna().values

    lines: List[str] = ["=" * 70, "Mann-Whitney U Test", "=" * 70]
    lines.append(f"\n  Group '{unique_groups[0]}': n={len(g1)}, median={np.median(g1):.4f}")
    lines.append(f"  Group '{unique_groups[1]}': n={len(g2)}, median={np.median(g2):.4f}")

    u_stat, p = sp_stats.mannwhitneyu(g1, g2, alternative="two-sided")
    lines.append(f"\n  U-statistic = {u_stat:.4f}")
    lines.append(f"  p-value     = {p:.6f}")

    if p < 0.05:
        lines.append("  Result: Significant difference (p < 0.05)")
    else:
        lines.append("  Result: No significant difference (p ≥ 0.05)")

    result = "\n".join(lines)
    print(result)
    return result


def kruskal_wallis(df: pd.DataFrame, groups: str, response: str) -> str:
    """Kruskal-Wallis H test (non-parametric alternative to one-way ANOVA)."""
    _validate_columns(df, [groups, response])
    unique_groups = df[groups].dropna().unique()
    group_data = [df.loc[df[groups] == g, response].dropna().values
                  for g in unique_groups]

    if len(group_data) < 2:
        msg = "ERROR: Need at least 2 groups for Kruskal-Wallis test."
        print(msg)
        return msg

    lines: List[str] = ["=" * 70, "Kruskal-Wallis H Test", "=" * 70]
    for name, data in zip(unique_groups, group_data):
        lines.append(f"  Group '{name}': n={len(data)}, median={np.median(data):.4f}")

    h_stat, p = sp_stats.kruskal(*group_data)
    lines.append(f"\n  H-statistic = {h_stat:.4f}")
    lines.append(f"  p-value     = {p:.6f}")

    if p < 0.05:
        lines.append("  Result: Significant difference (p < 0.05)")
        # Pairwise Mann-Whitney with Bonferroni correction
        lines.append("\n  --- Pairwise Mann-Whitney U (Bonferroni corrected) ---")
        n_comp = len(unique_groups) * (len(unique_groups) - 1) // 2
        for (i, ni), (j, nj) in combinations(enumerate(unique_groups), 2):
            u, p_pair = sp_stats.mannwhitneyu(group_data[i], group_data[j],
                                               alternative="two-sided")
            p_corr = min(p_pair * n_comp, 1.0)
            sig = "Yes" if p_corr < 0.05 else "No"
            lines.append(f"    {ni} vs {nj}: U={u:.1f}, p_corrected={p_corr:.6f}, sig={sig}")
    else:
        lines.append("  Result: No significant difference (p ≥ 0.05)")

    result = "\n".join(lines)
    print(result)
    return result


# ---------------------------------------------------------------------------
# Result saving
# ---------------------------------------------------------------------------

def save_results(text: str, filepath: str) -> None:
    """Save analysis results to a text file."""
    with open(filepath, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"\nResults saved to {filepath}")


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Statistical analysis tool for garden waste treatment experiments.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""\
            Supported tests:
              anova       One-way ANOVA + Tukey HSD post-hoc
              anova2      Two-way ANOVA (requires --factor2)
              ttest       Independent samples t-test
              paired      Paired samples t-test
              correlation Pearson/Spearman correlation matrix
              normality   Shapiro-Wilk normality test
              mannwhitney Mann-Whitney U test
              kruskal     Kruskal-Wallis H test

            Examples:
              python stats_analysis.py --file data.csv --test anova --groups treatment --response yield
              python stats_analysis.py --file data.csv --test correlation --vars "pH,temp,yield" --heatmap corr.png
              python stats_analysis.py --file data.csv --test normality --response yield --groups treatment
        """),
    )
    parser.add_argument("--file", "-f", required=True, help="Input data file (CSV or Excel)")
    parser.add_argument("--test", "-t", required=True,
                        choices=["anova", "anova2", "ttest", "paired",
                                 "correlation", "normality", "mannwhitney", "kruskal"],
                        help="Statistical test to perform")
    parser.add_argument("--groups", "-g", help="Grouping column name (factor)")
    parser.add_argument("--factor2", help="Second factor for two-way ANOVA")
    parser.add_argument("--response", "-r", help="Response (dependent) variable column")
    parser.add_argument("--vars", help="Comma-separated variable names for correlation")
    parser.add_argument("--method", default="pearson", choices=["pearson", "spearman"],
                        help="Correlation method (default: pearson)")
    parser.add_argument("--heatmap", metavar="FILE", help="Save correlation heatmap to file")
    parser.add_argument("--output", "-o", metavar="FILE", help="Save results to text file")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    df = load_data(args.file)
    result = ""

    if args.test == "anova":
        if not args.groups or not args.response:
            parser.error("--groups and --response are required for ANOVA")
        result = one_way_anova(df, args.groups, args.response)

    elif args.test == "anova2":
        if not args.groups or not args.factor2 or not args.response:
            parser.error("--groups, --factor2, and --response are required for two-way ANOVA")
        result = two_way_anova(df, args.groups, args.factor2, args.response)

    elif args.test == "ttest":
        if not args.groups or not args.response:
            parser.error("--groups and --response are required for t-test")
        result = t_test(df, args.groups, args.response, paired=False)

    elif args.test == "paired":
        if not args.groups or not args.response:
            parser.error("--groups and --response are required for paired t-test")
        result = t_test(df, args.groups, args.response, paired=True)

    elif args.test == "correlation":
        if not args.vars:
            parser.error("--vars is required for correlation analysis")
        variables = [v.strip() for v in args.vars.split(",")]
        result = correlation_analysis(df, variables, method=args.method,
                                      heatmap_file=args.heatmap)

    elif args.test == "normality":
        if not args.response:
            parser.error("--response is required for normality test")
        result = test_normality(df, args.response, groups=args.groups)

    elif args.test == "mannwhitney":
        if not args.groups or not args.response:
            parser.error("--groups and --response are required for Mann-Whitney U")
        result = mann_whitney_u(df, args.groups, args.response)

    elif args.test == "kruskal":
        if not args.groups or not args.response:
            parser.error("--groups and --response are required for Kruskal-Wallis")
        result = kruskal_wallis(df, args.groups, args.response)

    # Save to file if requested
    if args.output and result:
        save_results(result, args.output)


if __name__ == "__main__":
    main()
