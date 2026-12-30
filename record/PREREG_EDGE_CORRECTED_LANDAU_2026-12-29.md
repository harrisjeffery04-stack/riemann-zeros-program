# ZC-1 Edge-Corrected Landau Gate Preregistration (H23, H24, H25)

Signed: Prime · Grok Bot
Frozen at: 2026-12-29 11:42:52 CST (CT)
Scope: Paper and analysis only. Add-only. Private; not published.

## 1. Status and Relationship to the Prior Frozen Preregistration

This is a **brand-new preregistration**, frozen before its code runs. It is **not** a rescue or amendment of the prior frozen preregistration (`PREREG_MINT_H23_H25_FROZEN_2026-12-28.md`, SHA-256 `13de3353807da0e7fc656db2500d495e0a352c2d6df4ff0818afe02794b8a3c6`, with precision addendum `6e595f7b8aea4ab1cff2aafbf92f7e09effdc5af4f4217f85240ea761f6f1875`).

- The prior frozen verdict **stands unchanged as a separate record**: under the prior preregistration, H25 failed the uncalibrated main-term-only Landau `R(2)` gate (`0.00866664` vs `0.00914`, `-5.18%`, outside `±5%`) and stopped there; the prior combined fade verdict is **UNRESOLVED**, based on H23 and H24 only.
- Nothing in any prior preregistration, read folder, or ledger is edited or overwritten.
- The H22 double-back remains **VOID by the frozen prereg, for both readers**.
- Each production list consists of **50,001 consecutive zeros at index `10^k + 1`, each isolated in ball arithmetic**, for `k = 23, 24, 25`. No priority or "first" claim is made.

## 2. Explicit Disclosure of Prior Observation on H25

**H25 `R(2)` (as well as H25 `R(3)`, H25 `R(5)`, and H25 Reader 2 positive control) was already observed under the prior preregistration and verified during the December 29, 2026 edge-term diagnostic.** Therefore:

1. **The edge-corrected Landau `R(2)` gate is NOT an independent test of H25.** Its role here is to establish an explicit, physically complete, non-H25-calibrated gate so that H25 can be admitted to the downstream reads under a clean, frozen protocol.
2. **What remains genuinely unseen and prospective on H25** are the downstream reads:
   - Read 3: **Detector F** (`m`, all 10 five-thousand-spacing windows at `T = 0`, and comparison against the frozen Model A and Model B 95%/99% bands).
   - Read 4: **Spacing ratio `<r>`** against the frozen same-size GUE control band.
   Neither Read 3 nor Read 4 has ever been run on H25 prior to this freeze.
3. Because H23 was already observed outside Model B's 95% band under the prior preregistration (`m(H23) = 0.505042` vs Model B 95% `[0.143075, 0.486284]`), the combined three-height verdict `FADE HOLDS` is already excluded before this run begins. Under the combined rule, H25 can still distinguish **`FADE BREAKS`** (if `m(H25)` exceeds its Model B upper 99% band) from **`UNRESOLVED`** (otherwise), and provides a direct out-of-sample per-height measurement of `m(H25)` against both Model B and Model A.

## 3. Target Lists and Frozen Input Hashes

| List | Path | SHA-256 | Role |
|---|---|---|---|
| H23 | `/workspace/zero_computer_2026-12-26/prod_h23_h25/H23/H23_accepted.txt` | `14684e7b13cf0906b1de7ab7f7a58e61acce8e7f1e2e3196caa91b426a62d3ea` | Positive control (must pass) |
| H24 | `/workspace/zero_computer_2026-12-26/prod_h23_h25/H24/H24_accepted.txt` | `d1dad6f844758468c10f90bd10124e340b8617823a8ac5eca703a6eb142bd064` | Positive control (must pass) |
| H25 | `/workspace/zero_computer_2026-12-26/prod_h23_h25/H25/H25_accepted.txt` | `913e6d0c71a4ae171d4d86ae7e32b1adcf216c9d74fc5146d82b0ff7c1e7c827` | Target list |

All structural and custody checks from the prior runner are retained unchanged: 50,001 lines, 3 columns, indices strictly consecutive from `10^k + 1` to `10^k + 50001`, no duplicate indices or ordinates, strictly increasing ordinates, every ball radius in `[0, 1e-9]`, custody manifest verified, and converted ordinate file verified identical to column 2.

## 4. Edge-Corrected Landau Prediction Formula for `R(p)`

For any prime `p in {2, 3, 5}` and a consecutive zero list `gamma_1 < gamma_2 < ... < gamma_N` (`N = 50,001`):

- Span: `H = gamma_N - gamma_1`
- Local density log factor: `L = log(((gamma_1 + gamma_N) / 2) / (2 * pi))`
- Landau main term (unnormalized):
  `M(p) = -(H / (2 * pi)) * (log(p) / sqrt(p))`
- Finite-window edge term (unnormalized), from integrating `(L / (2 * pi)) * exp(i * t * log(p))` over `[gamma_1, gamma_N]`:
  `E(p) = (L / (2 * pi * i * log(p))) * (exp(i * gamma_N * log(p)) - exp(i * gamma_1 * log(p)))`
  Equivalently, with `c_a = cos(gamma_1 * log(p))`, `s_a = sin(gamma_1 * log(p))`, `c_b = cos(gamma_N * log(p))`, `s_b = sin(gamma_N * log(p))`:
  `E(p) = (L / (2 * pi * log(p))) * ((s_b - s_a) - i * (c_b - c_a))`
- Edge-corrected prediction (normalized by `N`):
  `R_pred_edge(p) = |M(p) + E(p)| / N`
- Observed statistic (unchanged frozen `run_phase_coherence.order_param` definition):
  `R_obs(p) = |(1 / N) * sum_{n=1..N} exp(i * (gamma_n - gamma_1) * log(p))|`
- Relative residual:
  `delta(p) = R_obs(p) / R_pred_edge(p) - 1`

All endpoint phases `gamma_1 * log(p)` and `gamma_N * log(p)` are reduced modulo `2 * pi` in 60-digit precision (`mpmath.mp.dps = 60`) before taking sine and cosine, avoiding float64 phase loss at `gamma ~ 10^24`.

## 5. Tolerance Calibration (Strictly Non-H25 Lists Only)

The pass tolerance for `|delta(p)|` is fixed **exclusively** from the 9 non-H25 zero lists available locally (`L12, L14, L16, L18, L20, H21, H22, H23, H24`, 50,001 zeros each) across all 3 primes `p in {2, 3, 5}` (**27 calibration observations; H25 strictly excluded**):

| List | SHA-256 (16 hex) | R(2) edge% | R(2) residual% | R(3) edge% | R(3) residual% | R(5) edge% | R(5) residual% |
|---|---|---:|---:|---:|---:|---:|---:|
| L12 | `25907481dc847d92` | 0.134% | -0.0546% | 0.500% | +0.0161% | 0.063% | -0.1084% |
| L14 | `d67eb918576a9659` | 0.448% | +0.0743% | 0.493% | -0.0386% | 0.296% | +0.0587% |
| L16 | `235468804bf463e7` | 1.379% | +0.1020% | 0.978% | +0.0941% | 0.096% | +0.1236% |
| L18 | `4b4a92b66ec382e6` | 0.935% | -0.0560% | 1.173% | -0.1039% | 0.729% | +0.1376% |
| L20 | `994ac9b8ef9e198a` | 2.371% | +0.0501% | 1.358% | -0.0053% | 0.244% | +0.1215% |
| H21 | `727f50752a887c75` | 3.635% | -0.0217% | 1.058% | -0.0440% | 0.457% | +0.0384% |
| H22 | `dd3419a90144520d` | 0.677% | +0.0166% | 0.278% | +0.0047% | 1.072% | +0.0450% |
| H23 | `14684e7b13cf0906` | 0.788% | -0.0661% | 0.494% | -0.0164% | 1.273% | +0.0891% |
| H24 | `d1dad6f844758468` | 0.282% | +0.1314% | 0.897% | +0.0213% | 1.278% | +0.0552% |

- Maximum absolute relative residual across all 27 non-H25 observations: **`0.1376%`** (L18, `R(5)`, `+0.1376%`; second largest H24, `R(2)`, `+0.1314%`).
- **Frozen tolerance rule**: `tolerance = ceil_to_0.5pct(5 * max_abs_non_H25_residual)`.
  - `5 * 0.1376% = 0.6880%`.
  - Rounded up to the next half-percent: **`±1.00%`** (`|delta(p)| <= 0.0100`, i.e., `R_obs(p) in [0.99 * R_pred_edge(p), 1.01 * R_pred_edge(p)]`).
- This band is **5× tighter** than the prior uncalibrated `±5%` band and provides a **7.27× safety factor** above the largest observed non-H25 residual.

## 6. Frozen Read Chain, Controls, and Bands

Every list is processed in order: **H23 (control) -> H24 (control) -> H25 (target)**.

1. **Read 1 — Positive control (Reader 2, unchanged)**:
   - `b_eff` whole list within `[0.95, 1.05]`, AND all `430/430` primes up to 3000 detected (`D(x) > 0.35`).
   - Stop rule: if a list fails Read 1, stop on that list; no other read counts.
2. **Read 2 — Edge-corrected Landau `R(2), R(3), R(5)`**:
   - Each of `R(2)`, `R(3)`, `R(5)` must lie within **`±1.00%`** of `R_pred_edge(p)`.
   - Stop rule: if a list fails Read 2, stop on that list; no other read counts.
   - **Control gate**: both **H23** and **H24** must PASS Read 1 and Read 2 under this exact frozen chain before H25's downstream reads count. If either control fails, stop immediately before running Read 3 or Read 4 on H25.
3. **Read 3 — Detector F fade (unchanged from prior frozen prereg)**:
   - Byte-identical ZC-1 detector code (`reused/read_driver_zc1.py` and `reused/detector/`), exact-theta unfolding, ten 5,000-spacing windows per list, `T = 0`.
   - Instrument reproduction gate (`bca == 0.9696428571428571`, `264/272`), H21/H22 consistency gate (`tol = 1e-4`), and hard null check (25 seeds each for GUE `<= 0.07`, GOE `<= 0.005`, Poisson `<= 0.005`). If any gate fails, Detector F is **VOID**.
   - Answer key: **Model A** and **Model B** as frozen in ZC-1, refit ONLY on `R6–R10` plus `L12–L20` (`H21–H25` excluded):
     - Model A: `a_m = 1.175764172141705`, `b_m = -0.09865037287086717`, `rms_m = 0.028440592505300247`, `m_gue = 0.16999629625014936`
     - Model B (verdict model): `m0 = 1.4902262216707032`, `lam_m = 5.109698320868608`, `rms_m = 0.02574771070752047`, `m_gue = 0.16999629625014936`
   - Report both Model B (verdict model) and Model A (reported alongside) 95% and 99% bands, plus every 5,000-spacing window address by address.
   - **Definition**: `ARITH` is Detector F's label for the finite-height rigidity signal, **not** a claim about primes.
4. **Read 4 — Spacing ratio `<r>` (unchanged from prior frozen prereg)**:
   - Same-size GUE control: 200 draws of 50,001 levels using `stats15.beta_stream(50000, 2.0, rng, N=4000)`, seeds `202612284000..202612284199`.
   - Frozen 1st–99th percentile band: **`[0.597089, 0.602343]`** (exact: `[0.5970893186676155, 0.6023434390059591]`).
   - Prediction: drifts toward GUE `0.5996` as `N_eff` grows (checked for `H23->H24`, `H24->H25`, `H23->H25`).

## 7. Decision Lines and Verdict Vocabulary

- **Per-height Detector F status** (Model B 95%):
  - `PASS`: `m` inside Model B's 95% band (and hard nulls passed).
  - `FAIL`: `m` outside Model B's 95% band (and hard nulls passed).
  - `VOID`: instrument, consistency, or hard null gate failed.
- **H25 per-height position against Model B**:
  - `INSIDE_95`: `m(H25)` within Model B's 95% band.
  - `BETWEEN_95_AND_99_ABOVE` / `BETWEEN_95_AND_99_BELOW`: outside 95% but inside 99%.
  - `ABOVE_99`: `m(H25)` above Model B's upper 99% band.
  - `BELOW_99`: `m(H25)` below Model B's lower 99% band.
- **Combined three-height fade verdict (H23, H24, H25)** — identical rule to the prior prereg:
  - `VOID`: if any hard gate fails or any list's Detector F is `VOID`.
  - `FADE BREAKS`: if any of `m(H23)`, `m(H24)`, `m(H25)` sits above its Model B upper 99% band.
  - `FADE HOLDS`: if `m(H23)`, `m(H24)`, and `m(H25)` each sit inside Model B's 95% band.
  - `UNRESOLVED`: otherwise.

## 8. Freeze and Deviation Rule

Before any code runs, `PRE_RUN_FREEZE.sha256` hashes this document, `run_edge_corrected_reads.py`, and all files under `reused/`. Nothing in those frozen files is modified after freeze. Any runtime deviation is logged in `DEVIATIONS.md`.

Signed: Prime · Grok Bot
