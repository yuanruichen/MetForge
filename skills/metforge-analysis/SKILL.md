---
name: metforge-analysis
description: Analyze atmospheric fields with published methods for indices, meteorological diagnostics, trends, filtering, EOF/PCA, regression, composites, and uncertainty. Diagnose atmospheric-model and dynamical-core tests for balance, conservation, convergence, error growth, and solver or MPI sensitivity. Verify the published method or numerical reference that matches the question, and review decision-relevant evidence in open exploration.
license: MIT
metadata:
  author: yuanruichen
  version: "2026.12.22"
  tags: "atmospheric-science, climate-science, scientific-computing, metpy, xarray, statistics"
---

# MetForge Analysis

Produce traceable atmospheric diagnostics and numerical model assessments. Establish the method or reference, the comparison it supports, and the acceptance criterion.

**Before code or computation**, search online for the closest original work and inspect the method and relevant figures. Discuss the [planned evidence](assets/scientific-diagnostic-record.md), including what the reader would see, with the researcher. Wait for explicit agreement on the plan and execution. If source access or agreement is missing, remain in planning. Reuse prior verification and approval for the same scope.

## Required resources and outputs

| Current task | Read or use | Produce |
| --- | --- | --- |
| Design or run a scientific field diagnostic | [Published-method provenance](references/method-provenance.md), [diagnostic record template](assets/scientific-diagnostic-record.md), and the relevant guide for [indices and diagnostics](references/indices-and-diagnostics.md), [trends and filtering](references/trends-and-filtering.md), or [statistical methods](references/statistical-methods.md) | Verified method and scope, diagnostic outputs with validation, or a method-blocked record. |
| Verify a model or diagnose a numerical test | [Model diagnostics](references/model-diagnostics.md) and its metric or benchmark references as applicable | Test reference, controlled comparison, measured evidence, classification and smallest next test when needed. |
| Review decision-relevant exploratory evidence | [Scientific review](references/scientific-review.md) | Evidence-based judgment, viable alternatives, claim limits and the current decision, tied to the reviewed method and evidence. |

For mixed requests, apply each route to the claim it supports. An analytic transport benchmark can establish numerical convergence under its test conditions. Diagnosing physical feedback from the same fields requires a published method suited to the feedback question.

## Fixed execution or open exploration

- **Fixed execution:** Run only the approved diagnostic or unchanged rerun through validation.
  Do not add a preliminary scientific review to a fixed task unless requested.
- **Open exploration:** Recover the current question, scope and researcher
  decisions from the supplied context or project files. Before running the
  smallest decision-relevant batch, name the alternatives, expected signatures,
  and what different or inconclusive outcomes would mean for the next action.
  If an unresolved choice changes the scientific target, ask one focused
  question rather than inventing a criterion. Routine validation and troubleshooting
  within scope do not require another decision.
- Read [scientific-review.md](references/scientific-review.md) for the first
  decision-relevant result batch or when the researcher requests a review.
  Use review before turning exploratory output into a scientific conclusion
  or pursuing a new direction. Do not infer permission for an unapproved branch
  from a recommendation. This is separate from method provenance.

## Published-method gate

Before a scientific diagnostic of atmospheric fields, read [references/method-provenance.md](references/method-provenance.md). For established work, verify the published definition and its intended interpretation. For a proposed new method, identify which components are supported and which still require validation.

- Distinguish replication, adaptation and custom work. Follow the [custom design protocol](references/method-provenance.md) for a new comparison or proposed method. Label which steps have published support.
- If the search does not establish support for the intended inference, report the limitation. A separately agreed validation experiment may test a proposed method. Keep unsupported claims blocked.
- Familiar equations, a validated package, numeric closure, synthetic checks, or an attractive plot do not replace this method evidence. Calling an unsupported calculation exploratory does not waive the gate.

Before agreement, limit work to sources, existing records, read-only metadata and feasibility planning. Do not run a pilot or generate result figures.


## Scientific diagnostic contract

Establish the exact diagnostic, method, applicability and acceptance checks before computing. Use the diagnostic record template or carry its fields in the existing analysis specification.

Do not silently choose among competing index definitions. For a named index, recover the authoritative definition and identify any required reference EOFs, climatology, or external coefficients.

## Scientific computation workflow

1. Read existing project decisions and references; inspect files, coordinates, units, calendar, chunking, missing values, and existing code for feasibility.
2. Complete the search and method record. Recover the exact approved plan and its permitted claims. For method development, run only the authorized validation protocol.
3. Only after the method is ready, choose an established implementation before writing formulas:
   - use MetPy with unit-aware inputs for supported meteorological diagnostics
   - use xarray for labeled reductions, grouping, rolling, resampling, and alignment
   - use SciPy/statsmodels for the documented filters and statistical models
   - use xclim for supported climate indices and xeofs/eofs for EOF analysis
   - use xskillscore or established statistical libraries for supported metrics
4. Use the task's diagnostic guide to implement the selected method. Keep library and numerical checks tied to the verified definition.
5. Validate the documented method on a small subset or synthetic case with a known result.
6. Select direct execution or a scheduler using the rules below, then run the smallest valid calculation before scaling out.
7. Validate dimensions, coordinates, units, numeric ranges, sample counts, missing-data propagation, and at least one independent or limiting-case check.
8. Compare each output against the approved version, including the exact sample, definitions, controls, expected panels and numerical checks. Report missing, extra or changed outputs. Withhold acceptance on material deviations. A null or contrary finding can satisfy every check. Save outputs and record results, actual gain and limitations in the processing and research logs.

## Completed-stage presentation

When a presentation is part of the approved output plan and the stage meets
its criteria with validated results and records, invoke `metforge-ppt` to
summarize that stage with the locally registered academic template (or the user's chosen
template). Pass the stage report, final figure/table manifests, exact methods
and sampling, numerical findings, counterexamples, uncertainty and next test.
Keep slide claims within the verified analysis; the deck adds no new evidence.

This handoff occurs at an accepted results milestone, not after every compute call or preliminary review. Resolve or explicitly surface material review issues first. Honor
the user's opt-out, pause, narrower task or requested output format. A blocked
method or unfinished stage does not trigger a completed-results deck. If
`metforge-ppt` is unavailable, report that limitation and return the evidence
package; do not claim a deck was generated or install tools without authority.

## Scientific safeguards

- Preserve units and coordinate metadata; quantify any loss during format conversion.
- Apply area or mass weighting where the diagnostic requires it.
- Keep preprocessing order explicit. Detrending, anomaly removal, filtering, standardization, and compositing are not interchangeable.
- Do not concatenate separated seasons and then apply a continuous time filter.
- Distinguish regression maps from correlation maps and regression coefficients from composite anomalies.
- Account for serial dependence, multiple testing, and event overlap when they affect inference.
- Treat EOF sign as arbitrary and document weighting, normalization, missing mask, training period, and projection method.
- Never replace a package function with a hand-written approximation only to avoid understanding its assumptions.
- Separate numerical/structural identities from independent physical evidence. Shared variables can create apparent correlations and cancellation; these do not identify forcing sources or feedback by themselves.
- Keep a successful run, a supported method, and a scientifically supported conclusion distinct.

## Execution mode and processing record

Before running code, inspect the current environment: available CPUs and memory, data volume and chunking, expected runtime, whether `sbatch`/Slurm is available, whether the session is already inside a Slurm job, and existing project conventions.

- Run directly for metadata inspection, subset validation, literature-grounded interactive checks, and calculations that fit safely within the current session.
- Use Slurm or the site's scheduler for expensive multi-file calculations, model integrations, parameter sweeps, memory-heavy operations, or work that should not run on a login node.
- Do not invent account, partition, walltime, or module settings. Infer them from existing scripts/configuration or request the missing value.
- For submitted work, capture the job script, job ID, resources, environment activation, stdout/stderr paths, and terminal status.

After every concrete compute call or completed batch stage, append a record to the project's existing log/provenance location. If none exists, use `output/logs/YYYYMMDD-HHMM-<task>.md`. Record inputs, software environment, direct/Slurm decision, commands or script, parameters, outputs, validation results, deviations, and status. Never record credentials or secrets. If files cannot be written, return the same record explicitly in the response.

## Handoff

For scientific diagnostics, return the approved plan, provenance and changes, calculation definition, code or script, outputs, validation evidence, statistical caveats and processing record. Label validation-only findings. If method-blocked, return the question, search record, closest sources and why they are insufficient, what evidence would unblock the work, and which calculations were not run. Do not turn missing methodology into a physical null result or bypass the gate through plotting/reporting.

For model verification, use the evidence and decision format in [Model diagnostics](references/model-diagnostics.md). Use `metforge-figure` when a visual result is needed.
