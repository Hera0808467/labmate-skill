#!/usr/bin/env python3
"""
kinetics_fitter.py — Kinetics & Thermodynamics Fitting Tool

Non-linear curve fitting for adsorption kinetics, isotherms, thermodynamic
parameters, and TGA kinetics — commonly used in garden waste treatment,
biochar adsorption, and composting research.

Supported Models:
    Kinetics:   pseudo-first-order (pfo), pseudo-second-order (pso),
                Elovich, intraparticle diffusion (ipd)
    Isotherms:  Langmuir, Freundlich, Temkin, Dubinin-Radushkevich (dr)
    Thermo:     van 't Hoff plot (ΔG°, ΔH°, ΔS°)
    TGA:        Coats-Redfern method

Usage Examples:
    python kinetics_fitter.py --file data.csv --model pso --time-col "time" --qt-col "qt"
    python kinetics_fitter.py --file data.csv --model langmuir --ce-col "Ce" --qe-col "qe"
    python kinetics_fitter.py --file data.csv --model vanthoff --temp-col "T" --kd-col "Kd"
    python kinetics_fitter.py --file tga.csv --model coats-redfern --temp-col "T" --alpha-col "alpha"
    python kinetics_fitter.py --file data.csv --model all-kinetics --time-col "time" --qt-col "qt"

Dependencies: numpy, scipy, pandas, matplotlib
"""

import argparse
import sys
import textwrap
import warnings
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

import numpy as np

try:
    import pandas as pd
except ImportError:
    print("ERROR: 'pandas' is required. Install via: pip install pandas")
    sys.exit(1)

try:
    from scipy.optimize import curve_fit
    from scipy import stats as sp_stats
except ImportError:
    print("ERROR: 'scipy' is required. Install via: pip install scipy")
    sys.exit(1)

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
except ImportError:
    plt = None  # Plotting will be skipped


# ---------------------------------------------------------------------------
# Data loading
# ---------------------------------------------------------------------------

def load_data(filepath: str) -> pd.DataFrame:
    """Load CSV or Excel data."""
    path = Path(filepath)
    if not path.exists():
        print(f"ERROR: File not found: {filepath}")
        sys.exit(1)
    suffix = path.suffix.lower()
    try:
        if suffix == ".csv":
            return pd.read_csv(path)
        elif suffix in (".xlsx", ".xls"):
            return pd.read_excel(path)
        else:
            return pd.read_csv(path)
    except Exception as exc:
        print(f"ERROR: Cannot load file: {exc}")
        sys.exit(1)


# ---------------------------------------------------------------------------
# Fitting infrastructure
# ---------------------------------------------------------------------------

def fit_model(func: Callable, xdata: np.ndarray, ydata: np.ndarray,
              p0: Optional[list] = None, bounds: Tuple = (-np.inf, np.inf),
              maxfev: int = 10000) -> Dict[str, Any]:
    """
    Fit a model function via non-linear least squares.

    Returns dict with: popt, pcov, r_squared, rmse, sse, aic, bic
    """
    try:
        popt, pcov = curve_fit(func, xdata, ydata, p0=p0, bounds=bounds,
                               maxfev=maxfev)
    except RuntimeError as exc:
        print(f"  [warning] Curve fitting failed: {exc}")
        return {}
    except ValueError as exc:
        print(f"  [warning] Invalid input for fitting: {exc}")
        return {}

    y_pred = func(xdata, *popt)
    residuals = ydata - y_pred
    ss_res = np.sum(residuals ** 2)
    ss_tot = np.sum((ydata - np.mean(ydata)) ** 2)
    r_squared = 1 - ss_res / ss_tot if ss_tot > 0 else 0

    n = len(ydata)
    k = len(popt)  # number of parameters
    rmse = np.sqrt(ss_res / n)

    # AIC and BIC
    if n > k + 1:
        aic = n * np.log(ss_res / n) + 2 * k
        bic = n * np.log(ss_res / n) + k * np.log(n)
    else:
        aic = bic = float("nan")

    # Parameter standard errors
    perr = np.sqrt(np.diag(pcov)) if pcov is not None else np.zeros(k)

    return {
        "popt": popt,
        "pcov": pcov,
        "perr": perr,
        "r_squared": r_squared,
        "rmse": rmse,
        "sse": ss_res,
        "aic": aic,
        "bic": bic,
        "y_pred": y_pred,
    }


# ===========================================================================
# ADSORPTION KINETICS MODELS
# ===========================================================================

def pfo_model(t: np.ndarray, qe: float, k1: float) -> np.ndarray:
    """Pseudo-first-order kinetic model: qt = qe * (1 - exp(-k1*t))"""
    return qe * (1.0 - np.exp(-k1 * t))


def pso_model(t: np.ndarray, qe: float, k2: float) -> np.ndarray:
    """Pseudo-second-order kinetic model: qt = qe²·k2·t / (1 + qe·k2·t)"""
    return (qe ** 2 * k2 * t) / (1.0 + qe * k2 * t)


def elovich_model(t: np.ndarray, alpha: float, beta: float) -> np.ndarray:
    """Elovich model: qt = (1/beta) * ln(1 + alpha*beta*t)"""
    return (1.0 / beta) * np.log(1.0 + alpha * beta * t)


def ipd_model(t: np.ndarray, ki: float, C: float) -> np.ndarray:
    """Intraparticle diffusion (Weber-Morris): qt = ki * t^0.5 + C"""
    return ki * np.sqrt(t) + C


KINETICS_MODELS = {
    "pfo": {
        "func": pfo_model,
        "name": "Pseudo-First-Order",
        "params": ["qe (mg/g)", "k1 (1/min)"],
        "p0": None,  # auto-estimated
        "bounds": (0, np.inf),
        "equation": "qt = qe·(1 − exp(−k₁·t))",
    },
    "pso": {
        "func": pso_model,
        "name": "Pseudo-Second-Order",
        "params": ["qe (mg/g)", "k2 (g/mg·min)"],
        "p0": None,
        "bounds": (0, np.inf),
        "equation": "qt = qe²·k₂·t / (1 + qe·k₂·t)",
    },
    "elovich": {
        "func": elovich_model,
        "name": "Elovich",
        "params": ["α (mg/g·min)", "β (g/mg)"],
        "p0": [1.0, 0.1],
        "bounds": (1e-10, np.inf),
        "equation": "qt = (1/β)·ln(1 + α·β·t)",
    },
    "ipd": {
        "func": ipd_model,
        "name": "Intraparticle Diffusion",
        "params": ["ki (mg/g·min^0.5)", "C (mg/g)"],
        "p0": None,
        "bounds": ([-np.inf, -np.inf], [np.inf, np.inf]),
        "equation": "qt = ki·t^0.5 + C",
    },
}


def fit_kinetics(t: np.ndarray, qt: np.ndarray, model_key: str) -> Dict[str, Any]:
    """Fit a kinetics model to experimental data."""
    if model_key not in KINETICS_MODELS:
        print(f"ERROR: Unknown kinetics model '{model_key}'")
        return {}

    spec = KINETICS_MODELS[model_key]
    func = spec["func"]

    # Auto-estimate initial parameters
    p0 = spec["p0"]
    if p0 is None:
        qe_est = qt.max() * 1.1
        if model_key == "pfo":
            p0 = [qe_est, 0.01]
        elif model_key == "pso":
            p0 = [qe_est, 0.001]
        elif model_key == "ipd":
            p0 = [qt.max() / np.sqrt(t.max()), qt.min()]

    result = fit_model(func, t, qt, p0=p0, bounds=spec["bounds"])
    if result:
        result["model_name"] = spec["name"]
        result["param_names"] = spec["params"]
        result["equation"] = spec["equation"]
    return result


# ===========================================================================
# ADSORPTION ISOTHERM MODELS
# ===========================================================================

def langmuir_model(Ce: np.ndarray, qm: float, KL: float) -> np.ndarray:
    """Langmuir isotherm: qe = qm·KL·Ce / (1 + KL·Ce)"""
    return (qm * KL * Ce) / (1.0 + KL * Ce)


def freundlich_model(Ce: np.ndarray, KF: float, n: float) -> np.ndarray:
    """Freundlich isotherm: qe = KF · Ce^(1/n)"""
    return KF * np.power(Ce, 1.0 / n)


def temkin_model(Ce: np.ndarray, AT: float, bT: float) -> np.ndarray:
    """Temkin isotherm: qe = (RT/bT) · ln(AT·Ce)
    Simplified with RT/bT as a single parameter B."""
    # We fit B and AT directly
    return (1.0 / bT) * np.log(AT * Ce + 1e-12)


def dr_model(Ce: np.ndarray, qm: float, beta: float) -> np.ndarray:
    """
    Dubinin-Radushkevich isotherm:
        ε = RT·ln(1 + 1/Ce)     (Polanyi potential)
        qe = qm · exp(-β·ε²)

    Here we assume T ≈ 298 K and R = 8.314 J/(mol·K) unless overridden.
    β in mol²/kJ², ε in kJ/mol.
    """
    R = 8.314e-3  # kJ/(mol·K)
    T = 298.0
    epsilon = R * T * np.log(1.0 + 1.0 / (Ce + 1e-12))
    return qm * np.exp(-beta * epsilon ** 2)


ISOTHERM_MODELS = {
    "langmuir": {
        "func": langmuir_model,
        "name": "Langmuir",
        "params": ["qm (mg/g)", "KL (L/mg)"],
        "p0": None,
        "bounds": (1e-10, np.inf),
        "equation": "qe = qm·KL·Ce / (1 + KL·Ce)",
    },
    "freundlich": {
        "func": freundlich_model,
        "name": "Freundlich",
        "params": ["KF (mg/g)(L/mg)^(1/n)", "n"],
        "p0": None,
        "bounds": (1e-10, np.inf),
        "equation": "qe = KF·Ce^(1/n)",
    },
    "temkin": {
        "func": temkin_model,
        "name": "Temkin",
        "params": ["AT (L/mg)", "bT (J/mol)"],
        "p0": [1.0, 1.0],
        "bounds": (1e-10, np.inf),
        "equation": "qe = (RT/bT)·ln(AT·Ce)",
    },
    "dr": {
        "func": dr_model,
        "name": "Dubinin-Radushkevich",
        "params": ["qm (mg/g)", "β (mol²/kJ²)"],
        "p0": None,
        "bounds": (1e-10, np.inf),
        "equation": "qe = qm·exp(−β·ε²)",
    },
}


def fit_isotherm(Ce: np.ndarray, qe: np.ndarray, model_key: str) -> Dict[str, Any]:
    """Fit an isotherm model to experimental data."""
    if model_key not in ISOTHERM_MODELS:
        print(f"ERROR: Unknown isotherm model '{model_key}'")
        return {}

    spec = ISOTHERM_MODELS[model_key]
    func = spec["func"]

    p0 = spec["p0"]
    if p0 is None:
        qm_est = qe.max() * 1.2
        if model_key == "langmuir":
            p0 = [qm_est, 0.1]
        elif model_key == "freundlich":
            p0 = [qe.mean(), 2.0]
        elif model_key == "dr":
            p0 = [qm_est, 1.0]

    result = fit_model(func, Ce, qe, p0=p0, bounds=spec["bounds"])
    if result:
        result["model_name"] = spec["name"]
        result["param_names"] = spec["params"]
        result["equation"] = spec["equation"]

        # For Langmuir, also compute RL (separation factor)
        if model_key == "langmuir":
            KL = result["popt"][1]
            C0_max = Ce.max()
            RL = 1.0 / (1.0 + KL * C0_max)
            result["extra"] = f"  Separation factor RL = {RL:.4f} (at C0={C0_max:.2f})"
            if RL < 0:
                result["extra"] += "  → Unfavorable"
            elif RL == 0:
                result["extra"] += "  → Irreversible"
            elif 0 < RL < 1:
                result["extra"] += "  → Favorable"
            elif RL == 1:
                result["extra"] += "  → Linear"
            else:
                result["extra"] += "  → Unfavorable"

        # For D-R, compute mean free energy E
        if model_key == "dr":
            beta = result["popt"][1]
            if beta > 0:
                E = 1.0 / np.sqrt(2.0 * beta)
                result["extra"] = f"  Mean free energy E = {E:.4f} kJ/mol"
                if E < 8:
                    result["extra"] += " (physical adsorption)"
                elif 8 <= E <= 16:
                    result["extra"] += " (ion exchange)"
                else:
                    result["extra"] += " (chemical adsorption)"

    return result


# ===========================================================================
# THERMODYNAMIC ANALYSIS (Van 't Hoff)
# ===========================================================================

def vanthoff_analysis(T_celsius: np.ndarray, Kd: np.ndarray) -> Dict[str, Any]:
    """
    Van 't Hoff thermodynamic analysis.

    Plots ln(Kd) vs. 1/T and computes ΔH°, ΔS°, ΔG° at each temperature.
    T is in Celsius (converted to Kelvin internally).
    Kd is the distribution coefficient (dimensionless or L/g).
    """
    R = 8.314  # J/(mol·K)
    T_K = T_celsius + 273.15
    inv_T = 1.0 / T_K
    ln_Kd = np.log(Kd)

    # Linear regression: ln(Kd) = -ΔH°/(R·T) + ΔS°/R
    slope, intercept, r, p, se = sp_stats.linregress(inv_T, ln_Kd)
    delta_H = -slope * R  # J/mol
    delta_S = intercept * R  # J/(mol·K)

    # ΔG° at each temperature
    delta_G = delta_H - T_K * delta_S  # J/mol

    lines: List[str] = [
        "=" * 70,
        "Thermodynamic Parameters (Van 't Hoff Analysis)",
        "=" * 70,
        "",
        f"  Linear fit: ln(Kd) = {slope:.4f} · (1/T) + {intercept:.4f}",
        f"  R² = {r**2:.4f}",
        "",
        f"  ΔH° = {delta_H:.2f} J/mol = {delta_H/1000:.4f} kJ/mol",
        f"  ΔS° = {delta_S:.4f} J/(mol·K)",
        "",
        f"  {'T (°C)':<10} {'T (K)':<10} {'Kd':<12} {'ΔG° (kJ/mol)':<15}",
        "  " + "-" * 50,
    ]

    for i in range(len(T_celsius)):
        lines.append(
            f"  {T_celsius[i]:<10.1f} {T_K[i]:<10.2f} "
            f"{Kd[i]:<12.4f} {delta_G[i]/1000:<15.4f}"
        )

    # Interpretation
    lines.append("")
    if delta_H > 0:
        lines.append("  ΔH° > 0 → Endothermic process")
    else:
        lines.append("  ΔH° < 0 → Exothermic process")

    if delta_S > 0:
        lines.append("  ΔS° > 0 → Increased randomness at solid-liquid interface")
    else:
        lines.append("  ΔS° < 0 → Decreased randomness at interface")

    result_text = "\n".join(lines)
    print(result_text)

    return {
        "delta_H": delta_H,
        "delta_S": delta_S,
        "delta_G": delta_G,
        "r_squared": r ** 2,
        "slope": slope,
        "intercept": intercept,
        "inv_T": inv_T,
        "ln_Kd": ln_Kd,
        "T_K": T_K,
        "text": result_text,
    }


# ===========================================================================
# TGA KINETICS — Coats-Redfern Method
# ===========================================================================

def coats_redfern(T_celsius: np.ndarray, alpha: np.ndarray,
                  n: float = 1.0) -> Dict[str, Any]:
    """
    Coats-Redfern method for TGA kinetic analysis.

    For reaction order n=1:
        ln[-ln(1-α)/T²] = ln(AR/(βEa)) - Ea/(RT)

    For n≠1:
        ln[(1-(1-α)^(1-n)) / ((1-n)T²)] = ln(AR/(βEa)) - Ea/(RT)

    Plots the LHS vs 1/T to find Ea (activation energy) and A (pre-exponential).
    """
    R = 8.314  # J/(mol·K)
    T_K = T_celsius + 273.15

    # Filter valid alpha (0 < alpha < 1)
    mask = (alpha > 0.01) & (alpha < 0.99) & (T_K > 0)
    T_K = T_K[mask]
    alpha = alpha[mask]

    if len(T_K) < 3:
        print("ERROR: Not enough valid data points for Coats-Redfern analysis.")
        return {}

    inv_T = 1.0 / T_K

    if abs(n - 1.0) < 0.01:
        # First-order
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            lhs = np.log(-np.log(1.0 - alpha) / T_K ** 2)
    else:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            lhs = np.log((1.0 - (1.0 - alpha) ** (1.0 - n)) /
                         ((1.0 - n) * T_K ** 2))

    # Remove any NaN/Inf
    valid = np.isfinite(lhs) & np.isfinite(inv_T)
    inv_T = inv_T[valid]
    lhs = lhs[valid]

    if len(inv_T) < 3:
        print("ERROR: Too few valid points after filtering.")
        return {}

    # Linear regression
    slope, intercept, r, p, se = sp_stats.linregress(inv_T, lhs)
    Ea = -slope * R  # J/mol

    lines: List[str] = [
        "=" * 70,
        f"Coats-Redfern Analysis (reaction order n={n})",
        "=" * 70,
        "",
        f"  Slope     = {slope:.4f}",
        f"  Intercept = {intercept:.4f}",
        f"  R²        = {r**2:.4f}",
        "",
        f"  Activation Energy  Ea = {Ea:.2f} J/mol = {Ea/1000:.4f} kJ/mol",
        f"  ln(AR/βEa)         = {intercept:.4f}",
    ]

    result_text = "\n".join(lines)
    print(result_text)

    return {
        "Ea": Ea,
        "r_squared": r ** 2,
        "slope": slope,
        "intercept": intercept,
        "inv_T": inv_T,
        "lhs": lhs,
        "text": result_text,
    }


# ===========================================================================
# Result printing and LaTeX table generation
# ===========================================================================

def print_fit_result(result: Dict[str, Any], model_key: str = "") -> str:
    """Format and print a single model fitting result."""
    if not result:
        return "  Fitting failed.\n"

    lines: List[str] = [
        f"\n  --- {result.get('model_name', model_key)} ---",
        f"  Equation: {result.get('equation', 'N/A')}",
        "",
    ]

    # Parameters
    popt = result["popt"]
    perr = result.get("perr", np.zeros_like(popt))
    param_names = result.get("param_names", [f"p{i}" for i in range(len(popt))])

    for i, name in enumerate(param_names):
        lines.append(f"    {name:<30} = {popt[i]:<14.6f}  ± {perr[i]:.6f}")

    lines.append("")
    lines.append(f"    R²   = {result['r_squared']:.6f}")
    lines.append(f"    RMSE = {result['rmse']:.6f}")
    lines.append(f"    SSE  = {result['sse']:.6f}")
    lines.append(f"    AIC  = {result['aic']:.4f}")
    lines.append(f"    BIC  = {result['bic']:.4f}")

    if "extra" in result:
        lines.append(result["extra"])

    text = "\n".join(lines)
    print(text)
    return text


def generate_latex_table(results: Dict[str, Dict[str, Any]],
                         caption: str = "Model fitting parameters") -> str:
    """Generate a LaTeX table summarizing all fitted models."""
    lines = [
        r"\begin{table}[htbp]",
        r"\centering",
        f"\\caption{{{caption}}}",
        r"\begin{tabular}{lccc}",
        r"\hline",
        r"Model & Parameter & Value & R$^2$ \\",
        r"\hline",
    ]

    for model_key, result in results.items():
        if not result:
            continue
        name = result.get("model_name", model_key)
        r2 = result.get("r_squared", 0)
        popt = result["popt"]
        param_names = result.get("param_names", [])

        for i, pname in enumerate(param_names):
            # Clean parameter name for LaTeX
            pname_clean = pname.replace("_", r"\_").replace("²", r"$^2$")
            if i == 0:
                lines.append(f"{name} & {pname_clean} & {popt[i]:.4f} & {r2:.4f} \\\\")
            else:
                lines.append(f" & {pname_clean} & {popt[i]:.4f} & \\\\")

    lines.extend([
        r"\hline",
        r"\end{tabular}",
        r"\end{table}",
    ])
    return "\n".join(lines)


# ===========================================================================
# Plotting
# ===========================================================================

def plot_kinetics_fit(t: np.ndarray, qt: np.ndarray,
                      results: Dict[str, Dict[str, Any]],
                      output: str = "kinetics_fit.png") -> None:
    """Plot experimental data with fitted kinetics curves."""
    if plt is None:
        print("[warning] matplotlib not available — skipping plot.")
        return

    colors = ["#2166AC", "#B2182B", "#4DAF4A", "#FF7F00", "#984EA3"]
    markers_cycle = ["o", "s", "^", "D"]

    fig, ax = plt.subplots(figsize=(5.5, 4.0))

    # Experimental data
    ax.scatter(t, qt, c="black", s=30, zorder=5, label="Experimental",
               edgecolors="black", linewidth=0.5)

    # Fitted curves
    t_smooth = np.linspace(t.min(), t.max(), 200)
    for idx, (model_key, result) in enumerate(results.items()):
        if not result:
            continue
        spec = KINETICS_MODELS.get(model_key, ISOTHERM_MODELS.get(model_key, {}))
        if not spec:
            continue
        func = spec["func"]
        y_smooth = func(t_smooth, *result["popt"])
        r2 = result["r_squared"]
        label = f"{result['model_name']} (R²={r2:.4f})"
        ax.plot(t_smooth, y_smooth, color=colors[idx % len(colors)],
                linewidth=1.5, label=label)

    ax.set_xlabel("Time (min)", fontsize=10)
    ax.set_ylabel("qt (mg/g)", fontsize=10)
    ax.legend(fontsize=8, frameon=True)
    plt.tight_layout()
    fig.savefig(output, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Kinetics plot saved to {output}")


def plot_isotherm_fit(Ce: np.ndarray, qe: np.ndarray,
                      results: Dict[str, Dict[str, Any]],
                      output: str = "isotherm_fit.png") -> None:
    """Plot experimental data with fitted isotherm curves."""
    if plt is None:
        print("[warning] matplotlib not available — skipping plot.")
        return

    colors = ["#2166AC", "#B2182B", "#4DAF4A", "#FF7F00"]

    fig, ax = plt.subplots(figsize=(5.5, 4.0))

    ax.scatter(Ce, qe, c="black", s=30, zorder=5, label="Experimental",
               edgecolors="black", linewidth=0.5)

    Ce_smooth = np.linspace(max(Ce.min(), 0.001), Ce.max(), 200)
    for idx, (model_key, result) in enumerate(results.items()):
        if not result:
            continue
        spec = ISOTHERM_MODELS.get(model_key)
        if not spec:
            continue
        func = spec["func"]
        y_smooth = func(Ce_smooth, *result["popt"])
        r2 = result["r_squared"]
        label = f"{result['model_name']} (R²={r2:.4f})"
        ax.plot(Ce_smooth, y_smooth, color=colors[idx % len(colors)],
                linewidth=1.5, label=label)

    ax.set_xlabel("Ce (mg/L)", fontsize=10)
    ax.set_ylabel("qe (mg/g)", fontsize=10)
    ax.legend(fontsize=8, frameon=True)
    plt.tight_layout()
    fig.savefig(output, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Isotherm plot saved to {output}")


def plot_vanthoff(result: Dict[str, Any], output: str = "vanthoff.png") -> None:
    """Plot van 't Hoff linear fit (ln Kd vs 1/T)."""
    if plt is None or not result:
        return

    inv_T = result["inv_T"]
    ln_Kd = result["ln_Kd"]
    slope = result["slope"]
    intercept = result["intercept"]
    r2 = result["r_squared"]

    fig, ax = plt.subplots(figsize=(5.0, 4.0))
    ax.scatter(inv_T * 1000, ln_Kd, c="black", s=40, zorder=5,
               edgecolors="black", linewidth=0.5)

    x_line = np.linspace(inv_T.min(), inv_T.max(), 100)
    ax.plot(x_line * 1000, slope * x_line + intercept, "--",
            color="#B2182B", linewidth=1.5)

    ax.set_xlabel("1000/T (K⁻¹)", fontsize=10)
    ax.set_ylabel("ln(Kd)", fontsize=10)
    ax.annotate(f"R² = {r2:.4f}\nΔH° = {result['delta_H']/1000:.2f} kJ/mol\n"
                f"ΔS° = {result['delta_S']:.2f} J/(mol·K)",
                xy=(0.05, 0.95), xycoords="axes fraction",
                fontsize=8, verticalalignment="top",
                bbox=dict(boxstyle="round,pad=0.3", facecolor="white",
                          edgecolor="#cccccc"))
    plt.tight_layout()
    fig.savefig(output, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Van 't Hoff plot saved to {output}")


def plot_coats_redfern(result: Dict[str, Any],
                       output: str = "coats_redfern.png") -> None:
    """Plot Coats-Redfern linear fit."""
    if plt is None or not result:
        return

    inv_T = result["inv_T"]
    lhs = result["lhs"]
    slope = result["slope"]
    intercept = result["intercept"]
    r2 = result["r_squared"]

    fig, ax = plt.subplots(figsize=(5.0, 4.0))
    ax.scatter(inv_T * 1000, lhs, c="black", s=40, zorder=5,
               edgecolors="black", linewidth=0.5)

    x_line = np.linspace(inv_T.min(), inv_T.max(), 100)
    ax.plot(x_line * 1000, slope * x_line + intercept, "--",
            color="#B2182B", linewidth=1.5)

    ax.set_xlabel("1000/T (K⁻¹)", fontsize=10)
    ax.set_ylabel("ln[−ln(1−α)/T²]", fontsize=10)
    ax.annotate(f"R² = {r2:.4f}\nEa = {result['Ea']/1000:.2f} kJ/mol",
                xy=(0.05, 0.05), xycoords="axes fraction",
                fontsize=8, verticalalignment="bottom",
                bbox=dict(boxstyle="round,pad=0.3", facecolor="white",
                          edgecolor="#cccccc"))
    plt.tight_layout()
    fig.savefig(output, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Coats-Redfern plot saved to {output}")


# ===========================================================================
# CLI entry point
# ===========================================================================

ALL_MODELS = (
    list(KINETICS_MODELS.keys()) +
    list(ISOTHERM_MODELS.keys()) +
    ["all-kinetics", "all-isotherms", "vanthoff", "coats-redfern"]
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Kinetics & thermodynamics fitting tool for garden waste treatment research.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""\
            Available models:
              Kinetics:    pfo, pso, elovich, ipd, all-kinetics
              Isotherms:   langmuir, freundlich, temkin, dr, all-isotherms
              Thermo:      vanthoff
              TGA:         coats-redfern

            Examples:
              python kinetics_fitter.py --file data.csv --model pso --time-col time --qt-col qt
              python kinetics_fitter.py --file data.csv --model all-kinetics --time-col time --qt-col qt
              python kinetics_fitter.py --file data.csv --model langmuir --ce-col Ce --qe-col qe
              python kinetics_fitter.py --file data.csv --model all-isotherms --ce-col Ce --qe-col qe
              python kinetics_fitter.py --file data.csv --model vanthoff --temp-col T --kd-col Kd
              python kinetics_fitter.py --file tga.csv --model coats-redfern --temp-col T --alpha-col alpha
        """),
    )
    parser.add_argument("--file", "-f", required=True, help="Input data file (CSV/Excel)")
    parser.add_argument("--model", "-m", required=True, choices=ALL_MODELS,
                        help="Model to fit")

    # Column names
    parser.add_argument("--time-col", default="time",
                        help="Time column name (kinetics, default: 'time')")
    parser.add_argument("--qt-col", default="qt",
                        help="qt column name (kinetics, default: 'qt')")
    parser.add_argument("--ce-col", default="Ce",
                        help="Ce column name (isotherms, default: 'Ce')")
    parser.add_argument("--qe-col", default="qe",
                        help="qe column name (isotherms, default: 'qe')")
    parser.add_argument("--temp-col", default="T",
                        help="Temperature column (°C) for thermodynamics/TGA")
    parser.add_argument("--kd-col", default="Kd",
                        help="Distribution coefficient column for van 't Hoff")
    parser.add_argument("--alpha-col", default="alpha",
                        help="Conversion fraction column for Coats-Redfern")

    # Options
    parser.add_argument("--reaction-order", type=float, default=1.0,
                        help="Reaction order for Coats-Redfern (default: 1.0)")
    parser.add_argument("--plot", "-p", metavar="FILE",
                        help="Save fitted plot to file")
    parser.add_argument("--latex", action="store_true",
                        help="Generate LaTeX table of parameters")
    parser.add_argument("--output", "-o", metavar="FILE",
                        help="Save full results to text file")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    df = load_data(args.file)
    print(f"Loaded {len(df)} rows × {len(df.columns)} columns")
    print(f"  Columns: {', '.join(df.columns)}\n")

    all_text: List[str] = []
    all_results: Dict[str, Dict[str, Any]] = {}

    # ---- Kinetics ----
    if args.model in KINETICS_MODELS or args.model == "all-kinetics":
        required = [args.time_col, args.qt_col]
        missing = [c for c in required if c not in df.columns]
        if missing:
            print(f"ERROR: Column(s) not found: {missing}")
            print(f"  Available: {list(df.columns)}")
            sys.exit(1)

        t = df[args.time_col].dropna().values.astype(float)
        qt = df[args.qt_col].dropna().values.astype(float)
        min_len = min(len(t), len(qt))
        t, qt = t[:min_len], qt[:min_len]

        models_to_fit = (list(KINETICS_MODELS.keys())
                         if args.model == "all-kinetics"
                         else [args.model])

        print("=" * 70)
        print("Adsorption Kinetics Fitting")
        print("=" * 70)

        for mk in models_to_fit:
            result = fit_kinetics(t, qt, mk)
            all_results[mk] = result
            text = print_fit_result(result, mk)
            all_text.append(text)

        if args.plot:
            plot_kinetics_fit(t, qt, all_results, output=args.plot)

    # ---- Isotherms ----
    elif args.model in ISOTHERM_MODELS or args.model == "all-isotherms":
        required = [args.ce_col, args.qe_col]
        missing = [c for c in required if c not in df.columns]
        if missing:
            print(f"ERROR: Column(s) not found: {missing}")
            sys.exit(1)

        Ce = df[args.ce_col].dropna().values.astype(float)
        qe = df[args.qe_col].dropna().values.astype(float)
        min_len = min(len(Ce), len(qe))
        Ce, qe = Ce[:min_len], qe[:min_len]

        models_to_fit = (list(ISOTHERM_MODELS.keys())
                         if args.model == "all-isotherms"
                         else [args.model])

        print("=" * 70)
        print("Adsorption Isotherm Fitting")
        print("=" * 70)

        for mk in models_to_fit:
            result = fit_isotherm(Ce, qe, mk)
            all_results[mk] = result
            text = print_fit_result(result, mk)
            all_text.append(text)

        if args.plot:
            plot_isotherm_fit(Ce, qe, all_results, output=args.plot)

    # ---- Van 't Hoff ----
    elif args.model == "vanthoff":
        required = [args.temp_col, args.kd_col]
        missing = [c for c in required if c not in df.columns]
        if missing:
            print(f"ERROR: Column(s) not found: {missing}")
            sys.exit(1)

        T = df[args.temp_col].dropna().values.astype(float)
        Kd = df[args.kd_col].dropna().values.astype(float)
        min_len = min(len(T), len(Kd))
        T, Kd = T[:min_len], Kd[:min_len]

        result = vanthoff_analysis(T, Kd)
        all_text.append(result.get("text", ""))

        if args.plot:
            plot_vanthoff(result, output=args.plot)

    # ---- Coats-Redfern ----
    elif args.model == "coats-redfern":
        required = [args.temp_col, args.alpha_col]
        missing = [c for c in required if c not in df.columns]
        if missing:
            print(f"ERROR: Column(s) not found: {missing}")
            sys.exit(1)

        T = df[args.temp_col].dropna().values.astype(float)
        alpha = df[args.alpha_col].dropna().values.astype(float)
        min_len = min(len(T), len(alpha))
        T, alpha = T[:min_len], alpha[:min_len]

        result = coats_redfern(T, alpha, n=args.reaction_order)
        all_text.append(result.get("text", ""))

        if args.plot:
            plot_coats_redfern(result, output=args.plot)

    # ---- LaTeX table ----
    if args.latex and all_results:
        latex = generate_latex_table(all_results)
        print("\n" + latex)
        all_text.append(latex)

    # ---- Save results ----
    if args.output and all_text:
        with open(args.output, "w", encoding="utf-8") as fh:
            fh.write("\n\n".join(all_text) + "\n")
        print(f"\nResults saved to {args.output}")


if __name__ == "__main__":
    main()
