#!/usr/bin/env python3
"""
rsm_designer.py — Response Surface Methodology Experiment Designer

Design and analyze RSM experiments for optimizing garden waste treatment
processes (e.g., pyrolysis temperature, time, reagent ratio).

Features:
    - Box-Behnken Design (BBD) for 3–5 factors
    - Central Composite Design (CCD) — face-centered, rotatable
    - Generate experiment run table (coded & actual values)
    - Fit full quadratic model from experimental results
    - ANOVA table with R², adjusted R², predicted R²
    - 3D response surface plots & contour plots
    - Numerical optimization to find optimal conditions

Usage Examples:
    python rsm_designer.py --design bbd --factors "temp:300-700,time:30-120,ratio:0.5-2.0"
    python rsm_designer.py --design ccd --factors "temp:300-700,time:30-120,ratio:0.5-2.0" --alpha face
    python rsm_designer.py --analyze --file results.csv --response "yield" \\
           --factors "temp,time,ratio" --surface-plot surface.png
    python rsm_designer.py --optimize --file results.csv --response "yield" \\
           --factors "temp,time,ratio" --goal maximize

Dependencies: numpy, scipy, pandas, matplotlib
"""

import argparse
import itertools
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
    from scipy import stats as sp_stats
    from scipy.optimize import minimize
except ImportError:
    print("ERROR: 'scipy' is required. Install via: pip install scipy")
    sys.exit(1)


# ---------------------------------------------------------------------------
# Factor parsing
# ---------------------------------------------------------------------------

def parse_factors(factor_str: str) -> List[Dict[str, Any]]:
    """
    Parse factor specification string.

    Format: "name1:low-high,name2:low-high,..."
    Returns list of dicts with keys: name, low, high, center
    """
    factors = []
    for part in factor_str.split(","):
        part = part.strip()
        if ":" not in part:
            # Just a name (for analysis mode)
            factors.append({"name": part, "low": None, "high": None, "center": None})
            continue
        name, rng = part.split(":", 1)
        low_s, high_s = rng.split("-", 1)
        # Handle negative low values like "-5-5" → tricky, use first dash wisely
        # Robust parsing: split from the right
        try:
            low = float(low_s)
            high = float(high_s)
        except ValueError:
            print(f"ERROR: Cannot parse factor range: '{part}'")
            sys.exit(1)
        factors.append({
            "name": name.strip(),
            "low": low,
            "high": high,
            "center": (low + high) / 2.0,
        })
    return factors


def coded_to_actual(coded: float, low: float, high: float) -> float:
    """Convert coded value (-1 to +1) to actual value."""
    center = (low + high) / 2.0
    half_range = (high - low) / 2.0
    return center + coded * half_range


def actual_to_coded(actual: float, low: float, high: float) -> float:
    """Convert actual value to coded value (-1 to +1)."""
    center = (low + high) / 2.0
    half_range = (high - low) / 2.0
    if abs(half_range) < 1e-12:
        return 0.0
    return (actual - center) / half_range


# ---------------------------------------------------------------------------
# Box-Behnken Design
# ---------------------------------------------------------------------------

def box_behnken_design(n_factors: int) -> np.ndarray:
    """
    Generate a Box-Behnken design matrix in coded values.

    Supports 3, 4, and 5 factors.
    The center point is included once (user can replicate).
    """
    if n_factors < 3 or n_factors > 5:
        print("ERROR: Box-Behnken design supports 3–5 factors.")
        sys.exit(1)

    runs = []
    # Generate all pairs of factors at ±1, others at 0
    factor_pairs = list(itertools.combinations(range(n_factors), 2))
    corner_points = list(itertools.product([-1, 1], repeat=2))

    for pair in factor_pairs:
        for corners in corner_points:
            row = [0] * n_factors
            row[pair[0]] = corners[0]
            row[pair[1]] = corners[1]
            runs.append(row)

    # Add center points (typically 3–5 replicates)
    n_center = max(3, n_factors)
    for _ in range(n_center):
        runs.append([0] * n_factors)

    return np.array(runs, dtype=float)


# ---------------------------------------------------------------------------
# Central Composite Design
# ---------------------------------------------------------------------------

def central_composite_design(n_factors: int, alpha: str = "rotatable") -> np.ndarray:
    """
    Generate a Central Composite Design (CCD) matrix in coded values.

    Parameters
    ----------
    n_factors : number of factors (2–5)
    alpha : 'rotatable', 'face' (face-centered, α=1), or 'orthogonal'

    Returns coded design matrix.
    """
    if n_factors < 2 or n_factors > 5:
        print("ERROR: CCD supports 2–5 factors.")
        sys.exit(1)

    # Factorial portion (full 2^k or fractional for k>=5)
    if n_factors <= 4:
        factorial_part = np.array(
            list(itertools.product([-1, 1], repeat=n_factors)), dtype=float
        )
    else:
        # 2^(5-1) half fraction for 5 factors
        full = np.array(list(itertools.product([-1, 1], repeat=n_factors - 1)), dtype=float)
        # Fifth column = product of first four (generator: E = ABCD)
        fifth = np.prod(full, axis=1, keepdims=True)
        factorial_part = np.hstack([full, fifth])

    n_f = len(factorial_part)

    # Alpha value
    if alpha == "face":
        a = 1.0
    elif alpha == "orthogonal":
        # Approximate orthogonal alpha
        a = ((np.sqrt(n_f * (n_factors + 1 + n_f) - n_f * n_factors)
              - n_f) / 2.0) ** 0.5
        a = max(a, 1.0)
    else:  # rotatable
        a = n_f ** 0.25

    # Axial (star) points
    axial_part = np.zeros((2 * n_factors, n_factors), dtype=float)
    for i in range(n_factors):
        axial_part[2 * i, i] = a
        axial_part[2 * i + 1, i] = -a

    # Center points
    n_center = max(3, n_factors + 1)
    center_part = np.zeros((n_center, n_factors), dtype=float)

    design = np.vstack([factorial_part, axial_part, center_part])
    return design


# ---------------------------------------------------------------------------
# Design table generation
# ---------------------------------------------------------------------------

def generate_design_table(design_matrix: np.ndarray,
                          factors: List[Dict[str, Any]],
                          randomize: bool = True) -> pd.DataFrame:
    """
    Convert coded design matrix to a DataFrame with coded and actual values.
    """
    n_runs, n_factors = design_matrix.shape

    # Optionally randomize run order
    if randomize:
        order = np.random.permutation(n_runs)
        design_matrix = design_matrix[order]

    data = {"Run": list(range(1, n_runs + 1))}

    # Coded columns
    for i, f in enumerate(factors):
        data[f"({f['name']}) coded"] = design_matrix[:, i]

    # Actual columns
    for i, f in enumerate(factors):
        if f["low"] is not None and f["high"] is not None:
            actual = [coded_to_actual(c, f["low"], f["high"])
                      for c in design_matrix[:, i]]
            data[f['name']] = [round(v, 4) for v in actual]
        else:
            data[f['name']] = design_matrix[:, i]

    # Response column (to be filled by experimenter)
    data["Response"] = [""] * n_runs

    return pd.DataFrame(data)


# ---------------------------------------------------------------------------
# Model fitting (full quadratic)
# ---------------------------------------------------------------------------

def build_model_matrix(X: np.ndarray) -> np.ndarray:
    """
    Build a full quadratic model matrix from coded factors.

    For k factors, the model includes:
        - Intercept (1)
        - Linear terms (x1, x2, ..., xk)
        - Interaction terms (x1*x2, x1*x3, ..., x(k-1)*xk)
        - Quadratic terms (x1², x2², ..., xk²)

    Total terms = 1 + k + k*(k-1)/2 + k = 1 + 2k + k*(k-1)/2
    """
    n, k = X.shape
    cols = [np.ones(n)]  # intercept
    term_names = ["Intercept"]

    # Linear
    for i in range(k):
        cols.append(X[:, i])
        term_names.append(f"X{i+1}")

    # Interaction
    for i, j in itertools.combinations(range(k), 2):
        cols.append(X[:, i] * X[:, j])
        term_names.append(f"X{i+1}·X{j+1}")

    # Quadratic
    for i in range(k):
        cols.append(X[:, i] ** 2)
        term_names.append(f"X{i+1}²")

    return np.column_stack(cols), term_names


def fit_quadratic_model(X_coded: np.ndarray, y: np.ndarray,
                        factor_names: List[str]) -> Dict[str, Any]:
    """
    Fit a full quadratic model via ordinary least squares.

    Returns a dict with coefficients, ANOVA table, R², etc.
    """
    M, term_names = build_model_matrix(X_coded)
    n, p = M.shape

    # Replace generic names with actual factor names
    name_map = {}
    for i, fn in enumerate(factor_names):
        name_map[f"X{i+1}"] = fn
    readable_names = []
    for tn in term_names:
        name = tn
        for key, val in sorted(name_map.items(), key=lambda x: -len(x[0])):
            name = name.replace(key, val)
        readable_names.append(name)

    if n <= p:
        print(f"WARNING: Not enough runs ({n}) for {p} model terms. "
              f"Need at least {p + 1} runs.")

    # OLS via normal equations
    try:
        beta = np.linalg.lstsq(M, y, rcond=None)[0]
    except np.linalg.LinAlgError:
        print("ERROR: Singular matrix — cannot fit model.")
        return {}

    y_pred = M @ beta
    y_mean = np.mean(y)

    # Sum of squares
    ss_total = np.sum((y - y_mean) ** 2)
    ss_reg = np.sum((y_pred - y_mean) ** 2)
    ss_res = np.sum((y - y_pred) ** 2)

    df_reg = p - 1
    df_res = n - p
    df_total = n - 1

    # R² metrics
    r_squared = 1 - ss_res / ss_total if ss_total > 0 else 0
    adj_r_squared = 1 - (ss_res / df_res) / (ss_total / df_total) if df_res > 0 and df_total > 0 else 0

    # Predicted R² via PRESS (leave-one-out)
    try:
        H = M @ np.linalg.pinv(M.T @ M) @ M.T
        h_diag = np.diag(H)
        press_residuals = (y - y_pred) / (1 - h_diag + 1e-12)
        press = np.sum(press_residuals ** 2)
        pred_r_squared = 1 - press / ss_total if ss_total > 0 else 0
    except Exception:
        pred_r_squared = float("nan")

    # F-test for overall model
    ms_reg = ss_reg / df_reg if df_reg > 0 else 0
    ms_res = ss_res / df_res if df_res > 0 else 1e-12
    f_stat = ms_reg / ms_res
    p_value = sp_stats.f.sf(f_stat, df_reg, df_res) if df_res > 0 else 1.0

    # Individual coefficient significance
    if df_res > 0:
        try:
            cov_matrix = ms_res * np.linalg.pinv(M.T @ M)
            se = np.sqrt(np.abs(np.diag(cov_matrix)))
        except Exception:
            se = np.zeros(p)
    else:
        se = np.zeros(p)

    t_stats = beta / (se + 1e-12)
    p_values = 2 * sp_stats.t.sf(np.abs(t_stats), df_res) if df_res > 0 else np.ones(p)

    return {
        "coefficients": beta,
        "term_names": readable_names,
        "se": se,
        "t_stats": t_stats,
        "p_values": p_values,
        "r_squared": r_squared,
        "adj_r_squared": adj_r_squared,
        "pred_r_squared": pred_r_squared,
        "f_stat": f_stat,
        "model_p": p_value,
        "ss_reg": ss_reg,
        "ss_res": ss_res,
        "ss_total": ss_total,
        "df_reg": df_reg,
        "df_res": df_res,
        "ms_reg": ms_reg,
        "ms_res": ms_res,
        "y_pred": y_pred,
        "model_matrix": M,
        "n_factors": len(factor_names),
        "factor_names": factor_names,
    }


def print_model_results(results: Dict[str, Any]) -> str:
    """Format and print the model fitting results."""
    lines: List[str] = ["=" * 80, "RSM Quadratic Model — ANOVA & Coefficients", "=" * 80]

    # Overall ANOVA
    lines.append("\n--- ANOVA Summary ---")
    lines.append(f"{'Source':<20} {'SS':<14} {'df':<6} {'MS':<14} {'F':<10} {'p-value'}")
    lines.append("-" * 70)
    lines.append(f"{'Model':<20} {results['ss_reg']:<14.4f} {results['df_reg']:<6} "
                 f"{results['ms_reg']:<14.4f} {results['f_stat']:<10.4f} {results['model_p']:.6f}")
    lines.append(f"{'Residual':<20} {results['ss_res']:<14.4f} {results['df_res']:<6} "
                 f"{results['ms_res']:<14.4f}")
    lines.append(f"{'Total':<20} {results['ss_total']:<14.4f} {results['df_reg'] + results['df_res']:<6}")

    lines.append(f"\n  R²           = {results['r_squared']:.4f}")
    lines.append(f"  Adjusted R²  = {results['adj_r_squared']:.4f}")
    lines.append(f"  Predicted R² = {results['pred_r_squared']:.4f}")

    # Coefficient table
    lines.append(f"\n--- Coefficient Estimates ---")
    lines.append(f"{'Term':<25} {'Coeff':<14} {'SE':<12} {'t':<10} {'p-value':<12} {'Sig.'}")
    lines.append("-" * 80)
    for i, name in enumerate(results["term_names"]):
        coef = results["coefficients"][i]
        se = results["se"][i]
        t = results["t_stats"][i]
        p = results["p_values"][i] if np.isscalar(results["p_values"]) == False else results["p_values"]
        if hasattr(p, "__len__"):
            p = p[i]
        sig = "***" if p < 0.001 else ("**" if p < 0.01 else ("*" if p < 0.05 else "ns"))
        lines.append(f"{name:<25} {coef:<+14.6f} {se:<12.6f} {t:<10.4f} {p:<12.6f} {sig}")

    result = "\n".join(lines)
    print(result)
    return result


# ---------------------------------------------------------------------------
# Plotting: 3D Surface & Contour
# ---------------------------------------------------------------------------

def plot_surface(results: Dict[str, Any], factor_x: int, factor_y: int,
                 factors: List[Dict[str, Any]],
                 output: str = "surface.png",
                 resolution: int = 50) -> None:
    """
    Generate 3D surface plot and 2D contour plot for two selected factors.

    Other factors are held at their center (coded = 0).
    """
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from mpl_toolkits.mplot3d import Axes3D
    except ImportError:
        print("[warning] matplotlib not available — skipping surface plot.")
        return

    beta = results["coefficients"]
    k = results["n_factors"]
    names = results["factor_names"]

    # Create coded grid
    x_range = np.linspace(-1, 1, resolution)
    y_range = np.linspace(-1, 1, resolution)
    X_grid, Y_grid = np.meshgrid(x_range, y_range)

    # Predict on grid
    Z_grid = np.zeros_like(X_grid)
    for i in range(resolution):
        for j in range(resolution):
            point = np.zeros(k)
            point[factor_x] = X_grid[i, j]
            point[factor_y] = Y_grid[i, j]
            M_point, _ = build_model_matrix(point.reshape(1, -1))
            Z_grid[i, j] = M_point @ beta

    # Convert axes to actual values
    fx = factors[factor_x]
    fy = factors[factor_y]
    if fx["low"] is not None:
        X_actual = coded_to_actual(X_grid, fx["low"], fx["high"])
        x_label = fx["name"]
    else:
        X_actual = X_grid
        x_label = names[factor_x]

    if fy["low"] is not None:
        Y_actual = coded_to_actual(Y_grid, fy["low"], fy["high"])
        y_label = fy["name"]
    else:
        Y_actual = Y_grid
        y_label = names[factor_y]

    # Create figure with 3D surface and 2D contour
    fig = plt.figure(figsize=(12, 5))

    # 3D Surface
    ax1 = fig.add_subplot(121, projection="3d")
    ax1.plot_surface(X_actual, Y_actual, Z_grid, cmap="viridis",
                     edgecolor="none", alpha=0.85)
    ax1.set_xlabel(x_label, fontsize=9, labelpad=8)
    ax1.set_ylabel(y_label, fontsize=9, labelpad=8)
    ax1.set_zlabel("Response", fontsize=9, labelpad=8)
    ax1.set_title("Response Surface", fontsize=11)
    ax1.tick_params(labelsize=8)

    # 2D Contour
    ax2 = fig.add_subplot(122)
    contour = ax2.contourf(X_actual, Y_actual, Z_grid, levels=20,
                           cmap="viridis")
    ax2.contour(X_actual, Y_actual, Z_grid, levels=10, colors="black",
                linewidths=0.5, alpha=0.5)
    cbar = plt.colorbar(contour, ax=ax2)
    cbar.set_label("Response", fontsize=9)
    ax2.set_xlabel(x_label, fontsize=10)
    ax2.set_ylabel(y_label, fontsize=10)
    ax2.set_title("Contour Plot", fontsize=11)

    plt.tight_layout()
    fig.savefig(output, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Surface/contour plot saved to {output}")


# ---------------------------------------------------------------------------
# Optimization
# ---------------------------------------------------------------------------

def optimize_response(results: Dict[str, Any], factors: List[Dict[str, Any]],
                      goal: str = "maximize") -> Dict[str, Any]:
    """
    Find optimal factor levels to maximize or minimize the response.

    Uses scipy.optimize.minimize within coded bounds [-1, 1].
    """
    beta = results["coefficients"]
    k = results["n_factors"]

    def predict(x_coded):
        M, _ = build_model_matrix(x_coded.reshape(1, -1))
        return (M @ beta)[0]

    def objective(x_coded):
        val = predict(x_coded)
        return -val if goal == "maximize" else val

    # Multi-start optimization
    best_result = None
    best_val = np.inf

    bounds = [(-1, 1)] * k
    for _ in range(50):
        x0 = np.random.uniform(-1, 1, k)
        res = minimize(objective, x0, method="L-BFGS-B", bounds=bounds)
        if res.fun < best_val:
            best_val = res.fun
            best_result = res

    if best_result is None:
        print("ERROR: Optimization failed.")
        return {}

    optimal_coded = best_result.x
    optimal_response = predict(optimal_coded)

    lines: List[str] = [
        "=" * 70,
        f"Optimization Result (goal: {goal})",
        "=" * 70,
        "",
        f"  {'Factor':<20} {'Coded':<12} {'Actual':<12}",
        "  " + "-" * 44,
    ]

    optimal_actual = {}
    for i, f in enumerate(factors):
        coded = optimal_coded[i]
        if f["low"] is not None:
            actual = coded_to_actual(coded, f["low"], f["high"])
        else:
            actual = coded
        optimal_actual[f["name"]] = actual
        lines.append(f"  {f['name']:<20} {coded:<+12.4f} {actual:<12.4f}")

    lines.append(f"\n  Predicted Response = {optimal_response:.4f}")

    result_text = "\n".join(lines)
    print(result_text)

    return {
        "optimal_coded": optimal_coded,
        "optimal_actual": optimal_actual,
        "predicted_response": optimal_response,
    }


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="RSM experiment designer and analyzer for garden waste treatment optimization.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""\
            Examples (Design):
              python rsm_designer.py --design bbd --factors "temp:300-700,time:30-120,ratio:0.5-2.0"
              python rsm_designer.py --design ccd --factors "temp:300-700,time:30-120,ratio:0.5-2.0" --alpha face

            Examples (Analyze):
              python rsm_designer.py --analyze --file results.csv --response "yield" \\
                     --factors "temp,time,ratio" --surface-plot surface.png

            Examples (Optimize):
              python rsm_designer.py --optimize --file results.csv --response "yield" \\
                     --factors "temp,time,ratio" --goal maximize

            Factor format for design: "name:low-high,name2:low-high,..."
            Factor format for analysis: "name1,name2,..." (column names in CSV)
        """),
    )
    # Mode
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--design", choices=["bbd", "ccd"],
                      help="Generate experimental design (bbd=Box-Behnken, ccd=CCD)")
    mode.add_argument("--analyze", action="store_true",
                      help="Analyze RSM results from experimental data")
    mode.add_argument("--optimize", action="store_true",
                      help="Find optimal conditions")

    # Common
    parser.add_argument("--factors", required=True,
                        help="Factor specification (see examples)")
    parser.add_argument("--file", "-f", help="Data file for analysis (CSV/Excel)")
    parser.add_argument("--response", "-r", help="Response variable column name")

    # Design options
    parser.add_argument("--alpha", default="rotatable",
                        choices=["rotatable", "face", "orthogonal"],
                        help="CCD alpha type (default: rotatable)")
    parser.add_argument("--no-randomize", action="store_true",
                        help="Do not randomize run order")

    # Analysis options
    parser.add_argument("--surface-plot", metavar="FILE",
                        help="Save 3D surface + contour plot")
    parser.add_argument("--surface-factors", metavar="I,J", default="0,1",
                        help="Factor indices for surface plot (default: '0,1')")

    # Optimization
    parser.add_argument("--goal", default="maximize",
                        choices=["maximize", "minimize"],
                        help="Optimization goal (default: maximize)")

    # Output
    parser.add_argument("--output", "-o", metavar="FILE",
                        help="Save design table or results to file")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    factors = parse_factors(args.factors)
    n_factors = len(factors)

    # ---- Design mode ----
    if args.design:
        print(f"\nGenerating {args.design.upper()} design for {n_factors} factors:")
        for f in factors:
            print(f"  {f['name']}: [{f['low']}, {f['high']}]")

        if args.design == "bbd":
            design = box_behnken_design(n_factors)
        else:
            design = central_composite_design(n_factors, alpha=args.alpha)

        table = generate_design_table(design, factors,
                                      randomize=not args.no_randomize)
        print(f"\nExperiment Design Table ({len(table)} runs):\n")
        print(table.to_string(index=False))

        if args.output:
            if args.output.endswith(".csv"):
                table.to_csv(args.output, index=False)
            elif args.output.endswith((".xlsx", ".xls")):
                table.to_excel(args.output, index=False)
            else:
                table.to_csv(args.output, index=False)
            print(f"\nDesign table saved to {args.output}")
        return

    # ---- Analysis mode ----
    if args.analyze or args.optimize:
        if not args.file or not args.response:
            parser.error("--file and --response are required for analysis/optimization")

        # Load data
        path = Path(args.file)
        if not path.exists():
            print(f"ERROR: File not found: {args.file}")
            sys.exit(1)

        if path.suffix.lower() == ".csv":
            df = pd.read_csv(path)
        else:
            df = pd.read_excel(path)

        print(f"Loaded {len(df)} rows from {args.file}")

        # Get factor columns
        factor_names = [f["name"] for f in factors]
        missing = [c for c in factor_names + [args.response] if c not in df.columns]
        if missing:
            print(f"ERROR: Column(s) not found: {missing}")
            print(f"  Available: {list(df.columns)}")
            sys.exit(1)

        X_raw = df[factor_names].values.astype(float)
        y = df[args.response].values.astype(float)

        # Convert to coded values if factor ranges are provided
        X_coded = np.zeros_like(X_raw)
        for i, f in enumerate(factors):
            if f["low"] is not None and f["high"] is not None:
                X_coded[:, i] = np.array([
                    actual_to_coded(v, f["low"], f["high"]) for v in X_raw[:, i]
                ])
            else:
                # Assume already coded or auto-code from min/max
                col_min = X_raw[:, i].min()
                col_max = X_raw[:, i].max()
                factors[i]["low"] = col_min
                factors[i]["high"] = col_max
                factors[i]["center"] = (col_min + col_max) / 2.0
                X_coded[:, i] = np.array([
                    actual_to_coded(v, col_min, col_max) for v in X_raw[:, i]
                ])

        # Fit model
        results = fit_quadratic_model(X_coded, y, factor_names)
        if not results:
            sys.exit(1)

        report = print_model_results(results)

        # Surface plot
        if args.surface_plot:
            try:
                fi, fj = [int(x) for x in args.surface_factors.split(",")]
            except ValueError:
                fi, fj = 0, 1
            plot_surface(results, fi, fj, factors, output=args.surface_plot)

        # Save report
        if args.output and args.analyze:
            with open(args.output, "w", encoding="utf-8") as fh:
                fh.write(report + "\n")
            print(f"Report saved to {args.output}")

        # Optimization
        if args.optimize:
            optimize_response(results, factors, goal=args.goal)

        return

    # No mode selected
    parser.print_help()


if __name__ == "__main__":
    main()
