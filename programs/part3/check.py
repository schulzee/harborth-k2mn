"""Independent GF(256) drawing, plane, and rank tests. Requires numpy."""
from itertools import product, combinations
from functools import reduce
from random import Random
import numpy as np

def multiply(a,b):
    c=0
    while b:
        if b&1: c ^= a
        b >>= 1
        a <<= 1
        if a&256: a ^= 0x11b
    return c
T=np.array([[multiply(i,j) for j in range(256)] for i in range(256)],dtype=np.uint8)
inv=np.argmax(T==1,axis=1)
def prod(values): return reduce(lambda x,y:T[x,y], values, 1)
def reduce_rows(matrix):
    a=matrix.copy()
    pivots=[]
    for j in range(a.shape[1]):
        k=len(pivots)
        rows=np.flatnonzero(a[k:,j])
        if not len(rows): continue
        i=k+rows[0]
        a[[i,k]]=a[[k,i]]
        row=T[inv[a[k,j]],a[k]]
        a ^= T[a[:,j,None],row]
        a[k]=row
        pivots.append(j)
    return a[:len(pivots)],pivots
def z(n): return (n//2)*((n-1)//2)
def weights(nodes):
    return [inv[prod(x^y for y in nodes if y!=x)] for x in nodes]
def check(m,n):
    rng=Random(100*m+n)
    nodes=rng.sample(range(1,256),m+n+6)
    U,W=nodes[:m+3],nodes[m+3:]
    deg=((m+1)//2,(n+1)//2,m//2,n//2)
    def vector(point):
        factors=[]
        for x,d in zip(point,deg):
            if type(x)==tuple:
                factors.append(np.eye(d+1,dtype=np.uint8)[x[0]])
            else:
                factors.append(np.array([prod([x]*i) for i in range(d+1)],np.uint8))
        return reduce(lambda a,b:T[a[:,None],b].ravel(),factors)
    planes=[]
    for a in range(3):
        for b in range(3):
            p=[None]*4
            p[2 if a==0 else 0]=U[a]
            slot=(1 if a==b else 3) if a==0 else (3 if a==b else 1)
            p[slot]=W[b]
            axes=[i for i in range(4) if p[i] is None]
            for i,j in product(*(range(deg[h]+1) for h in axes)):
                p[axes[0]],p[axes[1]]=(i,),(j,)
                planes.append(vector(p))
    rows,piv=reduce_rows(np.array(planes))
    free=sorted(set(range(rows.shape[1]))-set(piv))
    # Evaluate polynomials of the kernel basis at one ordered edge pair.
    def evaluate(p):
        v=vector(p)
        return v[free]^np.bitwise_xor.reduce(T[v[piv,None],rows[:,free]],axis=0)
    beta,gamma=weights(U),weights(W)
    edges=[(i,j,i,j if j<3 else j+m) for i,j in product(range(m+3),range(n+3)) if max(i,j)>=3]
    H=z(m)*z(n)+z(m)+z(n)+m*n//2+z(m)*(3*n//2)+z(n)*(3*m//2)
    delta=m*n//2+n-2+(n%2)*((m+1)//2)
    assert len(free)==H-delta
    for switches in (0,21):
        # Convex drawing, then elementary edge-vertex switches.
        order=list(range(m+n+3))
        rng.shuffle(order)
        changes=[(rng.choice(edges),rng.choice(order)) for _ in range(switches)]
        evals=[]
        gram=np.zeros((len(free),len(free)),np.uint8)
        for e,f in combinations(edges,2):
            i,j,a,b=e
            k,h,c,d=f
            if len({a,b,c,d})!=4: continue
            lo,hi=sorted((order[a],order[b]))
            odd=(lo<order[c]<hi)^(lo<order[d]<hi)
            for edge,v in changes:
                odd ^= (edge==e and v in (c,d)) or (edge==f and v in (a,b))
            if not odd: continue
            p=evaluate((U[i],W[j],U[k],W[h]))
            q=evaluate((U[k],W[h],U[i],W[j]))
            evals.extend((p,q))
            g=prod((beta[i],gamma[j],beta[k],gamma[h],U[i]^U[k],W[j]^W[h]))
            gram ^= T[g,T[p[:,None],q]^T[q[:,None],p]]
        rank=len(reduce_rows(np.array(evals))[1])
        assert rank==len(free) and not gram.any()
        print(m,n,switches,H,delta,len(free),len(evals)//2,rank)
if __name__=='__main__':
    print('m n switches H delta dimension odd_pairs rank')
    for m,n in product(range(2,6),repeat=2): check(m,n)
