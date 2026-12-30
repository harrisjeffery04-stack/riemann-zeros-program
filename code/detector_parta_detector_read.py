# PART A (scale-up): Detector F read, no retraining. Fires once under
# PREREG_SCALEUP_PARTA_DETECTOR_READ_FROZEN_2026-12-23.md.
# fit()/calls()/summ() replicated line for line from code/train_eval.py (which is not import-safe);
# feats()/windows()/gen() imported from code/build_corpus.py unchanged.
import numpy as np, json, sys, os, time
from multiprocessing import Pool
CODE = os.path.dirname(os.path.abspath(__file__)) + '/code_2026-12-23/code'
sys.path.insert(0, CODE)
import stats15 as S
from build_corpus import feats, windows, gen
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
WS = os.path.expanduser('~/workspace/research/riemann_zeros_map/scaleup_103b_2026-12-23')
DAT = WS + '/data'; TP = 2*np.pi; W = 5000
def fit(Xt, yt):
    sc = StandardScaler().fit(Xt)
    m = LogisticRegression(C=1.0, class_weight='balanced', max_iter=5000).fit(sc.transform(Xt), yt)
    return lambda Z: m.predict_proba(sc.transform(Z))[:, 1]
def calls(p, w):
    c = np.full(p.size, -1); c[p >= 0.5+w] = 1; c[p <= 0.5-w] = 0; return c
def summ(c, yy):
    com = c >= 0
    out = dict(n=int(c.size), commit=int(com.sum()), commit_rate=float(com.mean()))
    acc = []
    for k in (0, 1):
        sel = com & (yy == k)
        if sel.sum(): acc.append(float((c[sel] == k).mean()))
    out['bca'] = float(np.mean(acc)) if acc else float('nan')
    out['acc'] = float((c[com] == yy[com]).mean()) if com.sum() else float('nan')
    return out
if __name__ == '__main__':
    t0 = time.time()
    d = np.load(WS + '/code/corpus_features.npz', allow_pickle=False)
    X, unit, cls = d['X'], d['unit'], d['cls']
    y = (cls == 'ARITH').astype(int)
    TEST_UNITS = {'A4', 'A8', 'H10', 'H11R', '5:1', 'GUE8', 'GUE9', 'GOE4', 'POI4'}
    is_test = np.isin(unit, list(TEST_UNITS))
    nA = {u: int((unit == u).sum()) for u in ['A3', 'A5', 'A7', 'A9']}
    widx = d['widx']
    guard = ((unit == 'A3') & (widx == nA['A3']-1)) | ((unit == 'A5') & (widx == 0)) | ((unit == 'A7') & (widx == nA['A7']-1)) | ((unit == 'A9') & (widx == 0))
    is_train = (~is_test) & (~guard)
    cols = list(range(19))  # Detector F
    Xd = X[:, cols]
    f = fit(Xd[is_train], y[is_train])
    w = json.load(open(WS + '/code/knob_pick.json'))['F']['picked_w']
    print('frozen w (F):', w, '| train windows:', int(is_train.sum()), flush=True)
    # INSTRUMENT CHECK on the original 20 (frozen in the prereg)
    pt = f(Xd[is_test]); c = calls(pt, w); yt = y[is_test]; ut = unit[is_test]
    chk = summ(c, yt)
    orig = json.load(open(WS + '/code/results_read20.json'))['F']
    per_addr = {}
    for u in sorted(TEST_UNITS):
        sel = ut == u; s = summ(c[sel], yt[sel])
        s['called_ARITH'] = int((c[sel] == 1).sum()); s['called_NOISE'] = int((c[sel] == 0).sum()); s['abstain'] = int((c[sel] == -1).sum())
        per_addr[u] = s
    match = (abs(chk['bca'] - orig['overall']['bca']) < 1e-12 and chk['acc'] == orig['overall']['acc']
             and all(per_addr[u]['called_ARITH'] == orig['per_address'][u]['called_ARITH'] and per_addr[u]['called_NOISE'] == orig['per_address'][u]['called_NOISE'] for u in TEST_UNITS))
    print('INSTRUMENT CHECK:', 'PASS' if match else 'FAIL', 'refit bca', chk['bca'], 'orig bca', orig['overall']['bca'], flush=True)
    if not match:
        json.dump(dict(instrument_check='FAIL', refit_overall=chk, orig_overall=orig['overall']), open(WS + '/results/parta_instrument_check_FAIL.json', 'w'), indent=1)
        print('STOP: refit does not reproduce the original read; new heights NOT read.'); sys.exit(1)
    # Build the new windows
    jobs_w = []   # (address, cls, window)
    for tag in ['R6', 'R7', 'R8', 'R9', 'R10']:
        z = np.load(f'{DAT}/lmfdb_{tag}.npy'); s = S.unfold_zeros(z)
        for i, win in enumerate(windows(s)): jobs_w.append((tag, 'ARITH', win))
    for tag in ['O12', 'O21', 'O22']:
        off = np.load(f'{DAT}/odlyzko_{tag}_offsets.npy')
        # Unfolding with the frozen formula; the midpoint height base + off_mid is evaluated in
        # mpmath from the exact base string (float64 cannot hold the O21/O22 bases, and at O12 it
        # would cost ~3e-5 per ordinate). Spacings themselves are differences of the offsets.
        import mpmath
        base = mpmath.mpf(json.load(open(f'{DAT}/odlyzko_{tag}_meta.json'))['base_str'])
        mid_off = 0.5*(off[1:] + off[:-1])
        Lv = np.array([float(mpmath.log((base + mpmath.mpf(float(m)))/(2*mpmath.pi))) for m in mid_off])
        s = np.diff(off)*Lv/TP
        for i, win in enumerate(windows(s)): jobs_w.append((tag, 'ARITH', win))
    neg_jobs = [('GUE', 2026124000+i) for i in range(9)] + [('GOE', 2026124100+i) for i in range(9)] + [('POI', 2026124200+i) for i in range(9)]
    with Pool(2) as p: streams = p.map(gen, neg_jobs)
    need = {'GUE': 333, 'GOE': 333, 'POI': 332}
    for (kind, seed), st in zip(neg_jobs, streams):
        for win in windows(st):
            if need[kind] > 0:
                jobs_w.append((kind+'-neg', 'NOISE', win)); need[kind] -= 1
    print('windows built:', len(jobs_w), 'need left:', need, flush=True)
    with Pool(2) as p: Xn = np.array(p.map(feats, [j[2] for j in jobs_w], chunksize=20))
    pn = f(Xn); cn = calls(pn, w)
    addrs = [j[0] for j in jobs_w]; yn = np.array([1 if j[1] == 'ARITH' else 0 for j in jobs_w])
    out = dict(instrument_check='PASS', w=w, per_address={}, pooled={})
    order = ['R6', 'R7', 'R8', 'R9', 'R10', 'O12', 'O21', 'O22', 'GUE-neg', 'GOE-neg', 'POI-neg']
    for u in order:
        sel = np.array([a == u for a in addrs]); s = summ(cn[sel], yn[sel])
        s['called_ARITH'] = int((cn[sel] == 1).sum()); s['called_NOISE'] = int((cn[sel] == 0).sum()); s['abstain'] = int((cn[sel] == -1).sum())
        s['mean_p_arith'] = float(pn[sel].mean()); out['per_address'][u] = s
    neg_all = np.array([a.endswith('-neg') for a in addrs])
    for u in ['R6', 'R7', 'R8', 'R9', 'R10', 'O12', 'O21', 'O22']:
        sel = np.array([a == u for a in addrs])
        cc = np.concatenate([cn[sel], cn[neg_all]]); yy = np.concatenate([yn[sel], yn[neg_all]])
        out['pooled'][u] = summ(cc, yy)
    acc = {u: out['per_address'][u]['acc'] for u in ['R6', 'R7', 'R8', 'R9', 'R10']}
    out['prediction_holds'] = bool(acc['R10'] < acc['R6'] and out['per_address']['O21']['called_ARITH'] == 0 and out['per_address']['O22']['called_ARITH'] == 0)
    for u in order: print(u, out['per_address'][u], flush=True)
    print('pooled bca:', {u: round(out['pooled'][u]['bca'], 4) for u in out['pooled']}, flush=True)
    print('PREDICTION HOLDS:', out['prediction_holds'], flush=True)
    json.dump(out, open(WS + '/results/parta_detector_read_results.json', 'w'), indent=1)
    np.savez(WS + '/results/parta_new_windows_features.npz', X=Xn, addr=np.array(addrs), y=yn, p=pn)
    print('PART A DONE', round(time.time()-t0), 's')
