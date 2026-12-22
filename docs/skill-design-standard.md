# MetForge skill design standard

Use this standard when developing or reviewing a skill in the MetForge repository. Each of the five skill directories under `skills/` ships as an independent unit. The skills share a research workflow when available together.

| Design question | What the skill should make clear |
| --- | --- |
| When does it trigger? | Name the work the skill can recognize and the task boundary in its frontmatter. |
| Who decides? | Preserve the researcher's scientific intent, authority over substantive changes and prior approvals. Specify what the agent can decide within the task. |
| What will the reader see? | Search online and verify the original work. Identify replication, adaptation or custom design. Discuss the smallest output, its interpretation and its acceptance criteria before implementation. |
| What work can it do? | Define the supported inputs, evidence and output. Route each consequential task to the resources it needs. |
| When should it stop? | Define observable completion, a reason to stop with unresolved uncertainty and the condition for reopening when applicable. |
| Who owns the next step? | State what to hand off and what should stay in project records or be decided by the researcher. |

Keep always-applicable rules in `SKILL.md`. Map each task to its required resources and observable output. Put task-specific methods, house style, examples and audit checklists in `references/`. Store templates and other reusable artifacts in `assets/`. Use `scripts/` for executable procedures that benefit from repeatable behavior. File count and length follow the work. Reference runtime resources by relative path inside the installed skill. Keep maintainer notes and evaluation outside the runtime.

Codex, Claude Code and Hermes can use the core instructions. Platform metadata may enhance discovery or enable optional capabilities. Give an honest fallback when an isolated reviewer, tool or writable workspace is unavailable. Preserve the evidence provenance and the status of work that remains pending.

Every research project needs a scientific intent. Use Project to develop project-level questions and record the researcher's decisions. Carry the confirmed intent, scoped task, known definitions, evidence or method provenance, and the acceptance criterion into a handoff. Each specialist skill can use the existing context and artifacts, perform routine validation, and bring choices that alter the agreed scientific scope to the researcher. Bind a review to the artifacts, versions or log IDs it assessed. Revisit the affected judgment when the design, evidence or claim changes materially.

Keep one approved plan across handoffs. A new analysis requires researcher agreement on the design and execution. Reuse the approved version for unchanged work. During acceptance, match all planned and actual panels in both directions. Separate delivery quality from scientific support and record unresolved checks.

Evaluate observable decisions with fixed inputs and fresh contexts. Test deterministic tooling with realistic valid, legacy and invalid cases. Verify resource resolution after standalone installation and exercise packaging and update paths. Record actual execution conditions and results. Evaluate whether the skill improves the question, the explanations that can be distinguished, and the scientific value of the dialogue.
