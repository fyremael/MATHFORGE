import copy
import collections
import random
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"catalog/methods"))
import continuation as c
from recognize import analyze,verify

def model(n,monomials):
    return {"inputs":n,"terminal_budget":n//2,"truth_table":[sum(x&m==m for m in monomials)%2 for x in range(1<<n)]}

class ContinuationTests(unittest.TestCase):
    def check(self,m,status):
        r=analyze(m);self.assertEqual(r["status"],status);self.assertTrue(verify(m,r));return r

    def test_two_cubics(self):
        r=self.check(model(6,[7,56]),"SATURATION_EXCLUDED")["certificate"]
        self.assertEqual(r["lower_and"],4)
        self.assertEqual(collections.Counter(z["reason"] for z in r["planes"]),{"SECOND_NOT_ONE":651})

    def test_joint_obligation_strictly_stronger(self):
        m=model(6,[7,56,9]);r=self.check(m,"SATURATION_EXCLUDED")["certificate"]
        self.assertEqual(r["lower_and"],4)
        self.assertEqual(collections.Counter(z["reason"] for z in r["planes"]),{"SECOND_NOT_ONE":635,"JOINT_OUTPUT_RANK":16})
        for x,y in enumerate(m["truth_table"]):
            a,b,c0,d,e,f=[x>>i&1 for i in range(6)]
            self.assertEqual(y,(a&((b&c0)^d))^(d&(e&f)))

    def test_positive_and_unsaturated(self):
        self.check(model(2,[3]),"SATURATION_OPEN")
        self.check(model(4,[3,12]),"SATURATION_OPEN")
        self.check(model(6,[3,12,48]),"SATURATION_OPEN")
        self.check(model(6,[7]),"UNSATURATED")

    def test_seeded_saturated_circuits(self):
        rng=random.Random(732);full=0
        for n in (4,6):
            for _ in range(80):
                k=n//2
                # Invertible input coordinate change by elementary row operations.
                forms=[1<<i for i in range(n)]
                for _ in range(20):
                    i,j=rng.sample(range(n),2);forms[i]^=forms[j]
                coeff=[(rng.randrange(1<<i),rng.randrange(1<<i),rng.randrange(2),rng.randrange(2)) for i in range(k)]
                affine=rng.randrange(1<<n);use=rng.randrange(1<<(k-1))|(1<<(k-1))
                table=[]
                for x in range(1<<n):
                    z=0
                    for i,(a,b,u,v) in enumerate(coeff):
                        l=(forms[2*i]&x).bit_count()%2^(a&z).bit_count()%2^u
                        r=(forms[2*i+1]&x).bit_count()%2^(b&z).bit_count()%2^v
                        z|=(l&r)<<i
                    table.append((use&z).bit_count()%2^(affine&x).bit_count()%2)
                m={"inputs":n,"terminal_budget":k,"truth_table":table};r=analyze(m)
                self.assertTrue(verify(m,r));self.assertNotEqual(r["status"],"SATURATION_EXCLUDED")
                full+=r["status"]=="SATURATION_OPEN"
        self.assertGreater(full,50)

    def test_hostile(self):
        m=model(6,[7,56,9]);r=self.check(m,"SATURATION_EXCLUDED")
        for key,val in [("dimension",5),("lower_and",5),("planes",[]),("survivors",[[1,2]])]:
            z=copy.deepcopy(r);z["certificate"][key]=val;self.assertFalse(verify(m,z))
        z=copy.deepcopy(r);z["certificate"]["planes"][0]=z["certificate"]["planes"][1];self.assertFalse(verify(m,z))
        z=copy.deepcopy(r);rec=next(v for v in z["certificate"]["planes"] if v["reason"]=="JOINT_OUTPUT_RANK");rec["joint_span_rank"]=2;self.assertFalse(verify(m,z))
        z=copy.deepcopy(r);rec=next(v for v in z["certificate"]["planes"] if v["reason"]=="JOINT_OUTPUT_RANK");rec["complement"]=[1]*4;self.assertFalse(verify(m,z))
        self.assertFalse(verify(model(6,[7,56]),r))
        with self.assertRaises(ValueError):analyze(dict(m,terminal_budget=4))

    def test_full_terminal_span_obstruction(self):
        p=[3,6,7,9,11];q=[3,5,7,9,10,11,15]
        table=[]
        for x in range(64):
            y=x>>2;a=x&1;b=(x>>1)&1
            P=sum(y&m==m for m in p)%2;Q=sum(y&m==m for m in q)%2
            table.append((a&b)^(a&P)^(b&Q)^(P&Q))
        r=self.check({"inputs":6,"terminal_budget":3,"truth_table":table},"SATURATION_EXCLUDED")["certificate"]
        self.assertEqual(collections.Counter(z["reason"] for z in r["planes"]),{"SECOND_NOT_ONE":650,"NO_FIRST_GATE_IN_SATURATED_OUTPUT_SPAN":1})
        self.assertEqual(r["lower_and"],4)

    def test_joint_span_without_first_gate(self):
        # Two independent cubic classes; their entire span has no nonzero quadratic.
        ts=[[int(x&7==7) for x in range(16)],[int(x&14==14) for x in range(16)]]
        b=c.output_span(ts,4)
        self.assertEqual(len(b),2);self.assertFalse(c.span_contains_first_gate(b,4))
