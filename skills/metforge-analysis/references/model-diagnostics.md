# Atmospheric-model and dynamical-core diagnostics

Use this route to verify numerical behavior and diagnose model-test failures. A useful result identifies the tested property, the applicable reference, and the smallest comparison that distinguishes the remaining explanations.

## Establish the test

1. State the equation, invariant, symmetry, benchmark or expected behavior under test. Record the reference, control, changed factor, time window, acceptance criterion and observation that would falsify the working explanation. Use an analytic solution, documented standard, converged solution or justified project control. State the reference's accuracy or the scope of the control.
2. Compare the actual configuration and outputs before interpreting a difference. Check the executable or commit, namelist, grid, timestep, domain, initial and boundary conditions, physics, diffusion or filters, solver, precision and parallel decomposition as relevant. Compare runs at the same physical time and on compatible spatial support.
3. Check the diagnostic definition and source. Use the benchmark's documented equation, weighting and tolerance where applicable. Label a threshold that has yet to be agreed. For scientific inference from model fields, apply the [published-method gate](method-provenance.md) to the relevant claim, even when the numerical test is already defined.

## Diagnose in order of what could change the conclusion

| Check | What to inspect |
| --- | --- |
| Run integrity | Actual code path, timestamps, completeness, restart continuity, units, coordinates and finite values. |
| Invariants and equilibrium | Mass or tracer mass, boundary/source fluxes, energy where relevant, symmetry, balance residuals and uniform-state preservation. |
| Error growth and structure | Weighted bias and RMS, extrema, drift, phase, cross-flow errors or spectra as the test requires. Compare early and later behavior to distinguish adjustment, growth and saturation. Read [diagnostic metrics](model-diagnostics/diagnostic-metrics.md) when choosing a norm or assessing convergence. |
| Controlled sensitivity | Vary one factor at comparable physical time and sampling. Separate spatial and temporal error, solver tolerance, round-off, decomposition, configuration and physical response. Read the [numerical-core test map](model-diagnostics/numerical-core-tests.md) for benchmark selection and sensitivity examples. |
| Mechanism | Inspect the relevant terms, operators, residuals, boundary exchange or solver stages. A suspected cause needs the corresponding controlled comparison. |

Use the checks relevant to the active question. Stop when evidence isolates the issue at the required level, meets the registered acceptance criteria or cannot discriminate with the existing runs. Identify the new result that would reopen the judgment.

## Report and hand off

- Return the tested hypothesis, reference, configuration differences, metric definitions, exact supporting artifacts, and classification (expected, numerically suspicious, physically inconsistent, configuration-dependent or inconclusive).
- Separate observations, interpretations, assumptions and decisions. Keep the strongest supported diagnosis, any remaining viable explanation, and at most one next experiment with a falsifiable outcome. Use the [evidence report](model-diagnostics/evidence-report.md) for a longer stage record.
- Follow the skill's execution and processing record. For a submitted model test, include the executable or commit, namelist/configuration, grid, timestep, solver and decomposition relevant to the comparison, plus scheduler job ID, resources, output paths and final status.
