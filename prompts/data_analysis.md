# 📊 Data Analysis Module — `/analyze`

> Statistical analysis, kinetic/isotherm modeling, thermodynamic calculations, and publication-ready figures for garden waste research.

---

## 1. Statistical Test Selection Guide

### 1.1 Decision Flowchart

```
Start: What is your research question?
│
├─ Comparing MEANS between groups?
│   │
│   ├─ How many groups?
│   │   ├─ 2 groups → Is data paired or independent?
│   │   │   ├─ Independent → Check normality (Shapiro-Wilk)
│   │   │   │   ├─ Normal → Independent t-test
│   │   │   │   └─ Not normal → Mann-Whitney U test
│   │   │   └─ Paired → Check normality of differences
│   │   │       ├─ Normal → Paired t-test
│   │   │       └─ Not normal → Wilcoxon signed-rank test
│   │   │
│   │   └─ 3+ groups → Check normality + homogeneity of variance
│   │       ├─ Both met → One-way ANOVA
│   │       │   └─ Post-hoc: Tukey HSD (equal n), Duncan, LSD
│   │       ├─ Normal but unequal variance → Welch's ANOVA
│   │       └─ Not normal → Kruskal-Wallis H test
│   │           └─ Post-hoc: Dunn's test with Bonferroni correction
│   │
│   └─ Two factors simultaneously? → Two-way ANOVA
│       └─ Check interaction term significance first
│
├─ Examining RELATIONSHIPS between variables?
│   ├─ Both continuous → Check normality
│   │   ├─ Normal → Pearson correlation (r)
│   │   └─ Not normal → Spearman correlation (ρ)
│   ├─ Multiple predictors → Multiple linear regression
│   └─ Dimensionality reduction → PCA
│
└─ Comparing PROPORTIONS?
    └─ Chi-square test (χ²)
```

### 1.2 Assumption Checks — Python Code

```python
import numpy as np
from scipy import stats
import pandas as pd

def check_assumptions(data_dict):
    """
    Check normality and homogeneity for ANOVA assumptions.
    data_dict: {'Group1': [values], 'Group2': [values], ...}
    """
    print("=" * 60)
    print("ASSUMPTION CHECKS")
    print("=" * 60)

    # 1. Normality test (Shapiro-Wilk) for each group
    print("\n--- Shapiro-Wilk Normality Test (H₀: data is normal) ---")
    all_normal = True
    for name, values in data_dict.items():
        stat, p = stats.shapiro(values)
        normal = "✓ Normal" if p > 0.05 else "✗ NOT Normal"
        if p <= 0.05:
            all_normal = False
        print(f"  {name}: W = {stat:.4f}, p = {p:.4f} → {normal}")

    # 2. Homogeneity of variance (Levene's test)
    print("\n--- Levene's Test for Equal Variances (H₀: equal variances) ---")
    groups = list(data_dict.values())
    stat, p = stats.levene(*groups)
    equal_var = "✓ Equal" if p > 0.05 else "✗ Unequal"
    print(f"  Levene's: F = {stat:.4f}, p = {p:.4f} → {equal_var}")

    # Recommendation
    print("\n--- Recommendation ---")
    if all_normal and p > 0.05:
        print("  → Use parametric test (t-test / ANOVA)")
    elif all_normal and p <= 0.05:
        print("  → Use Welch's t-test / Welch's ANOVA")
    else:
        print("  → Use non-parametric test (Mann-Whitney U / Kruskal-Wallis)")

# Example usage:
# data = {'Control': [12.1, 13.2, 11.8], 'Treatment': [18.5, 19.1, 17.9]}
# check_assumptions(data)
```

### 1.3 Common Tests — Python Code

```python
from scipy import stats
from statsmodels.stats.multicomp import pairwise_tukeyhsd
import numpy as np

# --- Independent t-test ---
def run_ttest(group1, group2, names=('Group1', 'Group2'), alpha=0.05):
    t_stat, p_value = stats.ttest_ind(group1, group2)
    sig = "Significant" if p_value < alpha else "Not significant"
    print(f"Independent t-test: {names[0]} vs {names[1]}")
    print(f"  t = {t_stat:.4f}, p = {p_value:.4f} → {sig} (α = {alpha})")
    return t_stat, p_value

# --- One-way ANOVA ---
def run_anova(*groups, group_names=None, alpha=0.05):
    f_stat, p_value = stats.f_oneway(*groups)
    sig = "Significant" if p_value < alpha else "Not significant"
    print(f"One-way ANOVA: F = {f_stat:.4f}, p = {p_value:.4f} → {sig}")

    if p_value < alpha:
        # Post-hoc Tukey HSD
        all_data = np.concatenate(groups)
        if group_names is None:
            group_names = [f'G{i+1}' for i in range(len(groups))]
        labels = np.concatenate([[name] * len(g) for name, g in zip(group_names, groups)])
        tukey = pairwise_tukeyhsd(all_data, labels, alpha=alpha)
        print("\nPost-hoc Tukey HSD:")
        print(tukey)
    return f_stat, p_value

# --- Kruskal-Wallis (non-parametric alternative to ANOVA) ---
def run_kruskal(*groups):
    h_stat, p_value = stats.kruskal(*groups)
    print(f"Kruskal-Wallis H test: H = {h_stat:.4f}, p = {p_value:.4f}")
    return h_stat, p_value

# --- Pearson and Spearman correlation ---
def run_correlation(x, y, method='both'):
    if method in ('pearson', 'both'):
        r, p = stats.pearsonr(x, y)
        print(f"Pearson:  r = {r:.4f}, p = {p:.4f}")
    if method in ('spearman', 'both'):
        rho, p = stats.spearmanr(x, y)
        print(f"Spearman: ρ = {rho:.4f}, p = {p:.4f}")
```

---

## 2. Adsorption Kinetics Models

### 2.1 Model Equations

| Model | Equation | Linearized Form | Parameters |
|-------|----------|----------------|------------|
| Pseudo-first-order (PFO) | dqₜ/dt = k₁(qₑ − qₜ) | ln(qₑ − qₜ) = ln(qₑ) − k₁t | qₑ (mg/g), k₁ (1/min) |
| Pseudo-second-order (PSO) | dqₜ/dt = k₂(qₑ − qₜ)² | t/qₜ = 1/(k₂qₑ²) + t/qₑ | qₑ (mg/g), k₂ (g/(mg·min)) |
| Elovich | dqₜ/dt = α·exp(−β·qₜ) | qₜ = (1/β)ln(αβ) + (1/β)ln(t) | α (mg/(g·min)), β (g/mg) |
| Intraparticle diffusion (Weber-Morris) | qₜ = kᵢₚ·t^0.5 + C | qₜ = kᵢₚ·t^0.5 + C | kᵢₚ (mg/(g·min^0.5)), C (mg/g) |

### 2.2 Python Code — Kinetics Fitting

```python
import numpy as np
from scipy.optimize import curve_fit
from scipy.stats import pearsonr
import matplotlib.pyplot as plt

# --- Data input ---
t = np.array([5, 10, 15, 30, 60, 120, 240, 480, 720, 1440])  # min
qt = np.array([...])  # mg/g — fill in your data

# --- Model definitions (non-linear forms) ---
def pseudo_first_order(t, qe, k1):
    return qe * (1 - np.exp(-k1 * t))

def pseudo_second_order(t, qe, k2):
    return (k2 * qe**2 * t) / (1 + k2 * qe * t)

def elovich(t, alpha, beta):
    return (1/beta) * np.log(1 + alpha * beta * t)

def intraparticle_diffusion(t, kip, C):
    return kip * np.sqrt(t) + C

# --- Fitting function ---
def fit_kinetics(t, qt):
    results = {}
    models = {
        'PFO': (pseudo_first_order, [qt[-1], 0.01], ['qe (mg/g)', 'k1 (1/min)']),
        'PSO': (pseudo_second_order, [qt[-1], 0.001], ['qe (mg/g)', 'k2 (g/(mg·min))']),
        'Elovich': (elovich, [1.0, 0.1], ['α (mg/(g·min))', 'β (g/mg)']),
        'IPD': (intraparticle_diffusion, [1.0, 0.0], ['kip (mg/(g·min^0.5))', 'C (mg/g)'])
    }

    for name, (func, p0, param_names) in models.items():
        try:
            popt, pcov = curve_fit(func, t, qt, p0=p0, maxfev=10000)
            qt_pred = func(t, *popt)
            ss_res = np.sum((qt - qt_pred) ** 2)
            ss_tot = np.sum((qt - np.mean(qt)) ** 2)
            r_squared = 1 - ss_res / ss_tot
            rmse = np.sqrt(np.mean((qt - qt_pred) ** 2))

            results[name] = {
                'params': dict(zip(param_names, popt)),
                'R²': r_squared,
                'RMSE': rmse,
                'func': func,
                'popt': popt
            }
            print(f"\n{name}:")
            for pname, pval in zip(param_names, popt):
                print(f"  {pname} = {pval:.4f}")
            print(f"  R² = {r_squared:.4f}, RMSE = {rmse:.4f}")
        except Exception as e:
            print(f"{name}: Fitting failed — {e}")

    return results

# --- Plot ---
def plot_kinetics(t, qt, results):
    fig, ax = plt.subplots(figsize=(8, 6), dpi=300)
    ax.scatter(t, qt, c='black', s=60, zorder=5, label='Experimental data')

    t_smooth = np.linspace(0, t.max() * 1.05, 500)
    colors = ['#e41a1c', '#377eb8', '#4daf4a', '#984ea3']
    for (name, res), color in zip(results.items(), colors):
        qt_pred = res['func'](t_smooth, *res['popt'])
        ax.plot(t_smooth, qt_pred, color=color, linewidth=2,
                label=f"{name} (R² = {res['R²']:.4f})")

    ax.set_xlabel('Time (min)', fontsize=14, fontname='Arial')
    ax.set_ylabel('qₜ (mg/g)', fontsize=14, fontname='Arial')
    ax.legend(fontsize=11, frameon=True)
    ax.tick_params(labelsize=12)
    plt.tight_layout()
    plt.savefig('kinetics_fit.png', dpi=300, bbox_inches='tight')
    plt.savefig('kinetics_fit.tiff', dpi=300, bbox_inches='tight')
    plt.show()

# results = fit_kinetics(t, qt)
# plot_kinetics(t, qt, results)
```

---

## 3. Adsorption Isotherm Models

### 3.1 Model Equations

| Model | Non-linear Form | Linearized Form | Parameters |
|-------|----------------|----------------|------------|
| Langmuir | qₑ = qₘ·K_L·Cₑ / (1 + K_L·Cₑ) | Cₑ/qₑ = 1/(qₘ·K_L) + Cₑ/qₘ | qₘ (mg/g), K_L (L/mg) |
| Freundlich | qₑ = K_F·Cₑ^(1/n) | log(qₑ) = log(K_F) + (1/n)·log(Cₑ) | K_F (mg/g)(L/mg)^(1/n), n |
| Temkin | qₑ = (RT/b_T)·ln(A_T·Cₑ) | qₑ = B·ln(A_T) + B·ln(Cₑ) | A_T (L/mg), b_T (J/mol), B = RT/b_T |
| D-R | qₑ = qₘ·exp(−β·ε²) | ln(qₑ) = ln(qₘ) − β·ε² | qₘ (mg/g), β (mol²/kJ²), E = 1/√(2β) |

**Separation factor for Langmuir**: R_L = 1 / (1 + K_L·C₀)
- R_L > 1: unfavorable; R_L = 1: linear; 0 < R_L < 1: favorable; R_L = 0: irreversible

### 3.2 Python Code — Isotherm Fitting

```python
import numpy as np
from scipy.optimize import curve_fit
import matplotlib.pyplot as plt

# --- Data input ---
Ce = np.array([...])   # Equilibrium concentration (mg/L)
qe = np.array([...])   # Equilibrium adsorption capacity (mg/g)

# --- Model definitions ---
def langmuir(Ce, qm, KL):
    return (qm * KL * Ce) / (1 + KL * Ce)

def freundlich(Ce, KF, n):
    return KF * Ce ** (1/n)

def temkin(Ce, AT, bT, T=298.15):
    R = 8.314  # J/(mol·K)
    B = R * T / bT
    return B * np.log(AT * Ce)

def temkin_wrapper(Ce, AT, bT):
    return temkin(Ce, AT, bT, T=298.15)

def dubinin_radushkevich(Ce, qm, beta, T=298.15):
    R = 8.314
    epsilon = R * T * np.log(1 + 1/Ce)
    return qm * np.exp(-beta * epsilon**2)

def dr_wrapper(Ce, qm, beta):
    return dubinin_radushkevich(Ce, qm, beta, T=298.15)

# --- Fitting ---
def fit_isotherms(Ce, qe, T=298.15):
    results = {}
    models = {
        'Langmuir': (langmuir, [max(qe)*1.2, 0.01], ['qm (mg/g)', 'KL (L/mg)']),
        'Freundlich': (freundlich, [1.0, 2.0], ['KF', 'n']),
        'Temkin': (temkin_wrapper, [1.0, 100], ['AT (L/mg)', 'bT (J/mol)']),
        'D-R': (dr_wrapper, [max(qe)*1.2, 1e-8], ['qm (mg/g)', 'β (mol²/J²)'])
    }

    for name, (func, p0, param_names) in models.items():
        try:
            popt, pcov = curve_fit(func, Ce, qe, p0=p0, maxfev=10000)
            qe_pred = func(Ce, *popt)
            ss_res = np.sum((qe - qe_pred) ** 2)
            ss_tot = np.sum((qe - np.mean(qe)) ** 2)
            r_squared = 1 - ss_res / ss_tot
            rmse = np.sqrt(np.mean((qe - qe_pred) ** 2))
            chi_sq = np.sum((qe - qe_pred)**2 / qe_pred)

            results[name] = {
                'params': dict(zip(param_names, popt)),
                'R²': r_squared,
                'RMSE': rmse,
                'χ²': chi_sq,
                'func': func,
                'popt': popt
            }
            print(f"\n{name}:")
            for pname, pval in zip(param_names, popt):
                print(f"  {pname} = {pval:.4f}")
            print(f"  R² = {r_squared:.4f}, RMSE = {rmse:.4f}, χ² = {chi_sq:.4f}")

            # Extra: Langmuir separation factor
            if name == 'Langmuir':
                C0_range = [10, 50, 100, 200, 500]
                print("  Separation factor RL:")
                for C0 in C0_range:
                    RL = 1 / (1 + popt[1] * C0)
                    print(f"    C0 = {C0} mg/L → RL = {RL:.4f} ({'favorable' if 0 < RL < 1 else 'check'})")

            # Extra: D-R mean free energy
            if name == 'D-R':
                E = 1 / np.sqrt(2 * abs(popt[1]))
                mech = "chemisorption" if E > 8 else "physisorption"
                print(f"  Mean free energy E = {E:.2f} kJ/mol → {mech}")

        except Exception as e:
            print(f"{name}: Fitting failed — {e}")

    return results

# results = fit_isotherms(Ce, qe)
```

---

## 4. Thermodynamic Analysis

### 4.1 Theory

The van 't Hoff equation relates the equilibrium constant to temperature:

```
ln(Kd) = ΔS°/R − ΔH°/(RT)

where:
  Kd = qe / Ce   (distribution coefficient, L/g — convert units carefully!)
  R = 8.314 J/(mol·K)
  T = temperature in Kelvin
```

**Alternatively** (more rigorous): Use dimensionless Kd:
```
Kd = (C₀ − Cₑ) / Cₑ  ×  (V / m)   [make unitless by appropriate scaling]
```

Or use the Langmuir constant:
```
K° = KL × 1000 × molecular_weight_of_adsorbate × [standard_concentration]
```

Gibbs free energy:
```
ΔG° = −RT ln(Kd)    or equivalently    ΔG° = ΔH° − TΔS°
```

### 4.2 Python Code — Thermodynamic Calculations

```python
import numpy as np
from scipy.stats import linregress
import matplotlib.pyplot as plt

# --- Data input ---
T_celsius = np.array([15, 25, 35, 45])           # °C
T_kelvin = T_celsius + 273.15                       # K
qe = np.array([...])                                 # mg/g at each T
Ce = np.array([...])                                 # mg/L at each T

R = 8.314  # J/(mol·K)

# --- Calculate Kd ---
Kd = qe / Ce  # L/g (ensure consistent units!)
# Or use dimensionless: Kd = (C0 - Ce) / Ce
ln_Kd = np.log(Kd)
inv_T = 1 / T_kelvin

# --- van 't Hoff plot: ln(Kd) vs 1/T ---
slope, intercept, r_value, p_value, std_err = linregress(inv_T, ln_Kd)

delta_H = -slope * R / 1000       # kJ/mol
delta_S = intercept * R            # J/(mol·K)

print(f"van 't Hoff linear regression:")
print(f"  Slope = {slope:.2f}, Intercept = {intercept:.4f}")
print(f"  R² = {r_value**2:.4f}")
print(f"\nThermodynamic parameters:")
print(f"  ΔH° = {delta_H:.2f} kJ/mol ({'endothermic' if delta_H > 0 else 'exothermic'})")
print(f"  ΔS° = {delta_S:.2f} J/(mol·K) ({'increased randomness' if delta_S > 0 else 'decreased randomness'})")

# --- ΔG° at each temperature ---
print(f"\n{'T (K)':<10} {'T (°C)':<10} {'ΔG° (kJ/mol)':<15} {'Spontaneity'}")
print("-" * 50)
for T in T_kelvin:
    delta_G = delta_H * 1000 - T * delta_S  # in J/mol
    delta_G_kJ = delta_G / 1000
    spont = "Spontaneous" if delta_G_kJ < 0 else "Non-spontaneous"
    print(f"{T:<10.2f} {T-273.15:<10.1f} {delta_G_kJ:<15.2f} {spont}")

# --- van 't Hoff plot ---
fig, ax = plt.subplots(figsize=(7, 5), dpi=300)
ax.scatter(inv_T, ln_Kd, c='black', s=80, zorder=5)
x_fit = np.linspace(inv_T.min() * 0.995, inv_T.max() * 1.005, 100)
ax.plot(x_fit, slope * x_fit + intercept, 'r--', linewidth=2,
        label=f'y = {slope:.1f}x + {intercept:.4f}\nR² = {r_value**2:.4f}')
ax.set_xlabel('1/T (K⁻¹)', fontsize=14, fontname='Arial')
ax.set_ylabel('ln(Kd)', fontsize=14, fontname='Arial')
ax.set_title("van 't Hoff Plot", fontsize=14, fontname='Arial')
ax.legend(fontsize=11)
ax.tick_params(labelsize=12)
plt.tight_layout()
plt.savefig('vant_hoff_plot.png', dpi=300, bbox_inches='tight')
plt.show()
```

### 4.3 Results Table Template

```markdown
| T (K) | T (°C) | Kd (L/g) | ln(Kd) | ΔG° (kJ/mol) | ΔH° (kJ/mol) | ΔS° (J/(mol·K)) |
|-------|--------|----------|--------|---------------|---------------|------------------|
| 288.15 | 15 | ___ | ___ | ___ | ___ (row 1 only) | ___ (row 1 only) |
| 298.15 | 25 | ___ | ___ | ___ | | |
| 308.15 | 35 | ___ | ___ | ___ | | |
| 318.15 | 45 | ___ | ___ | ___ | | |
```

---

## 5. RSM Analysis and 3D Surface Plots

### 5.1 Python Code — Full RSM Analysis

```python
import numpy as np
import pandas as pd
from scipy.optimize import minimize
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib import cm
import statsmodels.api as sm
from itertools import combinations

def rsm_analysis(df, factors, response, alpha=0.05):
    """
    Full RSM analysis with second-order polynomial model.

    Parameters:
        df: DataFrame with coded factor columns and response column
        factors: list of factor column names (coded, e.g., ['X1', 'X2', 'X3'])
        response: response column name
        alpha: significance level
    """
    X_cols = factors
    y = df[response].values

    # Build design matrix: intercept, linear, interaction, quadratic
    X_design = pd.DataFrame()
    X_design['Intercept'] = 1

    # Linear terms
    for f in X_cols:
        X_design[f] = df[f].values

    # Interaction terms
    for f1, f2 in combinations(X_cols, 2):
        X_design[f'{f1}·{f2}'] = df[f1].values * df[f2].values

    # Quadratic terms
    for f in X_cols:
        X_design[f'{f}²'] = df[f].values ** 2

    # Fit OLS model
    model = sm.OLS(y, X_design).fit()
    print(model.summary())

    # ANOVA-like summary
    print("\n" + "=" * 60)
    print("COEFFICIENT SIGNIFICANCE")
    print("=" * 60)
    for term, coef, pval in zip(model.params.index, model.params, model.pvalues):
        sig = "***" if pval < 0.001 else "**" if pval < 0.01 else "*" if pval < 0.05 else "ns"
        print(f"  {term:<15} β = {coef:>10.4f}  p = {pval:.4f}  {sig}")

    print(f"\nModel R² = {model.rsquared:.4f}")
    print(f"Adj. R² = {model.rsquared_adj:.4f}")
    print(f"Model F-statistic = {model.fvalue:.4f}, p = {model.f_pvalue:.6f}")

    return model, X_design

def rsm_3d_plot(model, X_design, factors, response_name,
                vary_pair=(0, 1), fixed_level=0, n_points=50):
    """
    Generate 3D surface plot for two factors while fixing others.

    Parameters:
        vary_pair: tuple of indices into factors list for X and Y axes
        fixed_level: coded level for fixed factors (default 0 = center)
    """
    f1_idx, f2_idx = vary_pair
    f1_name, f2_name = factors[f1_idx], factors[f2_idx]

    x1_range = np.linspace(-1.2, 1.2, n_points)
    x2_range = np.linspace(-1.2, 1.2, n_points)
    X1, X2 = np.meshgrid(x1_range, x2_range)

    # Predict for each point on the grid
    Z = np.zeros_like(X1)
    for i in range(n_points):
        for j in range(n_points):
            x_vals = [fixed_level] * len(factors)
            x_vals[f1_idx] = X1[i, j]
            x_vals[f2_idx] = X2[i, j]

            row = [1.0]  # intercept
            row.extend(x_vals)  # linear
            for a, b in combinations(range(len(factors)), 2):
                row.append(x_vals[a] * x_vals[b])  # interaction
            for a in range(len(factors)):
                row.append(x_vals[a] ** 2)  # quadratic
            Z[i, j] = np.dot(row, model.params)

    # 3D Surface plot
    fig = plt.figure(figsize=(10, 7), dpi=300)
    ax = fig.add_subplot(111, projection='3d')
    surf = ax.plot_surface(X1, X2, Z, cmap=cm.RdYlBu_r, alpha=0.85,
                           edgecolor='gray', linewidth=0.3)
    ax.set_xlabel(f'{f1_name} (coded)', fontsize=12, fontname='Arial', labelpad=10)
    ax.set_ylabel(f'{f2_name} (coded)', fontsize=12, fontname='Arial', labelpad=10)
    ax.set_zlabel(response_name, fontsize=12, fontname='Arial', labelpad=10)
    ax.tick_params(labelsize=10)
    fig.colorbar(surf, shrink=0.5, aspect=10, pad=0.1)
    plt.tight_layout()
    plt.savefig(f'rsm_3d_{f1_name}_{f2_name}.png', dpi=300, bbox_inches='tight')
    plt.show()

    # 2D Contour plot
    fig, ax = plt.subplots(figsize=(8, 6), dpi=300)
    contour = ax.contourf(X1, X2, Z, levels=20, cmap=cm.RdYlBu_r)
    ax.contour(X1, X2, Z, levels=20, colors='black', linewidths=0.3)
    cbar = fig.colorbar(contour, ax=ax)
    cbar.set_label(response_name, fontsize=12)
    ax.set_xlabel(f'{f1_name} (coded)', fontsize=14, fontname='Arial')
    ax.set_ylabel(f'{f2_name} (coded)', fontsize=14, fontname='Arial')
    ax.tick_params(labelsize=12)
    plt.tight_layout()
    plt.savefig(f'rsm_contour_{f1_name}_{f2_name}.png', dpi=300, bbox_inches='tight')
    plt.show()
```

---

## 6. Academic Figure Standards

### 6.1 General Requirements

| Parameter | Requirement |
|-----------|-------------|
| Resolution | ≥ 300 DPI (print), 600 DPI preferred for line art |
| Format | TIFF (lossless) for submission; PNG for drafts; EPS/PDF for vector |
| Font | Arial or Times New Roman, consistent throughout |
| Font size | ≥ 8 pt (after scaling to final print size) |
| Line width | ≥ 0.5 pt |
| Figure width | Single column: 8.5 cm; Double column: 17.5 cm (Elsevier) |
| Color | Color-blind friendly palette; ensure legibility in grayscale |
| Error bars | Standard deviation (SD) or standard error (SE) — state which |
| Axis labels | Include units in parentheses: "Temperature (°C)" |
| Legend | Inside figure area when space permits; no box if clean |

### 6.2 Recommended Color Palettes

```python
# Color-blind friendly palettes
# Option 1: Tableau colorblind 10
import matplotlib.pyplot as plt
plt.style.use('seaborn-v0_8-colorblind')

# Option 2: Manual palette (Paul Tol's bright)
colors_tol = ['#4477AA', '#EE6677', '#228833', '#CCBB44',
              '#66CCEE', '#AA3377', '#BBBBBB']

# Option 3: For sequential data (single hue)
from matplotlib.colors import LinearSegmentedColormap
# Blues: '#f7fbff' → '#08306b'
# Reds:  '#fff5f0' → '#67000d'

# Option 4: For diverging data
# RdYlBu_r, coolwarm, RdBu_r
```

### 6.3 matplotlib Configuration Template

```python
import matplotlib.pyplot as plt
import matplotlib as mpl

# Academic figure style
plt.rcParams.update({
    'font.family': 'Arial',
    'font.size': 12,
    'axes.labelsize': 14,
    'axes.titlesize': 14,
    'xtick.labelsize': 12,
    'ytick.labelsize': 12,
    'legend.fontsize': 11,
    'figure.dpi': 300,
    'savefig.dpi': 300,
    'savefig.bbox': 'tight',
    'axes.linewidth': 1.0,
    'xtick.major.width': 1.0,
    'ytick.major.width': 1.0,
    'xtick.major.size': 5,
    'ytick.major.size': 5,
    'xtick.direction': 'in',
    'ytick.direction': 'in',
    'axes.spines.top': False,
    'axes.spines.right': False,
    'legend.frameon': False,
})
```

### 6.4 Common Plot Types for Garden Waste Research

```python
# --- Bar chart with error bars (e.g., comparing treatments) ---
def bar_chart_with_error(categories, means, stds, ylabel, title=None, filename='bar.png'):
    fig, ax = plt.subplots(figsize=(8, 5), dpi=300)
    x = np.arange(len(categories))
    bars = ax.bar(x, means, yerr=stds, capsize=4, color='#4477AA',
                  edgecolor='black', linewidth=0.8, width=0.6, alpha=0.85)
    ax.set_xticks(x)
    ax.set_xticklabels(categories, fontsize=12)
    ax.set_ylabel(ylabel, fontsize=14)
    if title:
        ax.set_title(title, fontsize=14)

    # Add significance letters (manually)
    # for i, (m, s, letter) in enumerate(zip(means, stds, ['a', 'ab', 'b', 'c'])):
    #     ax.text(i, m + s + 0.5, letter, ha='center', fontsize=12)

    plt.tight_layout()
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    plt.show()

# --- TGA/DTG curve ---
def plot_tga_dtg(temp, weight_pct, dtg, labels=None, filename='tga_dtg.png'):
    fig, ax1 = plt.subplots(figsize=(8, 5), dpi=300)
    ax2 = ax1.twinx()

    ax1.plot(temp, weight_pct, 'b-', linewidth=2, label='TGA')
    ax2.plot(temp, dtg, 'r--', linewidth=2, label='DTG')

    ax1.set_xlabel('Temperature (°C)', fontsize=14)
    ax1.set_ylabel('Weight (%)', fontsize=14, color='blue')
    ax2.set_ylabel('DTG (%/min)', fontsize=14, color='red')

    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc='best', fontsize=11)

    plt.tight_layout()
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    plt.show()

# --- FTIR spectrum ---
def plot_ftir(wavenumber, absorbance, peaks=None, filename='ftir.png'):
    fig, ax = plt.subplots(figsize=(10, 5), dpi=300)
    ax.plot(wavenumber, absorbance, 'k-', linewidth=1.5)
    ax.set_xlabel('Wavenumber (cm⁻¹)', fontsize=14)
    ax.set_ylabel('Absorbance (a.u.)', fontsize=14)
    ax.set_xlim(4000, 400)  # FTIR convention: high to low
    ax.invert_xaxis()

    # Annotate peaks
    if peaks:
        for wn, assignment in peaks:
            idx = np.argmin(np.abs(wavenumber - wn))
            ax.annotate(f'{wn}\n{assignment}',
                       xy=(wn, absorbance[idx]),
                       xytext=(wn, absorbance[idx] + 0.05),
                       fontsize=8, ha='center',
                       arrowprops=dict(arrowstyle='->', color='red'))

    plt.tight_layout()
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    plt.show()
```

---

## 7. LaTeX Table Templates

### 7.1 ANOVA Table

```latex
\begin{table}[htbp]
\centering
\caption{One-way ANOVA results for [response variable] under different [factor] levels.}
\label{tab:anova}
\begin{tabular}{lccccl}
\toprule
Source & SS & df & MS & F & Sig. \\
\midrule
Between groups & 0.000 & 0 & 0.000 & 0.00 & *** \\
Within groups  & 0.000 & 0 & 0.000 &      &     \\
Total          & 0.000 & 0 &       &      &     \\
\bottomrule
\end{tabular}
\end{table}
```

### 7.2 Kinetics/Isotherm Parameters Table

```latex
\begin{table}[htbp]
\centering
\caption{Kinetic model parameters for [pollutant] adsorption onto [biochar type].}
\label{tab:kinetics}
\begin{tabular}{llccc}
\toprule
Model & Parameter & Value & R$^2$ & RMSE \\
\midrule
\multirow{2}{*}{Pseudo-first-order}
  & $q_e$ (mg/g) & 00.00 & \multirow{2}{*}{0.0000} & \multirow{2}{*}{0.000} \\
  & $k_1$ (min$^{-1}$) & 0.0000 & & \\
\addlinespace
\multirow{2}{*}{Pseudo-second-order}
  & $q_e$ (mg/g) & 00.00 & \multirow{2}{*}{0.0000} & \multirow{2}{*}{0.000} \\
  & $k_2$ (g/(mg$\cdot$min)) & 0.0000 & & \\
\addlinespace
\multirow{2}{*}{Elovich}
  & $\alpha$ (mg/(g$\cdot$min)) & 0.000 & \multirow{2}{*}{0.0000} & \multirow{2}{*}{0.000} \\
  & $\beta$ (g/mg) & 0.000 & & \\
\addlinespace
\multirow{2}{*}{Intraparticle diffusion}
  & $k_{ip}$ (mg/(g$\cdot$min$^{0.5}$)) & 0.000 & \multirow{2}{*}{0.0000} & \multirow{2}{*}{0.000} \\
  & $C$ (mg/g) & 0.000 & & \\
\bottomrule
\end{tabular}
\end{table}
```

### 7.3 Thermodynamic Parameters Table

```latex
\begin{table}[htbp]
\centering
\caption{Thermodynamic parameters for [pollutant] adsorption onto [adsorbent].}
\label{tab:thermo}
\begin{tabular}{cccccc}
\toprule
$T$ (K) & $K_d$ (L/g) & $\Delta G^\circ$ (kJ/mol)
  & $\Delta H^\circ$ (kJ/mol) & $\Delta S^\circ$ (J/(mol$\cdot$K)) & $R^2$ \\
\midrule
288.15 & -- & -- & \multirow{4}{*}{--} & \multirow{4}{*}{--} & \multirow{4}{*}{--} \\
298.15 & -- & -- & & & \\
308.15 & -- & -- & & & \\
318.15 & -- & -- & & & \\
\bottomrule
\end{tabular}
\end{table}
```

---

## 8. Pyrolysis Kinetics (TGA-based)

### 8.1 Coats-Redfern Method

```python
def coats_redfern(T, alpha, n=1):
    """
    Coats-Redfern method for pyrolysis kinetics.
    T: temperature array (K)
    alpha: conversion fraction (0 to 1)
    n: reaction order (commonly 1, 2, or 3)
    """
    R = 8.314
    if n == 1:
        y = np.log(-np.log(1 - alpha) / T**2)
    else:
        y = np.log((1 - (1 - alpha)**(1 - n)) / ((1 - n) * T**2))

    x = 1 / T

    # Linear regression
    mask = (alpha > 0.05) & (alpha < 0.95)  # valid range
    slope, intercept, r, p, se = linregress(x[mask], y[mask])

    Ea = -slope * R / 1000  # kJ/mol
    A = np.exp(intercept) * R * np.mean(T[mask])**2 / Ea / 1000  # pre-exponential factor

    print(f"Coats-Redfern (n={n}):")
    print(f"  Ea = {Ea:.2f} kJ/mol")
    print(f"  A = {A:.4e} min⁻¹")
    print(f"  R² = {r**2:.4f}")
    return Ea, A, r**2
```

---

## 9. Quick-Start Prompt

When the user invokes `/analyze`, ask:

1. **Data type**: What data do you have? (raw measurements, means ± SD, pre-processed)
2. **Research question**: Comparing groups? Fitting a model? Exploring relationships?
3. **Analysis type**: Statistical test, kinetics, isotherm, thermodynamics, RSM, or figure?
4. **Data format**: CSV, Excel, or manual input?
5. **Target**: Journal submission? Thesis? Presentation?
6. **Software preference**: Python, R, Origin, SPSS, or Design-Expert?
