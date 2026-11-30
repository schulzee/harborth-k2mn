"""Find rational dual certificates for averaged induced-subgraph inequalities."""
from fractions import Fraction as F
from itertools import product
from math import comb, ceil, prod
from scipy.optimize import linprog
def z(n): return n//2*((n-1)//2)
def H(s):
    a,b,c=s
    return sum(z(x)*z(y)+z(w)*(x*y//2) for x,y,w in ((a,b,c),(b,c,a),(c,a,b)))
types=((2,2,0),(2,0,2),(0,2,2),(2,1,1),(1,2,1),(1,1,2))
known={}
for S in ((3,3,3),(3,3,4),(3,4,4)):
    rows=[]
    for sub in product(*(range(p+1) for p in S)):
        if min(sub)>2 and tuple(sorted(sub)) not in known: continue
        if min(sub)==0:
            a,b,c=sorted(sub)
            val=z(b)*z(c)
        else:
            val=known.get(tuple(sorted(sub)),H(sub))
        if val:
            row=[prod(F(comb(n,k),comb(N,k)) for n,N,k in zip(sub,S,t)) for t in types]
            rows.append((sub,val,row))
    r=linprog([1]*6,A_ub=[[-float(x) for x in row] for _,_,row in rows],b_ub=[-v for _,v,_ in rows])
    total=F(0)
    sums=[F(0)]*6
    print('Target',S)
    for (sub,v,row),d in zip(rows,r.ineqlin.marginals):
        q=F(-d).limit_denominator(10000)
        assert q>=0
        if q:
            print(sub,'value',v,'weight',q)
            total+=q*v
            sums=[a+q*b for a,b in zip(sums,row)]
    assert max(sums)<=1
    known[S]=ceil(total)
    print(sums,total,'ceil',known[S])

# Ordinary crossings: replace the weaker first deletion bound by the published 15.
lower_334 = ceil(F(6 * H((2, 3, 4)) + 4 * 15, 6))
lower_344 = ceil(F(3 * H((2, 4, 4)) + 8 * lower_334, 7))
assert (lower_334, H((3, 3, 4)), lower_344, H((3, 4, 4))) == (22, 25, 34, 40)
print('Ordinary crossing intervals from cr(333)=15:', (lower_334, 25), (lower_344, 40))
