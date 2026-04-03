# 🔬 Labmate Skill — 实验室搭子

> 从文献调研到论文发表，全流程科研 AI 助手

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://claude.ai/code)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-green)](https://agentskills.io)

## Live Preview

👉 [**查看展示页面**](https://hera0808467.github.io/labmate-skill/)

## 研究方向

**园林垃圾的处理处置** — 堆肥、热解、生物炭、厌氧消化、重金属吸附等

## 五大模块

| 命令 | 模块 | 功能 |
|------|------|------|
| `/lit-review` | 📚 文献调研 | 搜索论文、生成文献综述表、BibTeX 引用、识别 research gap |
| `/exp-design` | 🧪 实验设计 | 单因素/正交/响应面设计、变量控制表、SOP 生成 |
| `/analyze` | 📊 数据分析 | ANOVA、动力学拟合、等温线、热力学、学术图表 |
| `/write-paper` | ✍️ 论文写作 | IMRaD 结构、中英文、LaTeX/Word、SCI 期刊模板 |
| `/lab-log` | 📝 实验记录 | 结构化日志、进度追踪、异常记录 |

## 安装

### Claude Code

```bash
git clone https://github.com/Hera0808467/labmate-skill.git ~/.claude/skills/labmate
```

### OpenClaw

```bash
git clone https://github.com/Hera0808467/labmate-skill.git ~/.openclaw/workspace/skills/labmate
```

### Python 依赖（可选，数据分析和文献搜索需要）

```bash
pip3 install -r requirements.txt
```

## 工具脚本

| 脚本 | 用途 | 用法示例 |
|------|------|----------|
| `scholar_search.py` | 学术论文搜索 | `python tools/scholar_search.py --query "garden waste biochar" --limit 20` |
| `stats_analysis.py` | 统计分析 | `python tools/stats_analysis.py --file data.csv --test anova --groups treatment` |
| `plot_generator.py` | 学术图表生成 | `python tools/plot_generator.py --file data.csv --type bar --x group --y value` |
| `bibtex_manager.py` | 参考文献管理 | `python tools/bibtex_manager.py --add-doi "10.1016/j.biortech.2024.xxx"` |
| `rsm_designer.py` | 响应面设计 | `python tools/rsm_designer.py --design bbd --factors "temp:300-700,time:30-120"` |
| `kinetics_fitter.py` | 动力学拟合 | `python tools/kinetics_fitter.py --file data.csv --model pso` |

## LaTeX 模板

- `templates/elsevier.tex` — Elsevier 期刊（Bioresource Technology 等）
- `templates/springer.tex` — Springer Nature 期刊
- `templates/chinese_thesis.tex` — 中文学位论文

## 项目结构

```
labmate-skill/
├── SKILL.md                      # Skill 主入口
├── prompts/                      # Prompt 模板
│   ├── lit_review.md
│   ├── exp_design.md
│   ├── data_analysis.md
│   ├── paper_writer.md
│   └── lab_log.md
├── tools/                        # Python 工具
│   ├── scholar_search.py
│   ├── stats_analysis.py
│   ├── plot_generator.py
│   ├── bibtex_manager.py
│   ├── rsm_designer.py
│   └── kinetics_fitter.py
├── templates/                    # LaTeX 模板
│   ├── elsevier.tex
│   ├── springer.tex
│   └── chinese_thesis.tex
├── references/                   # 领域参考
│   ├── garden_waste_keywords.md
│   └── common_methods.md
└── lab-logs/                     # 实验日志（gitignored）
```

---

MIT License
