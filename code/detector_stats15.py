# The 15 Gate 1b statistics (+3 diagnostics), computed exactly as Gate 1b / Claude's Dec 20 cast.py define them.
import numpy as np
TWO_PI = 2*np.pi
def unfold_zeros(g):
    mid = 0.5*(g[1:]+g[:-1])
    return (g[1:]-g[:-1]) * np.log(mid/TWO_PI)/TWO_PI
def unfold_exact(g):
    # alternative unfolding: smooth Riemann-von Mangoldt count incl. 7/8 and 1/(48 pi t) terms
    t = np.asarray(g, float)
    N = t/TWO_PI*np.log(t/(TWO_PI*np.e)) + 7/8 + 1/(48*np.pi*t)
    return np.diff(N)
def figures(s, nbits=8, offset=0):
    b = (s[offset:] >= 1).astype(np.int64)
    n = b.size//nbits
    b = b[:n*nbits].reshape(n, nbits)
    w = 1 << np.arange(nbits-1, -1, -1)
    return b @ w
_POP = {}
def wh(fig, nbits):
    M = 1 << nbits
    c = np.bincount(fig, minlength=M)/fig.size - 1.0/M
    h = c.copy(); step = 1
    while step < M:
        h = h.reshape(-1, 2*step)
        a = h[:, :step].copy(); b2 = h[:, step:].copy()
        h[:, :step] = a+b2; h[:, step:] = a-b2
        h = h.ravel(); step *= 2
    if nbits not in _POP: _POP[nbits] = np.array([bin(i).count('1') for i in range(M)])
    pop = _POP[nbits]
    E = np.array([np.sum(h[pop==k]**2) for k in range(nbits+1)])
    return h, E[1:]/E[1:].sum(), E, pop
def mask(pos, nbits=8):
    m = 0
    for p in pos: m |= 1 << (nbits-p)
    return m
def fig_kappa(h, i, j, k, nbits=8):
    g = lambda *p: h[mask(p, nbits)]
    mi, mj, mk = g(i), g(j), g(k)
    cij = g(i,j)-mi*mj; cik = g(i,k)-mi*mk; cjk = g(j,k)-mj*mk
    return g(i,j,k) - mi*cjk - mj*cik - mk*cij - mi*mj*mk
TRIPLES8 = [(i,j,k) for i in range(1,9) for j in range(i+1,9) for k in range(j+1,9)]
NAMES = ["L1 share %","L4 share %","L3 energy","g(1,2,3)","raw(1,2,3) lag","kappa(1,2,3) lag",
         "raw(1,4,7) lag","kappa(1,4,7) lag","kappa(1,2,3) fig","sum raw 56","sum kappa^2 56",
         "c16(3,4,5)","c16(7,8,9)","c16(9,10,11)","c16(13,14,15)"]
DIAG = ["var","lag1","m","L5 share %","g(1,4,7)","kappa(1,4,7) fig","sum kappa 56"]
def compute(s):
    out = {}
    h, sh, E, pop = wh(figures(s, 8), 8)
    y = np.where(s >= 1, -1.0, 1.0); n = y.size; m = y.mean()
    def mom(*lags):
        L = max(lags); p = np.ones(n-L)
        for l in lags: p = p*y[l:n-L+l]
        return p.mean()
    c1 = mom(0,1)-m*m; c2 = mom(0,2)-m*m; c3 = mom(0,3)-m*m; c6 = mom(0,6)-m*m
    r123 = mom(0,1,2); r147 = mom(0,3,6)
    kap = np.array([fig_kappa(h, *t) for t in TRIPLES8])
    raw56 = np.array([h[mask(t)] for t in TRIPLES8])
    h16, _, _, _ = wh(figures(s, 16), 16)
    out["L1 share %"] = 100*sh[0]; out["L4 share %"] = 100*sh[3]; out["L3 energy"] = E[3]
    out["g(1,2,3)"] = h[mask((1,2,3))]
    out["raw(1,2,3) lag"] = r123; out["kappa(1,2,3) lag"] = r123 - m*(2*c1+c2) - m**3
    out["raw(1,4,7) lag"] = r147; out["kappa(1,4,7) lag"] = r147 - m*(2*c3+c6) - m**3
    out["kappa(1,2,3) fig"] = fig_kappa(h,1,2,3)
    out["sum raw 56"] = raw56.sum(); out["sum kappa^2 56"] = (kap**2).sum()
    for k in (3,7,9,13): out[f"c16({k},{k+1},{k+2})"] = h16[mask((k,k+1,k+2),16)]
    out["var"] = s.var(); out["lag1"] = np.corrcoef(s[:-1], s[1:])[0,1]; out["m"] = m
    out["L5 share %"] = 100*sh[4]; out["g(1,4,7)"] = h[mask((1,4,7))]
    out["kappa(1,4,7) fig"] = fig_kappa(h,1,4,7); out["sum kappa 56"] = kap.sum()
    return out
def beta_stream(nspac, beta, rng, N=20000, keep=0.8):
    # Dumitriu-Edelman beta-Hermite tridiagonal; beta=2 reproduces cast.gue_stream (sterf) exactly
    from scipy.linalg import eigvalsh_tridiagonal
    out = []; tot = 0
    while tot < nspac:
        d = rng.standard_normal(N)*np.sqrt(2)
        e = np.sqrt(rng.chisquare(beta*np.arange(N-1, 0, -1)))
        R = 2*np.sqrt(beta*N)
        x = eigvalsh_tridiagonal(d, e, lapack_driver='sterf')
        u = np.clip(x/R, -1, 1)
        F = N*(0.5 + (u*np.sqrt(1-u*u) + np.arcsin(u))/np.pi)
        lo, hi = int(N*(0.5-keep/2)), int(N*(0.5+keep/2))
        s = np.diff(F[lo:hi]); out.append(s); tot += s.size
    return np.concatenate(out)[:nspac]
