#!/usr/bin/env python3
"""convert_accepted_zc1.py - ZC-1 Part 2 input converter (add-only companion to
the frozen read driver; the driver and the prereg are unchanged).

The frozen driver read_driver_zc1.py (sha256 a24fe71e12c71892031e4efa9e4d0f2
bb814f569453692162096dd59e7e8a2a1) opens LABEL.txt, and its load_ordinates()
takes the FIRST whitespace token of each line as the ordinate. Prime's
production files are named LABEL_accepted.txt and carry THREE tokens per
line: index, midpoint, radius. Feeding one to the driver unchanged would
read the zero index as the height. This converter bridges the format:

  LABEL_accepted.txt  ->  LABEL.txt   (second token only, exact string)

Fail-closed rules (any violation: exit nonzero, no output written):
  * input name must end in _accepted.txt; the output is the same path with
    _accepted stripped (LABEL_accepted.txt -> LABEL.txt)
  * the output must not already exist (refuse to overwrite)
  * exactly 50,001 records
  * every line exactly 3 whitespace-separated tokens
  * token 1 an integer; indices strictly consecutive ascending (each = prev + 1)
The output is written to a temporary file in the same directory and renamed
into place only after every check has passed.
"""
import hashlib
import json
import os
import sys
import tempfile

EXPECTED_LINES = 50001


def fail(msg):
    print(json.dumps({"verdict": "FAIL", "error": msg}))
    sys.exit(1)


def main(argv):
    if len(argv) != 2:
        fail("usage: convert_accepted_zc1.py LABEL_accepted.txt")
    src = argv[1]
    if not src.endswith("_accepted.txt"):
        fail(f"input name must end in _accepted.txt: {src}")
    dst = src[: -len("_accepted.txt")] + ".txt"
    if os.path.exists(dst):
        fail(f"refuse to overwrite existing output: {dst}")
    with open(src) as fh:
        raw = fh.read()
    lines = raw.split("\n")
    if lines and lines[-1] == "":
        lines = lines[:-1]  # one trailing newline terminates the file; not a record
    if len(lines) != EXPECTED_LINES:
        fail(f"expected {EXPECTED_LINES} lines, found {len(lines)}")
    out = []
    prev = None
    first = None
    for i, line in enumerate(lines, 1):
        toks = line.split()
        if len(toks) != 3:
            fail(f"line {i}: expected 3 tokens, found {len(toks)}")
        try:
            idx = int(toks[0])
        except ValueError:
            fail(f"line {i}: first token is not an integer: {toks[0]!r}")
        if prev is not None and idx != prev + 1:
            fail(f"line {i}: index {idx} is not consecutive after {prev}")
        if first is None:
            first = idx
        prev = idx
        out.append(toks[1])  # midpoint, copied as the exact string
    d = os.path.dirname(os.path.abspath(dst))
    fd, tmp = tempfile.mkstemp(dir=d, prefix=".convert_tmp_")
    try:
        with os.fdopen(fd, "w") as fh:
            fh.write("\n".join(out) + "\n")
        os.rename(tmp, dst)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise
    h = hashlib.sha256(open(dst, "rb").read()).hexdigest()
    print(json.dumps({"verdict": "PASS", "input": src, "output": dst,
                      "lines": len(out), "first_index": first,
                      "last_index": prev, "output_sha256": h}))


if __name__ == "__main__":
    main(sys.argv)
