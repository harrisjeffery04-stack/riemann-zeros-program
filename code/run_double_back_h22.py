#!/usr/bin/env python3
"""ONE-SHOT FIRE: Prime's H22 Double-Back Test on the Seven Existing ZC-1 Proven Zero Lists.
Governing prereg: PREREG_DRAFT_PRIME_DOUBLE_BACK_H22_2026-12-27.md
  (frozen SHA-256: b83ab4dc34aec981b7f947d804ad26188f03522a1f3874efe5706786dbd27406).
Task: TASK_FOR_PRIME_DOUBLE_BACK_H22_2026-12-27.md (Step 2 of Jeffery's zeros sequence).
Author/Seat: Prime · Grok Bot (Geppetto Works).
Mode: Add-only, read-only on all hashed inputs, one-shot fire, no retuning.
"""
import csv
import datetime
import hashlib
import json
import math
import os
import sys
import time
from multiprocessing import Pool

import mpmath
import numpy as np
from scipy.linalg import eigvalsh_tridiagonal
from scipy.optimize import least_squares

mpmath.mp.dps = 50
TP = 2.0 * math.pi
A_SPRT = math.log(99.0)
B_SPRT = -A_SPRT
Z95 = 1.959963984540054
Z99 = 2.5758293035489004
W = 5000
N_WINDOWS = 10
N_NULL_WINS = 1000
T_KNOB_GRID = [0.0, 0.1, 0.2, 0.3]

STAGE = "/workspace/zc1_double_back_h22_2026-12-28"
CONV_DIR = os.path.join(STAGE, "converted")
INP_DIR = os.path.join(STAGE, "dropbox_inputs")
ZC1_RUN = "/workspace/zero_computer_2026-12-26/run"

LIST_ORDER = ["L12", "L14", "L16", "L18", "L20", "H21", "H22"]
LADDER_LISTS = ["L12", "L14", "L16", "L18", "L20"]

EXPECTED_HASHES = {
    "prereg": (
        os.path.join(INP_DIR, "PREREG_DRAFT_PRIME_DOUBLE_BACK_H22_2026-12-27.md"),
        "b83ab4dc34aec981b7f947d804ad26188f03522a1f3874efe5706786dbd27406",
    ),
    "accepted_L12": (os.path.join(ZC1_RUN, "out_L12/L12_accepted.txt"), "25907481dc847d92f1ed568aaf6cd08c662aeb4b3e2cfc566d5fcf5cda863095"),
    "accepted_L14": (os.path.join(ZC1_RUN, "out_L14/L14_accepted.txt"), "d67eb918576a96599c2cfd1f37150b610f1323980f2e425674a346e21749661d"),
    "accepted_L16": (os.path.join(ZC1_RUN, "out_L16/L16_accepted.txt"), "235468804bf463e73aaa5e9a355863d673f48abfeb8318e73fbd19a7125772a5"),
    "accepted_L18": (os.path.join(ZC1_RUN, "out_L18/L18_accepted.txt"), "4b4a92b66ec382e6697bd81dfa330952e87deecfc54b16c25cdc17edc21e1271"),
    "accepted_L20": (os.path.join(ZC1_RUN, "out_L20/L20_accepted.txt"), "994ac9b8ef9e198a0cc8b1f095c478720a99a297cdebcb1ced896e2e5b579165"),
    "accepted_H21": (os.path.join(ZC1_RUN, "out_H21/H21_accepted.txt"), "727f50752a887c75dc6424920d1032474245e3c6c1e21be6932237299a47cf4b"),
    "accepted_H22": (os.path.join(ZC1_RUN, "out_H22/H22_accepted.txt"), "dd3419a90144520daf40709b11d5fad78eea75ac0da87ae5cc7c55749af91b39"),
    "converted_L12": (os.path.join(CONV_DIR, "L12.txt"), "88d982a8785772b03b4f9f785be04559be41732287a6415c8c188bbaaa2edd66"),
    "converted_L14": (os.path.join(CONV_DIR, "L14.txt"), "ac69b27c6ff2ae796de4040be1e4632c2aa6ae17ceb5f64ada1a789e1acc69ae"),
    "converted_L16": (os.path.join(CONV_DIR, "L16.txt"), "c0c9f7d72d53d5947a1284c8ae9959becb84028cebe827a80042f19f8590a987"),
    "converted_L18": (os.path.join(CONV_DIR, "L18.txt"), "b9c5f88ea42daa2e94fd2f6f17f9ee1ae181cf6e28b33a1cda90b283756817f6"),
    "converted_L20": (os.path.join(CONV_DIR, "L20.txt"), "c34ef6cc5b35397c858190bce3dd32fc44615b96ff92eb57c12d16ce7cfaeba1"),
    "converted_H21": (os.path.join(CONV_DIR, "H21.txt"), "836c6f218a6e2418adce77993b0a41a9cb1bae731c0959f22e58fc1bb4c1af8f"),
    "converted_H22": (os.path.join(CONV_DIR, "H22.txt"), "1f3cc5f0e833131873dbed108ff4164e8a87316abaca747582101b6ba777763a"),
    "r1_pag_p2_finalize": (
        "/workspace/zeros_walk_spectral_report_2026-12-23/custody_stage/pag/pag_p2_finalize.py",
        "c222493bd0b7704efc2fdddf99f8634641ba2adc93e7cbfcf1987982c909b472",
    ),
    "r1_run12_armA": (
        "/workspace/zeros_walk_spectral_report_2026-12-23/custody_stage/zeros_cast/run12_armA.py",
        "9246077a2d798d42c23c7fb4c090e83706b32b5279c0bb7d7b47ca23967fb73b",
    ),
    "r1_run11_sprt_ckpt": (
        "/workspace/zeros_walk_spectral_report_2026-12-23/custody_stage/zeros_cast/run11_sprt_ckpt.py",
        "e42c1da8a9c8c2c9b632bdf9fddaee56e7fe5c6b0881945183807a5c9cfa901d",
    ),
    "r1_goe_lib": (
        "/workspace/zeros_walk_spectral_report_2026-12-23/custody_stage/controls/goe_lib.py",
        "0e4bdf62958f389257e386fc2257ddf61c25ed42ec6551f3167e39a66cd70e25",
    ),
    "r2_run_part1_dec_detector": (
        "/workspace/prime_detector_delta_distortion_2026-12-23/run_part1_dec_detector.py",
        "0ac896b43121844a1e50ed970fe39f086a1c7b59b545e9aa81491a8710fc7c36",
    ),
    "r2_prime_detector": (
        "/workspace/nooner_tail/code/detector_8020_blind_2026-12-23/prime_detector.py",
        "a233081cfee59d54e5b25c6a889b49cc2a06197d645429b9b3f92323eeca9bf5",
    ),
    "zeros_2M": (
        os.path.join(INP_DIR, "zeros_2M.npy"),
        "7c55a72ad9d2c873ddac03259f3849f8ff0c8a79e86b69a23859ea53b988cfdc",
    ),
}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ==========================================================================
# READER 1: Byte-identical Walsh-Hadamard + SPRT from run11_sprt_ckpt.py & run12_armA.py
# ==========================================================================
_pop8 = np.array([bin(i).count("1") for i in range(256)], dtype=np.int8)
_b8 = np.arange(256)[:, None]
_m8 = np.arange(256)[None, :]
SIGN8 = (1 - 2 * (_pop8[_b8 & _m8] % 2)).astype(np.int8)
ADDR8 = {"8b:(1,2,3)": 7, "8b:(1,4,7)": 73}

_v16 = np.arange(65536, dtype=np.uint32)
_p16 = _v16 ^ (_v16 >> 8)
_p16 ^= _p16 >> 4
_p16 ^= _p16 >> 2
_p16 ^= _p16 >> 1
PT16 = (_p16 & 1).astype(np.int8)


def mask16_of(S):
    m = 0
    for i in S:
        m |= 1 << (15 - i)
    return m


ADDR16_POS = {
    "16b:(1,2,3)": (0, 1, 2),
    "16b:(4,5,6)": (3, 4, 5),
    "16b:(7,8,9)": (6, 7, 8),
    "16b:(10,11,12)": (9, 10, 11),
    "16b:(13,14,15)": (12, 13, 14),
    "16b:(1,4,7)": (0, 3, 6),
}
ADDR16 = {k: mask16_of(v) for k, v in ADDR16_POS.items()}
NAMED_NON_CONTROL = ["16b:(1,2,3)", "16b:(4,5,6)", "16b:(7,8,9)", "16b:(13,14,15)", "8b:(1,2,3)"]
CONTROLS = ["16b:(1,4,7)", "8b:(1,4,7)"]
ALL_R1_ADDRS = [
    "16b:(1,2,3)", "16b:(4,5,6)", "16b:(7,8,9)", "16b:(10,11,12)", "16b:(13,14,15)", "16b:(1,4,7)",
    "8b:(1,2,3)", "8b:(1,4,7)",
]


def figures_bytes8(series):
    bits = (series >= 1.0).astype(np.uint8)
    nf = len(bits) // 8
    fb = bits[: nf * 8].reshape(nf, 8)
    return (fb * (1 << np.arange(8, dtype=np.uint8))).sum(axis=1).astype(np.uint8)


def figures16(series):
    bits = (series >= 1.0).astype(np.int8)
    nf = len(bits) // 16
    return bits[: nf * 16].reshape(nf, 16)


def vals16_of(fig):
    w = np.array([1 << (15 - i) for i in range(16)], dtype=np.uint32)
    return fig.dot(w).astype(np.uint32)


def fwht_coeffs16(counts):
    h = counts.astype(float).copy()
    n = 65536
    step = 1
    while step < n:
        h = h.reshape(-1, 2 * step)
        a = h[:, :step].copy()
        b = h[:, step:].copy()
        h[:, :step] = a + b
        h[:, step:] = a - b
        h = h.reshape(n)
        step *= 2
    return h / counts.sum()


def iaaft(x, rng, max_iter=150):
    n = len(x)
    xs = np.sort(x)
    amp = np.abs(np.fft.rfft(x))
    y = rng.permutation(x)
    prev_rank = np.argsort(np.argsort(y))
    for it in range(1, max_iter + 1):
        spec = np.fft.rfft(y)
        y = np.fft.irfft(amp * np.exp(1j * np.angle(spec)), n=n)
        ranks = np.argsort(np.argsort(y))
        y = xs[ranks]
        if it % 10 == 0:
            frac = np.mean(ranks != prev_rank)
            prev_rank = ranks
            if frac < 1e-4:
                break
    return y


_DISC_GLOBAL = None


def _iaaft16_worker(i):
    ri = np.random.default_rng(np.random.SeedSequence(2026122003).spawn(100)[i])
    sg = iaaft(_DISC_GLOBAL, ri)
    cnt_s = np.bincount(vals16_of(figures16(sg)), minlength=65536)
    return fwht_coeffs16(cnt_s)


def calibrate_reader1(zeros_2m_path):
    """Exact reproduction of run11_sprt_ckpt.py (8-bit, seed 2026121913)
    and run12_armA.py (16-bit, spawned seeds from 2026122003)."""
    global _DISC_GLOBAL
    gam = np.load(zeros_2m_path).astype(np.float64)
    sp = np.diff(gam)
    mid = 0.5 * (gam[:-1] + gam[1:])
    unf = sp / (2.0 * math.pi / np.log(mid / (2.0 * math.pi)))
    disc = unf[:200000]
    _DISC_GLOBAL = disc

    # 8-bit exact sequential rng (seed 2026121913)
    db8 = figures_bytes8(disc)
    w1_8 = {name: float(SIGN8[db8, m].mean()) for name, m in ADDR8.items()}
    rng8 = np.random.default_rng(2026121913)
    null8 = {name: [] for name in ADDR8}
    for _ in range(100):
        sg = iaaft(disc, rng8)
        gb = figures_bytes8(sg)
        for name, m in ADDR8.items():
            null8[name].append(float(SIGN8[gb, m].mean()))
    w0_8 = {name: float(np.mean(vals)) for name, vals in null8.items()}

    # 16-bit exact per-surrogate spawned seeds from 2026122003
    cnt_disc = np.bincount(vals16_of(figures16(disc)), minlength=65536)
    w1_full = fwht_coeffs16(cnt_disc)
    with Pool(8) as pool:
        sur16 = pool.map(_iaaft16_worker, range(100))
    w0_full = np.mean(sur16, axis=0)
    w1_16 = {name: float(w1_full[m]) for name, m in ADDR16.items()}
    w0_16 = {name: float(w0_full[m]) for name, m in ADDR16.items()}

    cal = {}
    for name in ADDR16:
        p0 = min(max((1.0 + w0_16[name]) / 2.0, 1e-12), 1.0 - 1e-12)
        p1 = min(max((1.0 + w1_16[name]) / 2.0, 1e-12), 1.0 - 1e-12)
        cal[name] = dict(w0=w0_16[name], w1=w1_16[name], la=math.log(p1 / p0), lb=math.log((1.0 - p1) / (1.0 - p0)))
    for name in ADDR8:
        p0 = min(max((1.0 + w0_8[name]) / 2.0, 1e-12), 1.0 - 1e-12)
        p1 = min(max((1.0 + w1_8[name]) / 2.0, 1e-12), 1.0 - 1e-12)
        cal[name] = dict(w0=w0_8[name], w1=w1_8[name], la=math.log(p1 / p0), lb=math.log((1.0 - p1) / (1.0 - p0)))
    return cal


def sprt_eval(x, la, lb):
    inc = np.where(x > 0, la, lb)
    L = np.cumsum(inc)
    crossA = int(np.argmax(L >= A_SPRT)) if np.any(L >= A_SPRT) else -1
    crossB = int(np.argmax(L <= B_SPRT)) if np.any(L <= B_SPRT) else -1
    if crossA >= 0 and (crossB < 0 or crossA < crossB):
        call = "DECIDE-H1"
    elif crossB >= 0 and (crossA < 0 or crossB < crossA):
        call = "DECIDE-H0"
    else:
        call = "UNDECIDED"
    return dict(
        final_lambda=float(L[-1]),
        max_lambda=float(L.max()),
        min_lambda=float(L.min()),
        crossA=crossA,
        crossB=crossB,
        call=call,
        n_figures=int(len(x)),
    )


def score_reader1(spacings, cal):
    out = {}
    vals16 = vals16_of(figures16(spacings))
    for name, m in ADDR16.items():
        x = 1.0 - 2.0 * PT16[(vals16 & m).astype(np.int64)]
        out[name] = sprt_eval(x, cal[name]["la"], cal[name]["lb"])
    fb8 = figures_bytes8(spacings)
    for name, m in ADDR8.items():
        x = SIGN8[fb8, m]
        out[name] = sprt_eval(x, cal[name]["la"], cal[name]["lb"])
    return out


# ==========================================================================
# READER 2: Byte-identical Landau-Gonek prime_detector (run_part1_dec_detector.py)
# ==========================================================================
XMAX = 3000


def lam_table(N):
    isp = np.ones(N + 1, bool)
    isp[:2] = False
    for i in range(2, int(N ** 0.5) + 1):
        if isp[i]:
            isp[i * i :: i] = False
    lam = np.zeros(N + 1)
    kind = np.zeros(N + 1, int)
    for p in np.nonzero(isp)[0]:
        q = p
        k = 1
        while q <= N:
            lam[q] = np.log(p)
            kind[q] = 1 if k == 1 else 2
            q *= p
            k += 1
    return lam, kind


LAM, KIND = lam_table(XMAX)
XS = np.arange(2, XMAX + 1)
LOGX = np.log(XS)
SQRTX = np.sqrt(XS)


def precompute_base_phases(t0_mp):
    two_pi = 2 * mpmath.pi
    b = np.empty(len(XS), dtype=np.float64)
    for idx, x in enumerate(XS):
        b[idx] = float(mpmath.fmod(t0_mp * mpmath.log(int(x)), two_pi))
    return b


def compute_D(off, b_phases, chunk=250):
    T1 = off[0]
    T2 = off[-1]
    scale = (T2 - T1) / TP
    D = np.zeros(XMAX + 1, dtype=np.float64)
    for i in range(0, len(XS), chunk):
        j = min(i + chunk, len(XS))
        ph = b_phases[i:j, None] + np.outer(LOGX[i:j], off)
        D[i + 2 : j + 2] = -np.cos(ph).sum(axis=1) / scale * SQRTX[i:j]
    return D


def score_D(D):
    call = D > 0.35
    c = call[2:]
    k = KIND[2:]
    right = c == (k > 0)
    wrong = np.nonzero(~right)[0]
    Xstar = int(XS[wrong[0]] - 1) if wrong.size else XMAX
    lam_v = LAM[2:]
    d_v = D[2:]
    b_eff = float(np.dot(d_v, lam_v) / np.dot(lam_v, lam_v))
    # Component ablation sub-scores (primes-only, powers-only, low-x <=100, high-x >100)
    m_p = k == 1
    m_pw = k == 2
    m_lo = XS <= 100
    m_hi = XS > 100
    b_primes = float(np.dot(d_v[m_p], lam_v[m_p]) / np.dot(lam_v[m_p], lam_v[m_p]))
    b_powers = float(np.dot(d_v[m_pw], lam_v[m_pw]) / np.dot(lam_v[m_pw], lam_v[m_pw]))
    b_lo = float(np.dot(d_v[m_lo], lam_v[m_lo]) / np.dot(lam_v[m_lo], lam_v[m_lo]))
    b_hi = float(np.dot(d_v[m_hi], lam_v[m_hi]) / np.dot(lam_v[m_hi], lam_v[m_hi]))
    off_mask = k == 0
    sigma_off = float(np.sqrt(np.mean(d_v[off_mask] ** 2)))
    return dict(
        prime_hits=int((c & m_p).sum()),
        primes=int(m_p.sum()),
        power_hits=int((c & m_pw).sum()),
        powers=int(m_pw.sum()),
        false_alarms=int((c & off_mask).sum()),
        others=int(off_mask.sum()),
        X_star=Xstar,
        b_eff=b_eff,
        b_primes=b_primes,
        b_powers=b_powers,
        b_lo=b_lo,
        b_hi=b_hi,
        sigma_off=sigma_off,
        reads_primes=bool(Xstar >= 100),
        call_beff_T0="PRIME_SIGNAL" if b_eff >= 0.5 else "NOISE",
    )


def r2_t_sweep(b_eff_arr, is_null=False):
    """T knob sweep on b_eff around 0.5 (midpoint of null 0.0 and prime signal 1.0):
    Commit iff |b_eff - 0.5| >= T. Call PRIME_SIGNAL if b_eff >= 0.5 + T, NOISE if b_eff <= 0.5 - T."""
    arr = np.asarray(b_eff_arr, dtype=float)
    out = {}
    for T in T_KNOB_GRID:
        sig = arr >= (0.5 + T)
        noi = arr <= (0.5 - T)
        com = sig | noi
        commit_rate = float(com.mean())
        sig_share = float(sig[com].mean()) if com.any() else float("nan")
        rec = dict(T=T, commit_rate=commit_rate, signal_share_among_committed=sig_share,
                   n_committed=int(com.sum()), n_total=int(arr.size))
        if is_null:
            fpr_all = float(sig.mean())
            acc_committed = float(noi[com].mean()) if com.any() else float("nan")
            rec["false_positive_rate_all"] = fpr_all
            rec["false_positive_rate_committed"] = sig_share
            rec["accuracy_among_committed"] = acc_committed
            rec["accuracy_all_strict"] = float(noi.mean())
        out[f"{T:.1f}"] = rec
    return out


# ==========================================================================
# NULL GENERATORS (Dumitriu-Edelman beta=2 GUE, beta=1 GOE, Poisson)
# ==========================================================================
def gen_de_chunk(rng, beta, N=4000, keep=0.8):
    d = rng.standard_normal(N) * np.sqrt(2.0)
    e = np.sqrt(rng.chisquare(beta * np.arange(N - 1, 0, -1)))
    x = eigvalsh_tridiagonal(d, e, lapack_driver="sterf")
    R = 2.0 * np.sqrt(2.0 * N)
    u = np.clip(x / R, -1.0, 1.0)
    F = N * (0.5 + (u * np.sqrt(1.0 - u * u) + np.arcsin(u)) / np.pi)
    lo, hi = int(N * (0.5 - keep / 2.0)), int(N * (0.5 + keep / 2.0))
    return np.diff(F[lo:hi])


def _gen_null_batch(args):
    kind, seed, n_wins = args
    rng = np.random.default_rng(seed)
    wins = []
    if kind == "Poisson":
        for _ in range(n_wins):
            wins.append(rng.exponential(1.0, size=W))
    else:
        beta = 2.0 if kind == "GUE" else 1.0
        buf = []
        buf_len = 0
        while len(wins) < n_wins:
            while buf_len < W:
                ch = gen_de_chunk(rng, beta, N=4000, keep=0.8)
                buf.append(ch)
                buf_len += ch.size
            cat = np.concatenate(buf)
            while cat.size >= W and len(wins) < n_wins:
                wins.append(cat[:W].copy())
                cat = cat[W:]
            buf = [cat] if cat.size > 0 else []
            buf_len = cat.size
    return wins


_B_H22_REF = None
_MEAN_GAP_H22 = None


def _score_r2_null_worker(sp):
    off = np.concatenate([[0.0], np.cumsum(sp) * _MEAN_GAP_H22])
    D = compute_D(off, _B_H22_REF)
    s = score_D(D)
    return (s["b_eff"], s["X_star"], s["reads_primes"], s["sigma_off"], s["b_primes"], s["b_powers"], s["b_lo"], s["b_hi"])


# ==========================================================================
# UNFOLDING (exact ZC-1 Riemann-Siegel theta, mpmath 50 digits)
# ==========================================================================
def _unfold_list_worker(label):
    path = os.path.join(CONV_DIR, f"{label}.txt")
    ords = []
    with open(path) as f:
        for line in f:
            s = line.strip()
            if s and not s.startswith("#"):
                ords.append(mpmath.mpf(s.split()[0]))
    assert len(ords) == 50001, f"{label}: got {len(ords)}"
    th = [mpmath.siegeltheta(t) for t in ords]
    sp = np.array([float((th[i + 1] - th[i]) / mpmath.pi) for i in range(len(ords) - 1)], dtype=np.float64)
    t0_str = str(ords[0])
    off = np.array([float(t - ords[0]) for t in ords], dtype=np.float64)
    return label, t0_str, sp, off


# ==========================================================================
# ANSWER KEY: ZC-1 two-model fit against N_eff on L12..L20 + verdict lines
# ==========================================================================
def n_eff(t_val):
    return math.log(float(t_val) / (2.0 * math.pi)) / math.sqrt(12.0 * 1.57314)


def fit_two_models(N_arr, y_arr, y_gue):
    N = np.asarray(N_arr, dtype=float)
    y = np.asarray(y_arr, dtype=float)
    # Model A: WLS line (equal weight 10 windows each on L12..L20) clamped at y_gue
    A_mat = np.column_stack([np.ones_like(N), N])
    coef, *_ = np.linalg.lstsq(A_mat, y, rcond=None)
    a_lin, b_lin = float(coef[0]), float(coef[1])
    resid_A = y - (a_lin + b_lin * N)
    rms_A = float(np.sqrt(np.mean(resid_A ** 2)))

    # Model B: exponential fade y_gue + (y0 - y_gue) * exp(-N / lam)
    # Direction-aware: if zeros sit above y_gue, y0 >= y_gue; if below, allow signed amplitude.
    def resid_fn(th):
        amp, lam = th
        return (y_gue + amp * np.exp(-N / lam)) - y

    amp0 = float(y[0] - y_gue) * math.exp(N[0] / 5.0)
    try:
        sol = least_squares(
            resid_fn,
            x0=[amp0, 5.0],
            bounds=([-1e6, 1e-3], [1e6, 1e8]),
            max_nfev=20000,
        )
        amp_B, lam_B = float(sol.x[0]), float(sol.x[1])
        r_B = y - (y_gue + amp_B * np.exp(-N / lam_B))
        rms_B = float(np.sqrt(np.mean(r_B ** 2)))
    except Exception:
        amp_B, lam_B, rms_B = float("nan"), float("nan"), float("nan")

    def predict(Nt, sd_win_unit, n_w):
        # Model A clamped at y_gue (from above, since signal > y_gue)
        pred_A = max(a_lin + b_lin * Nt, y_gue)
        sig_A = math.sqrt(rms_A ** 2 + (sd_win_unit / math.sqrt(n_w)) ** 2)
        out = dict(
            A=dict(
                hat=pred_A,
                band95=[pred_A - Z95 * sig_A, pred_A + Z95 * sig_A],
                band99=[pred_A - Z99 * sig_A, pred_A + Z99 * sig_A],
                sig=sig_A,
            )
        )
        if math.isfinite(amp_B):
            pred_B = y_gue + amp_B * math.exp(-Nt / lam_B)
            sig_B = math.sqrt(rms_B ** 2 + (sd_win_unit / math.sqrt(n_w)) ** 2)
            out["B"] = dict(
                hat=pred_B,
                band95=[pred_B - Z95 * sig_B, pred_B + Z95 * sig_B],
                band99=[pred_B - Z99 * sig_B, pred_B + Z99 * sig_B],
                sig=sig_B,
            )
        else:
            out["B"] = None
        return out

    return dict(
        params=dict(
            A=dict(a=a_lin, b=b_lin, rms=rms_A),
            B=dict(y_gue=y_gue, amp=amp_B, lam=lam_B, rms=rms_B),
        ),
        predict=predict,
    )


def eval_line(h22_val, h21_val, pred_h22):
    """Frozen verdict lines from PREREG_DRAFT_PRIME_DOUBLE_BACK_H22_2026-12-27.md."""
    A = pred_h22["A"]
    B = pred_h22["B"]
    above_99_A = h22_val > A["band99"][1]
    above_99_B = (B is not None) and (h22_val > B["band99"][1])
    in_95_A = A["band95"][0] <= h22_val <= A["band95"][1]
    in_95_B = (B is not None) and (B["band95"][0] <= h22_val <= B["band95"][1])
    gt_h21 = h22_val > h21_val
    if above_99_A and above_99_B and gt_h21:
        return "SIGNAL CONTINUES"
    if in_95_A or in_95_B or (not gt_h21):
        return "SIGNAL FADES"
    return "UNRESOLVED"


def bca_score(pos_calls, neg_calls):
    tpr = float(np.mean(pos_calls))
    tnr = float(1.0 - np.mean(neg_calls))
    return 0.5 * (tpr + tnr)


def main():
    global _B_H22_REF, _MEAN_GAP_H22
    t_start = time.time()
    ts_ct = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S %Z")
    print(f"=== PRIME H22 DOUBLE-BACK ONE-SHOT FIRE [{ts_ct}] ===", flush=True)

    # ------------------------------------------------------------------
    # 1. PRE-FIRE HASH GATE (fail-closed)
    # ------------------------------------------------------------------
    hash_gate = {}
    all_ok = True
    for key, (path, exp) in EXPECTED_HASHES.items():
        if not os.path.exists(path):
            print(f"FAIL-CLOSED MISSING: {key} -> {path}", flush=True)
            sys.exit(2)
        act = sha256_file(path)
        ok = act == exp
        hash_gate[key] = dict(path=path, expected=exp, actual=act, match=ok)
        if not ok:
            print(f"FAIL-CLOSED MISMATCH: {key} exp={exp} act={act}", flush=True)
            all_ok = False
    self_hash = sha256_file(os.path.abspath(__file__))
    hash_gate["driver_script"] = dict(path=os.path.abspath(__file__), actual=self_hash, match=True)
    if not all_ok:
        sys.exit(2)
    print(f"[PRE-FIRE GATE] PASS ({len(EXPECTED_HASHES)}/{len(EXPECTED_HASHES)} custody hashes verified; driver={self_hash[:12]}...)", flush=True)

    # ------------------------------------------------------------------
    # 2. CALIBRATE READER 1 (exact run11_sprt_ckpt.py & run12_armA.py)
    # ------------------------------------------------------------------
    t0 = time.time()
    cal_r1 = calibrate_reader1(EXPECTED_HASHES["zeros_2M"][0])
    print(f"[READER 1 CAL] done in {time.time()-t0:.1f}s", flush=True)
    for k in ALL_R1_ADDRS:
        c = cal_r1[k]
        print(f"  {k:15s} w0={c['w0']:+.6f} w1={c['w1']:+.6f} la={c['la']:+.6f} lb={c['lb']:+.6f}", flush=True)

    # Reference H22 t0 (read ONLY line 1 of H22.txt for base phases of synthetic null surrogates)
    with open(os.path.join(CONV_DIR, "H22.txt")) as f:
        t0_h22_str = f.readline().strip().split()[0]
    t0_h22_mp = mpmath.mpf(t0_h22_str)
    _B_H22_REF = precompute_base_phases(t0_h22_mp)
    _MEAN_GAP_H22 = float(2 * mpmath.pi / mpmath.log(t0_h22_mp / (2 * mpmath.pi)))

    # ------------------------------------------------------------------
    # 3. NULLS & PLANTED POSITIVE (BEFORE THE ZERO READ)
    # ------------------------------------------------------------------
    t0 = time.time()
    print("[NULLS] Generating 1,000 GUE + 1,000 GOE + 1,000 Poisson windows of 5,000 spacings...", flush=True)
    null_specs = [
        ("GUE", 2026122801),
        ("GOE", 2026122802),
        ("Poisson", 2026122803),
    ]
    null_wins = {}
    for kind, base_seed in null_specs:
        # Split 1000 windows across 8 workers (125 each) with deterministic seeds
        jobs = [(kind, base_seed + w, N_NULL_WINS // 8) for w in range(8)]
        with Pool(8) as pool:
            chunks = pool.map(_gen_null_batch, jobs)
        wins = [win for ch in chunks for win in ch]
        assert len(wins) == N_NULL_WINS
        null_wins[kind] = wins
    print(f"[NULLS] Generated 3,000 windows in {time.time()-t0:.1f}s", flush=True)

    # Score all 3,000 null windows through Reader 1
    t0 = time.time()
    null_r1 = {}
    null_r1_list50k = {}
    for kind in ("GUE", "GOE", "Poisson"):
        per_addr_win = {a: [] for a in ALL_R1_ADDRS}
        per_addr_calls = {a: {"DECIDE-H1": 0, "DECIDE-H0": 0, "UNDECIDED": 0} for a in ALL_R1_ADDRS}
        for win in null_wins[kind]:
            sc = score_reader1(win, cal_r1)
            for a in ALL_R1_ADDRS:
                per_addr_win[a].append(sc[a]["final_lambda"])
                per_addr_calls[a][sc[a]["call"]] += 1
        # Also 100 non-overlapping 50k-spacing lists (10 windows each) for whole-list null mean
        per_addr_50k = {a: [] for a in ALL_R1_ADDRS}
        per_addr_50k_calls = {a: {"DECIDE-H1": 0, "DECIDE-H0": 0, "UNDECIDED": 0} for a in ALL_R1_ADDRS}
        for j in range(0, N_NULL_WINS, 10):
            s50 = np.concatenate(null_wins[kind][j : j + 10])
            sc50 = score_reader1(s50, cal_r1)
            for a in ALL_R1_ADDRS:
                per_addr_50k[a].append(sc50[a]["final_lambda"])
                per_addr_50k_calls[a][sc50[a]["call"]] += 1
        null_r1[kind] = {}
        null_r1_list50k[kind] = {}
        for a in ALL_R1_ADDRS:
            arr = np.array(per_addr_win[a])
            arr50 = np.array(per_addr_50k[a])
            null_r1[kind][a] = dict(
                mean=float(arr.mean()),
                sd=float(arr.std(ddof=1)),
                max=float(arr.max()),
                calls=per_addr_calls[a],
                fpr_h1=float(per_addr_calls[a]["DECIDE-H1"] / N_NULL_WINS),
            )
            null_r1_list50k[kind][a] = dict(
                mean=float(arr50.mean()),
                sd=float(arr50.std(ddof=1)),
                max=float(arr50.max()),
                calls=per_addr_50k_calls[a],
                fpr_h1=float(per_addr_50k_calls[a]["DECIDE-H1"] / 100.0),
            )
    print(f"[NULLS R1] Scored 3,000 windows + 300 50k lists in {time.time()-t0:.1f}s", flush=True)

    # Score all 3,000 null windows through Reader 2 (prime_detector compute_D at H22 t0)
    t0 = time.time()
    null_r2 = {}
    null_r2_raw = {}
    for kind in ("GUE", "GOE", "Poisson"):
        with Pool(8) as pool:
            res = pool.map(_score_r2_null_worker, null_wins[kind])
        beffs = np.array([r[0] for r in res])
        xstars = np.array([r[1] for r in res])
        rprimes = np.array([r[2] for r in res], dtype=bool)
        sigoffs = np.array([r[3] for r in res])
        null_r2_raw[kind] = dict(b_eff=beffs, X_star=xstars, reads_primes=rprimes)
        null_r2[kind] = dict(
            b_eff_mean=float(beffs.mean()),
            b_eff_sd=float(beffs.std(ddof=1)),
            b_eff_max=float(beffs.max()),
            X_star_mean=float(xstars.mean()),
            X_star_max=int(xstars.max()),
            reads_primes_rate=float(rprimes.mean()),
            sigma_off_mean=float(sigoffs.mean()),
            t_sweep=r2_t_sweep(beffs, is_null=True),
        )
    print(f"[NULLS R2] Scored 3,000 windows in {time.time()-t0:.1f}s", flush=True)

    # Planted positive: GOE window (w0 of GOE null) AND 50k GOE list
    goe_win0 = null_wins["GOE"][0]
    goe_50k = np.concatenate(null_wins["GOE"][:10])
    pp_r1_win = score_reader1(goe_win0, cal_r1)
    pp_r1_50k = score_reader1(goe_50k, cal_r1)
    # Check if Reader 1 catches GOE (in 5k window OR 50k list: at least 2 named non-control DECIDE-H1 or separates above GUE max)
    r1_goe_5k_h1 = [a for a in NAMED_NON_CONTROL if pp_r1_win[a]["call"] == "DECIDE-H1"]
    r1_goe_50k_h1 = [a for a in NAMED_NON_CONTROL if pp_r1_50k[a]["call"] == "DECIDE-H1"]
    # Also check how many of the 1,000 GOE 5k windows and 100 GOE 50k lists Reader 1 catches
    r1_goe_caught_5k = len(r1_goe_5k_h1) >= 1 or any(
        pp_r1_win[a]["final_lambda"] > null_r1["GUE"][a]["max"] for a in NAMED_NON_CONTROL
    )
    r1_goe_caught_50k = len(r1_goe_50k_h1) >= 2

    off_goe_win = np.concatenate([[0.0], np.cumsum(goe_win0) * _MEAN_GAP_H22])
    off_goe_50k = np.concatenate([[0.0], np.cumsum(goe_50k) * _MEAN_GAP_H22])
    pp_r2_goe_win = score_D(compute_D(off_goe_win, _B_H22_REF))
    pp_r2_goe_50k = score_D(compute_D(off_goe_50k, _B_H22_REF))
    r2_goe_caught = bool(pp_r2_goe_win["reads_primes"] or pp_r2_goe_win["b_eff"] >= 0.5 or pp_r2_goe_50k["reads_primes"] or pp_r2_goe_50k["b_eff"] >= 0.5)

    # Domain-matched planted positive for Reader 2 (zeros_2M.npy slice 100k..150k, outside ZC-1 lists)
    gam2m = np.load(EXPECTED_HASHES["zeros_2M"][0]).astype(np.float64)
    z_pos_5k = gam2m[100000:105001]
    z_pos_50k = gam2m[100000:150001]
    pp_r2_dom_5k = score_D(compute_D(z_pos_5k - z_pos_5k[0], precompute_base_phases(mpmath.mpf(str(z_pos_5k[0])))))
    pp_r2_dom_50k = score_D(compute_D(z_pos_50k - z_pos_50k[0], precompute_base_phases(mpmath.mpf(str(z_pos_50k[0])))))

    planted_positive = dict(
        goe_5k_r1=pp_r1_win,
        goe_50k_r1=pp_r1_50k,
        r1_goe_5k_h1_addrs=r1_goe_5k_h1,
        r1_goe_50k_h1_addrs=r1_goe_50k_h1,
        r1_goe_caught_5k=r1_goe_caught_5k,
        r1_goe_caught_50k=r1_goe_caught_50k,
        goe_5k_r2=pp_r2_goe_win,
        goe_50k_r2=pp_r2_goe_50k,
        r2_goe_caught=r2_goe_caught,
        r2_domain_matched_zeros2m_5k=pp_r2_dom_5k,
        r2_domain_matched_zeros2m_50k=pp_r2_dom_50k,
    )
    print(f"[PLANTED POSITIVE] R1 GOE caught (5k={r1_goe_caught_5k}, 50k={r1_goe_caught_50k}, 50k_H1={r1_goe_50k_h1}) | R2 GOE caught={r2_goe_caught} (b_eff 5k={pp_r2_goe_win['b_eff']:+.4f}, 50k={pp_r2_goe_50k['b_eff']:+.4f}) | R2 domain-matched zeros2M 50k: X*={pp_r2_dom_50k['X_star']} b_eff={pp_r2_dom_50k['b_eff']:.4f}", flush=True)

    # ------------------------------------------------------------------
    # 4. UNFOLD ALL 7 ZC-1 PROVEN ZERO LISTS (EXACT RIEMANN-SIEGEL THETA)
    # ------------------------------------------------------------------
    t0 = time.time()
    print("[UNFOLD] Exact 50-digit Riemann-Siegel theta on all 7 lists...", flush=True)
    with Pool(7) as pool:
        unfolded = pool.map(_unfold_list_worker, LIST_ORDER)
    list_data = {}
    for label, t0_str, sp, off in unfolded:
        list_data[label] = dict(t0_str=t0_str, sp=sp, off=off, n_eff=n_eff(t0_str))
    print(f"[UNFOLD] Done in {time.time()-t0:.1f}s", flush=True)

    # ------------------------------------------------------------------
    # 5. SCRAMBLED CONTROL (H22 spacings shuffled within each window)
    # ------------------------------------------------------------------
    rng_sc = np.random.default_rng(2026122804)
    h22_sp = list_data["H22"]["sp"]
    sc_wins = []
    for k in range(N_WINDOWS):
        sc_wins.append(rng_sc.permutation(h22_sp[k * W : (k + 1) * W]))
    sc_full_sp = np.concatenate(sc_wins)
    sc_r1_full = score_reader1(sc_full_sp, cal_r1)
    sc_r1_wins = [score_reader1(w, cal_r1) for w in sc_wins]
    sc_r2_wins = []
    for k in range(N_WINDOWS):
        off_w = np.concatenate([[0.0], np.cumsum(sc_wins[k]) * _MEAN_GAP_H22])
        sc_r2_wins.append(score_D(compute_D(off_w, _B_H22_REF)))
    off_sc_full = np.concatenate([[0.0], np.cumsum(sc_full_sp) * _MEAN_GAP_H22])
    sc_r2_full = score_D(compute_D(off_sc_full, _B_H22_REF))
    scrambled_control = dict(
        r1_whole_list=sc_r1_full,
        r1_per_window=sc_r1_wins,
        r2_whole_list=sc_r2_full,
        r2_per_window=sc_r2_wins,
        r2_b_eff_mean=float(np.mean([w["b_eff"] for w in sc_r2_wins])),
        r2_reads_primes_rate=float(np.mean([w["reads_primes"] for w in sc_r2_wins])),
        r2_t_sweep=r2_t_sweep([w["b_eff"] for w in sc_r2_wins], is_null=True),
    )
    print(f"[SCRAMBLED H22] R1 16b:(1,2,3)={sc_r1_full['16b:(1,2,3)']['final_lambda']:+.2f} | R2 mean b_eff={scrambled_control['r2_b_eff_mean']:+.4f} full b_eff={sc_r2_full['b_eff']:+.4f} X*={sc_r2_full['X_star']}", flush=True)

    # ------------------------------------------------------------------
    # 6. ONE-SHOT FIRE ON ALL 7 LISTS (READER 1 + READER 2)
    # ------------------------------------------------------------------
    t0 = time.time()
    r1_results = {}
    r2_results = {}
    csv_rows = []
    for label in LIST_ORDER:
        sp = list_data[label]["sp"]
        off = list_data[label]["off"]
        t0_mp = mpmath.mpf(list_data[label]["t0_str"])
        b_ph = precompute_base_phases(t0_mp)

        # Reader 1: whole list, per-window w0..w9, and w2..w9
        r1_whole = score_reader1(sp, cal_r1)
        r1_wins = [score_reader1(sp[k * W : (k + 1) * W], cal_r1) for k in range(N_WINDOWS)]
        r1_w2_9 = score_reader1(sp[2 * W :], cal_r1)
        r1_win_sd = {
            a: float(np.std([r1_wins[k][a]["final_lambda"] for k in range(N_WINDOWS)], ddof=1))
            for a in ALL_R1_ADDRS
        }
        r1_w2_9_sd = {
            a: float(np.std([r1_wins[k][a]["final_lambda"] for k in range(2, N_WINDOWS)], ddof=1))
            for a in ALL_R1_ADDRS
        }
        r1_results[label] = dict(
            n_eff=list_data[label]["n_eff"],
            t0=list_data[label]["t0_str"],
            whole_list=r1_whole,
            per_window=r1_wins,
            win_sd=r1_win_sd,
            w2_w9_raw=r1_w2_9,
            w2_w9_scaled50k={a: float(r1_w2_9[a]["final_lambda"] * (10.0 / 8.0)) for a in ALL_R1_ADDRS},
            w2_w9_win_sd=r1_w2_9_sd,
        )

        # Reader 2: whole list, per-window w0..w9, and w2..w9
        r2_whole = score_D(compute_D(off, b_ph))
        r2_wins = []
        for k in range(N_WINDOWS):
            # Window k covers zeros 5000*k .. 5000*(k+1) inclusive (5,001 zeros, 5,000 spacings)
            off_k = off[k * W : (k + 1) * W + 1]
            r2_wins.append(score_D(compute_D(off_k, b_ph)))
        r2_w2_9_whole = score_D(compute_D(off[2 * W :], b_ph))
        beffs = np.array([w["b_eff"] for w in r2_wins])
        rprimes = np.array([w["reads_primes"] for w in r2_wins], dtype=float)
        sig_t0 = (beffs >= 0.5).astype(float)
        r2_results[label] = dict(
            n_eff=list_data[label]["n_eff"],
            t0=list_data[label]["t0_str"],
            whole_list=r2_whole,
            per_window=r2_wins,
            w2_w9_whole=r2_w2_9_whole,
            b_eff_mean=float(beffs.mean()),
            b_eff_sd=float(beffs.std(ddof=1)),
            reads_primes_rate=float(rprimes.mean()),
            reads_primes_sd=float(rprimes.std(ddof=1)),
            beff_sig_rate_T0=float(sig_t0.mean()),
            beff_sig_sd_T0=float(sig_t0.std(ddof=1)),
            t_sweep=r2_t_sweep(beffs, is_null=False),
            w2_w9_b_eff_mean=float(beffs[2:].mean()),
            w2_w9_b_eff_sd=float(beffs[2:].std(ddof=1)),
            w2_w9_reads_primes_rate=float(rprimes[2:].mean()),
            w2_w9_beff_sig_rate_T0=float(sig_t0[2:].mean()),
            w2_w9_beff_sig_sd_T0=float(sig_t0[2:].std(ddof=1)),
        )

        for k in range(N_WINDOWS):
            row = dict(list=label, window=f"w{k}", n_eff=list_data[label]["n_eff"])
            for a in ALL_R1_ADDRS:
                row[f"r1_{a}_lam"] = r1_wins[k][a]["final_lambda"]
                row[f"r1_{a}_call"] = r1_wins[k][a]["call"]
            row["r2_b_eff"] = r2_wins[k]["b_eff"]
            row["r2_X_star"] = r2_wins[k]["X_star"]
            row["r2_reads_primes"] = r2_wins[k]["reads_primes"]
            row["r2_call_T0"] = r2_wins[k]["call_beff_T0"]
            row["r2_sigma_off"] = r2_wins[k]["sigma_off"]
            csv_rows.append(row)

    print(f"[ONE-SHOT FIRE] Scored all 7 lists in {time.time()-t0:.1f}s", flush=True)

    # ------------------------------------------------------------------
    # 7. ANSWER KEY FITS (L12..L20) & VERDICT LINES
    # ------------------------------------------------------------------
    N_ladder = [list_data[L]["n_eff"] for L in LADDER_LISTS]
    N_h22 = list_data["H22"]["n_eff"]

    # Reader 1 fits per address (whole-list Lambda, sd_win_unit = 10 * sd(Lambda_win) so /sqrt(10) = sqrt(10)*sd(Lambda_win))
    r1_verdicts = {}
    r1_verdicts_w2_w9 = {}
    for a in ALL_R1_ADDRS:
        y_lad = [r1_results[L]["whole_list"][a]["final_lambda"] for L in LADDER_LISTS]
        y_gue = null_r1_list50k["GUE"][a]["mean"]
        fit = fit_two_models(N_ladder, y_lad, y_gue)
        h22_val = r1_results["H22"]["whole_list"][a]["final_lambda"]
        h21_val = r1_results["H21"]["whole_list"][a]["final_lambda"]
        pred_h22 = fit["predict"](N_h22, 10.0 * r1_results["H22"]["win_sd"][a], 10)
        v_prim = eval_line(h22_val, h21_val, pred_h22)
        r1_verdicts[a] = dict(
            fit_params=fit["params"],
            y_gue_50k=y_gue,
            h21=h21_val,
            h22=h22_val,
            pred_h22=pred_h22,
            verdict=v_prim,
        )
        # Secondary w2..w9 (scaled to 50k so directly comparable to L12..L20 50k ladder)
        h22_w29 = r1_results["H22"]["w2_w9_scaled50k"][a]
        h21_w29 = r1_results["H21"]["w2_w9_scaled50k"][a]
        pred_h22_w29 = fit["predict"](N_h22, 10.0 * r1_results["H22"]["w2_w9_win_sd"][a], 8)
        v_sec = eval_line(h22_w29, h21_w29, pred_h22_w29)
        r1_verdicts_w2_w9[a] = dict(
            h21_scaled50k=h21_w29,
            h22_scaled50k=h22_w29,
            pred_h22=pred_h22_w29,
            verdict=v_sec,
        )

    def agg_r1_verdict(vdict, planted_ok):
        if not planted_ok:
            return "VOID (planted positive GOE failed)"
        ctrl_cont = any(vdict[c]["verdict"] == "SIGNAL CONTINUES" for c in CONTROLS)
        if ctrl_cont:
            return "VOID (control (1,4,7) continued)"
        n_cont = sum(1 for a in NAMED_NON_CONTROL if vdict[a]["verdict"] == "SIGNAL CONTINUES")
        n_fade = sum(1 for a in NAMED_NON_CONTROL if vdict[a]["verdict"] == "SIGNAL FADES")
        if n_cont >= 2:
            return "SIGNAL CONTINUES"
        if n_fade == len(NAMED_NON_CONTROL) or n_cont == 0:
            return "SIGNAL FADES"
        return "UNRESOLVED"

    r1_overall = agg_r1_verdict(r1_verdicts, planted_positive["r1_goe_caught_50k"])
    r1_overall_w2_w9 = agg_r1_verdict(r1_verdicts_w2_w9, planted_positive["r1_goe_caught_50k"])

    # Reader 2 fits: (a) mean b_eff per window, (b) share called signal at T=0 (b_eff >= 0.5), (c) native reads_primes share
    r2_fits = {}
    for stat_name, key_m, key_sd, key_gue, key_w29_m, key_w29_sd in [
        ("b_eff_mean", "b_eff_mean", "b_eff_sd", "b_eff_mean", "w2_w9_b_eff_mean", "w2_w9_b_eff_sd"),
        ("beff_sig_rate_T0", "beff_sig_rate_T0", "beff_sig_sd_T0", "beff_sig_rate_T0", "w2_w9_beff_sig_rate_T0", "w2_w9_beff_sig_sd_T0"),
        ("reads_primes_rate", "reads_primes_rate", "reads_primes_sd", "reads_primes_rate", "w2_w9_reads_primes_rate", "reads_primes_sd"),
    ]:
        y_lad = [r2_results[L][key_m] for L in LADDER_LISTS]
        if key_gue == "beff_sig_rate_T0":
            y_gue = null_r2["GUE"]["t_sweep"]["0.0"]["false_positive_rate_all"]
        else:
            y_gue = null_r2["GUE"][key_gue]
        fit = fit_two_models(N_ladder, y_lad, y_gue)
        h22_v = r2_results["H22"][key_m]
        h21_v = r2_results["H21"][key_m]
        pred_p = fit["predict"](N_h22, r2_results["H22"][key_sd], 10)
        h22_s = r2_results["H22"][key_w29_m]
        h21_s = r2_results["H21"][key_w29_m]
        pred_s = fit["predict"](N_h22, r2_results["H22"][key_w29_sd], 8)
        r2_fits[stat_name] = dict(
            fit_params=fit["params"],
            y_gue=y_gue,
            h21=h21_v,
            h22=h22_v,
            pred_h22=pred_p,
            verdict_unconditional=eval_line(h22_v, h21_v, pred_p),
            w2_w9_h21=h21_s,
            w2_w9_h22=h22_s,
            w2_w9_pred_h22=pred_s,
            w2_w9_verdict_unconditional=eval_line(h22_s, h21_s, pred_s),
        )

    r2_overall_strict = "VOID (preregistered GOE planted-positive gate not met: prime_detector detects explicit-formula prime peaks from ordinates, not beta=1 GOE spacing repulsion)" if not planted_positive["r2_goe_caught"] else r2_fits["b_eff_mean"]["verdict_unconditional"]

    # ------------------------------------------------------------------
    # 8. STANDING ABLATION (each piece alone beside full instrument, zeros vs GUE null)
    # ------------------------------------------------------------------
    # Positive class: 70 ZC-1 zero windows (L12..H22, 10 each); Negative class: 1,000 GUE windows.
    # For each piece: per-window call (R1 address: Lambda > 0; R2 b_eff: >= 0.5; R2 X*: >= 100;
    # Combined R1: >=2 of 5 named non-control > 0; Combined Full: R1_comb OR R2_beff).
    pos_r1 = {a: np.array([r1_results[L]["per_window"][k][a]["final_lambda"] > 0.0 for L in LIST_ORDER for k in range(N_WINDOWS)]) for a in NAMED_NON_CONTROL}
    neg_r1 = {a: np.array([score_reader1(w, cal_r1)[a]["final_lambda"] > 0.0 for w in null_wins["GUE"]]) for a in NAMED_NON_CONTROL}
    pos_r1_comb = (sum(pos_r1[a].astype(int) for a in NAMED_NON_CONTROL) >= 2)
    neg_r1_comb = (sum(neg_r1[a].astype(int) for a in NAMED_NON_CONTROL) >= 2)
    pos_r2_beff = np.array([r2_results[L]["per_window"][k]["b_eff"] >= 0.5 for L in LIST_ORDER for k in range(N_WINDOWS)])
    neg_r2_beff = null_r2_raw["GUE"]["b_eff"] >= 0.5
    pos_r2_xstar = np.array([r2_results[L]["per_window"][k]["reads_primes"] for L in LIST_ORDER for k in range(N_WINDOWS)])
    neg_r2_xstar = null_r2_raw["GUE"]["reads_primes"]
    pos_full = pos_r1_comb | pos_r2_beff
    neg_full = neg_r1_comb | neg_r2_beff

    abl_pieces = {
        "FULL (R1+R2)": (pos_full, neg_full),
        "R1_combined": (pos_r1_comb, neg_r1_comb),
        "R2_b_eff": (pos_r2_beff, neg_r2_beff),
        "R2_X_star": (pos_r2_xstar, neg_r2_xstar),
    }
    for a in NAMED_NON_CONTROL:
        abl_pieces[f"R1_{a}"] = (pos_r1[a], neg_r1[a])

    abl_scores = {}
    for pname, (pc, nc) in abl_pieces.items():
        abl_scores[pname] = dict(
            bca=bca_score(pc, nc),
            tpr=float(np.mean(pc)),
            fpr=float(np.mean(nc)),
        )
    singles = {k: v["bca"] for k, v in abl_scores.items() if k != "FULL (R1+R2)"}
    best_single = max(singles, key=singles.get)
    full_bca = abl_scores["FULL (R1+R2)"]["bca"]
    best_bca = singles[best_single]
    gap = full_bca - best_bca
    # Bootstrap SE of gap (500 resamples, deterministic seed)
    rng_b = np.random.default_rng(2026122805)
    bp, bn = abl_pieces[best_single]
    gaps = []
    for _ in range(500):
        ip = rng_b.integers(0, len(pos_full), size=len(pos_full))
        in_ = rng_b.integers(0, len(neg_full), size=len(neg_full))
        gaps.append(bca_score(pos_full[ip], neg_full[in_]) - bca_score(bp[ip], bn[in_]))
    gap_se = float(np.std(gaps, ddof=1))
    beats_null = full_bca > 0.55
    if beats_null and gap > gap_se and all(full_bca > v for v in singles.values()):
        abl_stamp = "SYNERGY"
    elif beats_null and gap <= gap_se:
        abl_stamp = f"CARRIED ({best_single})"
    else:
        abl_stamp = "NO SIGNAL"
    loo_drops = {k: float(full_bca - v["bca"]) for k, v in abl_scores.items() if k != "FULL (R1+R2)"}

    ablation = dict(
        scores=abl_scores,
        full_bca=full_bca,
        best_single=best_single,
        best_single_bca=best_bca,
        gap=gap,
        gap_se=gap_se,
        loo_drops=loo_drops,
        stamp=abl_stamp,
    )

    # ------------------------------------------------------------------
    # 9. SAVE ARTIFACTS
    # ------------------------------------------------------------------
    report = dict(
        meta=dict(
            fired_ct=ts_ct,
            wall_seconds=round(time.time() - t_start, 2),
            signature="Prime · Grok Bot",
            prereg_sha256=EXPECTED_HASHES["prereg"][1],
            driver_sha256=self_hash,
            python=sys.version.split()[0],
            numpy=np.__version__,
            mpmath=mpmath.__version__,
        ),
        hash_gate=hash_gate,
        reader1_calibration=cal_r1,
        nulls=dict(reader1_window=null_r1, reader1_list50k=null_r1_list50k, reader2=null_r2),
        planted_positive=planted_positive,
        scrambled_control=scrambled_control,
        reader1=r1_results,
        reader2=r2_results,
        verdicts=dict(
            reader1_per_address=r1_verdicts,
            reader1_per_address_w2_w9=r1_verdicts_w2_w9,
            reader1_overall=r1_overall,
            reader1_overall_w2_w9=r1_overall_w2_w9,
            reader2_fits=r2_fits,
            reader2_overall_strict=r2_overall_strict,
        ),
        ablation=ablation,
    )

    json_path = os.path.join(STAGE, "double_back_h22_results.json")
    with open(json_path, "w") as f:
        json.dump(report, f, indent=2)

    csv_path = os.path.join(STAGE, "double_back_h22_windows.csv")
    with open(csv_path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(csv_rows[0].keys()))
        w.writeheader()
        w.writerows(csv_rows)

    print(f"=== COMPLETE in {time.time()-t_start:.1f}s ===", flush=True)
    print(f"READER 1 OVERALL: {r1_overall} (w2..w9: {r1_overall_w2_w9})", flush=True)
    print(f"READER 2 STRICT:  {r2_overall_strict}", flush=True)
    print(f"READER 2 UNCONDITIONAL b_eff: {r2_fits['b_eff_mean']['verdict_unconditional']} (w2..w9: {r2_fits['b_eff_mean']['w2_w9_verdict_unconditional']})", flush=True)
    print(f"ABLATION STAMP:   {abl_stamp} (full={full_bca:.4f}, best={best_single} {best_bca:.4f}, gap={gap:+.4f} +/- {gap_se:.4f})", flush=True)
    print(f"SAVED: {json_path} ({sha256_file(json_path)})", flush=True)
    print(f"SAVED: {csv_path} ({sha256_file(csv_path)})", flush=True)


if __name__ == "__main__":
    main()
