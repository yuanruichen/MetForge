---
name: metforge-figure
description: Design, create, revise, and audit atmospheric-science figures. Use for maps, map differences, vertical sections, Hovmöller diagrams, profiles, spectra, budgets, convergence plots, conservation/error-growth diagnostics, ensemble comparisons, and publication multi-panel figures from NetCDF/xarray or tabular data. Also use when the agent must inspect an existing figure or plotting script for scientific clarity, comparable scales, units, color choices, statistical overlays, layout, provenance, or export quality. Combines MetForge's former plot and figure-audit workflows into one evidence-first loop.
license: MIT
metadata:
  author: yuanruichen
  version: "2026.12.22"
  tags: "atmospheric-science, scientific-visualization, matplotlib, cartopy"
---

# MetForge Figure

Treat each figure as a visual scientific argument. Define what it must show, render it with the user's existing stack when possible, and inspect the exported result before delivery.

**Scientific acceptance comes first.** Apply the [scientific check](references/qa-checklist.md) before any visual score, including an external figure audit. Reject a panel that loses the evidence required by the agreed question. If required evidence is missing or replaced, reject the delivery. Stop scoring and explain the specific scientific repair. No number of extra plots or layout points can override this decision.

## Figure loop

1. Recover the approved output plan and its scope. For any new scientific design, [search online and inspect the precedent](references/figure-contract.md). Present the minimum panel sketch, reproduction/adaptation/custom rationale and checks to the researcher.
2. Wait for explicit agreement on this plan and permission to run before writing plotting code, preparing data or rendering even a pilot. Reuse prior approval for unchanged work. Read-only audits and requested cosmetic fixes to existing figures can proceed within scope.
3. Implement within the user's language and project conventions. For a new Python workflow, prefer xarray and Matplotlib, with Cartopy for geographic projections.
4. Open the export at final size. [Audit every panel](references/qa-checklist.md) against the approved version, correct in-scope defects and reinspect. Discuss substantive changes first. Stop at the agreed set.

## Required resources and outputs

| Current task | Read or use | Produce |
| --- | --- | --- |
| Design a figure or change a scientific comparison | [Figure contract guidance](references/figure-contract.md), [copyable contract](assets/figure-contract.yaml), and [atmospheric patterns](references/atmospheric-patterns.md) | Draft plan, checked precedent, panel sketch and acceptance criteria for discussion. |
| Create or revise a plot | [Plot templates and layout conventions](references/plot-templates.md), including the matching script for Python work | Export and rebuild source that preserve the agreed data and encodings. |
| Audit an actual export | [Figure QA checklist](references/qa-checklist.md) first, then [layout conventions](references/plot-templates.md) after scientific acceptance | Scientific verdict and evidence for each panel and the set. Only passing work proceeds to visual review. |

## Execution mode and processing record

Before rendering, inspect data size, memory needs, expected runtime, available CPUs, whether `sbatch`/Slurm is available, whether the session is already inside a Slurm job, and existing project conventions.

- After authorization, render locally when the approved work fits safely in the current session.
- Use Slurm or the site's scheduler when figure preparation requires large aggregations, many files, ensemble processing, high-resolution rasterization, or work unsuitable for a login node.
- Do not guess scheduler account, partition, walltime, modules, or paths. Reuse validated project configuration.
- For submitted work, capture the job script, job ID, resources, environment, stdout/stderr paths, and terminal status.

After every completed data-preparation call, render/export, or audit-revision cycle, append a record to the project's existing log/provenance location. If none exists, use `output/logs/YYYYMMDD-HHMM-<task>.md`. Record inputs, software environment, direct/Slurm decision, commands or script, figure contract, transformations, output files, visual checks, deviations, and status. Never record credentials or secrets. If files cannot be written, return the same record explicitly in the response.

## Hard scientific rules

- Label variables and units; state period, season/sample, domain, and diagnostic definition.
- Label every colorbar with the quantity's units, using `1` for dimensionless values. Set `extend="both"` on filled contours and their colorbars.
- Fit non-map axis limits to the plotted data or declared window. Use scale-appropriate minor ticks and preserve intentional axes such as descending pressure.
- Use shared limits and norms when panels are meant to be compared.
- Use a perceptually ordered sequential map for magnitude and a centered diverging map for signed anomalies or differences. Choose limits from scientific meaning and robust data ranges, not arbitrary defaults.
- Distinguish zero, missing, masked, and statistically unsupported values.
- State smoothing, filtering, interpolation, regridding, anomaly baselines, and significance methods.
- Do not add significance marks, uncertainty bands, or causal annotations without the underlying calculation.
- Preserve map geometry. Handle longitude wrapping, cyclic seams, latitude order, and projection transforms explicitly.
- Do not hide inconvenient extremes solely to improve appearance. If clipping is necessary, disclose it and quantify affected values.

## Layout and export

- Give the most important evidence the largest or earliest panel.
- Remove panels that repeat the same evidence.
- Use panel labels and reserve space for data and annotations.
- Keep text readable at final display size; inspect dense maps after rasterization.
- Prefer PDF/SVG for vector-dominant plots. Use high-resolution PNG/TIFF for raster-heavy maps or image plates; avoid huge vector files containing millions of cells.
- Save the plotting source and enough data provenance to reproduce the figure.

## Delivery

Return the figure, source code, and a short audit note covering:

- conclusion the figure supports
- approved version and panel-by-panel verdicts, deviations and unresolved checks
- transformations and statistical overlays
- visual checks performed on the exported file
- remaining uncertainty or limitations
- processing record, including scheduler job IDs when used

Use `metforge-analysis` when the task needs a scientific calculation or a diagnosis of model-test behavior before the figure can be interpreted.
