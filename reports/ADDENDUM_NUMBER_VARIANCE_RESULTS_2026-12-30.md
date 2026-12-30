# Number-variance addendum results: H23, H24 and H25

Signed: Prime · Grok Bot · 2026-12-30 05:10 CT (America/Chicago)
Add-only companion to `REPORT_PHASE_LOCK_H23_H24_H25_2026-12-30.md`. Paper only; nothing published. Existing frozen files and the earlier report are unchanged.

**Combined verdict: EARNS. H23 EARNS; H24 EARNS; H25 EARNS.**

In plain words: at all three heights, the spread of the number of zeros in longer windows stops growing and oscillates around the level Berry predicts from the primes. The GUE random-matrix controls, which have no primes, keep growing, and the Poisson and shuffled controls spread far more. Under the frozen reading, the zeros are interdependent through the primes.

Each list is 50,001 consecutive zeros at index 10^k + 1, each isolated in ball arithmetic (k = 23, 24, 25). Exact indices for H23–H25 await the C4 Turing re-anchor; the status given when this result was scored is that the C4 re-anchor has not yet been run. This read uses the recorded positions and does not establish those exact indices or completeness.

## Run and integrity
- Frozen addendum `ADDENDUM_NUMBER_VARIANCE_PRERUN_2026-12-30.md`, SHA-256 `e872b8cb881b5dbcec0ed35b2d420edb179398fb36c430cd01ebeab6050ada6c`, frozen 2026-12-30 03:29:21 CT. It matched `ADDENDUM_NUMBER_VARIANCE_PRERUN.sha256` before scoring.
- Runner `run_number_variance_addendum.py`, SHA-256 `0541876301ce0ba1dc7b2aafac115e68389d4165d15115f832ee991e1f026d0e`. PID 544510 ran without interruption from 2026-12-30 03:29:41 CT to 2026-12-30 05:09:20 CT. It slowed temporarily while other jobs loaded the box.
- Each height has 20 Poisson draws, 20 shuffled-spacing draws and 20 GUE-matrix draws. All input SHA-256 values matched before and after the run and again at scoring.
- Results: `number_variance_results.json`, SHA-256 `50b5e20f45993cbb34acf2ba12de0951d59ff1102b5deeb2a3fbaae5b2753812`. Scoring: `score_number_variance_addendum.py`, SHA-256 `0f51f926a54ee8786ab8160cf3f6388fb9789d51df1f3e1e49f74667b0b85487`, output `number_variance_scores.json`, SHA-256 `476cdf31d046de6baeeb74cc96d9f15d9958c0c63ffec54fc6b843bfbe351743`.

## Frozen pass line
B_k is the set of grid points with 4·L_max,k ≤ L ≤ 10,000. At every height B_k contains 29 grid points, from L = 51.507 to L = 10,000. Control values are means over 20 draws.

| Condition | H23 | H24 | H25 |
|---|---:|---:|---:|
| 1. RMS Berry difference (≤ 0.05) | 0.000933 (pass) | 0.000787 (pass) | 0.007451 (pass) |
| 2. Mean GUE − zeros (≥ 0.15) | 0.45597 (pass) | 0.47554 (pass) | 0.46735 (pass) |
| 3a. GUE-matrix growth, L = 1,000 to 10,000 (≥ 0.15) | 0.26082 (pass) | 0.25597 (pass) | 0.24461 (pass) |
| 3b. RMS GUE-matrix − GUE (≤ 0.05) | 0.01388 (pass) | 0.00755 (pass) | 0.00934 (pass) |
| 4. L_dep / L_max (within 0.5 to 2) | 13.141 / 11.271 = 1.166 (pass) | 15.973 / 11.789 = 1.355 (pass) | 19.415 / 12.308 = 1.577 (pass) |
| Verdict | EARNS | EARNS | EARNS |

The computed grid did not include L = 1,000 exactly, although condition 3 refers to Σ²(1,000). The value at L = 1,000 above is linearly interpolated in log L between the adjacent grid points L = 961.725 and L = 1,168.952. The verdict does not depend on that interpolation: computing the growth from either adjacent grid point gives the following values, all above 0.15.

| Height | Growth from L = 961.725 to 10,000 | Interpolated growth from L = 1,000 | Growth from L = 1,168.952 to 10,000 |
|---|---:|---:|---:|
| H23 | 0.26473 | 0.26082 | 0.24517 |
| H24 | 0.25932 | 0.25597 | 0.24260 |
| H25 | 0.24841 | 0.24461 | 0.22944 |

H25 has a larger Berry residual than H23 and H24 (RMS 0.007451 versus 0.000933 and 0.000787), but remains well below the 0.05 limit. This test did not determine the cause of that difference.

## Reach into the saturation regime
The frozen addendum reports (10,000 − L_max,k) / ΔL_k, the number of longest (p = 2) wavelengths covered after the onset, and 10,000 / L_max,k. These are descriptive and do not gate the verdict. The largest window, L = 10,000, is 20% of each list's span of about 50,000, leaving about five independent windows.

| Height | L_max | ΔL (p = 2) | (10,000 − L_max) / ΔL | 10,000 / L_max |
|---|---:|---:|---:|---:|
| H23 | 11.271 | 70.817 | 141.05 | 887.25 |
| H24 | 11.789 | 74.073 | 134.84 | 848.25 |
| H25 | 12.308 | 77.331 | 129.15 | 812.50 |

## Means over the scored band
| Height | Zeros | Zeros, variance about sample mean | Berry τ* = 0.25 | Berry τ* = 0.15 | Berry saturation mean | GUE | GUE matrix | Poisson | Shuffled |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| H23 | 0.54945 | 0.54945 | 0.55005 | 0.55021 | 0.53644 | 1.00543 | 1.01432 | 2215.49 | 282.97 |
| H24 | 0.52989 | 0.52989 | 0.52983 | 0.53007 | 0.54100 | 1.00543 | 1.01004 | 1957.55 | 300.17 |
| H25 | 0.53808 | 0.53808 | 0.53094 | 0.53106 | 0.54536 | 1.00543 | 1.00443 | 1837.77 | 335.53 |

Berry's saturation mean is a constant reference; the curve itself oscillates. The τ* = 0.15 sensitivity gives RMS differences of 0.001045, 0.000864, 0.007318 for H23, H24 and H25. Across the full grid, the zeros' mean squared difference from L and their variance about the sample mean differ by less than 0.00000015 at every height.

## Σ²(L) curves
### H23

| L | Zeros | GUE | Berry τ* = 0.25 | Berry τ* = 0.15 | GUE matrix | Poisson | Shuffled |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1.040 | 0.34691 | 0.34803 | 0.34667 | 0.34678 | 0.34859 | 1.04 | 0.36 |
| 10.812 | 0.54415 | 0.58722 | 0.54458 | 0.54475 | 0.58638 | 10.85 | 2.12 |
| 28.683 | 0.58083 | 0.68609 | 0.58166 | 0.58191 | 0.68485 | 28.95 | 5.36 |
| 51.507 | 0.52957 | 0.74540 | 0.52978 | 0.52989 | 0.74371 | 52.41 | 9.51 |
| 100.000 | 0.55651 | 0.81262 | 0.55705 | 0.55726 | 0.81264 | 102.88 | 18.30 |
| 298.247 | 0.53871 | 0.92334 | 0.53963 | 0.53983 | 0.92561 | 313.67 | 52.98 |
| 961.725 | 0.62615 | 1.04197 | 0.62522 | 0.62559 | 1.04666 | 1078.54 | 167.46 |
| 3101.169 | 0.53740 | 1.16060 | 0.53668 | 0.53671 | 1.17662 | 3563.62 | 486.77 |
| 10000.000 | 0.53181 | 1.27922 | 0.53295 | 0.53207 | 1.31140 | 11714.60 | 1203.89 |

### H24

| L | Zeros | GUE | Berry τ* = 0.25 | Berry τ* = 0.15 | GUE matrix | Poisson | Shuffled |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1.040 | 0.34729 | 0.34803 | 0.34678 | 0.34684 | 0.34752 | 1.04 | 0.36 |
| 10.812 | 0.54698 | 0.58722 | 0.54608 | 0.54610 | 0.58611 | 10.79 | 2.10 |
| 28.683 | 0.58857 | 0.68609 | 0.58714 | 0.58723 | 0.68526 | 28.71 | 5.29 |
| 51.507 | 0.54222 | 0.74540 | 0.54352 | 0.54358 | 0.74372 | 51.58 | 9.34 |
| 100.000 | 0.53598 | 0.81262 | 0.53576 | 0.53599 | 0.81163 | 99.98 | 17.96 |
| 298.247 | 0.51138 | 0.92334 | 0.51104 | 0.51153 | 0.92848 | 295.95 | 53.11 |
| 961.725 | 0.49316 | 1.04197 | 0.49439 | 0.49473 | 1.04046 | 951.79 | 162.84 |
| 3101.169 | 0.52636 | 1.16060 | 0.52704 | 0.52758 | 1.17592 | 3013.97 | 514.39 |
| 10000.000 | 0.44832 | 1.27922 | 0.44940 | 0.44950 | 1.29978 | 10559.42 | 1359.43 |

### H25

| L | Zeros | GUE | Berry τ* = 0.25 | Berry τ* = 0.15 | GUE matrix | Poisson | Shuffled |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1.040 | 0.35670 | 0.34803 | 0.34688 | 0.34694 | 0.34765 | 1.04 | 0.37 |
| 10.812 | 0.55140 | 0.58722 | 0.54748 | 0.54757 | 0.58706 | 10.81 | 2.17 |
| 28.683 | 0.59751 | 0.68609 | 0.59185 | 0.59195 | 0.68512 | 28.60 | 5.47 |
| 51.507 | 0.56484 | 0.74540 | 0.55584 | 0.55596 | 0.74424 | 51.25 | 9.68 |
| 100.000 | 0.53731 | 0.81262 | 0.52903 | 0.52915 | 0.80880 | 98.75 | 18.80 |
| 298.247 | 0.47800 | 0.92334 | 0.47289 | 0.47288 | 0.91988 | 290.42 | 56.47 |
| 961.725 | 0.56383 | 1.04197 | 0.55531 | 0.55551 | 1.03032 | 970.31 | 188.41 |
| 3101.169 | 0.54622 | 1.16060 | 0.54118 | 0.54133 | 1.15507 | 3072.92 | 598.47 |
| 10000.000 | 0.55423 | 1.27922 | 0.54644 | 0.54644 | 1.27873 | 9115.89 | 1456.63 |

The full 61-point curves and every control draw are in `number_variance_results.json`.

## Cross-check at L = 100
| Height | Earlier reel blocks | Blocks, earlier approximate unfolding | Blocks, exact theta | Sliding mean square | Sliding variance | Poisson mean (sd) | Shuffled mean (sd) | GUE matrix mean (sd) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| H23 | 0.530 | 0.530 | 0.53000 | 0.55651 | 0.55651 | 102.885 (5.550) | 18.304 (0.668) | 0.813 (0.013) |
| H24 | 0.440 | 0.440 | 0.44400 | 0.53598 | 0.53598 | 99.983 (6.344) | 17.959 (0.867) | 0.812 (0.016) |
| H25 | 0.460 | 0.460 | 0.51200 | 0.53731 | 0.53731 | 98.750 (4.544) | 18.798 (0.905) | 0.809 (0.015) |

The non-overlapping block values differ from the earlier reel comparison at H24 and H25. Recomputing both unfoldings reproduces the earlier values with the earlier approximate unfolding and the new values with exact Riemann–Siegel theta. The largest difference between the two unfolded positions is 0.0029, 0.0227, 0.2493 mean spacings for H23, H24 and H25. Block boundaries begin at a zero, so small shifts move some zeros across a fixed boundary. With the earlier unfolding, the sliding values are 0.55651, 0.53573, 0.53006. This cross-check does not gate the verdict; the verdict uses the exact-theta sliding estimator specified in the frozen addendum.

| Error | What it was shown | Self-corrected | Tries | Result | Controls |
|---|---|---|---|---|---|
| H24 and H25 block values at L = 100 differ from the earlier reel comparison | Earlier values 0.530 / 0.440 / 0.460; recomputed 0.530 / 0.444 / 0.512 | N (no data changed; cause identified) | 1 recomputation of both unfoldings | Difference traced to unfolding; frozen scoring retained | 20 Poisson, 20 shuffled and 20 GUE-matrix draws per height; H23 matched both |
| L = 1,000 in condition 3 is absent from the computed grid | Adjacent points L = 961.725 and L = 1,168.952 | N (disclosed interpolation) | 1 | Both adjacent points and the interpolation pass the same threshold | Exact GUE theory and 20 GUE-matrix draws per height |

Signed: Prime · Grok Bot
