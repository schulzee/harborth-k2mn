"""Necessary conditions for a K333 drawing with at most 14 odd pairs."""
import itertools as it
import subprocess
import os
from pysat.formula import IDPool,CNF
from pysat.card import CardEnc,EncType

pool=IDPool()
cnf=CNF()
vertices=range(9)
edges=list(e for e in it.combinations(vertices,2) if e[0]//3!=e[1]//3)
pairs={p:pool.id() for p in it.combinations(edges,2) if set(p[0]).isdisjoint(p[1])}
def parity(lits,bit):
    first,*tail=lits
    for second in tail:
        out=pool.id()
        for a,b in it.product((False,True),repeat=2):
            cnf.append([-first if a else first,-second if b else second,out if a^b else -out])
        first=out
    cnf.append([first if bit else -first])
def bound(lits,k,atleast):
    enc=CardEnc.atleast if atleast else CardEnc.atmost
    cnf.extend(enc(lits=lits,bound=k,vpool=pool,encoding=EncType.totalizer).clauses)
bound(list(pairs.values()),14,False)
for v in vertices:
    bound([x for (e,f),x in pairs.items() if v not in e+f],7,True)
triples=list(map(set,it.combinations(vertices,3)))
for a,b in it.combinations(triples,2):
    if a&b: continue
    if {i//3 for i in a}.isdisjoint(i//3 for i in b):
        cross={e for e in edges if set(e)&a and set(e)&b}
        parity([x for (e,f),x in pairs.items() if e in cross and f in cross],True)
    if len({i//3 for i in a})==len({i//3 for i in b})==3:
        parity([x for (e,f),x in pairs.items() if (set(e)<=a and set(f)<=b) or (set(e)<=b and set(f)<=a)],False)
# Any class permutation or within-class permutation preserves feasibility.
for perm in [(i,i+1) for i in (0,1,3,4,6,7)]+[(0,3,1,4,2,5),(3,6,4,7,5,8)]:
    image=list(vertices)
    for a,b in zip(perm[::2],perm[1::2]): image[a],image[b]=b,a
    prev=[]
    for (e,f),x in pairs.items():
        def mapped(e): return tuple(sorted(image[i] for i in e))
        y=pairs[tuple(sorted((mapped(e),mapped(f))))]
        if x==y: continue
        cnf.append(prev+[-x,y])
        eq=pool.id()
        cnf.append(prev+[x,y,eq])
        cnf.append(prev+[-x,-y,eq])
        prev=[-eq]
cnf.to_file('necessary.cnf')
r=subprocess.run(['kissat','-q','--time='+os.environ.get('SAT_SECONDS','150'),'necessary.cnf'],capture_output=True,text=True)
print(r.stdout.splitlines()[0])
