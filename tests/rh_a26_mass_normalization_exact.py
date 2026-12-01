from fractions import Fraction as F
from itertools import product
from random import Random
rng=Random(20261129)
def pos():return F(rng.randrange(1,100),rng.randrange(1,100))
for _ in range(10000):
    G,V,Vp,U,K,Kpp,S,Sp,g,degree,d,dp,pi= [pos() for i in range(13)]
    M=U*K*Kpp/(g*S*Sp)
    c=V/(d*S); cp=Vp/(dp*Sp)
    B=V*Vp/G; Dstar=degree*G/Kpp
    assert g/(c*cp)*B*(M/U)/(K*degree)==d*dp/Dstar
    rho=d/(pi*g)
    C,Z=pos(),pos()
    AA=B*C*M/(Z*K); n0=AA/rho
    IntN=Z/(U*C*degree)
    assert d/pi*n0*IntN/(c*cp)==d*dp/Dstar
print('Exact mass cancellation controls: 10000')
n=0
for m in range(2,13):
    for k in [m**4,m**4+1,m**4+19,2*m**4]:
        assert 32*k <= 2**(k-m)
        for f in [m**4,k]:
            assert F(4*f,2**(k-m))<=F(1,8)
            assert F(8*f,2**(k-m))<=F(1,4)
            n+=1
print('Exact rank threshold controls:',n)
for j in range(1001):
    X=F(j,4000)
    assert (1+4*X)*(1+2*X)<=1+8*X
    assert 1/(1-X)<=1+2*X
print('Exact density absorption controls: 1001')
