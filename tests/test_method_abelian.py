import itertools
import random
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"catalog/methods"))
from abelian import certificate,verify
from query import abelian_case

def closure(d,h):
    zero=tuple(0 for _ in d);seen={zero};todo=[zero]
    while todo:
        x=todo.pop()
        for g in h:
            y=tuple((u+v)%m for u,v,m in zip(x,g,d))
            if y not in seen:seen.add(y);todo.append(y)
    return seen

class AbelianTests(unittest.TestCase):
    def test_exhaustive_small_groups(self):
        count=0
        for d in ([2,2],[2,3],[3,4],[2,2,2],[1,3]):
            group=list(itertools.product(*(range(m) for m in d)))
            for h in [()]+[(x,) for x in group]+list(itertools.combinations_with_replacement(group,2)):
                H=closure(d,h)
                for x in group:
                    c=certificate(d,h,x)
                    self.assertTrue(verify(d,h,x,c))
                    self.assertEqual(c["kind"]=="MEMBER",x in H)
                    count+=1
        self.assertEqual(count, sum(n*(1+n+n*(n+1)//2) for n in (4,6,12,8,3)))
        print("exhaustive membership/separation cases:",count)

    def test_seeded_signed_presentations(self):
        rng=random.Random(20261208)
        for _ in range(150):
            n=rng.randrange(1,5);d=[rng.randrange(1,6) for _ in range(n)]
            h=[[rng.randrange(-15,16) for _ in d] for _ in range(rng.randrange(6))]
            x=[rng.randrange(-15,16) for _ in d]
            c=certificate(d,h,x)
            self.assertEqual(c["kind"]=="MEMBER",tuple(v%m for v,m in zip(x,d)) in closure(d,h))

    def test_large_moduli_and_hostile_certificates(self):
        d=[2**61,3**32];h=[[2,3]];x=[1,1]
        c=certificate(d,h,x)
        self.assertEqual(c["kind"],"SEPARATED")
        self.assertFalse(verify(d,h,x,dict(c,character=["0","0"])))
        self.assertFalse(verify(d,h,x,dict(c,target_phase="0")))
        self.assertFalse(verify(d,h,x,dict(c,character=["1/3","0"])))
        self.assertFalse(verify(d,h,[2,3],c))
        m=certificate(d,h,[2,3])
        self.assertFalse(verify(d,h,[1,1],m))
        self.assertFalse(verify(d,h,[2,3],dict(m,coefficients=[0,0,0])))

    def test_quotient_versus_power_map(self):
        # All scalar annihilating exponents in C2 x C2 are even, so also
        # annihilate the outside element. A character still separates.
        r=abelian_case([2,2],[[1,0]],[0,1])
        self.assertEqual(r["certificate"]["character"],["0","1/2"])
        self.assertEqual(r["query"]["routes"][0]["status"],"CONDITIONAL_ROUTE")
        r=abelian_case([2,2],[[1,0]],[1,0])
        self.assertEqual(r["query"]["routes"][0]["status"],"BLOCKED_ROUTE")

    def test_eisenstein_mod5_ray_witness(self):
        # Exact finite model from F003 review: omega²=-omega-1.
        def mul(x,y):
            a,b=x;c,d=y
            return ((a*c-b*d)%5,(a*d+b*c-b*d)%5)
        g=(2,1);powers=[(1,0)]
        for _ in range(23):powers.append(mul(powers[-1],g))
        self.assertEqual(len(set(powers)),24)
        self.assertEqual(mul(powers[-1],g),(1,0))
        units=[(1,0),(4,0),(0,1),(0,4),(1,1),(4,4)]
        exponents=sorted(powers.index(u) for u in units)
        self.assertEqual(exponents,list(range(0,24,4)))
        for k in range(24):
            c=certificate([24],[[4]],[k])
            self.assertEqual(c["kind"]=="MEMBER",k%4==0)
        c=certificate([24],[[4]],[1])
        self.assertEqual(c["character"],["1/4"])
        # Distinct four quotient classes; no claim about global Hecke bridge.
        self.assertEqual(len({k%4 for k in range(24)}),4)

    def test_invalid_coordinates(self):
        for args in [([0],[],[0]),([2],[[1,2]],[0]),([2],[],[0.0]),([True],[],[0])]:
            with self.assertRaises(ValueError):certificate(*args)
