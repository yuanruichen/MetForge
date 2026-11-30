<h1 align="left">MetForge — Atmospheric Science Skills</h1>

<p align="center">
  <img src="docs/assets/metforge_title_clean_vector.svg" alt="MetForge — Atmospheric Science Skills" width="860">
</p>

<p align="center">
  <a href="https://github.com/yuanruichen/MetForge/releases/latest"><img alt="release" src="https://img.shields.io/badge/release-v2026.7.10-orange"></a>
  <a href="https://opensource.org/license/mit"><img alt="license" src="https://img.shields.io/badge/license-MIT-black"></a>
  <a href="https://skills.sh/yuanruichen/metforge"><img alt="skills.sh" src="https://skills.sh/b/yuanruichen/metforge"></a>
  <img alt="Codex" src="https://img.shields.io/badge/agent-Codex-111111">
  <img alt="Claude Code" src="https://img.shields.io/badge/agent-Claude_Code-D97757">
  <img alt="Hermes" src="https://img.shields.io/badge/agent-Hermes-4B5CC4">
</p>

<p align="center">
  English · <a href="README_ZH.md">简体中文</a>
</p>

MetForge is a small collection of reusable skills for atmospheric-science work. It adds domain judgment for research questions and evidence, data acquisition, scientific calculations, figure design, stage-result presentations, and atmospheric-model diagnosis while leaving general task planning, coding, tool use, and context management to the host agent. The same `skills/` source works across Codex, Claude Code, and Hermes.

## Quick Start

After installation, describe the scientific task naturally or name a skill explicitly. Codex uses `$metforge-data`, Claude Code uses `/metforge:metforge-data`, and Hermes uses `/metforge-data`; natural-language activation also works. These prompts can be copied directly:

| Scenario | Prompt |
|---|---|
| Develop a research project | `Use $metforge-project to develop spcz-moist-margin through focused questions, then maintain doc/core/research/spcz-moist-margin/proj.md and log.md. Start from my notes and ask one key question at a time.` |
| Download reanalysis data | `Use $metforge-data to download ERA5 hourly u and v at 850 hPa for 10°S–10°N, 80°E–180°E during DJFM 2000–2020. Validate one month before scaling up.` |
| Inspect and prepare local data | `Use $metforge-data to inspect these NetCDF files, verify coordinates, units, calendar, and missing values, then design a memory-safe xarray preprocessing script.` |
| Calculate an atmospheric index | `Use $metforge-analysis to calculate this SPCZ intensity and orientation index. State the exact domain, weighting, baseline, units, and validation before running it.` |
| Trend, filtering, and statistics | `Use $metforge-analysis to detrend and 20–100-day filter this continuous daily field, then calculate EOFs, regression maps, and lag composites with serial-dependence-aware uncertainty.` |
| Design an atmospheric figure | `Use $metforge-figure to turn these MJO composite fields into a clear longitude–time figure with consistent scales, units, and propagation guides.` |
| Audit an existing figure | `Use $metforge-figure to audit this multi-panel map for scientific comparability, color normalization, labels, projection artifacts, and export quality.` |
| Diagnose a dynamical-core test | `Use $metforge-analysis to determine why RMS error grows in this balanced-flow test and propose the smallest experiment that separates spatial imbalance from a growing computational mode.` |
| Summarize a completed analysis stage | `Use $metforge-ppt to summarize this verified stage using the academic template, keeping the source figures, methods, counterexamples and unresolved questions visible.` |
| Combine analysis and visualization | `Use $metforge-analysis to calculate the diagnostic fields and statistics, then use $metforge-figure only for the panels needed to support the conclusion.` |

## Skills

| Skill | Use it for | Example |
|---|---|---|
| [`metforge-project`](skills/metforge-project/SKILL.md) | Define and challenge research questions, compare hypotheses and evidence, and maintain `proj.md` and `log.md` | “Use `$metforge-project` to work out which observation would distinguish two explanations.” |
| [`metforge-data`](skills/metforge-data/SKILL.md) | Find, download, subset, validate, and document atmospheric datasets | “Use `$metforge-data` to download ERA5 hourly winds for this domain.” |
| [`metforge-analysis`](skills/metforge-analysis/SKILL.md) | Analyze atmospheric fields and diagnose numerical-model tests, including balance, conservation, convergence, and error growth | “Use `$metforge-analysis` to check convergence in this transport benchmark.” |
| [`metforge-figure`](skills/metforge-figure/SKILL.md) | Design, create, revise, and audit atmospheric-science figures | “Use `$metforge-figure` to turn these balance-test outputs into a publication-ready comparison.” |
| [`metforge-ppt`](skills/metforge-ppt/SKILL.md) | Summarize validated stage results in an editable, template-based research presentation | “Use `$metforge-ppt` to turn the completed P1 results into a group-meeting talk.” |

Each directory under `skills/` is an independent installable unit. The skills may cooperate, but none requires a central orchestrator.

## Scientific analysis and model verification

Before scientific computation, metforge-analysis requires a published method matched to the question and intended interpretation, with the actual method section/equation verified. Only small, documented adaptations are allowed. A standard formula or software package does not justify an otherwise unsupported diagnostic or physical attribution.

When project references are insufficient, search the literature. If no applicable method or necessary methodological detail can be established, stop that analysis and report the search, missing evidence, and work not run. Do not invent a replacement to keep producing results. See the [method-provenance gate](skills/metforge-analysis/references/method-provenance.md).

The model-verification route in `metforge-analysis` uses a documented benchmark, analytic solution, invariant, or justified control to assess numerical behavior. For a scientific diagnostic or physical interpretation using simulation fields, apply the published-method gate. See [model diagnostics](skills/metforge-analysis/references/model-diagnostics.md).

## Plot templates

`metforge-figure` includes reusable Matplotlib templates for filled contours with line and vector overlays, and for labeled series with optional intervals. The contour template includes a shared colorbar with units and extensions at both ends. [Plot templates](skills/metforge-figure/references/plot-templates.md)

## Stage-result presentations

At a coherent, validated analysis milestone, `metforge-analysis` hands the stage evidence to `metforge-ppt`, unless the user opts out or requests a narrower format. This happens after stage acceptance, not after every computation. The deck reuses verified outputs; it does not bypass the published-method gate or add new scientific evidence.

`metforge-ppt` uses a locally registered academic template, a concise research-talk style profile, and tested OOXML template/integrity helpers. User-supplied templates remain private and are not distributed in this public repository. Register a local default with `python skills/metforge-ppt/scripts/template_path.py --register /path/to/template.potx`; it is stored outside managed skill folders and survives updates. It favors one finding per slide, large scientific evidence, short interpretation, source/method captions, and a clear established/unresolved ending. A user-supplied template takes precedence. Deliverables include editable PPTX, available preview, notes and reproducible sources. Renderer and font limitations are disclosed.

## Fixed execution and scientific exploration

A fixed request, such as rerunning an agreed composite, goes directly to validation.
For open exploration, first decide with the researcher what is worth explaining
and which test could change the decision. Review consequential designs before
committing resources and consequential evidence before adopting an interpretation.
When a separate reviewer context is unavailable, record the same-session self-check
and keep independent review pending. Each review identifies the design and evidence
it assessed. See the [Project review protocol](skills/metforge-project/references/evidence-assessment.md)
and [Analysis preliminary review](skills/metforge-analysis/references/scientific-review.md).

- “Use `$metforge-analysis` to rerun the documented composite unchanged
  for these dates; verify sample counts and units.”
- “Use `$metforge-project` to discuss whether a shifted rain-band peak reflects
  motion within events or a change in which events dominate. Propose the smallest
  comparison and tell me what evidence would be sufficient to stop or advance.”
- “Rerender Figure 3 with the existing fields and symmetric color bounds of
  −4 and +4 mm/day.” A specified figure change can go directly to
  `$metforge-figure` with the established project context.

Optional rule for a research repository's `AGENTS.md`:
“For open scientific exploration, read the current question and agreed criteria
before running diagnostics. Review decision-relevant evidence before advancing a
claim or opening a new branch; keep scientific decisions with the researcher.
Fixed diagnostics do not require preliminary review.”

## Research project documents

`metforge-project` carries forward the researcher's intent and uses focused dialogue
to refine the core question. It develops physical explanations before choosing
tests, then assesses what the evidence changes for the diagnostic, the hypothesis
and the question. It records consequential decisions and keeps unresolved
choices visible.

```text
Use $metforge-project to start a project named spcz-moist-margin from these notes. Ask one key question at a time.
Use $metforge-project to resume spcz-moist-margin from its documents and continue the next open question.
Use $metforge-project to update spcz-moist-margin from this new evidence: append log.md, reassess H1, and revise the affected parts of proj.md.
```

In the active research repository, `doc/core/research/<projname>/proj.md`
holds the current scientific core and `log.md` retains dated evidence and
decisions. Record the agreed next action and what would reopen a parked branch
so a later session can resume it. Keep detailed execution records in the
project's existing provenance location. See the [skill design standard](docs/skill-design-standard.md)
and [Project evaluation](evaluation/metforge-project/phase-i.md).

## Install

### Codex

Clone the repository and sync all skills:

```bash
git clone https://github.com/yuanruichen/MetForge.git
cd MetForge
scripts/install-codex-skills.sh
```

Verify an existing installation without changing it:

```bash
scripts/install-codex-skills.sh --check
```

By default the installer uses `${CODEX_HOME:-$HOME/.codex}/skills`. Use `--dest PATH` to install elsewhere.

#### Update an existing Codex installation

Run these commands from your existing MetForge checkout on `main`:

```bash
git pull --ff-only origin main
scripts/install-codex-skills.sh --prune
scripts/install-codex-skills.sh --check
```

This fast-forwards the checkout, syncs the current skills, removes retired entries tracked by this installer, and verifies the installed copies. For model and dynamical-core diagnosis, use `$metforge-analysis`. If you originally used `--dest PATH`, pass it to both installer commands. Keep custom changes in the source checkout before syncing managed copies. If Git cannot fast-forward, reconcile local changes before retrying. Open a fresh agent conversation to pick up the new skill list.

### Claude Code

Register this repository as a marketplace, then install the MetForge plugin:

```text
/plugin marketplace add yuanruichen/MetForge
/plugin install metforge@metforge
```

Claude Code discovers five skills from the shared `skills/` directory. They are available as `/metforge:metforge-project`, `/metforge:metforge-data`, `/metforge:metforge-analysis`, `/metforge:metforge-figure`, and `/metforge:metforge-ppt`.

### Hermes

Add MetForge as a public Skills Hub tap:

```bash
hermes skills tap add yuanruichen/MetForge
```

Install the skills directly from GitHub:

```bash
hermes skills install yuanruichen/MetForge/skills/metforge-project
hermes skills install yuanruichen/MetForge/skills/metforge-data
hermes skills install yuanruichen/MetForge/skills/metforge-analysis
hermes skills install yuanruichen/MetForge/skills/metforge-figure
hermes skills install yuanruichen/MetForge/skills/metforge-ppt
```

Hermes treats third-party taps as community sources and security-scans skills during installation.

## Design principles

- Domain judgment over agent orchestration.
- A small, testable result before a costly run.
- Explicit scientific contracts: variables, units, coordinates, hypotheses, metrics, and evidence.
- Choose direct execution or Slurm from the actual runtime, data volume, and cost instead of assuming one environment.
- Append a processing record after every completed download, calculation, model run, or render stage.
- Raw inputs remain immutable; derived products remain reproducible.
- Figures are scientific arguments and are inspected after export.
- Claims are separated into evidence, interpretation, and unresolved uncertainty.

Codex, Claude Code, and Hermes share the same skill directories; platform-specific files contain distribution metadata only.
