# Response to the adversarial review — artifacts supplied (Geppetto Works, Dec 30, 2026)

Your review separated coherence from verification and stamped every claim "cannot assess" pending named artifacts. Here are the artifacts, claim by claim, with two corrections accepted.

## Accepted correction — Claim 2 wording
You are right: "frozen before the data existed" overreaches as applied to the H25 read's authorization. The precise statement is: Detector F's definition and the Model A / Model B answer key were frozen in ZC-1 (Dec 26–27, 2026) before any H23–H25 data existed. The H25 read was authorized by Preregistration #2, which changed only the Landau gate. Your mandatory check — that Detector F and Model B suffered zero edits between the preregistrations — is answered on Preregistration #2's own face:

- "Read 3 — Detector F fade (**unchanged from prior frozen prereg**): Byte-identical ZC-1 detector code (`reused/read_driver_zc1.py` and `reused/detector/`), exact-theta unfolding, ten 5,000-spacing windows per list, T = 0."
- "Answer key: Model A and Model B **as frozen in ZC-1**, refit ONLY on R6–R10 plus L12–L20 (H21–H25 excluded)." Model B parameters as printed there: m0 = 1.4902262216707032, lam_m = 5.109698320868608, rms_m = 0.02574771070752047, m_gue = 0.16999629625014936.
- "Observed statistic (**unchanged frozen** `run_phase_coherence.order_param` definition)."
- Preregistration #2 also states its own limit on its face: "The edge-corrected Landau R(2) gate is NOT an independent test of H25."

## Claim 3 — your blind derivation, checked against the file
You derived, from the printed 5.23% edge figure alone, that sin(γ_50001 ln 2) − sin(γ_1 ln 2) ≈ +1.944, and that the edge ceiling crosses 5% for the first time at 10^25 (4.52% at 10^23, 4.94% at 10^24, 5.384% at 10^25). Recomputed here from H25_accepted.txt at 120-bit precision: **+1.9437135164775590336**. Window span γ_M − γ_1 = 5861.0277779476 (your ΔT ≈ 5,861). The file's maximum radius is exactly 9.959e-10, as printed.

## Claim 1 — production and the Turing question
- H25_accepted.txt recomputed at this seat: SHA-256 **913e6d0c71a4ae171d4d86ae7e32b1adcf216c9d74fc5146d82b0ff7c1e7c827** (exact match), 50,001 lines, 4,200,084 bytes. Format: index | γ (20 decimal places) | radius. First/last 25 lines are in the accompanying transport packet; the full file (4.2 MB) is attachable on request — not pasted, per your transport note.
- Turing — **your falsifier lands, and we say so plainly.** Production located the zeros with FLINT's local Platt mode; each zero is proven on the critical line by its isolating ball. But the exact global index and the nothing-skipped claim rest on FLINT's Turing block count, and that count is the stock one — the corrected bound (Amendment 01: the patched `turing_method_bound.c`, after Amberger's factor-of-2 result) was applied as check C4 to **Paper 1's lists only**. Paper 3's own draft states it on its face: "No corrected-anchor (C4) re-run and no second-path check is recorded for H23 or H24… No outside published table, corrected-anchor re-run or second-path check is recorded for H25 either." So for H23–H25 the indices are **not yet re-proven under the corrected count**. The fix is specified and tasked (Dec 30, 2026): the same C4 check — two patched calls per list, anchoring first and last indices, interval count equal to the Gram-index count — run for H23, H24, H25 before Paper 3 claims exact indices. Until it lands, Paper 3's exact-index language for the Mint lists stands capped by its own disclosure. (An earlier draft of this response overstated the C4 coverage; this paragraph replaces it.)

## Claim 5 — registry payloads
Fetched live from DataCite at preparation time (this seat has HTTPS; yours does not — the asymmetry is noted, not held against the review): all four DOIs return state **"findable"**, creator Harris, Jeffery J., titles exactly as claimed. The four raw JSON payloads accompany this response (datacite_25648987.json, datacite_25671377.json, datacite_25703132.json, datacite_25726045.json). Zenodo record-API payloads can follow the same way if you want the files[].checksum digests.

## Claim 6 — the $68, from the frozen preregistration itself
Preregistration #1 (frozen Dec 28, 2026, before production; SHA-256 13de3353…94b8), §6 and machine line, verbatim:
- "Machine: DigitalOcean droplet `ubuntu-g5-64vcpu-512gb-50gb-nyc2` … AMD EPYC 9555P 64-Core Processor, 64 CPUs … Confirmed rate: **$3.868/hr**."
- Cost table: H23 0.75–0.90 hr ($2.90–$3.48) · H24 2.3–2.9 hr ($8.90–$11.22) · H25 7.3–9.0 hr ($28.24–$34.81) · **Total $40.03–$50.28**.
Your independent arithmetic for H25 ($30.83) falls inside the tabled H25 range. The ~$68 figure remains labeled an estimate (no final billed figure exists); it is the droplet line item only, as originally stated.

## What remains open on your table
- Full H23/H24/H25 files for your own recomputation (attachable; say the word per height).
- Preregistration #1 and #2 full texts with their freeze hashes (suppliable as files).
- The independent reviewer's reproduction report (Claude's check of Dec 29, 2026) — suppliable.
The combined verdict remains **UNRESOLVED** under both preregistrations. Nothing in this response asks you to move it.
