#!/usr/bin/env python3
"""Operator-signature section of the phase-lock read: the Addendum 03 phase-lock gate's
prime-lock axis (Landau-Gonek D(x), x = 2..3000; b_eff, X*, hits, sigma_off) read on the
ZC-1 zero lists L12..H25, with the frozen scrambled-spacing and Poisson controls.

Precision: the gate's own compute_D casts ordinates to float64, which destroys the phases at
heights 10^23 and above (see the precision checks in the phase-coherence results). This script
therefore uses the precision-safe form of the same D(x) from Reader 2 of
run_double_back_h22.py (sha256 903c1eee...95c6b): offsets delta_n = gamma_n - gamma_1 in mpmath,
base phase (T0 log x mod 2pi) in mpmath, then
D(x) = -sqrt(x) / ((T2-T1)/2pi) * sum_n cos(b(x) + delta_n log x).
Scoring (b_eff, X*, hits, sigma_off) is the gate's score_D, unchanged in definition.
Controls use the frozen seed rule: scrambled 20261228+100+li, Poisson 20261228+200+li,
with li = L12:0 ... H22:6, H23:7, H24:8, H25:9. Control offsets are rebuilt from the permuted
(or exponential) raw spacings and scored with the list's own base phases, as Reader 2 places
its nulls on the list's ordinate window.
Descriptive section: no new threshold. Add-only. Read-only on inputs. Signed: Prime · Grok Bot.
"""
import hashlib, json, math, os, sys, datetime
import numpy as np
import mpmath
mpmath.mp.dps = 50

HERE = os.path.dirname(os.path.abspath(__file__))
GATE = "/workspace/operator_hunter_freeze_2026-12-24/phase_lock_gate.py"
R2 = "/workspace/zc1_double_back_h22_2026-12-28/run_double_back_h22.py"
CONV = "/workspace/zc1_double_back_h22_2026-12-28/converted"
PROD = "/workspace/zero_computer_2026-12-26/prod_h23_h25"
LISTS = [
    ("L12", 0, f"{CONV}/L12_accepted.txt"), ("L14", 1, f"{CONV}/L14_accepted.txt"),
    ("L16", 2, f"{CONV}/L16_accepted.txt"), ("L18", 3, f"{CONV}/L18_accepted.txt"),
    ("L20", 4, f"{CONV}/L20_accepted.txt"), ("H21", 5, f"{CONV}/H21_accepted.txt"),
    ("H22", 6, f"{CONV}/H22_accepted.txt"),
    ("H23", 7, f"{PROD}/H23/H23_accepted.txt"), ("H24", 8, f"{PROD}/H24/H24_accepted.txt"),
    ("H25", 9, f"{PROD}/H25/H25_accepted.txt"),
]
XMAX = 3000
TP = 2 * math.pi

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def lam_table(N):
    isp = np.ones(N + 1, bool); isp[:2] = False
    for i in range(2, int(N ** 0.5) + 1):
        if isp[i]:
            isp[i * i::i] = False
    lam = np.zeros(N + 1); kind = np.zeros(N + 1, int)
    for p in np.nonzero(isp)[0]:
        q, k = p, 1
        while q <= N:
            lam[q] = np.log(p); kind[q] = 1 if k == 1 else 2
            q *= p; k += 1
    return lam, kind

LAM, KIND = lam_table(XMAX)
XS = np.arange(2, XMAX + 1)
LOGX = np.log(XS)
SQRTX = np.sqrt(XS)

def base_phases(t0):
    two_pi = 2 * mpmath.pi
    return np.array([float(mpmath.fmod(t0 * mpmath.log(int(x)), two_pi)) for x in XS])

def compute_D(off, b, chunk=250):
    scale = (off[-1] - off[0]) / TP
    D = np.zeros(XMAX + 1)
    for i in range(0, len(XS), chunk):
        j = min(i + chunk, len(XS))
        ph = b[i:j, None] + np.outer(LOGX[i:j], off)
        D[i + 2:j + 2] = -np.cos(ph).sum(axis=1) / scale * SQRTX[i:j]
    return D

def score_D(D):
    c = D[2:] > 0.35
    k = KIND[2:]
    wrong = np.nonzero(c != (k > 0))[0]
    Xstar = int(XS[wrong[0]] - 1) if wrong.size else XMAX
    d_v = D[2:]; lam_v = LAM[2:]
    b_eff = float(np.dot(d_v, lam_v) / np.dot(lam_v, lam_v))
    off_mask = k == 0
    return dict(b_eff=b_eff, X_star=Xstar,
                prime_hits=int((c & (k == 1)).sum()), primes=int((k == 1).sum()),
                power_hits=int((c & (k == 2)).sum()), powers=int((k == 2).sum()),
                false_alarms=int((c & off_mask).sum()), others=int(off_mask.sum()),
                sigma_off=float(np.sqrt(np.mean(d_v[off_mask] ** 2))),
                reads_primes=bool(Xstar >= 100),
                call_beff_T0="PRIME_SIGNAL" if b_eff >= 0.5 else "NOISE")

def load(path):
    rows = [l.split() for l in open(path) if l.strip() and not l.startswith("#")]
    assert len(rows) == 50001, (path, len(rows))
    ords = [mpmath.mpf(r[1]) for r in rows]
    t0 = ords[0]
    off = np.array([float(t - t0) for t in ords])
    assert np.all(np.diff(off) > 0)
    return rows[0][0], rows[-1][0], t0, off

def main():
    out = os.path.join(HERE, "operator_signature_results.json")
    if os.path.exists(out):
        print("exists; add-only"); sys.exit(2)
    res = dict(signed_by="Prime · Grok Bot", started_ct=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S CT"),
               script_sha256=sha(os.path.abspath(__file__)),
               gate_path=GATE, gate_sha256=sha(GATE), reader2_path=R2, reader2_sha256=sha(R2),
               numpy=np.__version__, mpmath=mpmath.__version__, lists={})
    for label, li, path in LISTS:
        first, last, t0, off = load(path)
        b = base_phases(t0)
        e = dict(input_path=path, input_sha256=sha(path), index_first=first, index_last=last,
                 T0=mpmath.nstr(t0, 40), log_T0_over_2pi=float(mpmath.log(t0 / (2 * mpmath.pi))), list_index=li)
        e["zeros"] = score_D(compute_D(off, b))
        sp = np.diff(off)
        rng = np.random.default_rng(20261228 + 100 + li)
        dsc = np.concatenate([[0.0], np.cumsum(rng.permutation(sp))])
        e["scrambled_spacing_control"] = dict(score_D(compute_D(dsc, b)), seed=20261228 + 100 + li)
        rngp = np.random.default_rng(20261228 + 200 + li)
        psp = rngp.exponential(float(off[-1] / 50000), size=50000)
        dpo = np.concatenate([[0.0], np.cumsum(psp)])
        e["poisson_control"] = dict(score_D(compute_D(dpo, b)), seed=20261228 + 200 + li)
        res["lists"][label] = e
        z = e["zeros"]; s = e["scrambled_spacing_control"]; p = e["poisson_control"]
        print(f"[{label}] b_eff={z['b_eff']:.4f} X*={z['X_star']} primes={z['prime_hits']}/{z['primes']} "
              f"powers={z['power_hits']}/{z['powers']} FA={z['false_alarms']} sigma_off={z['sigma_off']:.4f} | "
              f"scr b_eff={s['b_eff']:.4f} X*={s['X_star']} | pois b_eff={p['b_eff']:.4f} X*={p['X_star']}", flush=True)
    res["finished_ct"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S CT")
    with open(out, "w") as f:
        json.dump(res, f, indent=1)
    print("wrote", out)

if __name__ == "__main__":
    main()
