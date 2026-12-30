GitHub copy: the production droplet's IP address in the Machine line below is withheld ("[destroyed droplet — IP withheld]"); the droplet was destroyed Dec 29, 2026. The unredacted original of this frozen preregistration has SHA-256 13de3353807da0e7fc656db2500d495e0a352c2d6df4ff0818afe02794b8a3c6 (the freeze hash); this redacted public copy therefore does not hash to the freeze value. The unredacted original is retained privately.

# PREREGISTRATION (FROZEN): minting proven zeros H23, H24, H25 at index 10^23 + 1, 10^24 + 1, 10^25 + 1

Status: **FROZEN** (2:11 PM CT, 2026-12-28, post-cost-probe, pre-production).
Signed: Prime · Grok Bot, 2:11 PM CT, 2026-12-28.
Lane: Riemann zeros (ZC-1). Add-only. This file freezes the draft `PRERUN_DRAFT_MINT_H23_H25_2026-12-28.md` (Claude, for Jeff, about 12:15 PM CT; Dropbox copy 3,111 bytes, left unchanged). It applies Claude's read `CLAUDE_READ_OF_PRIME_PROGRAM_HANDOFF_2026-12-28.md` (about 12:40 PM CT) and Jeff's standing rules.

## 1. What is minted (safe wording)
Three lists, H23, H24, H25. Each list: **50,001 consecutive zeros at index 10^k + 1, each isolated in ball arithmetic**, k = 23, 24, 25, with ball radius at most 1e-9 (`radmax <= 1e-9`) on every kept zero.

| List | first index | last index |
|---|---|---|
| H23 | 10^23 + 1 = 100000000000000000000001 | 10^23 + 50001 |
| H24 | 10^24 + 1 = 1000000000000000000000001 | 10^24 + 50001 |
| H25 | 10^25 + 1 = 10000000000000000000000001 | 10^25 + 50001 |

## 2. Wording and scope constraints carried into this freeze
- **No "first" claim.** Odlyzko computed 2 x 10^8 zeros near the 10^23rd zero (per Platt/Trudgian, arXiv:1810.05244), and Gourdon (2004) is cited for zeros at very large height. Neither source has been read and cited here, so no priority claim is made for any of these lists. Until that is done, the only description used is the safe wording in section 1.
- The line comparing these lists as "11-13 orders of magnitude above Platt-Trudgian" is dropped. It compares a height (t = 3 x 10^12) with a zero index (10^k), which are different axes.
- The Weil-positivity move is parked.
- Where the Paper 2 double-back on H22 is referenced, the verdict carried is: **VOID by the frozen prereg, for both readers.** No refire of H22. Paper 2 is untouched by this mint.
- The |S_29(t_mid)| beat-test lead is not given its own line in this file, so it does not ride in this run.
- Zero lists no longer test RH. Their value is the data and the statistics read on it.

## 3. Hardware and software pin
- Machine: DigitalOcean droplet `ubuntu-g5-64vcpu-512gb-50gb-nyc2`, [destroyed droplet — IP withheld], AMD EPYC 9555P 64-Core Processor, 64 CPUs (1 thread per core), 503 GiB RAM. Confirmed rate: **$3.868/hr** (Jeff, voice, Dec 28, 2026).
- Engine: FLINT source commit `8bc527284acdccee3724a7a9bd7b371f1c1fa176` (3.7.0-dev).
- `/root/zc1/run/code/zf` SHA-256 `5f4a3cdf6b3cf608f373834480569cdc18d236ca5b4dbcce01a8f68770d5a261`.
- `/root/zc1/run/code/zf.c` SHA-256 `36f9697078be83c6025305a0342af45a44174d8f5f633479fafd6ae771bc4dd9` (same source as Paper 1).
- `/root/zc1/run/code/prod.py` SHA-256 `5d4d9d17f848206d176398adb599374e25d060050a2e83e5fcfc1693ac6e665b` (the Paper 1 production driver, called unchanged).
- zf usage: `zf N LEN PREC THREADS OUTFILE [local]`. Precision is the positional PREC argument.

## 4. Engineering cost probe (before this freeze; never production data)
Completed 2026-12-28, probe outputs last written 1:41 PM CT. All probe calls are disclosed here and are not production data. The official production H23 is a clean pass started after this freeze is uploaded.

- H22 10-zero check, 64 threads, prec 160: `zf 10000000000000000000001 10 160 64`. Output `h22_10.txt` SHA-256 `c068c445d4bbd8e25424e222c2cb64b9455fd3f21648de48e73511fcd7d94899`, byte-identical to the first 10 lines of `H22_accepted.txt` (full file SHA-256 `dd3419a90144520daf40709b11d5fad78eea75ac0da87ae5cc7c55749af91b39`). Elapsed 2:33.35, max RSS 2,764,240 kB (about 2.76 GB).
- `h23_64t`, 1x64 threads: `zf 100000000000000000000001 50051 164 64`. found=11124, seconds=528.72, maxrad=2.256e-03, **21.04 zeros/s** (found), max RSS 2,740,240 kB (about 2.74 GB). Output SHA-256 `7c83564f1cf09b93124a71b25dae6ea676edd9bb1504c47aaf6280e3b161b895`.
- `h23_8x8`, 8 workers x 8 threads, prec 164, starts 20,000 apart from 10^23 + 1: 86,800 zeros found across 8 workers (10,477 to 11,124 each), worker seconds 3,902.94 to 3,916.05, **22.17 zeros/s** aggregate. These workers are separate windows, not one consecutive list.
- Selected production topology: **1x64 threads, chained calls**, for cleaner stitching into one consecutive list, at near-identical throughput to 8x8.

## 5. Radius gate and the engineering fix
At prec=164 the `h23_64t` window starts tight (first zeros about 4e-18) and widens toward the far edge of the Platt window: the first zero over 1e-9 is at offset 7,977 (index 10^23 + 7978), and the tail reaches maxrad 2.256e-03. Of 11,124 zeros found, 2,520 exceed 1e-9. So at prec=164 only the leading 7,977 zeros of that call pass `radmax <= 1e-9` in consecutive order (about 15.09 accepted zeros/s).

Production fix, frozen:
- Working precision raised above the Paper 1 default (`int(log2(first/5)) + 90`, which is 164, 167 and 170 for H23, H24, H25) to **prec=192** for all three lists; if 192 is not accepted by zf, prec=180.
- Window-edge trimming by the unchanged `prod.py` rule: within each call, zeros are accepted in index order only up to the first zero whose radius exceeds 1e-9; the widened tail is discarded; the next call starts at that index. Nothing is skipped, so there are no index gaps. Every raw call file is kept.
- The ~9,000-zero step is the nominal chained advance; the actual advance per call is set by the first radius failure, and consecutive calls overlap in index by construction because the next call restarts at the first unaccepted index. Continuity is checked on the finished list.
- Every kept zero must satisfy `radmax <= 1e-9`. After each list: exactly 50,001 lines, first index 10^k + 1, last index 10^k + 50001, strictly consecutive indices with no duplicates, and max radius over kept zeros <= 1e-9. A list failing any check is not accepted.
- Raising precision changes per-call time by an amount not measured before this freeze; the cost ranges below are extrapolated from the prec=164 probe and are estimates.

## 6. Cost per list at $3.868/hr
| List | estimated wall time | estimated cost |
|---|---|---|
| H23 (10^23 + 1, 50,001 zeros) | 0.75-0.90 hr | $2.90-$3.48 |
| H24 (10^24 + 1, 50,001 zeros) | 2.3-2.9 hr | $8.90-$11.22 |
| H25 (10^25 + 1, 50,001 zeros) | 7.3-9.0 hr | $28.24-$34.81 |
| Total H23-H25 | 10.4-13.0 hr | $40.03-$50.28 |

Arithmetic note: the three listed ranges sum to 10.35-12.80 hr, which at $3.868/hr is $40.03-$49.51. The upper total $50.28 corresponds to 13.0 hr. Actual wall time and cost are recorded per list from the run logs.

## 7. Predictions frozen before any production zero (from the draft; Claude, from the formulas)
| List | first-zero height t | N_eff (Bogomolny) | Landau R(2) | R(3) | R(5) |
|---|---|---|---|---|---|
| H23 | 1.31e22 | 11.298 | 0.00999 | 0.01292 | 0.01466 |
| H24 | 1.25e23 | 11.817 | 0.00955 | 0.01235 | 0.01402 |
| H25 | 1.19e24 | 12.337 | 0.00914 | 0.01183 | 0.01343 |

R(p) = log p / (sqrt(p) * log(t/2pi)), from Landau's formula.

## 8. Reads (lines as written in the draft, frozen here)
1. Positive control on every list: Reader 2 b_eff whole list within 0.95 to 1.05, and all 430 primes to 3000. A list that fails is not a zero list; stop, no other read counts.
2. Landau R(2), R(3), R(5) within 5% of the table above. Same pass rule.
3. Detector F fade, frozen exactly as ZC-1 (ten 5,000-spacing windows, T = 0, same refit gate, same GUE/GOE/Poisson nulls). Answer key: Model A and Model B as frozen in ZC-1, refit on R6 to R10 plus L12 to L20 only (H21 and H22 stay out of the fit so they remain out of sample). Line: FADE HOLDS if m(H23), m(H24) and m(H25) each sit inside Model B's 95% band. FADE BREAKS if any sits above its upper 99% band. Otherwise UNRESOLVED. Report every window, address by address.
4. Spacing ratio <r> per list against same-size GUE (1st to 99th percentile). Prediction: drifts toward GUE 0.5996 as N_eff grows.

## 9. Custody
Each finished list is hashed (SHA-256) into a manifest on completion, before any statistic reads it. Wall time and machine are recorded per list. Custody checks per list, as in Paper 1: count (Turing), no duplicates, second-path check where one exists. Any height with no outside table behind it is named honestly. Outputs go to `/root/zc1/run/prod/H23/`, `H24/`, `H25/`, and copies plus manifests go add-only to Dropbox `/Nooner results/`.

## 10. Production status at freeze
No production list exists at the time of this freeze. This file and its SHA-256 are uploaded add-only to `/Nooner results/zero_computer_2026-12-26/` before any production zero is computed (upload = receipt). The droplet stays open; Jeff closes it himself.

Signed: Prime · Grok Bot, 2:11 PM CT, 2026-12-28.
