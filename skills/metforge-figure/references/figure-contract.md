# Figure contract

Copy the [figure contract template](../assets/figure-contract.yaml) or use the same fields in the project record before substantial plotting. Infer fields that the task already specifies. Record which panel groups have a meaningful common color scale. Use the [plot templates reference](plot-templates.md) for layout detail and the [QA checklist](qa-checklist.md) to audit the resulting export.

## Discuss a sketch before implementation

Search online for the phenomenon and diagnostic. Open the original figure, caption and methods. Record the query, authors, year, stable link, panel and method locator. Check project precedents too. If access fails, name the gap and keep the design pending. An unverified lead cannot establish a reproduction.

Classify each design as a **reproduction** (same target and protocol), **adaptation** (state every change and its effect on comparison), or **custom analysis** (explain the nearest precedents, new step, physical motivation, assumptions, independent check and limits). Borrowing a layout does not validate a diagnostic. Discuss a new method and its validation separately before using it.

Present a short text sketch with figure count, panel order, axes and units, sample, baseline, encodings, common scales, uncertainty, cost and stopping condition. State what different outcomes would look like and what each permits. One panel earns its place by changing a judgment. Keep exact scalar values in a table. Use a box plot when the scientific question concerns a distribution and it retains the relevant comparison. Avoid galleries of summaries that discard the very structure being tested.

Ask the researcher to approve the comparison and execution. Keep a versioned copy or a precise conversation reference. No analysis code, pilots or plots while pending. Resume the same approved version without repeated approval. Discuss material changes including added panels before proceeding.

### Worked discussion example — draft only

**Question.** Does a model capture a moving rain signal or mainly a stationary fluctuation? Regional quartiles erase the longitude and timing needed to tell.

**Precedent.** A search for MJO propagation and Hovmöller diagnostics leads to [Lan, Hsu and Tseng (2024), Fig. 2 and accompanying analysis](https://gmd.copernicus.org/articles/17/3897/2024/). They correlate filtered precipitation and low-level zonal wind with precipitation over an Indian Ocean reference area. This draft adapts their comparison to one candidate model. The text and caption support the sketch. Visual checks against the original image remain pending.

**Sketch.** One row, (a) observational reference, (b) candidate simulation. Longitude (degrees east) runs right, lag (days) upwards, positive when the local field follows the reference. Shade rain correlations and contour 850 hPa zonal wind correlations, both dimensionless. Use one zero-centered scale. Preserve the 20–100 day band, 10°S–10°N field average and 75–100°E, 10°S–5°N rain reference. Specify products, common period, filter edges, lag range and uncertainty treatment before approval.

**Decision.** An eastward displacement with increasing lag would differ from a maximum fixed in longitude. A weak or fragmented ridge may leave the comparison unresolved. Check the lag sign with a known delay, common sampling, and plotted values at selected coordinates against the arrays. A stationary signal can pass all checks. Neither pattern alone identifies a forcing mechanism.

**Discussion.** Is the target the movement of the rain envelope or its phase relative to the wind? The latter requires an explicit phase measure. Settle that choice and the remaining settings, estimate cost, then request approval. No event gallery or extra diagnostics are assumed.

## Evidence hierarchy

While drafting, ask what the reader would lose if each panel disappeared. Remove redundant panels before approval. If an agreed panel proves redundant, flag it for discussion before changing the set.

Common atmospheric evidence roles include:

- establish climatology or reference state
- locate a signed response or error
- reveal propagation, tilt, or vertical structure
- quantify amplitude, phase, scale, or uncertainty
- test sensitivity to resolution, timestep, domain, decomposition, or method
- connect a spatial pattern to a budget or mechanism

## Comparison contract

Before comparing panels, decide whether they share:

- grid and effective resolution
- area weighting
- time sampling and sample count
- anomaly/reference definition
- smoothing or filtering
- color normalization
- masking and significance rules

If they do not, make the mismatch visible in labels or captions instead of implying direct equivalence.
