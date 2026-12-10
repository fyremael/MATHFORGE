import copy
import random
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"catalog/methods"))
import quadratic as q
from recognize import analyze,verify

def evaluate(m,x):
    n,g,out=q.parse(m);a=[x>>i&1 for i in range(n)]
    for z in g:
        op=z["op"]
        if op=="const":v=z["value"]
        elif op=="not":v=1^a[z["args"][0]]
        else:
            u,v=(a[i] for i in z["args"])
            v=u^v if op=="xor" else u&v
        a.append(v)
    return a[out]

def gate(op,*args):return {"op":op,"args":list(args)}

class QuadraticTests(unittest.TestCase):
    def check(self,m,want=None):
        c=analyze(m);self.assertTrue(verify(m,c))
        if want is not None:self.assertEqual(c["certificate"]["minimum_and"],want)
        return c

    def test_hidden_degree_cancellation(self):
        # (x0*x1)*x2 + x0*(x1*x2) cancels. x0*x1+x2*x3 remains.
        m={"inputs":4,"gates":[gate("and",0,1),gate("and",4,2),gate("and",1,2),
            gate("and",0,6),gate("xor",5,7),gate("and",2,3),gate("xor",4,9),gate("xor",8,10)],"output":11}
        c=self.check(m,2)["certificate"]
        self.assertEqual(c["supplied_and_count"],5)
        self.assertEqual(c["anf"],[3,12])
        self.assertEqual([evaluate(m,x) for x in range(16)],[((x&3)==3)^((x&12)==12) for x in range(16)])

    def test_all_quadratic_four_variables(self):
        masks=[i for i in range(16) if i.bit_count()<=2]
        rank_counts={}
        for k in range(1<<len(masks)):
            p=[m for i,m in enumerate(masks) if k>>i&1]
            t=[sum((x&m)==m for m in p)%2 for x in range(16)]
            c=self.check({"inputs":4,"truth_table":t})["certificate"]
            self.assertEqual(c["anf"],p)
            w=c["circuit"]
            vals=[w["constant"]^((w["linear"]&x).bit_count()%2)^(sum(((u&x).bit_count()%2)*((v&x).bit_count()%2) for u,v in w["products"])%2) for x in range(16)]
            self.assertEqual(vals,t)
            rank_counts[c["rank"]]=rank_counts.get(c["rank"],0)+1
        self.assertEqual(rank_counts,{0:32,2:1120,4:896})

    def test_large_sparse_family(self):
        n=64;g=[gate("and",i,i+1) for i in range(0,n,2)]
        out=n
        for j in range(1,n//2):
            g.append(gate("xor",out,n+j));out=n+len(g)-1
        c=self.check({"inputs":n,"gates":g,"output":out},32)["certificate"]
        self.assertEqual(c["rank"],64)
        self.assertEqual(len(c["anf"]),32)

    def test_seeded_dags_against_direct_semantics(self):
        rng=random.Random(725)
        for _ in range(150):
            n=rng.randint(1,6);g=[]
            for i in range(20):
                op=rng.choice(["xor","and","not","const"])
                g.append({"op":"const","value":rng.randrange(2)} if op=="const" else gate(op,*[rng.randrange(n+i) for _ in range(1 if op=="not" else 2)]))
            m={"inputs":n,"gates":g,"output":n+len(g)-1}
            c=self.check(m)["certificate"]
            t=[evaluate(m,x) for x in range(1<<n)]
            ref=self.check({"inputs":n,"truth_table":t})["certificate"]
            self.assertEqual(c["anf"],ref["anf"])
            self.assertEqual(c["kind"],ref["kind"])
            if c["kind"]=="EXACT_MINIMUM":self.assertEqual(c["minimum_and"],ref["minimum_and"])

    def test_higher_degree_and_invalid_model(self):
        m={"inputs":3,"gates":[gate("and",0,1),gate("and",3,2)],"output":4}
        c=self.check(m);self.assertEqual(c["status"],"MISSING_PREMISES")
        self.assertEqual(c["certificate"]["higher_degree_witness"],7)
        self.assertNotIn("minimum_and",c["certificate"])
        with self.assertRaises(ValueError):analyze(dict(m,output=5))
        with self.assertRaises(ValueError):analyze(dict(m,gates=[gate("and",0,3)]))

    def test_forged_certificates(self):
        m={"inputs":4,"gates":[gate("and",0,1),gate("and",2,3),gate("xor",4,5)],"output":6}
        r=self.check(m,2)
        for key,val in [("anf",[3]),("rank",2),("minimum_and",1),("polar_rows",[0]*4),("degree",1)]:
            bad=copy.deepcopy(r);bad["certificate"][key]=val;self.assertFalse(verify(m,bad))
        bad=copy.deepcopy(r);bad["certificate"]["circuit"]["products"][0]=[1,1];self.assertFalse(verify(m,bad))
        self.assertFalse(verify(dict(m,output=4),r))

    def test_budget_boundary(self):
        # Product of 14 affine factors has 16384 surviving monomials.
        n=14;g=[gate("not",i) for i in range(n)];out=n
        for j in range(1,n):
            g.append(gate("and",out,n+j));out=n+len(g)-1
        r=analyze({"inputs":n,"gates":g,"output":out})
        self.assertEqual(r["status"],"SEARCH_BOUNDARY")
        self.assertNotIn("certificate",r)
