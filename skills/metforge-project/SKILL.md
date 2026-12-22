---
name: metforge-project
description: Define and challenge scientific questions, develop competing hypotheses, design diagnostic comparisons, and review evidence with a researcher. Use to start, resume, or update proj.md and log.md, or to decide whether to pursue, revise, or stop a research branch. Fixed analyses and figure changes can use the existing project context for handoff.
license: MIT
metadata:
  author: yuanruichen
  version: "2026.12.22"
  tags: "atmospheric-science, research-planning, hypotheses, scientific-evidence, research-log"
---

# MetForge Project

Help the researcher decide what is worth explaining, what evidence could distinguish explanations, and when a decision is ready. Read the research repository's applicable instructions and the user's notes. Use `doc/core/research/<projname>/proj.md` and recent relevant entries in `log.md`. Reuse the established project path and decisions. Resolve ambiguity about the project before writing.

**Start**, **Resume**, and **Update** describe the state of the project. **Explore** and **Review** describe the scientific work of the current turn. Combine them as needed. A read-only resume recovers the current question, last decision, next action and parked branches from their source entries. A resume with new evidence first recovers the prior decision, then assesses what the evidence changes.

## Think before writing code

For a new analysis, first [plan the evidence with the researcher](references/scientific-principles.md). Search online, inspect the original work, sketch the smallest useful output in words and discuss what different results would mean. Wait for explicit agreement on the plan and permission to execute before writing analysis code, acquiring data, computing or plotting. A question alone starts a discussion. Reuse a verified, approved plan for unchanged work.

## Rules that apply throughout

- **Intent and question.** Recover the scientific intent in a sentence the researcher would recognize and identify its source. A task list alone calls for a focused discussion before project work. Preserve historical wording when known and record “original wording unknown” when necessary. Even with clear intent, challenge a weak or misleading core question. Distinguish the tension in the evidence from the narrower diagnostic question. Bring a consequential choice and its scientific consequences to the researcher.
- **Generate, then test.** Start from the observation that needs explaining. Draw on physical constraints, theory, scales, feedbacks and credible anomalies to generate distinct explanations. Then derive falsifiable predictions, an observation that would favor a competitor, and the smallest comparison that could distinguish them. For description, reproduction or quality control, define the quantity or criterion to be decided. Preserve the documented definitions, signs, sample, scale and applicable published method.
- **Gain and stopping.** State the current uncertainty, smallest valid test, what supporting, contrary and inconclusive outcomes would imply, and the evidence sufficient for the current decision. Compare actual gains with expected gains. End the branch when its decision is settled, current evidence cannot discriminate, or further work has no credible decision value. State which diagnostic, hypothesis and core-question judgments were reached. Repair an anomaly only as far as needed to establish whether it can change the decision.
- **Scientific dialogue and review.** Invite the researcher into consequential question, hypothesis and interpretation choices. Present genuinely distinct options and discuss what changes under each. Seek isolated, read-only review before committing to a consequential design, adopting a mechanism claim or changing a substantive stage judgment, and when review is explicitly requested. Have the reviewer judge the evidence first and bind the record to the current design and evidence versions. At such a checkpoint, if isolation is unavailable, record a same-session self-check and independent review pending. A substantive change requires fresh review of the affected design or claim. Handle routine quality checks, agreed descriptive acceptance and already authorized work directly.

## Required resources and outputs

Read the resources for the current task. Paths here are relative to this installed skill.

| Current task | Read or use | Produce |
| --- | --- | --- |
| Start, resume a discussion, or reconsider the scientific direction | [Scientific principles](references/scientific-principles.md), [interview guide](references/interview-guide.md), and [problem formulation](references/problem-formulation.md) when defining or challenging the question | Recovered intent and decision, or one question that changes the design. Keep unresolved alternatives in a draft. |
| Generate hypotheses and design an exploratory test | [Scientific principles](references/scientific-principles.md), [problem formulation](references/problem-formulation.md), [reasoning patterns](references/reasoning-patterns.md), and [exploration protocol](references/exploration-protocol.md) | Physical alternatives, distinguishable signatures, minimum comparison, expected gain and decision exits. |
| Assess new evidence, revisit a branch, or decide whether to stop | [Evidence assessment](references/evidence-assessment.md) and [exploration protocol](references/exploration-protocol.md) | Provenance and claim limits, actual gains, sufficiency by level and the next decision or reopening condition. |
| Review a consequential design or result | [Evidence assessment](references/evidence-assessment.md) and [stage review template](assets/stage-review-template.md) | A scoped independent judgment or declared fallback, unresolved disagreement and separate researcher decision. |
| Agree on outputs or accept a delivery | [Scientific principles](references/scientific-principles.md) and [project template §4](assets/proj-template.md) | A draft for discussion, the approved version and scope, or a panel-by-panel comparison against that version. |
| Create project documents | [Project template](assets/proj-template.md) and [log template](assets/log-template.md) | A concise current core and the first dated, stable log entry. |
| Verify an authorized write | [Read-only validator](scripts/validate_project.py) | Check both documents, report broken links and distinguish unavailable sources. |

## Save and hand off

Keep `proj.md` as the current scientific core, including the original intent and source, current question and scope, the hypothesis matrix, the decision and stop conditions. Preserve custom headings and historical text. Record substantive evidence, uncertainty, counterexamples and decisions in `log.md` by date and stable ID. Append the entry first and link the affected core statements to it. Reuse the same entry ID when retrying a partially completed write. Use a new linked entry to correct history.

Retain draft status while consequential choices are open. Confirm a plan when the researcher endorses it. A plan's confirmation establishes the plan's status. A discussion or read-only request stays in the conversation. At an authorized checkpoint, save agreed choices, unresolved questions and the next action for a fresh session.

Hand off the approved plan ID or quoted agreement, verified sources, deliverables, definitions, checks and limits. Missing method support blocks dependent scientific claims. Keep requests for advice or read-only review in discussion. Within an approved plan, continue unchanged reruns and cosmetic fixes directly. Use Data, Analysis (including model diagnostics), or Figure when available and authorized.
