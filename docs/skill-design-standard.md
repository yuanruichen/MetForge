# MetForge skill design standard

Use this standard when developing or reviewing a skill in the MetForge repository. Each of the five skill directories under `skills/` ships as an independent unit. The skills share a research workflow when available together.

| Design question | What the skill should make clear |
| --- | --- |
| When does it trigger? | Name the work the skill can recognize and the task boundary in its frontmatter. |
| Who decides? | Preserve the researcher's scientific intent, authority over substantive changes and prior approvals. Specify what the agent can decide within the task. |
| What work can it do? | Define the supported inputs, evidence and output. Route each consequential task to the resources it needs. |
| When should it stop? | Define observable completion, a reason to stop with unresolved uncertainty and the condition for reopening when applicable. |
| Who owns the next step? | State what to hand off and what should stay in project records or be decided by the researcher. |

Keep always-applicable rules in `SKILL.md`. Put substantive task-specific methods and examples in linked references and reusable artifacts in assets. Use a program for deterministic checks that recur and can be tested. File count and length follow the work. Reference runtime resources by relative path inside the installed skill. Keep maintainer notes and evaluation outside the runtime.

Codex, Claude Code and Hermes can use the core instructions. Platform metadata may enhance discovery or enable optional capabilities. Give an honest fallback when an isolated reviewer, tool or writable workspace is unavailable. Preserve the evidence provenance and the status of work that remains pending.

Every research project needs a scientific intent. Carry the confirmed intent, scoped task, known definitions, evidence or method provenance, and the acceptance criterion into a handoff. An independent skill may use existing project context. Phase I implements intent checking and these handoffs at the Project entry point. The other independent entry points retain their existing behavior.

Evaluate observable decisions with fixed inputs and fresh contexts. Test deterministic tooling with realistic valid, legacy and invalid cases. Verify resource resolution after standalone installation and exercise packaging and update paths. Record actual execution conditions and results. Evaluate whether the skill improves the question, the explanations that can be distinguished, and the scientific value of the dialogue.
