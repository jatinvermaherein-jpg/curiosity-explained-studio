#!/usr/bin/env bash
# mutate.sh — proves the verifier has teeth: each mutation of the scene must make verify.mjs FAIL.
set -u; cd "$(dirname "$0")"; SRC=../../production/kits/mechanism-kit/src
run() { # name, sed-expr
  rm -rf /tmp/mut && mkdir -p /tmp/mut && cp -r $SRC /tmp/mut/src && sed -i -E "$2" /tmp/mut/src/tests/scene-gearcrank.ts
  if cmp -s /tmp/mut/src/tests/scene-gearcrank.ts $SRC/tests/scene-gearcrank.ts; then echo "MUTATION NOT APPLIED: $1"; return; fi
  out=$(KIT=/tmp/mut/src VOUT=/tmp/mut/out node verify.mjs 2>&1); n=$(echo "$out" | grep -c '^FAIL'); echo "$1 -> $n FAIL line(s): $(echo "$out" | grep '^FAIL' | head -2 | cut -c1-90 | tr '\n' '|')"
}
run "M1 rod uses θ instead of θ+π (stretching rod)"   's/const cs = crankSliderPos\(th \+ Math.PI,/const cs = crankSliderPos(th,/'
run "M2 G2 assembly phase off by half a tooth"         's/G2: meshPhase\(MU.G1G2, 20, 30\)/G2: meshPhase(MU.G1G2, 20, 30) + Math.PI \/ 30/'
run "M3 crank disc moved BELOW G1 in z"                "s/name: 'crank disc',z0: 0.095, z1: 0.105/name: 'crank disc',z0: 0.040, z1: 0.050/"
run "M4 hidden state added (module-level let)"         's/^export const M = 0.024;/let counter = 0; export const M = 0.024 + counter;/'
run "M5 G3 ratio typo (12\/25 instead of 12\/24)"      's/gearAngle\(angleG2\(th\), 12 \/ 24/gearAngle(angleG2(th), 12 \/ 25/'
