# Riemann zeta zeros — proven lists at 10^23, 10^24, 10^25

**Jeffery J. Harris** · Geppetto Works (Ile Aje LLC) · ORCID [0009-0000-8726-2748](https://orcid.org/0009-0000-8726-2748)

This repository holds the public record of a preregistered computation program: windows of 50,001 consecutive zeros of the Riemann zeta function, each zero proven on the critical line by an isolating ball in ball arithmetic (FLINT), produced at indices 10^23+1, 10^24+1, and 10^25+1 in December 2026 — plus the earlier windows at 10^12 through 10^22, the detector code that reads them, the preregistrations that governed the reads, and the run reports, including the ones that came back negative.

## Published papers (Zenodo)

- 10.5281/zenodo.25648987 — "The 10^22 Blip: A Staked Observation, a Frozen Test, and a Data-Insufficiency Verdict"
- 10.5281/zenodo.25671377 — "The Zeros Cast: A Per-Address Read of the First Two Million Riemann Zeros — Method and Full Record"
- 10.5281/zenodo.25703132 — "Seven windows of proven zeros of the Riemann zeta function, and a proof check of Odlyzko's highest tables"
- 10.5281/zenodo.25726045 — "The 10^22 blip, read on proven zeros: a preregistered correct negative"
- 10.5281/zenodo.25854662 — "Proven zeros at index 10^23 + 1, 10^24 + 1 and 10^25 + 1, and their preregistered reads"

The fifth paper (the three-height program, H23–H25) was published on December 31, 2026, after its internal review gates cleared. Its full deposit — the production folder, both preregistrations' reads, the C4 checks, the precision erratum and the 60-digit number-variance tables, 111 files under a sha256 manifest — accompanies it on Zenodo.

## The headline record

- **Production.** 50,001 consecutive proven zeros at each of 10^23+1, 10^24+1, 10^25+1. The H25 list finished Dec 29, 2026 (wall time 28,694 s; maximum isolation radius 9.959e-10). Custody SHA-256: H23 `14684e7b13cf0906b1de7ab7f7a58e61acce8e7f1e2e3196caa91b426a62d3ea` · H24 `d1dad6f844758468c10f90bd10124e340b8617823a8ac5eca703a6eb142bd064` · H25 `913e6d0c71a4ae171d4d86ae7e32b1adcf216c9d74fc5146d82b0ff7c1e7c827`. The lists are in `data/`, one file per window, in the format: index | γ (20 decimal places) | radius.
- **Verification.** On Dec 30, 2026, the C4 corrected-Turing re-anchor (Amendment 01's patched bound, after Amberger's factor-of-2 result) was run on all three lists: **PASS — 27/27 blocks at H23, 29/29 at H24, 31/31 at H25**, matching the counts frozen in advance. Each list is thereby proven to begin at its stated index and to contain 50,001 consecutive zeros with none skipped. Before that run, the exact indices rested on the stock Turing count; the program's own draft disclosed that gap, and the run closed it. See `reports/C4_RESULTS_H23_H25_2026-12-30.md`.
- **Detector reads.** Under rules frozen before the reads, Detector F measured m = 0.505042 at 10^23, 0.396033 at 10^24, 0.314762 at 10^25 — a monotone descent, with the 10^25 value inside Model B's 95% band. Under the first preregistration, the H25 Landau R(2) gate failed by −5.18% and the frozen stop rule fired; a second, separately frozen preregistration corrected the gate for the finite-list edge term and the read was taken (R(2) residual +0.0151%).
- **Verdict.** The program's headline question — whether the signal fades — is formally **UNRESOLVED** under the frozen rules, and is reported as such. The anomaly search closed as a correct negative at every height.
- **Cost.** The three production lists were computed on a rented cloud droplet for an estimated ~$68 total (tabled in advance at $40–$50 in the frozen preregistration; no final billed figure is claimed). The C4 re-anchor cost an estimated $14.99.

## How this program works (the doctrine)

- **Preregister, then freeze, then fire once.** Every read is specified — statistic, gates, pass lines — and frozen with a hash before the data it judges exists. No retuning after a fire; scores stand.
- **Stop rules are honored.** When a frozen gate failed at H25, the read it guarded was not taken under that preregistration. The correction came as a new, separately frozen preregistration, disclosed as such.
- **Ablation standard.** Every run tests each piece of the instrument alone beside the full instrument on the same frozen data, plus nulls, with predicted scores written into the preregistration; the gap is logged as SYNERGY, CARRIED (naming the piece), or NO SIGNAL.
- **Controls at the conditions of the real data.** An instrument is never frozen with a known untested region; where a region is untested, verdicts there are capped at silence.
- **Verdicts are reported as they land** — passes, failures, invalid attempts, and unresolved outcomes alike, each labeled with the rule that produced it.

## Folder guide

- `papers/` — text versions of the published papers (the canonical versions are the Zenodo deposits above).
- `record/` — the governing documents: preregistrations, amendments, freeze records, the custody manifest, and the ablation ledger.
- `reports/` — run reports and statements: the C4 re-anchor results and droplet log, the phase-lock read, the number-variance addendum, the statement of accomplishment, and the external-review handoffs and response.
- `code/` — the software that supports the numbers: the ZC-1 read driver and converter, the double-back reader, the phase-coherence and number-variance runners and scorer, and the C4 patched FLINT source with its build and run scripts.
- `data/` — the zero lists: H23, H24, H25 (50,001 consecutive proven zeros each) and the seven earlier windows L12, L14, L16, L18, L20, H21, H22.

## A note on the descriptive reads

The phase-lock read (`reports/REPORT_PHASE_LOCK_H23_H24_H25_2026-12-30.md`) and the number-variance addendum (`reports/ADDENDUM_NUMBER_VARIANCE_RESULTS_2026-12-30.md`) are descriptive reads run alongside the frozen program. They do not move the combined verdict, which remains UNRESOLVED.
