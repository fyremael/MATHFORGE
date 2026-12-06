"""Exact formal-group series for 53a1; no external dependencies."""
from fractions import Fraction
N=40
def mul(a,b):
    return [sum(a[i]*b[n-i] for i in range(n+1)) for n in range(N)]
def add(*a): return [sum(x) for x in zip(*a)]
def scale(a,k): return [k*x for x in a]
def shift(a,k): return [0]*k+a[:N-k]
one=[1]+[0]*(N-1)
w=[0]*N
for n in range(3,N):
    w[n]=(n==3)+w[n-1]-w[n-2]+sum(w[i]*w[n-i] for i in range(1,n))
assert w==add(shift(one,3),shift(w,1),scale(shift(w,2),-1),mul(w,w))
D=add(one,scale(shift(one,1),-1),shift(one,2),scale(w,-2))
b=[1]+[0]*(N-1)
for n in range(1,N):
    b[n]=-sum(D[i]*b[n-i] for i in range(1,n+1))
assert mul(D,b)==one
twprime=[n*w[n] for n in range(N)]
assert mul(D,add(w,scale(twprime,-1)))==mul(w,add(shift(one,1),scale(one,-2),w))
expected=[1,1,5,13,13,45,45,173,429]
for k,e in enumerate(expected,1):
    modulus=2**k
    q=sum((Fraction(b[2*i]*2**i,2*i+1) for i in range(k)),Fraction(0))
    rational=q.numerator*pow(q.denominator,-1,modulus)%modulus
    modular=sum(b[2*i]*2**i*pow(2*i+1,-1,modulus) for i in range(k))%modulus
    assert rational==modular==e and modular%2==1
print("PASS: implicit curve equation, invariant differential, B residues",expected)
print("Scope: exact local logarithm arithmetic; no computation of Kato cohomology or source acceptance.")
