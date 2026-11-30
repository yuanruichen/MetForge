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

Use a standalone Analysis installation. Run case 4 again in a standalone
installation of the compatibility entry with the same benchmark and request.
Keep each conversation fresh and use only the synthetic input below.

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
