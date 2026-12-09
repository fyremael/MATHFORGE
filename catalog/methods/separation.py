"""Exact finite linear/convex certificate synthesis; no floating-point decisions."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb

class SearchBoundary(Exception):
    """Search exhausted a declared resource budget, not a mathematical conclusion."""

def require(ok,msg):
    if not ok: raise ValueError(msg)

def scalar(x,field):
    require(type(x) in (int,str,Q),"exact scalar required")
    v=Q(x)
    if field=="F2":
        require(v.denominator==1,"F2 requires integer representatives")
        return int(v)%2
    require(field=="Q","unsupported field")
    return v

def dot(a,b,field="Q"):
    return scalar(sum(x*y for x,y in zip(a,b)),field)

def vectors(columns,target,field):
    b=[scalar(x,field) for x in target];n=len(b)
    require(n>0 and all(len(c)==n for c in columns),"vector dimension")
    return [[scalar(x,field) for x in c] for c in columns],b

def solve(columns,target,field="Q"):
    """Return exact solution or a row functional; track elementary row operations."""
    a,b=vectors(columns,target,field);n=len(b);m=len(a)
    r=[[c[i] for c in a]+[b[i]] for i in range(n)]
    e=[[scalar(int(i==j),field) for j in range(n)] for i in range(n)]
    piv=[];k=0
    for j in range(m):
        i=next((i for i in range(k,n) if r[i][j]),None)
        if i is None:continue
        r[k],r[i]=r[i],r[k];e[k],e[i]=e[i],e[k]
        v=r[k][j]
        r[k]=[scalar(x/v if field=="Q" else x,field) for x in r[k]]
        e[k]=[scalar(x/v if field=="Q" else x,field) for x in e[k]]
        for i in range(n):
            if i==k:continue
            v=r[i][j]
            if v:
                r[i]=[scalar(x-v*y,field) for x,y in zip(r[i],r[k])]
                e[i]=[scalar(x-v*y,field) for x,y in zip(e[i],e[k])]
        piv.append(j);k+=1
        if k==n:break
    for i in range(k,n):
        if r[i][-1]:
            return {"kind":"SEPARATED","functional":list(map(str,e[i]))}
    x=[scalar(0,field)]*m
    for i,j in enumerate(piv):x[j]=r[i][-1]
    return {"kind":"MEMBER","coefficients":list(map(str,x))}

def verify_span(columns,target,field,c):
    a,b=vectors(columns,target,field)
    try:
        if c["kind"]=="MEMBER":
            x=[scalar(v,field) for v in c["coefficients"]]
            return len(x)==len(a) and all(dot(x,[v[i] for v in a],field)==b[i] for i in range(len(b)))
        if c["kind"]=="SEPARATED":
            y=[scalar(v,field) for v in c["functional"]]
            return len(y)==len(b) and all(dot(y,v,field)==0 for v in a) and dot(y,b,field)!=0
    except (KeyError,TypeError,ValueError,ZeroDivisionError):
        return False
    return False

def convex(columns,target,max_supports=20000):
    """Nearest-point rational construction using affinely independent supports."""
    a,b=vectors(columns,target,"Q");n=len(b);m=len(a)
    require(m>0,"nonempty vertex list required")
    require(type(max_supports) is int and 0<max_supports<=20000,"support budget")
    total=sum(comb(m,k) for k in range(1,min(n+1,m)+1))
    if total>max_supports:raise SearchBoundary(f"{total} candidate supports exceeds {max_supports}")
    for k in range(1,min(n+1,m)+1):
        for ix in combinations(range(m),k):
            v=a[ix[0]]
            w=[[z-t for z,t in zip(a[i],v)] for i in ix[1:]]
            # Affinely independent support iff Gram matrix nonsingular.
            gram=[[dot(u,z) for u in w] for z in w]
            rhs=[dot(u,[z-t for z,t in zip(b,v)]) for u in w]
            if w:
                # Reject singular Gram by checking kernel via each basis target.
                if any(solve(gram,[int(i==j) for i in range(len(w))])["kind"]!="MEMBER" for j in range(len(w))):continue
                s=solve(gram,rhs);alpha=[Q(x) for x in s["coefficients"]]
            else:alpha=[]
            weights=[1-sum(alpha)]+alpha
            if any(t<0 for t in weights):continue
            p=[sum(t*a[j][i] for t,j in zip(weights,ix)) for i in range(n)]
            y=[x-z for x,z in zip(b,p)]
            if any(dot(y,[x-z for x,z in zip(u,p)])>0 for u in a):continue
            if not any(y):
                coeff=[Q(0)]*m
                for j,t in zip(ix,weights):coeff[j]=t
                return {"kind":"MEMBER","coefficients":list(map(str,coeff))}
            return {"kind":"SEPARATED","functional":list(map(str,y)),"threshold":str(dot(y,p))}
    raise RuntimeError("nearest-point certificate missing despite complete finite support enumeration")

def verify_convex(columns,target,c):
    a,b=vectors(columns,target,"Q")
    try:
        if c["kind"]=="MEMBER":
            x=[scalar(v,"Q") for v in c["coefficients"]]
            return len(x)==len(a) and all(v>=0 for v in x) and sum(x)==1 and all(dot(x,[v[i] for v in a])==b[i] for i in range(len(b)))
        if c["kind"]=="SEPARATED":
            y=[scalar(v,"Q") for v in c["functional"]];t=scalar(c["threshold"],"Q")
            return len(y)==len(b) and all(dot(y,v)<=t for v in a) and dot(y,b)>t
    except (KeyError,TypeError,ValueError,ZeroDivisionError):
        return False
    return False
