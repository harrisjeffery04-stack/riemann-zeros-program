# AMENDMENT 02: small primes one by one (Landau). Fired once.
import numpy as np, json, mpmath
from multiprocessing import Pool
import stats15 as S
mpmath.mp.dps = 50
TP = 2*np.pi; PF = '/mnt/project-files/'
XS = [2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 25, 27, 32, 49]
CTRL = [6, 10, 12, 14, 15, 18]
LAM = {2: np.log(2), 3: np.log(3), 4: np.log(2), 5: np.log(5), 7: np.log(7), 8: np.log(2), 9: np.log(3), 11: np.log(11), 13: np.log(13),
       16: np.log(2), 25: np.log(5), 27: np.log(3), 32: np.log(2), 49: np.log(7)}
def Nbar(t): return t/TP*np.log(t/(TP*np.e)) + 7/8
def Ninv(u, t0, ref):
    t = np.interp(u, Nbar(ref), ref)
    for _ in range(60):
        t = t - (Nbar(t)-u)/(np.log(t/TP)/TP)
    return t
def base_phase(t0, x):  # t0*log x mod 2pi, exact
    return float(mpmath.fmod(mpmath.mpf(t0)*mpmath.log(x), 2*mpmath.pi))
def sums(t0, off, weights=None):
    # gamma = t0 + off ; returns {x: complex sum of w * x^(i gamma)}
    out = {}
    for x in XS + CTRL:
        ph = base_phase(t0, x) + off*np.log(x)
        e = np.exp(1j*ph)
        out[x] = e.sum() if weights is None else (weights*e).sum()
    return out
def streams(gam_off, t0):
    g = t0 + gam_off  # only for local density (float precision fine for unfolding)
    s = np.diff(gam_off)*np.log(0.5*(g[1:]+g[:-1])/TP)/TP
    y = np.where(s >= 1, -1.0, 1.0)
    z = y[:-2]*y[1:-1]*y[2:]
    wy = np.zeros(gam_off.size); wy[:-1] = y - y.mean()
    wz = np.zeros(gam_off.size); wz[:-3] = z - z.mean()
    return wy, wz
def gue_chunk(i): return S.beta_stream(200105, 2.0, np.random.default_rng(2026123600+i), N=4000)
def surrogate_offsets(t0, n, sp, ref):
    u0 = Nbar(t0); u = u0 + np.concatenate([[0.0], np.cumsum(sp[:n-1])])
    return Ninv(u, t0, ref) - t0
if __name__ == '__main__':
    with Pool(4) as p: G = p.map(gue_chunk, range(10))
    addrs = []
    z = np.load(PF+'riemann_math_check_2026-12-20/zeros_2M.npy'); B = 200000
    for b in range(10):
        a, e = b*B, ((b+1)*B if b < 9 else z.size)
        t0 = float(z[a]); addrs.append((f'A{b+1}', t0, z[a:e]-t0))
    D = PF+'bk_variance_check_2026-12-21/'
    for tag in ['H8', 'H9', 'H10', 'H11R']:
        off = np.load(D+f'zeros_{tag}_offsets.npy'); t0 = json.load(open(D+f'zeros_{tag}_meta.json'))['t0']
        addrs.append((tag, float(t0), off.astype(float)))
    rng = np.random.default_rng(20261223)
    res = []
    for name, t0, off in addrs:
        n = off.size; T1 = t0+off[0]; T2 = t0+off[-1]; tmed = t0+off[n//2]; L = np.log(tmed/TP)
        S0 = sums(t0, off); wy, wz = streams(off, t0); SY = sums(t0, off, wy); SZ = sums(t0, off, wz)
        # surrogates
        sur = []; surY = []; surZ = []
        for g in G:
            so = surrogate_offsets(t0+off[0], n, g, t0+off) + off[0]
            sur.append(sums(t0, so)); a_, b_ = streams(so, t0); surY.append(sums(t0, so, a_)); surZ.append(sums(t0, so, b_))
        # shuffled spacings
        sp = rng.permutation(np.diff(off)); sh = np.concatenate([[off[0]], off[0]+np.cumsum(sp)]); SH = sums(t0, sh)
        rows = {}
        for x in XS + CTRL:
            tau = min(np.log(x)/L, 1.0); se_an = np.sqrt(n*tau/2)
            sre = np.std([s[x].real for s in sur], ddof=1); sim = np.std([s[x].imag for s in sur], ddof=1)
            se = max(se_an, sre, sim)
            P = -((T2-T1)/TP)*LAM.get(x, 0.0)/np.sqrt(x)
            v = S0[x]; zre = (v.real-P)/se; zim = v.imag/se
            def carry(V, SS):
                r = np.std([s[x].real for s in SS], ddof=1); i = np.std([s[x].imag for s in SS], ddof=1)
                return dict(re=float(V[x].real), im=float(V[x].imag), z_re=float(V[x].real/r), z_im=float(V[x].imag/i),
                            carries=bool(max(abs(V[x].real/r), abs(V[x].imag/i)) > 4))
            rows[x] = dict(pred=float(P), re=float(v.real), im=float(v.imag), se=float(se), se_analytic=float(se_an),
                           se_sur_re=float(sre), se_sur_im=float(sim), z_re=float(zre), z_im=float(zim),
                           amp_per_height=float(v.real/((T2-T1)/TP)), amp_pred=float(-LAM.get(x, 0.0)/np.sqrt(x)),
                           phase=float(np.angle(v)), anomaly=bool(abs(zre) > 4 or abs(zim) > 4),
                           gue_sur_mean_re=float(np.mean([s[x].real for s in sur])), shuffled_re=float(SH[x].real), shuffled_im=float(SH[x].imag),
                           bits=carry(SY, surY), three_in_row=carry(SZ, surZ))
        res.append(dict(address=name, n=n, T1=T1, T2=T2, L=float(L), rows=rows))
        print(name, n, ' '.join(f"{x}:{rows[x]['amp_per_height']:+.3f}/{rows[x]['amp_pred']:+.3f}(z{rows[x]['z_re']:+.1f},{rows[x]['z_im']:+.1f}){'!' if rows[x]['anomaly'] else ''}" for x in XS + CTRL), flush=True)
    summ = {}
    for x in XS + CTRL:
        fires = [r['address'] for r in res if r['rows'][x]['anomaly']]
        summ[x] = dict(fires=fires, verdict=('STRUCTURAL ANOMALY' if len(fires) >= 2 else 'CORRECT NEGATIVE'),
                       bits_carry=[r['address'] for r in res if r['rows'][x]['bits']['carries']],
                       three_carry=[r['address'] for r in res if r['rows'][x]['three_in_row']['carries']])
    json.dump(dict(addresses=res, summary=summ), open('../small_primes_results.json', 'w'), indent=1)
    for x, v in summ.items(): print(x, v)
