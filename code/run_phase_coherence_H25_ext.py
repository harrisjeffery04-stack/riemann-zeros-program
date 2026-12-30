#!/usr/bin/env python3
"""H25 extension of the frozen H23/H24 phase-coherence driver (same method, list index 9).
Imports run_phase_coherence_H23_H24 (sha256 6687824135...e473) unchanged and calls its own
load_from, run_one and header. Only the input path, list index and output name differ.
Add-only. Read-only on inputs. Signed: Prime · Grok Bot. 2026-12-30 (America/Chicago).
"""
import hashlib, json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import run_phase_coherence_H23_H24 as D

DRV_SHA = "6687824135abcaf7010e018f20c421cc2b46e27133e5fecf758e343f0388e473"
H25 = "/workspace/zero_computer_2026-12-26/prod_h23_h25/H25/H25_accepted.txt"
H25_SHA = "913e6d0c71a4ae171d4d86ae7e32b1adcf216c9d74fc5146d82b0ff7c1e7c827"
H25_CONV = "/workspace/zero_computer_2026-12-26/prereg_reads_H25_2026-12-29/converted/H25.txt"

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def main():
    if sha(os.path.join(HERE, "run_phase_coherence_H23_H24.py")) != DRV_SHA:
        D.die("frozen driver hash mismatch")
    if sha(H25) != H25_SHA:
        D.die("H25 input hash mismatch")
    out = os.path.join(HERE, "phase_coherence_results_H25.json")
    if os.path.exists(out):
        D.die(f"{out} exists; add-only")
    t0 = time.time()
    res = D.header()
    res["mode"] = "h25"
    res["h25_driver_sha256"] = sha(os.path.abspath(__file__))
    res["lists"] = {}
    L = D.load_from(H25)
    ords = [l.strip() for l in open(H25_CONV) if l.strip()]
    if ords != L["gamma_str"]:
        D.die("H25 converted ordinate list differs from accepted column 2")
    e = D.run_one("H25", 9, L)
    e["converted_ordinate_path"] = H25_CONV
    e["converted_ordinate_sha256"] = sha(H25_CONV)
    e["converted_equals_accepted_column2"] = True
    res["lists"]["H25"] = e
    import datetime
    res["finished_ct"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S CT")
    res["wall_seconds"] = time.time() - t0
    with open(out, "w") as f:
        json.dump(res, f, indent=1)
    print("wrote", out)

if __name__ == "__main__":
    main()
