"""Exact compact certificates for Boolean circuits with free affine gates and <=1 AND."""
from itertools import combinations

def require(ok,msg):
    if not ok:raise ValueError(msg)

def data(m):
    n,k,t=m["inputs"],m["and_budget"],m["truth_table"]
    require(type(n) is int and 1<=n<=10 and type(k) is int and k in (0,1),"supported circuit: 1..10 inputs, zero/one AND")
    require(isinstance(t,list) and len(t)==1<<n and all(type(v) is int and v in (0,1) for v in t),"exact Boolean truth table required")
    return n,k,t

def anf(t,n):
    a=t[:]
    for i in range(n):
        for m in range(1<<n):
            if m&(1<<i):a[m]^=a[m^(1<<i)]
    return a

def coefficient(t,m):
    # Independent direct parity over the subsets of m.
    z=m;r=0
    while True:
        r^=t[z]
        if not z:return r
        z=(z-1)&m

def bitdot(a,x):return (a&x).bit_count()%2

def polar_minor(t,indices):
    i,j,k,l=indices
    def q(a,b):return coefficient(t,(1<<a)|(1<<b))
    return (q(i,j)&q(k,l))^(q(i,k)&q(j,l))^(q(i,l)&q(j,k))

def certificate(m):
    n,k,t=data(m);a=anf(t,n)
    for i,v in enumerate(a):
        if v and i.bit_count()>(2 if k else 1):
            return {"kind":"SEPARATED","obstruction":"ANF_DEGREE","monomial":i}
    for ix in combinations(range(n),4):
        if polar_minor(t,ix):
            return {"kind":"SEPARATED","obstruction":"POLAR_MINOR","indices":list(ix)}
    pair=next(((i,j) for i,j in combinations(range(n),2) if a[(1<<i)|(1<<j)]),None)
    u=v=0
    if pair is not None:
        i,j=pair
        u=sum(a[(1<<i)|(1<<z)]<<z for z in range(n) if z!=i)
        v=sum(a[(1<<j)|(1<<z)]<<z for z in range(n) if z!=j)
    linear=sum((a[1<<i]^(((u>>i)&1)&((v>>i)&1)))<<i for i in range(n))
    c={"kind":"MEMBER","constant":a[0],"linear":linear,"left":u,"right":v}
    require(verify(m,c),"quadratic reconstruction failed")
    return c

def verify(m,c):
    n,k,t=data(m);N=1<<n
    try:
        if c["kind"]=="MEMBER":
            z,w,u,v=(c[x] for x in ("constant","linear","left","right"))
            return type(z) is int and z in (0,1) and all(type(x) is int and 0<=x<N for x in (w,u,v)) and (k==1 or u==0 or v==0) and all(z^bitdot(w,x)^(bitdot(u,x)&bitdot(v,x))==t[x] for x in range(N))
        if c["kind"]=="SEPARATED":
            if c["obstruction"]=="ANF_DEGREE":
                i=c["monomial"]
                return type(i) is int and 0<=i<N and i.bit_count()>(2 if k else 1) and coefficient(t,i)==1
            if c["obstruction"]=="POLAR_MINOR":
                ix=c["indices"]
                return isinstance(ix,list) and len(ix)==4 and all(type(i) is int and 0<=i<n for i in ix) and ix==sorted(set(ix)) and polar_minor(t,ix)==1
    except (KeyError,TypeError,ValueError):return False
    return False
