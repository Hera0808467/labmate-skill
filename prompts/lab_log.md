# 📓 Lab Log Module — `/lab-log`

> Structured experiment logging, progress tracking, equipment calibration, and sample management for garden waste treatment research.

---

## 1. Structured Experiment Entry Format

### 1.1 Full Entry Template

```markdown
═══════════════════════════════════════════════════════════════
LAB LOG ENTRY
═══════════════════════════════════════════════════════════════

## Header
- **Experiment ID**: [Project]-[Method]-[Batch]-[Run]
  Example: GW-PY-B03-R05 (Garden Waste, Pyrolysis, Batch 3, Run 5)
- **Date**: YYYY-MM-DD
- **Time**: HH:MM – HH:MM
- **Operator**: [Name]
- **Supervisor**: [Name] (if applicable)
- **Location**: Lab [room number], [building]

## Objective
[One clear sentence stating what this experiment aims to achieve]
Example: "To pyrolyze garden waste (camphor tree branches) at 500 °C
for 60 min and characterize the resulting biochar."

## Hypothesis (if applicable)
[Testable prediction]
Example: "Increasing pyrolysis temperature from 400 to 600 °C will
decrease biochar yield but increase BET surface area."

## Materials
| Item | Specification | Quantity | Lot/Batch No. | Supplier |
|------|--------------|----------|---------------|----------|
| Garden waste (branches) | Camphor tree, air-dried, <2mm | 50 g | Collected 2025-10-15 | Campus |
| N₂ gas | 99.99% purity | ~5 L | #CYL-2025-089 | Praxair |
| Quartz boat | 100×30×15 mm | 1 | — | — |

## Equipment
| Instrument | Model | ID/Asset No. | Last Calibrated |
|-----------|-------|-------------|-----------------|
| Tube furnace | OTF-1200X | EQ-TF-003 | 2025-09-20 |
| Analytical balance | Mettler Toledo ME204 | EQ-BAL-007 | 2025-10-01 |
| Mass flow controller | Sevenstar D08-1F | EQ-MFC-002 | 2025-09-15 |

## Procedure (with timestamps)
| Time | Step | Details | Notes |
|------|------|---------|-------|
| 09:00 | Weigh feedstock | 10.0032 g into quartz boat | Balance tared |
| 09:05 | Load sample | Placed in center of tube furnace | Position marked |
| 09:08 | Seal & purge | Sealed tube, N₂ at 200 mL/min for 15 min | Checked leak with soap |
| 09:23 | Reduce flow | N₂ reduced to 100 mL/min | Stable reading |
| 09:25 | Start heating | Ramp 10°C/min to 500°C | Program #3 loaded |
| 10:12 | Reached target | Furnace reads 500°C | Overshoot to 508°C for ~2 min |
| 10:12 | Hold | Hold at 500°C for 60 min | — |
| 11:12 | Cooling | Turned off heater, N₂ flow maintained | — |
| 13:00 | Sample retrieval | T = 82°C, removed quartz boat | Used heat-resistant gloves |
| 13:05 | Weigh biochar | 3.8215 g | Yield = 38.21% |
| 13:10 | Storage | Transferred to labeled ziplock bag → desiccator | Sample ID: GW-PY-500-60-R1 |

## Raw Observations
- **Visual**: Feedstock changed from light brown to black; uniform carbonization
- **Odor**: Faint smoky/woody smell upon opening furnace (well below concerning level)
- **Texture**: Brittle, easily crumbled by hand
- **Color**: Deep black, matte finish
- **Unexpected**: Small amount of tar condensate visible at tube outlet (~0.5 mL)

## Data Collected
| Parameter | Value | Unit | Method |
|-----------|-------|------|--------|
| Feedstock mass | 10.0032 | g | Gravimetric |
| Biochar mass | 3.8215 | g | Gravimetric |
| Biochar yield | 38.21 | wt% | Calculation |
| Furnace overshoot | +8 | °C | Furnace display |
| Tar condensate | ~0.5 | mL | Visual estimate |

## Anomalies & Deviations
| # | Description | Severity | Action Taken | Impact Assessment |
|---|-------------|----------|-------------|-------------------|
| 1 | Furnace overshot to 508°C for ~2 min | Low | No action; within acceptable range | Minimal; <1% yield difference expected |
| 2 | Tar at tube outlet | Info | Cleaned after experiment | Normal; collect for future bio-oil analysis |

## Calculations
```
Biochar yield (%) = (m_biochar / m_feedstock) × 100
                  = (3.8215 / 10.0032) × 100
                  = 38.21%
```

## Photos / Attachments
- [ ] Photo: Feedstock before pyrolysis → `photos/GW-PY-500-60-R1_before.jpg`
- [ ] Photo: Biochar after pyrolysis → `photos/GW-PY-500-60-R1_after.jpg`
- [ ] Furnace temperature log (exported) → `data/furnace_log_20251020.csv`

## Next Steps
- [ ] Repeat at 500°C: runs R2 and R3 (to complete triplicate)
- [ ] Proceed to 600°C series after 500°C triplicates complete
- [ ] Send biochar samples for BET analysis (book Micromeritics ASAP by Friday)
- [ ] Grind biochar to <0.15 mm for adsorption experiments

## Sign-off
- **Operator**: _______________ Date: ___________
- **Supervisor review**: _______________ Date: ___________
```

### 1.2 Quick Entry Template (Abbreviated)

For routine repeat experiments:

```markdown
## Quick Log: [Experiment ID]
- **Date**: YYYY-MM-DD | **Operator**: [Name]
- **Conditions**: [Key parameters, e.g., 500°C / 60 min / N₂ 100 mL/min]
- **Input**: [mass] g | **Output**: [mass] g | **Yield**: [%]
- **Observations**: [Brief notes]
- **Anomalies**: [None / Description]
- **Status**: ✅ Complete / ⚠️ Issue / ❌ Failed
```

---

## 2. Progress Tracking

### 2.1 Experiment Progress Table

```markdown
## Research Progress Tracker
### Project: [Title]
### Period: YYYY-MM to YYYY-MM

| # | Experiment | Status | Start | End | Runs | Notes |
|---|-----------|--------|-------|-----|------|-------|
| 1 | Feedstock collection & characterization | ✅ Complete | 10-01 | 10-10 | — | Proximate + Ultimate done |
| 2 | Single-factor: Temperature (300–700°C) | ✅ Complete | 10-11 | 10-25 | 15/15 | All triplicates done |
| 3 | Single-factor: Time (15–120 min) | 🔄 In Progress | 10-26 | — | 9/15 | 3 levels remaining |
| 4 | Single-factor: Heating rate (5–20°C/min) | ⏳ Planned | — | — | 0/15 | After #3 |
| 5 | RSM (BBD) | ⏳ Planned | — | — | 0/17 | After single-factor |
| 6 | Biochar characterization (FTIR, XRD, SEM, BET) | ⏳ Planned | — | — | — | Book instruments |
| 7 | Adsorption kinetics | ⏳ Planned | — | — | — | After characterization |
| 8 | Adsorption isotherms | ⏳ Planned | — | — | — | |
| 9 | Thermodynamics | ⏳ Planned | — | — | — | |
| 10 | Data analysis & paper writing | ⏳ Planned | — | — | — | Target: Bioresource Tech |

Legend: ✅ Complete | 🔄 In Progress | ⏳ Planned | ❌ Cancelled | ⚠️ Blocked
```

### 2.2 Kanban Board

```markdown
## Kanban: Week of YYYY-MM-DD

| 📋 Planned | 🔬 In Progress | 📊 Analysis | ✅ Done |
|-----------|---------------|------------|--------|
| Heating rate expts | Time series (45 min) | Temperature data → ANOVA | Feedstock characterization |
| Book SEM time | Time series (60 min) | | Temperature single-factor |
| Order HCl 0.1M | | | Literature review draft |
| | | | Proximate analysis |
```

### 2.3 Milestone Timeline

```markdown
## Key Milestones

| Milestone | Target Date | Status | Actual Date |
|-----------|------------|--------|-------------|
| Literature review complete | 2025-10-15 | ✅ | 2025-10-12 |
| Feedstock characterized | 2025-10-20 | ✅ | 2025-10-18 |
| Single-factor experiments done | 2025-11-15 | 🔄 | — |
| RSM experiments done | 2025-12-01 | ⏳ | — |
| All characterization complete | 2025-12-15 | ⏳ | — |
| Adsorption experiments done | 2026-01-15 | ⏳ | — |
| Data analysis complete | 2026-02-01 | ⏳ | — |
| First manuscript draft | 2026-02-28 | ⏳ | — |
| Manuscript submitted | 2026-03-15 | ⏳ | — |
| Thesis defense | 2026-06-01 | ⏳ | — |
```

---

## 3. Equipment Calibration Log

### 3.1 Calibration Record Template

```markdown
## Equipment Calibration Log

### Instrument: [Name]
- **Model**: [Model number]
- **Asset ID**: [Lab inventory number]
- **Location**: Lab [room], [bench/position]
- **Calibration interval**: [Monthly / Quarterly / Annually]

| Date | Performed By | Standard Used | Reading | Expected | Deviation | Pass/Fail | Next Due |
|------|-------------|--------------|---------|----------|-----------|-----------|----------|
| 2025-10-01 | [Name] | pH 4.00 buffer | 4.02 | 4.00 | +0.02 | ✅ Pass | 2025-11-01 |
| 2025-10-01 | [Name] | pH 7.00 buffer | 7.01 | 7.00 | +0.01 | ✅ Pass | 2025-11-01 |
| 2025-10-01 | [Name] | pH 10.00 buffer | 9.98 | 10.00 | −0.02 | ✅ Pass | 2025-11-01 |
```

### 3.2 Common Instruments & Calibration Standards

| Instrument | Calibration Standards | Frequency | Acceptance Criteria |
|-----------|----------------------|-----------|-------------------|
| pH meter | pH 4.00, 7.00, 10.00 buffers | Before each use (or daily) | ±0.05 pH units |
| EC meter | 1413 μS/cm KCl standard | Weekly | ±5% |
| Analytical balance | 100 mg, 1 g, 10 g, 100 g, 200 g standard weights | Monthly | ±0.0002 g (0.1 mg balance) |
| Tube furnace | Thermocouple verification at 200, 400, 600 °C | Quarterly | ±5 °C |
| UV-Vis spectrophotometer | Wavelength: holmium oxide filter; Absorbance: KCr₂O₇ standards | Monthly | ±1 nm; ±0.005 Abs |
| ICP-OES | Multi-element standard solutions (NIST traceable) | Each run | ±5% of certified value |
| Oven/drying chamber | Verified thermometer at 60, 105 °C | Quarterly | ±2 °C |

### 3.3 Maintenance Log

```markdown
## Maintenance Record: [Instrument Name] ([Asset ID])

| Date | Issue / Maintenance | Performed By | Parts Replaced | Status | Next Scheduled |
|------|-------------------|-------------|---------------|--------|---------------|
| 2025-09-15 | Routine cleaning of furnace tube | [Name] | — | ✅ OK | 2025-12-15 |
| 2025-10-05 | pH electrode slow response | [Name] | Replaced electrode (KCl refill) | ✅ Resolved | — |
| 2025-10-20 | MFC reading drift | [Name] | Sent for factory calibration | 🔄 Pending | — |
```

---

## 4. Sample Tracking System

### 4.1 Sample ID Convention

```
[Project]-[Material]-[Treatment]-[Condition]-[Replicate]

Components:
  Project:    GW = Garden Waste project
  Material:   BR = Branches, LF = Leaves, MX = Mixed, GR = Grass
  Treatment:  PY = Pyrolysis, CP = Composting, AD = Anaerobic Digestion, AD = Adsorption
  Condition:  Abbreviated (e.g., T500t60 = 500°C, 60 min)
  Replicate:  R1, R2, R3

Examples:
  GW-BR-PY-T500t60-R1    → Garden waste branches, pyrolysis 500°C 60min, replicate 1
  GW-MX-CP-CN25M60-R2    → Mixed garden waste, compost C/N=25 moisture 60%, replicate 2
  GW-BR-BC-T500-ADS-Pb50-R1 → Biochar from 500°C branches, Pb adsorption at 50 mg/L, rep 1
```

### 4.2 Sample Inventory Table

```markdown
## Sample Inventory

| Sample ID | Material | Treatment | Date Prepared | Mass (g) | Storage | Location | Status |
|-----------|----------|-----------|--------------|----------|---------|----------|--------|
| GW-BR-PY-T400t60-R1 | Branches | Pyrolysis 400°C/60min | 2025-10-15 | 4.21 | Desiccator | Cabinet A-2 | Available |
| GW-BR-PY-T400t60-R2 | Branches | Pyrolysis 400°C/60min | 2025-10-15 | 4.18 | Desiccator | Cabinet A-2 | Available |
| GW-BR-PY-T400t60-R3 | Branches | Pyrolysis 400°C/60min | 2025-10-16 | 4.25 | Desiccator | Cabinet A-2 | In use (BET) |
| GW-BR-PY-T500t60-R1 | Branches | Pyrolysis 500°C/60min | 2025-10-18 | 3.82 | Desiccator | Cabinet A-2 | Available |
| GW-BR-RAW-01 | Branches (raw) | Air-dried, <2mm | 2025-10-10 | 500 | Sealed bag | Cabinet B-1 | Available |
| GW-LF-RAW-01 | Leaves (raw) | Air-dried, <2mm | 2025-10-10 | 300 | Sealed bag | Cabinet B-1 | Available |

### Status Legend
- **Available**: In storage, ready for use
- **In use**: Currently being analyzed (note: which analysis)
- **Depleted**: Used up
- **Disposed**: Properly disposed of (record date and method)
- **Sent out**: Sent to external lab (record where and tracking number)
```

### 4.3 Sample Chain of Custody

For shared equipment or external analysis:

```markdown
## Chain of Custody Record

| Sample ID | Released By | Date Out | Received By | Purpose | Date Returned | Condition |
|-----------|-----------|----------|------------|---------|--------------|-----------|
| GW-BR-PY-T500t60-R1 | [Operator] | 2025-10-25 | [Analyst] | SEM-EDS | 2025-10-27 | Good, gold-coated |
| GW-BR-PY-T500t60-R1 | [Operator] | 2025-10-28 | [External lab] | XPS analysis | Pending | — |
```

### 4.4 Waste Disposal Log

```markdown
## Waste Disposal Record

| Date | Waste Type | Description | Quantity | Disposal Method | Handled By | Verified By |
|------|-----------|-------------|----------|----------------|-----------|-------------|
| 2025-10-20 | Heavy metal solution | Pb(NO₃)₂ waste, <100 mg/L | 2 L | Collected in HM waste drum #3 | [Name] | [Name] |
| 2025-10-22 | Acid waste | 0.1M HCl rinse water | 1 L | Neutralized, collected in acid waste | [Name] | [Name] |
| 2025-10-25 | Solid waste | Spent biochar from adsorption | 50 g | Sealed bag → solid HM waste bin | [Name] | [Name] |
```

---

## 5. Data Backup Protocol

### 5.1 Backup Schedule

```markdown
| Data Type | Location | Backup To | Frequency | Responsible |
|-----------|----------|-----------|-----------|-------------|
| Raw instrument data | Lab PC D:\data\ | USB + Cloud | After each session | Operator |
| Lab log entries | This file / lab notebook | Cloud (OneDrive/Nutstore) | Daily | Operator |
| Photos | Phone/Camera | Cloud + Lab PC | Same day | Operator |
| Processed data (Excel/CSV) | Personal PC | Cloud + USB | Daily when active | Operator |
| Code (Python scripts) | Personal PC | GitHub/Gitee | After changes | Operator |
| Manuscript drafts | Personal PC | Cloud + Email to self | After each edit session | Operator |
```

### 5.2 File Naming Convention

```
[YYYYMMDD]_[ExperimentType]_[Condition]_[Description].[ext]

Examples:
  20251020_pyrolysis_T500t60_furnace_log.csv
  20251022_adsorption_kinetics_Pb100_raw_data.xlsx
  20251025_SEM_GW-BR-PY-T500_5kV_500x.tiff
  20251028_FTIR_biochar_T300_T500_T700_overlay.png
```

---

## 6. Quick-Start Prompt

When the user invokes `/lab-log`, ask:

1. **Action**: New entry? Update existing? View progress? Track samples?
2. **Experiment type**: Pyrolysis? Composting? Adsorption? Characterization? Other?
3. **Detail level**: Full entry or quick log?
4. **Anomalies**: Anything unexpected happened?
5. **Next steps**: What's planned after this experiment?

### Common commands:
```
/lab-log new pyrolysis 500C 60min     → Create new full entry
/lab-log quick adsorption Pb kinetics → Create quick entry
/lab-log progress                     → Show progress tracker
/lab-log samples                      → Show sample inventory
/lab-log calibration pH               → Log pH meter calibration
/lab-log anomaly furnace overshoot    → Record anomaly
```

---

## 7. Weekly Summary Template

```markdown
## Weekly Lab Summary: Week [#], YYYY-MM-DD to YYYY-MM-DD

### Completed This Week
- [Experiment 1]: [brief result]
- [Experiment 2]: [brief result]
- [Analysis submitted]: [what, where]

### In Progress
- [Experiment]: [current status, expected completion]

### Issues & Blockers
- [Issue 1]: [description, action needed]

### Supplies Needed
- [ ] [Item 1] — [quantity] — [urgency]
- [ ] [Item 2] — [quantity] — [urgency]

### Instrument Bookings
- [Date]: [Instrument] for [purpose]

### Plan for Next Week
1. [Priority 1]
2. [Priority 2]
3. [Priority 3]

### Supervisor Notes
[Space for supervisor comments during weekly meeting]
```
