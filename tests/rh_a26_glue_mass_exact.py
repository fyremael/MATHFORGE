from fractions import Fraction as Q
from itertools import permutations, product
from math import gcd, prod

# Direct finite discriminant-module graph classification in cyclic models.
ncheck=0
for n in range(2,65):
    for a in range(n):
        if gcd(a,n)!=1:continue
        # Pairing on A: axx'/n; on B: -yy'/n.
        # Every graph of a map A->B is determined by image t of 1.
        good=[]
        for t in range(n):
            if gcd(t,n)!=1:continue
            if (a-t*t)%n:continue
            H={(x,t*x%n) for x in range(n)}
            # Orthogonal complement of H, tested against generator.
            perp={(x,y) for x,y in product(range(n),repeat=2) if (a*x-t*y)%n==0}
            assert H==perp
            assert sum(x==0 for x,y in H)==sum(y==0 for x,y in H)==1
            good.append(t)
        aut=[t for t in range(n) if gcd(t,n)==1 and (t*t-1)%n==0]
        if good:
            assert len(good)==len(aut)
            assert {t*good[0]%n for t in aut}==set(good)
        ncheck+=1
print('Discriminant graph/torsor cases:',ncheck)

# Orbit mass pushforward, including nontrivial stabilizers.
G=list(permutations(range(3)))
def act(g,x):return tuple(g[i] for i in x)
def orb_mass(X):
    X=set(X); out=Q(0)
    while X:
        x=min(X)
        orbit={act(g,x) for g in G}
        assert orbit<=X
        out+=Q(1,sum(act(g,x)==x for g in G))
        X-=orbit
    return out
count=0
for k in range(1,6):
    Y=set(product(range(3),repeat=k))
    # Equivariant fibres of different sizes according to equality pattern.
    X={y+(z,) for y in Y for z in range(3) if z not in y or len(set(y))==3}
    Ys=set(Y); expected=Q(0)
    while Ys:
        y=min(Ys); orbit={act(g,y) for g in G}
        expected+=Q(sum(x[:-1]==y for x in X),sum(act(g,y)==y for g in G))
        Ys-=orbit
    assert orb_mass(X)==expected
    count+=1
print('Nonfree orbit-mass pushforward cases:',count)
