#!/bin/bash
# C4 corrected-anchor re-run for H23, H24, H25 (Amendment 01 section 4; Nooner task PRIME_TASK_PAPER3_C4_REANCHOR_2026-12-30).
# READY TO RUN ONLY ON A DROPLET, AND ONLY AFTER JEFF'S GO (money). Not run anywhere yet.
# Two patched calls per list: start call from F-1, end call from L-1 = F+COUNT-2, LEN 60, local mode, PREC = floor(log2(n/5))+90.
# usage: bash run_c4_h23_h25_droplet.sh BUILD_DIR LISTS_DIR OUT_DIR
#   BUILD_DIR holds zf_c4, kb_c4, kb_c4_ext from build_c4_flint.sh; LISTS_DIR holds H23/H23_accepted.txt etc.
# v3 (add-only, supersedes v2): index arithmetic in python big ints; v2 wrapped F-1 and L-1 mod 2^64 on the droplet (attempt 1 invalid).
# v2 (add-only, supersedes v1 for running): works without /usr/bin/time; checks the frozen gate files strictly; stops if a call fails.
# Prime · Grok Bot, 2026-12-30.
set -u
B=${1:?build dir}; LISTS=${2:?lists dir}; OUT=${3:?out dir}
HERE=$(cd "$(dirname "$0")" && pwd)
THREADS=$(nproc)
mkdir -p "$OUT" || exit 1
LOG="$OUT/c4_h23_h25.log"
[ -e "$LOG" ] && { echo "refuse: $LOG exists (add-only)"; exit 1; }
echo "C4 H23-H25 start $(date -u '+%F %T UTC') threads=$THREADS" >> "$LOG"
( cd "$HERE" && grep -E "^[0-9a-f]{64}  " KB_GATE_EXTENSION_FREEZE.sha256 | sha256sum -c - ) >> "$LOG" 2>&1 || { echo "STOP: frozen gate files do not match KB_GATE_EXTENSION_FREEZE.sha256" | tee -a "$LOG"; exit 4; }
# input custody
declare -A EXP=( [H23]=14684e7b13cf0906b1de7ab7f7a58e61acce8e7f1e2e3196caa91b426a62d3ea [H24]=d1dad6f844758468c10f90bd10124e340b8617823a8ac5eca703a6eb142bd064 [H25]=913e6d0c71a4ae171d4d86ae7e32b1adcf216c9d74fc5146d82b0ff7c1e7c827 )
for L in H23 H24 H25; do
  h=$(sha256sum "$LISTS/$L/${L}_accepted.txt" | cut -d' ' -f1)
  [ "$h" = "${EXP[$L]}" ] || { echo "STOP: $L input hash $h != ${EXP[$L]}" | tee -a "$LOG"; exit 2; }
done
# build gate
( cd "$B" && ./kb_c4 ) > "$OUT/kb_c4_output.txt"
exp8=$(printf '1000000000001 10\n1000000050001 10\n100000000000001 12\n10000000000000001 15\n1000000000000000001 18\n100000000000000000001 21\n1000000000000000000001 23\n10000000000000000050001 25\n')
[ "$(cat "$OUT/kb_c4_output.txt")" = "$exp8" ] || { echo "STOP: kb_c4 gate failed" | tee -a "$LOG"; cat "$OUT/kb_c4_output.txt"; exit 3; }
( cd "$B" && ./kb_c4_ext ) > "$OUT/kb_c4_ext_output.txt"
exp14=$(printf '%s\n' "$exp8" '100000000000000000000000 27' '100000000000000000050001 27' '1000000000000000000000000 29' '1000000000000000000050001 29' '10000000000000000000000000 31' '10000000000000000000050001 31')
[ "$(cat "$OUT/kb_c4_ext_output.txt")" = "$exp14" ] || { echo "STOP: kb_c4_ext gate failed" | tee -a "$LOG"; cat "$OUT/kb_c4_ext_output.txt"; exit 3; }
ldd "$B/zf_c4" | grep flint >> "$LOG"
echo "gates PASS" >> "$LOG"
prec_of(){ python3 -I -c "import math,sys; print(int(math.log2(int(sys.argv[1])/5))+90)" "$1"; }
for spec in "H23 100000000000000000000001" "H24 1000000000000000000000001" "H25 10000000000000000000000001"; do
  set -- $spec; L=$1; F=$2; CNT=50001;   # v3 fix: bash $(( )) is 64-bit and wraps above 2^63-1 (~9.22e18); compute indices with python big ints.
  S1=$(python3 -I -c "import sys; print(int(sys.argv[1])-1)" $F); LAST=$(python3 -I -c "import sys; print(int(sys.argv[1])+int(sys.argv[2])-1)" $F $CNT); S2=$(python3 -I -c "import sys; print(int(sys.argv[1])-1)" $LAST)
  P1=$(prec_of $S1); P2=$(prec_of $S2)
  for end in start end; do
    if [ $end = start ]; then n=$S1; P=$P1; else n=$S2; P=$P2; fi
    o="$OUT/C4_${L}_${end}.txt"
    t0=$(date +%s)
    "$B/zf_c4" "$n" 60 "$P" "$THREADS" "$o" local >> "$LOG" 2>&1
    rc=$?; t1=$(date +%s)
    [ $rc -eq 0 ] && [ -s "$o" ] || { echo "STOP: $L $end call exit=$rc" | tee -a "$LOG"; exit 5; }
    echo "$L $end call from $n prec=$P exit=$rc wall=$((t1-t0)) s sha256=$(sha256sum "$o" 2>/dev/null | cut -d' ' -f1)" >> "$LOG"
  done
  python3 -I "$HERE/amendment_files/c4_check.py" "$LISTS/$L/${L}_accepted.txt" "$F" "$CNT" "$OUT/C4_${L}_start.txt" "$OUT/C4_${L}_end.txt" > "$OUT/C4_${L}_check.json"
  echo "$L c4_check exit=$? verdict=$(python3 -c "import json;print(json.load(open('$OUT/C4_${L}_check.json'))['verdict'])")" >> "$LOG"
done
( cd "$OUT" && find . -type f ! -name MANIFEST_C4.sha256 -print0 | sort -z | xargs -0 sha256sum ) > "$OUT/MANIFEST_C4.sha256"
echo "C4 H23-H25 end $(date -u '+%F %T UTC')" >> "$LOG"
