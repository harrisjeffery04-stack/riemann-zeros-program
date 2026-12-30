#!/usr/bin/env python3
"""ZC-1 zero phase coherence probe: Kuramoto-style order parameter R(x) on the seven proven ZC-1 zero lists.
Add-only. Read-only on all inputs. Author/Seat: Prime / Grok Bot. Date: 2026-12-28 (America/Chicago).

R(x)   = |(1/N) sum_n exp(i * gamma_n * log x)|
Shift  : gamma_n = T0 + delta_n with delta_n = gamma_n - gamma_1 computed in mpmath (50 dps) from the
         high-precision accepted strings, then cast to float64 (same trick as run_double_back_h22.py
         Reader 2: off = float(t - ords[0])). Because |exp(i*T0*log x)| = 1,
         R(x) = |(1/N) sum exp(i * delta_n * log x)| exactly.
Psi_rel(x) = arg( sum exp(i * delta_n * log x) )            (shifted frame)
Psi_abs(x) = Psi_rel(x) + (T0 * log x mod 2*pi)            (mpmath 50 dps for the T0 term)
"""
import hashlib, json, math, os, sys, time, datetime
import numpy as np
import mpmath

mpmath.mp.dps = 50
OUT = "/workspace/zero_phase_coherence_2026-12-28"
CONV = "/workspace/zc1_double_back_h22_2026-12-28/converted"
ZC1 = "/workspace/zero_computer_2026-12-26/run"
LISTS = ["L12", "L14", "L16", "L18", "L20", "H21", "H22"]
W = 5000
NW = 10
XMAX = 500
SEED_BASE = 20261228
NBINS = 36
TP = 2.0 * math.pi

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

# ---------------- arithmetic classification ----------------
def sieve(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return s

IS_PRIME = sieve(XMAX)
def classify(x):
    if IS_PRIME[x]:
        return "prime", None
    for p in range(2, x + 1):
        if IS_PRIME[p]:
            q, k = p, 1
            while q < x:
                q *= p; k += 1
            if q == x:
                return "prime_power", p
    return "composite", None

INTS = np.arange(2, XMAX + 1)
CLS = {int(x): classify(int(x)) for x in INTS}
PRIMES = [int(x) for x in INTS if CLS[int(x)][0] == "prime"]
POWERS = [int(x) for x in INTS if CLS[int(x)][0] == "prime_power"]
COMPOS = [int(x) for x in INTS if CLS[int(x)][0] == "composite"]
HALVES = [n + 0.5 for n in range(2, XMAX + 1)]
SMALL = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
LAMBDA = {}
for x in INTS:
    x = int(x); c, p = CLS[x]
    LAMBDA[x] = math.log(x) if c == "prime" else (math.log(p) if c == "prime_power" else 0.0)

# ---------------- loading with exact offsets ----------------
def load_list(label):
    path = os.path.join(CONV, f"{label}_accepted.txt")
    rows = []
    with open(path) as f:
        for line in f:
            s = line.strip()
            if s and not s.startswith("#"):
                rows.append(s.split())
    assert len(rows) == 50001, (label, len(rows))
    ords = [mpmath.mpf(r[1]) for r in rows]
    t0 = ords[0]
    delta = np.array([float(t - t0) for t in ords], dtype=np.float64)
    assert np.all(np.diff(delta) > 0)
    return dict(path=path, sha256=sha256(path), index_first=rows[0][0], index_last=rows[-1][0],
                t0_str=mpmath.nstr(t0, 45), t0=t0, delta=delta, gamma_str=[r[1] for r in rows])

# ---------------- order parameter ----------------
def order_param(delta, xs, chunk=64):
    xs = np.asarray(xs, float)
    N = len(delta)
    R = np.empty(len(xs)); psi = np.empty(len(xs))
    for i in range(0, len(xs), chunk):
        lx = np.log(xs[i:i + chunk])
        z = np.exp(1j * np.outer(lx, delta)).sum(axis=1) / N
        R[i:i + chunk] = np.abs(z); psi[i:i + chunk] = np.angle(z)
    return R, psi

def rayleigh_q(alpha):
    return math.sqrt(-math.log(alpha))

Q999 = rayleigh_q(0.001)   # on Z = sqrt(N) R
Q99 = rayleigh_q(0.01)

def summarize(delta, label_kind):
    N = len(delta)
    Ri, psi_i = order_param(delta, INTS)
    Rh, psi_h = order_param(delta, HALVES)
    idx = {int(x): j for j, x in enumerate(INTS)}
    Rp = np.array([Ri[idx[p]] for p in PRIMES])
    Rk = np.array([Ri[idx[p]] for p in POWERS])
    Rc = np.array([Ri[idx[c]] for c in COMPOS])
    Zp = math.sqrt(N) * Rp
    Zc = math.sqrt(N) * Rc
    Zk = math.sqrt(N) * Rk
    Zh = math.sqrt(N) * Rh
    out = dict(
        N=N,
        rayleigh_mean_R=math.sqrt(math.pi / (4 * N)),
        R_small={str(p): float(Ri[idx[p]]) for p in SMALL},
        psi_rel_small={str(p): float(psi_i[idx[p]]) for p in SMALL},
        R_powers={str(p): float(Ri[idx[p]]) for p in POWERS},
        mean_R_primes_le_50=float(np.mean([Ri[idx[p]] for p in PRIMES if p <= 50])),
        mean_R_primes_le_500=float(Rp.mean()),
        median_R_primes_le_500=float(np.median(Rp)),
        mean_R_powers=float(Rk.mean()),
        mean_R_composites=float(Rc.mean()),
        mean_R_half_integers=float(Rh.mean()),
        mean_Z_primes=float(Zp.mean()),
        mean_Z_composites=float(Zc.mean()),
        mean_Z_half_integers=float(Zh.mean()),
        max_Z_composites=float(Zc.max()),
        max_Z_half_integers=float(Zh.max()),
        SNR_primes_over_composites=float(Rp.mean() / Rc.mean()),
        SNR_primes_over_halves=float(Rp.mean() / Rh.mean()),
        SNR_small={str(p): float(Ri[idx[p]] / Rc.mean()) for p in SMALL},
        n_primes=len(PRIMES),
        primes_above_Z999=int((Zp > Q999).sum()),
        primes_above_Z99=int((Zp > Q99).sum()),
        n_powers=len(POWERS),
        powers_above_Z999=int((Zk > Q999).sum()),
        n_composites=len(COMPOS),
        composites_above_Z999=int((Zc > Q999).sum()),
        composites_above_Z99=int((Zc > Q99).sum()),
        halves_above_Z999=int((Zh > Q999).sum()),
        halves_above_Z99=int((Zh > Q99).sum()),
        n_halves=len(HALVES),
        primes_above_Z999_list=[int(p) for p, z in zip(PRIMES, Zp) if z > Q999],
    )
    if label_kind == "full":
        out["_Ri"] = Ri; out["_psi_i"] = psi_i; out["_Rh"] = Rh
    return out

def hist_stats(delta, x):
    ph = np.mod(delta * math.log(x), TP)
    cnt, edges = np.histogram(ph, bins=NBINS, range=(0, TP))
    N = len(delta)
    frac = cnt / N
    z = np.exp(1j * ph).mean()
    R = abs(z)
    # second harmonic (axial) check
    R2h = abs(np.exp(2j * ph).mean())
    return dict(x=x, R=float(R), circular_variance=float(1 - R), psi_rel=float(np.angle(z)),
                second_harmonic_R=float(R2h),
                max_bin_fraction=float(frac.max()), uniform_bin_fraction=1.0 / NBINS,
                max_bin_excess_ratio=float(frac.max() * NBINS),
                min_bin_fraction=float(frac.min()),
                max_bin_center_deg=float(math.degrees((edges[int(frac.argmax())] + edges[int(frac.argmax()) + 1]) / 2)),
                bin_fractions=[float(v) for v in frac])

def precision_checks(L):
    """Verify the shift identity and quantify naive float64 loss at this height."""
    res = {}
    d = L["delta"]; t0 = L["t0"]
    for x in (2, 3, 97, 499):
        lx = math.log(x)
        zs = np.exp(1j * d * lx).mean()
        # high-precision reference on a subsample of 2001 zeros using exact gamma strings
        sub = list(range(0, 50001, 25))
        lxm = mpmath.log(x)
        acc = mpmath.mpc(0)
        for j in sub:
            ph = mpmath.fmod(mpmath.mpf(L["gamma_str"][j]) * lxm, 2 * mpmath.pi)
            acc += mpmath.exp(mpmath.mpc(0, 1) * ph)
        acc /= len(sub)
        zsub = np.exp(1j * d[sub] * lx).mean()
        # naive float64: gamma as float64 directly
        g64 = np.array([float(mpmath.mpf(L["gamma_str"][j])) for j in sub])
        znaive = np.exp(1j * g64 * lx).mean()
        # absolute phase reconstruction
        base = float(mpmath.fmod(t0 * lxm, 2 * mpmath.pi))
        psi_abs = float(np.angle(np.exp(1j * (np.angle(zs) + base))))
        res[str(x)] = dict(
            R_shifted_full=float(abs(zs)),
            R_shifted_subsample=float(abs(zsub)),
            R_mpmath_exact_phase_subsample=float(abs(acc)),
            abs_diff_shifted_vs_mpmath=float(abs(abs(zsub) - abs(acc))),
            psi_rel_shifted_subsample=float(np.angle(zsub)),
            psi_rel_mpmath_subsample=float(mpmath.arg(acc)),
            R_naive_float64_gamma_subsample=float(abs(znaive)),
            T0_logx_mod_2pi=base,
            psi_abs_full=psi_abs,
        )
    return res

def main():
    t_start = time.time()
    results = dict(
        title="ZC-1 zero phase coherence probe R(x)",
        author="Prime / Grok Bot",
        started_ct=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S CT"),
        python=sys.version.split()[0], numpy=np.__version__, mpmath=mpmath.__version__,
        definitions=dict(
            R="|(1/N) sum_n exp(i*delta_n*log x)|, delta_n = gamma_n - gamma_1 (mpmath 50 dps, cast to float64)",
            Z="sqrt(N)*R(x)",
            rayleigh="uniform-phase null: E[R]=sqrt(pi/(4N)); P(Z>z)=exp(-z^2); Z_99=%.4f, Z_99.9=%.4f" % (Q99, Q999),
            windows="window k covers zeros 5000*k .. 5000*(k+1) inclusive (5,001 zeros), same as run_double_back_h22.py Reader 2",
            classes=dict(primes=len(PRIMES), prime_powers=len(POWERS), composites=len(COMPOS), half_integers=len(HALVES)),
            prediction="Landau/explicit formula: R(x) ~ Lambda(x) / (sqrt(x) * log(T0/(2*pi))), absolute phase ~ pi",
        ),
        prime_powers=POWERS,
        lists={},
    )
    for li, label in enumerate(LISTS):
        t1 = time.time()
        L = load_list(label)
        zc1_path = os.path.join(ZC1, f"out_{label}", f"{label}_accepted.txt")
        d = L["delta"]
        T0f = float(L["t0"])
        logT = float(mpmath.log(L["t0"] / (2 * mpmath.pi)))
        entry = dict(input_path=L["path"], input_sha256=L["sha256"], zc1_original_path=zc1_path,
                     zc1_original_sha256=sha256(zc1_path),
                     index_first=L["index_first"], index_last=L["index_last"], T0=L["t0_str"],
                     log_T0_over_2pi=logT, span=float(d[-1]), mean_spacing_raw=float(d[-1] / 50000),
                     n_zeros=len(d))
        entry["precision_checks"] = precision_checks(L)

        full = summarize(d, "full")
        Ri = full.pop("_Ri"); psi_i = full.pop("_psi_i"); Rh = full.pop("_Rh")
        idx = {int(x): j for j, x in enumerate(INTS)}
        # absolute phases for small primes
        full["psi_abs_small"] = {}
        for p in SMALL:
            base = float(mpmath.fmod(L["t0"] * mpmath.log(p), 2 * mpmath.pi))
            full["psi_abs_small"][str(p)] = float(np.angle(np.exp(1j * (psi_i[idx[p]] + base))))
        # Landau prediction comparison
        pred = {int(x): LAMBDA[int(x)] / (math.sqrt(int(x)) * logT) for x in INTS}
        full["landau_pred_small"] = {str(p): pred[p] for p in SMALL}
        full["ratio_obs_over_landau_small"] = {str(p): float(Ri[idx[p]] / pred[p]) for p in SMALL}
        pp = PRIMES + POWERS
        obs_pp = np.array([Ri[idx[x]] for x in pp]); pred_pp = np.array([pred[x] for x in pp])
        full["landau_ratio_mean_primes_powers"] = float(np.mean(obs_pp / pred_pp))
        full["landau_corr_primes_powers"] = float(np.corrcoef(obs_pp, pred_pp)[0, 1])
        # scaling with p: fit log R(p) = a + b log p over primes <= 500 (prediction b = -0.5 ignoring log p numerator)
        lp = np.log(PRIMES); lr = np.log([Ri[idx[p]] for p in PRIMES])
        b, a = np.polyfit(lp, lr, 1)
        full["fit_logR_vs_logp_slope"] = float(b)
        lq = np.log([p / math.log(p) ** 2 for p in PRIMES])
        b2, _ = np.polyfit(lq, lr, 1)
        full["fit_logR_vs_log_p_over_logp2_slope"] = float(b2)
        full["R_primes_times_sqrt_p_over_logp"] = {str(p): float(Ri[idx[p]] * math.sqrt(p) / math.log(p)) for p in SMALL}
        full["histograms"] = {str(p): hist_stats(d, p) for p in (2, 3, 5)}
        full["curve_R_integers"] = {str(int(x)): float(Ri[idx[int(x)]]) for x in INTS}
        entry["whole_list"] = full

        # per-window
        wins = []
        for k in range(NW):
            dk = d[k * W:(k + 1) * W + 1]
            dk = dk - dk[0]
            s = summarize(dk, "win")
            wins.append(s)
        entry["per_window"] = wins
        entry["per_window_summary"] = dict(
            mean_R2=float(np.mean([w["R_small"]["2"] for w in wins])),
            sd_R2=float(np.std([w["R_small"]["2"] for w in wins], ddof=1)),
            mean_R3=float(np.mean([w["R_small"]["3"] for w in wins])),
            mean_R5=float(np.mean([w["R_small"]["5"] for w in wins])),
            mean_R_primes_le_50=float(np.mean([w["mean_R_primes_le_50"] for w in wins])),
            mean_R_composites=float(np.mean([w["mean_R_composites"] for w in wins])),
            mean_SNR=float(np.mean([w["SNR_primes_over_composites"] for w in wins])),
            primes_above_Z999_per_window=[w["primes_above_Z999"] for w in wins],
        )

        # controls
        sp = np.diff(d)
        rng = np.random.default_rng(SEED_BASE + 100 + li)
        perm = rng.permutation(sp)
        dsc = np.concatenate([[0.0], np.cumsum(perm)])
        sc = summarize(dsc, "ctrl")
        sc["seed"] = SEED_BASE + 100 + li
        sc["histograms"] = {str(p): hist_stats(dsc, p) for p in (2, 3, 5)}
        entry["scrambled_spacing_control"] = sc

        rngp = np.random.default_rng(SEED_BASE + 200 + li)
        mean_sp = float(d[-1] / 50000)
        psp = rngp.exponential(mean_sp, size=50000)
        dpo = np.concatenate([[0.0], np.cumsum(psp)])
        po = summarize(dpo, "ctrl")
        po["seed"] = SEED_BASE + 200 + li
        po["mean_spacing_target"] = mean_sp
        po["histograms"] = {str(p): hist_stats(dpo, p) for p in (2, 3, 5)}
        entry["poisson_control"] = po

        results["lists"][label] = entry
        print(f"[{label}] done in {time.time()-t1:.1f}s  R2={full['R_small']['2']:.5f} R3={full['R_small']['3']:.5f} "
              f"R5={full['R_small']['5']:.5f} comp={full['mean_R_composites']:.5f} primes>Z999={full['primes_above_Z999']}/{len(PRIMES)}",
              flush=True)

    results["finished_ct"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S CT")
    results["wall_seconds"] = time.time() - t_start
    with open(os.path.join(OUT, "phase_coherence_results.json"), "w") as f:
        json.dump(results, f, indent=1)
    print("wall", results["wall_seconds"])

if __name__ == "__main__":
    main()
