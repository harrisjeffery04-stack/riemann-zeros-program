# Build the labelled window corpus for PREREG_DETECTOR_8020_FROZEN_2026-12-23.md. Features only; no model, no split read.
import numpy as np, json, sys
from multiprocessing import Pool
import stats15 as S
TP = 2*np.pi; W = 5000
PF = '/mnt/project-files/'
def windows(s):
    n = s.size//W
    return [s[i*W:(i+1)*W] for i in range(n)]
def feats(w):
    w = w/w.mean()
    d = S.compute(w)
    c = [float(d[k]) for k in S.NAMES]
    x = w - 1.0
    ac = [float(np.dot(x[:-k], x[k:])/np.dot(x, x)) for k in (1, 2, 3)]
    return c + [float(w.var())] + ac
def gen(args):
    kind, seed = args
    rng = np.random.default_rng(seed)
    if kind == 'POI':
        return rng.exponential(1.0, 40*W)
    return S.beta_stream(40*W, 2.0 if kind == 'GUE' else 1.0, rng, N=4000)
if __name__ == '__main__':
    rows = []  # (source, unit, cls, window_index, t_mid)
    W_list = []
    z = np.load(PF+'riemann_math_check_2026-12-20/zeros_2M.npy')
    mid = 0.5*(z[1:]+z[:-1]); s = np.diff(z)*np.log(mid/TP)/TP
    B = 200000
    for b in range(10):
        a, e = b*B, (((b+1)*B) if b < 9 else s.size)
        for i, w in enumerate(windows(s[a:e])):
            rows.append(('zeta2M', f'A{b+1}', 'ARITH', i, float(mid[a+i*W+W//2]))); W_list.append(w)
    D = PF+'bk_variance_check_2026-12-21/'
    for tag in ['H8', 'H9', 'H10', 'H11R']:
        off = np.load(D+f'zeros_{tag}_offsets.npy'); t0 = json.load(open(D+f'zeros_{tag}_meta.json'))['t0']
        m = t0 + 0.5*(off[1:]+off[:-1]); ss = np.diff(off)*np.log(m/TP)/TP
        for i, w in enumerate(windows(ss)):
            rows.append(('zeta_fresh', tag, 'ARITH', i, float(m[i*W+W//2]))); W_list.append(w)
    for ch in ['4_m4', '5_2', '5_1']:
        t = np.load(PF+f'cast_class_test_2026-12-23/dirichlet/{ch}.npy'); q = json.load(open(PF+f'cast_class_test_2026-12-23/dirichlet/{ch}_meta.json'))['q']
        m = 0.5*(t[1:]+t[:-1]); ss = np.diff(t)*np.log(q*m/TP)/TP
        for i, w in enumerate(windows(ss)):
            rows.append(('dirichlet', ch.replace('_', ':'), 'ARITH', i, float(m[i*W+W//2]))); W_list.append(w)
    jobs = [('GUE', 2026123000+i) for i in range(10)] + [('GOE', 2026123100+i) for i in range(5)] + [('POI', 2026123200+i) for i in range(5)]
    with Pool(4) as p: streams = p.map(gen, jobs)
    for (kind, seed), st in zip(jobs, streams):
        u = seed % 100
        for i, w in enumerate(windows(st)):
            rows.append((kind, f'{kind}{u}', 'NOISE', i, float('nan'))); W_list.append(w)
    with Pool(4) as p: X = np.array(p.map(feats, W_list, chunksize=20))
    names = S.NAMES + ['var', 'ac1', 'ac2', 'ac3']
    np.savez('../corpus_features.npz', X=X, names=np.array(names), source=np.array([r[0] for r in rows]), unit=np.array([r[1] for r in rows]),
             cls=np.array([r[2] for r in rows]), widx=np.array([r[3] for r in rows]), tmid=np.array([r[4] for r in rows]))
    from collections import Counter
    print(Counter((r[1]) for r in rows)); print(X.shape, np.isfinite(X).all())
