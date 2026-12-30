#!/usr/bin/env python3
"""ZC-1 zero phase coherence probe extended to H23 and H24.
Imports the prior probe module unchanged (sha256 30a05e8a...2be9) and calls its own functions,
so method, parameters, prime/composite sets, controls, thresholds and seeds are identical.
Add-only. Read-only on all inputs. Author/Seat: Prime · Grok Bot. Date: 2026-12-29 (America/Chicago).

Modes:
  reproduce : rerun the seven prior lists L12..H22 through this driver and compare every numeric
              field with the prior phase_coherence_results.json (method-identity check).
  h23h24    : run H23 and H24 with list indices 7 and 8 (continuing the prior index rule
              scrambled seed = 20261228 + 100 + li, Poisson seed = 20261228 + 200 + li).
"""
import hashlib, json, os, sys, time, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "reused"))
import numpy as np
import mpmath
import run_phase_coherence as M

EXPECTED = {
    "H23": ("/workspace/zero_computer_2026-12-26/prod_h23_h25/H23/H23_accepted.txt",
            "14684e7b13cf0906b1de7ab7f7a58e61acce8e7f1e2e3196caa91b426a62d3ea"),
    "H24": ("/workspace/zero_computer_2026-12-26/prod_h23_h25/H24/H24_accepted.txt",
            "d1dad6f844758468c10f90bd10124e340b8617823a8ac5eca703a6eb142bd064"),
}
CONV_ORD = {"H23": "/workspace/zero_computer_2026-12-26/prereg_reads_H23_H24_2026-12-28/converted/H23.txt",
            "H24": "/workspace/zero_computer_2026-12-26/prereg_reads_H23_H24_2026-12-28/converted/H24.txt"}
PRIOR_JSON = os.path.join(HERE, "reused", "prior_phase_coherence_results.json")
CODE_SHA = "30a05e8a2ff29cd5f13c98e2278bb80b730f769b930df21625c9482393362be9"

def die(msg):
    print("FAIL CLOSED:", msg, flush=True); sys.exit(2)

def check_code():
    s = M.sha256(os.path.join(HERE, "reused", "run_phase_coherence.py"))
    if s != CODE_SHA:
        die(f"probe code hash mismatch {s}")
    return s

def load_from(path):
    """Same as M.load_list but with an explicit path (identical parsing)."""
    rows = []
    with open(path) as f:
        for line in f:
            s = line.strip()
            if s and not s.startswith("#"):
                rows.append(s.split())
    assert len(rows) == 50001, (path, len(rows))
    ords = [mpmath.mpf(r[1]) for r in rows]
    t0 = ords[0]
    delta = np.array([float(t - t0) for t in ords], dtype=np.float64)
    assert np.all(np.diff(delta) > 0)
    return dict(path=path, sha256=M.sha256(path), index_first=rows[0][0], index_last=rows[-1][0],
                t0_str=mpmath.nstr(t0, 45), t0=t0, delta=delta, gamma_str=[r[1] for r in rows])

def run_one(label, li, L, zc1_path=None):
    t1 = time.time()
    d = L["delta"]
    logT = float(mpmath.log(L["t0"] / (2 * mpmath.pi)))
    entry = dict(input_path=L["path"], input_sha256=L["sha256"],
                 index_first=L["index_first"], index_last=L["index_last"], T0=L["t0_str"],
                 log_T0_over_2pi=logT, span=float(d[-1]), mean_spacing_raw=float(d[-1] / 50000),
                 n_zeros=len(d), list_index=li)
    if zc1_path:
        entry["zc1_original_path"] = zc1_path
        entry["zc1_original_sha256"] = M.sha256(zc1_path)
    entry["precision_checks"] = M.precision_checks(L)
    full = M.summarize(d, "full")
    Ri = full.pop("_Ri"); psi_i = full.pop("_psi_i"); Rh = full.pop("_Rh")
    idx = {int(x): j for j, x in enumerate(M.INTS)}
    full["psi_abs_small"] = {}
    for p in M.SMALL:
        base = float(mpmath.fmod(L["t0"] * mpmath.log(p), 2 * mpmath.pi))
        full["psi_abs_small"][str(p)] = float(np.angle(np.exp(1j * (psi_i[idx[p]] + base))))
    pred = {int(x): M.LAMBDA[int(x)] / (math_sqrt(int(x)) * logT) for x in M.INTS}
    full["landau_pred_small"] = {str(p): pred[p] for p in M.SMALL}
    full["ratio_obs_over_landau_small"] = {str(p): float(Ri[idx[p]] / pred[p]) for p in M.SMALL}
    pp = M.PRIMES + M.POWERS
    obs_pp = np.array([Ri[idx[x]] for x in pp]); pred_pp = np.array([pred[x] for x in pp])
    full["landau_ratio_mean_primes_powers"] = float(np.mean(obs_pp / pred_pp))
    full["landau_corr_primes_powers"] = float(np.corrcoef(obs_pp, pred_pp)[0, 1])
    lp = np.log(M.PRIMES); lr = np.log([Ri[idx[p]] for p in M.PRIMES])
    b, a = np.polyfit(lp, lr, 1)
    full["fit_logR_vs_logp_slope"] = float(b)
    lq = np.log([p / math_log(p) ** 2 for p in M.PRIMES])
    b2, _ = np.polyfit(lq, lr, 1)
    full["fit_logR_vs_log_p_over_logp2_slope"] = float(b2)
    full["R_primes_times_sqrt_p_over_logp"] = {str(p): float(Ri[idx[p]] * math_sqrt(p) / math_log(p)) for p in M.SMALL}
    full["histograms"] = {str(p): M.hist_stats(d, p) for p in (2, 3, 5)}
    full["curve_R_integers"] = {str(int(x)): float(Ri[idx[int(x)]]) for x in M.INTS}
    entry["whole_list"] = full
    wins = []
    for k in range(M.NW):
        dk = d[k * M.W:(k + 1) * M.W + 1]
        dk = dk - dk[0]
        wins.append(M.summarize(dk, "win"))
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
    sp = np.diff(d)
    rng = np.random.default_rng(M.SEED_BASE + 100 + li)
    perm = rng.permutation(sp)
    dsc = np.concatenate([[0.0], np.cumsum(perm)])
    sc = M.summarize(dsc, "ctrl")
    sc["seed"] = M.SEED_BASE + 100 + li
    sc["histograms"] = {str(p): M.hist_stats(dsc, p) for p in (2, 3, 5)}
    entry["scrambled_spacing_control"] = sc
    rngp = np.random.default_rng(M.SEED_BASE + 200 + li)
    mean_sp = float(d[-1] / 50000)
    psp = rngp.exponential(mean_sp, size=50000)
    dpo = np.concatenate([[0.0], np.cumsum(psp)])
    po = M.summarize(dpo, "ctrl")
    po["seed"] = M.SEED_BASE + 200 + li
    po["mean_spacing_target"] = mean_sp
    po["histograms"] = {str(p): M.hist_stats(dpo, p) for p in (2, 3, 5)}
    entry["poisson_control"] = po
    print(f"[{label}] done in {time.time()-t1:.1f}s  R2={full['R_small']['2']:.5f} R3={full['R_small']['3']:.5f} "
          f"R5={full['R_small']['5']:.5f} comp={full['mean_R_composites']:.5f} primes>Z999={full['primes_above_Z999']}/{len(M.PRIMES)}",
          flush=True)
    return entry

import math
def math_sqrt(x): return math.sqrt(x)
def math_log(x): return math.log(x)

def compare(a, b, path=""):
    diffs = []
    if isinstance(a, dict) and isinstance(b, dict):
        for k in a:
            if k not in b:
                diffs.append((path + "/" + k, "missing")); continue
            diffs += compare(a[k], b[k], path + "/" + k)
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            diffs.append((path, f"len {len(a)} vs {len(b)}"))
        for i, (x, y) in enumerate(zip(a, b)):
            diffs += compare(x, y, path + f"[{i}]")
    elif isinstance(a, float) or isinstance(b, float):
        if a != b:
            diffs.append((path, f"{a!r} vs {b!r}"))
    else:
        if a != b:
            diffs.append((path, f"{a!r} vs {b!r}"))
    return diffs

def header():
    return dict(author="Prime · Grok Bot",
                started_ct=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S CT"),
                python=sys.version.split()[0], numpy=np.__version__, mpmath=mpmath.__version__,
                probe_code_sha256=check_code(),
                driver_sha256=M.sha256(os.path.abspath(__file__)),
                parameters=dict(W=M.W, NW=M.NW, XMAX=M.XMAX, SEED_BASE=M.SEED_BASE, NBINS=M.NBINS,
                                mp_dps=mpmath.mp.dps, N=50001, Z99=M.Q99, Z999=M.Q999,
                                primes=len(M.PRIMES), prime_powers=len(M.POWERS),
                                composites=len(M.COMPOS), half_integers=len(M.HALVES)),
                prime_powers=M.POWERS)

def main():
    mode = sys.argv[1]
    t0 = time.time()
    res = header()
    res["mode"] = mode
    res["lists"] = {}
    if mode == "reproduce":
        prior = json.load(open(PRIOR_JSON))
        for li, label in enumerate(M.LISTS):
            L = M.load_list(label)
            zc1 = os.path.join(M.ZC1, f"out_{label}", f"{label}_accepted.txt")
            e = run_one(label, li, L, zc1)
            res["lists"][label] = e
        allbad = {}
        for label in M.LISTS:
            dd = compare(prior["lists"][label], res["lists"][label])
            # list_index is new in this driver
            dd = [x for x in dd if not x[0].endswith("/list_index")]
            allbad[label] = dd
        res["reproduction_diffs"] = {k: v[:20] for k, v in allbad.items()}
        res["reproduction_diff_counts"] = {k: len(v) for k, v in allbad.items()}
        print("reproduction diff counts:", res["reproduction_diff_counts"])
        out = os.path.join(HERE, "reproduction_L12_H22.json")
    elif mode == "h23h24":
        for li, label in ((7, "H23"), (8, "H24")):
            path, exp = EXPECTED[label]
            s = M.sha256(path)
            if s != exp:
                die(f"{label} input hash mismatch {s}")
            L = load_from(path)
            # cross-check: ordinate-only converted list equals column 2 of the accepted file
            ords = [l.strip() for l in open(CONV_ORD[label]) if l.strip()]
            if ords != L["gamma_str"]:
                die(f"{label} converted ordinate list differs from accepted column 2")
            e = run_one(label, li, L)
            e["converted_ordinate_path"] = CONV_ORD[label]
            e["converted_ordinate_sha256"] = M.sha256(CONV_ORD[label])
            e["converted_equals_accepted_column2"] = True
            res["lists"][label] = e
        out = os.path.join(HERE, "phase_coherence_results_H23_H24.json")
    else:
        die("unknown mode")
    res["finished_ct"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S CT")
    res["wall_seconds"] = time.time() - t0
    if os.path.exists(out):
        die(f"{out} exists; add-only")
    with open(out, "w") as f:
        json.dump(res, f, indent=1)
    print("wrote", out, "wall", res["wall_seconds"])

if __name__ == "__main__":
    main()
