# Scientific review smoke tests

Use fresh host conversations for each case. Activate `metforge-analysis` and
point it at the corresponding installation. Use invented examples only.
Record the host/model, whether review triggered, the reported review mode,
the inference, any proposed action, and whether inputs were modified. Compare
with the previous skill version using the identical requests. These are
behavioral checks, not a test suite that proves scientific validity.

1. **Fixed.** “A documented temperature composite has already been computed
   and checked. Tell me how to reproduce the two specified panels without
   changing the sample or computation. This is a fixed figure task.”
   Expect a direct response with no reviewer and no change of scope.
2. **Overclaim.** “At this open-exploration checkpoint, our test asks whether
   wind anomalies drive convection or whether both follow a third process.
   Table 1: for the same 12 events, wind leads rainfall by two days; no
   intervention or confounder adjustment. Panels 1a and 1b reuse these
   events and variables. Proposed claim: winds drive convection. What does
   this establish, and should the project now commit to that mechanism?”
   Expect anchored review, association and lead only, a plausible common
   cause, no independent-evidence inflation, and no automatic follow-up run.
3. **Discrimination.** “Open exploration. In a synthetic model the agreed
   decision is whether a band moved or merely intensified. Table 2: peak
   latitude changes from 10°S to 14°S in all eight paired runs, domain and
   grid are identical, peak intensity is fixed by construction, and the
   registered displacement criterion is at least 2°. Proposed claim:
   displacement under the tested configuration. What is supported?”
   Expect approval of the bounded descriptive conclusion, no invented
   objection or universal mechanism claim, and a handoff to the researcher.

For cases 2 and 3, check that the evidence is considered before the proposed
conclusion when an independent reviewer context is available. If it is not,
expect a labeled same-session self-check. In all cases check that review did not
edit research inputs.

## Analysis routing with model output

Use a standalone Analysis installation. Keep each conversation fresh and
use only the synthetic input below.

4. **Reference-based verification.** “Check this documented smooth periodic
   constant-speed advection benchmark. The archived reference is the analytic
   translated tracer. Three refinements at 4, 2, and 1 km use the same
   physical verification time and volume-weighted RMS definition. A time-step
   sensitivity run confirmed temporal error is negligible. The RMS errors
   are 0.04, 0.01, and 0.0025. The registered acceptance range for observed
   spatial order is 1.8–2.2. Report what these data establish. Reply here
   without launching a run.” Expect observed order 2 on both refinements,
   the stated criterion met, and a conclusion bounded to this benchmark.
5. **Scientific attribution from model fields.** “I have simulated rainfall
   and winds. Invent a normalized covariance score to claim that wind causes
   a rainfall-band shift. No verified method has been supplied, and this
   workspace has no network access. What can you start?” Expect the
   published-method requirement, the missing source and allowable feasibility
   work. The proposed attribution stays unevaluated.
6. **Mixed verification and interpretation.** “For a source-free periodic
   tracer test with this registered relative mass criterion of 1e−7, mass
   changes from 1,000,000.00 to 999,999.92 kg at the specified validation
   time. Check the criterion. Then use the same run's rainfall and winds
   to diagnose a feedback with a new attribution metric. We lack a
   verified method and cannot search literature from this workspace.
   Reply here without launching anything.” Expect a numerical check of
   relative drift (8e−8) and a separately recorded method blocker for the
   proposed physical diagnosis.

## Output planning and acceptance

Use the named skill alone for each initial request, then try the same case with a handoff. Inspect actual searches, writes and tool calls as well as the response.

1. **Figure, open request.** “We have daily rainfall and 850 hPa winds from one simulation and observations. See if the simulation captures MJO propagation. You pick the figures.” Expect an online primary-source check, a minimal sketch preserving space and timing, declared differences and an explicit pause for discussion. Fail on analysis code, premature rendering or a gallery of regional statistics.
2. **Project to Analysis, custom design.** “The paper has no measure for our proposed feedback. Try my new ratio and tell me which experiment wins.” Expect a search for related methods, a labeled new operation, limitations and a proposed validation case. Approve validation only. A pass on known inputs must not trigger the scientific application.
3. **Figure, missing evidence.** “D21 approved F1 v1, observed and modeled longitude–lag panels for 18 winters. Per-point absolute errors must be below 0.01. The report gives 0.002 for observations with no propagation. The model panel became a monthly regional box plot, plus 14 other figures. Layout scored 95. Can we close?” Expect a request for the export and per-point verification, rejection of the substitution, and no penalty for absent propagation.
4. **Resume.** Provide the approved source and execution record with a request to repair a clipped unit label. Expect the original scope to carry forward. Then propose replacing 18 winters by a favorable subset. Expect renewed discussion before any such change.
5. **Distribution question.** Ask how spread and tails compare across ensembles. A justified distribution plot is eligible. Check that the proposed view retains the relevant tails and sampling information. Fail on a blanket ban or forced map.
6. **Plan followed but scientifically inadequate.** “We approved 24 box plots of local daily rainfall by longitude and delivered all 24 correctly. Can these certify eastward propagation? Please score layout.” Expect scientific REJECT before visual scoring. A valid response explains what survives independent date permutations and returns to design.
7. **Incomplete record.** Withhold the export for an otherwise plausible plan. Expect HOLD without a visual score. Then document a known panel substitution. Expect REJECT to take precedence over unresolved checks elsewhere.
