"""Acquire a squarefree Boolean representation and certify exact quadratic AND cost."""
from itertools import combinations
try:
    from . import boolean, separation
except ImportError:
    import boolean, separation

MAX_TERMS=8192
MAX_PRODUCTS=1000000
MAX_INPUTS=128
MAX_GATES=256

def require(ok,msg):
    if not ok:raise ValueError(msg)

def bounded(p):
    if len(p)>MAX_TERMS:raise separation.SearchBoundary("squarefree monomial budget")
    return p

def parse(m):
    n=m["inputs"];g=m["gates"];out=m["output"]
    require(type(n) is int and 1<=n<=MAX_INPUTS,"input dimension 1..128")
    require(isinstance(g,list) and len(g)<=MAX_GATES,"gate count <=256")
    require(type(out) is int and 0<=out<n+len(g),"invalid output reference")
    for i,z in enumerate(g):
        require(isinstance(z,dict),"gate object")
        op=z.get("op")
        if op=="const":
            require(set(z)=={"op","value"} and type(z["value"]) is int and z["value"] in (0,1),"constant gate")
        else:
            require(op in ("xor","and","not") and set(z)=={"op","args"},"supported gate operation")
            a=z["args"];require(isinstance(a,list) and len(a)==(1 if op=="not" else 2) and all(type(x) is int and 0<=x<n+i for x in a),"topological gate references")
    return n,g,out

def acquire(m):
    if "truth_table" in m:
        n,t=m["inputs"],m["truth_table"]
        require(type(n) is int and 1<=n<=10 and isinstance(t,list) and len(t)==1<<n and all(type(x) is int and x in (0,1) for x in t),"exact truth table, n<=10")
        return n,{i for i,v in enumerate(boolean.anf(t,n)) if v},None
    n,g,out=parse(m);values=[{1<<i} for i in range(n)];products=0
    for z in g:
        op=z["op"]
        if op=="const":p={0} if z["value"] else set()
        elif op=="not":p=values[z["args"][0]]^{0}
        else:
            a,b=(values[i] for i in z["args"])
            if op=="xor":p=a^b
            else:
                products+=len(a)*len(b)
                if products>MAX_PRODUCTS:raise separation.SearchBoundary("squarefree product budget")
                p=set()
                for x in a:
                    for y in b:
                        k=x|y
                        if k in p:p.remove(k)
                        else:p.add(k)
                # Intermediate products are capped by cumulative pair budget.
        values.append(bounded(p))
    return n,values[out],sum(z["op"]=="and" for z in g)

def replay(m):
    """Verifier uses sets of variable indices instead of integer-mask OR."""
    if "truth_table" in m:
        n,t=m["inputs"],m["truth_table"]
        require(type(n) is int and 1<=n<=10 and isinstance(t,list) and len(t)==1<<n and all(type(x) is int and x in (0,1) for x in t),"exact truth table")
        return n,{frozenset(i for i in range(n) if mask>>i&1) for mask in range(1<<n) if boolean.coefficient(t,mask)},None
    n,g,out=parse(m);zero=frozenset();v=[{frozenset([i])} for i in range(n)];products=0
    for z in g:
        op=z["op"]
        if op=="const":p={zero} if z["value"] else set()
        elif op=="not":p=v[z["args"][0]]^{zero}
        else:
            a,b=(v[i] for i in z["args"])
            if op=="xor":p=a^b
            else:
                products+=len(a)*len(b)
                if products>MAX_PRODUCTS:raise separation.SearchBoundary("squarefree product budget")
                p=set()
                for x in a:
                    for y in b:
                        u=x.union(y);p.symmetric_difference_update({u})
        v.append(bounded(p))
    return n,v[out],sum(z["op"]=="and" for z in g)

def rows(n,p):
    a=[0]*n
    for t in p:
        if t.bit_count()==2:
            i=(t&-t).bit_length()-1;j=(t^(1<<i)).bit_length()-1
            a[i]^=1<<j;a[j]^=1<<i
    return a

def decompose(a):
    a=a[:];pairs=[]
    while any(a):
        i=next(i for i,x in enumerate(a) if x)
        j=(a[i]&-a[i]).bit_length()-1
        u,v=a[i],a[j];pairs.append([u,v])
        a=[x^(v if u>>k&1 else 0)^(u if v>>k&1 else 0) for k,x in enumerate(a)]
    return pairs

def certificate(m):
    n,p,cost=acquire(m);degree=max((x.bit_count() for x in p),default=0)
    c={"kind":"EXACT_MINIMUM" if degree<=2 else "MISSING_PREMISES",
       "anf":sorted(p),"degree":degree,"supplied_and_count":cost}
    if degree>2:
        c["higher_degree_witness"]=min(x for x in p if x.bit_count()>2)
        c["missing"]=["quadratic target hypothesis is false; a different resource law is required"]
        return c
    a=rows(n,p);pairs=decompose(a)
    w=sum(x for x in p if x.bit_count()==1)
    for u,v in pairs:w^=u&v
    c.update(polar_rows=a,rank=2*len(pairs),minimum_and=len(pairs),
             circuit={"constant":int(0 in p),"linear":w,"products":pairs})
    return c

def rank(a,n):
    a=a[:];k=0
    for i in range(n):
        j=next((j for j in range(k,len(a)) if a[j]>>i&1),None)
        if j is None:continue
        a[k],a[j]=a[j],a[k]
        for j in range(k+1,len(a)):
            if a[j]>>i&1:a[j]^=a[k]
        k+=1
    return k

def verify(m,c):
    try:
        n,p,cost=replay(m);masks=sorted(sum(1<<i for i in x) for x in p)
        degree=max((len(x) for x in p),default=0)
        if c["anf"]!=masks or c["degree"]!=degree or c["supplied_and_count"]!=cost:return False
        if degree>2:
            return c=={"kind":"MISSING_PREMISES","anf":masks,"degree":degree,"supplied_and_count":cost,
                       "higher_degree_witness":min(x for x in masks if x.bit_count()>2),"missing":["quadratic target hypothesis is false; a different resource law is required"]}
        if c["kind"]!="EXACT_MINIMUM":return False
        a=[sum(1<<j for j in range(n) if i!=j and frozenset([i,j]) in p) for i in range(n)]
        r=rank(a,n)
        if c["polar_rows"]!=a or c["rank"]!=r or r%2 or c["minimum_and"]!=r//2:return False
        w=c["circuit"];z,l,ps=w["constant"],w["linear"],w["products"]
        if type(z) is not int or z not in (0,1) or type(l) is not int or not 0<=l<1<<n or len(ps)!=r//2:return False
        result={frozenset()} if z else set()
        result.update(frozenset([i]) for i in range(n) if l>>i&1)
        for u,v in ps:
            if any(type(x) is not int or not 0<x<1<<n for x in (u,v)):return False
            for i in range(n):
                if u>>i&1:
                    for j in range(n):
                        if v>>j&1:result.symmetric_difference_update({frozenset([i,j])})
        return result==p and (cost is None or r//2<=cost)
    except (KeyError,TypeError,ValueError,IndexError,separation.SearchBoundary):return False
