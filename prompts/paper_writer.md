# ✍️ Paper Writing Module — `/write-paper`

> Academic paper composition following IMRaD structure, with bilingual support (CN/EN), anti-AI-detection polish, and SCI journal formatting.

---

## 1. IMRaD Structure — Section-by-Section Guide

### 1.1 Title

**Principles:**
- Concise (10–15 words for English; 15–25 characters for Chinese)
- Include key variables and the system: "[Method/Treatment] of [Material] for [Application/Outcome]"
- Avoid abbreviations (except universally known: RSM, FTIR, XRD)
- No questions, no humor, no clickbait

**Templates:**
```
English:
  "[Treatment] of [feedstock] [by/via/using method]: [key finding or optimization focus]"
  Example: "Optimization of pyrolysis conditions for garden waste biochar
            production using response surface methodology"

Chinese:
  "[方法]处理[原料][目的/应用]的研究"
  Example: "响应面法优化园林垃圾热解制备生物炭工艺条件的研究"
```

**Checklist:**
- [ ] Contains the main topic and method
- [ ] No vague words ("study on", "investigation of" — acceptable but not ideal)
- [ ] Matches the scope of the paper (not too broad, not too narrow)

---

### 1.2 Abstract

**The 4-Sentence Formula (expandable to 6–8 sentences for journals requiring longer abstracts):**

| Sentence | Purpose | Starter Phrases |
|----------|---------|-----------------|
| S1: Context | Why this topic matters | "The increasing generation of garden waste poses..." / "Biochar derived from lignocellulosic biomass has shown..." |
| S2: Gap + Objective | What's missing & what you did | "However, the effects of ... on ... remain unclear. This study investigated..." / "本研究采用...方法, 考察了...对...的影响" |
| S3: Key Results | Most important quantitative findings | "Results showed that... The maximum [response] of [value] was achieved at [conditions]." |
| S4: Conclusion + Significance | So what? | "These findings suggest that garden waste biochar is a promising [application], providing a sustainable approach to..." |

**Word count:** 150–250 words (English) / 200–400 characters (Chinese) — check target journal

**Rules:**
- Include specific numbers (temperature, yield, removal rate, R²)
- No references in the abstract
- No abbreviations without definition (define once, then use)
- Structured abstracts (Background/Methods/Results/Conclusions) if journal requires

**Example:**
```
Garden waste is generated in large quantities in urban areas, yet its valorization
through pyrolysis remains underexplored compared to agricultural residues. This study
optimized slow pyrolysis conditions for mixed garden waste (branches and leaves) to
maximize biochar yield using a Box-Behnken design with three factors: temperature
(400–700 °C), residence time (30–120 min), and heating rate (5–20 °C/min). The
quadratic model was significant (p < 0.0001, R² = 0.9847), with temperature
identified as the dominant factor. The maximum biochar yield of 38.2 wt% was
predicted at 427 °C, 98 min, and 7.3 °C/min, confirmed experimentally at
37.8 ± 0.6 wt%. The resulting biochar exhibited a BET surface area of 156.3 m²/g,
pH 9.2, and demonstrated effective Pb²⁺ adsorption (qₘ = 52.4 mg/g, Langmuir model).
These results highlight the potential of garden waste pyrolysis as a dual-purpose
strategy for waste management and environmental remediation.
```

---

### 1.3 Introduction

**Structure (4–5 paragraphs):**

| Paragraph | Content | Key Phrases |
|-----------|---------|-------------|
| P1: Broad context | The problem (garden waste generation, environmental impact) | "With rapid urbanization...", "Municipal garden waste accounts for..." |
| P2: Current solutions | Existing treatment technologies and their limitations | "Composting is widely used but...", "Incineration reduces volume but..." |
| P3: Your approach | Why your method is promising | "Pyrolysis offers advantages including...", "Biochar has attracted attention due to..." |
| P4: Knowledge gap | What is specifically unknown | "However, few studies have investigated...", "The relationship between ... and ... remains poorly understood" |
| P5: Objective & novelty | What this paper does and why it's new | "The objectives of this study were to: (1)..., (2)..., (3)... This is the first study to..." |

**Writing tips for Introduction:**
- Funnel structure: broad → narrow → your specific question
- Every claim needs a citation (except universally accepted facts)
- Last paragraph should clearly state novelty — what makes this different?
- Avoid reviewing ALL literature here — save details for Discussion

---

### 1.4 Materials and Methods

**Sub-sections:**

1. **Materials / Feedstock characterization**
   - Source, collection date, species (if identifiable), preprocessing
   - Proximate analysis (moisture, volatile matter, fixed carbon, ash)
   - Ultimate analysis (C, H, N, S, O by difference)
   - Other: cellulose/hemicellulose/lignin content, particle size distribution

2. **Experimental procedure**
   - Reference SOPs or describe in full detail
   - Equipment model numbers and manufacturers
   - Reagent grades and suppliers
   - Temperature programs, flow rates, dosages — all quantified

3. **Characterization methods**
   - List ALL analytical methods with instrument details
   - Example: "Surface morphology was examined using scanning electron microscopy (SEM, Zeiss Sigma 300, Germany) at an accelerating voltage of 5 kV."

4. **Experimental design**
   - For RSM: factor table, design type, software used
   - For single-factor: variable, levels, replicates

5. **Data analysis**
   - Statistical software and version (SPSS 26.0, Origin 2022, Python 3.11)
   - Specific tests applied
   - Significance level (α = 0.05)
   - Model equations for kinetics/isotherms

**Key rule: A competent researcher should be able to reproduce your experiment from this section alone.**

---

### 1.5 Results and Discussion

**Structure per sub-topic:**

```
1. Present the data (figure/table reference)
   "As shown in Fig. 3, biochar yield decreased from 42.1% to 28.3%
    as pyrolysis temperature increased from 400 to 700 °C."

2. Statistical significance
   "The effect of temperature was significant (p < 0.001), while heating
    rate showed no significant effect (p = 0.312)."

3. Explain the mechanism
   "This decrease is attributed to the progressive decomposition of
    cellulose (250–400 °C) and lignin (280–500 °C), resulting in greater
    volatile matter release at higher temperatures (Yang et al., 2007)."

4. Compare with literature
   "Similar trends were reported by Zhang et al. (2023) for pine wood
    biochar (45.2% to 26.8%, 400–700 °C), though the higher yield in
    the present study may reflect the greater lignin content of garden
    waste branches (28.3% vs. 24.1%)."

5. Implications
   "The trade-off between yield and surface area suggests that 500 °C
    represents an optimal compromise for applications requiring moderate
    adsorption capacity with maximized material recovery."
```

**Do NOT:**
- Repeat raw data that is already in a table/figure
- Only describe trends without explanation
- Make claims without evidence or citations
- Confuse Results (what you found) with Discussion (what it means)

---

### 1.6 Conclusion

**Format: 3–5 key findings, then implications and future work**

```
Template:
This study investigated [method] for [material] to [objective]. The main conclusions are:

(1) [Key finding 1 with specific numbers]
(2) [Key finding 2 with specific numbers]
(3) [Key finding 3 with specific numbers]

These results demonstrate that [broader significance]. Future studies should
focus on [1–2 specific recommendations].
```

**Rules:**
- No new data or discussion
- No references (some journals allow, most prefer none)
- Each conclusion should be directly supported by Results section
- Keep concise: 150–300 words

---

## 2. Academic Writing Principles

### 2.1 Hedging Language (学术委婉语)

Scientific writing requires appropriate uncertainty expression:

| Too strong | Hedged (appropriate) |
|-----------|---------------------|
| "This proves that..." | "These results suggest that..." |
| "Biochar removes all heavy metals" | "Biochar showed considerable potential for heavy metal removal" |
| "Temperature is the most important factor" | "Temperature appeared to be the dominant factor" |
| "We found the optimal conditions" | "The predicted optimal conditions were..." |

**Hedging vocabulary:**
- Verbs: suggest, indicate, imply, appear, tend to, seem to
- Adverbs: possibly, probably, likely, generally, relatively, approximately
- Modal verbs: may, might, could, would
- Phrases: "to some extent", "under these conditions", "based on the current data"

### 2.2 Passive vs. Active Voice

**Modern trend: active voice is increasingly accepted, especially in Methods**

| Section | Recommendation | Example |
|---------|---------------|---------|
| Introduction | Mixed (active for your claims, passive for general) | "We hypothesized that..." / "Biochar has been widely studied..." |
| Methods | Active preferred by many journals | "We prepared biochar by slow pyrolysis at 500 °C" |
| Results | Active for your findings, passive for processes | "We observed a 35% increase..." / "A significant difference was found..." |
| Discussion | Active for interpretation | "We attribute this to..." / "This finding aligns with..." |

**Chinese academic writing (中文学术写作):**
- More passive constructions: "本实验采用...", "结果表明...", "可以认为..."
- "我们" is less common than "本研究" or "本文"
- Formal register throughout

### 2.3 Transition Words and Phrases

| Function | English | 中文 |
|----------|---------|------|
| Addition | Furthermore, Moreover, In addition, Additionally | 此外, 另外, 同时, 而且 |
| Contrast | However, Nevertheless, In contrast, Conversely, On the other hand | 然而, 但是, 相反, 与此不同的是 |
| Cause/Effect | Therefore, Consequently, As a result, Thus, Hence | 因此, 从而, 由此可见, 所以 |
| Comparison | Similarly, Likewise, In the same vein, Comparable to | 类似地, 同样, 与...相似 |
| Example | For instance, For example, Specifically, In particular | 例如, 具体而言, 特别是 |
| Sequence | First, Subsequently, Then, Finally, Thereafter | 首先, 随后, 然后, 最后, 此后 |
| Concession | Although, Despite, Notwithstanding, While, Even though | 尽管, 虽然, 即使 |
| Summary | In summary, Overall, In conclusion, Taken together | 综上所述, 总之, 总的来说 |

---

## 3. Chinese vs. English Writing Style Differences

| Aspect | English (SCI) | Chinese (中文核心) |
|--------|--------------|-------------------|
| Person | "We" increasingly common | "本研究" / "本文" preferred |
| Voice | Active encouraged | Passive more traditional |
| Sentence length | Short-medium (15–25 words) | Can be longer, more complex |
| Paragraph structure | Topic sentence first | May build up to key point |
| Hedging | Moderate, precise | Often more direct |
| Numbers | Spell out <10 in text, digits in data | Digits generally acceptable |
| Citations | (Author, Year) or [Number] | [序号] (numbered) most common |
| Abstract | Single paragraph usually | May be structured (目的-方法-结果-结论) |
| Keywords | 3–6 lowercase | 3–8, can include broader terms |
| Acknowledgments | Brief, at end | 致谢, often more detailed |

---

## 4. Anti-AI-Detection Writing Tips

### 4.1 Sentence-Level Strategies

1. **Vary sentence length dramatically**
   - Mix short punchy sentences (8 words) with complex ones (30+ words)
   - AI tends toward uniform 15–20 word sentences

2. **Use domain jargon naturally**
   - Instead of: "The material was heated to a high temperature"
   - Write: "The feedstock was pyrolyzed at 500 °C under N₂ atmosphere in a fixed-bed reactor"

3. **Replace generic AI phrases**
   | AI-typical phrase | Human replacement |
   |------------------|-------------------|
   | "It is worth noting that" | Just state the fact directly |
   | "In recent years" | "Since the landmark study by [Author, Year]" or cite a specific date |
   | "plays a crucial role" | "directly controls [specific outcome]" |
   | "has attracted increasing attention" | Cite specific growth: "publications tripled from 120 (2018) to 380 (2023)" |
   | "In conclusion" at start of every conclusion | Vary: "Taken together,", "This work demonstrates," |
   | "This study aims to" | "We tested whether..." / "The objectives were to..." |

4. **Reference specifics, not generalities**
   - Instead of: "Many studies have shown that biochar is effective"
   - Write: "Removal efficiencies of 78–95% for Pb²⁺ have been reported using wood-based biochars pyrolyzed at 300–700 °C (Li et al., 2020; Chen et al., 2022)"

5. **Show your thinking process**
   - "Initially, we expected [X], but the data revealed [Y], which we attribute to [mechanism]"
   - This narrative style is distinctly human

### 4.2 Paragraph-Level Strategies

1. **Logical argument chains over lists**
   - AI output often reads like bullet points converted to prose
   - Build genuine cause-effect-implication chains

2. **Include minor imperfections**
   - A slightly informal aside in Discussion: "Interestingly, this contradicts our initial hypothesis"
   - Acknowledge limitations genuinely, not as a formulaic list

3. **Cross-reference your own data**
   - "The high surface area (156 m²/g, Table 2) is consistent with the microporous structure observed in SEM images (Fig. 2c)"
   - AI tends to discuss results in isolation

### 4.3 Document-Level Strategies

1. **Consistent personal style throughout**
   - If you use "we" in Methods, use it everywhere
   - Maintain the same level of formality

2. **Specific, unique details only you would know**
   - "The garden waste was collected from [specific park name] in [city] during autumn pruning (October 2025)"
   - "The furnace temperature overshoot of 12 °C at the 500 °C setpoint was corrected by reducing the PID gain"

3. **Imperfect data discussion**
   - Real experiments have outliers, unexpected results, and partial explanations
   - "The anomalous increase at pH 10 may be due to precipitation rather than adsorption, as suggested by the visual turbidity of the solution"

---

## 5. SCI Journal Formatting Quick Reference

### 5.1 High-Impact Journals in Garden Waste / Biochar / Waste Management

| Journal | IF (2024) | Scope | Format |
|---------|-----------|-------|--------|
| Bioresource Technology | ~11.4 | Biomass, bioenergy, bioprocessing | Elsevier, 6000 words |
| Waste Management | ~7.1 | Waste treatment, recycling, disposal | Elsevier, no strict limit |
| Journal of Cleaner Production | ~11.1 | Sustainability, clean technology | Elsevier, no strict limit |
| Chemosphere | ~8.8 | Environmental chemistry, toxicology | Elsevier, 6000 words |
| Science of the Total Environment | ~9.8 | Environment broadly | Elsevier, no strict limit |
| Chemical Engineering Journal | ~15.1 | Chemical/environmental engineering | Elsevier, no strict limit |
| Journal of Hazardous Materials | ~13.6 | Hazardous materials, remediation | Elsevier, no strict limit |
| Environmental Pollution | ~8.9 | Pollution science | Elsevier |
| Biochar (Springer) | ~8.0 | Biochar-specific | Springer, structured |

### 5.2 Elsevier Article Template (Common Structure)

```
Title
Authors (with affiliations, corresponding author *)
Abstract (max 250 words, unstructured)
Keywords (max 6, separated by semicolons)

1. Introduction
2. Materials and methods
   2.1. Materials
   2.2. [Preparation / Treatment method]
   2.3. Characterization
   2.4. [Adsorption / Composting] experiments
   2.5. Statistical analysis
3. Results and discussion
   3.1. [Characterization results]
   3.2. [Effect of factor 1]
   3.3. [Effect of factor 2]
   3.4. [Mechanism / Modeling]
   3.5. [Comparison with literature]
4. Conclusions
Acknowledgments
CRediT author statement
Declaration of competing interest
References
Appendix / Supplementary material
```

### 5.3 Reference Format Examples

**Elsevier numbered style:**
```
[1] W. Zhang, Y. Liu, M. Chen, Garden waste-derived biochar for cadmium removal
    from aqueous solution, Bioresour. Technol. 380 (2023) 129082.
    https://doi.org/10.1016/j.biortech.2023.129082.
```

**APA 7th:**
```
Zhang, W., Liu, Y., & Chen, M. (2023). Garden waste-derived biochar for cadmium
    removal from aqueous solution. Bioresource Technology, 380, 129082.
    https://doi.org/10.1016/j.biortech.2023.129082
```

**GB/T 7714-2015 (Chinese standard):**
```
[1] 张伟, 刘洋, 陈明. 园林垃圾生物炭对水溶液中镉的去除[J]. Bioresource Technology,
    2023, 380: 129082.
```

---

## 6. LaTeX Snippets

### 6.1 Elsevier Article Preamble

```latex
\documentclass[preprint,12pt,authoryear]{elsarticle}
\usepackage{amsmath,amssymb}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{multirow}
\usepackage{siunitx}
\usepackage[version=4]{mhchem}  % chemical formulas: \ce{CO2}, \ce{Pb^{2+}}
\usepackage{lineno}
\linenumbers

\journal{Bioresource Technology}

\begin{document}
\begin{frontmatter}

\title{Optimization of pyrolysis conditions for garden waste biochar
       production using response surface methodology}

\author[aff1]{First Author}
\author[aff1]{Second Author}
\author[aff1,aff2]{Corresponding Author\corref{cor1}}
\cortext[cor1]{Corresponding author.}
\ead{email@university.edu.cn}

\affiliation[aff1]{organization={School of Environmental Science},
                    city={City}, country={China}}
\affiliation[aff2]{organization={Key Laboratory of ...},
                    city={City}, country={China}}

\begin{abstract}
% 150–250 words
\end{abstract}

\begin{keyword}
Garden waste \sep Biochar \sep Pyrolysis \sep Response surface methodology
\sep Heavy metal adsorption
\end{keyword}

\end{frontmatter}
```

### 6.2 Useful LaTeX Commands for Environmental Science

```latex
% Chemical formulas
\ce{CO2}            % CO₂
\ce{CH4}            % CH₄
\ce{Pb^{2+}}        % Pb²⁺
\ce{NO3-}           % NO₃⁻

% Units
\SI{500}{\celsius}           % 500 °C
\SI{10}{\gram\per\litre}     % 10 g/L
\SI{156.3}{\metre\squared\per\gram}  % 156.3 m²/g
\SI{300}{DPI}                % 300 DPI

% Common symbols
$\Delta G^\circ$    % ΔG°
$\Delta H^\circ$    % ΔH°
$\Delta S^\circ$    % ΔS°
$R^2$               % R²
$q_e$               % qₑ
$q_m$               % qₘ
$K_L$               % K_L
```

---

## 7. Writing Workflow

### Step-by-step process when user invokes `/write-paper`:

1. **Ask**: Which section? Which journal? Language?
2. **Outline**: Generate a detailed outline with sub-headings
3. **Draft**: Write the section following all guidelines above
4. **Self-check**: Verify against journal requirements and academic standards
5. **Anti-AI polish**: Apply Section 4 strategies
6. **Format**: Apply journal-specific formatting
7. **References**: Generate BibTeX entries for all citations

### Quality Checklist Before Submission

- [ ] All figures/tables are referenced in text in order (Fig. 1 before Fig. 2)
- [ ] All abbreviations defined at first use
- [ ] Consistent tense: Methods (past), Results (past), Discussion (present/past mixed)
- [ ] Author guidelines consulted (word limit, figure limit, reference style)
- [ ] Supplementary materials prepared if needed
- [ ] Cover letter drafted
- [ ] Suggested reviewers list prepared (3–5 names with emails)
- [ ] All co-authors reviewed and approved the manuscript
- [ ] Plagiarism check completed (<15% similarity, <3% from single source)
- [ ] No fabricated or unverified references

---

## 8. Quick-Start Prompt

When the user invokes `/write-paper`, ask:

1. **Section**: Which section (Title, Abstract, Introduction, Methods, Results, Discussion, Conclusion, or Full paper)?
2. **Target journal**: Which journal? (formatting varies significantly)
3. **Language**: English or Chinese?
4. **Data available**: What results/data do you have to write about?
5. **Draft or polish**: Writing from scratch or improving existing text?
6. **Key message**: What is the ONE main takeaway of this paper?
