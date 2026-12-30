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
