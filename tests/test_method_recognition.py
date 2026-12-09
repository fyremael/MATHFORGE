import copy
import itertools
import random
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"catalog/methods"))
from recognize import analyze,verify,circuit_model,union_certificate,verify_union
from separation import solve,verify_span

class RecognitionTests(unittest.TestCase):
    def check(self,m,status):
        r=analyze(m);self.assertEqual(r["status"],status);self.assertTrue(verify(m,r));return r

    def test_structural_routing(self):
        self.check({"moduli":[12,8],"generators":[[2,0]],"target":[1,0]},"SEPARATED")
        self.check({"field":"Q","generators":[[1,2]],"target":[2,4]},"MEMBER")
        self.check({"field":"Q","generators":[[1,2]],"target":[2,3]},"SEPARATED")
        self.check({"field":"F2","generators":[[1,1]],"target":[0,1]},"SEPARATED")
        self.check({"vertices":[[0,0],[1,0],[0,1]],"target":["1/3","1/3"]},"MEMBER")
        r=self.check({"vertices":[[0,0],[1,0],[0,1]],"target":[1,1]},"SEPARATED")
        self.assertEqual(r["certificate"]["threshold"],"1/2")

    def test_linear_field_exhaustive(self):
        vs=list(itertools.product(range(2),repeat=3));count=0
        for a,b in itertools.product(vs,repeat=2):
            reachable={(0,0,0),a,b,tuple(x^y for x,y in zip(a,b))}
            for target in vs:
                c=solve([a,b],target,"F2")
                self.assertTrue(verify_span([a,b],target,"F2",c))
                self.assertEqual(c["kind"]=="MEMBER",target in reachable);count+=1
        self.assertEqual(count,512)

    def test_convex_degenerate_and_budget(self):
        for p,want in [([2,0],"MEMBER"),([3,0],"SEPARATED"),([1,1],"SEPARATED")]:
            self.check({"vertices":[[0,0],[1,0],[2,0],[2,0]],"target":p},want)
        m={"vertices":[[0,0],[1,0],[0,1]],"target":[1,1]}
        self.assertEqual(analyze(m,1)["status"],"SEARCH_BOUNDARY")
        # Outside convex hull but inside span: annihilation alone cannot solve it.
        self.check({"field":"Q","generators":m["vertices"],"target":m["target"]},"MEMBER")

    def test_topology(self):
        chain=[{"simplex":[0,1],"coefficient":1},{"simplex":[1,2],"coefficient":1},{"simplex":[0,2],"coefficient":-1}]
        for field in ("Q","F2"):
            m={"field":field,"simplices":[[0,1],[1,2],[0,2]],"dimension":1,"chain":chain}
            r=self.check(m,"SEPARATED")
            self.assertEqual(len(r["certificate"]["functional"]),3)
            self.check(dict(m,simplices=[[0,1,2]]),"MEMBER")
            self.check(dict(m,chain=chain[:1]),"NOT_A_CYCLE")
        # Boundary of tetrahedron, then fill its interior.
        m={"field":"Q","simplices":[[0,1,2],[0,1,3],[0,2,3],[1,2,3]],"dimension":2,
           "chain":[{"simplex":list(f),"coefficient":(-1)**i} for i,f in enumerate([(1,2,3),(0,2,3),(0,1,3),(0,1,2)])]}
        self.check(m,"SEPARATED");self.check(dict(m,simplices=[[0,1,2,3]]),"MEMBER")

    def test_all_three_bit_functions_one_and(self):
        # Independent truth-table enumeration of all affine functions and
        # every product of two affine functions followed by affine output.
        n=3;N=1<<n
        affine={sum((((a&x).bit_count()%2)^c)<<x for x in range(N)) for a in range(N) for c in range(2)}
        one={f^(a&b) for f,a,b in itertools.product(affine,repeat=3)}
        for t in range(1<<N):
            m={"inputs":n,"and_budget":1,"truth_table":[(t>>x)&1 for x in range(N)]}
            r=self.check(m,"MEMBER" if t in one else "SEPARATED")
            target,branches=circuit_model(m)
            c=union_certificate(target,branches,"F2")
            self.assertTrue(verify_union(target,branches,"F2",c))
            self.assertEqual(c["kind"],r["status"])
        self.assertEqual(len(one),128)
        print("all 256 three-input Boolean functions; one-AND class",len(one))

    def test_four_bit_two_independent_products(self):
        m={"inputs":4,"and_budget":1,"truth_table":[int(bool(x&1) and bool(x&2))^int(bool(x&4) and bool(x&8)) for x in range(16)]}
        r=self.check(m,"SEPARATED")
        self.assertEqual(r["certificate"],{"kind":"SEPARATED","obstruction":"POLAR_MINOR","indices":[0,1,2,3]})
        target,branches=circuit_model(m);c=union_certificate(target,branches,"F2")
        self.assertEqual(len(c["branches"]),106)
        self.assertTrue(verify_union(target,branches,"F2",c))
        bad=copy.deepcopy(c);bad["branches"].pop();self.assertFalse(verify_union(target,branches,"F2",bad))
        bad=copy.deepcopy(c);bad["branches"][0]["witness"]["functional"]=["0"]*16
        self.assertFalse(verify_union(target,branches,"F2",bad))
        bad=copy.deepcopy(r);bad["certificate"]["indices"]=[0,1,2,2];self.assertFalse(verify(m,bad))
        # Spectator inputs do not invalidate the same four-coordinate minor.
        m={"inputs":10,"and_budget":1,"truth_table":[m["truth_table"][x%16] for x in range(1024)]}
        self.assertEqual(self.check(m,"SEPARATED")["certificate"],r["certificate"])

    def test_compact_positive_and_degree_witness(self):
        self.check({"inputs":3,"and_budget":1,"truth_table":[int(x==7) for x in range(8)]},"SEPARATED")
        self.check({"inputs":2,"and_budget":0,"truth_table":[0,0,0,1]},"SEPARATED")
        rng=random.Random(720)
        for _ in range(100):
            n=rng.randrange(1,11);N=1<<n;u,v,w=[rng.randrange(N) for _ in range(3)];c=rng.randrange(2)
            b=lambda a,x:(a&x).bit_count()%2
            self.check({"inputs":n,"and_budget":1,"truth_table":[c^b(w,x)^(b(u,x)&b(v,x)) for x in range(N)]},"MEMBER")

    def test_union_is_not_span(self):
        # Two axes jointly span the plane, but their union omits (1,1).
        m={"field":"Q","alternatives":[[[1,0]],[[0,1]]],"target":[1,1]}
        r=self.check(m,"SEPARATED")
        self.assertEqual(len(r["certificate"]["branches"]),2)
        self.check({"field":"Q","generators":[[1,0],[0,1]],"target":[1,1]},"MEMBER")
        self.check(dict(m,target=[0,2]),"MEMBER")
        bad=copy.deepcopy(r);bad["certificate"]["branches"][1]=bad["certificate"]["branches"][0]
        self.assertFalse(verify(m,bad))

    def test_hostile_boundary(self):
        m={"field":"Q","generators":[[1,0]],"target":[0,1]};r=self.check(m,"SEPARATED")
        for k,v in [("status","MEMBER"),("method","M-CONVEX-SEPARATION"),("model_sha256","stale")]:
            self.assertFalse(verify(m,dict(r,**{k:v})))
        self.assertFalse(verify(dict(m,target=[1,0]),r))
        self.assertEqual(analyze(dict(m,method="guess"))["status"],"NO_SUPPORTED_REPRESENTATION")
        self.assertEqual(analyze({"statement":"an arbitrary conjecture"})["status"],"NO_SUPPORTED_REPRESENTATION")
        with self.assertRaises(ValueError):analyze({"inputs":11,"and_budget":1,"truth_table":[0]*2048})
        with self.assertRaises(ValueError):analyze({"field":"Q","generators":[[0.1]],"target":[1]})
        with self.assertRaises(ValueError):analyze({"field":"Z","generators":[[2]],"target":[1]})
