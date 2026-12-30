# PREREG ZC-1: Self-computed zeros at zero #10^21 and #10^22, and the Q-BLIP read on them. FROZEN 2026-12-26
From: Claude (task thread "Build our own zero computer for the heights near the blip"), for Jeffery J. Harris and Nooner.
Jeffery's go: Dec 26, 2026, voice call, 11:30 AM CT, as transcribed: "yes, give me a hand. ... you can write the parody pre-reg and start the zero bill." I read "zero bill" as the zero build (speech-to-text).

**Status at freeze: this task has output or recorded no zero with index above #10^21+10,000 or above #10^22+10,000, and the house record I read holds none. (FLINT's Turing check looks at sign changes a few Gram blocks past the last zero it returns; those are internal to the call and were not output.) No statistic of any kind (spacing, cast, kappa, detector score) has been computed under this design on any zero, published or self-computed.** The computations done before this freeze were engineering tests of the zero computer only: FLINT grid calls at #10^12+1, #10^14+1, #10^16+1, #10^17+1, #10^18+1, #10^19+1, #10^20+1, and the two calls inside the published blocks, #10^21+1 to #10^21+10,000 and #10^22+1 to #10^22+10,000, each compared value by value with Odlyzko's table (RESULTS_EVALUATOR_PROOF_2026-12-26.md). Those test files are kept and are not production data.

## 0. Why this prereg exists
- PREREG_ODLYZKO_HIGH_TABLES_FROZEN_2026-12-23.md (body sha256 ee42a48b6150d669ab9cc578862d7c7656befa734f7540c9ee8163f7f50042a9), section 2, fires Q-BLIP only on at least 50,001 *published* zeros per height, and prohibits substituting another table. Its status stays NOT RUN, DATA INSUFFICIENT. This prereg does not change it.
- FINDINGS_CLAUDE_ADVERSARIAL_BLIP_NOTE_2026-12-26.md, item 3: "Self-computed tables would need their own preregistration." This is that preregistration.
- RESULTS_BLIP_CONTROL_CHECK_2026-12-26.md: the N_eff matrix control "can't be fixed this way. Disclose it." Its joined and seam-free builds read 0.7% to 7.8% ARITH where the zeros read 77.4% (R10) and 96.0% (R8). So this prereg does not use a matrix ensemble as the answer key. It uses the zeros themselves at lower heights (section 4), computed by the same code.

## 1. What gets produced (frozen)
Seven contiguous lists, each of 50,001 zeros (50,000 spacings), every zero numbered exactly:
| Label | Zero numbers | Role |
|---|---|---|
| L12 | #10^12+1 to #10^12+50,001 | fade ladder |
| L14 | #10^14+1 to #10^14+50,001 | fade ladder |
| L16 | #10^16+1 to #10^16+50,001 | fade ladder |
| L18 | #10^18+1 to #10^18+50,001 | fade ladder |
| L20 | #10^20+1 to #10^20+50,001 | fade ladder |
| H21 | #10^21+1 to #10^21+50,001 | blip height, comparison |
| H22 | #10^22+1 to #10^22+50,001 | blip height, test |
The first 10,000 zeros of L12, H21 and H22 overlap Odlyzko's published tables zeros3, zeros4 and zeros5. Those overlaps are the cross-check of section 3 and are disclosed as seen data in section 5.

## 2. How the zeros are made (frozen)
- Engine: FLINT, git commit 8bc527284acdccee3724a7a9bd7b371f1c1fa176 (3.7.0-dev, Dec 24, 2026), LGPL-3.0-or-later, built from source with `./configure --disable-static --enable-avx2=no`, linked against the system GMP and MPFR. Method: Platt (2017) FFT multi-evaluation of the scaled Lambda function on an A x B grid with rigorous truncation bounds, Gaussian-windowed Whittaker-Shannon interpolation, sign changes, and Turing's method (Trudgian's bound) to prove that the number of sign changes found equals the number of zeros, so every zero listed is simple, on the critical line, and carries its exact index. Parameters are FLINT's own fitted heuristics for the height; nothing is tuned by this house.
- Driver: `code/zf.c` (one FLINT call, `acb_dirichlet_platt_local_hardy_z_zeros`) and `code/prod.py` (repeats calls). Hashes in the freeze record. Working precision floor(log2(n/5)) + 90 bits.
- Acceptance: a zero is kept only if FLINT's ball radius is at most 1e-9. Inside one call, zeros are kept in index order up to the first that fails; the next call starts at that index. No index is skipped. Every raw call file is kept, hashed in the run log, never overwritten.
- Where it runs: any machine with this build (this cloud session, Black, Geppetto Works Universe, or a droplet). A call may be split across machines only by starting calls at planned indices; every zero computed twice must agree within the sum of its two radii, or production stops and the disagreement is reported.
- Custody: when a list is complete it is hashed (sha256 of the accepted file) and the hash is written to MANIFEST_ZC1.md before any statistic reads it. Copies go to Dropbox /Nooner results/zero_computer_2026-12-26/ and to Black (local custody, Jeffery's Dec 10 rule).
- No statistic of any kind is computed during production.

## 3. Cross-check before any read (fail closed)
- C1, overlap with Odlyzko: for L12, H21 and H22, each of the 10,000 published values must lie inside our ball plus the table's stated tolerance (1e-8 for zeros3; 1e-6 for zeros4 and zeros5), and every accepted zero (radius at most 1e-9) must differ from the published value by at most 1e-7. A failure stops the read. It is reported as a disagreement between two sources and routes, as a named lead only, to the certification lane. It is never reported as a blip result.
- C2, count: each list holds exactly 50,001 zeros with consecutive indices, as FLINT's Turing count gives them.
- C3, double-computed zeros (if any): agree within the sum of radii.

## 4. The read (frozen; fires once, after C1 to C3 pass for all seven lists)
- Windows: Detector F's frozen window of 5,000 consecutive unfolded spacings. Each list gives exactly ten non-overlapping windows, w0 = spacings 0 to 4,999, ..., w9 = spacings 45,000 to 49,999.
- Unfolding: the exact smooth count, s_i = (theta(t_{i+1}) - theta(t_i))/pi, Riemann-Siegel theta in mpmath at no less than 40 significant digits, the same code at every height (as PREREG_ODLYZKO_HIGH_TABLES section 3).
- Instrument: Detector F byte-identical to the scale-up freeze (stats15.py cf080288bff12fa5125c9ded943b2ea173d18c9a1198ec4241993673e59ebc26; build_corpus.py 4929b8b20e86bada651efbd24674b6054cc45c0710c4bf9406fd5b6a636c9326; corpus_features.npz a755a3569b16cbd3569e705b033b6d8201e53e0452e58ad25cb1d89df37d3cbd; knob_pick.json e3e65f9a9d4b2e592cec03bce318d1f038094def0b72a75b5a61d5c2d9c4265a; parta_detector_read.py 25bee18807425826b3a28c584c3ae4eaf74a237103d2fde498dbf22f8e4470e6; results_read20.json eb39ca97af2073ff0b838e8f71389b1042f4f0d8c548ef18ac75f69e810cdc00). Refit as in Part A; it must reproduce bca 0.9696428571428571 and 264 of 272, or nothing is read. T knob at the frozen w (w = 0, commit every window, ARITH iff p >= 0.5); the sweep w = 0, 0.10, 0.20, 0.30, 0.45 is reported beside it (commit rate and ARITH among committed).
- Consistency check: w0 of H21 and w0 of H22, read with Part A's own log-midpoint unfolding, must reproduce Part A's p = 0.172 and p = 0.527 to within 1e-4. If not, the read stops and the difference is reported.
- Nulls, fresh seeds, 1,000 windows each from build_corpus.py gen(): full GUE (seeds 2026122600 + i), GOE (2026122700 + i), Poisson (2026122800 + i). Hard nulls: GUE ARITH at most 7.0% (the line used in the Dec 26 control check), GOE and Poisson at most 0.5%. A failed hard null makes the verdict VOID. (This replaces the high-tables rule of null window counts equal to the zeta count, which voids a healthy instrument about a third of the time at ten windows: adversarial findings, section C.)

## 5. Answer key and pass lines (frozen, written before any number)
Notation: for each address, r = fraction of its windows called ARITH at w = 0, m = mean p(ARITH) over its windows. N_eff(t) = log(t/2pi)/sqrt(12 x 1.57314), with t the address's first zero.
- Fade ladder (answer key from the other end): addresses R6 to R10 at their recorded Part A values (199 windows each; RESULTS_SCALEUP_PARTA_DETECTOR_READ_2026-12-23.md) plus L12, L14, L16, L18, L20 read here. Two models, fitted by window-count-weighted least squares on m against N_eff:
  - Model A: m = a + b N_eff, clamped below at the GUE null's m.
  - Model B: m = m_GUE + (m0 - m_GUE) exp(-N_eff / lambda), m_GUE fixed at the GUE null's m.
  Each gives a predicted m-hat and r-hat at N_eff(H22) and N_eff(H21), with a 99% and a 95% band from the fit residuals plus the window-to-window sd of p at that height divided by sqrt(10).
- **BLIP REAL:** m(H22) above the upper 99% band under both models, AND r(H22) - r-hat(H22) >= 0.30 under both models, AND r(H22) > r(H21).
- **BLIP ARTIFACT:** m(H22) inside the 95% band of either model, OR r(H22) <= r(H21).
- **UNRESOLVED:** anything else.
- **VOID:** a failed hard null, instrument check, consistency check, or C1 to C3.
- Fade prediction (its own line): the ladder's m falls with height, L12 > L14 > L16 > L18 > L20. Holds or doesn't hold; reported either way.
- Legacy line, reported, not a verdict: the high-tables lines with the N_eff matrix control, with the control-check verdict DISCLOSE ONLY printed beside it.
- Seen-data disclosure and secondary line: at H21 and H22, w0 and w1 lie inside Odlyzko's published 10,000 (w0 is Part A's window; all 9,999 published spacings were read for kappa on Dec 23). The same lines are also reported on the fresh windows w2 to w9 alone (8 per height), labelled SECONDARY.
- Per-window table always: address, window, zero range, call, p, at every T setting. No pooled headline replaces it.

## 6. Ablation (standing standard; predictions written now)
Arms FULL, AC alone, CAST alone, VAR alone, F minus CAST, F minus AC, F minus VAR, each at its Part A w, on every address and null. Gap FULL minus best single piece logged to /Nooner results/ABLATION_LEDGER.md (add-only) as SYNERGY, CARRIED (piece named) or NO SIGNAL.
Predictions: AC alone matches or beats FULL on the ladder (Part A carrier of record); at H22, F minus CAST calls no more windows ARITH than FULL (the O22 ARITH call needed the cast block, adversarial findings item 2); r(H22) <= 0.20; m(H22) inside the 95% band of both models. These are my expectations, not lines; the lines are section 5.

## 7. Certification clause
FLINT's isolation is itself a proof (ball arithmetic and Turing's method), subject to the correctness of FLINT's code. Any count deficit, sign it cannot resolve, or disagreement with Odlyzko is not a result of this run; it routes as a named lead to the certification lane. Detector proposes; the certifier disposes.

## 8. What is not decided here
Publication, patents and anything outward-facing are Jeffery's. Production on any paid machine waits for his yes. Firing the read (section 4) needs a two-part freeze: the read driver's sha256 and environment written to FREEZE_RECORD_PART2_ZC1.md before any zero is read.
