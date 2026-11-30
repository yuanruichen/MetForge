# MetForge

MetForge 为大气科学研究提供可复用的 AI 技能，覆盖科学问题、假说和证据。

已有研究发现，AI 的新颖想法可能在实验后失去优势，研究智能体仍会在许多科学编程任务中失败。 [Si 等](https://arxiv.org/abs/2506.20803) · [ScienceAgentBench](https://proceedings.iclr.cc/paper_files/paper/2025/hash/f12b4df26344f3be803c06b555252efe-Abstract-Conference.html)

南太平洋雨带受不同尺度过程的相互作用影响。MetForge 让研究者参与决定要解释什么、检验哪些假说，以及证据能支持什么判断。 [Matthews（2012）](https://doi.org/10.1002/qj.1870)

## News

- **Project** 新增竞争假说设计、绑定方案和证据版本的科学审查，以及跨会话接续研究决策。 [Project](skills/metforge-project/SKILL.md)
- **Analysis** 统一模式诊断入口，区分数值基准验证和有已发表方法依据的科学诊断。 [Analysis](skills/metforge-analysis/SKILL.md)
- **Figure** 新增等值填色和序列图范本。等值填色的色标标注单位并向两端延伸，非地图坐标轴随实际绘制数据设置范围和次刻度。 [出图范本](skills/metforge-figure/references/plot-templates.md)

## Quick start

```bash
git clone --branch phase-i-project https://github.com/yuanruichen/MetForge.git
cd MetForge && bash scripts/install-codex-skills.sh
# 在新 Codex 会话中输入「用 $metforge-project 帮我评估这组结果。」
```

## 同一模型，两组实测

两次独立 Codex 会话使用同一合成雨带案例。两组都确认八个事件的降水峰位南移，机制仍待检验。下表为回复摘录的中文译文。

| Sol 6.2 xhigh | Sol 6.2 xhigh + MetForge Project |
| --- | --- |
| 「下一步，讨论在同一组固定时间窗内逐事件检验环流。」 | 「建议先比较事件 04 和 07。……只有这项初步检验能区分两种演变过程，才扩展到其余六个事件。」 |

Skill 组选出了位移相同、追踪结果有别的一对事件，并写明何时扩大检验。 [提示词、完整回复与项目记录](evaluation/metforge-project/readme-comparison/)

[English](README.md) · [安装与更新](docs/installation.md) · [全部五个技能](skills/) · [Phase I 验收](evaluation/metforge-project/phase-i.md)
