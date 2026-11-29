from fractions import Fraction as Q
from itertools import product
from math import prod

# Exact products, using rational exp majorant/minorant certificates.
n=0
for q,eta,j,h in product(range(2,18),[-1,1],range(1,17),range(0,17)):
    x=Q(1,q); a=j+1
    terms=[1-eta**i*x**i for i in range(a,a+h)]
    P=prod(terms)
    assert P>0
    # log(1+t)<=t and log(1-t)>=-2t for t<=1/2.
    # Independently check the stronger exact rational envelope:
    assert 1-sum(x**i for i in range(a,a+h))<=P
    S=sum((x**i for i in range(a,a+h)),Q(0))
    # product(1+t) <= 1/(1-sum t) for sum t<1.
    assert P*(1-S)<=1
    assert S<=2*x**a
    if q>=3: assert S<=Q(3,2)*x**a
    n+=1
print('Exact finite density-product envelope controls',n)

# Disjoint subgroup cosets, index and mass, in cyclic test groups.
n=0
for N in range(1,121):
    for d in range(1,N+1):
        if N%d:continue
        K=set(range(0,N,d)); cs={frozenset((a+k)%N for k in K) for a in range(N)}
        assert len(cs)==d and sum(map(len,cs))==N
        assert len(set().union(*cs))==N
        assert Q(len(K),N)*len(cs)==1
        n+=1
print('Exact finite coset normalization controls',n)

def dens(q,eta,n,m,c):
    return Q(q)**(2*n*m-m*m)*prod(1-Q(eta**i,q**i) for i in range(max(0,n+1-m-c),n+1))

# Direct enumeration of independent ordered vectors and prescribed Gram entries.
def gf4mul(a,b):
    z=0
    while b:
        if b&1:z^=a
        b>>=1;a<<=1
        if a&4:a^=7
    return z
def gf4sum(xs):
    z=0
    for x in xs:z^=x
    return z
def gf4pair(a,b):return gf4sum(gf4mul(x,gf4mul(y,y)) for x,y in zip(a,b))
def frames(q,n,m,mul):
    V=list(product(range(q),repeat=n)); zero=(0,)*n
    for a in V:
        if a==zero:continue
        if m==1:yield (a,);continue
        bad={tuple(mul(t,x) for x in a) for t in range(q)}
        for b in V:
            if b not in bad:yield (a,b)

cases=0
for n in range(1,4):
    for m in range(1,min(n,2)+1):
        C=[0]*(m+1)
        for X in frames(4,n,m,gf4mul):
            G=[[gf4pair(a,b) for b in X] for a in X]
            for c in range(m+1):
                C[c]+=int(all(G[i][j]==int(i==j and i<m-c) for i in range(m) for j in range(m)))
        for c,v in enumerate(C):
            assert v==dens(2,-1,n,m,c),(n,m,c,v,dens(2,-1,n,m,c))
            cases+=1
for q,n in [(2,1),(2,2),(2,3),(3,1),(3,2)]:
    for m in range(1,min(n,2)+1):
        C=[0]*(m+1); fs=list(frames(q,n,m,lambda a,b:a*b%q))
        for X,Y in product(fs,repeat=2):
            G=[[sum(a*b for a,b in zip(x,y))%q for y in Y] for x in X]
            for c in range(m+1):
                C[c]+=int(all(G[i][j]==int(i==j and i<m-c) for i in range(m) for j in range(m)))
        for c,v in enumerate(C):
            assert v==dens(q,1,n,m,c),(q,n,m,c,v,dens(q,1,n,m,c))
            cases+=1
print('Exact direct finite-field density counts',cases)
