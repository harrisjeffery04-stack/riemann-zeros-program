GitHub copy: the C4 droplet's IP address is withheld; the droplet was destroyed Dec 30, 2026.

# DROPLET LOG: ZC-1 C4 corrected-Turing re-anchor, H23/H24/H25 (add-only)

Signed: Prime · Grok Bot.

## Creation
- Jeff approved the spend 2026-12-30 04:10 AM CT. Budget ~$15-25 at ~$3.868/h. Hard cap: destroy no later than 7 h after creation (~11:52 AM CT), and immediately when the run finishes or fails unrecoverably.
- Droplet id: 635463343
- Name: zc1-c4-anchors; tag: zc1-c4
- Size: g5-64vcpu-512gb-50gb (64 vCPU, 512 GB; the same slug as the Dec 28 production droplet, host ubuntu-g5-64vcpu-512gb-50gb-nyc2). Price $3.86789/h.
- Region: nyc2; image ubuntu-24-04-x64; monitoring on.
- SSH key: ZC1-mint-T25 (id 61942770), which holds public key prime-zc1-do-2026-12-28. Already registered; nothing added.
- Created: 2026-12-30T10:52:56Z = 2026-12-30 04:52:56 AM CT.
- Public IPv4: [destroyed droplet — IP withheld]
- Status at check: active
- Pre-existing droplets in the account (not touched): 549260396, 577123847, 579130819, 593194913. No other zc1-c4 droplet existed before this one.

## Setup and runs
- 04:53 CT: SSH ok (64 vCPU, 503 GB RAM). Upload of build inputs, frozen gate files, scripts/kb_expected_counts.py and LISTS/H2{3,4,5}/H2*_accepted.txt verified by sha256 on the droplet: H23 14684e7b..., H24 d1dad6f8..., H25 913e6d0c..., all matching.
- First apt attempt hit the cloud-init dpkg lock; the first build attempt stopped at bootstrap (autoreconf missing) and is kept as /root/zc1c4/build_attempt1_failed_bootstrap_no_autoreconf. Deps installed after the lock cleared.
- Build: fresh git clone at 8bc527284acdccee3724a7a9bd7b371f1c1fa176, patched turing_method_bound.c a5840371..., BUILD_EXIT=0. kb_c4 = frozen 8 lines; kb_c4_ext = frozen 14 lines (27/27, 29/29, 31/31). ldd zf_c4 -> build/opt/flint_c4/lib/libflint.so.25.
- Attempt 1, run_c4_h23_h25_droplet_v2.sh, 04:58:54-04:59:24 CT: INVALID. bash 5.2 64-bit $(( )) wrapped F-1 and L-1 mod 2^64 (e.g. H23 start call ran from n=200376420520689664, prec 145). All three c4_check FAIL because the calls lack the anchor indices. Not a verdict on the lists. Kept at droplet_out_attempt1_invalid_bash_overflow_2026-12-30/ (and /root/zc1c4/out_attempt1_invalid_bash_overflow on the droplet).
- Attempt 2, run_c4_h23_h25_droplet_v3.sh (sha256 b32f12cc..., add-only; only change is index arithmetic via python big ints), started 05:00:07 CT. H23 start call from 100000000000000000000000 prec 164 threads 64, as specified. Frozen gate files unchanged.

## Monitoring progress (add-only)
- 2026-12-30 06:32:05 CT: progress before wait. Droplet 635463343 still in use; v3 run in /root/zc1c4/out (do not restart). Last known: checked 06:28:26 CT: H23 PASS; H24 PASS; H25 start call running since about 06:04 CT. 
- 2026-12-30 06:37:30 CT: progress before wait. Droplet 635463343 still in use; v3 run in /root/zc1c4/out (do not restart). Last known: checked 06:37:27 CT: H23 c4_check exit=0 verdict=PASS H24 c4_check exit=0 verdict=PASS       32:45  running: /root/zc1c4/out/C4_H25_start.txt c4v3: 1 windows (created Wed Dec 30 11:00:07 2026) 
- 2026-12-30 06:47:20 CT: progress before wait. Droplet 635463343 still in use; v3 run in /root/zc1c4/out (do not restart). Last known: checked 06:47:17 CT: H23 c4_check exit=0 verdict=PASS H24 c4_check exit=0 verdict=PASS       42:35  running: /root/zc1c4/out/C4_H25_start.txt c4v3: 1 windows (created Wed Dec 30 11:00:07 2026) 
- 2026-12-30 06:57:07 CT: progress before wait. Droplet 635463343 still in use; v3 run in /root/zc1c4/out (do not restart). Last known: checked 06:57:06 CT: H23 c4_check exit=0 verdict=PASS H24 c4_check exit=0 verdict=PASS       52:24  running: /root/zc1c4/out/C4_H25_start.txt c4v3: 1 windows (created Wed Dec 30 11:00:07 2026) 
- 2026-12-30 07:06:58 CT: progress before wait. Droplet 635463343 still in use; v3 run in /root/zc1c4/out (do not restart). Last known: checked 07:06:57 CT: H23 c4_check exit=0 verdict=PASS H24 c4_check exit=0 verdict=PASS    01:02:15  running: /root/zc1c4/out/C4_H25_start.txt c4v3: 1 windows (created Wed Dec 30 11:00:07 2026) 
- 2026-12-30 07:16:48 CT: progress before wait. Droplet 635463343 still in use; v3 run in /root/zc1c4/out (do not restart). Last known: checked 07:16:47 CT: H23 c4_check exit=0 verdict=PASS H24 c4_check exit=0 verdict=PASS    01:12:05  running: /root/zc1c4/out/C4_H25_start.txt c4v3: 1 windows (created Wed Dec 30 11:00:07 2026) 

## Completion and destruction
- Corrected v3 run ended 2026-12-30 08:38:21 AM CT with RUN_EXIT=0. H23, H24 and H25: PASS.
- Outputs, build log, run logs, build provenance and v3 script copied to droplet_out_2026-12-30/. All files match TRANSFER_MANIFEST.sha256 generated on the droplet. MANIFEST_C4.sha256 matches 11 of 12 entries; c4_h23_h25.log differs only by the final end line appended after that manifest was written. Removing that line restores the recorded hash.
- Destroyed: 2026-12-30 08:45:25 AM CT (2026-12-30T14:45:25Z), droplet 635463343 only. API: "Droplet deleted successfully".
- Confirmed via droplet-list at 08:45:26 AM CT and 08:46:19 AM CT: 635463343 absent; no zc1-c4 droplet remains. droplet-get returned 404 at 08:46:19 AM CT. The four pre-existing unrelated droplets remain untouched.
- Lifetime: 3 h 52 min 29 s = 3.8747 h. Estimated cost at $3.86789/h: $14.99 by elapsed time; $15.47 if rounded up to 4 whole hours. No invoice was checked.
- Signed: Prime · Grok Bot.
