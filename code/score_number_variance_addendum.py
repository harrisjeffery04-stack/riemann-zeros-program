#!/usr/bin/env python3
"""Score the frozen number-variance addendum. Signed: Prime · Grok Bot."""
import hashlib, json, math, os, sys, datetime
import numpy as np

HERE = "/workspace/zero_phase_coherence_H23_H24_2026-12-29"
ADD_SHA = "e872b8cb881b5dbcec0ed35b2d420edb179398fb36c430cd01ebeab6050ada6c"

def sha(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def rms(x):
    return float(np.sqrt(np.mean(np.asarray(x, float) ** 2)))

def main():
    p = os.path.join(HERE, "ADDENDUM_NUMBER_VARIANCE_PRERUN_2026-12-30.md")
    frozen = open(os.path.join(HERE, "ADDENDUM_NUMBER_VARIANCE_PRERUN.sha256")).read().splitlines()[0].split()[0]
    assert sha(p) == frozen == ADD_SHA, "frozen addendum changed"
    rp = os.path.join(HERE, "number_variance_results.json")
    r = json.load(open(rp))
    assert r["addendum_sha256"] == ADD_SHA
    assert r["script_sha256"] == sha(os.path.join(HERE, "run_number_variance_addendum.py"))
    sys.dont_write_bytecode = True
    sys.path.insert(0, HERE)
    import run_number_variance_addendum as m
    L = np.array(r["L"], float)
    G = np.array(r["gue_exact"], float)
    assert len(L) == 61 and np.all(np.diff(L) > 0)
    assert np.allclose(G, m.gue_exact(L), rtol=0, atol=1e-12)
    out = dict(signed_by="Prime · Grok Bot", scored_ct=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S CT"),
               addendum_sha256=ADD_SHA, results_sha256=sha(rp), script_sha256=r["script_sha256"], heights={})
    i100 = int(np.flatnonzero(L == 100)[0])
    i10k = int(np.flatnonzero(L == 10000)[0])
    lo = int(np.flatnonzero(L < 1000)[-1]); hi = int(np.flatnonzero(L > 1000)[0])
    w = math.log(1000 / L[lo]) / math.log(L[hi] / L[lo])
    for k in (23, 24, 25):
        key = f"H{k}"
        H = r["heights"][key]
        assert sha(f"{m.PROD}/H{k}/H{k}_accepted.txt") == m.INP[k] and r["inputs_after"][key]
        Z = np.array(H["zeros_msd"]); B = np.array(H["berry_tau025"]); B15 = np.array(H["berry_tau015"])
        C = {}
        for kind in ("poisson", "shuffled", "gue_matrix"):
            d = np.array(H["controls"][kind]["draws"], float)
            assert d.shape == (20, len(L)) and np.all(np.isfinite(d))
            C[kind] = d.mean(axis=0)
            assert np.allclose(C[kind], H["controls"][kind]["mean"], rtol=0, atol=1e-10)
        for a in (Z, B, B15):
            assert np.all(np.isfinite(a))
        M = C["gue_matrix"]
        lm = H["L_max_berry"]; dl = H["wavelength_p2"]
        band = (L >= 4 * lm) & (L <= 10000)
        n = int(band.sum())
        c1 = rms(Z[band] - B[band])
        c2 = float(np.mean(G[band] - Z[band]))
        m1000 = float((1-w) * M[lo] + w * M[hi])
        c3g = float(M[i10k] - m1000)
        c3r = rms(M[band] - G[band])
        dep = np.flatnonzero(G - Z >= 0.05)
        ld = float(L[dep[0]]) if len(dep) else None
        cond = dict(berry_match=bool(c1 <= .05), departure_below_gue=bool(c2 >= .15),
                    gue_matrix_control=bool(c3g >= .15 and c3r <= .05),
                    departure_scale=bool(ld is not None and lm/2 <= ld <= 2*lm))
        if n < 5 or not cond["gue_matrix_control"]:
            label = "CAN'T TELL"
        elif all(cond.values()):
            label = "EARNS"
        elif c2 < .05:
            label = "CORRECT NEGATIVE"
        else:
            label = "CAN'T TELL"
        # Extremes of the bracketing grid values show sensitivity to the missing exact 1000 point.
        bracket_growth = [float(M[i10k]-M[lo]), float(M[i10k]-M[hi])]
        rows = []
        # Actual grid points only; select the nearest in log distance to representative scales.
        chosen = set()
        for target in (1, 10, 30, 50, 100, 300, 1000, 3000, 10000):
            chosen.add(int(np.argmin(np.abs(np.log(L / target)))))
        for i in sorted(chosen):
            rows.append(dict(L=float(L[i]), zeros=float(Z[i]), zeros_variance=float(H["zeros_var_about_mean"][i]),
                             gue=float(G[i]), berry=float(B[i]), berry_tau015=float(B15[i]),
                             gue_matrix=float(M[i]), poisson=float(C["poisson"][i]), shuffled=float(C["shuffled"][i])))
        d = np.array(H["controls"]["gue_matrix"]["draws"])
        out["heights"][key] = dict(
            label=label, conditions=cond,
            band_points=n, band_start_defined=4*lm, band_first_grid=float(L[band][0]), band_last_grid=float(L[band][-1]),
            rms_zeros_berry=c1, rms_zeros_berry_tau015=rms(Z[band]-B15[band]),
            max_abs_zeros_berry=float(np.max(np.abs(Z[band]-B[band]))),
            mean_gue_minus_zeros=c2,
            gue_matrix_1000_interpolated=m1000, gue_matrix_growth=c3g,
            gue_matrix_growth_bracket=[dict(L=float(L[j]), value=float(M[j]), growth=bracket_growth[t]) for t,j in enumerate((lo,hi))],
            rms_gue_matrix_gue=c3r,
            L_dep=ld, L_max_berry=lm, L_dep_ratio=None if ld is None else ld/lm,
            wavelength_p2=dl, fraction_wavelengths=(10000-lm)/dl, ratio_10000_to_Lmax=10000/lm,
            mean_band=dict(zeros=float(Z[band].mean()), zeros_variance=float(np.array(H["zeros_var_about_mean"])[band].mean()),
                           berry=float(B[band].mean()), berry_tau015=float(B15[band].mean()),
                           berry_saturation_mean=H["berry_saturation_mean"], gue=float(G[band].mean()),
                           **{kind: float(v[band].mean()) for kind,v in C.items()}),
            range_band=dict(zeros_min=float(Z[band].min()), zeros_max=float(Z[band].max()),
                            berry_min=float(B[band].min()), berry_max=float(B[band].max())),
            growth_to_10000_from_bracket=dict(zeros=[float(Z[i10k]-Z[lo]),float(Z[i10k]-Z[hi])]),
            L100=dict(sliding=float(Z[i100]), variance=float(H["zeros_var_about_mean"][i100]),
                      nonoverlapping=H["zeros_block_L100"],
                      controls={kind:dict(mean=float(C[kind][i100]),sd=H["controls"][kind]["sd"][i100]) for kind in C}),
            gue_matrix_sd_at_10000=float(np.std(d[:,i10k],ddof=1)),
            rows=rows)
    labels=[v["label"] for v in out["heights"].values()]
    out["combined"] = "EARNS" if all(x=="EARNS" for x in labels) else "CORRECT NEGATIVE" if all(x=="CORRECT NEGATIVE" for x in labels) else "CAN'T TELL"
    dest=os.path.join(HERE,"number_variance_scores.json")
    with open(dest,"x") as f:
        json.dump(out,f,indent=2)
        f.write("\n")
    print(out["combined"])

if __name__ == "__main__":
    main()
