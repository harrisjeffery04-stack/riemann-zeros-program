# read_driver_zc1.py -- Part 2 read driver for PREREG ZC-1.
#
# Governing document: PREREG_SELF_COMPUTED_ZEROS_BLIP_FROZEN_2026-12-26.md
# (sha256 342869349c2facfd344660d96a7212b670cebce219f9b8b08c272cba69596ea6),
# sections 4 (the read), 5 (answer key and pass lines), 6 (ablation).
# ZC-1 is frozen; this driver implements it, it does not amend it.
#
# FIRE DISCIPLINE (prereg sections 3, 4, 8): the read fires ONCE, only after
# C1-C3 pass for all seven lists, and only with this driver's sha256 and
# environment written to FREEZE_RECORD_PART2_ZC1.md. Importing this module
# verifies the six Detector F component hashes and fails closed on any
# mismatch; importing it reads no zero and fits nothing. main() refuses to
# run without --fire, a --checks file asserting C1-C3, and an --out-dir.
#
# IMPLEMENTATION NOTES (places where the prereg's compressed wording needs a
# reading; each is flagged again in FREEZE_RECORD_PART2_ZC1.md):
#  N1. Consistency constants. Section 4 prints Part A's p as 0.172 and 0.527
#      with tolerance 1e-4. The recorded Part A values (results/
#      parta_detector_read_results.json, the read of record) are
#      0.1724750347873886 (O21) and 0.5274159049658159 (O22); both differ from
#      the printed roundings by more than 1e-4, so a literal comparison
#      against 0.172 / 0.527 could never pass, even on a perfect
#      reproduction. The gate below compares against the exact recorded
#      values at the frozen 1e-4 tolerance.
#  N2. r-hat. Section 5 fits Models A and B "on m against N_eff" and states
#      that each gives "a predicted m-hat and r-hat". The r-hat used here is
#      the same model form fitted to r against N_eff with the same
#      window-count weights, Model A clamped below at the GUE null's r (the
#      analogue of the frozen m clamp), Model B built on the GUE null's r
#      (the analogue of the frozen m_GUE fixing).
#  N3. Bands. "From the fit residuals plus the window-to-window sd of p at
#      that height divided by sqrt(10)": implemented as
#      sigma = sqrt(sigma_resid^2 + (sd_height / sqrt(n_w))^2), band =
#      prediction +/- z * sigma, z = 1.959964 (95%) / 2.575829 (99%),
#      sigma_resid the window-count-weighted RMS residual of the fit. For
#      r-hat bands the height term uses the window-to-window sd of the 0/1
#      ARITH call at that height. For the SECONDARY line n_w = 8.
#  N4. Null windows. "1,000 windows each from build_corpus.py gen()" with
#      seeds base + i: one gen() stream carries 200,000 spacings = 40
#      windows, so 25 streams (i = 0..24) make exactly 1,000 windows.
#  N5. List file format. Production lists are read as text, one zero per
#      line, first whitespace-separated token = the ordinate as a decimal
#      string (parsed by mpmath at 50 digits). A radius column, if present,
#      is ignored by the read (radii are C-side, production stage).
import hashlib
import json
import math
import os
import sys

import numpy as np

# --------------------------------------------------------------------------
# Section 4 component verification (import time, fail closed).
# --------------------------------------------------------------------------
CODE_DIR = os.environ.get(
    'ZC1_CODE_DIR',
    os.path.expanduser('~/workspace/research/riemann_zeros_map/scaleup_103b_2026-12-23/code'))
COMPONENT_HASHES = {
    'code_2026-12-23/code/stats15.py':
        'cf080288bff12fa5125c9ded943b2ea173d18c9a1198ec4241993673e59ebc26',
    'code_2026-12-23/code/build_corpus.py':
        '4929b8b20e86bada651efbd24674b6054cc45c0710c4bf9406fd5b6a636c9326',
    'corpus_features.npz':
        'a755a3569b16cbd3569e705b033b6d8201e53e0452e58ad25cb1d89df37d3cbd',
    'knob_pick.json':
        'e3e65f9a9d4b2e592cec03bce318d1f038094def0b72a75b5a61d5c2d9c4265a',
    'parta_detector_read.py':
        '25bee18807425826b3a28c584c3ae4eaf74a237103d2fde498dbf22f8e4470e6',
    'results_read20.json':
        'eb39ca97af2073ff0b838e8f71389b1042f4f0d8c548ef18ac75f69e810cdc00',
}
PREREG_SHA256 = '342869349c2facfd344660d96a7212b670cebce219f9b8b08c272cba69596ea6'


def _sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def verify_components(code_dir=CODE_DIR):
    """Re-hash the six frozen Detector F components; raise on any mismatch.
    Hashing only: nothing is loaded, fitted, or read as data here."""
    out = {}
    for rel, want in COMPONENT_HASHES.items():
        got = _sha256(os.path.join(code_dir, rel))
        if got != want:
            raise RuntimeError(
                f'ZC-1 component hash mismatch: {rel}: got {got}, frozen {want}. '
                'Fail closed: nothing is read.')
        out[rel] = got
    return out


VERIFIED_COMPONENTS = verify_components()

# Byte-identical component imports (same sys.path route as parta_detector_read.py).
sys.path.insert(0, os.path.join(CODE_DIR, 'code_2026-12-23', 'code'))
import stats15 as S            # noqa: E402  (hash-verified above)
from build_corpus import feats, windows, gen  # noqa: E402  (hash-verified above)

CORPUS_PATH = os.path.join(CODE_DIR, 'corpus_features.npz')

# --------------------------------------------------------------------------
# Detector F fit / calls / summ, replicated line for line from the
# hash-verified parta_detector_read.py (which replicates train_eval.py).
# --------------------------------------------------------------------------


def fit(Xt, yt):
    from sklearn.linear_model import LogisticRegression
    from sklearn.preprocessing import StandardScaler
    sc = StandardScaler().fit(Xt)
    m = LogisticRegression(C=1.0, class_weight='balanced', max_iter=5000).fit(sc.transform(Xt), yt)
    return lambda Z: m.predict_proba(sc.transform(Z))[:, 1]


def calls(p, w):
    c = np.full(p.size, -1)
    c[p >= 0.5 + w] = 1
    c[p <= 0.5 - w] = 0
    return c


def summ(c, yy):
    com = c >= 0
    out = dict(n=int(c.size), commit=int(com.sum()), commit_rate=float(com.mean()))
    acc = []
    for k in (0, 1):
        sel = com & (yy == k)
        if sel.sum():
            acc.append(float((c[sel] == k).mean()))
    out['bca'] = float(np.mean(acc)) if acc else float('nan')
    out['acc'] = float((c[com] == yy[com]).mean()) if com.sum() else float('nan')
    return out


# --------------------------------------------------------------------------
# Frozen constants (prereg sections 1, 4, 5, 6).
# --------------------------------------------------------------------------
W = 5000                       # spacings per window (Detector F's frozen window)
N_WINDOWS = 10                 # windows per list
T_PRIMARY = 0.0                # frozen T knob: commit every window, ARITH iff p >= 0.5
T_SWEEP = [0.0, 0.10, 0.20, 0.30, 0.45]
MP_DPS = 50                    # mpmath digits for unfolding (prereg: no less than 40)

# Instrument reproduction gate (section 4): refit must reproduce these or
# nothing is read. GATE_BCA_TOL follows Part A's own check (< 1e-12).
GATE_BCA = 0.9696428571428571
GATE_CORRECT = 264
GATE_N = 272
GATE_BCA_TOL = 1e-12

# Consistency check (section 4), exact recorded Part A values (note N1).
CONSISTENCY_P = {'H21': 0.1724750347873886, 'H22': 0.5274159049658159}
CONSISTENCY_TOL = 1e-4
CONSISTENCY_SOURCE = 'results/parta_detector_read_results.json'

# The seven lists (section 1): label -> first zero number.
LIST_FIRST_INDEX = {
    'L12': 10**12 + 1, 'L14': 10**14 + 1, 'L16': 10**16 + 1,
    'L18': 10**18 + 1, 'L20': 10**20 + 1,
    'H21': 10**21 + 1, 'H22': 10**22 + 1,
}
LADDER_NEW = ['L12', 'L14', 'L16', 'L18', 'L20']

# Fade ladder, R6-R10 at their recorded Part A values (section 5;
# results/parta_detector_read_results.json; 199 windows each, w = 0).
# t = the address's first zero (lmfdb_R*_meta.json first_ordinate_str).
LADDER_R = {
    'R6': dict(n=199, m=0.8944490341822242, arith=199,
               t='3000000.4906787265781599245253474968203'),
    'R7': dict(n=199, m=0.840033692729732, arith=199,
               t='30000000.0885631946229316255029693068567'),
    'R8': dict(n=199, m=0.7455289733146634, arith=191,
               t='300000000.1628424974359449800314072393561'),
    'R9': dict(n=199, m=0.742210181582234, arith=185,
               t='3000000000.2304059448042757228134644366649'),
    'R10': dict(n=199, m=0.6385596528432756, arith=154,
                t='30000000000.2915252914432761507163852177799'),
}

# Nulls (section 4): kind -> (gen kind, seed base, hard line on ARITH rate at w = 0).
NULL_KINDS = {'GUE': ('GUE', 2026122600, 0.07),
              'GOE': ('GOE', 2026122700, 0.005),
              'POI': ('POI', 2026122800, 0.005)}
NULL_N_WINDOWS = 1000

# Ablation arms (section 6): name -> (feature columns, Part A w of record,
# from results/parta_ablation_results.json / the Part A results sheet).
ABLATION_ARMS = {
    'FULL': (list(range(19)), 0.0),
    'CAST alone': (list(range(15)), 0.25),
    'VAR alone': ([15], 0.15),
    'AC alone': ([16, 17, 18], 0.0),
    'F minus CAST': ([15, 16, 17, 18], 0.0),
    'F minus VAR': (list(range(15)) + [16, 17, 18], 0.0),
    'F minus AC': (list(range(16)), 0.20),
}
SINGLE_PIECES = ['CAST alone', 'VAR alone', 'AC alone']

# Legacy line (section 5): the high-tables lines with the N_eff matrix
# control, recorded in RESULTS_BLIP_CONTROL_CHECK_2026-12-26.md (Dec 26,
# 2026; synthetic matrices only; the zeros' rates are the recorded Part A
# read). Reported, not a verdict; DISCLOSE ONLY printed beside it.
LEGACY_LINE = {
    'verdict_beside': 'DISCLOSE ONLY',
    'source': 'RESULTS_BLIP_CONTROL_CHECK_2026-12-26.md',
    'rows': [
        dict(address='R8', build='Joined CUE of size 4', windows=1000,
             arith_rate=0.032, mean_p=0.145, zeros_arith_rate=0.960),
        dict(address='R8', build='Seam-free, beta 2.2 matched', windows=1000,
             arith_rate=0.078, mean_p=0.218, zeros_arith_rate=0.960),
        dict(address='R10', build='Joined CUE of size 5', windows=1000,
             arith_rate=0.007, mean_p=0.073, zeros_arith_rate=0.774),
        dict(address='R10', build='Seam-free, beta 2.1 matched', windows=1000,
             arith_rate=0.047, mean_p=0.191, zeros_arith_rate=0.774),
        dict(address='none', build='GUE anchor (beta 2)', windows=1000,
             arith_rate=0.044, mean_p=0.172, zeros_arith_rate=None),
    ],
}

Z95 = 1.959963984540054
Z99 = 2.5758293035489004


# --------------------------------------------------------------------------
# Unfolding (section 4). Two code paths:
#  - unfold_exact_theta: the frozen read unfolding, s_i = (theta(t_{i+1}) -
#    theta(t_i)) / pi, Riemann-Siegel theta in mpmath at MP_DPS digits.
#  - unfold_logmid: Part A's own log-midpoint unfolding, used ONLY by the
#    consistency check.
# Ordinates are carried as mpmath mpf parsed from decimal strings: at
# t ~ 1e22 a float64 cannot represent consecutive ordinates.
# --------------------------------------------------------------------------
from mpmath import mp, mpf  # noqa: E402

mp.dps = MP_DPS


def to_mpf_list(ordinates):
    return [o if isinstance(o, mpf) else mpf(str(o)) for o in ordinates]


def load_ordinates(path):
    """Production list file (note N5): one zero per line, first token the
    ordinate as a decimal string."""
    out = []
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            out.append(mpf(line.split()[0]))
    return out


def unfold_exact_theta(ordinates):
    from mpmath import siegeltheta, pi
    ts = to_mpf_list(ordinates)
    th = [siegeltheta(t) for t in ts]
    return np.array([float((th[i + 1] - th[i]) / pi) for i in range(len(ts) - 1)])


def unfold_logmid(ordinates):
    from mpmath import log, pi
    ts = to_mpf_list(ordinates)
    out = np.empty(len(ts) - 1)
    for i in range(len(ts) - 1):
        mid = (ts[i] + ts[i + 1]) / 2
        out[i] = float((ts[i + 1] - ts[i]) * log(mid / (2 * pi)) / (2 * pi))
    return out


def make_windows(spacings, n_windows=N_WINDOWS):
    """Exactly n_windows non-overlapping windows of W consecutive spacings
    (w0 = spacings 0..4999, ..., w9 = 45000..49999), via the byte-identical
    build_corpus.windows(). Fails closed on any other count."""
    wins = windows(np.asarray(spacings, dtype=float))
    if len(wins) != n_windows:
        raise ValueError(f'expected {n_windows} windows of {W} spacings, got {len(wins)} '
                         f'from {np.size(spacings)} spacings')
    return wins


def window_zero_range(first_index, k):
    """Window k covers spacings 5000k..5000k+4999, i.e. the gaps between
    zeros first_index+5000k .. first_index+5000k+5000."""
    return (first_index + k * W, first_index + k * W + W)


# --------------------------------------------------------------------------
# Per-window calls, address statistics, T sweep (sections 4 and 5).
# --------------------------------------------------------------------------
CALL_LABEL = {1: 'ARITH', 0: 'NOISE', -1: 'ABSTAIN'}


def per_window_rows(label, first_index, p):
    rows = []
    for k in range(p.size):
        row = dict(address=label, window=k,
                   zero_start=window_zero_range(first_index, k)[0],
                   zero_end=window_zero_range(first_index, k)[1],
                   p=float(p[k]))
        for w in T_SWEEP:
            row[f'call_w{w:.2f}'] = CALL_LABEL[int(calls(p[k:k + 1], w)[0])]
        rows.append(row)
    return rows


def address_stats(p):
    """r = fraction of windows called ARITH at w = 0; m = mean p(ARITH);
    sd_p / sd_call = window-to-window sd (ddof=1; 0.0 for a single window)."""
    p = np.asarray(p, dtype=float)
    called = (p >= 0.5).astype(float)
    return dict(n_windows=int(p.size),
                r=float(called.mean()), m=float(p.mean()),
                sd_p=float(p.std(ddof=1)) if p.size > 1 else 0.0,
                sd_call=float(called.std(ddof=1)) if p.size > 1 else 0.0)


def t_sweep(p):
    """Beside the primary w = 0: commit rate and ARITH among committed at
    every frozen T setting."""
    p = np.asarray(p, dtype=float)
    out = {}
    for w in T_SWEEP:
        c = calls(p, w)
        com = c >= 0
        out[f'{w:.2f}'] = dict(
            commit_rate=float(com.mean()),
            arith_among_committed=float((c[com] == 1).mean()) if com.sum() else float('nan'))
    return out


# --------------------------------------------------------------------------
# Corpus split and refit (Part A, replicated exactly) + the section 4
# instrument reproduction gate. These are the only functions that load
# corpus_features.npz; they run at fire time, never at import.
# --------------------------------------------------------------------------
TEST_UNITS = {'A4', 'A8', 'H10', 'H11R', '5:1', 'GUE8', 'GUE9', 'GOE4', 'POI4'}


def corpus_split(unit, cls, widx):
    y = (cls == 'ARITH').astype(int)
    is_test = np.isin(unit, list(TEST_UNITS))
    nA = {u: int((unit == u).sum()) for u in ['A3', 'A5', 'A7', 'A9']}
    guard = ((unit == 'A3') & (widx == nA['A3'] - 1)) | ((unit == 'A5') & (widx == 0)) | \
            ((unit == 'A7') & (widx == nA['A7'] - 1)) | ((unit == 'A9') & (widx == 0))
    is_train = (~is_test) & (~guard)
    return y, is_train, is_test


def load_corpus(corpus_path=CORPUS_PATH):
    d = np.load(corpus_path, allow_pickle=False)
    return d['X'], d['unit'], d['cls'], d['widx']


def refit(corpus_path=CORPUS_PATH, cols=None):
    """Detector F refit as in Part A on the frozen train split.
    Returns (predict_fn, info)."""
    if cols is None:
        cols = list(range(19))
    X, unit, cls, widx = load_corpus(corpus_path)
    y, is_train, is_test = corpus_split(unit, cls, widx)
    f = fit(X[is_train][:, cols], y[is_train])
    return f, dict(n_train=int(is_train.sum()), n_test=int(is_test.sum()), cols=list(cols))


def instrument_check(corpus_path=CORPUS_PATH, expected_bca=GATE_BCA,
                     expected_correct=GATE_CORRECT, expected_n=GATE_N):
    """Section 4 reproduction gate: the FULL refit, read on the original
    test units at w = 0, must reproduce bca and the correct count, or
    nothing is read. (Fire-time only; the build phase never calls this
    against the real corpus.)"""
    X, unit, cls, widx = load_corpus(corpus_path)
    y, is_train, is_test = corpus_split(unit, cls, widx)
    f = fit(X[is_train], y[is_train])
    pt = f(X[is_test])
    c = calls(pt, T_PRIMARY)
    yt = y[is_test]
    s = summ(c, yt)
    correct = int(((c == yt) & (c >= 0)).sum())
    ok = (abs(s['bca'] - expected_bca) < GATE_BCA_TOL
          and correct == expected_correct
          and int(is_test.sum()) == expected_n
          and s['commit'] == expected_n)
    return dict(passed=bool(ok), bca=s['bca'], expected_bca=expected_bca,
                correct=correct, expected_correct=expected_correct,
                n_test=int(is_test.sum()), commit=s['commit'], acc=s['acc'])


# --------------------------------------------------------------------------
# Consistency check (section 4; fire-time only). w0 of H21 and w0 of H22,
# read with Part A's log-midpoint unfolding, must reproduce Part A's p.
# --------------------------------------------------------------------------


def consistency_check(p_h21_w0, p_h22_w0):
    d21 = abs(p_h21_w0 - CONSISTENCY_P['H21'])
    d22 = abs(p_h22_w0 - CONSISTENCY_P['H22'])
    return dict(passed=bool(d21 <= CONSISTENCY_TOL and d22 <= CONSISTENCY_TOL),
                p_h21_w0=float(p_h21_w0), p_h22_w0=float(p_h22_w0),
                expected_h21=CONSISTENCY_P['H21'], expected_h22=CONSISTENCY_P['H22'],
                diff_h21=float(d21), diff_h22=float(d22), tol=CONSISTENCY_TOL)


def consistency_p(predict_fn, ordinates):
    """p(ARITH) of window w0 under log-midpoint unfolding (first 5001
    ordinates). predict_fn maps a (1, 19) feature array to p."""
    s = unfold_logmid(to_mpf_list(ordinates)[:W + 1])
    x = np.array([feats(s)])
    return float(predict_fn(x)[0])


# --------------------------------------------------------------------------
# Nulls (section 4): 1,000 windows per kind from build_corpus.gen(),
# fresh seeds base + i (note N4). Hard nulls fail -> verdict VOID.
# --------------------------------------------------------------------------


def build_null_windows(n_windows=NULL_N_WINDOWS):
    out = {}
    for label, (kind, base, _line) in NULL_KINDS.items():
        wins = []
        i = 0
        while len(wins) < n_windows:
            wins.extend(windows(gen((kind, base + i))))
            i += 1
        out[label] = wins[:n_windows]
    return out


def score_windows(predict_fn, wins):
    return np.array([float(predict_fn(np.array([feats(w)]))[0]) for w in wins])


def hard_null_check(null_stats):
    """null_stats: label -> address_stats dict. ARITH rate at w = 0 against
    the frozen hard lines (GUE <= 7.0%, GOE and Poisson <= 0.5%)."""
    details = {}
    ok = True
    for label, (_kind, _base, line) in NULL_KINDS.items():
        rate = null_stats[label]['r']
        passed = bool(rate <= line)
        ok = ok and passed
        details[label] = dict(arith_rate=rate, line=line, passed=passed)
    return dict(passed=bool(ok), details=details)


# --------------------------------------------------------------------------
# Section 5: N_eff, the two fade models, bands, verdict lines.
# --------------------------------------------------------------------------


def n_eff(t):
    """N_eff(t) = log(t / 2pi) / sqrt(12 x 1.57314), t the address's
    first zero."""
    return math.log(float(t) / (2 * math.pi)) / math.sqrt(12 * 1.57314)


def _wls_line(N, y, wts):
    """Window-count-weighted least squares y ~ a + b N. Returns
    (a, b, weighted RMS residual)."""
    sw = np.sqrt(wts)
    A = np.column_stack([np.ones_like(N), N]) * sw[:, None]
    coef, *_ = np.linalg.lstsq(A, y * sw, rcond=None)
    resid = y - (coef[0] + coef[1] * N)
    rms = float(np.sqrt(np.sum(wts * resid**2) / np.sum(wts)))
    return float(coef[0]), float(coef[1]), rms


def _fit_exp(N, y, wts, y_gue):
    """Model B form: y = y_gue + (y0 - y_gue) exp(-N / lambda), fitted by
    window-count-weighted least squares. Returns (y0, lambda, RMS) or
    (nan, nan, nan) if the fit fails."""
    from scipy.optimize import least_squares
    sw = np.sqrt(wts / np.mean(wts))

    def resid(th):
        y0, lam = th
        return sw * (y_gue + (y0 - y_gue) * np.exp(-N / lam) - y)

    try:
        sol = least_squares(resid, x0=[float(np.max(y)), 5.0],
                            bounds=([0.0, 1e-9], [2.0, 1e8]), max_nfev=10000)
        y0, lam = float(sol.x[0]), float(sol.x[1])
        r = y - (y_gue + (y0 - y_gue) * np.exp(-N / lam))
        rms = float(np.sqrt(np.sum(wts * r**2) / np.sum(wts)))
        return y0, lam, rms
    except Exception:
        return float('nan'), float('nan'), float('nan')


def fit_models(ladder, m_gue, r_gue):
    """ladder: list of dicts with keys addr, n (window count), m, r, t.
    Fits Models A and B on m (frozen) and, per note N2, on r. Returns a
    dict whose predict() gives m-hat / r-hat with 95% and 99% bands."""
    N = np.array([n_eff(e['t']) for e in ladder])
    wts = np.array([float(e['n']) for e in ladder])
    m = np.array([e['m'] for e in ladder])
    r = np.array([e['r'] for e in ladder])
    a_m, b_m, rms_m_A = _wls_line(N, m, wts)
    a_r, b_r, rms_r_A = _wls_line(N, r, wts)
    m0, lam_m, rms_m_B = _fit_exp(N, m, wts, m_gue)
    r0, lam_r, rms_r_B = _fit_exp(N, r, wts, r_gue)

    def band(pred, rms, sd_height, n_w, z):
        sig = math.sqrt(rms**2 + (sd_height / math.sqrt(n_w))**2)
        return (pred - z * sig, pred + z * sig)

    def predict(Nt, sd_p, sd_call, n_w):
        out = {}
        pmA = max(a_m + b_m * Nt, m_gue)
        prA = max(a_r + b_r * Nt, r_gue)
        out['A'] = dict(m_hat=pmA, r_hat=prA,
                        m_band95=band(pmA, rms_m_A, sd_p, n_w, Z95),
                        m_band99=band(pmA, rms_m_A, sd_p, n_w, Z99),
                        r_band95=band(prA, rms_r_A, sd_call, n_w, Z95),
                        r_band99=band(prA, rms_r_A, sd_call, n_w, Z99))
        if np.isfinite(m0):
            pmB = m_gue + (m0 - m_gue) * math.exp(-Nt / lam_m)
            out['B'] = dict(m_hat=pmB,
                            m_band95=band(pmB, rms_m_B, sd_p, n_w, Z95),
                            m_band99=band(pmB, rms_m_B, sd_p, n_w, Z99))
        else:
            out['B'] = dict(m_hat=float('nan'),
                            m_band95=(float('nan'), float('nan')),
                            m_band99=(float('nan'), float('nan')))
        if np.isfinite(r0):
            prB = r_gue + (r0 - r_gue) * math.exp(-Nt / lam_r)
            out['B']['r_hat'] = prB
            out['B']['r_band95'] = band(prB, rms_r_B, sd_call, n_w, Z95)
            out['B']['r_band99'] = band(prB, rms_r_B, sd_call, n_w, Z99)
        else:
            out['B']['r_hat'] = float('nan')
            out['B']['r_band95'] = (float('nan'), float('nan'))
            out['B']['r_band99'] = (float('nan'), float('nan'))
        return out

    return dict(params=dict(A=dict(a_m=a_m, b_m=b_m, a_r=a_r, b_r=b_r,
                                   rms_m=rms_m_A, rms_r=rms_r_A),
                            B=dict(m0=m0, lam_m=lam_m, r0=r0, lam_r=lam_r,
                                   rms_m=rms_m_B, rms_r=rms_r_B),
                            m_gue=m_gue, r_gue=r_gue),
                ladder_N=[float(x) for x in N], predict=predict)


def evaluate_verdict(addr_stats, fits, flags):
    """addr_stats: label -> address_stats dict plus 't' (first zero) for
    L12..L20, H21, H22. flags: dict with hard_null_ok, instrument_ok,
    consistency_ok, c123_ok. Returns the section 5 lines for the stats
    given (call twice: primary windows, then w2..w9 SECONDARY stats)."""
    out = dict(flags=dict(flags))
    h21, h22 = addr_stats['H21'], addr_stats['H22']
    pred21 = fits['predict'](n_eff(h21['t']), h21['sd_p'], h21['sd_call'], h21['n_windows'])
    pred22 = fits['predict'](n_eff(h22['t']), h22['sd_p'], h22['sd_call'], h22['n_windows'])
    out['predictions'] = {'H21': pred21, 'H22': pred22}
    out['n_eff'] = {'H21': n_eff(h21['t']), 'H22': n_eff(h22['t'])}
    failed = [k for k, v in flags.items() if not v]
    if failed:
        out['verdict'] = 'VOID'
        out['void_reasons'] = failed
        return out
    m22, r22, r21 = h22['m'], h22['r'], h21['r']
    real = all([
        m22 > pred22['A']['m_band99'][1], m22 > pred22['B']['m_band99'][1],
        r22 - pred22['A']['r_hat'] >= 0.30, r22 - pred22['B']['r_hat'] >= 0.30,
        r22 > r21])
    artifact = (pred22['A']['m_band95'][0] <= m22 <= pred22['A']['m_band95'][1]
                or pred22['B']['m_band95'][0] <= m22 <= pred22['B']['m_band95'][1]
                or r22 <= r21)
    out['verdict'] = 'BLIP REAL' if real else ('BLIP ARTIFACT' if artifact else 'UNRESOLVED')
    return out


def fade_line(addr_stats):
    """Fade prediction, its own line (section 5): the ladder's m falls
    with height, L12 > L14 > L16 > L18 > L20. Reported either way."""
    ms = [addr_stats[a]['m'] for a in LADDER_NEW]
    return dict(holds=bool(all(ms[i] > ms[i + 1] for i in range(len(ms) - 1))),
                m={a: addr_stats[a]['m'] for a in LADDER_NEW})


def ladder_entries(addr_stats):
    """R6-R10 at their recorded Part A values plus L12..L20 as read."""
    out = []
    for a, e in LADDER_R.items():
        out.append(dict(addr=a, n=e['n'], m=e['m'], r=e['arith'] / e['n'], t=e['t']))
    for a in LADDER_NEW:
        s = addr_stats[a]
        out.append(dict(addr=a, n=s['n_windows'], m=s['m'], r=s['r'], t=s['t']))
    return out


# --------------------------------------------------------------------------
# Section 6 ablation: arms at their Part A w, on every address and null;
# gap FULL minus best single piece to the add-only ledger.
# --------------------------------------------------------------------------


def run_ablation(corpus_path, groups):
    """groups: label -> (X (n,19) features, y). Each arm refits on its own
    columns (Part A train split) and reads every group at its Part A w."""
    X, unit, cls, widx = load_corpus(corpus_path)
    ytr, is_train, _ = corpus_split(unit, cls, widx)
    results = {}
    for name, (cols, w) in ABLATION_ARMS.items():
        f = fit(X[is_train][:, cols], ytr[is_train])
        per, all_c, all_y = {}, [], []
        for label, (Xg, yg) in groups.items():
            pg = f(Xg[:, cols])
            cg = calls(pg, w)
            s = summ(cg, yg)
            s['called_ARITH'] = int((cg == 1).sum())
            s['mean_p_arith'] = float(pg.mean())
            per[label] = s
            all_c.append(cg)
            all_y.append(yg)
        ca = np.concatenate(all_c)
        ya = np.concatenate(all_y)
        pooled = summ(ca, ya)
        com = ca >= 0
        se = float(np.sqrt(pooled['bca'] * (1 - pooled['bca']) / max(1, int(com.sum())))) \
            if np.isfinite(pooled['bca']) else float('nan')
        results[name] = dict(cols=list(cols), w=w, per_address=per, pooled=pooled,
                             pooled_bca_se=se)
    return results


def stamp_ablation(results, gue_label='GUE-null'):
    """The Part A stamp rule (parta_ablation.py), restricted to the three
    stamps section 6 allows. gap = FULL pooled bca - best single piece."""
    full = results['FULL']
    singles = {a: results[a] for a in SINGLE_PIECES}
    best = max(singles, key=lambda a: singles[a]['pooled']['bca'])
    gap = full['pooled']['bca'] - singles[best]['pooled']['bca']
    gap_se = float(np.hypot(full['pooled_bca_se'], singles[best]['pooled_bca_se']))
    gc = results['FULL']['per_address'][gue_label]
    gue_false = gc['called_ARITH'] / max(1, gc['commit'])
    beats_null = full['pooled']['bca'] > 0.5 and gue_false < 0.5
    if beats_null and all(full['pooled']['bca'] > singles[a]['pooled']['bca']
                          for a in singles) and gap > gap_se:
        stamp = 'SYNERGY'
    elif beats_null and gap <= gap_se:
        stamp = f'CARRIED ({best})'
    elif not beats_null:
        stamp = 'NO SIGNAL'
    else:  # unreachable in Part A's rule (gap > gap_se implies FULL > best);
        # kept so the stamp set stays the frozen three.
        stamp = f'CARRIED ({best})'
    loo = {a: full['pooled']['bca'] - results[a]['pooled']['bca']
           for a in ABLATION_ARMS if a != 'FULL'}
    return dict(stamp=stamp, best_single=best,
                best_single_bca=singles[best]['pooled']['bca'],
                full_bca=full['pooled']['bca'], gap=gap, gap_se=gap_se,
                gue_false_arith_frac=float(gue_false), loo_drops=loo)


def ablation_ledger_row(date_str, stamp_info, data_desc, nulls_desc,
                        run_label='ZC-1 read / zero_computer_2026-12-26'):
    """One row in the add-only format of /Nooner results/ABLATION_LEDGER.md:
    | date | run / folder | data | pieces | full score | best single piece
    (name, score) | leave-one-out drops | nulls | verdict | prereg hash |"""
    loo = '; '.join(f'{a} {d:+.4f}' for a, d in stamp_info['loo_drops'].items())
    pieces = ('FULL (19 feats); CAST alone (15); VAR alone (var); AC alone '
              '(ac1-3); F minus CAST; F minus VAR; F minus AC')
    return (f"| {date_str} | {run_label} | {data_desc} | {pieces} | "
            f"{stamp_info['full_bca']:.4f} | {stamp_info['best_single']}, "
            f"{stamp_info['best_single_bca']:.4f} | {loo} | {nulls_desc} | "
            f"{stamp_info['stamp']} | {PREREG_SHA256} |")


def append_ablation_row(ledger_path, row):
    """Add-only: append one row; never rewrite the file."""
    with open(ledger_path, 'a') as fh:
        fh.write(row + '\n')


# --------------------------------------------------------------------------
# Fire path (section 4: fires once, after C1-C3 pass for all seven lists).
# Not run in the build phase. Sequence: C1-C3 assertion -> instrument gate
# -> refit -> consistency check (stop on failure) -> nulls + hard nulls ->
# full read -> verdict lines -> ablation -> ledger row -> outputs.
# --------------------------------------------------------------------------


def _read_one_list(predict_fn, label, path):
    ords = load_ordinates(path)
    if len(ords) != 50001:
        raise ValueError(f'{label}: expected 50,001 zeros, file holds {len(ords)}')
    wins = make_windows(unfold_exact_theta(ords))
    X = np.array([feats(w) for w in wins])
    p = np.array([float(predict_fn(X[k:k + 1])[0]) for k in range(X.shape[0])])
    return ords, p, X


def fire(lists_dir, checks_path, out_dir, ledger_path=None):
    import datetime
    os.makedirs(out_dir, exist_ok=True)
    report = dict(prereg_sha256=PREREG_SHA256, driver_components=VERIFIED_COMPONENTS,
                  fired_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
    checks = json.load(open(checks_path))
    report['checks_file_sha256'] = _sha256(checks_path)
    c123 = checks.get('c1_c3', {})
    flags = dict(c123_ok=all(c123.get(a) is True for a in LIST_FIRST_INDEX),
                 instrument_ok=False, consistency_ok=False, hard_null_ok=False)
    if not flags['c123_ok']:
        report['verdict'] = 'VOID'
        report['void_reasons'] = ['C1-C3 not asserted passed for all seven lists; no zero opened']
        json.dump(report, open(os.path.join(out_dir, 'zc1_read_report.json'), 'w'), indent=1)
        return report
    gate = instrument_check()
    report['instrument_check'] = gate
    flags['instrument_ok'] = gate['passed']
    if not gate['passed']:
        report['verdict'] = 'VOID'
        report['void_reasons'] = ['instrument reproduction gate failed; nothing read']
        json.dump(report, open(os.path.join(out_dir, 'zc1_read_report.json'), 'w'), indent=1)
        return report
    predict_full, _info = refit()
    # Consistency check before the full read (section 4 order): w0 of H21
    # and H22 under Part A's log-midpoint unfolding.
    ords = {a: load_ordinates(os.path.join(lists_dir, f'{a}.txt')) for a in ('H21', 'H22')}
    cons = consistency_check(consistency_p(predict_full, ords['H21']),
                             consistency_p(predict_full, ords['H22']))
    report['consistency_check'] = cons
    flags['consistency_ok'] = cons['passed']
    if not cons['passed']:
        report['verdict'] = 'VOID'
        report['void_reasons'] = ['consistency check failed; the read stops here']
        json.dump(report, open(os.path.join(out_dir, 'zc1_read_report.json'), 'w'), indent=1)
        return report
    # Nulls.
    null_wins = build_null_windows()
    null_p = {k: score_windows(predict_full, v) for k, v in null_wins.items()}
    null_stats = {k: address_stats(p) for k, p in null_p.items()}
    hn = hard_null_check(null_stats)
    report['nulls'] = {k: dict(stats=null_stats[k], sweep=t_sweep(null_p[k])) for k in null_p}
    report['hard_null_check'] = hn
    flags['hard_null_ok'] = hn['passed']
    # The read itself.
    addr_stats, rows, groups, p_by_addr = {}, [], {}, {}
    for a in LIST_FIRST_INDEX:
        o, p, X = _read_one_list(predict_full, a, os.path.join(lists_dir, f'{a}.txt'))
        p_by_addr[a] = p
        st = address_stats(p)
        st['t'] = str(o[0])
        st['sweep'] = t_sweep(p)
        addr_stats[a] = st
        rows.extend(per_window_rows(a, LIST_FIRST_INDEX[a], p))
        groups[a] = (X, np.ones(10, dtype=int))
    for k, v in null_wins.items():
        groups[f'{k}-null'] = (np.array([feats(w) for w in v]),
                                np.zeros(len(v), dtype=int))
    report['per_window_table'] = rows
    report['address_stats'] = {a: {k2: v2 for k2, v2 in s.items() if k2 != 'sweep'}
                               for a, s in addr_stats.items()}
    report['t_sweeps'] = {a: s['sweep'] for a, s in addr_stats.items()}
    # Verdict lines.
    m_gue, r_gue = null_stats['GUE']['m'], null_stats['GUE']['r']
    fits = fit_models(ladder_entries(addr_stats), m_gue, r_gue)
    report['model_fits'] = fits['params']
    primary = evaluate_verdict(addr_stats, fits, flags)
    report['verdict'] = primary['verdict']
    report['predictions'] = primary['predictions']
    report['fade_prediction'] = fade_line(addr_stats)
    report['legacy_line'] = LEGACY_LINE
    # SECONDARY: H21/H22 on fresh windows w2..w9 alone (section 5).
    sec_stats = dict(addr_stats)
    for a in ('H21', 'H22'):
        st = address_stats(p_by_addr[a][2:])
        st['t'] = addr_stats[a]['t']
        sec_stats[a] = st
    secondary = evaluate_verdict(sec_stats, fits, flags)
    report['secondary_w2_w9'] = dict(label='SECONDARY', verdict=secondary['verdict'],
                                     predictions=secondary['predictions'],
                                     stats={a: sec_stats[a] for a in ('H21', 'H22')})
    # Ablation (section 6): the arms run on every address and null of the
    # completed read, whatever the verdict (a VOID from a failed hard null
    # still ran them; the stamp then reads as it reads).
    abl = run_ablation(CORPUS_PATH, groups)
    stamp = stamp_ablation(abl)
    report['ablation'] = dict(results=abl, stamp=stamp)
    if ledger_path:
        row = ablation_ledger_row(
            datetime.date.today().isoformat(), stamp,
            'ZC-1 self-computed lists L12-L20, H21, H22 (10 windows each) + 1,000-window nulls',
            'GUE/GOE/Poisson gen() streams, seeds 20261226xx/27xx/28xx')
        append_ablation_row(ledger_path, row)
        report['ablation_ledger_row'] = row
    json.dump(report, open(os.path.join(out_dir, 'zc1_read_report.json'), 'w'), indent=1)
    return report


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(description='ZC-1 Part 2 read driver (frozen prereg).')
    ap.add_argument('--fire', action='store_true',
                    help='fire the read once; requires --lists-dir, --checks, --out-dir')
    ap.add_argument('--lists-dir')
    ap.add_argument('--checks')
    ap.add_argument('--out-dir')
    ap.add_argument('--ledger')
    args = ap.parse_args(argv)
    if not args.fire:
        print('ZC-1 read driver armed; not fired. The read fires once, only after '
              'C1-C3 pass for all seven lists (prereg sections 3, 4, 8).')
        return 0
    if not (args.lists_dir and args.checks and args.out_dir):
        print('refusing: --fire requires --lists-dir, --checks and --out-dir')
        return 2
    rep = fire(args.lists_dir, args.checks, args.out_dir, args.ledger)
    print('VERDICT:', rep['verdict'])
    return 0 if rep['verdict'] != 'VOID' else 2


if __name__ == '__main__':
    sys.exit(main())
