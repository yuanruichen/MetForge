# MetForge

<p align="center">
  <img src="docs/assets/metforge_title_clean_vector.svg" alt="MetForge — Atmospheric Science Skills" width="860">
</p>

<p align="center">
  English · <a href="README_ZH.md">简体中文</a>
</p>

MetForge is a collection of AI-agent skills for atmospheric science research, designed to support the development and evaluation of scientific explanations. Empirical studies show that AI-generated research ideas can lose their initial advantage in novelty after experimental testing and that research agents still struggle to implement scientific analyses reliably. These findings inform a workflow in which researchers work with agents to formulate questions, design tests that distinguish competing hypotheses, and judge which conclusions the evidence supports. [Si et al.](https://arxiv.org/abs/2506.20803) · [ScienceAgentBench](https://proceedings.iclr.cc/paper_files/paper/2025/hash/f12b4df26344f3be803c06b555252efe-Abstract-Conference.html)

**Design the evidence before writing code.** The agent searches online, checks the original figure and method, and explains what it would reproduce, adapt or design anew. Researcher and agent agree on the comparisons, panels and acceptance criteria before execution. Reviewers reject figures that lose essential evidence before scoring presentation. A valid null or contrary result can fully satisfy the plan. [Worked figure plan](skills/metforge-figure/references/figure-contract.md)

## News

- **Project** adds competing-hypothesis design, review tied to a specific design and evidence version, and research decisions that carry across chats. [Project](skills/metforge-project/SKILL.md)
- **Analysis** now handles numerical-model diagnosis, with separate routes for benchmark verification and literature-grounded scientific diagnostics. [Analysis](skills/metforge-analysis/SKILL.md)
- **Figure** adds reusable contour and series templates. Contour colorbars state units and extend at both ends. Non-map axes follow the plotted data and use suitable minor ticks. [Plot templates](skills/metforge-figure/references/plot-templates.md)

## Quick start

```bash
git clone https://github.com/yuanruichen/MetForge.git
cd MetForge && bash scripts/install-codex-skills.sh
# In a fresh Codex chat, ask "Use $metforge-project to review these findings."
```

## Same model, with and without MetForge

Two fresh Codex runs reviewed the same synthetic rainband case. Both accepted the southward shift for all eight events and left the mechanism open.

| Sol 6.2 xhigh | Sol 6.2 xhigh + MetForge Project |
| --- | --- |
| “Next, discuss an event-by-event circulation test using the same frozen windows.” | “I propose starting with events 04 and 07.” … “Extend to the other six events only if the pilot can distinguish those sequences.” |

The Project run chose a pair with equal shifts and different tracker labels, then set a condition for expanding the test. [Prompt, full responses, and saved project records](evaluation/metforge-project/readme-comparison/)

[Installation and updates](docs/installation.md) · [All five skills](skills/) · [Phase I evaluation](evaluation/metforge-project/phase-i.md)
