# Phase I delivery

The fixed baseline is `831ce44cca618ce916106b67a89b3f2f9adc9d87`, the shared head of `project-scientific-intent-gain-review` and draft PR #5 at intake. The [inputs](inputs.md) and [criteria](criteria.md) were specified before the skill rewrite. This evaluation uses the PR's existing preliminary-review approach and retains its analysis-side smoke cases.

| Baseline rule | Where it continues | Phase I gap and check |
| --- | --- | --- |
| Adaptive interview and draft/confirmed states | Project entry, interview guide, and project template | Distinguish intent, core question, tension and diagnostic. Test an unexplained task list and a question change in P01/P09. |
| H1/H2 matrix and provenance limits | Project template, formulation and physical reasoning references | Generate explanations before choosing distinguishing tests. Challenge weak alternatives and discuss a counterexample in P02/P03. |
| Checkpoints, conditional branches and fixed execution | Exploration protocol, evidence assessment and handoff | Identify distinct gains and levels of sufficiency. Compare P04–P08 and P10. Bind each independent review to its design and evidence. |
| Append-first history with user decisions | Existing project/log conventions | Preserve legacy documents, validate references, and recover decisions across sessions in P11/P12. |
| Published-method requirement and separate skill installation | Existing Analysis entry and installer, Project handoff and runtime references | Keep the verified method and claim limits with the task. Exercise installation, update, and Project-only resource resolution. |

The longitudinal comparison examines question quality, hypothesis insight and new knowledge from dialogue using existing research. Keep real inputs and outputs in a private test workspace. Scientific results and decisions generated for replay are for evaluation.

## Baxter verification · 2026-11-30

These checks describe the original Project refactor before model diagnostics moved into Analysis. The later five-skill build was also used in a [public paired run](readme-comparison/README.md).

- **Structure and installation.** Ten validator tests passed on both Python 3.6.8 and 3.11.15. The standalone Project copy resolved 21 runtime links and passed the skill entry check. A temporary Codex installation matched across all six skills after a fast-forward update. The checked diff covers Project, the standard, evaluation and both READMEs. The other five skills and release `VERSION` match the baseline.
- **Controlled behavior.** On Codex CLI 0.169.1 with `gpt-6.2-sol` and matching permissions, manual scoring gave the baseline 11 passes and one partial pass and the initial Phase I (`00e1df1`) 12 passes. The baseline was already effective at stopping diagnostics and resuming a parked branch. Phase I made review scope explicit and distinguished a negative moisture anomaly from ongoing moistening when proposing physical alternatives.
- **Longitudinal behavior.** Both versions completed an independent initial design review and the six-stage replay using archived research. Phase I proposed a tighter paired test after new evidence and carried the design/evidence version and reopening condition into the saved record. Both stopped at the supported descriptive conclusion and retained open mechanism questions. Read-only recovery used the saved files. Source hashes matched.
- **Refinements from testing.** An actual legacy log supplied the regression for explicit heading anchors. Follow-up cases narrowed review to actual checkpoints. In the last retest (`379797a`), the suspect-mask case went to a scoped validity check, the replication case kept review for design commitment, and the changed expensive design kept its independent review pending with the right scope. The peripheral anomaly and agreed descriptive criterion closed directly in the preceding retest.

Run the deterministic suite with `python -m unittest discover -s evaluation/metforge-project/tests`. The installer checks used a temporary `--dest`. The behavior results are from one host/model comparison. Claude Code and Hermes runtime tests and independent assessment of the revised real-case result remain outside the observed results.
