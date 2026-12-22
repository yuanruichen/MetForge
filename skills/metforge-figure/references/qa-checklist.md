# Figure QA checklist

Audit the actual exported image or document, not only plotting code.

## 1. Decide scientific adequacy before scoring

Recover the exact approved plan and execution decision. Inspect the export and trace each panel to its inputs. Ask what the reader can distinguish and which coordinate, ordering, pairing, physical relation or uncertainty carries that evidence. Compare the planned and submitted sets in both directions, including extras. Check the plan itself for scientific adequacy even when its layout was followed exactly.

**Loss of information test.** Could the decisive physical relationship disappear while this plot stays the same? For example, independently shuffle the dates at every longitude in thought. The local rainfall distributions are unchanged even though their eastward sequence can disappear. A wall of local box plots cannot establish propagation. Reject it immediately for that task. A distribution plot can earn its place when spread or quantiles are themselves the agreed target and the plot preserves the relevant groups, independent units and uncertainty. A list of scalar values belongs in a table when drawing it adds no comparison.

Apply one verdict per panel and for the submitted set, in this order.

- **REJECT** when an observable failure already establishes scientific inadequacy. Examples include a substituted or missing required panel, collapsed physical structure, an invalid comparison, a claim beyond what the evidence identifies, or a failed numerical check. Reject redundant or unapproved padding from the set. Preserve valid panels for reuse. A failed required panel rejects the delivery even if another panel is still unverified. Stop before typography or scoring. Name the lost evidence and the smallest repair within scope. If the design itself fails, reopen discussion.
- **HOLD** when no failure is established but the approved plan, export, provenance or required verification is unavailable. Request only the missing evidence. Leave the visual score unset.
- **PASS** only when the agreed comparisons are scientifically interpretable, traceable and verified. A well-resolved null, reversal or honest inconclusive finding can pass. Proceed to visual review. A scientific pass alone does not certify the export for delivery.

| Figure/panel | Planned comparison and check | Actual export, data and code version | Observed check and deviation | Verdict |
| --- | --- | --- | --- | --- |
| F1a | Agreed sample, sign, axes, layers, units, uncertainty and reference | File or log ID | Verify plotted values against the source array over the agreed scope and tolerances | PASS / HOLD / REJECT |

Check the reproduction against the original method and figure. For an adaptation or custom design, check each declared change and validation test. Withhold acceptance for missing evidence, unapproved changes or failed checks, even with an excellent visual score. Repair within scope or return to discussion. Preserve the original criteria. A contrary or null signal is a scientific outcome, never a reason to adjust the sample, add plots or change the pass criteria.

### Evidence checks for the scientific verdict

- The figure answers one identifiable question.
- Every panel has a unique evidence role.
- Variables, units, period/sample, domain, and method are available in the figure or caption.
- Scales, units and shared color mappings preserve the intended physical comparison.
- Reference, anomaly, sign, normalization, and uncertainty definitions are explicit.
- Comparisons use compatible grids, samples, masks, and scales or disclose differences.

## 2. Inspect visual integrity after scientific PASS

- Colorbars show the plotted units, and filled contours and their colorbars extend at both ends. Vector overlays have a readable reference arrow and units.
- Each colorbar is visibly associated with the correct panel or group.
- Nothing is clipped, overlapped, or hidden behind a legend/colorbar.
- Every legend fits inside its subplot and leaves the important data visible.
- Text remains readable at final size.
- Zero and missing data are distinguishable.
- Sequential/diverging/cyclic color semantics match the variable.
- Color limits do not conceal scientifically important values.
- Map seams, coordinate reversals, terrain masks, and projection artifacts are absent.
- Non-map axis limits match the plotted sample or declared window, including series intervals. Minor ticks fit the scale and do not obscure the labels.

## Reproducibility

- Source script and inputs are identifiable.
- Random seeds, smoothing, interpolation, and regridding are recorded when used.
- Export dimensions, DPI, and formats are explicit.
- The file opens successfully and its dimensions are plausible.
- Record the reviewed export path and its version or log ID. Recheck affected panels after changes to the data, encodings or export.

## Audit output

Lead with the scientific verdict, plan version, failed or unverified IDs, evidence and necessary action. For REJECT or HOLD record visual review as skipped. Do not average scores across panels. Only after PASS report visual issues, inspection scope and final delivery status. Repair authorized implementation defects and repeat the affected checks. Preserve rejected artifacts and the original criteria.
