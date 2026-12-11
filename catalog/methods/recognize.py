"""Recognize separation routes from finite structured mathematical inputs.

No caller-supplied method, domain label, witness, or proof assertion is accepted.
Recognition is restricted to the explicit model grammar, not natural-language mathematics.
"""
import argparse
import hashlib
import json
from itertools import product,combinations
try:
    from . import separation as s, abelian, boolean, quadratic, local_structure, continuation
except ImportError:
    import separation as s, abelian, boolean, quadratic, local_structure, continuation

def require(ok,msg):s.require(ok,msg)

def chain_model(m):
    field=m["field"];require(field in ("Q","F2"),"unsupported homology coefficients")
    k=m["dimension"];require(type(k) is int and 1<=k<=5,"positive chain dimension 1..5")
    maximal=m["simplices"]
    require(isinstance(maximal,list) and 0<len(maximal)<=64,"simplices budget")
    faces=set()
    for f in maximal:
        require(isinstance(f,list) and 0<len(f)<=6 and all(type(v) is int for v in f) and f==sorted(set(f)),"canonical oriented simplex required")
        for j in range(1,len(f)+1):faces.update(combinations(f,j))
        require(len(faces)<=128,"face budget")
    def level(j):return sorted(f for f in faces if len(f)==j+1)
    low,mid,high=level(k-1),level(k),level(k+1)
    require(mid,"empty chain coordinates")
    def boundary(src,dst):
        ix={v:i for i,v in enumerate(dst)};cols=[]
        for f in src:
            c=[0]*len(dst)
            for j in range(len(f)):c[ix[f[:j]+f[j+1:]]]=(-1)**j
            cols.append(c)
        return cols
    down,up=boundary(mid,low),boundary(high,mid)
    ix={f:i for i,f in enumerate(mid)};b=[s.scalar(0,field)]*len(mid)
    require(isinstance(m["chain"],list),"chain terms required")
    for term in m["chain"]:
        f=tuple(term["simplex"]);require(all(type(v) is int for v in f) and f in ix,"unknown chain simplex")
        b[ix[f]]=s.scalar(b[ix[f]]+s.scalar(term["coefficient"],field),field)
    # Verify the chain-complex and cycle hypotheses on the actual coordinates.
    require(all(s.dot(c,[d[i] for d in down],field)==0 for c in up for i in range(len(low))),"boundary-square nonzero")
    residual=[s.dot(b,[c[i] for c in down],field) for i in range(len(low))]
    return field,up,b,mid,high,low,residual

def circuit_model(m):
    n=m["inputs"];k=m["and_budget"];t=m["truth_table"]
    require(type(n) is int and 1<=n<=4 and type(k) is int and k in (0,1),"supported budget: n<=4 and zero/one AND")
    N=1<<n
    require(len(t)==N and all(type(v) is int and v in (0,1) for v in t),"exact Boolean truth table")
    lin=[[int(bool(x&(1<<i))) for x in range(N)] for i in range(n)]
    base=[[1]*N]+lin
    # Every affine input to the single AND differs from a homogeneous
    # linear form by a constant; the resulting difference is affine.
    forms=[[((a&x).bit_count()%2) for x in range(N)] for a in range(N)]
    if k==0:return t,[("affine",base)]
    branches=[]
    for i,j in combinations(range(1,N),2):
        p=[a*b for a,b in zip(forms[i],forms[j])]
        branches.append((f"{i}:{j}",base+[p]))
    return t,[("affine",base)]+branches

def union_model(m):
    field=m["field"];require(field in ("Q","F2"),"unsupported field")
    families=m["alternatives"];require(isinstance(families,list) and 0<len(families)<=256,"alternative budget")
    return m["target"],[(str(i),a) for i,a in enumerate(families)],field

def union_certificate(b,branches,field):
    excluded=[]
    # Validate all branch inputs even if an early witness suffices.
    for _,a in branches:s.vectors(a,b,field)
    for name,a in branches:
        c=s.solve(a,b,field)
        if c["kind"]=="MEMBER":
            return {"kind":"MEMBER","branch":name,"witness":c}
        excluded.append({"branch":name,"witness":c})
    return {"kind":"SEPARATED","branches":excluded}

def verify_union(b,branches,field,c):
    by=dict(branches)
    for a in by.values():s.vectors(a,b,field)
    if c["kind"]=="MEMBER":
        return c["witness"]["kind"]=="MEMBER" and s.verify_span(by[c["branch"]],b,field,c["witness"])
    if c["kind"]=="SEPARATED":
        rows=c["branches"]
        return len(rows)==len(by) and {r["branch"] for r in rows}==set(by) and all(r["witness"]["kind"]=="SEPARATED" and s.verify_span(by[r["branch"]],b,field,r["witness"]) for r in rows)
    return False

def classify(m):
    """Select the only supported representation by its mathematical data fields."""
    keys=set(m)
    options=[
      ({"moduli","generators","target"},"integer_quotient"),
      ({"field","generators","target"},"field_span"),
      ({"vertices","target"},"convex_hull"),
      ({"field","alternatives","target"},"finite_span_union"),
      ({"field","simplices","dimension","chain"},"chain_boundary"),
      ({"inputs","and_budget","truth_table"},"boolean_affine_circuit"),
      ({"inputs","truth_table","terminal_budget"},"terminal_continuation_model"),
      ({"inputs","truth_table"},"quadratic_resource_model"),
      ({"inputs","gates","output"},"quadratic_resource_model"),
      ({"inputs","gates","output","varying","slices"},"parallel_slice_resource_model"),
      ({"inputs","gates","output","slice_budget"},"parallel_slice_resource_model")]
    found=[name for schema,name in options if keys==schema]
    return found[0] if len(found)==1 else None

def analyze(m,max_supports=20000):
    require(isinstance(m,dict),"structured model required")
    key=hashlib.sha256(json.dumps(m,sort_keys=True,separators=(",",":")).encode()).hexdigest()
    route=classify(m)
    if not route:return {"model_sha256":key,"status":"NO_SUPPORTED_REPRESENTATION","missing":["exact finite model and semantic bridge to original target"]}
    out={"model_sha256":key,"representation":route,"boundary":"EXACT_FINITE_MODEL_ONLY__NO_CERTIFICATION"}
    try:
        if route=="integer_quotient":
            out.update(method="M-ABELIAN-QUOTIENT-SEPARATION",certificate=abelian.certificate(m["moduli"],m["generators"],m["target"]))
        elif route=="field_span":
            f=m["field"];require(f in ("Q","F2"),"unsupported field")
            out.update(method="M-LINEAR-ANNIHILATOR",certificate=s.solve(m["generators"],m["target"],f))
        elif route=="convex_hull":
            out.update(method="M-CONVEX-SEPARATION",certificate=s.convex(m["vertices"],m["target"],max_supports))
        elif route=="chain_boundary":
            f,a,b,mid,high,low,r=chain_model(m)
            out.update(method="M-COHOMOLOGICAL-OBSTRUCTION",coordinates=[list(v) for v in mid],boundary_generators=[list(v) for v in high])
            if any(r):
                out.update(status="NOT_A_CYCLE",certificate={"kind":"NONCYCLE","boundary":list(map(str,r)),"coordinates":[list(v) for v in low]})
                require(verify(m,out),"noncycle certificate rejected")
                return out
            out["certificate"]=s.solve(a,b,f)
        elif route=="finite_span_union":
            b,branches,f=union_model(m)
            out.update(method="M-FINITE-UNION-EXCLUSION",certificate=union_certificate(b,branches,f))
        elif route=="terminal_continuation_model":
            require(type(m["terminal_budget"]) is int and m["terminal_budget"]*2==m["inputs"],"saturated budget n/2 required")
            out.update(method="M-SATURATED-TERMINAL-CONTINUATION",certificate=continuation.audit(m))
        elif route=="parallel_slice_resource_model":
            out.update(method="M-JOINT-SLICE-NONLINEAR-DIMENSION",certificate=local_structure.certificate(m))
        elif route=="quadratic_resource_model":
            out.update(method="M-QUADRATIC-EXACT-AND-COST",certificate=quadratic.certificate(m))
        else:
            out.update(method="M-BOOLEAN-POLAR-OBSTRUCTION",certificate=boolean.certificate(m))
        out["status"]=out["certificate"]["kind"]
        require(verify(m,out),"generated certificate rejected")
        return out
    except s.SearchBoundary as exc:
        return dict(out,status="SEARCH_BOUNDARY",missing=[str(exc)])

def verify(m,out):
    # Reconstruct every required premise from the input, not the claimed route.
    if out.get("model_sha256")!=hashlib.sha256(json.dumps(m,sort_keys=True,separators=(",",":")).encode()).hexdigest():return False
    route=classify(m)
    if route!=out.get("representation"):return False
    try:
        c=out["certificate"]
        methods={"integer_quotient":"M-ABELIAN-QUOTIENT-SEPARATION","field_span":"M-LINEAR-ANNIHILATOR","convex_hull":"M-CONVEX-SEPARATION","chain_boundary":"M-COHOMOLOGICAL-OBSTRUCTION","boolean_affine_circuit":"M-BOOLEAN-POLAR-OBSTRUCTION","finite_span_union":"M-FINITE-UNION-EXCLUSION","quadratic_resource_model":"M-QUADRATIC-EXACT-AND-COST","parallel_slice_resource_model":"M-JOINT-SLICE-NONLINEAR-DIMENSION","terminal_continuation_model":"M-SATURATED-TERMINAL-CONTINUATION"}
        if out.get("method")!=methods.get(route) or out.get("boundary")!="EXACT_FINITE_MODEL_ONLY__NO_CERTIFICATION":return False
        if out.get("status")!=("NOT_A_CYCLE" if c["kind"]=="NONCYCLE" else c["kind"]):return False
        if route=="integer_quotient":return abelian.verify(m["moduli"],m["generators"],m["target"],c)
        if route=="field_span":return s.verify_span(m["generators"],m["target"],m["field"],c)
        if route=="convex_hull":return s.verify_convex(m["vertices"],m["target"],c)
        if route=="chain_boundary":
            f,a,b,mid,high,low,r=chain_model(m)
            if out.get("coordinates")!=[list(v) for v in mid] or out.get("boundary_generators")!=[list(v) for v in high]:return False
            if any(r):return c=={"kind":"NONCYCLE","boundary":list(map(str,r)),"coordinates":[list(v) for v in low]}
            return s.verify_span(a,b,f,c)
        if route=="finite_span_union":
            b,branches,f=union_model(m);return verify_union(b,branches,f,c)
        if route=="boolean_affine_circuit":return boolean.verify(m,c)
        if route=="quadratic_resource_model":return quadratic.verify(m,c)
        if route=="parallel_slice_resource_model":return local_structure.verify(m,c)
        if route=="terminal_continuation_model":return type(m["terminal_budget"]) is int and 2*m["terminal_budget"]==m["inputs"] and continuation.verify(m,c)
    except (KeyError,TypeError,ValueError,ZeroDivisionError):return False
    return False

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("request");p.add_argument("--max-supports",type=int,default=20000);a=p.parse_args()
    with open(a.request) as f:m=json.load(f)
    print(json.dumps(analyze(m,a.max_supports),indent=2,sort_keys=True))
