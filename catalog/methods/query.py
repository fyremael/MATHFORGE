"""Bounded backward chaining over typed candidate contracts, not proof checking."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOUNDARY = "CONDITIONAL_CANDIDATE_ONLY"

def require(ok, why):
    if not ok:
        raise ValueError(why)

def registry():
    r = json.loads((HERE / "registry.json").read_text())
    require(r["schema"] == "GCL-METHOD-CONTRACTS/1", "schema")
    sources = {x["id"] for x in r["sources"]}
    require(len(sources) == len(r["sources"]), "duplicate source")
    ids = set()
    for m in r["methods"]:
        require(m["id"] not in ids and m["status"] == "ANALYTICAL_CANDIDATE", "method identity/status")
        ids.add(m["id"])
        require(set(m["sources"]) <= sources and m["sources"], "source binding")
        require(all(m[k] for k in ("transformation","preserved","lost","descent","failure","cost")), "contract gap")
        types = {}
        for a in [m["conclusion"]] + m["premises"]:
            check_atom(a, r["predicates"], ground=False)
            for v,t in zip(a[1:],r["predicates"][a[0]]):
                require(v.startswith("?"),"only variable templates supported")
                require(types.setdefault(v,t)==t,"inconsistent variable sort")
        require(set(types)<=set(m["conclusion"][1:]),"unbound premise variable")
    return r

def check_atom(a, predicates, ground=True):
    require(isinstance(a,(list,tuple)) and a and a[0] in predicates,"unknown predicate")
    require(len(a)==1+len(predicates[a[0]]) and all(isinstance(x,str) and x for x in a[1:]),"atom arity")
    if ground:
        require(all(v.startswith(t+":") and len(v)>len(t)+1 for v,t in zip(a[1:],predicates[a[0]])),"ground sort mismatch")

def query(goal, facts, depth=8):
    r=registry();pred=r["predicates"]
    check_atom(goal,pred)
    require(isinstance(depth,int) and 0<=depth<=16,"depth out of bounds")
    known={}
    excluded={}
    for f in facts:
        a=f["atom"];check_atom(a,pred)
        require(f["kind"] in {"ASSUMPTION","NEGATED_ASSUMPTION"} and isinstance(f["evidence"],str) and f["evidence"],"only explicit assumptions")
        require(tuple(a) not in known and tuple(a) not in excluded,"duplicate or conflicting assumption")
        (known if f["kind"]=="ASSUMPTION" else excluded)[tuple(a)]=f["evidence"]

    def search(a,left,stack):
        if a in excluded:
            return [{"status":"EXCLUDED_PREMISE","atom":list(a),"evidence":excluded[a],"missing":[],"blocked":[list(a)]}]
        if a in known:
            return [{"status":"ASSUMED","atom":list(a),"evidence":known[a],"missing":[]}]
        if a in stack or left==0:
            return [{"status":"SEARCH_BOUNDARY","atom":list(a),"missing":[list(a)]}]
        routes=[]
        for m in r["methods"]:
            c=m["conclusion"]
            if c[0]!=a[0]:continue
            sub={}
            for v,x in zip(c[1:],a[1:]):
                if v in sub and sub[v]!=x:break
                sub[v]=x
            else:
                children=[search(tuple([p[0]]+[sub[v] for v in p[1:]]),left-1,stack|{a}) for p in m["premises"]]
                # Alternatives are OR branches; premises in one branch are AND.
                for branch in product(*children):
                    missing=sorted({tuple(v) for b in branch for v in b["missing"]})
                    blocked=sorted({tuple(v) for b in branch for v in b.get("blocked",[])})
                    routes.append({"status":"BLOCKED_ROUTE" if blocked else "CONDITIONAL_ROUTE" if not missing else "MISSING_PREMISES","atom":list(a),"method":m["id"],"substitution":sub,"premises":list(branch),"missing":[list(v) for v in missing],"blocked":[list(v) for v in blocked]})
                    require(len(routes)<=128,"route enumeration limit")
        return routes or [{"status":"NO_METHOD_OR_ASSUMPTION","atom":list(a),"missing":[list(a)]}]
    return {"boundary":BOUNDARY,"goal":list(goal),"routes":search(tuple(goal),depth,set())}

def distribution(p):
    p=list(p)
    require(all(isinstance(x,(str,int,Q)) and not isinstance(x,bool) for x in p),"use exact rational values")
    p=list(map(Q,p))
    require(p and all(x>=0 for x in p) and sum(p)==1,"invalid probability")
    return p

def push(p, mapping, size):
    p=distribution(p)
    require(len(p)==len(mapping) and size>0 and all(type(i) is int and 0<=i<size for i in mapping),"bad statistic")
    q=[Q(0)]*size
    for x,i in zip(p,mapping):q[i]+=x
    return q

def lift(p,mapping,nu):
    p=distribution(p);nu=distribution(nu);q=push(p,mapping,len(nu))
    require(all(v==0 or w>0 for v,w in zip(nu,q)),"unsupported target")
    return [nu[i]*x/q[i] if q[i] else Q(0) for x,i in zip(p,mapping)]

def atom_fact(pred,key,evidence):
    return {"atom":[pred,key],"kind":"ASSUMPTION","evidence":evidence}

def finite_case(p, mapping, nu, constraints=(), second=None):
    # Constraints are cell-mass equalities on the same fine lift.
    p=distribution(p);nu=distribution(nu)
    require(all(isinstance(v,(str,int,Q)) and not isinstance(v,bool) for i,v in constraints),"use exact rational constraints")
    constraints=[(i,Q(v)) for i,v in constraints]
    require(all(type(i) is int and 0<=i<len(p) and 0<=v<=1 for i,v in constraints),"bad constraint")
    model={"p":list(map(str,p)),"mapping":mapping,"nu":list(map(str,nu)),"constraints":[[i,str(v)] for i,v in constraints],"second":second}
    key="problem:"+hashlib.sha256(json.dumps(model,sort_keys=True).encode()).hexdigest()
    facts=[]
    def add(a,why):facts.append(atom_fact(a,key,why))
    if second is None:
        fine=lift(p,mapping,nu)
        add("finite_kl_model","finite rational table")
        add("supported_target","exact support check")
        goal="exact_kl_descent"
        if all(fine[i]==v for i,v in constraints):add("joint_reference_lift_admissible","same exact rational lift satisfies all constraints")
        else:facts.append({"atom":["joint_reference_lift_admissible",key],"kind":"NEGATED_ASSUMPTION","evidence":"exact reference lift violates at least one stated equality"})
    else:
        q=push(p,mapping,len(second));middle=lift(q,second,nu)
        fine=lift(p,mapping,middle);direct=lift(p,[second[i] for i in mapping],nu)
        require(fine==direct,"nested lift mismatch")
        for a in ["finite_kl_model","supported_target","finite_nested_reference_model","nested_descent_problem"]:add(a,"exact nested rational table")
        if all(fine[i]==v for i,v in constraints):add("stage_lifts_jointly_admissible","same nested lift meets all stated fine constraints; no other middle constraints")
        else:facts.append({"atom":["stage_lifts_jointly_admissible",key],"kind":"NEGATED_ASSUMPTION","evidence":"exact composite lift violates at least one stated equality"})
        goal="exact_nested_kl_descent"
    return {"model":model,"lift":list(map(str,fine)),"facts":facts,"query":query([goal,key],facts)}

def abelian_case(moduli,generators,target):
    try:
        from .abelian import certificate, verify
    except ImportError:
        from abelian import certificate, verify
    model={"moduli":moduli,"generators":generators,"target":target}
    key="group_problem:"+hashlib.sha256(json.dumps(model,sort_keys=True).encode()).hexdigest()
    c=certificate(moduli,generators,target)
    require(verify(moduli,generators,target,c),"certificate verification failed")
    facts=[atom_fact("finite_abelian_coordinates",key,"explicit finite product of cyclic groups"),
           atom_fact("exact_group_presentation",key,"integer lattice defined by the supplied presentation")]
    if c["kind"]=="SEPARATED":
        facts.append(atom_fact("annihilating_separating_character",key,"verified rational character annihilates every relation and generator, separates target"))
    else:
        facts.append({"atom":["annihilating_separating_character",key],"kind":"NEGATED_ASSUMPTION","evidence":"verified integer membership certificate excludes separating character"})
    return {"model":model,"certificate":c,"facts":facts,"query":query(["subgroup_nonmembership",key],facts)}

def examples():
    p=["1/8","1/8","1/4","1/2"]
    yes=finite_case(p,[0,0,1,2],["3/4","1/4"],[(0,"3/16")],second=[0,0,1])
    no=finite_case(["1/4"]*4,[0]*4,["1"],[(0,"1/2"),(0,"0")])
    b="bound:rank-only"
    facts=[atom_fact(k,b,"explicit model hypothesis") for k in ("monotone_rank_only_bound","universally_sound_and_lower_bound","balanced_boolean_split")]
    return {"nested_transfer":yes,"incompatible_constraints":no,
            "rank_only_obstruction":query(["rank_only_ceiling_linear",b],facts),
            "unresolved_gate_law":query(["target_sensitive_gate_law",b],facts)}

if __name__=="__main__":
    p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True)
    g.add_argument("--examples",action="store_true");g.add_argument("--request",type=Path);g.add_argument("--finite-request",type=Path);g.add_argument("--abelian-request",type=Path);g.add_argument("--recognize-request",type=Path)
    a=p.parse_args()
    if a.examples:out=examples()
    elif a.recognize_request:
        try:
            from .recognize import analyze
        except ImportError:
            from recognize import analyze
        out=analyze(json.loads(a.recognize_request.read_text()))
    elif a.abelian_request:
        v=json.loads(a.abelian_request.read_text());out=abelian_case(v["moduli"],v["generators"],v["target"])
    elif a.finite_request:
        v=json.loads(a.finite_request.read_text());out=finite_case(v["p"],v["mapping"],v["nu"],v.get("constraints",[]),v.get("second"))
    else:
        v=json.loads(a.request.read_text());out=query(v["goal"],v["facts"],v.get("depth",8))
    print(json.dumps(out,indent=2,sort_keys=True))
