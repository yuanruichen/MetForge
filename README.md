# MetForge

MetForge gives atmospheric scientists reusable AI skills for scientific questions, hypotheses, and evidence.

Studies find that AI ideas can lose their edge in experiments and that research agents still miss many scientific coding tasks. [Si et al.](https://arxiv.org/abs/2506.20803) · [ScienceAgentBench](https://proceedings.iclr.cc/paper_files/paper/2025/hash/f12b4df26344f3be803c06b555252efe-Abstract-Conference.html)

South Pacific rainbands reflect interactions across scales. In MetForge, researchers help decide what to explain, which hypotheses to test, and what the evidence supports. [Matthews (2012)](https://doi.org/10.1002/qj.1870)

## News

- **Project** adds competing-hypothesis design, review tied to a specific design and evidence version, and research decisions that carry across chats. [Project](skills/metforge-project/SKILL.md)
- **Analysis** now handles numerical-model diagnosis, with separate routes for benchmark verification and literature-grounded scientific diagnostics. [Analysis](skills/metforge-analysis/SKILL.md)
- **Figure** adds reusable contour and series templates. Contour colorbars state units and extend at both ends. Non-map axes follow the plotted data and use suitable minor ticks. [Plot templates](skills/metforge-figure/references/plot-templates.md)

## Quick start

```bash
git clone --branch phase-i-project https://github.com/yuanruichen/MetForge.git
cd MetForge && bash scripts/install-codex-skills.sh
# In a fresh Codex chat, ask "Use $metforge-project to review these findings."
```

## Same model, with and without MetForge

Two fresh Codex runs reviewed the same synthetic rainband case. Both accepted the southward shift for all eight events and left the mechanism open.

| Sol 6.2 xhigh | Sol 6.2 xhigh + MetForge Project |
| --- | --- |
| “Next, discuss an event-by-event circulation test using the same frozen windows.” | “I propose starting with events 04 and 07.” … “Extend to the other six events only if the pilot can distinguish those sequences.” |

The Project run chose a pair with equal shifts and different tracker labels, then set a condition for expanding the test. [Prompt, full responses, and saved project records](evaluation/metforge-project/readme-comparison/)

[简体中文](README_ZH.md) · [Installation and updates](docs/installation.md) · [All five skills](skills/) · [Phase I evaluation](evaluation/metforge-project/phase-i.md)
