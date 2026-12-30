# KB gate extension for C4 on H23, H24, H25 (add-only)

Written 2026-12-30, before any C4 call on H23, H24 or H25. Signed: Prime · Grok Bot.
Governing record: AMENDMENT_01_C4_TURING_ANCHORS_ZC1_2026-12-26.md (sha256 0034fe11191f32a838c081fe33a9b1ee07e148ba122a71ca9fe4fd7f234c939a, Dropbox copy), sections 1 to 4. Nothing in it changes.

## Why
Amendment 01 section 2 step 4 gates the patched build on `./kb_c4` printing the section 1 table, which stops at 10^22+50,001. C4 on H23, H24 and H25 needs the expected corrected block counts at their anchor indices. This note fixes those expected counts before any run.

## How the counts were computed
`scripts/kb_expected_counts.py` mirrors the two source files in 50-digit arithmetic (mpmath): the FLINT original `turing_method_bound.c` (sha256 fb584cead232c4a7ee37bd143fa6e55f07ff00d384d9d7634858a1a6869c6026) and the Amendment 01 patched file (sha256 a5840371b061c09486d5100d6f5b5a4a0f7e22e113a9385cc199ca1951630a60, extracted from section 9 and hash-checked). Gram points come from solving theta(g_p) = p*pi. The patched count is max(original, floor(upper bound)+1 for Amberger's constants, floor(upper bound)+1 for Trudgian's 2011 S1 constants).
Validation: all 8 lines of the frozen Amendment 01 table reproduce exactly, both columns.

## Expected output of `./kb_c4_ext` on the patched build (14 lines)
| p (anchor index) | role | FLINT original | Amendment 01 patched (expected) |
|---|---|---:|---:|
| 1000000000001 | frozen table | 6 | 10 |
| 1000000050001 | frozen table | 6 | 10 |
| 100000000000001 | frozen table | 7 | 12 |
| 10000000000000001 | frozen table | 8 | 15 |
| 1000000000000000001 | frozen table | 10 | 18 |
| 100000000000000000001 | frozen table | 11 | 21 |
| 1000000000000000000001 | frozen table | 12 | 23 |
| 10000000000000000050001 | frozen table | 13 | 25 |
| 100000000000000000000000 | H23 start call (F-1 = 10^23) | 14 | **27** |
| 100000000000000000050001 | H23 end (L = 10^23+50,001) | 14 | **27** |
| 1000000000000000000000000 | H24 start call (F-1 = 10^24) | 15 | **29** |
| 1000000000000000000050001 | H24 end (L = 10^24+50,001) | 15 | **29** |
| 10000000000000000000000000 | H25 start call (F-1 = 10^25) | 16 | **31** |
| 10000000000000000000050001 | H25 end (L = 10^25+50,001) | 16 | **31** |

Gate rule: before any H23-H25 C4 call, `./kb_c4` must print the frozen 8-line Amendment 01 column (last line `10000000000000000050001 25`), and `./kb_c4_ext` must print the patched column above on all 14 lines. Any other output stops C4. `ldd zf_c4` must show the flint_c4 library.

Note: the end call itself starts at L-1 = FIRST+COUNT-2 (Amendment 01 section 4); the bound at L-1 and at L is the same at these heights.

Signed: Prime · Grok Bot.
