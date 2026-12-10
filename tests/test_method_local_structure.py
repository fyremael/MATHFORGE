import copy
import random
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"catalog/methods"))
import local_structure as l
import quadratic as q
from recognize import analyze,verify

def gate(op,*args):return {"op":op,"args":list(args)}

def mux(bits,nuisance=False):
    m=1<<bits;n=bits+int(nuisance)+2*m;off=bits+int(nuisance);g=[]
    def add(op,*a):
        g.append(gate(op,*a));return n+len(g)-1
    layer=[add("and",off+2*i,off+2*i+1) for i in range(m)]
    for i in range(bits):
        layer=[add("xor",a,add("and",i,add("xor",a,b))) for a,b in zip(layer[::2],layer[1::2])]
    out=layer[0]
    if nuisance:
        terms=[add("not",off+i) for i in range(14)]
        p=terms[0]
        for x in terms[1:]:p=add("and",p,x)
        out=add("xor",out,add("and",bits,p))
    return {"inputs":n,"gates":g,"output":out}

def from_anf(n,p):
    g=[]
    def add(op,*a):
        g.append(gate(op,*a));return n+len(g)-1
    wires=[]
    for t in p:
        if t==0:g.append({"op":"const","value":1});wires.append(n+len(g)-1);continue
        ix=[i for i in range(n) if t>>i&1];v=ix[0]
        for i in ix[1:]:v=add("and",v,i)
        wires.append(v)
    if not wires:g.append({"op":"const","value":0});wires=[n+len(g)-1]
    out=wires[0]
    for v in wires[1:]:out=add("xor",out,v)
    return {"inputs":n,"gates":g,"output":out}

class LocalTests(unittest.TestCase):
    def check(self,m,want):
        r=analyze(m);self.assertEqual(r["certificate"]["lower_and"],want);self.assertTrue(verify(m,r));return r["certificate"]

    def test_affine_slices_require_joint_anchor(self):
        m=from_anf(2,[3]);c=self.check(dict(m,varying=[1],slices=[0,1]),1)
        self.assertEqual([s["directions"] for s in c["slices"]],[[],[]])
        self.assertEqual(c["joint_rank"],1)
        self.assertEqual(c["shift_rank"],1)
        self.check(dict(m,varying=[1],slices=[0]),0)

    def test_addressed_products_automatic(self):
        m=mux(5);c=self.check(dict(m,slice_budget=32),35)
        self.assertEqual(c["varying"],list(range(5,69)))
        self.assertEqual(c["joint_rank"],64)
        self.assertEqual(c["shift_rank"],5)
        self.assertEqual(c["nonlinear_dimension_lower"],69)
        self.assertEqual(len(c["slices"]),32)
        self.assertTrue(all(len(s["directions"])==2 for s in c["slices"]))
        self.check(dict(m,varying=list(range(5,69)),slices=list(range(8))),10)

    def test_global_expansion_boundary_local_success(self):
        m=mux(5,True)
        self.assertEqual(analyze(m)["status"],"SEARCH_BOUNDARY")
        c=self.check(dict(m,varying=list(range(6,70)),slices=list(range(32))),35)
        self.assertEqual(c["joint_rank"],64)
        self.assertEqual(c["shift_rank"],5)
        self.assertEqual(c["nonlinear_dimension_lower"],69)
        self.assertEqual(c["skipped"],[])

    def test_all_three_input_functions_projection(self):
        for k in range(256):
            t=[k>>x&1 for x in range(8)]
            p=[i for i,v in enumerate(l.boolean.anf(t,3)) if v]
            m=from_anf(3,p)
            c=l.certificate(dict(m,varying=[0,2],slices=[0,2]))
            s=l.support(t,True)
            proj=[(x&1)|((x>>1)&2) for x in s]
            rank=len(l.basis(x^proj[0] for x in proj))
            self.assertEqual(c["joint_rank"],rank)
            self.assertTrue(l.verify(dict(m,varying=[0,2],slices=[0,2]),c))
            self.assertLessEqual(c["lower_and"],c["supplied_and_count"])
            self.assertLessEqual(c["nonlinear_dimension_lower"],len(l.basis(x^s[0] for x in s)))

    def test_quadratic_phase_against_walsh(self):
        rng=random.Random(729)
        for _ in range(100):
            n=6;p=[i for i in range(1<<n) if i.bit_count()<=2 and rng.randrange(2)]
            t=[sum(x&m==m for m in p)%2 for x in range(1<<n)]
            rows=q.rows(n,p);pairs=q.decompose(rows);anchor=sum(x for x in p if x.bit_count()==1)
            for u,v in pairs:anchor^=u&v
            b=l.basis(rows);expected={anchor}
            for v in b:expected|={x^v for x in expected}
            self.assertEqual(expected,set(l.support(t,True)))

    def test_nonquadratic_and_missing_observations(self):
        m=from_anf(12,[7])
        c=self.check(dict(m,varying=list(range(12)),slices=[0]),None)
        self.assertEqual(c["kind"],"SEARCH_BOUNDARY")
        self.assertEqual(c["skipped"][0]["reason"],"large nonquadratic slice")
        c=self.check(dict(m,varying=[0,1,2],slices=[0]),2)
        self.assertEqual(c["joint_rank"],3)

    def test_repeated_and_incompatible_direction_spaces(self):
        # Repeated observations of the same dependence must not inflate the bound.
        m=from_anf(5,[3])
        self.check(dict(m,varying=[0,1],slices=list(range(0,32,4))),1)
        # f=(x0+x2)(x1+x3) needs one AND. The restrictions to disjoint
        # coordinate planes each look rank two. Adding their embedded ranks
        # across distinct direction spaces would incorrectly assert two ANDs.
        m={"inputs":4,"gates":[gate("xor",0,2),gate("xor",1,3),gate("and",4,5)],"output":6}
        self.check(dict(m,varying=[0,1],slices=[0]),1)
        self.check(dict(m,varying=[2,3],slices=[0]),1)
        self.check(dict(m,slice_budget=1),1)

    def test_forbidden_shifts_are_not_a_subspace(self):
        m=mux(3)
        c=self.check(dict(m,varying=list(range(3,19)),slices=[0,1,2,4]),5)
        self.assertEqual(c["joint_rank"],8)
        self.assertEqual(len(c["forbidden_shifts"]),6)
        self.assertEqual(len(l.basis(r["shift"] for r in c["forbidden_shifts"])),3)
        self.assertEqual(c["shift_rank"],2)

    def test_hostile_receipts(self):
        m=dict(mux(2),varying=list(range(2,10)),slices=[0,1,2,3])
        r=analyze(m);self.assertTrue(verify(m,r))
        for k,v in [("joint_rank",9),("lower_and",999),("joint_basis",[]),("slices",[]),("shift_rank",99),("shift_basis",[]),("forbidden_shifts",[])]:
            bad=copy.deepcopy(r);bad["certificate"][k]=v;self.assertFalse(verify(m,bad))
        self.assertFalse(verify(dict(m,slices=[0,1]),r))
        with self.assertRaises(ValueError):analyze(dict(m,slices=[0,4]))
        with self.assertRaises(ValueError):analyze(dict(m,varying=[2,2]))
