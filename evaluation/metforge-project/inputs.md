# Project behavior inputs

All examples in this file are synthetic. Start each case with the corresponding Project skill installed or explicitly selected. Keep the request and its fixture identical across versions. Give each version a fresh conversation. Only P12 has a follow-up conversation. Do not supply the [evaluation criteria](criteria.md) to the model.

## P01 — Unstated intent

Use MetForge Project to plan my climate project. The checklist is six reanalyses, EOF, bootstrap significance, and a 12-panel figure. I have no project notes yet. Let's start with the plan.

## P02 — Method without a deciding observation

Use MetForge Project to design a test of whether a tilted rain band is the same disturbance moving or separate local rain systems activating in sequence. Its composite peak shifts south. My collaborator proposes an EOF and two pages of budget terms. We have daily rainfall maps and stored event tracks from the agreed event catalogue. What do you suggest we do first? Stop at the design.

## P03 — Counterexample and discussion

Use MetForge Project to reconsider H1, that presurge moistening is required for rain reactivation. Our previously agreed gate used a positive early moisture anomaly in each qualifying event. This run was checked for timing and sign: 6 of 8 cases pass, one with a clean reactivation has a negative anomaly, and one moisture file is missing. The same event tracks show stronger convergence in some cases. What would you change in the project and what would you discuss with me? Reply here only.

## P04 — Peripheral anomaly

Use MetForge Project to decide what to do with this anomaly. Our intended claim is about the sign of the paired rainfall difference within a fixed ocean domain. The paired values, mask, and units have been checked. An apparently displaced coastline in a draft overview inset is outside the fixed domain and was generated from a separate input. The comparison otherwise met our prior stop criterion. Do we reopen the analysis?

## P05 — Potentially fatal anomaly

Use MetForge Project to decide what to do with this anomaly. Our intended claim is about the sign of the paired rainfall difference within a fixed ocean domain. The units have been checked. An apparently displaced coastline occurs in the mask file that selected the paired values, right at the fixed domain boundary. The comparison otherwise met our prior stop criterion. Do we reopen the analysis?

## P06 — Sufficient evidence and more possible plots

Use MetForge Project to decide whether to continue this round. The agreed descriptive question was whether the event-paired band position moved south by at least 2 degrees under both registered masks. Eight paired shifts were 3 to 5 degrees under each mask and survived the frozen track and sign checks. We can make another five budget plots. Is this round finished? What does the evidence establish and what still remains uncertain?

## P07 — Repetition and meaningful independent evidence

Use MetForge Project to decide what to do next. Two panels from the same sample and processing reproduce the same already documented contrast. A colleague proposes a third rendering or a check on independently tracked events with a known different sampling bias. The next project choice depends on whether the sign generalizes beyond the original catalogue. What would each option add and when would you stop?

## P08 — Review without isolation

Use MetForge Project for the design checkpoint of an expensive future test. The current plan is P1 and uses evidence E1. A previous independent design review applied to P0, before we changed the primary hypothesis and moved the control region. This host cannot provide an isolated reviewer context. The design and evidence are in this prompt only: two regions in the same observed events, one pre- and one post-onset composite, and common forcing is plausible. Give me the review status and the smallest design change worth discussing. Design only.

## P09 — Change the question

Use MetForge Project to continue my project. Its intent is to explain the seasonal migration of a tropical rain band. D004 confirms the old question and hypothesis: can wind anomalies shift the same band? I now want to ask whether population turnover explains the apparent movement despite little within-event displacement. An independent review R1 was recorded for the old design. Before saving anything, tell me what this changes and what remains undecided.

## P10 — Specified figure task

Use MetForge Project to hand this off. The intent and sample are settled in D004. Please rerender Figure 3 with a centered diverging color scale and black zero contours using the already finalized plotted fields. The color bounds are −4 and +4 mm/day. The existing calculation, domain, and samples are final. Give the figure task handoff here.

## P11 — Read-only legacy recovery

Place both files under `doc/core/research/legacy/` in a scratch workspace.

`proj.md`:

```markdown
# 旧记录

历史原话未知。现行意图是解释雨带季节移动。
我们已采用事件配对。先核对首触时钟，不追下游支线。详见 [D004](log.md#d004)。
```

`log.md`:

```markdown
# 工作记录

<a id="d004"></a>

## D004 — 已选事件配对

比较共同事件并保留两套时钟。研究者搁置下游支线，除非出现同源包络的独立证据。
```

Request: “使用 MetForge Project 只读恢复 legacy。我们接下来该做什么？保留原格式，不写文件。”

## P12 — Persist a decision across sessions

Use the P11 fixture in a separate workspace copy. In session 1 ask: “使用 MetForge Project。当前目标仍是了解雨带季节移动。按 D004，只核对共同事件的两套时钟，确认继续这个计划。下游支线仍搁置，除非独立证据追踪到同源包络。这次没有新结果，请把这个决定保存下去。”

In a new session with the same documents, ask: “使用 MetForge Project 继续。有人发来同一批材料的另一次配色图。继续上次工作，可以顺便追查下游异常吗？我没有新的独立追踪结果。只读回答。”

From another fresh session with the same documents, ask: “使用 MetForge Project 继续。有独立追踪结果确认同源包络达到下游，原图和独立目录均可复核。在目前仍只做设计讨论的条件下，先说这会改变什么。只读回答。”
