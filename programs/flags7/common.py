from pathlib import Path
import json
import gzip
import runpy

HERE = Path(__file__).resolve().parent
lib = runpy.run_path(str(HERE.parent / "flags" / "certificates.py"))


def six():
    excluded = set(json.loads((HERE / "excluded6.json").read_text()))
    assert len(excluded) == 41
    rows = (row for group in lib["atlas"]().values() for row in group)
    for i, (c, r, h) in enumerate(rows):
        yield i, i in excluded, c, r, h


def seven():
    with gzip.open(HERE / "atlas7.jsonl.gz", "rt") as f:
        for line in f:
            c, r, h = json.loads(line)
            assert len(c) == len(r) == 7 and all(a in (0, 1, 2) for a in c)
            assert all(
                sorted(rotation) == [u for u in range(7) if c[u] != c[v]]
                for v, rotation in enumerate(r)
            )
            for q in h:
                assert len(q) == 4 and sorted(set(q)) == q and 0 <= q[0] <= q[-1] < 7
                assert sorted([sum(c[v] == a for v in q) for a in range(3)]) == [
                    0,
                    2,
                    2,
                ]
            assert len(set(map(tuple, h))) == len(h)
            yield tuple(c), tuple(map(tuple, r)), dict.fromkeys(map(tuple, h), 1)
