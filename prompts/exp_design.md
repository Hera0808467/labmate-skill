# 🧫 Experiment Design Module — `/exp-design`

> Rigorous experimental design for garden waste treatment research: single-factor, orthogonal, RSM, and beyond.

---

## 1. Single-Factor Experiment Template (单因素实验)

### 1.1 Design Framework

```markdown
## Single-Factor Experiment: [Title]

### Objective
Investigate the effect of [independent variable] on [response variable]
in [system/process].

### Fixed Conditions
| Parameter | Value | Justification |
|-----------|-------|---------------|
| Temperature | 25 ± 1 °C | Room temperature control |
| pH | 7.0 ± 0.1 | Neutral conditions |
| Contact time | 24 h | Ensure equilibrium |
| ... | ... | ... |

### Variable Levels
| Level | [Variable Name] ([Unit]) |
|-------|--------------------------|
| 1 | [value] |
| 2 | [value] |
| 3 | [value] |
| 4 | [value] |
| 5 | [value] |

### Controls
- **Blank control** (空白对照): Same procedure without [adsorbent/inoculant/...]
- **Positive control** (阳性对照): [reference material] under same conditions
- **Negative control** (阴性对照): [if applicable]

### Replicates
Each treatment in triplicate (n = 3). Total runs = [levels] × 3 = ___

### Response Variables
1. Primary: [e.g., removal efficiency (%)]
2. Secondary: [e.g., final pH, weight loss]

### Run Table
| Run | [Variable] | Rep 1 | Rep 2 | Rep 3 | Mean ± SD |
|-----|-----------|-------|-------|-------|-----------|
| 1 | [value] | | | | |
| 2 | [value] | | | | |
| ... | ... | | | | |
```

### 1.2 Common Single-Factor Variables in Garden Waste Research

| Experiment Type | Typical Variables | Typical Levels |
|----------------|-------------------|----------------|
| Pyrolysis | Temperature | 300, 400, 500, 600, 700 °C |
| Pyrolysis | Residence time | 15, 30, 60, 90, 120 min |
| Pyrolysis | Heating rate | 5, 10, 15, 20, 25 °C/min |
| Composting | C/N ratio | 15, 20, 25, 30, 35 |
| Composting | Moisture content | 40, 50, 55, 60, 70% |
| Composting | Turning frequency | 1, 3, 5, 7, 14 days |
| Adsorption | Initial concentration | 10, 25, 50, 100, 200 mg/L |
| Adsorption | Adsorbent dosage | 0.5, 1.0, 2.0, 4.0, 8.0 g/L |
| Adsorption | pH | 2, 4, 6, 7, 8, 10 |
| Adsorption | Contact time | 5, 15, 30, 60, 120, 240, 480, 720, 1440 min |
| Adsorption | Temperature | 15, 25, 35, 45 °C |
| Anaerobic digestion | Substrate-to-inoculum ratio (S/I) | 0.5, 1.0, 1.5, 2.0, 3.0 |
| Anaerobic digestion | Temperature | 25, 35, 45, 55 °C |

---

## 2. Orthogonal Experiment Design (正交实验设计)

### 2.1 Standard Orthogonal Arrays

**L₉(3⁴) — 4 factors, 3 levels, 9 runs**

| Run | Factor A | Factor B | Factor C | Factor D | Response |
|-----|----------|----------|----------|----------|----------|
| 1 | 1 | 1 | 1 | 1 | |
| 2 | 1 | 2 | 2 | 2 | |
| 3 | 1 | 3 | 3 | 3 | |
| 4 | 2 | 1 | 2 | 3 | |
| 5 | 2 | 2 | 3 | 1 | |
| 6 | 2 | 3 | 1 | 2 | |
| 7 | 3 | 1 | 3 | 2 | |
| 8 | 3 | 2 | 1 | 3 | |
| 9 | 3 | 3 | 2 | 1 | |

**L₁₆(4⁵) — 5 factors, 4 levels, 16 runs**

| Run | A | B | C | D | E | Response |
|-----|---|---|---|---|---|----------|
| 1 | 1 | 1 | 1 | 1 | 1 | |
| 2 | 1 | 2 | 2 | 2 | 2 | |
| 3 | 1 | 3 | 3 | 3 | 3 | |
| 4 | 1 | 4 | 4 | 4 | 4 | |
| 5 | 2 | 1 | 2 | 3 | 4 | |
| 6 | 2 | 2 | 1 | 4 | 3 | |
| 7 | 2 | 3 | 4 | 1 | 2 | |
| 8 | 2 | 4 | 3 | 2 | 1 | |
| 9 | 3 | 1 | 3 | 4 | 2 | |
| 10 | 3 | 2 | 4 | 3 | 1 | |
| 11 | 3 | 3 | 1 | 2 | 4 | |
| 12 | 3 | 4 | 2 | 1 | 3 | |
| 13 | 4 | 1 | 4 | 2 | 3 | |
| 14 | 4 | 2 | 3 | 1 | 4 | |
| 15 | 4 | 3 | 2 | 4 | 1 | |
| 16 | 4 | 4 | 1 | 3 | 2 | |

**L₂₇(3¹³) — Up to 13 factors, 3 levels, 27 runs**
> Use when you have many factors in a screening experiment. Typically assign 4–6 factors and leave remaining columns for error estimation.

### 2.2 Range Analysis Template (极差分析)

```markdown
| Factor | Level 1 (K₁) | Level 2 (K₂) | Level 3 (K₃) | Range (R) | Rank |
|--------|--------------|--------------|--------------|-----------|------|
| A: Temperature | K₁ₐ = ___ | K₂ₐ = ___ | K₃ₐ = ___ | Rₐ = ___ | ___ |
| B: Time | K₁ᵦ = ___ | K₂ᵦ = ___ | K₃ᵦ = ___ | Rᵦ = ___ | ___ |
| C: Dosage | K₁꜀ = ___ | K₂꜀ = ___ | K₃꜀ = ___ | R꜀ = ___ | ___ |
| D: pH | K₁ᴅ = ___ | K₂ᴅ = ___ | K₃ᴅ = ___ | Rᴅ = ___ | ___ |

Factor significance order: ___ > ___ > ___ > ___
Optimal combination: A___B___C___D___
```

### 2.3 ANOVA for Orthogonal Design

```markdown
| Source | SS | df | MS | F | F_crit | Significance |
|--------|-----|-----|------|------|--------|-------------|
| A | | | | | | |
| B | | | | | | |
| C | | | | | | |
| Error | | | | | | |
| Total | | | | | | |
```

---

## 3. Response Surface Methodology (RSM / 响应面法)

### 3.1 Box-Behnken Design (BBD)

**3 factors → 17 runs (with 5 center points)**

#### Variable Coding Table

```markdown
| Factor | Symbol | Unit | Low (−1) | Center (0) | High (+1) |
|--------|--------|------|----------|------------|-----------|
| Pyrolysis temperature | X₁ | °C | 400 | 550 | 700 |
| Residence time | X₂ | min | 30 | 75 | 120 |
| Heating rate | X₃ | °C/min | 5 | 12.5 | 20 |
```

#### BBD Run Table (3 factors)

| Run | X₁ | X₂ | X₃ | Response |
|-----|-----|-----|-----|----------|
| 1 | −1 | −1 | 0 | |
| 2 | +1 | −1 | 0 | |
| 3 | −1 | +1 | 0 | |
| 4 | +1 | +1 | 0 | |
| 5 | −1 | 0 | −1 | |
| 6 | +1 | 0 | −1 | |
| 7 | −1 | 0 | +1 | |
| 8 | +1 | 0 | +1 | |
| 9 | 0 | −1 | −1 | |
| 10 | 0 | +1 | −1 | |
| 11 | 0 | −1 | +1 | |
| 12 | 0 | +1 | +1 | |
| 13 | 0 | 0 | 0 | |
| 14 | 0 | 0 | 0 | |
| 15 | 0 | 0 | 0 | |
| 16 | 0 | 0 | 0 | |
| 17 | 0 | 0 | 0 | |

#### Second-Order Polynomial Model

```
Y = β₀ + β₁X₁ + β₂X₂ + β₃X₃ + β₁₂X₁X₂ + β₁₃X₁X₃ + β₂₃X₂X₃
    + β₁₁X₁² + β₂₂X₂² + β₃₃X₃²
```

### 3.2 Central Composite Design (CCD)

**3 factors → 20 runs (6 axial + 6 factorial + 8 center points, α = 1.682 for rotatability)**

Same coding table as BBD, but includes axial points at ±α:

| Point Type | X₁ | X₂ | X₃ |
|-----------|-----|-----|-----|
| Factorial (2³) | ±1 | ±1 | ±1 |
| Axial | ±α | 0 | 0 |
| Axial | 0 | ±α | 0 |
| Axial | 0 | 0 | ±α |
| Center | 0 | 0 | 0 |

### 3.3 Python Code for Generating RSM Designs

```python
# Using pyDOE2 library
from pyDOE2 import bbdesign, ccdesign
import pandas as pd
import numpy as np

# Box-Behnken Design (3 factors)
bbd = bbdesign(3, center=5)
factors = {
    'X1_Temperature_C':    [400, 550, 700],     # [low, center, high]
    'X2_Time_min':         [30, 75, 120],
    'X3_HeatingRate_C_min': [5, 12.5, 20]
}

# Convert coded to actual values
df = pd.DataFrame(bbd, columns=['X1_coded', 'X2_coded', 'X3_coded'])
for i, (name, levels) in enumerate(factors.items()):
    col = f'X{i+1}_coded'
    center, half_range = levels[1], (levels[2] - levels[0]) / 2
    df[name] = center + df[col] * half_range

df['Run'] = range(1, len(df) + 1)
df['Response'] = ''
print(df.to_string(index=False))
```

### 3.4 RSM Model Validation Checklist

- [ ] Model p-value < 0.05 (significant)
- [ ] Lack-of-fit p-value > 0.05 (not significant)
- [ ] R² > 0.90
- [ ] Adjusted R² close to R² (difference < 0.2)
- [ ] Predicted R² close to Adjusted R² (difference < 0.2)
- [ ] Adequate precision > 4
- [ ] Residuals are normally distributed (normal probability plot)
- [ ] Residuals vs. predicted show no pattern (constant variance)
- [ ] Confirmation experiment within 95% prediction interval

---

## 4. Variable Control Table Template

### 4.1 Comprehensive Variable Classification

```markdown
## Experiment: [Title]

### Independent Variables (Manipulated)
| Variable | Symbol | Unit | Range | Levels | Method of Control |
|----------|--------|------|-------|--------|-------------------|
| Pyrolysis temp. | X₁ | °C | 400–700 | 400, 550, 700 | Tube furnace PID controller |
| Residence time | X₂ | min | 30–120 | 30, 75, 120 | Timer + manual removal |

### Dependent Variables (Measured)
| Variable | Symbol | Unit | Measurement Method | Instrument | Precision |
|----------|--------|------|--------------------|------------|-----------|
| Biochar yield | Y₁ | wt% | Gravimetric | Analytical balance | ±0.0001 g |
| BET surface area | Y₂ | m²/g | N₂ adsorption-desorption | Micromeritics ASAP 2460 | ±0.5 m²/g |
| pH | Y₃ | — | 1:20 solid-liquid ratio | pH meter (Mettler Toledo) | ±0.01 |

### Controlled Variables (Fixed)
| Variable | Set Value | Tolerance | Control Method |
|----------|-----------|-----------|----------------|
| Feedstock particle size | 1–2 mm | Pass 2mm sieve, retain on 1mm | Sieving |
| N₂ flow rate | 100 mL/min | ±5 mL/min | Mass flow controller |
| Feedstock moisture | <10% | Air-dry 48h at 60°C | Oven drying |
| Sample mass | 10.00 g | ±0.01 g | Analytical balance |

### Extraneous Variables (Monitored)
| Variable | Monitoring Method | Acceptable Range |
|----------|-------------------|-----------------|
| Lab humidity | Hygrometer | 30–70% RH |
| Ambient temperature | Thermometer | 20–28 °C |
```

---

## 5. Standard Operating Procedures (SOPs)

### 5.1 SOP: Aerobic Composting of Garden Waste (好氧堆肥)

```markdown
### SOP-001: Aerobic Composting of Garden Waste
Version: 1.0 | Date: YYYY-MM-DD | Author: ___

#### 1. Objective
To compost garden waste (branches, leaves, grass) under controlled aerobic conditions
and monitor maturity indicators over time.

#### 2. Materials
- Garden waste: branches (chipped to ≤2 cm), leaves, grass clippings
- Bulking agent: wood chips or rice husk (optional)
- Nitrogen source: urea or chicken manure (to adjust C/N if needed)
- Water: tap water for moisture adjustment
- Compost bins: 60 L insulated reactors with aeration holes (or windrow setup)

#### 3. Equipment
- Compost thermometer (0–100 °C, 50 cm probe)
- Analytical balance (±0.01 g)
- pH meter, EC meter
- Moisture analyzer or oven (105 °C)
- C/N analyzer (Elementar Vario MAX) or outsource

#### 4. Procedure

**Day 0 — Setup**
1. Collect and characterize feedstock (moisture, C/N, pH, bulk density)
2. Shred branches to ≤2 cm using garden shredder
3. Mix feedstock to target C/N = [25–30]:1 and moisture = [55–65]%
   - Calculate mixing ratios using: C/N_mix = Σ(mᵢ × Cᵢ) / Σ(mᵢ × Nᵢ)
4. Load into reactors (fill to ~80% capacity for aeration space)
5. Record initial weight
6. Insert temperature probes (top, middle, bottom)

**Daily monitoring**
1. Record temperature at 3 positions (08:00, 14:00, 20:00)
2. Check and record moisture (squeeze test or gravimetric)
3. Observe and record odor, color, insect activity

**Turning schedule**
- Turn every [3/5/7] days (or when T drops below 50 °C during thermophilic phase)
- Adjust moisture if below 50% (add water) or above 70% (add dry bulking agent)

**Sampling schedule** (Day 0, 3, 7, 14, 21, 30, 45, 60, 90)
1. Take composite samples from 5 points (4 corners + center)
2. Mix thoroughly, quarter, take ~500 g
3. Split: 200 g fresh for biological tests, 300 g air-dried for chemical analysis
4. Store fresh samples at 4 °C (use within 48 h)

**Analyses**
| Day | Temp | pH | EC | Moisture | C/N | NH₄⁺/NO₃⁻ | GI | Microbial |
|-----|------|----|----|----------|-----|-----------|-----|-----------|
| 0 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | optional |
| 7 | ✓ | ✓ | ✓ | ✓ | | ✓ | | |
| ... | ... | ... | ... | ... | ... | ... | ... | ... |

#### 5. Maturity Criteria
- Germination Index (GI) ≥ 80%
- C/N < 20 (or C/N decrease > 40% of initial)
- NH₄⁺-N/NO₃⁻-N < 0.16
- Temperature stable near ambient for >5 days
- No foul odor, dark brown color, earthy smell

#### 6. Safety
- Wear gloves, lab coat, mask when handling compost
- Aspergillus risk — avoid inhaling dust, especially immunocompromised individuals
- Wash hands after handling
- Proper ventilation in enclosed composting areas
```

### 5.2 SOP: Slow Pyrolysis of Garden Waste (慢速热解)

```markdown
### SOP-002: Slow Pyrolysis of Garden Waste
Version: 1.0 | Date: YYYY-MM-DD | Author: ___

#### 1. Objective
To produce biochar from garden waste via slow pyrolysis at controlled temperatures.

#### 2. Materials
- Garden waste feedstock: [specify species, plant part]
- N₂ gas (99.99% purity) for inert atmosphere
- Quartz boat or ceramic crucible

#### 3. Equipment
- Tube furnace (e.g., OTF-1200X) with PID temperature controller
- Mass flow controller (MFC) for N₂
- Desiccator with silica gel
- Analytical balance (±0.0001 g)
- Muffle furnace (for proximate analysis)

#### 4. Feedstock Preparation
1. Air-dry feedstock at 60 °C for 48 h (or until constant weight)
2. Grind using plant mill → sieve to target particle size [0.5–1.0 mm]
3. Store in sealed bags with desiccant
4. Conduct proximate analysis (moisture, volatile matter, fixed carbon, ash)
   per ASTM D1762-84 or GB/T 28731-2012
5. Conduct ultimate analysis (C, H, N, S, O by difference)

#### 5. Pyrolysis Procedure
1. Weigh sample: [10.00 ± 0.01] g into quartz boat
2. Place boat in center of tube furnace
3. Seal furnace tube, check for leaks with soap solution
4. Purge with N₂ at [200 mL/min] for [15 min] to remove air
5. Reduce N₂ flow to [100 mL/min]
6. Set temperature program:
   - Ramp at [10 °C/min] to target temperature [___°C]
   - Hold at target temperature for [___min]
7. Allow natural cooling to <100 °C under N₂ flow
8. Remove biochar, weigh immediately, transfer to desiccator
9. Calculate yield: Biochar yield (%) = (m_biochar / m_feedstock) × 100

#### 6. Safety ⚠️
- **HIGH TEMPERATURE HAZARD**: Furnace reaches 300–700 °C. Use heat-resistant gloves.
- **GAS HAZARD**: Pyrolysis produces CO, CH₄, volatile organics. Ensure fume hood operation.
- **ASPHYXIATION RISK**: N₂ displaces O₂. Ensure lab ventilation.
- **BURN RISK**: Do not open furnace until T < 100 °C.
- Keep fire extinguisher accessible.
- Never leave running furnace unattended.
```

### 5.3 SOP: Batch Adsorption Experiment (批次吸附实验)

```markdown
### SOP-003: Batch Adsorption of Heavy Metals by Biochar
Version: 1.0 | Date: YYYY-MM-DD | Author: ___

#### 1. Objective
To evaluate the adsorption capacity of garden waste biochar for [target pollutant]
from aqueous solution.

#### 2. Materials
- Biochar (prepared per SOP-002, ground to <0.15 mm / 100 mesh)
- Target pollutant stock solution: [e.g., 1000 mg/L Pb(NO₃)₂ in DI water]
- 0.1 M HCl and 0.1 M NaOH (for pH adjustment)
- 0.01 M NaNO₃ or KNO₃ (background electrolyte)
- Deionized water (18.2 MΩ·cm)

#### 3. Equipment
- Orbital shaker (temperature-controlled, e.g., THZ-98A)
- pH meter (calibrated daily with pH 4.00, 7.00, 10.00 buffers)
- Centrifuge (≥4000 rpm)
- 0.45 μm syringe filters (MCE or nylon)
- ICP-OES or AAS for metal analysis
- 50 mL or 100 mL conical flasks / centrifuge tubes

#### 4. Procedure

**Stock solution preparation**
1. Dissolve [___] g Pb(NO₃)₂ in 1 L volumetric flask with DI water
2. Acidify with 1 mL concentrated HNO₃ to prevent precipitation
3. Verify concentration by ICP-OES

**Adsorption experiments**
1. Weigh [0.0500 ± 0.0005] g biochar into 100 mL conical flask
2. Add [50.0 mL] of pollutant solution at target concentration
3. Adjust pH to target value using 0.1 M HCl/NaOH (record volume added)
4. Seal with parafilm
5. Place on orbital shaker at [150 rpm], [25 ± 1 °C], for [target time]
6. After adsorption, centrifuge at [4000 rpm, 10 min]
7. Filter supernatant through 0.45 μm membrane
8. Acidify filtrate with 2% HNO₃ for metal analysis
9. Measure residual concentration by ICP-OES/AAS

**Calculations**
- Removal efficiency: R(%) = (C₀ − Cₑ) / C₀ × 100
- Adsorption capacity: qₑ (mg/g) = (C₀ − Cₑ) × V / m
  where C₀ = initial conc. (mg/L), Cₑ = equilibrium conc. (mg/L),
  V = solution volume (L), m = adsorbent mass (g)

#### 5. Experiment Types

**Kinetics study**: Fix C₀, dosage, pH, T; vary contact time
- Time points: 5, 10, 15, 30, 60, 120, 240, 480, 720, 1440 min
- Use separate flasks for each time point (not sequential sampling)

**Isotherm study**: Fix time (equilibrium), dosage, pH, T; vary C₀
- Concentrations: 10, 25, 50, 75, 100, 150, 200, 300 mg/L

**Effect of pH**: Fix C₀, dosage, time, T; vary pH
- pH values: 2, 3, 4, 5, 6, 7, 8, 9, 10

**Thermodynamic study**: Fix C₀, dosage, pH, time; vary T
- Temperatures: 288, 298, 308, 318 K (15, 25, 35, 45 °C)

#### 6. Quality Control
- All treatments in triplicate
- Include blank (no adsorbent) to check for wall adsorption / precipitation
- Include adsorbent blank (adsorbent + DI water) to check for leaching
- Spike recovery test: ≥90% recovery
- Calibration curve R² ≥ 0.999 with ≥5 standards

#### 7. Safety ⚠️
- Heavy metal solutions are toxic. Wear nitrile gloves and safety goggles.
- Collect all heavy metal waste in designated containers. Do NOT pour down drain.
- HCl and NaOH are corrosive. Handle in fume hood.
- Concentrated HNO₃: strong oxidizer, use in fume hood.
```

---

## 6. Safety Considerations Checklist

### General Lab Safety
- [ ] Lab coat, safety goggles, closed-toe shoes at all times
- [ ] Know location of: fire extinguisher, eyewash station, first aid kit, emergency shower
- [ ] MSDS/SDS sheets available for all chemicals used
- [ ] Waste segregation: heavy metals, organic solvents, acids/bases, general waste

### High-Temperature Operations (Pyrolysis, Calcination)
- [ ] Heat-resistant gloves rated for working temperature
- [ ] Fume hood operational and verified
- [ ] N₂ cylinder secured and regulator functional
- [ ] O₂ monitor in lab if using large quantities of inert gas
- [ ] Do not leave furnace unattended during operation
- [ ] Cool-down to <100 °C before opening

### Chemical Handling
- [ ] Concentrated acids/bases: handle in fume hood with appropriate PPE
- [ ] Heavy metal solutions: designated waste containers, never down the drain
- [ ] Organic solvents: fire risk, use away from ignition sources
- [ ] Label ALL containers with: chemical name, concentration, date, operator

### Biological (Composting, AD)
- [ ] Dust mask / N95 when handling dry compost (Aspergillus risk)
- [ ] Gloves for all compost handling
- [ ] Biosafety considerations for anaerobic digestion (pathogens in inoculum)
- [ ] H₂S monitoring for anaerobic digestion

---

## 7. Quick-Start Prompt

When the user invokes `/exp-design`, ask these clarifying questions:

1. **Objective**: What are you trying to optimize or investigate?
2. **Response variable(s)**: What will you measure as the output?
3. **Factors**: Which variables do you want to study? How many?
4. **Levels**: What ranges are feasible for each factor?
5. **Design type preference**: Single-factor, orthogonal, RSM, or let me recommend?
6. **Constraints**: Equipment limitations? Budget? Time? Sample quantity?
7. **Available instruments**: What characterization methods can you access?
8. **Prior data**: Any preliminary results or literature values to inform level selection?
