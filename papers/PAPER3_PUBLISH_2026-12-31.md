# Proven zeros at index 10²³ + 1, 10²⁴ + 1 and 10²⁵ + 1, and their preregistered reads

**Jeffery J. Harris** (Geppetto Works)
Preprint v1, December 31, 2026. Companion to "Seven windows of proven zeros of the Riemann zeta function, and a proof check of Odlyzko's highest tables" (Paper 1, DOI 10.5281/zenodo.25703132) and "The 10²² blip, read on proven zeros: a preregistered correct negative" (Paper 2, DOI 10.5281/zenodo.25726045).

> **STATUS.** H23, H24 and H25 finished computing. H25 finished at 5:20:01 AM CT, December 29, 2026 (precision 170, wall time 28,694 seconds). H23 and H24 completed all four reads. Under the first preregistration, H25 passed Reader 2 and failed Landau R(2), so its remaining preregistered reads were not run. H25's Detector F and spacing ratio were later read once, under a second, separate preregistration (PREREG_EDGE_CORRECTED_LANDAU_2026-12-29.md, sha256 419d6ba1…1829) frozen at 11:42:52 AM CT on December 29, 2026, after the H25 Landau numbers were known. Under that second preregistration, H25's Detector F mean is m = 0.314762, inside Model B's 95% band [0.162981, 0.413123], and its spacing ratio is <r> = 0.598597, inside the same-size GUE band [0.597089, 0.602343]. The combined verdict is **UNRESOLVED** under both preregistrations. This preprint is published with the deposit described in section 11 (DOI: 10.5281/zenodo.25854662).

## Abstract
Under a preregistration frozen on December 28, 2026, before any of its production zeros existed, we computed lists of zeros of the Riemann zeta function at three index anchors: H23, H24 and H25. Each list is 50,001 consecutive zeros at index 10^k + 1, each isolated in ball arithmetic, k = 23, 24, 25, with ball radius at most 1e-9 on every kept zero. H23 (largest kept radius 9.237e-10) and H24 (largest kept radius 9.575e-10) are complete and in custody; H25 is complete and verified in local and Black custody (all 49 H25 files uploaded to Dropbox /Nooner results/zero_computer_2026-12-26/ starting at 10:27 AM CT on December 29, 2026, and verified by size and hash); under the first preregistration its reads stopped at the Landau gate. H25's Detector F and spacing ratio were then read once under a second, separate preregistration, frozen at 11:42:52 AM CT on December 29, 2026, after the H25 Landau numbers were known. The preregistration fixed four reads per list: a prime-spectrum positive control, Landau's R(p) at p = 2, 3, 5, Detector F's finite-height fade against the answer key frozen in ZC-1, and the spacing ratio <r> against same-size GUE. On H23 and H24 the positive control passes (b_eff 0.991 and 1.011; 430 of 430 primes), all six Landau comparisons pass (within 1.10%), and both spacing ratios pass (0.598995 and 0.599739). Detector F's mean read m is 0.505 at H23, which is **outside Model B's 95% band [0.143, 0.486] and inside its 99% band [0.089, 0.540]**, and 0.396 at H24, which is inside Model B's 95% band [0.173, 0.428]. H25 passes Reader 2 (b_eff 1.001389; 430 of 430 primes), but its Landau R(2) is 0.00866664, −5.18% from the frozen value, so under the first preregistration its Detector F and spacing-ratio reads were not run. Under the second preregistration, with an edge-corrected Landau gate calibrated only on non-H25 lists (±1.00%), H25 passed the Landau reads, and its Detector F mean is m = 0.314762, inside Model B's 95% band [0.162981, 0.413123]; its spacing ratio <r> = 0.598597 is inside the same-size GUE band [0.597089, 0.602343]. The second preregistration's Landau gate is not an independent test of H25, because H25's Landau values were already known when the edge formula was written; its Detector F and spacing-ratio reads on H25 were unseen before that freeze. H23 rules out FADE HOLDS, and no height is above its Model B upper 99% band; the combined verdict is **UNRESOLVED** under both preregistrations. ARITH is Detector F's label for the finite-height rigidity signal, not a claim about primes. At H23, 5 of 10 windows are called ARITH at T = 0, against a 4.4% GUE false-call rate; those five windows fall on both precision segments of the list. One methods deviation is disclosed in full (section 4): the lists ran at the native precisions 164, 167 and 170 rather than the frozen precision 192, and the add-only addendum recording this was written after the switch. This paper reports computation and preregistered statistics only. Locating the zeros on the critical line, a location that is machine-verified (Lean) in Alpöge's proof of the generalized Riemann hypothesis, checks our computation; the lists are not evidence about the Riemann hypothesis. The contribution is the zero statistics at H23, H24 and H25. *[Label pass 2026-12-30: reframe P3-1, with amendment 1 wording.]*

## 1. The question
Paper 1 deposited seven lists of proven zeros, L12 to H22, each 50,001 consecutive zeros with exact indices. Paper 2 read Detector F on those lists and returned BLIP ARTIFACT at zero number 10²²: the mean read m(H22) = 0.274 lay inside the 95% band of both frozen fade models, and the ARITH rate at H22 (1 of 10) was not above the rate at H21 (4 of 10). The second read of those lists, the H22 double back, is **VOID by the frozen prereg, for both readers**.

The H23–H25 preregistration extends the same computation and the same instrument to three higher anchors, and asks, before any of those zeros existed, whether the finite-height signal Detector F reads keeps fading as the Bogomolny effective dimension N_eff grows from about 11.3 to about 12.3, and whether each list behaves as a correct zero list under a prime-spectrum control, Landau's formula and the spacing ratio. The value of these lists is the data and the preregistered statistics read on them.

*[Label pass 2026-12-30: framing paragraph proposed in the reframe proposal, with amendment 1 wording.]* In November 2026, Levent Alpöge released a Lean proof, written with Claude, of the generalized Riemann hypothesis, which includes the Riemann hypothesis as a special case; the proof is described by Michael Rubinstein (https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) and William D. Banks (https://arxiv.org/html/2612.09198v1). Our H23, H24 and H25 lists therefore serve as a check on our computation: their location on the critical line is machine-verified (Lean), and they are not evidence about the Riemann hypothesis. The contribution of this paper is the zero statistics at these heights; the combined Detector F verdict remains UNRESOLVED under both preregistrations.

## 2. Prior work
- Platt (2017) isolated 103,800,788,359 zeros to height 3.06e10 with interval arithmetic. Platt and Trudgian (2021) verified the Riemann hypothesis to height 3,000,175,332,800.
- Odlyzko computed large blocks of zeros at high index, including, as reported in the computational history of Platt and Trudgian, 2 × 10⁸ zeros near the 10²³rd zero, and published tables of 10,000 zeros each at zero numbers 10²¹ + 1 and 10²² + 1. Those computations were not ball-arithmetic proofs.
- Gourdon and Demichel (2004) computed about 2 × 10⁹ zeros near zero number 10²⁴, as recorded in Bober's survey of zeta computations. We cite this work with respect as prior computation at these heights; it is not a public proven list.
- Bober and Hiary (2016) computed zeros in intervals at far greater heights with code they describe as not rigorous.
- Bogomolny, Bohigas, Leboeuf and Monastra (2006) showed that at finite height the spacing statistics of the zeros deviate from the asymptotic random-matrix law in the manner of unitary matrices of finite dimension N_eff. We use their N_eff as the height axis only.
- Paper 1 (DOI 10.5281/zenodo.25703132) set out the seven ZC-1 lists and their custody checks. Paper 2 (DOI 10.5281/zenodo.25726045) read Detector F on them.

A prior-art search of December 26, 2026 (PRIOR_ART_CHECK_PROVEN_ZEROS_AT_BLIP_2026-12-26.md) looked for public proven lists at zero numbers 10²¹ and 10²², found none there, and said itself that it was a search, not an exhaustive survey. *[Label pass 2026-12-30: reframe P3-2.]* We make no priority claim for any list in this paper. The description used throughout is the one fixed in the preregistration: 50,001 consecutive zeros at index 10^k + 1, each isolated in ball arithmetic.

## 3. Preregistration and order of events
All times are CT (UTC−6).
- **Preregistration frozen** December 28, 2026, 2:11 PM CT: PREREG_MINT_H23_H25_FROZEN_2026-12-28.md, sha256 13de3353807da0e7fc656db2500d495e0a352c2d6df4ff0818afe02794b8a3c6. It freezes Claude's pre-run draft of about 12:15 PM CT. It was uploaded to Dropbox /Nooner results/zero_computer_2026-12-26/ at 2:12 PM CT (Dropbox server time 20:12:06 UTC), the upload being the receipt. No production list existed at the freeze. The engineering cost probe before the freeze (an H22 10-zero check and two H23 probe runs) is disclosed in the preregistration, section 4, and is not production data.
- **Production H23 started** 2:12:32 PM CT (20:12:32 UTC), at precision 192, 64 threads.
- **Precision switch** 5:34:43 PM CT (23:34:43 UTC): runner v2 restarted H23 at native precision 164 (section 4).
- **H23 complete** 6:18:55 PM CT (00:18:55 UTC, December 29). Runner v2 then stopped on a syntax error in its own custody-check print statement, not on a data failure.
- **Addendum written** 6:50 PM CT, add-only and retrospective: ADDENDUM_PREREG_MINT_H23_H25_PRECISION_AND_V3_2026-12-28.md, sha256 6e595f7b8aea4ab1cff2aafbf92f7e09effdc5af4f4217f85240ea761f6f1875 (Dropbox 6:51 PM CT). It records the precision switch and the runner fix. It was written after the switch, after H23 finished, and about one minute after H24 started.
- **H23 custody check passed and H24 started** 6:49:49 PM CT under runner v3, precision 167.
- **H24 complete** 9:21:47 PM CT, exit 0, wall 9,118 s. **H25 started** 9:21:47 PM CT, precision 170. H25 custody note: H25 finished December 29, 2026 at 5:20:01 AM CT; prod_h23_h25/H25_CUSTODY_NOTE_2026-12-29.md, recorded 2026-12-29T05:50:03.517479-06:00.
- **H25 reads**: December 29, 2026, 6:11 AM CT; stopped after the Landau read. Recorded in prereg_reads_H25_2026-12-29/RESULTS.md.
- **Reads of H23 and H24**: pre-run record 9:51:22 PM CT; analysis 9:51:23 to 9:56:07 PM CT; RESULTS.md signed 9:56:27 PM CT.
- **Second preregistration frozen** December 29, 2026, 11:42:52 AM CT: PREREG_EDGE_CORRECTED_LANDAU_2026-12-29.md, sha256 419d6ba11e14ca19bd70d6e1fbf281a65c06b246f99197961118a16092821829, with pre-run freeze manifest PRE_RUN_FREEZE.sha256, sha256 5fc2d8dd8355fb1c7c64d6b4628b0de0d57ec84cb5fb476017d79171aa341e06 (17 files). It is a separate preregistration, not an amendment of the December 28 preregistration, and it was frozen after the H25 Landau numbers were known (section 7.7).
- **Second-preregistration analysis** December 29, 2026, 11:43:05 AM CT to 11:48:14 AM CT, in the order H23 (control), H24 (control), H25 (target).
- **Second-preregistration RESULTS.md written and signed** December 29, 2026, 11:49:10 AM CT: prereg_edge_corrected_2026-12-29/RESULTS.md.

Each finished list was hashed on completion, before any statistic read it.

## 4. Methods disclosure: working precision
**This section is placed prominently because production did not run at the precision the frozen preregistration specified.**

The frozen preregistration (section 5) fixed the working precision at **prec = 192** for all three lists, or prec = 180 if 192 were not accepted by zf. The reason given there was the radius gate: at the native precision 164, the engineering probe at 10²³ + 1 had its earliest zero over radius 1e-9 at offset 7,977, and the tail of that call reached radius 2.256e-03. The preregistration kept the unchanged prod.py rule that accepts zeros in index order only up to the first radius failure, so a wider tail costs calls but does not admit a zero over the gate.

What ran, from the logs and the addendum:

| List | Precision specified (frozen) | Precision used | Zeros by precision | When |
|---|---|---|---|---|
| H23 | 192 | 192, then 164 | 11,220 at 192 (indices 10²³ + 1 to 10²³ + 11,220); 38,781 at 164 (10²³ + 11,221 to 10²³ + 50,001) | call 1 at 192 finished 4:38 PM CT; v2 resumed at 164 from 5:34:43 PM CT; finished 6:18:55 PM CT |
| H24 | 192 | 167 | all 50,001 at 167 | 6:49:49 PM to 9:21:47 PM CT |
| H25 | 192 | 170 | all 50,001 at 170 | started 9:21:47 PM CT; finished December 29, 2026, 5:20:01 AM CT |

The reason recorded in the v2 runner is "to avoid the prec=192 16x slowdown". H23 call 1, at precision 192, took 8,749.0 s; each of the five later H23 calls, at precision 164, took 511.9 to 538.0 s.

**When it was disclosed.** The switch happened at 5:34:43 PM CT. The add-only addendum that records it (sha256 6e595f7b…1875) was written at 6:50 PM CT, after the switch and after H23 had finished. The deviation was therefore disclosed retrospectively, not before it happened. The addendum states that the pinned zf and prod.py, the 64 threads, the radius gate and the list length were unchanged, and that all preregistered reads and pass rules were unchanged.

**What the deviation does and does not touch.** Every kept zero, at every precision used, passed the same gate, radius at most 1e-9 (largest kept radius 9.237e-10 at H23, 9.575e-10 at H24, 9.959e-10 at H25). Ball arithmetic encloses rounding error at whatever working precision is used, so a lower precision widens balls and shortens the accepted prefix of each call; it does not admit a zero whose ball fails the gate. On that basis the lists hold as isolated zeros. The precision is nonetheless not the one frozen, and this paper says so wherever the lists are described.

**Precision by Detector F window, H23.** Window k covers zeros 10²³ + 5,000k + 1 to 10²³ + 5,000k + 5,001.

| H23 window | Zero offsets | Precision | Largest recorded radius in window |
|---|---|---|---|
| w0 | 1 – 5,001 | 192 | 6.288e-21 |
| w1 | 5,001 – 10,001 | 192 | 6.866e-13 |
| w2 | 10,001 – 15,001 | mixed: 1,220 zeros at 192 (to offset 11,220), 3,781 at 164 | 7.476e-10 |
| w3 | 15,001 – 20,001 | 164 | 8.874e-10 |
| w4 | 20,001 – 25,001 | 164 | 1.334e-12 |
| w5 | 25,001 – 30,001 | 164 | 7.070e-10 |
| w6 | 30,001 – 35,001 | 164 | 5.089e-10 |
| w7 | 35,001 – 40,001 | 164 | 9.237e-10 |
| w8 | 40,001 – 45,001 | 164 | 7.862e-10 |
| w9 | 45,001 – 50,001 | 164 | 3.406e-11 |

H24 is precision 167 in every window. H25: precision 170 in every window w0–w9.

## 5. Computation and custody
Machine: DigitalOcean droplet ubuntu-g5-64vcpu-512gb-50gb-nyc2, AMD EPYC 9555P, 64 CPUs, 503 GiB RAM, at $3.868/hr. Engine: FLINT source commit 8bc527284acdccee3724a7a9bd7b371f1c1fa176, the same source as Paper 1. Pins, confirmed in the runner log at every start: zf sha256 5f4a3cdf6b3cf608f373834480569cdc18d236ca5b4dbcce01a8f68770d5a261; zf.c sha256 36f9697078be83c6025305a0342af45a44174d8f5f633479fafd6ae771bc4dd9 (same source as Paper 1); prod.py sha256 5d4d9d17f848206d176398adb599374e25d060050a2e83e5fcfc1693ac6e665b (the Paper 1 production driver, called unchanged). Each call used 64 threads.

| List | First index | Lines | Largest kept radius | Calls logged | Compute seconds (sum of calls) | Accepted-list sha256 |
|---|---|---|---|---|---|---|
| H23 | 10²³ + 1 | 50,001 | 9.237e-10 | 6 (+1 empty legacy file) | 11,400.8 | 14684e7b13cf0906b1de7ab7f7a58e61acce8e7f1e2e3196caa91b426a62d3ea |
| H24 | 10²⁴ + 1 | 50,001 | 9.575e-10 | 6 | 9,117.9 (runner wall 9,118) | d1dad6f844758468c10f90bd10124e340b8617823a8ac5eca703a6eb142bd064 |
| H25 | 10²⁵ + 1 | 50,001 | 9.959e-10 | 6 | 28,693.4 (runner wall 28,694) | 913e6d0c71a4ae171d4d86ae7e32b1adcf216c9d74fc5146d82b0ff7c1e7c827 |

At $3.868/hr, the summed call time is about $12.25 for H23 and $9.80 for H24; $30.83 (runner wall time: $30.83) for H25. These are compute-time figures, not a billing statement. The preregistration's estimates were $2.90–$3.48 for H23 and $8.90–$11.22 for H24; H23 ran longer than its estimate, largely because its call 1 ran at precision 192.

Custody, from the custody notes:
- H23: 50,001 consecutive accepted zeros, index 10²³ + 1 through 10²³ + 50,001; largest kept radius 9.237e-10. The accepted list was reconstructed exactly from the accepted prefixes of the logged raw calls, and all six logged raw-call hashes match. The zero-byte file calls/H23_call_from_100000000000000000011221.txt, left at the restart, was preserved; the retry produced the accepted data for that segment. The H23 hash was unchanged before and after the recovery; H23 was not recomputed or altered.
- H24: 50,001 consecutive accepted zeros, index 10²⁴ + 1 through 10²⁴ + 50,001, with no duplicate indices or zero values; largest kept radius 9.575e-10. Reconstructed exactly from the accepted prefixes; all six raw-call hashes match; no zero-byte or retried call files.
- H25: 50,001 consecutive accepted zeros, index 10²⁵ + 1 through 10²⁵ + 50,001, with no duplicate indices or zero values; largest kept radius 9.959e-10. Reconstructed exactly from the accepted prefixes; all six raw-call hashes match; no zero-byte or retried call files.
- H23, H24 and H25 were copied off the droplet and verified against the remote SHA-256 values. H25 was also verified in the Black custody copy. All 49 H25 files reached Dropbox /Nooner results/zero_computer_2026-12-26/ starting at 10:27 AM CT on December 29, 2026, and were verified by size and hash (h25_custody_2026-12-29/DROPBOX_UPLOAD_AUDIT_2026-12-29_1051.json).
- Manifest defect, retained: each runner-generated list manifest includes itself, and because shell redirection created it before hashing, that self-entry is the hash of an empty file (e3b0c442…b855). The other eight entries pass. The separate files H23_CUSTODY.sha256 and H24_CUSTODY.sha256 hash every data file and the final runner manifest without hashing themselves. We re-verified both on December 28, 2026 while drafting: every entry OK, and both accepted-list hashes match the values above.
- Call overlaps, checked while drafting (not a preregistered check): consecutive raw calls overlap in index, and every shared index agrees within the sum of the two recorded radii. H23: 14,401 shared indices across five call boundaries, 0 failures, including the boundary between the precision-192 call and the precision-164 retry (2,354 shared indices). H24: 14,829 shared indices, 0 failures. H25: 15,978 shared indices across five call boundaries, 0 failures.
- Radii are as printed in the accepted files, at three significant digits. Paper 1 recorded that a printed radius can be slightly smaller than the proven one and deposited inflated copies (its G5 step). No inflated deposit copy of H23 or H24 is recorded in the custody notes.
- *[Label pass 2026-12-30: C4 update, replacing the earlier capped exact-index disclosure.]* No outside published table is recorded for H23, H24 or H25, and the reads used none. On December 30, 2026, the corrected-anchor C4 re-run passed for H23, H24 and H25 (observed Turing blocks 27/27, 29/29 and 31/31, matching the frozen expected counts). Under the corrected Turing count of Amendment 01, each list begins at global index 10^k + 1 (k = 23, 24, 25) and contains 50,001 consecutive zeros, ending at 10^k + 50,001, with none skipped; the exact indices of H23, H24 and H25 may therefore be stated. No second-path check is recorded for H23, H24 or H25. Sources: C4_RESULTS_H23_H25_2026-12-30.md (sha256 620debeddf5ae98a7d4a29a6459a1f923540a5fc977fe00edeb7d36beff69943); C4_H23_check.json (sha256 282edd785a89546036491869e9372e76b399be536cb7035fac93d67e28b5179c), C4_H24_check.json (sha256 b3fa28b65a9adc33d778195a4722e250e8fa0c8bd73c45aec97474b576a5303e), C4_H25_check.json (sha256 58f96551b939ca1230b14d99437f7631fa98f729ddc166a0c78a488cbcf70e48), each recording verdict PASS, no failures and 61 shared indices agreeing.

## 6. The frozen reads
Fixed in the preregistration, section 8, before any production zero:
1. **Positive control** on every list: Reader 2 b_eff over the whole list within 0.95 to 1.05, and all 430 primes up to 3000. A list that fails is not a zero list; stop, no other read counts.
2. **Landau** R(2), R(3), R(5) within 5% of the frozen table: H23 0.00999, 0.01292, 0.01466; H24 0.00955, 0.01235, 0.01402; H25 0.00914, 0.01183, 0.01343. R(p) = log p / (√p · log(t/2π)).
3. **Detector F fade**, frozen exactly as ZC-1: ten 5,000-spacing windows, T = 0, the same refit gate, the same GUE/GOE/Poisson nulls. Answer key: Model A and Model B as frozen in ZC-1, refit on R6 to R10 plus L12 to L20 only (H21 and H22 stay out of the fit). Line: **FADE HOLDS** if m(H23), m(H24) and m(H25) each sit inside Model B's 95% band. **FADE BREAKS** if any sits above its upper 99% band. Otherwise **UNRESOLVED**. Every window is reported, address by address.
4. **Spacing ratio** <r> per list against same-size GUE (1st to 99th percentile). Prediction: drifts toward GUE 0.5996 as N_eff grows.

The reads ran per height on H23 and H24 before H25 finished; the reads report records that neither the preregistration nor its addendum requires waiting for all three lists, and that only the combined FADE HOLDS conclusion needs H25.

## 7. Results
Sources: prereg_reads_H23_H24_2026-12-28/RESULTS.md and results.json; prereg_reads_H25_2026-12-29/RESULTS.md and results.json. NOT RUN marks an H25 read stopped by the frozen Landau gate of the first preregistration; the second-preregistration reads of H25 are reported in section 7.7. *[Label pass 2026-12-30: scoped to the first preregistration.]*

### 7.1 Gates for the H23 and H24 reads
Under the first preregistration, these gates were not rerun for H25 because H25 stopped at the Landau read; under the second preregistration they were rerun and passed (section 7.7). *[Label pass 2026-12-30: scoped to the first preregistration.]*
- Refit gate: PASS; balanced accuracy 0.9696428571428571 (required 0.9696428571428571), 264 of 272 (required 264 of 272).
- Instrument consistency check: PASS. H21 w0 p = 0.1724750361 (difference 1.31e-09); H22 w0 p = 0.5274158882 (difference 1.68e-08); tolerance 1e-4. These earlier windows checked the instrument only and were kept out of the fit. This is not a refire of the H22 double back, which remains **VOID by the frozen prereg, for both readers**.
- Nulls, 1,000 windows each: GUE ARITH rate 0.044 (line ≤ 0.070), mean p 0.169996; GOE 0.000 (≤ 0.005); Poisson 0.000 (≤ 0.005). All PASS. The null statistics reproduce the prior ZC-1 nulls to within 2.2e-15.
- Answer key fit: addresses R6 to R10 and L12 to L20; H21 to H25 excluded. Model A: a = 1.17576417, b = −0.09865037, clamped below at the GUE mean 0.16999630. Model B: m0 = 1.49022622, λ = 5.10969832. Largest absolute difference from the recorded ZC-1 fit parameters: 7.100e-08.

### 7.2 Reads 1, 2 and 4, individually

| List | Read | Value | Band or pass line | Result |
|---|---|---|---|---|
| H23 | 1. Reader 2 b_eff, whole list | 0.990688 | [0.95, 1.05] | PASS |
| H23 | 1. Reader 2 primes up to 3000 | 430 of 430 | 430 of 430, D(x) > 0.35 | PASS |
| H23 | 2. Landau R(2) | 0.00990353 | [0.00949050, 0.01048950]; −0.87% | PASS |
| H23 | 2. Landau R(3) | 0.01292048 | [0.01227400, 0.01356600]; +0.00% | PASS |
| H23 | 2. Landau R(5) | 0.01449907 | [0.01392700, 0.01539300]; −1.10% | PASS |
| H23 | 4. Spacing ratio <r> | 0.598995 | [0.597089, 0.602343] (GUE 1st–99th percentile) | PASS |
| H24 | 1. Reader 2 b_eff, whole list | 1.010940 | [0.95, 1.05] | PASS |
| H24 | 1. Reader 2 primes up to 3000 | 430 of 430 | 430 of 430, D(x) > 0.35 | PASS |
| H24 | 2. Landau R(2) | 0.00958416 | [0.00907250, 0.01002750]; +0.36% | PASS |
| H24 | 2. Landau R(3) | 0.01242870 | [0.01173250, 0.01296750]; +0.64% | PASS |
| H24 | 2. Landau R(5) | 0.01387290 | [0.01331900, 0.01472100]; −1.05% | PASS |
| H24 | 4. Spacing ratio <r> | 0.599739 | [0.597089, 0.602343] (GUE 1st–99th percentile) | PASS |
| H25 | 1. Reader 2 b_eff, whole list | 1.001389 | [0.95, 1.05] | PASS |
| H25 | 1. Reader 2 primes up to 3000 | 430 of 430 | 430 of 430, D(x) > 0.35 | PASS |
| H25 | 2. Landau R(2) | 0.00866664 | [0.00868300, 0.00959700]; -5.18% | FAIL |
| H25 | 2. Landau R(3) | 0.01197477 | [0.01123850, 0.01242150]; +1.22% | PASS |
| H25 | 2. Landau R(5) | 0.01325282 | [0.01275850, 0.01410150]; -1.32% | PASS |
| H25 (first preregistration) | 4. Spacing ratio <r> | NOT RUN | NOT RUN | NOT RUN |
| H25 (second preregistration; section 7.7) | 4. Spacing ratio <r> | 0.598597 | [0.597089, 0.602343] (GUE 1st–99th percentile) | PASS |

Reader 2 also recovered 36 of 36 prime powers at H23 and 33 of 36 at H24 (X* = 231 and 179); prime powers are not part of the frozen pass line. The spacing control is 200 GUE draws of 50,001 levels each, seeds 202612284000 to 202612284199, from the frozen ZC-1 GUE generator; mean GUE <r> = 0.599574, sd 0.001287. The <r> values computed on 50-digit offsets and on exact Riemann–Siegel unfolded spacings agree.

Spacing drift prediction, H23 to H24: **HOLDS**. N_eff = 11.297631 at H23 and 11.817033 at H24; the distance to 0.5996 is 0.000605 at H23 and 0.000139 at H24. The preregistration gives no separate numerical pass line for this directional prediction. H25 (first preregistration): N_eff 12.336890, distance NOT RUN, drift H24 to H25 NOT RUN. Under the second preregistration (section 7.7), the H25 spacing ratio <r> = 0.598597 is inside the same-size GUE band [0.597089, 0.602343]; the H24 to H25 drift prediction does not hold, while the move (about 0.001) is inside the GUE spread (sd 0.0013), so that drift check has no power at this size (section 8).

**Post hoc diagnostic of the H25 Landau stop (December 29, 2026).** The H25 stop was caused by a gate that was not calibrated for the finite-list edge term. The frozen formula used only Landau's main term. A finite list of zeros also carries an edge term from its two end zeros. After the stop, Claude identified this term, and we checked it against the H23, H24 and H25 lists both with Claude's script and with a separate computation. For x = 2, the edge term is (L / (2π i log x)) (x^(i γ_N) − x^(i γ_1)), where L = log(t/2π) at the midpoint of the list; the main term here is −(H / 2π) log x / √x, where H is the span between the end zeros and N = 50,001. The two terms are added as complex numbers before taking the magnitude.

| List | Main term / N | Edge term (% of main term) | Main + edge, magnitude / N | Recorded observed R(2) | Observed R(2) vs main + edge |
|---|---|---|---|---|---|
| H23 | 0.00998494 | 0.00007864 (0.79%) | 0.00991009 | 0.00990353 | −0.07% |
| H24 | 0.00954601 | 0.00002695 (0.28%) | 0.00957158 | 0.00958416 | +0.13% |
| H25 | 0.00914378 | 0.00047844 (5.23%) | 0.00866534 | 0.00866664 | +0.02% |

At H25 the contributions of the two end zeros nearly lined up, and their combined edge term opposed the main term: its magnitude was 5.23% of the main term. The frozen H25 band was [0.00868300, 0.00959700] around 0.00914; the observed 0.00866664 was −5.18% from 0.00914. The same observed value is +0.015% from the corrected 0.00866534. Claude's −0.04% figure compares the same corrected value with the sum that gives each end zero half weight (0.00866193); the magnitude of the remaining complex difference in that comparison is 0.14% of the main term. The H25 edge term can reach 5.38% of the main term, against 4.52% at H23 and 4.94% at H24, so the ±5% band had no margin for this term at H25. This diagnostic points to the gate and shows no problem with the H25 zero list. The frozen verdict still stands: H25 failed the frozen Landau R(2) gate and stopped there. The fade verdict is **UNRESOLVED**, based on H23 and H24 only. This is a post hoc explanation, not a rescue of the old run; nothing is re-run under the old preregistration. Detector F on H25 would need a brand-new preregistration with an edge-corrected gate, frozen before it runs. *[Label pass 2026-12-30: this sentence records the position at the time of the post hoc diagnostic. Such a second preregistration was later frozen, at 11:42:52 AM CT on December 29, 2026, and run; see section 7.7.]*

### 7.3 Read 3: Detector F, each band reported individually
In this and the following sections, ARITH denotes Detector F's finite-height rigidity signal; it is not a claim about primes.

| List | m | r (ARITH share) | Model | Predicted m | 95% band | m vs 95% | 99% band | m vs 99% |
|---|---|---|---|---|---|---|---|---|
| H23 | 0.505042 | 0.5 | B (verdict model) | 0.314679 | [0.143075, 0.486284] | **OUTSIDE** (above the upper end) | [0.089153, 0.540206] | INSIDE |
| H23 | 0.505042 | 0.5 | A (reported alongside) | 0.169996 | [−0.003234, 0.343226] | OUTSIDE | [−0.057667, 0.397659] | OUTSIDE (above the upper 99%) |
| H24 | 0.396033 | 0.2 | B (verdict model) | 0.300695 | [0.173208, 0.428182] | INSIDE | [0.133148, 0.468241] | INSIDE |
| H24 | 0.396033 | 0.2 | A (reported alongside) | 0.169996 | [0.040329, 0.299663] | OUTSIDE | [−0.000415, 0.340408] | OUTSIDE (above the upper 99%) |
| H25, stopped at Landau gate (first prereg) | NOT RUN | NOT RUN | B (verdict model) | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| H25, stopped at Landau gate (first prereg) | NOT RUN | NOT RUN | A (reported alongside) | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| H25 (second prereg) | 0.314762 | 0.3 | B (verdict model) | 0.288052 | [0.162981, 0.413123] | INSIDE | [0.123681, 0.452423] | INSIDE |
| H25 (second prereg) | 0.314762 | 0.3 | A (reported alongside) | 0.169996 | [0.042704, 0.297288] | OUTSIDE (above the upper end) | [0.002706, 0.337287] | INSIDE (between 95% and 99%, above the upper 95%) |

Plainly: **H23's Detector F mean, m = 0.505, is outside Model B's 95% band [0.143, 0.486] and inside Model B's 99% band.** It is above Model B's 95% upper end by 0.019 and below its 99% upper end by 0.035. It is also outside both of Model A's bands. H24's m = 0.396 is inside both of Model B's bands and outside both of Model A's bands. Model A, the clamped line, is reported alongside; the frozen verdict line uses Model B.

Under the second preregistration (section 7.7), H25's Detector F mean, m = 0.314762, is inside Model B's 95% band [0.162981, 0.413123], against Model B's prediction 0.288052. It is above Model A's 95% band [0.042704, 0.297288] and inside Model A's 99% band [0.002706, 0.337287]. At T = 0, 3 of 10 H25 windows are called ARITH.

### 7.4 Detector F windows, address by address
p(ARITH) per window, with the T = 0 call. Window k covers zeros 10^n + 5,000k + 1 to 10^n + 5,000k + 5,001.

| List | w0 | w1 | w2 | w3 | w4 | w5 | w6 | w7 | w8 | w9 |
|---|---|---|---|---|---|---|---|---|---|---|
| H23 | 0.234 NOISE | 0.786 ARITH | 0.299 NOISE | 0.725 ARITH | 0.578 ARITH | 0.476 NOISE | 0.365 NOISE | 0.791 ARITH | 0.756 ARITH | 0.040 NOISE |
| H24 | 0.384 NOISE | 0.600 ARITH | 0.361 NOISE | 0.470 NOISE | 0.329 NOISE | 0.767 ARITH | 0.182 NOISE | 0.175 NOISE | 0.223 NOISE | 0.470 NOISE |
| H25, stopped at Landau gate (first prereg) | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT RUN |
| H25 (second prereg) | 0.274 NOISE | 0.256 NOISE | 0.196 NOISE | 0.154 NOISE | 0.510 ARITH | 0.451 NOISE | 0.513 ARITH | 0.079 NOISE | 0.126 NOISE | 0.587 ARITH |

Window-to-window sd of p: 0.264630 at H23, 0.188891 at H24, NOT RUN at H25 under the first preregistration; 0.184639 at H25 under the second preregistration.

### 7.5 Per-address Detector F breakdown by T knob
Checked against detector_f_windows.csv while drafting.

| List | T | Windows committed | Windows called ARITH | ARITH windows |
|---|---|---|---|---|
| H23 | 0 | 10 | 5 | w1, w3, w4, w7, w8 |
| H23 | 0.10 | 8 | 4 | w1, w3, w7, w8 |
| H23 | 0.20 | 7 | 4 | w1, w3, w7, w8 |
| H23 | 0.30 | 1 | 0 | none |
| H23 | 0.45 | 1 | 0 | none |
| H24 | 0 | 10 | 2 | w1, w5 |
| H24 | 0.10 | 8 | 2 | w1, w5 |
| H24 | 0.20 | 4 | 1 | w5 |
| H24 | 0.30 | 2 | 0 | none |
| H24 | 0.45 | 0 | 0 | none (no commits) |
| H25, stopped at Landau gate (first prereg) | 0 | NOT RUN | NOT RUN | NOT RUN |
| H25, stopped at Landau gate (first prereg) | 0.20 | NOT RUN | NOT RUN | NOT RUN |
| H25 (second prereg) | 0 | 10 | 3 | w4, w6, w9 |
| H25 (second prereg) | 0.20 | 6 | 0 | none |

At T = 0, H23 has 5 of 10 windows called ARITH, against the GUE null's 4.4% false-call rate; at T = 0.20 it commits 7 windows, 4 of them ARITH. H24 has 2 of 10 ARITH at T = 0; at T = 0.20 it commits 4, 1 of them ARITH. By precision segment at H23 (section 4): w1 is on the precision-192 segment; w3, w4, w7 and w8 are on the precision-164 segment. The H23 ARITH windows therefore fall on both precision segments, so the higher ARITH count at H23 does not track the precision switch. The mixed window w2 reads NOISE (p = 0.299).

### 7.6 Combined fade verdict
FADE HOLDS requires m(H23), m(H24) and m(H25) each inside Model B's 95% band. H23's m = 0.505 is outside Model B's 95% band, so **FADE HOLDS is already impossible**. FADE BREAKS if any height is above its Model B upper 99% band; otherwise the result is UNRESOLVED.
Result: **UNRESOLVED**, computed by record_gated_h25.py. H23 and H24 are not above their Model B upper 99% bands. Under the first preregistration, H25 has no valid Detector F value because it failed Landau R(2) (0.00866664, −5.18% from the frozen value) and the frozen stop rule applied. Section 7.7 reports the later read under the second preregistration: H25 Detector F m = 0.314762, inside Model B's 95% band [0.162981, 0.413123]. The combined verdict is **UNRESOLVED** under both preregistrations.

### 7.7 Second preregistration: edge-corrected Landau gate
Sources: prereg_edge_corrected_2026-12-29/PREREG_EDGE_CORRECTED_LANDAU_2026-12-29.md (sha256 419d6ba11e14ca19bd70d6e1fbf281a65c06b246f99197961118a16092821829), RESULTS.md, results.json, detector_f_windows.csv and PRE_RUN_FREEZE_RECORD.md; check of the second run: CLAUDE_CHECK_EDGE_CORRECTED_H25_2026-12-29.md.

This is a brand-new preregistration, frozen at 11:42:52 AM CT on December 29, 2026, before its code ran. It is not a rescue or amendment of the December 28 preregistration. The first frozen verdict stands unchanged as a separate record: under the first preregistration, H25 failed the uncalibrated main-term-only Landau R(2) gate and stopped there, and the combined fade verdict is **UNRESOLVED**, based on H23 and H24 only.

**Edge-corrected prediction.** For a prime p in {2, 3, 5} and a consecutive zero list γ_1 < … < γ_N, N = 50,001, with span H = γ_N − γ_1 and L = log(((γ_1 + γ_N)/2)/(2π)):
- main term: M(p) = −(H / 2π) · log p / √p
- finite-window edge term: E(p) = (L / (2π i log p)) · (exp(i γ_N log p) − exp(i γ_1 log p))
- edge-corrected prediction: R_pred_edge(p) = |M(p) + E(p)| / N
- observed statistic, unchanged: R_obs(p) = |(1/N) Σ exp(i (γ_n − γ_1) log p)|
- relative residual: δ(p) = R_obs(p) / R_pred_edge(p) − 1

The endpoint phases γ_1 log p and γ_N log p are reduced modulo 2π at 60-digit precision before the sine and cosine are taken.

**Tolerance rule.** The pass tolerance for |δ(p)| was fixed only from the 9 non-H25 lists available locally (L12, L14, L16, L18, L20, H21, H22, H23, H24) across p = 2, 3, 5: 27 calibration observations, with H25 strictly excluded. The largest absolute residual among them is 0.1376% (L18, R(5)). The frozen rule is tolerance = 5 × the largest non-H25 residual, rounded up to the next half-percent: 5 × 0.1376% = 0.6880%, rounded up to **±1.00%**.

**Disclosure: reads 1 and 2 are not an independent test of H25.** H25's Reader 2 result and its Landau R(2), R(3) and R(5) had already been observed under the first preregistration and checked in the December 29 edge-term diagnostic. The edge-corrected Landau gate therefore serves to admit H25 to the downstream reads under a frozen protocol; it is not evidence about H25. What was unseen and prospective on H25 before this freeze was Read 3 (Detector F) and Read 4 (spacing ratio <r>). *[Label pass 2026-12-30, Gemini's point kept: the second preregistration was frozen after H25 existed. Its freeze covers the Detector F and spacing-ratio reads and the unchanged Model B answer key; it does not cover the edge-corrected Landau gate that allowed the H25 read, because H25's Landau values were already known when that gate was written.]* Because H23 was already outside Model B's 95% band, FADE HOLDS was already excluded before this run; H25 could still distinguish FADE BREAKS from UNRESOLVED.

**Summary table (second preregistration).**

| Read | H23 (control) | H24 (control) | H25 (target) |
|---|---|---|---|
| Reader 2 b_eff [0.95, 1.05] | 0.990688 PASS | 1.010940 PASS | 1.001389 PASS |
| Reader 2 primes up to 3000 | 430/430 PASS | 430/430 PASS | 430/430 PASS |
| Edge-corrected Landau R(2) ±1.00% | 0.00990353 vs 0.00991009 (−0.0661%) PASS | 0.00958416 vs 0.00957158 (+0.1314%) PASS | 0.00866664 vs 0.00866534 (+0.0151%, edge 5.23%) PASS |
| Edge-corrected Landau R(3) ±1.00% | 0.01292048 vs 0.01292260 (−0.0164%) PASS | 0.01242870 vs 0.01242605 (+0.0213%) PASS | 0.01197477 vs 0.01198943 (−0.1223%, edge 1.55%) PASS |
| Edge-corrected Landau R(5) ±1.00% | 0.01449907 vs 0.01448616 (+0.0891%) PASS | 0.01387290 vs 0.01386525 (+0.0552%) PASS | 0.01325282 vs 0.01325654 (−0.0281%, edge 1.28%) PASS |
| N_eff | 11.297631 | 11.817033 | 12.336890 |
| Spacing ratio <r> [0.597089, 0.602343] | 0.598995 PASS | 0.599739 PASS | 0.598597 PASS |
| Detector F m | 0.505042 | 0.396033 | 0.314762 |
| Model B m_hat (verdict model) | 0.314679 | 0.300695 | 0.288052 |
| Model B 95% band | [0.143075, 0.486284] ABOVE (FAIL) | [0.173208, 0.428182] INSIDE (PASS) | [0.162981, 0.413123] INSIDE (PASS) |
| Model B 99% band | [0.089153, 0.540206] INSIDE | [0.133148, 0.468241] INSIDE | [0.123681, 0.452423] INSIDE |
| Model A m_hat (reported alongside) | 0.169996 | 0.169996 | 0.169996 |
| Model A 95% band | [−0.003234, 0.343226] ABOVE | [0.040329, 0.299663] ABOVE | [0.042704, 0.297288] ABOVE |
| Model A 99% band | [−0.057667, 0.397659] ABOVE | [−0.000415, 0.340408] ABOVE | [0.002706, 0.337287] INSIDE (between 95% and 99%) |
| Detector F windows called ARITH at T = 0 | 5/10 | 2/10 | 3/10 |
| Detector F window sd_p | 0.264630 | 0.188891 | 0.184639 |

Both controls, H23 and H24, passed Reads 1 and 2 and reproduced their earlier Detector F and spacing-ratio values. The instrument reproduction gate passed (bca = 0.9696428571428571, 264/272), the H21/H22 consistency gate passed (differences 1.31e-9 and 1.68e-8, tolerance 1e-4), and the hard null check passed (GUE 0.044 ≤ 0.07, GOE 0.000 ≤ 0.005, Poisson 0.000 ≤ 0.005). The results record zero deviations from the frozen protocol, with all frozen files and external inputs matching their hashes before and after the run. The consistency gate is not a refire of the H22 double back, which remains **VOID by the frozen prereg, for both readers**.

**H25 Detector F windows, address by address (T = 0, second preregistration).**

| Window | Zero index start | Zero index end | p | Call (T = 0) |
|---:|---|---|---:|---|
| 0 | 10000000000000000000000001 | 10000000000000000000005001 | 0.274413 | NOISE |
| 1 | 10000000000000000000005001 | 10000000000000000000010001 | 0.255867 | NOISE |
| 2 | 10000000000000000000010001 | 10000000000000000000015001 | 0.195966 | NOISE |
| 3 | 10000000000000000000015001 | 10000000000000000000020001 | 0.154068 | NOISE |
| 4 | 10000000000000000000020001 | 10000000000000000000025001 | 0.510374 | ARITH |
| 5 | 10000000000000000000025001 | 10000000000000000000030001 | 0.450824 | NOISE |
| 6 | 10000000000000000000030001 | 10000000000000000000035001 | 0.513495 | ARITH |
| 7 | 10000000000000000000035001 | 10000000000000000000040001 | 0.078718 | NOISE |
| 8 | 10000000000000000000040001 | 10000000000000000000045001 | 0.126466 | NOISE |
| 9 | 10000000000000000000045001 | 10000000000000000000050001 | 0.587429 | ARITH |

**H25 Detector F breakdown by T knob (second preregistration).** results.json records the H25 sweep, and detector_f_windows.csv records each window's call at each knob.

| T | Commit rate | ARITH among committed | Windows committed | Windows called ARITH | ARITH windows |
|---|---|---|---|---|---|
| 0.00 | 1.0 | 0.3 | 10 | 3 | w4, w6, w9 |
| 0.10 | 0.6 | 0.0 | 6 | 0 | none |
| 0.20 | 0.6 | 0.0 | 6 | 0 | none |
| 0.30 | 0.4 | 0.0 | 4 | 0 | none |
| 0.45 | 0.0 | none committed | 0 | 0 | none (no commits) |

**Verdicts under the second preregistration.** H25 per height (Model B 95%): PASS (INSIDE_95); m(H25) = 0.314762 against Model B's prediction 0.288052. Combined three-height verdict: **UNRESOLVED**. FADE HOLDS is not met because H23 (0.505042) is outside Model B's 95% band [0.143075, 0.486284]. FADE BREAKS is not met because no height is above its Model B upper 99% band (H23 0.505042 < 0.540206, H24 0.396033 < 0.468241, H25 0.314762 < 0.452423). Spacing drift: H23 to H24 holds; H24 to H25 and H23 to H25 do not hold, while all three heights sit inside the same-size GUE band [0.597089, 0.602343].

### 7.8 Supplementary: number variance at H23, H24 and H25 (60 digits)
*[Label pass 2026-12-30: added from the December 30 precision erratum and the 60-digit tables prepared for Paper 3. This is a supplementary read under its own frozen pre-run, not one of the four preregistered reads, and it does not change the combined Detector F verdict, which remains **UNRESOLVED** under both preregistrations.]*

The number variance Σ²(L) at H23, H24 and H25 independently reproduces, at these new heights, the long-range saturation of the number variance predicted by Berry (1988) and confirmed by Odlyzko's zeros near 10^12. It is not a discovery.

**Precision erratum.** The original number-variance read, following its frozen pre-run, set mpmath to 25 significant digits before parsing the ordinates. H25 ordinates have 25 digits before the decimal point, so their fractional parts were lost. The read was rerun at 60 and 80 digits, with the precision set before parsing; the 60- and 80-digit results agree.

| Condition (frozen pass line) | H23 | H24 | H25 |
|---|---:|---:|---:|
| 1. RMS difference from Berry (≤ 0.05), 60 digits | 0.000952 (pass) | 0.000852 (pass) | 0.000915 (pass) |
| 1. Same, original 25-digit read | 0.000933 | 0.000787 | 0.007451 |
| 2. Mean GUE − zeros (≥ 0.15), 60 digits | 0.45601 (pass) | 0.47577 (pass) | 0.47425 (pass) |
| 4. L_dep / L_max (within 0.5 to 2), 60 digits | 13.141 / 11.271 = 1.166 (pass) | 15.973 / 11.789 = 1.355 (pass) | 15.973 / 12.308 = 1.298 (pass) |
| Verdict, 60 digits | EARNS | EARNS | EARNS |

At 60 digits, H25's L_dep / L_max is 1.298, against 1.577 in the original 25-digit read; both are inside 0.5 to 2. H25's RMS difference from Berry, 0.000915, is in line with H23 and H24; the larger H25 residual in the original read was rounding noise. Condition 3 uses only the GUE-matrix control and is unchanged. Combined number-variance verdict: EARNS at H23, H24 and H25. Paper 3's spacing ratio and Detector F reads used 50 to 60 digits and are not affected by this precision loss. Sources: /workspace/precision_erratum_2026-12-30/ERRATUM_PRECISION_H25_2026-12-30.md (sha256 ec4aa5c5b9b3aeaf62fc3ba04b4db7381c646ab2e75a192630868e12eed7e002); /workspace/zc1_reviewer_evidence_pack_2026-12-30/NUMBER_VARIANCE_TABLES_60DIGITS_FOR_PAPER3_2026-12-30.md (sha256 df86a6efad42f44b9487bada6981f1f0e78183ffe12e00c53fd96a562e46acdf).

## 8. What the reads say
- H23 and H24 pass the positive control, their Landau comparisons and their spacing-ratio bands, and <r> moved closer to the GUE value 0.5996 from H23 to H24. H25 passes the positive control and Landau R(3) and R(5), and fails Landau R(2). Under the frozen wording of section 8 of the first preregistration, no other H25 read counts under that preregistration. H25's Detector F and spacing ratio were later read once under the second preregistration (section 7.7).
- **Cause of the H25 stop (post hoc diagnostic).** The H25 stop was caused by a gate that was not calibrated for the finite-list edge term. At H25 the edge term was 5.23% of Landau's main term, and its largest possible size was 5.38%, leaving the ±5% band no margin. Adding the edge term to the main term gives 0.00866534; the observed R(2), 0.00866664, is +0.015% from it (−0.04% with Claude's half-weight endpoint convention), compared with −5.18% from the frozen prediction 0.00914 (section 7.2). The corresponding edge terms were 0.79% at H23 and 0.28% at H24, where the frozen Landau reads passed. The frozen verdict still stands: H25 failed the frozen Landau R(2) gate and stopped there. The fade verdict is **UNRESOLVED**, based on H23 and H24 only. This is a post hoc explanation, not a rescue of the old run; nothing is re-run under the old preregistration. Detector F on H25 would need a brand-new preregistration with an edge-corrected gate, frozen before it runs. *[Label pass 2026-12-30: this sentence records the position at the time of the post hoc diagnostic. Such a second preregistration was later frozen, at 11:42:52 AM CT on December 29, 2026, and run; see section 7.7.]*
- Detector F at H23 reads higher than Model B's slow fade predicts: m = 0.505 against a prediction of 0.315, outside the 95% band and inside the 99% band. H24 reads m = 0.396 against 0.301, inside Model B's 95% band. Ten windows per height is a small sample, and the window-to-window sd at H23 is 0.265.
- Under the first preregistration, the combined verdict is **UNRESOLVED**. Under that preregistration it does not include a Detector F test of H25. Under the second preregistration (section 7.7), H25's Detector F mean m = 0.314762 is included, and the combined verdict is again **UNRESOLVED**.
- These are statements about one instrument's trained reading of finite-height rigidity on these lists. The control reads check our computation, and these statistics are not evidence about the Riemann hypothesis. *[Label pass 2026-12-30: reframe P3-4.]*
- **Second preregistration, H25 read (check by Claude, December 29, 2026).** All three heights sit above Model B's prediction, with residuals +0.190 at H23, +0.095 at H24 and +0.027 at H25, and the gap shrinks with height. H25 is still above Model A's 95% band: Detector F still sees finite-height rigidity at 10^25. The H24 to H25 spacing drift prediction failed, but the move (about 0.001) is inside the GUE spread (sd 0.0013), so the drift check has no power at this size and is not a finding. The combined verdict **UNRESOLVED** holds under both preregistrations.

## 9. Deviations
1. **Working precision.** Production ran at precision 192 for the leading 11,220 zeros of H23, 164 for the rest of H23, 167 for H24, and 170 for H25, instead of the frozen 192 (180 only if 192 was not accepted). The switch was at 5:34:43 PM CT; the add-only addendum recording it was written at 6:50 PM CT, after the switch. See section 4.
2. **Runner stop and fix.** After H23 finished, runner v2 stopped on a Python SyntaxError in its custody-check print statement. Runner v3, created 6:49 PM CT, differs only in that print statement. The log labels still say "v2".
3. **Manifest self-entry.** Each runner-generated list manifest records the hash of an empty file for itself; separate custody manifests are used instead.
4. **Environment of the reads.** The reads ran on Python 3.13.5, numpy 2.5.2, scipy 1.18.1, mpmath 1.3.0, scikit-learn 1.9.1 (mpmath 50 digits for the reads under the first preregistration; mpmath 60 digits for the reads under the second preregistration, section 7.7). *[Label pass 2026-12-30: amendment 1, section 1.]* The original ZC-1 build environment was Python 3.12.3, numpy 1.26.4, scipy 1.11.4, mpmath 1.2.1, scikit-learn 1.9.1. The frozen refit gate reproduced its required values.
5. **Unspecified spacing-ratio details.** The preregistration does not fix the number or seeds of GUE draws for the spacing ratio, the spacing-ratio formula, or the coordinate choice. Before reading, the run fixed 200 GUE draws (seeds 202612284000 to 202612284199) from the frozen ZC-1 GUE generator, and used the existing ratio mean(min(s_k, s_k+1)/max(s_k, s_k+1)) from the ZC-1 bench, on 50-digit offsets under the first preregistration; under the second preregistration, the spacing ratio used 60-digit offsets. *[Label pass 2026-12-30: amendment 1, section 1, related optional change to deviation 5.]* That generator joins bulk segments of 4,000-level matrices, so each draw contains about 15 junctions between segments.
6. **Landau comparison.** Whole-list R(p) = |(1/N) Σ exp(i γ_n log p)|, as in the December 28 phase-coherence probe, compared with the rounded frozen table values ±5%.
7. **Interim scope.** H23 and H24 were read before H25 finished.
8. **Scope of reads.** The original ZC-1 ablation and its ledger append are not among the four reads defined for H23–H25 and were not run.
9. **H25 stopped read and custody timing.** Under the first preregistration, H25 failed Landau R(2), so Detector F and the spacing ratio were not run for H25 under that preregistration; they were later read once under the second preregistration (deviation 10, section 7.7). The initial H25 read run exited without saving results after this stop; a separate recording script reproduced reads 1 and 2 and saved the result. H25 was copied and verified locally and on Black before the reads. All 49 H25 files reached Dropbox /Nooner results/zero_computer_2026-12-26/ starting at 10:27 AM CT on December 29, 2026, and were verified by size and hash (h25_custody_2026-12-29/DROPBOX_UPLOAD_AUDIT_2026-12-29_1051.json). The separate anomaly confirmation ran under its own preregistration after the main H25 reads stopped; its findings are not used as a main H25 read here.

The reads report states that no threshold, band, model or seed was changed after seeing the results.
10. **Second preregistration.** A second, separate preregistration with an edge-corrected Landau gate (frozen 11:42:52 AM CT, December 29, 2026) exists because the first Landau gate was not calibrated for the finite-list edge term. It was written after the H25 Landau miss was seen, so its Reads 1 and 2 are not an independent test of H25 (section 7.7). It does not amend the first preregistration, whose verdict stands as a separate record.

## 10. Limits
- One instrument for the fade read. Detector F reads a trained notion of finite-height rigidity.
- Ten windows per height; r moves in steps of 0.1.
- The answer key is fitted to the same instrument's reads at lower heights.
- *[Label pass 2026-12-30: C4 update.]* No outside table or second-path check is recorded for H23, H24 or H25. The corrected-anchor C4 re-run of December 30, 2026 passed for all three lists and confirms their exact indices and completeness (section 5).
- The proof of isolation rests on one rigorous implementation, FLINT at the pinned commit, and on the machines that ran it.
- Working precision differed from the frozen specification (section 4).
- Following Alpöge's proof of the generalized Riemann hypothesis, machine-verified (Lean) (see Rubinstein 2026 and Banks 2026), these lists serve as a check on our computation, not as evidence about the Riemann hypothesis. *[Label pass 2026-12-30: reframe P3-6.]*

## 11. Data and code availability
The deposit accompanying this paper holds, add-only: the frozen preregistration and its sha256; the addendum and its sha256; prod_h23_h25/ with the H23 and H24 accepted lists, raw calls, logs, runner scripts, custody manifests and custody notes; prereg_reads_H23_H24_2026-12-28/ with RESULTS.md, results.json, detector_f_windows.csv, the pre-run record and the reused analysis code listed in reused/SOURCES.json; and the H25 files (prod_h23_h25/H25/H25_accepted.txt, H25_log.jsonl, H25_MANIFEST.sha256 and H25/calls/; prod_h23_h25/H25_CUSTODY.sha256, H25_CUSTODY_NOTE_2026-12-29.md and SHA256SUMS_H25_CUSTODY_2026-12-29; prereg_reads_H25_2026-12-29/RESULTS.md and results.json; all 49 H25 files are in this deposit, verified by size and hash, see h25_custody_2026-12-29/DROPBOX_UPLOAD_AUDIT_2026-12-29_1051.json); and the second-preregistration folder prereg_edge_corrected_2026-12-29/ (PREREG_EDGE_CORRECTED_LANDAU_2026-12-29.md and its sha256, PRE_RUN_FREEZE.sha256, PRE_RUN_FREEZE_RECORD.md, the runner, RESULTS.md, results.json, detector_f_windows.csv, run.log, MANIFEST.sha256, the reused code, and CLAUDE_CHECK_EDGE_CORRECTED_H25_2026-12-29.md). Also to be deposited, add-only: the C4 corrected-anchor results for H23, H24 and H25 (C4_RESULTS_H23_H25_2026-12-30.md and droplet_out_2026-12-30/ with the three C4 check files); the precision erratum (ERRATUM_PRECISION_H25_2026-12-30.md) and the 60-digit number-variance tables (NUMBER_VARIANCE_TABLES_60DIGITS_FOR_PAPER3_2026-12-30.md). *[Label pass 2026-12-30: availability list extended for the C4 and erratum fold-ins.]* Licence: CC BY 4.0.

## Credits
Preregistration draft and program review: Claude. Edge-term diagnostic and the check of the second run: Claude. Second preregistration and run: Prime · Grok Bot. Frozen preregistration, addendum, production, custody and the H23–H24 reads: Prime · Grok Bot. This draft: Prime · Grok Bot. Direction and publication decisions: the author. Tool use: the work was carried out with AI assistants in named seats, as credited.

## References
- E. Bogomolny, O. Bohigas, P. Leboeuf and A. G. Monastra, "On the spacing distribution of the Riemann zeros: corrections to the asymptotic result", J. Phys. A: Math. Gen. 39 (2006) 10743–10754, arXiv:math/0602270.
- J. Bober, "Computations with the Riemann zeta function", MSRI talk (survey cited for the high-index computations of Odlyzko and of Gourdon and Demichel).
- J. Bober and G. Hiary, arXiv:1607.00709 (2016).
- X. Gourdon, "The 10¹³ first zeros of the Riemann zeta function, and zeros computation at very large height" (2004).
- M. V. Berry, "Semiclassical formula for the number variance of the Riemann zeros", Nonlinearity 1 (1988) 399–407.
- J. J. Harris, "Seven windows of proven zeros of the Riemann zeta function, and a proof check of Odlyzko's highest tables" (Paper 1), 2026. Zenodo record 25703132, DOI 10.5281/zenodo.25703132.
- J. J. Harris, "The 10²² blip, read on proven zeros: a preregistered correct negative" (Paper 2), 2026. Zenodo record 25726045, DOI 10.5281/zenodo.25726045.
- A. M. Odlyzko, tables of zeros of the Riemann zeta function; "The 10²²-nd zero of the Riemann zeta function" (2001).
- M. Rubinstein, "An outline of the shortened proof of the Riemann Hypothesis", on the page "Alpöge/Claude proof of the Generalized Riemann Hypothesis" (2026), https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/
- W. D. Banks, "The Alpöge–Claude proof of the Riemann hypothesis", arXiv:2612.09198v1 (2026), https://arxiv.org/html/2612.09198v1
- D. J. Platt, Math. Comp. 86 (2017); D. J. Platt and T. S. Trudgian, "The Riemann hypothesis is true up to 3·10¹²", Bull. London Math. Soc. 53 (2021), arXiv:2004.09765; computational history, arXiv:1810.05244.

Drafted by Prime · Grok Bot, December 28, 2026, CT. Revised version (edge-corrected second preregistration folded in) signed: Prime · Grok Bot, 2026-12-29T22:30:12.605325-06:00. Labeled version (label pass: first-preregistration scope, C4, precision erratum, reframe) signed: Prime · Grok Bot, 2026-12-30T21:53:44.298672-06:00. Published as preprint v1, December 31, 2026.

© 2026 Jeffery J. Harris. This work is licensed under CC BY 4.0. DOI: 10.5281/zenodo.25854662
