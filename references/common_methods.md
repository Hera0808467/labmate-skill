# Common Experimental Methods in Garden Waste Research

> Quick-reference guide for laboratory procedures, analytical techniques, and data interpretation commonly used in garden waste treatment and biochar research.

---

## Table of Contents

1. [Proximate Analysis](#1-proximate-analysis)
2. [Ultimate Analysis (CHNS/O)](#2-ultimate-analysis-chnso)
3. [Lignocellulose Analysis (Van Soest Method)](#3-lignocellulose-analysis-van-soest-method)
4. [BET Surface Area Measurement](#4-bet-surface-area-measurement)
5. [FTIR Analysis & Interpretation](#5-ftir-analysis--interpretation)
6. [TGA-DTG Analysis & Interpretation](#6-tga-dtg-analysis--interpretation)
7. [pH and EC Measurement](#7-ph-and-ec-measurement)
8. [Germination Index (GI) for Compost Maturity](#8-germination-index-gi-for-compost-maturity)
9. [Heavy Metal Analysis (ICP-OES/MS)](#9-heavy-metal-analysis-icp-oesms)
10. [Common Calculations & Formulas](#10-common-calculations--formulas)

---

## 1. Proximate Analysis

Determines moisture, volatile matter (VM), ash, and fixed carbon (FC) content.

### Standards
- **ASTM D3173** (Moisture), **D3175** (VM), **D3174** (Ash)
- **GB/T 28731-2012** (Chinese standard for biomass proximate analysis)

### Procedure

| Parameter | Method | Conditions |
|-----------|--------|------------|
| **Moisture** | Oven drying | 105 ± 2 °C for 24 h (or to constant weight), covered crucible |
| **Volatile Matter** | Muffle furnace | 900 ± 10 °C for 7 min, covered crucible, N₂ atmosphere preferred |
| **Ash** | Muffle furnace | 575 ± 25 °C (ASTM E1755) or 815 ± 10 °C (ASTM D3174) for ≥4 h, open crucible |
| **Fixed Carbon** | By difference | FC (%) = 100 − Moisture − VM − Ash |

### Detailed Steps (Moisture Example)
1. Clean and dry porcelain crucible at 105 °C for 1 h; cool in desiccator; record mass (m₁).
2. Add ~1 g sample; record mass (m₂).
3. Place in oven at 105 °C for 24 h (or until mass change < 0.1%).
4. Cool in desiccator; record mass (m₃).
5. Calculate:

$$\text{Moisture (\%)} = \frac{m_2 - m_3}{m_2 - m_1} \times 100$$

### Tips
- Always report results on **dry basis (d.b.)** or **as-received basis (a.r.)** — state clearly.
- Use analytical triplicates (n ≥ 3).
- For biochar, use 950 °C / 7 min for VM (ASTM D1762-84 for charcoal).

---

## 2. Ultimate Analysis (CHNS/O)

Determines carbon, hydrogen, nitrogen, sulfur, and oxygen content.

### Equipment
- CHNS/O elemental analyzer (e.g., Vario EL Cube, Flash 2000, PerkinElmer 2400)

### Procedure
1. Dry sample at 105 °C; grind to < 0.2 mm.
2. Weigh 2–5 mg into tin capsule (for CHN/S) or silver capsule (for O).
3. Combust in O₂ atmosphere at ~1000 °C (CHN/S mode).
4. Reduction gases separated by GC column; detected by TCD.
5. Oxygen determined separately by pyrolysis at ~1060 °C, or **by difference**:

$$\text{O (\%)} = 100 - \text{C} - \text{H} - \text{N} - \text{S} - \text{Ash}$$

### Derived Parameters

| Parameter | Formula | Significance |
|-----------|---------|-------------|
| H/C molar ratio | (H/1.008) / (C/12.011) | Aromaticity indicator; lower = more aromatic |
| O/C molar ratio | (O/15.999) / (C/12.011) | Polarity/hydrophilicity; lower = more stable |
| Van Krevelen diagram | Plot H/C vs. O/C | Shows carbonization degree |
| HHV (Dulong) | HHV = 0.3383C + 1.422(H − O/8) + 0.0942S (MJ/kg) | Estimated heating value |

---

## 3. Lignocellulose Analysis (Van Soest Method)

Determines cellulose, hemicellulose, and lignin content using sequential fiber analysis.

### Standards
- **Van Soest et al. (1991)** — JAOAC 73:491
- **ANKOM Technology** procedures (automated fiber analyzer)

### Reagents & Fractions

| Step | Reagent | Fraction Measured | What It Removes |
|------|---------|-------------------|-----------------|
| 1 | Neutral Detergent Solution (NDS) | NDF (Neutral Detergent Fiber) | Proteins, fats, sugars, pectin |
| 2 | Acid Detergent Solution (ADS) | ADF (Acid Detergent Fiber) | Hemicellulose |
| 3 | 72% H₂SO₄ | ADL (Acid Detergent Lignin) | Cellulose |
| 4 | Ashing at 575 °C | Residual ash | Lignin |

### Calculations

$$\text{Hemicellulose (\%)} = \text{NDF} - \text{ADF}$$

$$\text{Cellulose (\%)} = \text{ADF} - \text{ADL}$$

$$\text{Lignin (\%)} = \text{ADL} - \text{Ash (from ADL residue)}$$

### Tips
- Sample should be dried (105 °C) and ground (< 1 mm / 40 mesh).
- Use filter bags (ANKOM F57) or Gooch crucibles.
- NDF requires α-amylase + sodium sulfite to remove starch and protein.
- Report on **dry, extractive-free basis** when comparing with literature.

---

## 4. BET Surface Area Measurement

Determines specific surface area (SSA), pore volume, and pore size distribution.

### Equipment
- N₂ adsorption–desorption analyzer (e.g., Micromeritics ASAP 2460, Quantachrome Autosorb, Belsorp-mini)

### Procedure
1. **Degassing**: Heat sample at 150–300 °C under vacuum for 6–12 h to remove adsorbed moisture and gases.
   - For biochar: 150–200 °C (avoid surface modification at high T)
   - For activated carbon: 200–300 °C
2. **Weigh**: Record degassed sample mass (typically 0.05–0.5 g; adjust for expected SSA).
3. **Analysis**: N₂ adsorption–desorption at 77 K (liquid nitrogen temperature).
4. **Data processing**:

| Parameter | Method | Notes |
|-----------|--------|-------|
| SSA (m²/g) | BET method (P/P₀ = 0.05–0.30) | Check C constant > 0 |
| Micropore area & volume | t-plot or DR method | Pores < 2 nm |
| Mesopore size distribution | BJH method (desorption branch) | Pores 2–50 nm |
| Total pore volume | At P/P₀ ≈ 0.99 | Single point |
| Average pore diameter | 4V/A | V = total pore volume, A = BET SSA |

### Typical Values for Garden Waste Biochar

| Pyrolysis Temp. | SSA (m²/g) | Pore Volume (cm³/g) |
|----------------|-----------|-------------------|
| 300 °C | 1–10 | 0.005–0.02 |
| 400 °C | 5–30 | 0.01–0.05 |
| 500 °C | 20–100 | 0.02–0.10 |
| 600 °C | 50–200 | 0.05–0.15 |
| 700 °C | 100–400 | 0.08–0.25 |

### Tips
- Low-SSA samples (< 5 m²/g): use CO₂ adsorption at 273 K for micropore analysis.
- Report BET SSA, micropore area, external surface area, and total pore volume together.

---

## 5. FTIR Analysis & Interpretation

Identifies surface functional groups via infrared absorption.

### Equipment
- FTIR spectrometer (e.g., Bruker Vertex, Thermo Nicolet iS50, Shimadzu IRTracer)

### Sample Preparation
- **KBr pellet**: Mix 1–2 mg sample with 100–200 mg dry KBr; press into pellet (10 ton for 2 min).
- **ATR mode**: Place sample directly on crystal (diamond or ZnSe). Simpler, no KBr needed.

### Parameters
- Range: 4000–400 cm⁻¹
- Resolution: 4 cm⁻¹
- Scans: 32–64 co-added scans
- Background: Collect before each sample session

### Key Peaks for Biochar

| Wavenumber (cm⁻¹) | Assignment | Trend with ↑ Temperature |
|-------------------|------------|------------------------|
| 3200–3600 | O–H stretching (hydroxyl, water) | Decreases |
| 2920–2850 | C–H stretching (aliphatic) | Decreases (lost above 500 °C) |
| 1700–1720 | C=O stretching (carboxyl, ketone) | Decreases |
| 1580–1620 | C=C stretching (aromatic ring) | Increases |
| 1430–1440 | C–H bending / O–H bending | Decreases |
| 1380–1400 | COO⁻ symmetric stretching | Variable |
| 1000–1100 | C–O stretching (alcohols, ethers, cellulose) | Decreases |
| 870–880 | Aromatic C–H out-of-plane bending | Increases |
| 780–800 | Si–O stretching (silica in ash) | Increases (concentrated) |
| 460–470 | Si–O–Si bending | Increases (concentrated) |

### Key Peaks for Compost

| Wavenumber (cm⁻¹) | Assignment | Maturity Trend |
|-------------------|------------|---------------|
| 3300–3400 | O–H and N–H stretching | Broadens |
| 2920–2850 | Aliphatic C–H | Decreases (labile OM lost) |
| 1650 | C=O (amide I), C=C (aromatic) | Relative increase |
| 1540 | N–H bending (amide II) | Increases with humification |
| 1420 | COO⁻ symmetric stretch | Increases |
| 1030–1080 | C–O polysaccharides | Decreases |

### Interpretation Tips
- Calculate **1630/1030 ratio** (aromatic/polysaccharide) as humification indicator.
- Baseline correction and normalization are essential for comparison.
- Always label peaks clearly in published spectra.

---

## 6. TGA-DTG Analysis & Interpretation

Measures mass loss as a function of temperature; DTG shows rate of mass loss.

### Equipment
- Thermogravimetric analyzer (e.g., TA Instruments Q600/SDT 650, Netzsch STA 449, Mettler Toledo TGA/DSC)

### Conditions

| Parameter | Typical Setting |
|-----------|----------------|
| Temperature range | RT to 800–1000 °C |
| Heating rate | 10 °C/min (most common) or 5, 20 °C/min |
| Atmosphere | N₂ (pyrolysis) or Air (combustion), 50–100 mL/min |
| Sample mass | 5–15 mg |
| Crucible | Alumina (Al₂O₃) |

### Interpretation — Raw Biomass (Garden Waste) in N₂

| Temperature Range | Event | DTG Peak |
|-------------------|-------|----------|
| RT – 105 °C | Moisture evaporation | Small peak |
| 105 – 200 °C | Drying, light volatiles | Shoulder |
| 200 – 320 °C | Hemicellulose decomposition | ~280–320 °C |
| 320 – 400 °C | Cellulose decomposition | ~340–380 °C (sharp) |
| 200 – 500 °C (broad) | Lignin decomposition | Broad, no sharp peak |
| > 400 °C | Continued charring, lignin | Gradual mass loss |
| Residue at 800 °C | Char + ash | — |

### Interpretation — Biochar in Air (Combustion)

| Temperature Range | Event |
|-------------------|-------|
| RT – 200 °C | Moisture, adsorbed gases |
| 200 – 400 °C | Labile organic matter combustion |
| 400 – 600 °C | Recalcitrant carbon combustion |
| > 600 °C | Residual ash |
| **R50 index** | T₅₀ of biochar / T₅₀ of graphite — stability indicator |

### Kinetic Analysis (Optional)
- **Model-free methods**: Kissinger, Flynn–Wall–Ozawa (FWO), Kissinger–Akahira–Sunose (KAS)
- Requires TGA at multiple heating rates (5, 10, 15, 20, 30 °C/min)
- Calculate activation energy (Ea) vs. conversion degree (α)

---

## 7. pH and EC Measurement

### pH Measurement

**Standard**: NY/T 1377-2007 (soil), or solid:water = 1:20 for biochar (IBI Biochar Standards)

| Material | Solid:Water Ratio | Shaking Time |
|----------|------------------|-------------|
| Soil | 1:2.5 (w/v) | 30 min |
| Compost | 1:10 (w/v) | 30 min |
| Biochar | 1:20 (w/v) | 1.5 h |

**Procedure**:
1. Weigh sample into beaker/centrifuge tube.
2. Add deionized water at specified ratio.
3. Shake/stir for specified time.
4. Let settle for 10 min (or centrifuge).
5. Measure pH with calibrated pH meter (2-point calibration: pH 4.01, 6.86, or 9.18).

### EC Measurement

**Standard**: Same extraction as pH or separate 1:5 (w/v) extraction.

**Procedure**:
1. Prepare extract at 1:5 (solid:water, w/v) for biochar, or 1:10 for compost.
2. Shake for 30 min; filter or let settle.
3. Measure with calibrated EC meter (calibrate with 1413 μS/cm standard at 25 °C).
4. Report in mS/cm or μS/cm, with temperature noted.

### Typical Values

| Material | pH Range | EC Range |
|----------|---------|----------|
| Garden waste (raw) | 5.5–7.0 | 1–3 mS/cm |
| Biochar (300 °C) | 6.5–8.0 | 0.5–2 mS/cm |
| Biochar (500 °C) | 8.0–10.0 | 1–3 mS/cm |
| Biochar (700 °C) | 9.0–11.5 | 1–5 mS/cm |
| Mature compost | 7.0–8.5 | 2–6 mS/cm |

---

## 8. Germination Index (GI) for Compost Maturity

The Germination Index is a bioassay that evaluates compost phytotoxicity and maturity.

### Standard
- **Zucconi et al. (1981)** — Original method
- **TMECC 05.05-A** (US Composting Council)

### Procedure

1. **Extract Preparation**:
   - Mix compost with deionized water at 1:10 (w/v).
   - Shake for 2 h at room temperature (or 30 min at 200 rpm).
   - Filter through Whatman No. 42 filter paper.
   - Centrifuge filtrate at 8000 rpm for 15 min (optional, for clarity).

2. **Seed Bioassay**:
   - Species: Chinese cabbage (白菜, *Brassica chinensis*) or cress (*Lepidium sativum*)
   - Place filter paper in 9 cm Petri dish.
   - Add 5 mL extract to Petri dish.
   - Place 10 seeds evenly; seal with parafilm (leave small gap for air).
   - Prepare control: 5 mL deionized water + 10 seeds.
   - Incubate in dark at 25 ± 1 °C for 48 h.
   - Count germinated seeds; measure root length (mm).
   - Replicates: ≥ 3 per treatment.

3. **Calculation**:

$$\text{Relative Seed Germination (\%)} = \frac{\text{Seeds germinated (treatment)}}{\text{Seeds germinated (control)}} \times 100$$

$$\text{Relative Root Growth (\%)} = \frac{\text{Mean root length (treatment)}}{\text{Mean root length (control)}} \times 100$$

$$\text{GI (\%)} = \frac{\text{Relative Seed Germination} \times \text{Relative Root Growth}}{100}$$

### Interpretation

| GI Value | Interpretation |
|----------|---------------|
| < 50% | Phytotoxic — compost not mature |
| 50–80% | Moderately mature — extended curing needed |
| ≥ 80% | Mature — safe for unrestricted plant use |
| > 100% | Plant growth stimulation (phytostimulant effect) |

---

## 9. Heavy Metal Analysis (ICP-OES/MS)

### Sample Digestion — EPA Method 3051A (Microwave-Assisted)

1. Weigh 0.25–0.5 g dried sample (< 0.15 mm) into PTFE/TFM digestion vessel.
2. Add 9 mL concentrated HNO₃ + 3 mL concentrated HCl (aqua regia).
3. Seal vessel; place in microwave digestion system.
4. Ramp: RT → 175 °C in 5.5 min; hold at 175 °C for 4.5 min.
5. Cool to < 50 °C.
6. Transfer to 50 mL volumetric flask; dilute to volume with ultrapure water.
7. Filter through 0.45 μm syringe filter.

### Alternative: Hot-Plate Digestion (GB/T 17141-1997)

1. Weigh 0.2–1.0 g into PTFE beaker.
2. Add 10 mL HNO₃ + 5 mL HClO₄ + 5 mL HF.
3. Heat on hot plate (120 °C → 180 °C → near dryness).
4. Re-dissolve residue in 1% HNO₃.
5. Dilute to 50 mL; filter.

### Measurement

| Instrument | Detection Limits | Best For |
|-----------|----------------|----------|
| **ICP-OES** | mg/L (ppm) range | Macro elements (Ca, Mg, K, Fe, Na); moderate heavy metals |
| **ICP-MS** | μg/L (ppb) range | Trace heavy metals (Cd, Pb, As, Cr, Hg) |

### Common Elements Analyzed

| Element | Chinese Standard Limit (Compost, NY 525-2012) | Unit |
|---------|---------------------------------------------|------|
| Cd | ≤ 3 | mg/kg |
| Pb | ≤ 100 | mg/kg |
| Cr | ≤ 150 | mg/kg |
| As | ≤ 30 | mg/kg |
| Hg | ≤ 5 | mg/kg |
| Cu | ≤ 500 | mg/kg |
| Zn | ≤ 500 | mg/kg |
| Ni | ≤ 100 | mg/kg |

### QA/QC Requirements
- Reagent blanks (every batch)
- Certified reference material (CRM) — e.g., GBW 07405 (soil), GBW 07603 (bush branches and leaves)
- Spike recovery: 85–115%
- RSD of triplicates: < 10%
- Calibration curve: R² > 0.999

---

## 10. Common Calculations & Formulas

### 10.1 Biochar / Product Yield

$$\text{Yield (\%)} = \frac{m_{\text{product}}}{m_{\text{feedstock (dry)}}} \times 100$$

For pyrolysis, also calculate:

$$\text{Bio-oil yield (\%)} = \frac{m_{\text{condensate}}}{m_{\text{feedstock (dry)}}} \times 100$$

$$\text{Gas yield (\%)} = 100 - \text{Biochar yield} - \text{Bio-oil yield}$$

### 10.2 Removal Efficiency (Adsorption)

$$\text{Removal (\%)} = \frac{C_0 - C_e}{C_0} \times 100$$

Where:
- C₀ = initial concentration (mg/L)
- Cₑ = equilibrium concentration (mg/L)

### 10.3 Adsorption Capacity

**At time t:**

$$q_t = \frac{(C_0 - C_t) \times V}{m}$$

**At equilibrium:**

$$q_e = \frac{(C_0 - C_e) \times V}{m}$$

Where:
- qₜ, qₑ = adsorption capacity at time t or at equilibrium (mg/g)
- V = solution volume (L)
- m = adsorbent mass (g)

### 10.4 Adsorption Isotherm Models

**Langmuir:**

$$\frac{C_e}{q_e} = \frac{1}{q_m K_L} + \frac{C_e}{q_m}$$

- Plot Cₑ/qₑ vs. Cₑ → slope = 1/qₘ, intercept = 1/(qₘ·K_L)
- qₘ = maximum monolayer adsorption capacity (mg/g)
- K_L = Langmuir constant (L/mg)

**Freundlich:**

$$\ln q_e = \ln K_F + \frac{1}{n} \ln C_e$$

- Plot ln qₑ vs. ln Cₑ → slope = 1/n, intercept = ln K_F
- K_F = Freundlich constant [(mg/g)(L/mg)^(1/n)]
- 1/n = heterogeneity factor (0.1–1 favorable)

### 10.5 Adsorption Kinetic Models

**Pseudo-first-order (Lagergren):**

$$\ln(q_e - q_t) = \ln q_e - k_1 t$$

**Pseudo-second-order (Ho & McKay):**

$$\frac{t}{q_t} = \frac{1}{k_2 q_e^2} + \frac{t}{q_e}$$

- Plot t/qₜ vs. t → slope = 1/qₑ, intercept = 1/(k₂·qₑ²)

**Intra-particle diffusion (Weber & Morris):**

$$q_t = k_i t^{0.5} + C$$

### 10.6 Composting Calculations

**Organic matter loss (OM loss):**

$$\text{OM loss (\%)} = 100 - 100 \times \frac{X_1 (100 - X_2)}{X_2 (100 - X_1)}$$

Where:
- X₁ = initial ash content (%)
- X₂ = final ash content (%)

**C/N ratio:**

$$\text{C/N} = \frac{\text{Total Organic Carbon (\%)}}{\text{Total Nitrogen (\%)}}$$

**T value (stability index):**

$$T = \frac{\text{TOC at time } t}{\text{TOC at time } 0}$$

### 10.7 Higher Heating Value (Estimated)

**Channiwala & Parikh (2002):**

$$\text{HHV (MJ/kg)} = 0.3491\text{C} + 1.1783\text{H} + 0.1005\text{S} - 0.1034\text{O} - 0.0151\text{N} - 0.0211\text{Ash}$$

(All values in wt%, dry basis)

### 10.8 BET Surface Area (from N₂ adsorption data)

BET equation (linear form):

$$\frac{1}{W\left(\frac{P_0}{P} - 1\right)} = \frac{1}{W_m C} + \frac{C - 1}{W_m C} \times \frac{P}{P_0}$$

Where:
- W = weight of gas adsorbed at relative pressure P/P₀
- Wₘ = monolayer capacity
- C = BET constant (related to adsorption energy)

$$S_{\text{BET}} = \frac{W_m \times N_A \times A_{\text{cs}}}{M_{\text{gas}} \times m_{\text{sample}}}$$

Where:
- Nₐ = Avogadro's number
- A_cs = cross-sectional area of N₂ = 0.162 nm²
- M_gas = molar mass of N₂ = 28.014 g/mol

---

## Quick Reference Card

| Analysis | Key Standard | Typical Sample Size | Key Result Unit |
|----------|-------------|-------------------|-----------------|
| Proximate | ASTM D3172-3175 / GB/T 28731 | 1 g | wt% |
| Ultimate (CHNS/O) | ASTM D5373 | 2–5 mg | wt% |
| Lignocellulose | Van Soest (ANKOM) | 0.5–1 g | wt% |
| BET surface area | ISO 9277 | 0.05–0.5 g | m²/g |
| FTIR | — | 1–2 mg (KBr) | cm⁻¹ |
| TGA | ISO 11358 | 5–15 mg | wt% / °C |
| pH | NY/T 1377 / IBI std | 1–5 g | pH unit |
| EC | NY/T 1377 | 1–5 g | mS/cm |
| Germination Index | Zucconi (1981) | 10 g compost | % |
| Heavy metals (ICP) | EPA 3051A / GB 17141 | 0.25–0.5 g | mg/kg |
