# MetForge

<p align="center">
  <img src="docs/assets/metforge_title_clean_vector.svg" alt="MetForge — 大气科学 Skills" width="860">
</p>

<p align="center">
  <a href="README.md">English</a> · 简体中文
</p>

MetForge 是一组面向大气科学研究的 AI 智能体技能，旨在支持科学解释的提出与检验。实证研究表明，AI 生成的研究构想在实验检验后可能失去初评中的新颖性优势，科研智能体也仍难以稳定完成科学编程任务。基于这些发现，MetForge 让研究者与智能体共同界定科学问题、设计能够区分竞争假说的检验，并判断证据能够支持哪些结论。 [Si 等](https://arxiv.org/abs/2506.20803) · [ScienceAgentBench](https://proceedings.iclr.cc/paper_files/paper/2025/hash/f12b4df26344f3be803c06b555252efe-Abstract-Conference.html)

**先想清楚，再动笔。** AI 联网核读原文和图件，说明复现谁的哪幅图、改了什么，或为何需要自定义分析。研究者与 AI 逐面板商定要区分的解释、图样和验收标准后再执行。审核先看科学性。丢失关键证据的图直接退回，可靠的反例和零结果同样有价值。[图件方案示例](skills/metforge-figure/references/figure-contract.md)

## News

- **Project** 新增竞争假说设计、绑定方案和证据版本的科学审查，以及跨会话接续研究决策。 [Project](skills/metforge-project/SKILL.md)
- **Analysis** 统一模式诊断入口，区分数值基准验证和有已发表方法依据的科学诊断。 [Analysis](skills/metforge-analysis/SKILL.md)
- **Figure** 新增等值填色和序列图范本。等值填色的色标标注单位并向两端延伸，非地图坐标轴随实际绘制数据设置范围和次刻度。 [出图范本](skills/metforge-figure/references/plot-templates.md)

## Quick start

```bash
git clone https://github.com/yuanruichen/MetForge.git
cd MetForge && bash scripts/install-codex-skills.sh
# 在新 Codex 会话中输入「用 $metforge-project 帮我评估这组结果。」
```

## 同一模型，两组实测

两次独立 Codex 会话使用同一合成雨带案例。两组都确认八个事件的降水峰位南移，机制仍待检验。下表为回复摘录的中文译文。

| Sol 6.2 xhigh | Sol 6.2 xhigh + MetForge Project |
| --- | --- |
| 「下一步，讨论在同一组固定时间窗内逐事件检验环流。」 | 「建议先比较事件 04 和 07。……只有这项初步检验能区分两种演变过程，才扩展到其余六个事件。」 |

Skill 组选出了位移相同、追踪结果有别的一对事件，并写明何时扩大检验。 [提示词、完整回复与项目记录](evaluation/metforge-project/readme-comparison/)

[安装与更新](docs/installation.md) · [全部五个技能](skills/) · [Phase I 验收](evaluation/metforge-project/phase-i.md)
