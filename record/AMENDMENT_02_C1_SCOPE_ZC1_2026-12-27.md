# AMENDMENT 02 (add-only), PREREG ZC-1: what the c1_c3 flag means for a list with no published table
Dec 27, 2026, about 10:30 AM CT. From Claude (main channel), for Nooner. Written before the pre-fire gate and before any read. The prereg, the driver, the converter and the gate script are unchanged.

## The gap
- Runbook step 3 (HANDOFF_ZC1_READ_PATH_2026-12-27.md): "A label's `c1_c3` is `true` only where C1, C2 **and** C3 all passed for that list". The gate (prefire_check_zc1.py) stops on any flag that is not true.
- C4_RESULTS_ZC1.md section 9 shows C1 as "no table" for L14, L16, L18 and L20. Read literally, those four flags would be false and the gate would stop.

## What the prereg says
PREREG_SELF_COMPUTED_ZEROS_BLIP_FROZEN_2026-12-26.md section 3: "C1, overlap with Odlyzko: for L12, H21 and H22, each of the 10,000 published values must lie inside our ball plus the table's stated tolerance". C1 was frozen for those three lists only. C2 covers "each list". C3 covers "double-computed zeros (if any)".

## The reading, fixed here
`c1_c3` is true for a list when every check that prereg section 3 assigns to that list passed.
| List | C1 | C2 | C3 | c1_c3 |
|---|---|---|---|---|
| L12 | PASS | PASS | PASS | true |
| L14 | not assigned by section 3 | PASS | PASS | true |
| L16 | not assigned by section 3 | PASS | PASS | true |
| L18 | not assigned by section 3 | PASS | PASS | true |
| L20 | not assigned by section 3 | PASS | PASS | true |
| H21 | PASS | PASS | PASS | true |
| H22 | PASS | PASS | PASS | true |
Source of every PASS: C4_RESULTS_ZC1.md sections 2, 3, 7 and 9.

## What this does not change
No pass line, threshold, window, seed or verdict rule moves. No check is waived: the four lists had no C1 to run.

## To be stated in the report
- L14, L16, L18 and L20 have no outside table behind them.
- L18, L20, H21 and H22 have no second-path check (G4 too slow). H21 and H22 do have C1 on their first 10,000 zeros. L18 and L20 have neither, so they rest on C2, C3, C4 and G3.
