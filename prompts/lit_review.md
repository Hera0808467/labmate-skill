# 📚 Literature Review Module — `/lit-review`

> Systematic, structured literature review for garden waste treatment and disposal research.

---

## 1. Search Strategy Framework

### 1.1 Database Selection

| Database | Scope | Best For |
|----------|-------|----------|
| Web of Science (WoS) | SCI/SCIE journals | High-impact English papers, citation analysis |
| Scopus | Broader coverage than WoS | Conference papers, broader journal coverage |
| Google Scholar | Widest coverage | Grey literature, theses, preprints |
| CNKI (中国知网) | Chinese journals & theses | 中文核心期刊, Master/PhD theses |
| 万方数据 | Chinese journals | Complementary to CNKI |
| PubMed | Biomedical focus | Toxicity, health risk assessment |
| Engineering Village | Engineering focus | Process engineering, reactor design |

### 1.2 Keyword Construction

#### Core Keywords by Topic

**Garden waste feedstock (园林垃圾原料)**
```
("garden waste" OR "green waste" OR "yard waste" OR "landscape waste"
 OR "garden residue*" OR "pruning waste" OR "leaf litter"
 OR "urban green waste" OR "municipal green waste")
```

**Composting (堆肥)**
```
(compost* OR "co-composting" OR "aerobic composting"
 OR "vermicompost*" OR "windrow composting" OR "in-vessel composting"
 OR "maturity index" OR "germination index" OR "humification")
```

**Pyrolysis & Biochar (热解与生物炭)**
```
(pyrolys* OR biochar OR "bio-char" OR "charcoal"
 OR "slow pyrolysis" OR "fast pyrolysis" OR "flash pyrolysis"
 OR "carbonization" OR "torrefaction" OR "hydrothermal carbonization")
```

**Anaerobic digestion (厌氧消化)**
```
("anaerobic digestion" OR "biogas" OR "methane production"
 OR "co-digestion" OR "biochemical methane potential" OR "BMP"
 OR "mesophilic" OR "thermophilic")
```

**Adsorption / Environmental remediation (吸附/环境修复)**
```
(adsorpt* OR "heavy metal removal" OR "dye removal"
 OR "pollutant removal" OR "wastewater treatment"
 OR "soil amendment" OR "soil remediation" OR "immobilization")
```

**CNKI 中文检索式**
```
主题 = (园林垃圾 OR 园林废弃物 OR 绿化垃圾 OR 城市绿化废弃物)
AND 主题 = (堆肥 OR 热解 OR 生物炭 OR 厌氧消化 OR 吸附 OR 资源化)
```

### 1.3 Boolean Search String Template

```
TOPIC: (<feedstock terms>) AND (<treatment method>) AND (<target outcome>)

Example:
("garden waste" OR "green waste" OR "yard waste")
AND (pyrolysis OR biochar)
AND ("heavy metal" OR adsorpt* OR "soil amendment")

Timeframe: 2015–2026
Document type: Article, Review
Language: English OR Chinese
```

### 1.4 Inclusion / Exclusion Criteria

| Criterion | Include | Exclude |
|-----------|---------|---------|
| Feedstock | Garden/green/yard waste, urban biomass | Food waste only, sewage sludge only |
| Treatment | Composting, pyrolysis, AD, gasification, HTC | Incineration without resource recovery |
| Publication type | Peer-reviewed articles, reviews | Editorials, book reviews, conference abstracts |
| Language | English, Chinese | Other languages |
| Timeframe | 2015–present (extend to 2010 for seminal works) | Before 2010 unless foundational |
| Quality | Impact factor > 1.0 or 中文核心期刊 | Predatory journals |

---

## 2. Structured Output Format

### 2.1 Literature Summary Table

For each paper reviewed, produce a row in the following format:

```markdown
| # | Title | Authors | Year | Journal (IF) | Feedstock | Method | Key Conditions | Key Findings | Limitations | Relevance |
|---|-------|---------|------|-------------|-----------|--------|----------------|--------------|-------------|-----------|
| 1 | Biochar from garden waste for Cd removal | Zhang et al. | 2023 | Bioresource Technology (11.4) | Pruning branches | Slow pyrolysis 500°C, 2h | Dosage 1–10 g/L, pH 2–8 | Max Cd removal 95.3% at pH 6, qₘ = 45.2 mg/g (Langmuir) | Single-metal system only | ★★★★★ |
```

**Relevance scoring:**
- ★★★★★ — Directly addresses your research question
- ★★★★☆ — Same feedstock or method, different target
- ★★★☆☆ — Similar approach, different feedstock
- ★★☆☆☆ — Background/contextual only
- ★☆☆☆☆ — Tangentially related

### 2.2 Thematic Grouping

Organize reviewed papers into thematic clusters:

```markdown
## Theme 1: Composting Parameters Optimization
- Paper 1, Paper 3, Paper 7...
- **Consensus**: Optimal C/N = 25–30, moisture 55–65%
- **Contradiction**: Paper 3 reports optimal turning frequency 3d vs Paper 7 reports 7d
- **Gap**: No study on co-composting garden waste with biochar feedback

## Theme 2: Pyrolysis Temperature Effects on Biochar Properties
- Paper 2, Paper 5, Paper 8...
- **Consensus**: Higher temperature → higher surface area, lower yield
- **Gap**: Limited data on garden waste mixtures (branches + leaves)
```

---

## 3. BibTeX Generation

### 3.1 BibTeX Entry Template

```bibtex
@article{AuthorYear_keyword,
  author    = {Last1, First1 and Last2, First2 and Last3, First3},
  title     = {Full title of the article},
  journal   = {Journal Name},
  year      = {2023},
  volume    = {380},
  pages     = {131--142},
  doi       = {10.1016/j.biortech.2023.XXXXX},
  issn      = {0960-8524},
  keywords  = {garden waste; biochar; pyrolysis; adsorption},
  abstract  = {Brief abstract text if available}
}
```

### 3.2 Citation Key Convention

Format: `FirstAuthorLastName` + `Year` + `_` + `keyword`

Examples:
- `Zhang2023_biochar_adsorption`
- `Wang2022_composting_maturity`
- `Li2024_pyrolysis_RSM`

### 3.3 Batch BibTeX Output

When reviewing multiple papers, produce a consolidated `.bib` file:

```bibtex
% ================================================
% Literature Review: Garden Waste Pyrolysis/Biochar
% Generated by Labmate on YYYY-MM-DD
% ================================================

@article{Zhang2023_biochar_Cd,
  author  = {Zhang, Wei and Liu, Yang and Chen, Ming},
  title   = {Garden waste-derived biochar for cadmium removal from aqueous solution},
  journal = {Bioresource Technology},
  year    = {2023},
  volume  = {380},
  pages   = {129082},
  doi     = {10.1016/j.biortech.2023.129082}
}

@article{Wang2022_composting,
  ...
}
```

---

## 4. Research Gap Identification Framework

### 4.1 Gap Matrix

Map existing studies onto a **Variable × Method** matrix to find blank cells:

```markdown
| Variable ↓ \ Method → | Composting | Pyrolysis | AD | HTC | Gasification |
|------------------------|-----------|-----------|-----|-----|-------------|
| Temperature optimization | ██████ | ██████ | ████ | ██ | █ |
| Feedstock mixture ratio | ████ | ██ | █ | ░░ | ░░ |
| Pollutant removal (heavy metals) | ██ | ██████ | █ | ██ | ░░ |
| GHG emission quantification | ████ | ██ | ████ | ░░ | ░░ |
| Economic viability (TEA) | █ | █ | █ | ░░ | ░░ |
| Life cycle assessment | ██ | █ | █ | ░░ | ░░ |
| Microbial community analysis | ████ | ░░ | ████ | █ | ░░ |

Legend: ██████ Well-studied | ████ Moderate | ██ Few studies | ░░ Gap | █ Very few
```

### 4.2 Gap Classification

1. **Knowledge gaps** (知识空白): Phenomena not yet investigated
   - Example: "No study has examined the synergistic effect of garden waste biochar particle size and pyrolysis atmosphere on PAH formation."

2. **Methodological gaps** (方法空白): Known phenomena studied with limited methods
   - Example: "Most composting studies rely on physicochemical indicators; metagenomic analysis of garden waste composting microbial succession is rare."

3. **Contextual gaps** (地域/情景空白): Results not validated in specific contexts
   - Example: "Pyrolysis parameters optimized for European garden waste may not apply to subtropical species common in southern China."

4. **Application gaps** (应用空白): Lab-scale findings not validated at pilot/full scale
   - Example: "While batch adsorption of Pb²⁺ by garden waste biochar is well-documented, continuous column studies are lacking."

### 4.3 From Gap to Hypothesis

Template:
```
GAP: [Describe what is unknown or under-explored]
HYPOTHESIS: [Propose a testable prediction]
APPROACH: [Outline the experimental method]
SIGNIFICANCE: [Explain why this matters]
```

Example:
```
GAP: The effect of garden waste species composition (broadleaf vs. conifer)
     on biochar surface functional groups has not been systematically compared.
HYPOTHESIS: Conifer-derived biochar will exhibit higher aromaticity and lower
            O-containing functional groups than broadleaf-derived biochar at
            equivalent pyrolysis temperatures, leading to different heavy metal
            adsorption mechanisms (π-electron interaction vs. complexation).
APPROACH: Prepare biochar from 5 broadleaf and 5 conifer species at 300, 500,
          and 700°C. Characterize by FTIR, XPS, Raman, and BET. Conduct Pb²⁺
          and Cd²⁺ adsorption experiments.
SIGNIFICANCE: Enables species-specific feedstock selection for targeted
              environmental remediation applications.
```

---

## 5. PRISMA Flow Diagram Description

When conducting a systematic review, describe the screening process:

```
Records identified through database searching: n = ___
  - Web of Science: ___
  - Scopus: ___
  - CNKI: ___

Duplicates removed: n = ___

Records screened (title/abstract): n = ___
  - Excluded: n = ___ (reasons: off-topic, non-English/Chinese, review only)

Full-text articles assessed: n = ___
  - Excluded: n = ___ (reasons: no original data, different feedstock, ...)

Studies included in qualitative synthesis: n = ___
Studies included in quantitative meta-analysis (if applicable): n = ___
```

---

## 6. Review Writing Checklist

- [ ] Search strategy is documented and reproducible
- [ ] At least 2 databases searched
- [ ] Inclusion/exclusion criteria clearly stated
- [ ] All key studies in the field identified (check reference lists of recent reviews)
- [ ] Thematic grouping is logical
- [ ] Contradictions between studies are discussed
- [ ] Research gaps are explicitly identified
- [ ] BibTeX file is complete and consistent
- [ ] No fabricated references
- [ ] Review is balanced — not just supporting one viewpoint

---

## 7. Quick-Start Prompt

When the user invokes `/lit-review`, ask these clarifying questions:

1. **Topic**: What specific research question or topic?
2. **Scope**: How broad? (narrow = specific treatment × feedstock; broad = all garden waste valorization)
3. **Timeframe**: Last 5 years? Last 10 years?
4. **Language**: English only? Chinese only? Both?
5. **Purpose**: For introduction section? For standalone review paper? For proposal?
6. **Target number**: How many papers to review? (typically 20–50 for an introduction, 80–200 for a review paper)
