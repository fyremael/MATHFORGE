import importlib.util
import json
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path

path=Path(__file__).resolve().parents[1]/"catalog/methods/query.py"
sys.path.insert(0,str(path.parent))
spec=importlib.util.spec_from_file_location("method_query",path)
q=importlib.util.module_from_spec(spec);spec.loader.exec_module(q)

class MethodCorpusTests(unittest.TestCase):
    def test_registry_and_example(self):
        self.assertEqual(len(q.registry()["methods"]),10)
        x=q.examples()
        self.assertEqual(x["nested_transfer"]["lift"],["3/16","3/16","3/8","1/4"])
        r=x["nested_transfer"]["query"]["routes"][0]
        self.assertEqual(r["status"],"CONDITIONAL_ROUTE")
        self.assertEqual(r["premises"][-1]["method"],"M-KL-COMPOSE")
        self.assertEqual(x["rank_only_obstruction"]["routes"][0]["status"],"CONDITIONAL_ROUTE")
        self.assertEqual(x["unresolved_gate_law"]["routes"][0]["status"],"NO_METHOD_OR_ASSUMPTION")
        self.assertEqual(x["incompatible_constraints"]["query"]["routes"][0]["status"],"BLOCKED_ROUTE")

    def test_projection_and_composition_exact(self):
        # Enumerate nonuniform reference laws with zeros and supported coarse targets.
        count=0
        for a in range(5):
            for b in range(5-a):
                for c in range(5-a-b):
                    p=[Q(a,4),Q(b,4),Q(c,4),Q(4-a-b-c,4)]
                    coarse=q.push(p,[0,0,0,1],2)
                    for k in range(5):
                        nu=[Q(k,4),Q(4-k,4)]
                        if any(v and not w for v,w in zip(nu,coarse)):continue
                        z=q.finite_case(p,[0,0,1,2],nu,second=[0,0,1])
                        self.assertEqual(q.push(z["lift"],[0,0,0,1],2),nu)
                        self.assertEqual(z["query"]["routes"][0]["status"],"CONDITIONAL_ROUTE")
                        count+=1
        # 35 reference laws: 16 boundary laws have one supported target,
        # 19 interior laws have five. Thus 16 + 19*5 = 111.
        self.assertEqual(count,111)

    def test_density_ratio_factorization(self):
        p=[Q(1,8),Q(3,8),Q(1,2),Q(0)]
        mu=[Q(1,4),Q(1,4),Q(1,2),Q(0)]
        pi=[0,0,1,1];nu=q.push(mu,pi,2);coarse=q.push(p,pi,2)
        lifted=q.lift(p,pi,nu)
        for i,v in enumerate(mu):
            if v:
                self.assertEqual(v/p[i],(nu[pi[i]]/coarse[pi[i]])*(v/lifted[i]))
        self.assertEqual(q.push(lifted,pi,2),nu)

    def test_closed_constraint_excludes_reference_lift(self):
        x=q.finite_case(["1/4"]*4,[0]*4,["1"],[(0,"1/2")])
        self.assertEqual(x["lift"],["1/4"]*4)
        self.assertEqual(x["query"]["routes"][0]["status"],"BLOCKED_ROUTE")
        # Feasibility of restriction does not imply reference lift admissibility.
        self.assertEqual(q.push(["1/2","1/6","1/6","1/6"],[0]*4,1),[Q(1)])
        self.assertEqual(q.push(["0","1/3","1/3","1/3"],[0]*4,1),[Q(1)])

    def test_joint_witness_required_and_scope(self):
        k="problem:one";other="problem:two"
        facts=[q.atom_fact("finite_kl_model",k,"a"),q.atom_fact("supported_target",k,"b"),
               q.atom_fact("separate_constraint_feasibility",k,"individual witnesses"),
               q.atom_fact("joint_reference_lift_admissible",other,"different problem")]
        r=q.query(["exact_kl_descent",k],facts)["routes"][0]
        self.assertEqual(r["missing"],[["joint_reference_lift_admissible",k]])
        self.assertEqual(r["status"],"MISSING_PREMISES")

    def test_negative_and_conflicting_hypotheses(self):
        f=q.atom_fact("finite_kl_model","problem:a","a")
        neg=dict(f,kind="NEGATED_ASSUMPTION")
        self.assertEqual(q.query(f["atom"],[neg])["routes"][0]["status"],"EXCLUDED_PREMISE")
        with self.assertRaises(ValueError):q.query(f["atom"],[f,neg])
        with self.assertRaises(ValueError):q.query(f["atom"],[dict(f,kind="CERTIFIED")])

    def test_invalid_input_fail_closed(self):
        for p,m,nu in [(["1"],[0],["0","1"]),(["1/3"],[0],["1"]),(["1"],[-1],["1"]),([1.0],[0],["1"])]:
            with self.assertRaises(ValueError):q.finite_case(p,m,nu)
        with self.assertRaises(ValueError):q.query(["exact_kl_descent","bound:a"],[])
        with self.assertRaises(ValueError):q.query(["invented_predicate","problem:a"],[])
        self.assertEqual(q.query(["exact_kl_descent","problem:a"],[],0)["routes"][0]["status"],"SEARCH_BOUNDARY")

    def test_rank_separator_integer(self):
        for n in range(1,7):
            N=1<<n
            S=[[(-1)**((x&y).bit_count()%2) for y in range(N)] for x in range(N)]
            self.assertTrue(all(sum(a*b for a,b in zip(S[x],S[z]))==(N if x==z else 0) for x in range(N) for z in range(N)))

if __name__=="__main__":unittest.main()
