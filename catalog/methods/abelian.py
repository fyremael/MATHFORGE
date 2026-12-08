"""Exact finite abelian quotient separation; no factoring or search over group elements."""
from fractions import Fraction as Q

def require(ok,msg):
    if not ok: raise ValueError(msg)

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def egcd(a,b):
    x,y,u,v=1,0,0,1
    while b:
        q,r=divmod(a,b)
        a,b=b,r
        x,u=u,x-q*u
        y,v=v,y-q*v
    return (a,x,y) if a>=0 else (-a,-x,-y)

def model(moduli,generators,target):
    d=list(moduli); n=len(d);h=[list(v) for v in generators];x=list(target)
    require(n>0 and all(type(k) is int and k>0 for k in d),"positive integer moduli required")
    require(all(len(v)==n and all(type(k) is int for k in v) for v in h+[x]),"integer coordinate dimension")
    # Columns of integer lattice L = diag(d) Z^n + span_Z H.
    a=[[d[i] if i==j else 0 for i in range(n)] for j in range(n)]+h
    return d,a,x

def basis(columns):
    """Unimodular column gcd elimination, preserving integer span."""
    a=[v[:] for v in columns]; n=len(a[0]); m=len(a)
    c=[[int(i==j) for i in range(m)] for j in range(m)]
    def combine(i,j,s,t,u,v):
        p,q=a[i],a[j];pc,qc=c[i],c[j]
        a[i]=[s*x+t*y for x,y in zip(p,q)]
        a[j]=[u*x+v*y for x,y in zip(p,q)]
        c[i]=[s*x+t*y for x,y in zip(pc,qc)]
        c[j]=[u*x+v*y for x,y in zip(pc,qc)]
    for k in range(n):
        j=next(j for j in range(k,m) if a[j][k])
        a[k],a[j]=a[j],a[k];c[k],c[j]=c[j],c[k]
        for j in range(k+1,m):
            z,w=a[k][k],a[j][k]
            if w:
                g,s,t=egcd(z,w)
                combine(k,j,s,t,-w//g,z//g)
        if a[k][k]<0:
            a[k]=[-x for x in a[k]];c[k]=[-x for x in c[k]]
    require(all(not any(v) for v in a[n:]),"elimination failed")
    return a[:n],c[:n]

def solve(b,x):
    # Lower triangular column basis.
    y=[]
    for i,v in enumerate(x):
        y.append((Q(v)-sum(b[j][i]*y[j] for j in range(i)))/b[i][i])
    return y

def certificate(moduli,generators,target):
    d,a,x=model(moduli,generators,target);n=len(d)
    b,c=basis(a);y=solve(b,x)
    if all(v.denominator==1 for v in y):
        # Return original-lattice coefficients, not just coordinates in a claimed basis.
        coeff=[sum(int(y[j])*c[j][k] for j in range(n)) for k in range(len(a))]
        out={"kind":"MEMBER","coefficients":coeff}
    else:
        i=next(i for i,v in enumerate(y) if v.denominator!=1)
        r=[solve(b,[int(j==k) for j in range(n)])[i] for k in range(n)]
        out={"kind":"SEPARATED","character":[str(v%1) for v in r],"target_phase":str(dot(r,x)%1)}
    require(verify(moduli,generators,target,out),"invalid generated certificate")
    return out

def verify(moduli,generators,target,cert):
    d,a,x=model(moduli,generators,target)
    try:
        if cert["kind"]=="MEMBER":
            c=cert["coefficients"]
            return len(c)==len(a) and all(type(v) is int for v in c) and [sum(v*w[i] for v,w in zip(c,a)) for i in range(len(d))]==x
        if cert["kind"]=="SEPARATED":
            r=[Q(v) for v in cert["character"] if type(v) is str]
            return len(r)==len(d) and len(cert["character"])==len(d) and all(0<=v<1 for v in r) and all(dot(r,v).denominator==1 for v in a) and dot(r,x)%1!=0 and type(cert["target_phase"]) is str and Q(cert["target_phase"])==dot(r,x)%1
    except (KeyError,TypeError,ValueError,ZeroDivisionError):
        return False
    return False
