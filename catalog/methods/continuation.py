"""Terminal-gate recovery in saturated scalar XOR-AND circuits.

Exact truth tables, n<=8. No assertion about budgets above n/2.
"""
try:
    from . import boolean, quadratic as q, local_structure as ls
except ImportError:
    import boolean, quadratic as q, local_structure as ls

def require(ok,msg):q.require(ok,msg)

def data(m):
    n,t=m["inputs"],m["truth_table"]
    require(type(n) is int and 2<=n<=8 and n%2==0,"even input count 2..8")
    require(isinstance(t,list) and len(t)==1<<n and all(type(x) is int and x in (0,1) for x in t),"exact truth table")
    return n,t

def derivative(t,u):
    return [x^t[i^u] for i,x in enumerate(t)]

def nonlinear_dimension(ts,n):
    # Each component may have a different constant derivative.
    dirs=[]
    for t in ts:
        s=ls.support(t);dirs.extend(x^s[0] for x in s)
    return len(ls.basis(dirs))

def output_span(ts,n):
    return ls.basis(sum(1<<i for i,x in enumerate(boolean.anf(t,n)) if x and i.bit_count()>=2) for t in ts)

def planes(n):
    # One canonical ordered basis for each plane, via its sorted nonzero triple.
    for u in range(1,1<<n):
        for v in range(u+1,1<<n):
            if v<u^v:yield u,v

def complement(n,u,v):
    b=[u,v]
    for i in range(n):
        if len(ls.basis(b+[1<<i]))>len(b):b.append(1<<i)
    require(len(b)==n,"complement failure")
    return b[2:]

def residuals(t,n,u,v):
    c=complement(n,u,v)
    y=[0]
    for w in c:y += [z^w for z in y]
    p=[t[x^u]^t[x] for x in y]
    qv=[t[x^v]^t[x] for x in y]
    r=[t[x]^(a&b) for x,a,b in zip(y,p,qv)]
    return c,[p,qv,r]

def span_contains_first_gate(b,n):
    # If r target nonlinear outputs consume all r gates, some nonzero
    # class in their span must be a product of two affine forms.
    span=[0]
    for v in b:span += [x^v for x in span]
    for x in span[1:]:
        p={i for i in range(1<<n) if x>>i&1}
        if max(i.bit_count() for i in p)==2 and q.rank(q.rows(n,p),n)==2:return True
    return False

def audit(m):
    n,t=data(m);k=n//2;d=nonlinear_dimension([t],n)
    if d!=n:return {"kind":"UNSATURATED","dimension":d,"lower_and":(d+1)//2}
    rows=[];survivors=[]
    for u,v in planes(n):
        du=derivative(t,u);second=derivative(du,v)
        if not all(second):
            rows.append({"plane":[u,v],"reason":"SECOND_NOT_ONE","witness":second.index(0)})
            continue
        c,ts=residuals(t,n,u,v);r=len(output_span(ts,n-2));e=nonlinear_dimension(ts,n-2)
        rec={"plane":[u,v],"complement":c,"joint_span_rank":r,"joint_dimension":e}
        if r>k-1:rec["reason"]="JOINT_OUTPUT_RANK"
        elif r==k-1 and r>0 and not span_contains_first_gate(output_span(ts,n-2),n-2):
            rec["reason"]="NO_FIRST_GATE_IN_SATURATED_OUTPUT_SPAN"
        else:
            rec["reason"]="NOT_EXCLUDED";survivors.append([u,v])
        rows.append(rec)
    return {"kind":"SATURATION_EXCLUDED" if not survivors else "SATURATION_OPEN","dimension":d,
            "lower_and":k+int(not survivors),"planes":rows,"survivors":survivors}

def verify(m,c):
    """Check coverage and local contradictions; do not trust producer decisions."""
    try:
        n,t=data(m);k=n//2
        s=ls.support(t,True);d=q.rank([x^s[0] for x in s],n)
        if d!=c["dimension"]:return False
        if d!=n:return c=={"kind":"UNSATURATED","dimension":d,"lower_and":(d+1)//2}
        seen=set();survivors=[]
        for rec in c["planes"]:
            u,v=rec["plane"]
            if not 0<u<v<(u^v)<1<<n or (u,v) in seen:return False
            seen.add((u,v))
            reason=rec["reason"]
            if reason=="SECOND_NOT_ONE":
                x=rec["witness"]
                if type(x) is not int or not 0<=x<1<<n or t[x]^t[x^u]^t[x^v]^t[x^u^v]:return False
                continue
            if any(t[x]^t[x^u]^t[x^v]^t[x^u^v]!=1 for x in range(1<<n)):return False
            b=rec["complement"]
            if len(b)!=n-2 or any(type(z) is not int or not 0<z<1<<n for z in b) or q.rank([u,v]+b,n)!=n:return False
            ts=[[],[],[]]
            for i in range(1<<(n-2)):
                x=0
                for j,w in enumerate(b):
                    if i>>j&1:x^=w
                a=t[x]^t[x^u];z=t[x]^t[x^v]
                for col,y in zip(ts,[a,z,t[x]^(a&z)]):col.append(y)
            p=[sum(1<<j for j in range(1<<(n-2)) if j.bit_count()>=2 and boolean.coefficient(y,j)) for y in ts]
            r=q.rank(p,1<<(n-2));freq=[]
            for y in ts:
                ss=ls.support(y,True);freq.extend(z^ss[0] for z in ss)
            if rec["joint_span_rank"]!=r or rec["joint_dimension"]!=q.rank(freq,n-2):return False
            if r>k-1:expected="JOINT_OUTPUT_RANK"
            elif r==k-1 and r>0 and not span_contains_first_gate(ls.basis(p),n-2):expected="NO_FIRST_GATE_IN_SATURATED_OUTPUT_SPAN"
            else:expected="NOT_EXCLUDED";survivors.append([u,v])
            if reason!=expected:return False
        if len(seen)!=((1<<n)-1)*((1<<n)-2)//6:return False
        return sorted(survivors)==sorted(c["survivors"]) and c["kind"]==("SATURATION_OPEN" if survivors else "SATURATION_EXCLUDED") and c["lower_and"]==k+int(not survivors)
    except (ValueError,TypeError,KeyError,IndexError):return False
