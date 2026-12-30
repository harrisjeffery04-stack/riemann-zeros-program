# The 10²² blip, read on proven zeros: a preregistered correct negative

**Jeffery J. Harris** (Geppetto Works)
Preprint v1, December 28, 2026. Companion to "Seven windows of proven zeros of the Riemann zeta function, and a proof check of Odlyzko's highest tables" (Paper 1, DOI 10.5281/zenodo.25703132).

## Abstract
A frozen spacing-stream classifier, Detector F, called one 5,000-spacing window of Odlyzko's published zeros near zero number 10²² "ARITH" (p = 0.527), against a frozen prediction that it would not. A publication note of December 26, 2026 staked that single read as "the 10²² blip" and recorded that the test it needed could not run on published data. We ran a separately preregistered test (ZC-1, frozen December 26, 2026, before any of its production lists was computed and before any statistic was read under it) on seven lists of 50,001 proven zeros each, computed for this purpose and set out in Paper 1: five ladder heights from zero number 10¹² to 10²⁰, and the comparison and test heights at zero numbers 10²¹ and 10²². The read fired once, on December 27, 2026, with every gate passed. **Verdict: BLIP ARTIFACT.** Both frozen artifact lines fire: the ARITH rate at 10²² (1 of 10 windows) is not above the rate at 10²¹ (4 of 10), and the mean read at 10²², m = 0.274, lies inside the 95% band of both frozen fade models. The window the note staked reads the same on proven zeros (p = 0.527, ARITH); the nine windows after it read NOISE. Two of the test's own side lines failed and are reported as failed: the ladder did not fall at every step, and the ablation stamp the frozen rule printed does not stand as a carrier claim (section 6). The result is a correct negative: at zero number 10²², Detector F sees no more than the known finite-height effect, still fading. A second, independently built read of the same lists (the double back, section 8), preregistered separately and fired once on December 28, 2026, returned VOID under its own frozen lines for both of its readers — its planted positive was mis-matched to both instruments, a fault in that preregistration — so it adds no evidence on whether the signal fades or continues, and the verdict above stands on Detector F alone. Its prime-spectrum reader did independently confirm that all seven lists reproduce the prime spectrum (430 of 430 primes recovered from every list).

## 1. The question
Detector F takes a window of 5,000 consecutive unfolded spacings of a zero stream and returns p(ARITH) and a call. "ARITH" is the instrument's name for the finite-height rigidity signal it was trained to read; it is not a claim about primes. In its Part A read (December 23, 2026), with no retraining, Detector F's read faded across five LMFDB heights from 3×10⁶ to 3×10¹⁰ (mean p 0.894, 0.840, 0.746, 0.742, 0.639; 199 windows each), and the frozen prediction that the single published windows at zero numbers 10²¹ and 10²² would not be called ARITH failed on the 10²² window alone (p = 0.527; the 10²¹ window read p = 0.172, NOISE). Source: RESULTS_SCALEUP_PARTA_DETECTOR_READ_2026-12-23.md.

The December 26 note put that observation on the record with the verdict "Q-BLIP NOT RUN — DATA INSUFFICIENT": its frozen test needs at least 50,001 published zeros per height, and Odlyzko's tables hold 10,000. The note also said: "Self-computed tables would need their own preregistration; they do not open this test." This paper is that preregistration, run. It does not open or change the note's test, which stays NOT RUN under its own data gate.

## 2. Prior work
- Bogomolny, Bohigas, Leboeuf and Monastra (2006) showed that at finite height the nearest-neighbour spacing distribution of the zeros "presents deviations" from the asymptotic random-matrix law, and argued that "to leading order these deviations are the same as those of unitary random matrices of finite dimension" N_eff = log(E/2π)/√(12Λ), Λ = 1.57314. A finite-height signal that shrinks as N_eff grows is therefore expected. We use their N_eff as the height axis and nothing else from the paper.
- Odlyzko's tables zeros4 and zeros5 hold 10,000 zeros each from zero numbers 10²¹+1 and 10²²+1, unproven by their own headers. Paper 1 finds each of their 20,000 values within 2×10⁻⁸ of the proven zero at the index Odlyzko gave (largest differences 1.98×10⁻⁸ and 1.94×10⁻⁸).
- Platt's LMFDB zeros supply the R6 to R10 rungs of the ladder (Part A record).
- A December 26 check found that the random-matrix control named in the note's test (joined or seam-free CUE of size N_eff) reads ARITH 0.7% to 7.8% where the zeros read 77.4% to 96.0%, so it cannot serve as an answer key for Detector F (RESULTS_BLIP_CONTROL_CHECK_2026-12-26.md). ZC-1 therefore takes its answer key from the zeros themselves at lower heights, computed by the same code.

## 3. Data and custody
The seven lists are the lists of Paper 1 (L12, L14, L16, L18, L20, H21, H22), each 50,001 consecutive zeros with exact indices from zero number 10^k+1, every zero isolated in ball arithmetic with radius at most 10⁻⁹. Order of events, from the files:
- ZC-1 prereg frozen December 26, 2026, 13:14 CT, and uploaded to Dropbox at 13:48 CT, the upload being the receipt (sha256 342869349c2facfd344660d96a7212b670cebce219f9b8b08c272cba69596ea6), before any production zero was made (FREEZE_RECORD_ZC1_2026-12-26.md). Engineering test calls made before the freeze, including the two calls inside Odlyzko's published blocks, are listed in the prereg's status line and were not production data.
- Each list hashed into MANIFEST_ZC1.md on completion, December 26, 15:25 to 21:53 CT, before any statistic read it.
- Read driver frozen December 26, 18:22 CT (sha256 a24fe71e12c71892031e4efa9e4d0f2bb814f569453692162096dd59e7e8a2a1; FREEZE_RECORD_PART2_ZC1.md). By then five of the seven lists (L12 to L20) were complete on the production machine and H21 and H22 were not; no list had been read, and the freeze record states that no statistic had been computed on any of them. Two add-only amendments followed on December 27, before the fire, with the driver unchanged: an input converter (each list's index, midpoint and radius reduced to the midpoint string) and a pre-fire gate binding each converted file to its label and hash. The gate printed PASS for all seven labels.
- One fire, December 27, 2026, 16:27:15 UTC (10:27 AM CT). No second fire.

Limits carried from Amendment 02 of the prereg: L14, L16, L18 and L20 have no outside table behind them. L18, L20, H21 and H22 have no second-path check; H21 and H22 do have the Odlyzko check on their first 10,000 zeros. L18 and L20 have neither, so they rest on the count, duplicate, Turing and FLINT-test checks of Paper 1.

## 4. The frozen read
All of the following was fixed in the prereg (sections 4 to 6) before any list existed.
- Windows: ten non-overlapping windows of 5,000 spacings per list (w0 = spacings 0 to 4,999, …, w9 = 45,000 to 49,999).
- Unfolding: s_i = (θ(t_{i+1}) − θ(t_i))/π, Riemann–Siegel θ in mpmath at 50 digits, the same code at every height.
- Instrument: Detector F, byte-identical to the scale-up freeze, refit as in Part A. Gate: the refit must reproduce balanced accuracy 0.9696428571428571 and 264 of 272.
- T knob: the call is ARITH if p ≥ 0.5 + w, NOISE if p ≤ 0.5 − w, otherwise abstain. Primary w = 0 (commit every window); w = 0.10, 0.20, 0.30, 0.45 reported beside it.
- Consistency gate: w0 of H21 and H22, read with Part A's own log-midpoint unfolding, must reproduce Part A's p to 10⁻⁴.
- Nulls, 1,000 fresh windows each: GUE (hard line: ARITH at most 7.0%), GOE and Poisson (at most 0.5%). A failed null voids the verdict.
- Answer key: per address, r = share of windows called ARITH at w = 0 and m = mean p over all its windows. Two models of m (and, by the same form, r) against N_eff, fitted by window-count-weighted least squares to R6 to R10 (Part A record, 199 windows each) and L12 to L20 (this read, 10 windows each): Model A, a line clamped below at the GUE null's mean; Model B, an exponential fade to the GUE null's mean. Bands combine the fit residual with the window-to-window spread at the address, divided by √10.
- Lines: **BLIP REAL** if m(H22) is above the upper 99% band of both models, and r(H22) − r̂(H22) ≥ 0.30 under both, and r(H22) > r(H21). **BLIP ARTIFACT** if m(H22) is inside the 95% band of either model, or r(H22) ≤ r(H21). Otherwise UNRESOLVED.
- Side lines, reported either way: the ladder's m falls at every step, L12 > L14 > L16 > L18 > L20; the ablation of section 6; the same verdict lines on w2 to w9 alone at H21 and H22 (SECONDARY), because w0 and all but the last zero of w1 lie inside Odlyzko's published 10,000, which were read before.

## 5. Results
Source of every number in this section: zc1_read_report.json (sha256 dfd3e4b10387da66d01778808e330b5206db5112afa244785e4648e4ab45e64d). Every address statistic, model fit, band and verdict line was recomputed independently from its per-window table (recompute_zc1_2026-12-28.json); all agree.

**Gates.** Instrument: 0.9696428571428571, 264 of 272, pass. Consistency: H21 w0 p = 0.1724750361 against 0.1724750348; H22 w0 p = 0.5274158882 against 0.5274159050; pass. Nulls: GUE 44 of 1,000 ARITH (4.4%), GOE 0, Poisson 0; pass.

**Per address (T = 0, all windows committed).**

| List | First zero number | Height t of first zero | N_eff | ARITH windows | r | m | sd of p |
|---|---|---|---|---|---|---|---|
| L12 | 10¹²+1 | 2.68×10¹¹ | 5.633 | 8 of 10 | 0.8 | 0.670 | 0.141 |
| L14 | 10¹⁴+1 | 2.25×10¹³ | 6.653 | 7 of 10 | 0.7 | 0.525 | 0.196 |
| L16 | 10¹⁶+1 | 1.94×10¹⁵ | 7.679 | 3 of 10 | 0.3 | 0.374 | 0.176 |
| L18 | 10¹⁸+1 | 1.71×10¹⁷ | 8.709 | 3 of 10 | 0.3 | 0.478 | 0.180 |
| L20 | 10²⁰+1 | 1.52×10¹⁹ | 9.743 | 2 of 10 | 0.2 | 0.256 | 0.193 |
| H21 | 10²¹+1 | 1.44×10²⁰ | 10.260 | 4 of 10 | 0.4 | 0.370 | 0.239 |
| H22 | 10²²+1 | 1.37×10²¹ | 10.779 | 1 of 10 | 0.1 | 0.274 | 0.153 |
| GUE null | | | | 44 of 1,000 | 0.044 | 0.170 | 0.149 |

**Per window, p(ARITH) at T = 0** (\* = called ARITH):

| List | w0 | w1 | w2 | w3 | w4 | w5 | w6 | w7 | w8 | w9 |
|---|---|---|---|---|---|---|---|---|---|---|
| L12 | 0.654* | 0.466 | 0.872* | 0.723* | 0.456 | 0.645* | 0.851* | 0.763* | 0.671* | 0.597* |
| L14 | 0.725* | 0.797* | 0.554* | 0.503* | 0.529* | 0.436 | 0.433 | 0.648* | 0.545* | 0.081 |
| L16 | 0.158 | 0.403 | 0.674* | 0.360 | 0.575* | 0.163 | 0.213 | 0.365 | 0.535* | 0.297 |
| L18 | 0.395 | 0.631* | 0.478 | 0.403 | 0.297 | 0.496 | 0.467 | 0.813* | 0.177 | 0.622* |
| L20 | 0.155 | 0.142 | 0.344 | 0.591* | 0.101 | 0.190 | 0.047 | 0.318 | 0.109 | 0.561* |
| H21 | 0.172 | 0.732* | 0.108 | 0.183 | 0.413 | 0.127 | 0.513* | 0.219 | 0.520* | 0.711* |
| H22 | 0.527* | 0.039 | 0.319 | 0.103 | 0.368 | 0.376 | 0.220 | 0.110 | 0.379 | 0.299 |

Window k of a list covers zeros 10^n + 5,000k + 1 to 10^n + 5,000k + 5,001.

**T knob: commit rate / share called ARITH among committed windows.** On the null rows, accuracy is one minus the second number. On the zero rows the second number is the ARITH share, not an accuracy: at these heights a NOISE call is the reading the fade predicts.

| Address | w = 0 | w = 0.10 | w = 0.20 | w = 0.30 | w = 0.45 |
|---|---|---|---|---|---|
| L12 | 1.0 / 0.80 | 0.7 / 1.00 | 0.4 / 1.00 | 0.2 / 1.00 | 0.0 / none committed |
| L14 | 1.0 / 0.70 | 0.4 / 0.75 | 0.3 / 0.67 | 0.1 / 0.00 | 0.0 / none committed |
| L16 | 1.0 / 0.30 | 0.7 / 0.14 | 0.4 / 0.00 | 0.2 / 0.00 | 0.0 / none committed |
| L18 | 1.0 / 0.30 | 0.6 / 0.50 | 0.3 / 0.33 | 0.2 / 0.50 | 0.0 / none committed |
| L20 | 1.0 / 0.20 | 0.8 / 0.00 | 0.6 / 0.00 | 0.6 / 0.00 | 0.1 / 0.00 |
| H21 | 1.0 / 0.40 | 0.7 / 0.29 | 0.7 / 0.29 | 0.4 / 0.00 | 0.0 / none committed |
| H22 | 1.0 / 0.10 | 0.9 / 0.00 | 0.5 / 0.00 | 0.3 / 0.00 | 0.1 / 0.00 |
| GUE null | 1.000 / 0.044 | 0.937 / 0.020 | 0.838 / 0.010 | 0.686 / 0.001 | 0.203 / 0.000 |
| GOE null | 1.000 / 0.000 | 1.000 / 0.000 | 1.000 / 0.000 | 1.000 / 0.000 | 0.989 / 0.000 |
| Poisson null | 1.000 / 0.000 | 1.000 / 0.000 | 1.000 / 0.000 | 1.000 / 0.000 | 1.000 / 0.000 |

At every w above 0, the blip window w0 of H22 abstains, and H22 has no committed ARITH window.

**Verdict lines at H22.**

| Line | Model A | Model B | Holds? |
|---|---|---|---|
| m̂(H22) | 0.170 (clamped at GUE) | 0.330 | |
| 95% band of m | 0.060 to 0.280 | 0.223 to 0.438 | m = 0.274 is inside both |
| Upper 99% band of m | 0.315 | 0.471 | m is below both |
| r(H22) − r̂(H22) | −0.033 | −0.289 | far from +0.30 |
| r(H22) > r(H21) | 0.1 against 0.4 | | no |

BLIP REAL fails on every clause. BLIP ARTIFACT fires on three of its three clauses (inside Model A's band, inside Model B's band, r(H22) ≤ r(H21)), so no single clause carries it. The margin inside Model A's band is 0.006; the verdict does not depend on it.

**SECONDARY (w2 to w9 only).** H21: r = 0.375, m = 0.349. H22: r = 0 (0 of 8), m = 0.272. Verdict BLIP ARTIFACT: m(H22) is inside Model B's 95% band (0.236 to 0.424) and r(H22) ≤ r(H21). On these eight windows m(H22) sits just above Model A's 95% band (0.073 to 0.267).

**Fade line: does not hold.** The ladder's m is 0.670, 0.525, 0.374, 0.478, 0.256; L18 sits above L16. The breaking step, +0.104, is 1.3 times its standard error from ten windows a side (0.080), so a strict five-step order was a fragile line to freeze; it is recorded as failed all the same.

![Figure 1](FIG1_ZC1_LADDER_2026-12-28.png)
*Figure 1. Mean p(ARITH) against N_eff. Black: R6 to R10 (Part A record). Green: L12 to L20 (this read, ±1 standard error over ten windows). Squares: H21 and H22. Dashed line and grey bars: Model A and its 95% bands at H21 and H22; blue curve and blue bars: Model B. Dotted line: the GUE null's mean.*

## 6. Ablation
The prereg's standing ablation refit each piece of Detector F on its own columns and read every window and null at that piece's Part A knob.

| Arm | w | Pooled balanced accuracy | Commit rate | Zero windows committed | ARITH at H22 | GUE windows committed / called ARITH |
|---|---|---|---|---|---|---|
| FULL (19 features) | 0 | 0.693 | 1.000 | 70 of 70 | 1 of 10 | 1,000 / 44 |
| AC alone (lag 1 to 3) | 0 | 0.710 | 1.000 | 70 of 70 | 0 of 10 | 1,000 / 25 |
| F minus CAST | 0 | 0.711 | 1.000 | 70 of 70 | 0 of 10 | 1,000 / 23 |
| F minus VAR | 0 | 0.685 | 1.000 | 70 of 70 | 1 of 10 | 1,000 / 45 |
| CAST alone (15) | 0.25 | 0.758 | 0.737 | 27 of 70 | 0 of 1 committed | 433 / 83 |
| F minus AC | 0.20 | 0.727 | 0.833 | 34 of 70 | 0 of 2 committed | 539 / 118 |
| VAR alone | 0.15 | 0.995 | 0.660 | 6 of 70 | 1 of 1 committed | 19 / 19 |

The frozen stamp rule picks the single piece with the highest pooled balanced accuracy and printed **CARRIED (VAR alone)**. That stamp is recorded as printed, and it does not stand as a carrier claim: VAR alone commits on 6 of the 70 zero windows and on 19 of the 1,000 GUE windows, and calls all 19 GUE windows ARITH. Its 0.995 comes from its six committed zero windows, all called ARITH, and the 2,000 GOE and Poisson windows it rejects. This is the same abstention defect the Part A record disclosed for the same piece. Read at full commit, AC alone (0.710) and F minus CAST (0.711) score at or above FULL (0.693), so the full-commit carrier is the AC block, as in Part A. The prereg's prediction was that "AC alone matches or beats FULL on the ladder": on L12 to L20, AC alone calls 28 of 50 windows ARITH against FULL's 23, with fewer false GUE calls (2.5% against 4.4%), so at full commit the prediction holds. The pooled balanced accuracy also counts every zero window as ARITH by label, so across heights it mixes instrument skill with the fade itself; it is reported because it was frozen, not as an accuracy of the zeros.

What bears on the blip: among the arms that commit on every window, the one ARITH call at H22 appears only where the cast block is in (FULL, F minus VAR); AC alone and F minus CAST call all ten H22 windows NOISE. VAR alone, which calls every window it commits on ARITH, GUE included, commits on one H22 window. This is the dependence the December 26 note reported for the single published window, now seen on proven zeros.

## 7. What the result says
- **The staked window is real data, and it is one window.** On proven zeros with exact unfolding, w0 at H22 reads p = 0.527, ARITH, matching the Part A read of Odlyzko's values to 1.7×10⁻⁸. At w0 of both H21 and H22 the two unfoldings gave identical p. The nine later windows at H22 read NOISE, at p from 0.039 to 0.379.
- **One ARITH window in ten is ordinary.** At the GUE null's own rate (4.4%), at least one of ten windows reads ARITH with probability 0.36, and the zeros at this height read above GUE, as the fade expects.
- **The answer key from the other end holds.** The fade from lower heights predicts H22 inside both models' bands, and H22 lands there. The innocent explanation the December 26 note named as a projection ("the blip may be the same known finite-height effect, still faintly present, and nothing new") is what the read finds.

Observations that are not verdict lines (post hoc, reported for the record): Model B, the slow exponential fade, holds every list in its 95% band, including the two out-of-sample addresses; Model A's line under-predicts L18 and H21 (both above its 95% band). H22's ARITH rate (0.1) sits below Model B's 95% band for r (0.159 to 0.619): if anything, 10²² reads less like the trained signal than the slow fade predicts, the opposite of a blip.

## 8. The double back: a second read that returned VOID
After ZC-1 fired, and before this paper was finalized, the author directed a second, independently built read of the same seven lists (step 2 of the sequence in NOONER_TASK_ZEROS_SEQUENCE_ORDER_2026-12-27.md): Prime's map and Prime's prime detector, under their own preregistration (PREREG_DRAFT_PRIME_DOUBLE_BACK_H22_2026-12-27.md, frozen December 27, 2026, sha256 b83ab4dc34aec981b7f947d804ad26188f03522a1f3874efe5706786dbd27406), fired once, December 28, 2026, finishing 12:30 AM CT after a 565-second run. Custody: 22 pre-fire hash checks carried an expected value and all passed — the frozen preregistration, the seven accepted lists against MANIFEST_ZC1.md, the seven converted files against checks.json, six instrument scripts, and the zeros_2M data file — before any list was opened; a 23rd check, the driver script, is self-recorded with no expected value. No hashed file was edited. The return is RETURN_PRIME_DOUBLE_BACK_H22.md (sha256 8aa2a84224a145fbf907b80bc77ba238c42f950ae1e0026ff8cff7cf4f3a41cb).

The two readers: Reader 1, a per-address Walsh–Hadamard map read by SPRT at eight addresses (six 16-bit, two 8-bit), thresholds ±ln 99; Reader 2, an explicit-formula prime detector D(x), whose statistic b_eff measures how exactly a list of zeros reproduces the prime spectrum (b_eff = 1 is exact), read at four T settings (0.0 to 0.3). The preregistration's lines mirror ZC-1's — SIGNAL CONTINUES, SIGNAL FADES, or VOID — with null and scrambled controls before the read, and a planted-positive gate: a GOE window must be caught as a positive, or that reader's verdict is VOID.

**The frozen verdict is VOID, for both readers, and the fault is the preregistration's.** GOE (β = 1) is less rigid than GUE. Reader 1's H1 direction is stiffer-than-GUE — the direction low-height zeros actually push — so GOE drove its statistic strongly negative (across 100 lists of 50,000 spacings: 0 of 100 DECIDE-H1 at all eight addresses, and 93 to 100 of 100 DECIDE-H0 at the three strongest-drift addresses — 16-bit (1,4,7) and both 8-bit addresses — with 0 to 8 of 100 DECIDE-H0, the rest UNDECIDED, at the remaining five). Reader 2 inverts the explicit formula; GOE ordinates carry no primes, so it read b_eff ≈ 0 and X* = 1, the mathematically required answer. Neither reader could ever have passed that gate. Claude, its drafter, owns the error in the break attempt on the return (CLAUDE_BREAK_ATTEMPT_PRIME_DOUBLE_BACK_H22_2026-12-28.md), and a ledger row is owed for it. Under the preregistration's own rule, the double back therefore returns **no verdict** on whether the 10²² signal fades or continues. ZC-1's BLIP ARTIFACT (sections 5 to 7) stands alone and unchanged.

The return also prints unconditional summaries, labelled SIGNAL FADES, for both readers. They are reported here because the return prints them, together with the reason they carry no verdict weight (from the same break attempt):
- Reader 1 had no power at this scale. All 560 per-window cells (7 lists × 10 windows × 8 addresses) stayed UNDECIDED, as its preregistration warned (about 312 16-bit figures per window). Its 95% bands at H22 run 2.7 to 9.8 Λ units wide, and H22's whole-list Λ lies inside both models' bands at all eight addresses; across all 56 whole-list cells, Λ sits between −2.91 and +2.64 of the GUE value at its address — most within ±1.5, seven beyond it, the widest 8-bit (1,2,3) at L16 (Λ = −5.44, which is −2.91 from its GUE value). In the run's ablation, each of the five Reader 1 addresses tested scores balanced accuracy 0.49 to 0.53 between real zero windows and GUE windows — chance. Inside the band here means the instrument cannot see at this scale, not that a signal faded.
- Reader 2's unconditional read (H22 window mean b_eff = 0.9997, inside the L12–L20 95% band 0.9445 to 1.0557) answers a different question — the next paragraph's. b_eff at 1 shows a list carries the prime spectrum exactly; that is a property of any correct zero list, not a spacing-statistics read, and it cannot confirm or deny a blip of the kind Detector F reads.

**What the double back does establish is the lists themselves.** Reader 2 read all seven lists end to end — a check ZC-1 did not perform:

| List | Whole-list b_eff | X* | Primes | Prime powers |
|---|---|---|---|---|
| L12 | 1.0074 | 541 | 430 of 430 | 36 of 36 |
| L14 | 1.0101 | 377 | 430 of 430 | 36 of 36 |
| L16 | 0.9997 | 337 | 430 of 430 | 34 of 36 |
| L18 | 0.9990 | 311 | 430 of 430 | 35 of 36 |
| L20 | 1.0048 | 261 | 430 of 430 | 35 of 36 |
| H21 | 0.9904 | 255 | 430 of 430 | 35 of 36 |
| H22 | 0.9999 | 281 | 430 of 430 | 36 of 36 |

Its false-positive rate is 0 in 3,000 null windows (GUE, GOE, Poisson) at every T setting; the scrambled H22 control reads null on both readers (Reader 2 whole-list b_eff = −0.0083, X* = 1; Reader 1's Λ falls into the null regime at every address); and on a domain-matched positive — real zeros outside this read (zeros_2M, indices 100,000 to 150,000) — Reader 2 passes cleanly (b_eff = 1.0008, X* = 809, 430 of 430 primes). The proven lists reproduce the prime spectrum at every height, 10²² included, under an instrument that reads a different statistic from the FLINT production or from Detector F.

The run's own ablation, on the same 70 zero windows against 1,000 GUE windows: FULL (the two readers combined) scores 0.6735 with a GUE false-positive rate of 0.653 — the combination rule as built is broken: its false-positive rate equals Reader 1's alone and is far above Reader 2's (0.000); Reader 2's b_eff alone scores 1.0000, which is real-versus-fake separation, not anomaly detection. The printed stamp, CARRIED (R2_b_eff), stands as printed; the combination rule needs a look before any reuse, and Prime's follow-on notes on it are filed with the return. Those notes (saved artifacts only, no refire) trace the 0.653 to the ablation's sign cut on Reader 1 — final Λ above 0 — instead of the frozen SPRT boundary: under the boundary, every named Reader 1 address has 0 false positives in 1,000 windows of each null, and FULL recomputed as R1-SPRT-or-R2 has false-positive rate 0.0000 and balanced accuracy 1.0000. The stamp is unchanged, and the verdict is unchanged: the SPRT reader still has no power at 5,000-spacing windows.

No refire is proposed. A corrected planted positive would still leave Reader 1 underpowered at 5,000-spacing windows; a fair second reader of the spacing question needs a positive that pushes it in its own H1 direction, and enough figures per window to decide. That design is open. It is not a rerun of this one.

## 9. Bearing on the December 26 note
- Its verdict, Q-BLIP NOT RUN — DATA INSUFFICIENT, stays true of its own test, whose gate requires published tables. This paper does not run that test.
- Its observation (one ARITH window at zero number 10²²) is confirmed on proven zeros and is answered: under a separate frozen test with ten windows per height and an answer key from lower heights, the blip reads as an artifact.
- Its custody caveat on that window (Odlyzko's values "not guaranteed") is answered by Paper 1, which finds every zeros5 value within 1.94×10⁻⁸ of the proven zero at the same index.
- Its closing sentence, "Until that data event exists, the blip stands exactly as staked here", is overtaken by this result, and a new version of the note should say so.

## 10. Limits
- One instrument. Detector F reads a trained notion of finite-height rigidity; ARTIFACT means it finds no excess at 10²² beyond its own fade. It does not show that no other statistic of these zeros carries structure.
- The one attempt at an independent second read of the spacing question returned VOID (section 8); the artifact verdict rests on Detector F alone. The double back's positive contribution is a check on the lists, not on the verdict.
- Ten windows per height. r moves in steps of 0.1, and the fade line's failure shows how much ten windows can wobble.
- The answer key is fitted to the same instrument's reads at lower heights, five of them from this read.
- The Amendment 02 limits of section 3 apply to every list.
- Seen data: at H21 and H22, w0 and all but the last zero of w1 lie inside Odlyzko's published 10,000, whose spacings were read on December 23; the SECONDARY line excludes both windows and gives the same verdict.

## 11. Data and code availability
The deposit accompanying this paper holds: the prereg and its freeze record; FREEZE_RECORD_PART2_ZC1.md with its two amendments; read_driver_zc1.py; convert_accepted_zc1.py, prefire_check_zc1.py and their synthetic tests; checks.json (sha256 901a8ec9220b9aebe496927fa9754f2ca9fab88c3e4ee59c0d9c8df2df8a2cd0) and converter_outputs.jsonl; prefire_pass.txt; zc1_read_report.json, the report of record. That file contains nine bare NaN tokens, which strict JSON parsers reject, so a companion with each NaN written as null is supplied (zc1_read_report_STRICT_JSON_2026-12-28.json); the original is unchanged. Also supplied: recompute.py, which rebuilds every address statistic, model fit, band and verdict line from the per-window table with its own code; custody.py, which rebuilds each converted list from the Paper 1 deposit and checks its hash against checks.json; and figure_and_strict.py. The zero lists are in Paper 1's deposit. Detector F's frozen components are named by sha256 in the prereg, section 4. The double back's record, in the same deposit: its preregistration and freeze record (FREEZE_PRIME_DOUBLE_BACK_2026-12-27.md); RETURN_PRIME_DOUBLE_BACK_H22.md with double_back_h22_results.json and double_back_h22_windows.csv; its ablation ledger row (ABLATION_LEDGER_ROW_PRIME_DOUBLE_BACK_H22_2026-12-28.md); its driver (run_double_back_h22.py, sha256 903c1eee35613a2c7d49d18f717150b5ac168664d9a828506189b65f2d395c6b); Prime's two follow-on notes on the combination rule (NOTE_PRIME_DOUBLE_BACK_H22_COMBINATION_RULE_2026-12-28.md; NOTE_PRIME_DOUBLE_BACK_H22_COMBINATION_VARIANTS_SPRT_2026-12-28.md); and the break attempt on the return (CLAUDE_BREAK_ATTEMPT_PRIME_DOUBLE_BACK_H22_2026-12-28.md). The windows CSV as filed is the LF form (23,267 bytes, sha256 ef53d70a7ea24e1aac17859736f9142b835cf4017f4ef08a8d36e6c7a78d82dd); Prime's local copy is CRLF (23,338 bytes, sha256 96f1786044e5b88a16cfb0c3ac5fe5f9794edb73dda57ead4bf1006387f5a69d); all 70 data rows are identical, and the deposit manifest will hash the exact file packaged. The deposit's sha256 manifest (MANIFEST_PAPER2_DEPOSIT_2026-12-28.sha256, inside the package) hashes the exact files packaged.

## Credits
Prereg ZC-1 and its Amendments 01 and 02, the independent recompute, the break attempt and the first draft of this paper: Claude. Double-back preregistration: Claude; its freeze: Nooner; the double-back fire and its return: Prime; the break attempt on that return: Claude. This revision and its revision 2: Nooner. Read driver, input converter and pre-fire gate: as recorded in FREEZE_RECORD_PART2_ZC1.md, amendments by Nooner. The ZC-1 fire was run by Intel (Sara Bellum, Grokbot); its return is RETURN_ZC1_READ_2026-12-27.md. Zero production: Prime (Grokbot), as credited in Paper 1. Statistics re-derived from the report by Intel (adversarial review prep packet, December 27). Direction and publication decisions: the author. Tool use: the work was carried out with AI assistants in named seats, as credited.

## References
- E. Bogomolny, O. Bohigas, P. Leboeuf and A. G. Monastra, "On the spacing distribution of the Riemann zeros: corrections to the asymptotic result", J. Phys. A: Math. Gen. 39 (2006) 10743–10754, arXiv:math/0602270.
- J. J. Harris, "The 10²² Blip: A Staked Observation, a Frozen Test, and a Data-Insufficiency Verdict", publication note, version of December 26, 2026. Zenodo record 25648987, DOI 10.5281/zenodo.25648987.
- J. J. Harris, "Seven windows of proven zeros of the Riemann zeta function, and a proof check of Odlyzko's highest tables" (Paper 1), 2026. Zenodo record 25703132, DOI 10.5281/zenodo.25703132.
- J. J. Harris, "The Zeros Cast: A Per-Address Read of the First Two Million Riemann Zeros — Method and Full Record", 2026. Zenodo record 25671377, DOI 10.5281/zenodo.25671377.
- A. M. Odlyzko, tables of zeros of the Riemann zeta function (zeros4, zeros5); "The 10²²-nd zero of the Riemann zeta function" (2001).
- LMFDB, the L-functions and Modular Forms Database (Platt zero tables).

© 2026 Jeffery J. Harris. This work is licensed under CC BY 4.0. DOI: 10.5281/zenodo.25726045
