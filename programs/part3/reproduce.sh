#!/bin/sh
set -eu
cd "$(dirname "$0")"
PYTHON=${PYTHON:-python3}
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 15 "$PYTHON" -B check.py
nice -n 15 "$PYTHON" -B counting.py
nice -n 15 "$PYTHON" -B iocr_exact.py 3,3,3 14 --sym --solver cadical --time "${PLAIN_SECONDS:-240}"
nice -n 15 "$PYTHON" -B audit_sat.py
nice -n 15 "$PYTHON" -B small_sat.py
nice -n 15 "$PYTHON" -B combined.py
