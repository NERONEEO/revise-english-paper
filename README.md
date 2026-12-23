# Revise English Paper

A Codex skill for drafting and revising English academic papers. It checks claims against evidence, preserves the author's voice, and separates drafting from final copyediting. Instructions and examples are in Chinese.

**[MIT + NO CLAUDE (MITNC-1.0)](LICENSE)** · Source-available · V3.0

## 用途

这套技能适合用中文讨论研究、用英文写论文的作者。可以单独写摘要、梳理文献、校对英文，也可以走完整回译流程。

- **写初稿**　明确研究问题和比较基准，区分结果与解释。保留有意义的长句和作者的人称选择。
- **译成中文**　允许大模型英译中，保留术语、引文、数字与限定条件。
- **独立回译**　先说明本机检查结果。中译英仅使用能核实的本机非神经工具，或由作者手动回译、查词典后自行组句。没有合格工具时停下等待作者。离线运行本身不能证明工具符合要求。
- **局部定稿**　按英文初稿核对语义，按回译稿保留句式。整项漏译交回补译，避免在校对时引入新主张。

## 安装与调用

将仓库克隆到 Codex 的个人技能目录。若已安装同名技能，先检查本地改动。

```sh
git clone https://github.com/NERONEEO/revise-english-paper.git "${CODEX_HOME:-$HOME/.codex}/skills/revise-english-paper"
```

在新会话中调用，例如

> 使用 $revise-english-paper，根据我的实验表格写一段 Results。明确对照组和指标，保留不显著的结果，只写英文初稿。

> 使用 $revise-english-paper，按完整流程修改这篇论文。中译英前先和我沟通。

> 使用 $revise-english-paper，对照英文初稿校对我的人工回译稿。保留句子顺序，只改影响准确性和可读性的地方。

## 示例

英文初稿写的是 “To reduce the influence of outliers, I used the median.” 作者回译为 “I used the median to reduce the impact of outliers.” 两种表达都准确。定稿保留后者的语序。

## 检查范围与限制

[本机检查脚本](scripts/inspect_local.py) 使用 Python 3 标准库，只读检查常见应用、命令和语言资源路径，主要针对 macOS。它不接收论文、不联网、不执行翻译，也不能认证翻译引擎。可在仓库目录运行 `python3 scripts/inspect_local.py` 查看结果。没有 Python 时可手动核查。

请核实文献、数据与论断，遵循所在机构和投稿期刊的 AI 披露要求。此技能不保证检测分数。

## 设计参考

初稿和编辑规则参考了 [Blue Pencil](https://github.com/ipeirotis-org/blue-pencil)、[ML Paper Writing](https://github.com/Orchestra-Research/AI-Research-SKILLs/tree/main/20-ml-paper-writing/ml-paper-writing)、[Scientific Writing](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/scientific-writing)、[Econ Write](https://github.com/juliaError/econ-TopJournal-writing-Skill/tree/main/skills/econ-write)、[Literature Review](https://github.com/SkillMedev/skills/tree/main/skills/literature-review)、[Doc Co-Authoring](https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring) 和 [Humanizer](https://github.com/blader/humanizer) 的写作方法。无需安装这些项目。各项目保留其自身许可。

## License

Copyright (c) 2026 NERONEEO. SPDX-License-Identifier: `LicenseRef-MITNC-1.0`.

This project uses the [MIT + NO CLAUDE License](LICENSE). Section 2 excludes Anthropic and other defined parties. This is a [source-available license](https://github.com/the-shop/mitnc), not OSI-approved open source.
