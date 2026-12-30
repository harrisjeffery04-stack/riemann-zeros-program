#!/usr/bin/env python3
"""Number variance addendum run, implementing ADDENDUM_NUMBER_VARIANCE_PRERUN_2026-12-30.md
(sha256 e872b8cb...a6c) exactly. Signed: Prime · Grok Bot. Add-only."""
import hashlib, json, math, os, sys, time, datetime
import numpy as np
import mpmath
from scipy.special import sici
from scipy.linalg import eigvalsh_tridiagonal

HERE = os.path.dirname(os.path.abspath(__file__))
ADD = os.path.join(HERE, "ADDENDUM_NUMBER_VARIANCE_PRERUN_2026-12-30.md")
ADD_SHA = "e872b8cb881b5dbcec0ed35b2d420edb179398fb36c430cd01ebeab6050ada6c"
PROD = "/workspace/zero_computer_2026-12-26/prod_h23_h25"
INP = {23: "14684e7b13cf0906b1de7ab7f7a58e61acce8e7f1e2e3196caa91b426a62d3ea",
       24: "d1dad6f844758468c10f90bd10124e340b8617823a8ac5eca703a6eb142bd064",
       25: "913e6d0c71a4ae171d4d86ae7e32b1adcf216c9d74fc5146d82b0ff7c1e7c827"}
PI = math.pi
GAMMA = float(np.euler_gamma)

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def die(m):
    print("FAIL CLOSED:", m); sys.exit(2)

def sigma2(u, Ls, step=0.05):
    out_msd, out_var = [], []
    span = u[-1] - u[0]
    for L in Ls:
        n = int(math.floor((span - L) / step)) + 1
        starts = u[0] + step * np.arange(n)
        c = np.searchsorted(u, starts + L, side="left") - np.searchsorted(u, starts, side="left")
        c = c.astype(np.float64)
        out_msd.append(float(np.mean((c - L) ** 2)))
        out_var.append(float(np.var(c)))
    return np.array(out_msd), np.array(out_var)

def block_nv(u, L=100.0):
    counts = np.searchsorted(u, np.arange(int((u[-1] - u[0]) // L) + 1) * L + u[0], side="left")
    return float(np.var(np.diff(counts)))

def gue_exact(L):
    L = np.asarray(L, float)
    Si, Ci = sici(2 * PI * L)
    return (np.log(2 * PI * L) - Ci - 2 * PI * L * Si + PI ** 2 * L - np.cos(2 * PI * L) + 1 + GAMMA) / PI ** 2

def primes_upto(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0]

def berry(L, logE, tau=0.25):
    L = np.atleast_1d(np.asarray(L, float))
    cutoff = math.exp(tau * logE)  # p^r < (E/2pi)^tau
    terms = []
    for p in primes_upto(int(cutoff) + 1):
        r = 1
        while p ** r < cutoff:
            terms.append((p, r)); r += 1
    ssum = np.zeros_like(L)
    for p, r in terms:
        ssum += np.sin(PI * L * r * math.log(p) / logE) ** 2 / (r ** 2 * p ** r)
    Si, Ci = sici(2 * PI * L * tau)
    corr = 2 * ssum + Ci - np.log(2 * PI * L * tau) - GAMMA
    return gue_exact(L) + corr / PI ** 2, len(terms)

def theta_unfold(path):
    mpmath.mp.dps = 25
    rows = [l.split() for l in open(path) if l.strip()]
    assert len(rows) == 50001
    g = [mpmath.mpf(r[1]) for r in rows]
    th = [mpmath.siegeltheta(x) for x in g]
    s = np.array([float((th[i + 1] - th[i]) / mpmath.pi) for i in range(len(th) - 1)])
    t0 = g[0]
    logE = float(mpmath.log(t0 / (2 * mpmath.pi)))
    return s, logE, rows[0][0]

def gue_matrix_positions(rng, N=80000, keep_n=50001):
    d = rng.standard_normal(N) * np.sqrt(2)
    e = np.sqrt(rng.chisquare(2.0 * np.arange(N - 1, 0, -1)))
    x = eigvalsh_tridiagonal(d, e, lapack_driver="sterf")
    R = 2 * np.sqrt(2.0 * N)
    uu = np.clip(x / R, -1, 1)
    F = N * (0.5 + (uu * np.sqrt(1 - uu * uu) + np.arcsin(uu)) / PI)
    lo = (N - keep_n) // 2
    F = F[lo:lo + keep_n]
    return F - F[0]

def main():
    if sha(ADD) != ADD_SHA:
        die("addendum hash mismatch")
    out = os.path.join(HERE, "number_variance_results.json")
    if os.path.exists(out):
        die("results exist; add-only")
    for k, h in INP.items():
        if sha(f"{PROD}/H{k}/H{k}_accepted.txt") != h:
            die(f"H{k} input hash mismatch")
    Ls = np.concatenate([np.geomspace(0.1, 10000, 60), [100.0]])
    Ls = np.unique(np.round(Ls, 10))
    res = dict(signed_by="Prime · Grok Bot", started_ct=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S CT"),
               addendum_sha256=ADD_SHA, script_sha256=sha(os.path.abspath(__file__)),
               L=Ls.tolist(), heights={})
    gue = gue_exact(Ls)
    res["gue_exact"] = gue.tolist()
    for k in (23, 24, 25):
        t1 = time.time()
        s, logE, first = theta_unfold(f"{PROD}/H{k}/H{k}_accepted.txt")
        u = np.concatenate([[0.0], np.cumsum(s)])
        msd, var = sigma2(u, Ls)
        vb, nterms = berry(Ls, logE, 0.25)
        vb15, nterms15 = berry(Ls, logE, 0.15)
        Lmax = logE / (2 * PI * math.log(2))
        dL = logE / math.log(2)
        sat_mean = (math.log(logE) + 1.4009) / PI ** 2
        H = dict(first_index=first, log_T0_over_2pi=logE, span=float(u[-1]), mean_spacing=float(s.mean()),
                 L_max_berry=Lmax, wavelength_p2=dL, berry_saturation_mean=sat_mean,
                 zeros_msd=msd.tolist(), zeros_var_about_mean=var.tolist(),
                 zeros_block_L100=block_nv(u), berry_tau025=vb.tolist(), berry_tau015=vb15.tolist(),
                 berry_terms_tau025=nterms, berry_terms_tau015=nterms15, controls={})
        for kind, kid in (("poisson", 1), ("shuffled", 2), ("gue_matrix", 3)):
            draws = []
            for i in range(20):
                rng = np.random.default_rng([20261230, kid, k, i])
                if kind == "poisson":
                    cs = rng.exponential(1.0, 50000); uu = np.concatenate([[0.0], np.cumsum(cs)])
                elif kind == "shuffled":
                    uu = np.concatenate([[0.0], np.cumsum(rng.permutation(s))])
                else:
                    uu = gue_matrix_positions(rng)
                m, _ = sigma2(uu, Ls)
                draws.append(m)
                if kind == "gue_matrix":
                    print(f"  H{k} gue draw {i} done {time.time()-t1:.0f}s", flush=True)
            D = np.array(draws)
            H["controls"][kind] = dict(mean=D.mean(axis=0).tolist(), sd=D.std(axis=0, ddof=1).tolist(),
                                       draws=D.tolist())
            print(f"H{k} {kind} done {time.time()-t1:.0f}s", flush=True)
        res["heights"][f"H{k}"] = H
        print(f"H{k} done {time.time()-t1:.0f}s", flush=True)
    # inputs unchanged after
    res["inputs_after"] = {f"H{k}": sha(f"{PROD}/H{k}/H{k}_accepted.txt") == h for k, h in INP.items()}
    res["finished_ct"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S CT")
    with open(out, "w") as f:
        json.dump(res, f)
    print("wrote", out)

if __name__ == "__main__":
    main()
