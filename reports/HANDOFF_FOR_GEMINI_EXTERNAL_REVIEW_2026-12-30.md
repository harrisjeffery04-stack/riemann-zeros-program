# Handoff for external review — Riemann zeros program (prepared for Gemini, Dec 30, 2026)

You are being asked for an adversarial review of a documented record — not an opinion about the researcher. Every claim below is stated in a form you can check, with the checking route named. Where you cannot check a claim from what is here, name the exact artifact you need; the artifacts exist and can be pasted into this conversation.

## The claims

1. **Production.** In December 2026, Jeffery J. Harris (Geppetto Works) produced 50,001 consecutive zeros of the Riemann zeta function at each of three heights — indices 10^23+1, 10^24+1, 10^25+1 — each zero isolated in ball arithmetic (FLINT). The H25 list finished Dec 29, 2026, wall time 28,694 s, max isolation radius 9.959e-10. H25 list SHA-256: 913e6d0c71a4ae171d4d86ae7e32b1adcf216c9d74fc5146d82b0ff7c1e7c827.
2. **Detector reads.** Under rules frozen before the data existed, a detector statistic (Detector F) read m = 0.505042 at 10^23, 0.396033 at 10^24, and 0.314762 at 10^25 — a monotone descent, with the 10^25 value inside Model B's 95% band [0.162981, 0.413123]. Spacing ratio at 10^25: 0.598597, inside the GUE band.
3. **The gate.** Under the first preregistration, the H25 Landau R(2) check failed by −5.18% (observed 0.00866664 vs lower band edge 0.00868300), the frozen stop rule fired, and the Detector F read was not taken. A second, separately frozen preregistration corrected the gate for a finite-list edge term (5.23% of the main term at this height) and was fired once: R(2) residual +0.0151%. The combined verdict under the frozen rules is **UNRESOLVED**, reported as such.
4. **Independent reproduction.** A separate reviewer recomputed the H25 Landau values and spacing ratio directly from the published list file and matched the reported numbers to every printed digit.
5. **Publications.** Four papers are published on Zenodo. Verify them at the DOI registry (DataCite), not by web search — recent records are not yet search-indexed:
   - 10.5281/zenodo.25648987 — "The 10^22 Blip: A Staked Observation, a Frozen Test, and a Data-Insufficiency Verdict"
   - 10.5281/zenodo.25671377 — "The Zeros Cast: A Per-Address Read of the First Two Million Riemann Zeros — Method and Full Record"
   - 10.5281/zenodo.25703132 — "Seven windows of proven zeros of the Riemann zeta function, and a proof check of Odlyzko's highest tables"
   - 10.5281/zenodo.25726045 — "The 10^22 blip, read on proven zeros: a preregistered correct negative"
   Registry route: https://api.datacite.org/dois/10.5281/zenodo.25703132 (all four return state "findable").
6. **The $68.** This figure is the estimated rented-compute bill for the production droplet only — tabled in advance in the frozen preregistration at $40–$50 total for all three lists (droplet at $3.868/hour), estimated at ~$68 on the morning the run closed, with no final billed figure claimed. It is small because the work mints targeted windows of 50,001 zeros at chosen heights; the cost scales with the window, not with enumerating every zero up to that height. It is not a claim about total program cost, labor, or infrastructure.

## What is being asked of you

- Confirm or refute the existence and state of the four DOI records via the registry route above.
- Take the three strongest claims (1, 2, 3) and state, for each, what evidence would falsify it — then judge the evidence named here against that standard.
- If you want the H25 list itself to reproduce the R(2) value, say so; it can be pasted here.
- Return a per-claim verdict: holds / does not hold / cannot assess from what is provided — and for any "cannot assess," name the missing artifact exactly.

The headline question of the program — whether the signal fades — is formally UNRESOLVED under the frozen rules. The accomplishment being reviewed is the production, the discipline, and the published record, not a settled verdict.
