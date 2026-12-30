#!/bin/bash
# Build the Amendment 01 patched FLINT (C4) from a FRESH source tree at the frozen commit, then zf_c4 and kb_c4 / kb_c4_ext.
# Follows AMENDMENT_01_C4_TURING_ANCHORS_ZC1_2026-12-26.md section 2. Does not run any C4 call.
# usage: bash build_c4_flint.sh WORKDIR   (WORKDIR must not already contain flint_c4)
# Prime · Grok Bot, 2026-12-30.
set -eu
W=${1:?workdir}
COMMIT=8bc527284acdccee3724a7a9bd7b371f1c1fa176
HERE=$(cd "$(dirname "$0")" && pwd)
SRC_TARBALL=/workspace/zc1_do_2026-12-28/flint_src_8bc5272.tar.gz   # box copy of the frozen commit; on a droplet use git clone instead
ZF_C=/workspace/zero_computer_2026-12-26/run/code/zf.c
PREFIX=$W/opt/flint_c4
mkdir -p "$W"; cd "$W"
[ -e flint_c4 ] && { echo "refuse: $W/flint_c4 exists"; exit 1; }
if git ls-remote https://github.com/flintlib/flint.git >/dev/null 2>&1; then
  git clone -q https://github.com/flintlib/flint.git flint_c4 && git -C flint_c4 checkout -q $COMMIT
  echo "source: fresh git clone at $COMMIT"
else
  mkdir flint_c4 && tar xzf "$SRC_TARBALL" -C . && mv flint_src flint_c4_tmp && rm -rf flint_c4 && mv flint_c4_tmp flint_c4
  echo "source: tarball $SRC_TARBALL sha256 $(sha256sum $SRC_TARBALL | cut -d' ' -f1)"
fi
sha256sum "$HERE/amendment_files/turing_method_bound.c"
[ "$(sha256sum "$HERE/amendment_files/turing_method_bound.c" | cut -d' ' -f1)" = a5840371b061c09486d5100d6f5b5a4a0f7e22e113a9385cc199ca1951630a60 ] || { echo "patched file hash mismatch"; exit 2; }
cp "$HERE/amendment_files/turing_method_bound.c" flint_c4/src/acb_dirichlet/turing_method_bound.c
cd flint_c4
./bootstrap.sh
./configure --prefix="$PREFIX" --disable-static --enable-avx2=no
grep -n '^ABS_FLINT_DIR' Makefile
make -j"$(nproc)"
make install
cd "$W"
sha256sum "$ZF_C"
[ "$(sha256sum $ZF_C | cut -d' ' -f1)" = 36f9697078be83c6025305a0342af45a44174d8f5f633479fafd6ae771bc4dd9 ] || { echo "zf.c hash mismatch"; exit 3; }
gcc -O2 -o zf_c4 "$ZF_C" -I"$PREFIX/include" -L"$PREFIX/lib" -Wl,-rpath,"$PREFIX/lib" -lflint -lmpfr -lgmp -lpthread -lm
gcc -O2 -o kb_c4 "$HERE/amendment_files/kb.c" -I"$PREFIX/include" -L"$PREFIX/lib" -Wl,-rpath,"$PREFIX/lib" -lflint -lmpfr -lgmp -lpthread -lm
gcc -O2 -o kb_c4_ext "$HERE/kb_c4_ext.c" -I"$PREFIX/include" -L"$PREFIX/lib" -Wl,-rpath,"$PREFIX/lib" -lflint -lmpfr -lgmp -lpthread -lm
ldd zf_c4 | grep flint
echo "kb_c4 output:"; ./kb_c4 | tee kb_c4_output.txt
echo "kb_c4_ext output:"; ./kb_c4_ext | tee kb_c4_ext_output.txt
sha256sum zf_c4 kb_c4 kb_c4_ext "$PREFIX"/lib/libflint.so.*
