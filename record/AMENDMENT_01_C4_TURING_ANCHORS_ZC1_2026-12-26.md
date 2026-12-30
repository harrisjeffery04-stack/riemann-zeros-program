# ZC-1 AMENDMENT 01: corrected Turing anchors (C4) and the checks G3, G4, G5. Add-only.
Dec 26, 2026, evening CT. Claude (task thread "Plan the proof paper for the 50,000 zeros"), for Jeffery J. Harris, Nooner and Prime.
Governing record: PREREG_SELF_COMPUTED_ZEROS_BLIP_FROZEN_2026-12-26.md (sha256 342869349c2facfd344660d96a7212b670cebce219f9b8b08c272cba69596ea6). Nothing in it is changed: production (its sections 1 to 2), C1 to C3 (section 3) and the read (sections 4 to 5) stand as frozen. This amendment adds checks that run after a list is hashed into MANIFEST_ZC1.md and before any statistic. Like C1, they compare positions and radii only and compute no statistic of the zeros.
Why: PAPER_PLAN_PROVEN_ZEROS_2026-12-26.md, section 3, item A1. FLINT's acb_dirichlet_turing_method_bound uses Trudgian's 2011 block count (src/acb_dirichlet/turing_method_bound.c lines 41, 48, 55, at commit 8bc527284acdccee3724a7a9bd7b371f1c1fa176). Amberger, arXiv 2512.23064v3 (Jan 4, 2026), writes that the lower bound on K in Lehman's argument "is off by a factor of 2", that the error "is also present in Brent's and Trudgian's estimates for K", and gives the corrected Theorem 2.3:
K > (1/(3π)) (log(g_p/(2π)) + 0.048π²/g_p²) (a + b log log g_p + c log g_p), with (a, b, c) = (1.680, 0.186, 0.0314) admissible for t ≥ 653 (his Theorem 2.1). Version 3 carries the same constants, theorem and factor-of-2 passage as version 1.

## 1. The corrected count (frozen)
Patched file: src/acb_dirichlet/turing_method_bound.c, replaced whole by the file in section 9. It returns the largest of three numbers: FLINT's original count; Theorem 2.3 with Amberger's (1.680, 0.186, 0.0314); Theorem 2.3 with Trudgian's 2011 S1 constants (a, b, c) = (2.067, 0, 0.059) (Trudgian 2011, Theorem 2.2, valid for t > 168π). Each right side is evaluated in ball arithmetic and K = floor(upper bound) + 1, so the strict inequality holds. Taking the larger constant set keeps the check valid if either S1 bound is the one that holds.
Every other FLINT file stays at the frozen commit. zf.c is unchanged (sha256 36f9697078be83c6025305a0342af45a44174d8f5f633479fafd6ae771bc4dd9); it is only linked against the patched library.
Counts per side, from kb.c (section 9) on the two builds (zero index p given; Gram points are FLINT's):
| p | FLINT original | Amendment 01 |
|---|---|---|
| 10^12+1 | 6 | 10 |
| 10^12+50,001 | 6 | 10 |
| 10^14+1 | 7 | 12 |
| 10^16+1 | 8 | 15 |
| 10^18+1 | 10 | 18 |
| 10^20+1 | 11 | 21 |
| 10^21+1 | 12 | 23 |
| 10^22+50,001 | 13 | 25 |
Amberger reports that 9 blocks suffice up to 3.6·10^12 with his height-tuned constants (his Table 3); our 10 at #10^12 is above that, as a conservative count should be.

## 2. Build (frozen recipe)
1. Make a fresh clone in a new folder (`git clone https://github.com/flintlib/flint.git flint_c4`, `git checkout 8bc527284acdccee3724a7a9bd7b371f1c1fa176`), copy the section 9 turing_method_bound.c over src/acb_dirichlet/turing_method_bound.c, then `./bootstrap.sh`, `./configure --prefix=$HOME/opt/flint_c4 --disable-static --enable-avx2=no`, `make -j && make install`.
2. Do not copy an already configured FLINT folder and patch the copy. Its Makefile keeps ABS_FLINT_DIR pointing at the old folder, so make silently compiles the old, unpatched file. This happened here once and kb.c caught it (both builds printed the original counts); the fix was a build whose Makefile points at its own folder.
3. `gcc -O2 -o zf_c4 code/zf.c -I$HOME/opt/flint_c4/include -L$HOME/opt/flint_c4/lib -Wl,-rpath,$HOME/opt/flint_c4/lib -lflint -lmpfr -lgmp -lpthread -lm`, and the same for kb.c as kb_c4.
4. Gate on the build: `./kb_c4` must print exactly the right-hand column of the table in section 1 (8 lines, last line `10000000000000000050001 25`). Any other output stops C4. `ldd zf_c4` must show the flint_c4 library.

## 3. Hashes (frozen)
| File | sha256 |
|---|---|
| turing_method_bound.c (patched) | a5840371b061c09486d5100d6f5b5a4a0f7e22e113a9385cc199ca1951630a60 |
| turing_method_bound.c (FLINT original at the frozen commit, for comparison) | fb584cead232c4a7ee37bd143fa6e55f07ff00d384d9d7634858a1a6869c6026 |
| kb.c | 10b69808683f905e818546b178a862ef685e3543ec5e4400cea96addcff5944f |
| c4_check.py | edb3fe72b114e603ed2736f80585cbc604b06e0756430e3f998d422963c29661 |
| inflate_print.py | f7bcb8eacaa95f1271cb13488a336c27540a0766eb16513105a91320efbaa6ba |
| g4_sample.py | 6c5cf5fc51968390986844655b29a8ca351b43cfbf41ba5e162baf739d81b845 |

## 4. C4: corrected anchors at both ends of every list
The logic: a patched call from index F−1 certifies, under the corrected count, the zeros numbered F−1, F and F+1. If the list's ball for F lies strictly between the patched balls for F−1 and F+1, the zero in it is zero number F. The same at the last index L. The list then holds L−F+1 disjoint sign-change intervals in [γ_F, γ_L], and that range holds exactly L−F+1 zeros counted with multiplicity. So the list is complete, every zero in it is simple and on the critical line, and every index is exact. This needs only two patched calls per list and leaves production as it is.
PREC is prod.py's rule, floor(log2(n/5)) + 90.
| List | Start call | End call | Check |
|---|---|---|---|
| L12 | `zf_c4 1000000000000 60 PREC 4 C4_L12_start.txt local` | `zf_c4 1000000050000 60 PREC 4 C4_L12_end.txt local` | `python3 -I c4_check.py L12_accepted.txt 1000000000001 50001 C4_L12_start.txt C4_L12_end.txt` |
| L14 | from 10^14 | from 10^14+50,000 | first 10^14+1, count 50001 |
| L16 | from 10^16 | from 10^16+50,000 | first 10^16+1, count 50001 |
| L18 | from 10^18 | from 10^18+50,000 | first 10^18+1, count 50001 |
| L20 | from 10^20 | from 10^20+50,000 | first 10^20+1, count 50001 |
| H21 | from 10^21 | from 10^21+50,000 | first 10^21+1, count 50001 |
| H22 | from 10^22 | from 10^22+50,000 | first 10^22+1, count 50001 |
Proof runs (needed before the paper uses the Odlyzko comparison, claim P5): z1e12_local_10000.txt with first 10^12+1, count 3567, calls from 10^12 and 10^12+3,566; z1e21_local_10000.txt with first 10^21+1, count 10000, calls from 10^21 and 10^21+9,999; z1e22_local_10000.txt with first 10^22+1, count 10000, calls from 10^22 and 10^22+9,999.
Outputs: every call file and every c4_check JSON is kept, hashed and listed in C4_RESULTS_ZC1.md, which is copied to the zero_computer folder in Nooner results.
Pass line: c4_check prints "verdict": "PASS" at both ends of a list.
Fail meanings:
- FAIL with "lacks index": the patched call could not certify its anchors there. One further call from F−201 (or L−201) with LEN 400 is allowed and logged. If that also lacks the index, the list is C4 UNRESOLVED: it is not used in Paper 1 and it is not read as a disagreement about any zero.
- FAIL with "not strictly inside" or "disagrees": a real disagreement between the list and the corrected run. The list is not used, nothing is overwritten, and the disagreement routes as a named lead to the certification lane, as PREREG section 7 says. It is never a blip result.
- A list ball overlapping its neighbour ("not disjoint"): the list is not used, same routing.

## 5. G3: FLINT's own tests on each production build
On each machine that made a list, from the FLINT build folder: `make check MOD="acb_dirichlet arb acb dfloat"`. Log the compiler, CPU and the last lines of output in C4_RESULTS_ZC1.md. Pass line: every test passes. A failure on a machine sets every list made there to UNRESOLVED until it is explained.

## 6. G4: a second FLINT path on samples
g4_sample.py recomputes zeros with python-flint 0.9.0, which bundles release FLINT 3.6.0. That release isolates zeros one at a time and has neither the Platt grid nor the double-float (dfloat) path the production build uses, so it checks the production code path from outside. Runs: L12, 20 zeros from its first index and 20 ending at its last; L14, 10 and 10; L16, 2 and 2. Pass line: "verdict": "PASS" (every recomputed ball overlaps the list's). A FAIL routes like a C4 disagreement. Above L16 the one-at-a-time path is too slow to use (the zero computer task's notes timed 20 zeros at 18.7 s at #10^12 and 234.6 s at #10^14 with this wheel), so H21 and H22 have no second-path check; the paper says so.

## 7. G5: printed balls
zf.c prints each midpoint to 45 significant digits and each radius with "%.3e" (code/zf.c lines 34 and 36), so a printed ball can be a hair smaller than the proven one. inflate_print.py writes the deposit copy of each accepted file with radius × 1.001 plus one unit in the last printed midpoint digit, rounded up to three digits. It refuses to overwrite. Raw call files and accepted files stay as they are; only the deposit copies are inflated, and their hashes go into the manifest beside the originals.

## 8. Tests done before this amendment was saved (proof-run ranges and planted faults only)
Machine: this cloud box, 4 cores, Ubuntu 24.04, gcc 13.3, FLINT built from the frozen commit.
- Build gate: kb_c4 printed the section 1 column; the unpatched build printed the original column.
- C4 on the proof run at #10^12 (first 10^12+1, count 3567): calls from 10^12 and 10^12+3,566 took 1.65 s and 1.67 s and found 60 zeros each. Verdict PASS; 61 shared indices agree within radii.
- Planted faults, all on copies of that proof run, all caught: a zero deleted and the rest renumbered (FAIL at the end anchor); the first ball moved by 0.05 (FAIL, disagreement at 10^12+1); an extra ball inserted and the rest renumbered (FAIL at the end anchor).
- G4 at #10^12: 10 zeros from 10^12+1 (14.7 s) and 10 from 10^12+3,558 (12.2 s), all inside the proof run's balls. Verdict PASS.
- G5 on the #10^22 proof run: first line's radius 9.888e-19 became 9.90e-19.
- Timing of one patched call (60 zeros) here: #10^14 2.14 s, #10^16 3.48 s, #10^18 32.36 s, #10^20 225.29 s.
- C4 on the proof run at #10^21 (first 10^21+1, count 10000): the call from 10^21 took 787.11 s and the call from 10^21+9,999 took 739.60 s, 60 zeros each. Verdict PASS; 61 shared indices agree within radii. So the Odlyzko comparison at #10^21 (claim P5) now stands under the corrected count. The #10^22 proof run has not had C4 yet; at the measured ratio of costs it is about 40 minutes per call here.
- Call files kept: C4 start and end at #10^12 (sha256 86a0f6aed272e3e398125f38356be52490f37a3c07535795b0893548fb4fa75b, 14abd1a3136ac346502bb70ff029738dbae733520103e184b5294f52ecc190e4) and at #10^21 (0ce0baf24eb7146323da7965c3050da212209f17cc23ebc29fbef438e42377da, 159dc3f12d882713e7c31593f95b477f31edc5454ce2d7223519c2eb4d36ff7f), in this task's folder on the project's shared drive. No statistic of any zero was computed in any of these tests.
- Cost of C4 on the seven lists, from these timings and BUILD_PLAN section 3: minutes for L12 to L18, about 8 minutes for L20, about 26 for H21 and about 80 for H22, so about 2 hours on 4 cores in all.

## 8b. Prior-art gate G0, status
The KAUST record "zeta-certify: certified isolation of the zeros of the Riemann zeta function (release stage1-v1)" (https://repository.kaust.edu.sa/items/25f1d4f5-927d-455a-b984-4890eb8230a5) could not be opened from here, either the page or its repository API. A GitHub search for "zeta-certify" found no repository of that name. It stays unread, so the paper plan's claim P8 (no proven public list found at these heights) stays closed until someone opens it.

## 9. The files (exact bytes)
Each file is the lines between its opening fence line and the next line that is only three backticks, each line ending in one newline. Extract, then check the sha256 against section 3 before use. The extractor is the first block.
Extractor (save as extract.py, run `python3 -I extract.py AMENDMENT_FILE.md` in an empty folder):
```python
import re, sys, hashlib
s = open(sys.argv[1]).read()
for name, text in re.findall(r"^```text FILE=(\S+)\n(.*?)^```$", s, flags=re.S | re.M):
    open(name, "x").write(text)
    print(name, hashlib.sha256(text.encode()).hexdigest())
```

```text FILE=turing_method_bound.c
/*
    Copyright (C) 2019 D.H.J Polymath
    C4 amendment (ZC-1), Dec 26, 2026: block count replaced by the corrected
    bound of Amberger, "Bounding the integral of the argument of the Riemann
    Zeta function", arXiv:2512.23064v3, Theorem 2.3:

      K > (1/(3 pi)) (log(g/(2 pi)) + 0.048 pi^2 / g^2) (a + b log log g + c log g)

    taken at the larger of two admissible (a, b, c):
      (1.680, 0.186, 0.0314)  Amberger Theorem 2.1, t >= 653
      (2.067, 0,     0.059)   Trudgian 2011 Theorem 2.2, t > 168 pi
    and never below FLINT's original count. Evaluated in ball arithmetic;
    K = floor(upper bound) + 1, so the strict inequality holds.

    This file is part of FLINT.

    FLINT is free software: you can redistribute it and/or modify it under
    the terms of the GNU Lesser General Public License (LGPL) as published
    by the Free Software Foundation; either version 3 of the License, or
    (at your option) any later version.  See <https://www.gnu.org/licenses/>.
*/

#include "arb.h"
#include "acb_dirichlet.h"

static void
_mag_div_ui_ui(mag_t res, ulong a, ulong b)
{
    mag_set_ui(res, a);
    mag_div_ui(res, res, b);
}

/* original FLINT count: ceil(min(b1, b2)) with Trudgian's 2011 constants */
static ulong
_original_bound(const fmpz_t p)
{
    ulong result;
    arb_t t;
    fmpz_t k;
    mag_t m, b1, b2, c;

    arb_init(t);
    fmpz_init(k);
    mag_init(m);
    mag_init(b1);
    mag_init(b2);
    mag_init(c);

    acb_dirichlet_gram_point(t, p, NULL, NULL, FLINT_MAX(8, fmpz_bits(p)));
    arb_get_mag(m, t);
    mag_log(m, m);

    _mag_div_ui_ui(c, 61, 10000);
    mag_mul(b1, c, m);
    _mag_div_ui_ui(c, 8, 100);
    mag_add(b1, b1, c);
    mag_mul(b1, b1, m);

    _mag_div_ui_ui(c, 31, 10000);
    mag_mul(b2, c, m);
    _mag_div_ui_ui(c, 11, 100);
    mag_add(b2, b2, c);
    mag_mul(b2, b2, m);

    mag_min(m, b1, b2);
    mag_get_fmpz(k, m);
    result = fmpz_get_ui(k);

    arb_clear(t);
    fmpz_clear(k);
    mag_clear(m);
    mag_clear(b1);
    mag_clear(b2);
    mag_clear(c);

    return result;
}

/* upper bound of Theorem 2.3's right side for one (a, b, c), as a ball */
static void
_amberger_rhs(arb_t res, const arb_t g, ulong an, ulong bn, ulong cn,
        ulong den, slong prec)
{
    arb_t pi, lg, llg, s, u, v;

    arb_init(pi);
    arb_init(lg);
    arb_init(llg);
    arb_init(s);
    arb_init(u);
    arb_init(v);

    arb_const_pi(pi, prec);
    arb_log(lg, g, prec);
    arb_log(llg, lg, prec);

    /* s = a + b log log g + c log g, with a = an/den etc. */
    arb_set_ui(s, an);
    arb_mul_ui(u, llg, bn, prec);
    arb_add(s, s, u, prec);
    arb_mul_ui(u, lg, cn, prec);
    arb_add(s, s, u, prec);
    arb_div_ui(s, s, den, prec);

    /* u = log(g / (2 pi)) + 0.048 pi^2 / g^2 */
    arb_mul_2exp_si(v, pi, 1);
    arb_div(u, g, v, prec);
    arb_log(u, u, prec);
    arb_sqr(v, pi, prec);
    arb_mul_ui(v, v, 48, prec);
    arb_div_ui(v, v, 1000, prec);
    arb_div(v, v, g, prec);
    arb_div(v, v, g, prec);
    arb_add(u, u, v, prec);

    /* res = u s / (3 pi) */
    arb_mul(res, u, s, prec);
    arb_mul_ui(v, pi, 3, prec);
    arb_div(res, res, v, prec);

    arb_clear(pi);
    arb_clear(lg);
    arb_clear(llg);
    arb_clear(s);
    arb_clear(u);
    arb_clear(v);
}

static ulong
_floor_ubound_plus_one(const arb_t x)
{
    arf_t u;
    fmpz_t k;
    ulong r;
    arf_init(u);
    fmpz_init(k);
    arb_get_ubound_arf(u, x, 64);
    arf_get_fmpz(k, u, ARF_RND_FLOOR);
    fmpz_add_ui(k, k, 1);
    r = fmpz_get_ui(k);
    arf_clear(u);
    fmpz_clear(k);
    return r;
}

ulong
acb_dirichlet_turing_method_bound(const fmpz_t p)
{
    slong prec = 64 + fmpz_bits(p);
    ulong k0, k1, k2, r;
    arb_t g, x;

    arb_init(g);
    arb_init(x);

    k0 = _original_bound(p);

    acb_dirichlet_gram_point(g, p, NULL, NULL, prec);

    /* (a, b, c) = (1.680, 0.186, 0.0314) */
    _amberger_rhs(x, g, 16800, 1860, 314, 10000, prec);
    k1 = _floor_ubound_plus_one(x);

    /* (a, b, c) = (2.067, 0, 0.059) */
    _amberger_rhs(x, g, 2067, 0, 59, 1000, prec);
    k2 = _floor_ubound_plus_one(x);

    r = FLINT_MAX(k0, FLINT_MAX(k1, k2));

    arb_clear(g);
    arb_clear(x);
    return r;
}
```

```text FILE=kb.c
#include <stdio.h>
#include "flint/fmpz.h"
#include "flint/acb_dirichlet.h"
int main(void){ const char *n[]={"1000000000001","1000000050001","100000000000001","10000000000000001","1000000000000000001","100000000000000000001","1000000000000000000001","10000000000000000050001"};
 fmpz_t p; fmpz_init(p); for(int i=0;i<8;i++){fmpz_set_str(p,n[i],10); printf("%s %lu\n",n[i],acb_dirichlet_turing_method_bound(p));} return 0;}
```

```text FILE=c4_check.py
"""c4_check.py: gate C4 of ZC-1 Amendment 01 (corrected Turing anchors).
usage: python3 -I c4_check.py LIST FIRST COUNT START_CALL END_CALL
LIST: accepted zero file (index midpoint radius per line).
START_CALL: patched-bound zf call from FIRST-1; END_CALL: patched-bound zf call from FIRST+COUNT-2.
Passes only if:
 (1) LIST holds indices FIRST..FIRST+COUNT-1 in order, balls pairwise disjoint and increasing;
 (2) START_CALL holds FIRST-1, FIRST, FIRST+1 and the LIST ball of FIRST lies strictly between
     the START_CALL balls of FIRST-1 and FIRST+1 (so the zero in it is zero number FIRST);
 (3) the same at LAST = FIRST+COUNT-1 with END_CALL;
 (4) every index present in LIST and a call agrees within the sum of radii.
Then the LIST zeros are COUNT distinct sign changes in [gamma_FIRST, gamma_LAST], which holds
exactly COUNT zeros counted with multiplicity: the list is complete, every zero simple and on the line.
Reads only positions and radii; computes no statistic of the zeros."""
import sys, json
from decimal import Decimal, getcontext
getcontext().prec = 80
def load(p):
    out = {}
    order = []
    for line in open(p):
        f = line.split()
        if len(f) != 3: continue
        k = int(f[0]); out[k] = (Decimal(f[1]), Decimal(f[2])); order.append(k)
    return out, order
lst, order = load(sys.argv[1]); first = int(sys.argv[2]); count = int(sys.argv[3])
sc, _ = load(sys.argv[4]); ec, _ = load(sys.argv[5])
last = first + count - 1
res = {"list": sys.argv[1], "first": first, "last": last, "fails": []}
F = res["fails"]
if order != list(range(first, last + 1)): F.append("list indices are not exactly first..last in order")
prev_hi = None
for k in order:
    m, r = lst[k]
    if prev_hi is not None and not (m - r > prev_hi): F.append(f"balls not disjoint/increasing at {k}"); break
    prev_hi = m + r
def between(k, call, name):
    for j in (k - 1, k, k + 1):
        if j not in call: F.append(f"{name} lacks index {j}"); return
    m, r = lst[k]
    lo_hi = call[k - 1][0] + call[k - 1][1]
    hi_lo = call[k + 1][0] - call[k + 1][1]
    if not (lo_hi < m - r and m + r < hi_lo): F.append(f"list ball {k} not strictly inside ({name} {k-1}, {name} {k+1})")
between(first, sc, "start_call"); between(last, ec, "end_call")
agree = 0
for name, call in (("start_call", sc), ("end_call", ec)):
    for k, (m2, r2) in call.items():
        if k in lst:
            m1, r1 = lst[k]
            if abs(m1 - m2) > r1 + r2: F.append(f"{name} disagrees at {k}")
            else: agree += 1
res["shared_indices_agreeing"] = agree
res["verdict"] = "PASS" if not F else "FAIL"
print(json.dumps(res, indent=1))
sys.exit(0 if not F else 1)
```

```text FILE=inflate_print.py
"""inflate_print.py: gate G5 of ZC-1 Amendment 01. Writes the deposit copy of a zero file with each
radius enlarged so the printed ball contains the proven one:
  new radius = printed radius * 1.001 + one unit in the last printed midpoint digit, rounded up to 3 significant digits.
usage: python3 -I inflate_print.py IN OUT   (OUT must not exist)"""
import sys, os
from decimal import Decimal, getcontext, ROUND_CEILING
getcontext().prec = 80
src, dst = sys.argv[1], sys.argv[2]
if os.path.exists(dst): sys.exit("refuse to overwrite " + dst)
with open(src) as f, open(dst, "x") as g:
    for line in f:
        k, m, r = line.split()
        d = Decimal(m)
        ulp = Decimal(1).scaleb(d.as_tuple().exponent)
        nr = Decimal(r) * Decimal("1.001") + ulp
        e = nr.adjusted() - 2
        nr = nr.scaleb(-e).to_integral_value(rounding=ROUND_CEILING).scaleb(e)
        g.write(f"{k} {m} {format(nr, '.2e')}\n")
```

```text FILE=g4_sample.py
"""g4_sample.py: gate G4 of ZC-1 Amendment 01. Recomputes NUM zeros from index N with python-flint 0.9.0
(FLINT 3.6.0, per-zero isolation, no Platt grid, no dfloat) and checks each against LIST within the sum of radii.
usage: python3 -I g4_sample.py LIST N NUM"""
import sys, json, time, flint
from decimal import Decimal, getcontext
getcontext().prec = 80
lst = {}
for line in open(sys.argv[1]):
    k, m, r = line.split(); lst[int(k)] = (Decimal(m), Decimal(r))
n, num = int(sys.argv[2]), int(sys.argv[3])
flint.ctx.prec = max(128, n.bit_length() + 90)
t0 = time.time(); zs = flint.acb.zeta_zeros(n, num); dt = time.time() - t0
bad = []
for i, z in enumerate(zs):
    im = z.imag; k = n + i
    m2 = Decimal(im.mid().str(60, radius=False)); r2 = Decimal(str(float(im.rad()))) * Decimal("1.001")
    m1, r1 = lst[k]
    if abs(m1 - m2) > r1 + r2: bad.append(k)
print(json.dumps({"flint": flint.__FLINT_VERSION__, "python_flint": flint.__version__, "n": n, "num": num,
                  "seconds": round(dt, 1), "disagree": bad, "verdict": "PASS" if not bad else "FAIL"}))
```
