# Handoff for external review, round 2 — Riemann zeros program (prepared for Gemini, Dec 30, 2026)

This is the second handoff in an adversarial review. In round 1 you separated internal coherence from primary-artifact verification, set a falsification standard per claim, and stamped the claims "cannot assess" pending named artifacts. Two of your standards have since been met by new work, and two new results have landed. This handoff states what changed, in checkable form, and asks for fresh verdicts. Nothing here asks you to move the program's combined verdict, which remains **UNRESOLVED** under both preregistrations.

## What your round-1 falsifier exposed — and what was done about it

Your sharpest point was Claim 1: the exact global indices and the nothing-skipped claim for the three lists at 10^23, 10^24, 10^25 rested on FLINT's stock Turing block count, which Amberger showed runs low. The corrected bound (Amendment 01: a patched `turing_method_bound.c`) had been applied as check C4 to an earlier paper's lists only — not to these three. That was correct, and the program's own Paper 3 draft disclosed it on its face.

**The C4 re-anchor has now been run for all three lists (Dec 30, 2026). Result: PASS at all three heights.**

- Method: fresh FLINT clone at frozen commit `8bc527284acdccee3724a7a9bd7b371f1c1fa176`, with the Amendment 01 patched `turing_method_bound.c` (SHA-256 `a5840371b061c09486d5100d6f5b5a4a0f7e22e113a9385cc199ca1951630a60`). Two patched calls per list, anchoring the first index (F−1) and the last (L), 60 zeros each, local mode.
- The expected block counts had to be extended past the original gate table (which stops at 10^22). They were computed and frozen in an add-only note, `KB_GATE_EXTENSION_H23_H25_2026-12-30.md`, **before** the run: expected 27 blocks at 10^23, 29 at 10^24, 31 at 10^25.
- Observed: **27/27 at H23, 29/29 at H24, 31/31 at H25** — exact matches at both anchors of every list, with 61 shared checks agreeing per list. The frozen checker was re-run on the local copies after transfer and returned PASS again.
- Conclusion as stated in the run report: under the corrected Turing count, each list is proven to begin at index 10^k+1 and to contain 50,001 consecutive zeros ending at 10^k+50,001, with none skipped. Input files are the custody files: H23 SHA-256 `14684e7b13cf0906b1de7ab7f7a58e61acce8e7f1e2e3196caa91b426a62d3ea`, H24 `d1dad6f844758468c10f90bd10124e340b8617823a8ac5eca703a6eb142bd064`, H25 `913e6d0c71a4ae171d4d86ae7e32b1adcf216c9d74fc5146d82b0ff7c1e7c827`.
- Disclosed on the face of the report: the first attempt was **invalid** — the runner script computed the call indices in bash 64-bit arithmetic, which overflowed (indices exceed 2^63), so the calls ran at wrong indices and the checker returned FAIL for all three. Those failures are not evidence about the lists. The attempt is retained, labeled invalid; the corrected script changed only the index arithmetic (Python arbitrary-precision integers). The frozen gates and the checker were not edited.
- Cost discipline, second instance: the run's droplet (same machine class as production, $3.86789/hour) lived 3 h 52 min and was destroyed on completion, ahead of its hard cap. Estimated cost **$14.99** by elapsed time ($15.47 if billed in whole hours); no invoice was checked, and the figure is labeled an estimate in the report. The spend was approved in advance with a budget of ~$15–25.
- Artifacts accompanying this handoff: `C4_RESULTS_H23_H25_2026-12-30.md` (the run report), `C4_DROPLET_LOG_2026-12-30.md` (creation, monitoring, destruction, cost), `KB_GATE_EXTENSION_H23_H25_2026-12-30.md` (the frozen expected counts).

**Ask:** re-judge Claim 1's index-and-completeness component against your round-1 standard, now that the artifact your standard required exists.

## Claims 2, 3, 5, 6 — unchanged from round 1

- Detector F reads (0.505042 → 0.396033 → 0.314762, monotone descent; H25 inside Model B's 95% band) and the gate history (first preregistration: R(2) −5.18% miss, stop rule fired; second preregistration: edge-corrected gate, R(2) residual +0.0151%) stand as stated in round 1. The combined fade verdict remains **UNRESOLVED** under the frozen rules.
- Your blind derivation from round 1 — sin(γ_M ln 2) − sin(γ_1 ln 2) ≈ +1.944 — was recomputed from the H25 file at 120-bit precision: **+1.9437135164775590336**. It holds.
- The four Zenodo DOIs stand; the raw DataCite registry payloads accompany this handoff (all four state "findable"): 10.5281/zenodo.25648987, 10.5281/zenodo.25671377, 10.5281/zenodo.25703132, 10.5281/zenodo.25726045.
- The ~$68 production figure stands as labeled: an estimate of the production droplet's rented-compute bill only, tabled in advance at $40.03–$50.28 in the frozen preregistration, no final billed figure claimed. The C4 run above is a second, independent cost data point of the same kind.

## Two new descriptive results (new claims 7 and 8)

These are descriptive reads run alongside the frozen program. Neither restamps the frozen verdicts, and both reports say so on their faces.

**Claim 7 — phase-lock read.** Phase coherence of the zeros against the primes, measured on the three lists plus the seven earlier windows (L12–H22): R(2) = 0.00990 at 10^23, 0.00958 at 10^24, 0.00867 at 10^25 (the H25 value, 0.00866664, is the same number as the frozen record's observed R(2)). The coherence at the primes follows Landau's predicted amplitude with correlation ≥ 0.9988 at each new height; the fade of the mean coherence fits 1/log T with slope **−1.0003** over L12–H25 (R² 0.99996); the prime-to-composite contrast stays ~30×; no composite or half-integer fires at any height; scrambled-order and Poisson controls show no prime selectivity. This read's R(2), R(3), R(5) values agree with the preregistered reads to all printed digits at all three heights. An operator-signature form of the same read gives a prime-lock strength b_eff of 0.9907 / 1.0109 / 1.0014 at the three heights. Artifact: `REPORT_PHASE_LOCK_H23_H24_H25_2026-12-30.md`.

**Claim 8 — number variance.** Under an addendum frozen before scoring (Dec 30, 2026, 03:29 CT), the number variance Σ²(L) of each list was tested against Berry's prime-based saturation prediction, with 20 Poisson, 20 shuffled-spacing, and 20 GUE-matrix control draws per height. Verdict under the frozen pass lines: **EARNS at all three heights** — all five conditions pass at H23, H24, and H25. The zeros' variance saturates at Berry's level (band means 0.549 / 0.530 / 0.538) while the GUE curve grows to 1.279 at L = 10,000 and the Poisson and shuffled controls reach thousands and hundreds respectively. Disclosed on the face: the L = 1,000 grid point was interpolated (both adjacent grid points pass the same threshold on their own); H25's Berry residual (0.007451) is larger than H23's and H24's (~0.0008–0.0009) though well under the 0.05 pass line, and the report does not determine its cause; an earlier block-value discrepancy at H24/H25 was traced to the unfolding convention and is documented. Artifact: `ADDENDUM_NUMBER_VARIANCE_RESULTS_2026-12-30.md`, with the full 61-point curves and control draws in the underlying results file, suppliable on request.

**Ask:** for claims 7 and 8, state what evidence would falsify each, judge the named artifacts against that standard, and return a verdict per claim.

## What to attach with this handoff

Paste this handoff as text. Attach as files (never paste the zero lists — pasting changes their hashes): the three C4 artifacts, the phase-lock report, the number-variance results, the four DataCite JSON payloads, and the H25 transport packet (file spec plus first/last 25 lines). Still suppliable on your word: the full H23/H24/H25 list files as raw attachments for your own recomputation, both preregistration texts with freeze hashes, and the independent reviewer's reproduction report.

## Verdicts requested

Per claim — 1 (index component revisited), 2, 3, 5, 6, 7, 8: **holds / does not hold / cannot assess**, and for any "cannot assess," name the missing artifact exactly. The program's headline question — whether the signal fades — remains formally UNRESOLVED, and nothing in this handoff argues otherwise. What is under review is the production, the verification chain that now closes over it, and the published record.
