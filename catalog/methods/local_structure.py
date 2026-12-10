"""Exact local acquisition of a lower bound on global multiplicative complexity."""
from functools import lru_cache
try:
    from . import quadratic as q, separation, boolean
except ImportError:
    import quadratic as q, separation, boolean

def require(ok,msg):q.require(ok,msg)

def basis(vectors):
    piv={}
    for x in vectors:
        while x:
            k=x.bit_length()-1
            if k not in piv:piv[k]=x;break
            x^=piv[k]
    return [piv[i] for i in sorted(piv)]

def inputs(m):
    n,g,out=q.parse(m)
    if "varying" in m:
        w=m["varying"];s=m["slices"]
        require(isinstance(w,list) and 0<len(w)<=n and all(type(i) is int and 0<=i<n for i in w) and w==sorted(set(w)),"canonical varying coordinates")
        mask=sum(1<<i for i in w)
        require(isinstance(s,list) and 0<len(s)<=32 and all(type(x) is int and 0<=x<1<<n and not x&mask for x in s) and s==sorted(set(s)),"distinct canonical fixed assignments")
        return n,g,out,w,s
    b=m["slice_budget"]
    require(type(b) is int and 1<=b<=32,"slice budget 1..32")
    if n<=10:return n,g,out,list(range(n)),[0]
    # Heuristic only: fix directly reused input wires at nonlinear gates.
    score=[0]*n
    for z in g:
        if z["op"]=="and":
            for i in z["args"]:
                if i<n:score[i]+=1
    k=min(b.bit_length()-1,n-1)
    fixed=sorted(sorted(range(n),key=lambda i:(-score[i],i))[:k])
    w=[i for i in range(n) if i not in fixed]
    s=[sum((1<<i) for j,i in enumerate(fixed) if a>>j&1) for a in range(1<<k)]
    return n,g,out,w,sorted(s)

def constant_values(n,g,w,a):
    v=[None if i in w else int(a>>i&1) for i in range(n)]
    for z in g:
        op=z["op"]
        if op=="const":c=z["value"]
        elif op=="not":
            x=v[z["args"][0]];c=None if x is None else x^1
        else:
            i,j=z["args"];x,y=v[i],v[j]
            if op=="and":c=0 if x==0 or y==0 else x&y if x is not None and y is not None else None
            else:c=0 if i==j else x^y if x is not None and y is not None else None
        v.append(c)
    return v

def local_anf(n,g,out,w,a,checker=False):
    constants=constant_values(n,g,w,a);ix={i:j for j,i in enumerate(w)}
    one=frozenset() if checker else 0
    work=0
    @lru_cache(None)
    def get(i):
        nonlocal work
        if constants[i] is not None:return {one} if constants[i] else set()
        if i<n:return {frozenset([ix[i]]) if checker else 1<<ix[i]}
        z=g[i-n];op=z["op"]
        if op=="not":return q.bounded(get(z["args"][0])^{one})
        u,v=(get(j) for j in z["args"])
        if op=="xor":p=u^v
        else:
            work+=len(u)*len(v)
            if work>q.MAX_PRODUCTS:raise separation.SearchBoundary("local product budget")
            p=set()
            for x in u:
                for y in v:p.symmetric_difference_update({x.union(y) if checker else x|y})
        return q.bounded(p)
    p=get(out)
    return {sum(1<<i for i in t) for t in p} if checker else p

def table(n,g,out,w,a,checker=False):
    N=1<<len(w)
    if checker:
        t=[]
        for x in range(N):
            u=a|sum(1<<i for j,i in enumerate(w) if x>>j&1)
            v=[u>>i&1 for i in range(n)]
            for z in g:
                op=z["op"]
                if op=="const":c=z["value"]
                elif op=="not":c=v[z["args"][0]]^1
                else:
                    l,r=(v[j] for j in z["args"]);c=l&r if op=="and" else l^r
                v.append(c)
            t.append(v[out])
        return t
    mask=(1<<N)-1;ix={i:j for j,i in enumerate(w)}
    v=[sum(1<<x for x in range(N) if x>>ix[i]&1) if i in ix else mask if a>>i&1 else 0 for i in range(n)]
    for z in g:
        op=z["op"]
        if op=="const":c=mask if z["value"] else 0
        elif op=="not":c=mask^v[z["args"][0]]
        else:
            l,r=(v[j] for j in z["args"]);c=l&r if op=="and" else l^r
        v.append(c)
    return [v[out]>>x&1 for x in range(N)]

def support(t,checker=False):
    N=len(t)
    if checker:return [i for i in range(N) if sum((-1)**(v^boolean.bitdot(i,x)) for x,v in enumerate(t))]
    v=[1-2*x for x in t];h=1
    while h<N:
        for i in range(0,N,2*h):
            for j in range(i,i+h):v[j],v[j+h]=v[j]+v[j+h],v[j]-v[j+h]
        h*=2
    return [i for i,x in enumerate(v) if x]

def slice_info(n,g,out,w,a,checker=False):
    m=len(w)
    if m<=10:
        s=support(table(n,g,out,w,a,checker),checker)
        return {"fixed":a,"route":"WALSH","anchor":s[0],"directions":basis(x^s[0] for x in s)}
    p=local_anf(n,g,out,w,a,checker)
    if any(x.bit_count()>2 for x in p):raise separation.SearchBoundary("large nonquadratic slice")
    rows=q.rows(m,p);pairs=q.decompose(rows)
    z=sum(x for x in p if x.bit_count()==1)
    for u,v in pairs:z^=u&v
    if checker:
        # Check the reconstructed polar decomposition, not merely its reported rank.
        expanded={0} if 0 in p else set()
        expanded.update(1<<i for i in range(m) if z>>i&1)
        for u,v in pairs:
            for i in range(m):
                if u>>i&1:
                    for j in range(m):
                        if v>>j&1:expanded.symmetric_difference_update({(1<<i)|(1<<j)})
        require(expanded==p and 2*len(pairs)==q.rank(rows,m),"invalid slice decomposition")
    return {"fixed":a,"route":"QUADRATIC","anchor":z,"directions":basis(rows)}

def same_hull(a,b):
    da,db=a["directions"],b["directions"]
    return (len(da)==len(db)==len(basis(da+db))
            and len(basis(da+[a["anchor"]^b["anchor"]]))==len(da))

def shift_obstructions(observed):
    # Equal support is necessary under translation and a constant sign.
    # Unequal affine hulls therefore suffice to rule out a selector shift.
    witnesses={};space={0};generators=[]
    # Preserve prior choices as a prefix of observations is extended.
    for i,b in enumerate(observed):
        for a in observed[:i]:
            if not same_hull(a,b):
                witnesses.setdefault(a["fixed"]^b["fixed"],[a["fixed"],b["fixed"]])
        for t in sorted(witnesses):
            if t in space:continue
            extension={x^t for x in space}
            if extension<=witnesses.keys():
                generators.append(t);space|=extension
    return [{"shift":t,"pair":witnesses[t]} for t in sorted(witnesses)],generators

def certificate(m,checker=False):
    n,g,out,w,s=inputs(m);observed=[];skipped=[];directions=[];anchor=None
    for a in s:
        try:r=slice_info(n,g,out,w,a,checker)
        except separation.SearchBoundary as exc:
            skipped.append({"fixed":a,"reason":str(exc)});continue
        observed.append(r)
        if anchor is None:anchor=r["anchor"]
        directions.extend(r["directions"]);directions.append(r["anchor"]^anchor)
    d=basis(directions);rank=q.rank(d,len(w)) if checker else len(d)
    shifts,shift_basis=shift_obstructions(observed)
    h=len(shift_basis)
    if checker:
        require(q.rank(shift_basis,n)==h,"dependent shift basis")
        span={0}
        for t in shift_basis:span|={v^t for v in span}
        require(span-{0}<={r["shift"] for r in shifts},"uncertified selector shift")
    return {"kind":"LOCAL_LOWER_BOUND" if observed else "SEARCH_BOUNDARY",
            "varying":w,"slices":observed,"skipped":skipped,"joint_basis":d,
            "joint_rank":rank,"forbidden_shifts":shifts,"shift_basis":shift_basis,"shift_rank":h,
            "nonlinear_dimension_lower":rank+h,"lower_and":(rank+h+1)//2 if observed else None,
            "supplied_and_count":sum(z["op"]=="and" for z in g)}

def verify(m,c):
    try:return c==certificate(m,True)
    except (ValueError,KeyError,TypeError,IndexError,RecursionError):return False
