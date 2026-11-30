"""Check the two seven-vertex inequalities using unbounded Python integers."""

import hashlib
import json
import struct
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import lib, six
from enumerate7 import P

SCALE = 10**12
DEN = 60480 * SCALE
N = 164909


def load(name):
    return json.loads((HERE / name).read_text())


def gram(rows, weights=None):
    weights = [1] * len(rows) if weights is None else weights
    assert len(weights) == len(rows) and min(weights) > 0
    cols = list(zip(*rows, strict=True))
    weighted = [[a * w for a, w in zip(col, weights)] for col in cols]
    return [[sum(map(int.__mul__, u, v)) for v in cols] for u in weighted]


keys = load("rooted_keys.json")
expected = load("expected.json")
certs = [load(name + ".json") for name in ("pure7", "merged7")]
for cert in certs:
    assert cert["S2"] == SCALE == cert["S1"] ** 2 == cert["S_W"] * cert["S_V"] ** 2
    assert cert["D_COMMON"] == 60480
    assert len(cert["R_m6_int"]) == 6 and len(cert["R_t2_int"]) == 4

types = lib["typelist"](6)[3:]
indices = [{} for t in types]
lifted = [[], []]
grams = [[gram(r) for r in cert["R_m6_int"]] for cert in certs]
for _, _, c, r, h in six():
    mats = lib["products"]((c, r, h), 6, types, indices)
    for accum, blocks in zip(lifted, grams):
        accum.append(
            sum(
                blocks[t][i][j] * v
                for t, M in enumerate(mats)
                for (i, j), v in M.items()
            )
        )
lift_keys = [[8640, t, list(index)] for t, index in zip(types, indices)]
assert json.loads(json.dumps(lift_keys)) == keys["lifted"]
for blocks in grams:
    assert list(map(len, blocks)) == list(map(len, indices))

totals = [[0] * N for cert in certs]
for tier in (2, 3):
    with open(f"m7_tier{tier}_blocks.bin", "rb") as f:
        assert (
            hashlib.file_digest(f, "sha256").hexdigest()
            == expected["products"][str(tier)]
        )
        f.seek(0)
        n, nt = struct.unpack("<II", f.read(8))
        assert n == N and nt == {2: 4, 3: 23}[tier]
        for t in range(nt):
            dim, nnz, norm = struct.unpack("<III", f.read(12))
            root = (
                f.read(32).hex()
                if tier == 3
                else [[0], [0, 0, 0], [0, 0, 1], [0, 1, 2]][t]
            )
            flags = [f.read(32 if tier == 2 else 48).hex() for i in range(dim)]
            assert [tier, t, norm, root, flags] == keys["seven"][
                t + (4 if tier == 3 else 0)
            ]
            assert 60480 % norm == 0
            matrices = []
            for cert in certs:
                if tier == 2:
                    matrix = gram(cert["R_t2_int"][t])
                elif str(t) in cert["t3_exact"]:
                    weights, rows = cert["t3_exact"][str(t)]
                    matrix = gram(rows, weights)
                else:
                    matrix = None
                if matrix is not None:
                    assert len(matrix) == dim
                matrices.append(matrix)
            m = 60480 // norm
            for start in range(0, nnz, 65536):
                size = min(65536, nnz - start) * 12
                data = f.read(size)
                assert len(data) == size
                for i, r, s, v in struct.iter_unpack("<ihhi", data):
                    assert 0 <= i < N and 0 <= r <= s < dim and v > 0
                    if matrices[0]:
                        totals[0][i] += matrices[0][r][s] * v * m
                    if matrices[1]:
                        totals[1][i] += matrices[1][r][s] * v * m
        assert not f.read(1)

for j, cert in enumerate(certs):
    mu = cert["MZ_int"]
    assert mu == [0, 1588902923 * j] + [0] * 20
    assert len(cert["t3_exact"]) == 20 * j
    assert sum(len(w) for w, r in cert["t3_exact"].values()) == 370 * j
    floors = [None] * 8
    counts = [0] * 8
    with open("rows.jsonl") as f:
        for line, total in zip(f, totals[j], strict=True):
            p, x, y, deletions, g = json.loads(line)
            counts[p] += 1
            assert len(deletions) == 7 and all(0 <= d < 683 for d in deletions)
            slack = (
                (6 * DEN // 35) * (x + y) - total - sum(lifted[j][d] for d in deletions)
            )
            slack += 60480 * (cert["Y_int"][p] - mu[1] * g)
            if floors[p] is None or slack < floors[p]:
                floors[p] = slack
    bound = sum(
        lib["probability"](part)
        * Fraction(min(0, floors[t]) - 60480 * cert["Y_int"][t], DEN)
        for t, part in enumerate(P)
    )
    assert counts == expected["counts"]
    assert floors == expected["minima"][j] and str(bound) == expected["bounds"][j]
    print(cert["mode"], sum(counts), "partition minima", *floors)
    print("certified liminf lower bound", bound)
