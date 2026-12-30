# Phase-lock read on the ZC-1 zeros at H23, H24 and H25 (resumed run)

Signed: Prime · Grok Bot · 2026-12-30 (America/Chicago)
Resumed on Jeff's go, Dec 30, 2026, 3:18 AM CT. Paper only; nothing published or sent. Add-only.
The frozen `PRE_RUN_RECORD.md` (frozen 2026-12-29 02:01 CT, SHA-256 `2bce8465d55f2c26b20e9ca282cd75214cb9c6cba9ee62d7311cd2d640bcd5db`) was checked before and after and is unchanged.

Each list is 50,001 consecutive zeros at index 10^k + 1, each isolated in ball arithmetic.

## 1. What was interrupted, and what was resumed
- On Dec 29 the frozen driver `run_phase_coherence_H23_H24.py` (SHA-256 `66878241…e473`) logged `[H23] done … R2=0.00990 R3=0.01292 R5=0.01450 comp=0.00028 primes>Z999=12/95` in `run_H23_H24.log`, then stopped before H24. The driver writes its JSON only after both lists, so no H23/H24 results file existed.
- On Dec 30 the same driver was rerun unchanged (`run_H23_H24_resume_2026-12-30.log`). H23 reproduced the interrupted line exactly. H24 completed. Output: `phase_coherence_results_H23_H24.json`.
- H25 was not in the frozen record. It was run as an extension, `run_phase_coherence_H25_ext.py`, which imports the frozen driver and calls its own `load_from`, `run_one` and `header`. List index 9 continues the frozen index rule. Output: `phase_coherence_results_H25.json`.
- Probe code `reused/run_phase_coherence.py` SHA-256 `30a05e8a…2be9`, unchanged. All input hashes matched before the run (see `INPUTS_AND_CODE_SHA256_BEFORE.txt`).
- Record note: the seed table in the frozen record lists H23 scrambled 20261435 / Poisson 20261535 and H24 20261436 / 20261536. Those numbers are 100 higher than the record's own rule (scrambled = 20261228 + 100 + li, Poisson = 20261228 + 200 + li). The code follows the rule: H23 20261335 / 20261435, H24 20261336 / 20261436, H25 20261337 / 20261437. The record was not edited.

## 2. Whole-list coherence
Rayleigh mean R = 0.003963. Z lines: 99% 2.1460, 99.9% 2.6283.

| List | R(2) | R(3) | R(5) | R(7) | mean R(p≤50) | mean R(primes≤500) | mean R(prime powers) | mean R(composites) | mean R(half-integers) | SNR primes/composites | primes > Z_99.9 | primes > Z_99 | powers > Z_99.9 | composites > Z_99.9 | half-integers > Z_99.9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L12 | 0.01999 | 0.02581 | 0.02939 | 0.03011 | 0.02607 | 0.01662 | 0.00738 | 0.00027 | 0.00039 | 61.74 | 85/95 | 95 | 3/19 | 0/385 | 0/499 |
| L14 | 0.01697 | 0.02194 | 0.02488 | 0.02540 | 0.02211 | 0.01412 | 0.00626 | 0.00027 | 0.00035 | 53.20 | 58/95 | 95 | 2/19 | 0/385 | 0/499 |
| L16 | 0.01464 | 0.01888 | 0.02158 | 0.02211 | 0.01912 | 0.01222 | 0.00539 | 0.00025 | 0.00038 | 47.99 | 39/95 | 66 | 0/19 | 0/385 | 0/499 |
| L18 | 0.01302 | 0.01678 | 0.01897 | 0.01952 | 0.01687 | 0.01080 | 0.00477 | 0.00027 | 0.00041 | 40.25 | 30/95 | 47 | 0/19 | 0/385 | 0/499 |
| L20 | 0.01132 | 0.01516 | 0.01700 | 0.01728 | 0.01507 | 0.00962 | 0.00430 | 0.00027 | 0.00041 | 35.63 | 20/95 | 36 | 0/19 | 0/385 | 0/499 |
| H21 | 0.01138 | 0.01427 | 0.01608 | 0.01637 | 0.01435 | 0.00917 | 0.00404 | 0.00028 | 0.00040 | 33.02 | 16/95 | 30 | 0/19 | 0/385 | 0/499 |
| H22 | 0.01040 | 0.01352 | 0.01523 | 0.01576 | 0.01363 | 0.00873 | 0.00386 | 0.00028 | 0.00039 | 30.97 | 14/95 | 29 | 0/19 | 0/385 | 0/499 |
| **H23** | 0.00990 | 0.01292 | 0.01450 | 0.01506 | 0.01300 | 0.00831 | 0.00371 | 0.00028 | 0.00038 | 29.55 | 12/95 | 24 | 0/19 | 0/385 | 0/499 |
| **H24** | 0.00958 | 0.01243 | 0.01387 | 0.01434 | 0.01247 | 0.00794 | 0.00355 | 0.00026 | 0.00035 | 30.70 | 10/95 | 20 | 0/19 | 0/385 | 0/499 |
| **H25** | 0.00867 | 0.01197 | 0.01325 | 0.01383 | 0.01188 | 0.00757 | 0.00337 | 0.00025 | 0.00035 | 30.22 | 8/95 | 17 | 0/19 | 0/385 | 0/499 |

Primes above the 99.9% line: H23: 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41. H24: 3, 5, 7, 11, 13, 17, 19, 23, 29, 31. H25: 3, 5, 7, 11, 13, 17, 19, 23. As at H20–H22, p = 2 sits below the 99.9% line at these heights, because its Landau amplitude log 2 / √2 is smaller than for p = 3.

Prime powers, including the p² values (G1_logp_quantum_graph peaks sit at p², not p):

| List | 4 | 9 | 25 | 49 | 121 | 169 | 289 | 361 |
|---|---|---|---|---|---|---|---|---|
| H23 | 0.00700 | 0.00752 | 0.00650 | 0.00559 | 0.00455 | 0.00421 | 0.00345 | 0.00337 |
| H24 | 0.00672 | 0.00715 | 0.00627 | 0.00536 | 0.00419 | 0.00379 | 0.00343 | 0.00280 |
| H25 | 0.00658 | 0.00693 | 0.00588 | 0.00511 | 0.00403 | 0.00365 | 0.00309 | 0.00281 |

No prime power clears the 99.9% line at H23, H24 or H25 (0/19 each).

### Controls
| List | scrambled R(2) | scrambled mean R(p≤50) | scrambled mean R(primes≤500) | scrambled mean R(composites) | scrambled primes > Z_99.9 | Poisson mean R(primes≤500) | Poisson mean R(composites) | Poisson primes > Z_99.9 |
|---|---|---|---|---|---|---|---|---|
| H23 | 0.00321 | 0.00148 | 0.00161 | 0.00176 | 0/95 | 0.00417 | 0.00395 | 0/95 |
| H24 | 0.00188 | 0.00194 | 0.00177 | 0.00182 | 0/95 | 0.00384 | 0.00397 | 0/95 |
| H25 | 0.00096 | 0.00163 | 0.00167 | 0.00168 | 0/95 | 0.00442 | 0.00394 | 0/95 |

On both controls, primes and composites read the same: no prime selectivity. Scrambling the order of the same gaps removes the prime spikes.

### Per-window (10 windows of 5,001 zeros)
| List | window mean R(2) | sd | window mean R(p≤50) | window mean R(composites) | window mean SNR | windows with any prime > Z_99.9 |
|---|---|---|---|---|---|---|
| H23 | 0.01039 | 0.00299 | 0.01303 | 0.00298 | 2.83 | 0/10 |
| H24 | 0.01058 | 0.00160 | 0.01253 | 0.00295 | 2.75 | 0/10 |
| H25 | 0.00907 | 0.00345 | 0.01194 | 0.00293 | 2.64 | 0/10 |

### Absolute phase and Landau comparison
| List | log(T0/2π) | obs/pred p=2 | p=3 | p=5 | p=7 | mean obs/pred, primes + powers ≤ 500 | corr(obs, pred) | slope log R vs log p | slope log R vs log(p/log²p) | absolute phase at p = 2, 3, 5 |
|---|---|---|---|---|---|---|---|---|---|---|
| H23 | 49.086 | 0.992 | 1.000 | 0.989 | 1.005 | 1.002 | 0.9994 | −0.211 | −0.495 | −3.139, +3.136, −3.139 |
| H24 | 51.343 | 1.004 | 1.006 | 0.990 | 1.001 | 1.005 | 0.9990 | −0.214 | −0.504 | −3.140, +3.135, −3.136 |
| H25 | 53.602 | 0.948 | 1.012 | 0.987 | 1.008 | 0.993 | 0.9988 | −0.216 | −0.512 | +3.140, +3.135, +3.140 |

The absolute phase stays at π at the small primes. The H25 R(2) ratio 0.948 is the known main-term-only Landau R(2) miss at H25 (−5.18%), traced earlier to the finite-list edge term from the two end zeros (edge-corrected prereg, Dec 29). It is reported here as measured; this read does not restamp that record.

Precision: shifted float64 offsets vs exact mpmath phases, max abs diff 8.9e-15 (H23), 1.2e-14 (H24), 2.9e-14 (H25). Naive float64 ordinates give a fake R = 1.0.

### Cross-check with the prereg reads (planned read 7)
| List | this read R(2), R(3), R(5) | prereg read Landau R(2), R(3), R(5) |
|---|---|---|
| H23 | 0.00990353, 0.01292048, 0.01449907 | 0.00990353, 0.01292048, 0.01449907 |
| H24 | 0.00958416, 0.01242870, 0.01387290 | 0.00958416, 0.01242870, 0.01387290 |
| H25 | 0.00866664, 0.01197477, 0.01325282 | 0.00866664, 0.01197477, 0.01325282 |

All agree to the printed digits.

## 3. Fade slope (planned read 6)
Fit of log mean R(p≤50) against log log(T0/2π). A slope of −1 means the lock fades as 1/log T. The product mean R(p≤50) · log(T0/2π) is constant under that law.

| Range | slope | R² of fit | product mean | product sd | product range / mean |
|---|---|---|---|---|---|
| L12..H22 (prior) | −0.9994 | 0.99998 | 0.63851 | 0.00076 | 0.31% |
| L12..H24 | −0.9987 | 0.99997 | 0.63861 | 0.00087 | 0.35% |
| L12..H25 | −1.0003 | 0.99996 | 0.63842 | 0.00102 | 0.52% |
| H23..H25 only | −1.0203 | 0.99697 | 0.63821 | 0.00168 | 0.52% |

Product by height: L12 0.63800, L14 0.63928, L16 0.63799, L18 0.63851, L20 0.63780, H21 0.63981, H22 0.63817, H23 0.63789, H24 0.64003, H25 0.63671.

The fade continues as 1/log T through H25. The prime-to-composite contrast stays near 30× (29.55, 30.70, 30.22), and no composite or half-integer fires at any height.

## 4. Operator-signature section
The operator hunter's Addendum 03 phase-lock gate (`phase_lock_gate.py`, SHA-256 `44dadfff…328c`) scores a spectrum by the Landau–Gonek prime detector D(x), x = 2..3000: b_eff = ⟨D, Λ⟩/⟨Λ, Λ⟩ (1 = exact von Mangoldt lock), X* = last x before the first wrong prime/non-prime call at D > 0.35, and σ_off. The gate's own `compute_D` casts ordinates to float64, which destroys the phases at these heights, so this section uses the precision-safe form of the same D(x) from Reader 2 of `run_double_back_h22.py` (SHA-256 `903c1eee…95c6b`): mpmath offsets and base phases. Script: `operator_signature_read.py`. Descriptive; no new threshold.

| List | b_eff | X* | prime hits | prime-power hits | false alarms | σ_off | scrambled b_eff (X*) | Poisson b_eff (X*) |
|---|---|---|---|---|---|---|---|---|
| L12 | 1.0074 | 541 | 430/430 | 36/36 | 471 | 0.6774 | −0.0104 (1) | +0.0223 (1) |
| L14 | 1.0101 | 377 | 430/430 | 36/36 | 533 | 0.8884 | +0.0003 (1) | +0.0350 (1) |
| L16 | 0.9997 | 337 | 430/430 | 34/36 | 611 | 1.0892 | −0.0078 (1) | +0.0050 (1) |
| L18 | 0.9990 | 311 | 430/430 | 35/36 | 615 | 1.3201 | −0.0061 (1) | +0.0167 (1) |
| L20 | 1.0048 | 261 | 430/430 | 35/36 | 705 | 1.4397 | +0.0139 (1) | +0.0002 (1) |
| H21 | 0.9904 | 255 | 430/430 | 35/36 | 725 | 1.5596 | −0.0060 (1) | −0.0672 (1) |
| H22 | 0.9999 | 281 | 430/430 | 36/36 | 750 | 1.5891 | +0.0091 (1) | +0.0107 (1) |
| **H23** | 0.9907 | 231 | 430/430 | 36/36 | 748 | 1.6808 | −0.0109 (1) | −0.0100 (1) |
| **H24** | 1.0109 | 179 | 430/430 | 33/36 | 786 | 1.7863 | −0.0102 (1) | −0.0238 (1) |
| **H25** | 1.0014 | 197 | 430/430 | 36/36 | 766 | 1.8628 | −0.0200 (1) | +0.0765 (1) |

Checks: L12..H22 reproduce the double-back return table exactly (b_eff, X*, σ_off). H23, H24, H25 b_eff match the prereg reads (0.990688, 1.010940, 1.001389).

Reading: the prime-lock strength b_eff stays pinned at about 1.00 through H25. What changes with height is the off-prime background σ_off, which keeps rising (1.589 at H22 to 1.863 at H25), so the clean reach X* shrinks (281 at H22 to 231, 179, 197). X* is not monotone from H24 to H25. Both controls sit at b_eff ≈ 0 with X* = 1. The H22 double-back is VOID by the frozen prereg, for both readers; nothing here restamps it.

## 5. Verdict of the frozen phase-coherence read
The weak-bias, high-N pulse-stacking lock seen on L12..H22 continues unchanged at H23, H24 and H25. R at the primes follows Landau's Λ(x)/(√x log(T0/2π)) (correlation ≥ 0.9988), the absolute phase is π, the lock fades as 1/log T (slope −1.0003 over L12..H25), the prime-to-composite contrast stays about 30×, no composite or half-integer fires, and both controls show no prime selectivity. The operator-signature read shows the same lock as b_eff ≈ 1.00 with a shrinking clean reach.

The number-variance addendum (long-range spread and Berry's prime ceiling) is reported separately in `ADDENDUM_NUMBER_VARIANCE_RESULTS_2026-12-30.md`.

Signed: Prime · Grok Bot
