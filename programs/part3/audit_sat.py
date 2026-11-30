"""Check the supplied SAT front end against independent pair, parity and gauge data."""
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from pysat.formula import CNF

import iocr_exact as source

clauses,nv,y,base,basis,info=source.build((3,3,3),14,False,False,True)
path = Path(source.HERE) / 'cnf/K_3_3_3_le14_sym_cadical.cnf'
assert sha256(path.read_bytes()).hexdigest() == '7ef26cdd9a6797d3a84bf9b782e9e65d9fd414dedc46865dbc6a9148d772dec9'
cnf = CNF(from_file=str(path))
assert clauses==cnf.clauses and nv==cnf.nv
edges=[(i,j) for i,j in combinations(range(9),2) if i//3 != j//3]
pairs=[(a,b) for a,b in combinations(edges,2) if set(a).isdisjoint(b)]
# In any convex drawing of vertices in index order the chords interleave.
convex=[a[0]<b[0]<a[1]<b[1] for a,b in pairs]
def reduce_bits(v,rows):
    for k in sorted(rows,reverse=True):
        if v>>k&1: v ^= rows[k]
    return v
assert len(base)==len(pairs)
difference=sum(int(s!=t)<<i for i,(s,t) in enumerate(zip(convex,base)))
assert not reduce_bits(difference,basis)
ours={}
for edge in edges:
    for v in range(9):
        if v in edge: continue
        col=sum(1<<i for i,(a,b) in enumerate(pairs) if (a==edge and v in b) or (b==edge and v in a))
        assert not reduce_bits(col,basis)
        r=reduce_bits(col,ours)
        if r: ours[r.bit_length()-1]=r
assert len(ours)==len(basis)
print(info)
print('Independent convex origin and switch space agree. Plain symmetry CNF matches byte-independent parsed clauses.')
