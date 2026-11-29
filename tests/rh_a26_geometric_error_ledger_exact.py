from fractions import Fraction as F
from itertools import product
from random import Random

def check():
    rng=Random(20261129)
    ncase=0
    for K,h,g in product([F(0),F(1,3),F(1),F(2),F(7)], [F(1),F(3,2),F(10)], [F(1),F(4,3),F(15)]):
        for _ in range(240):
            y=200*(1+K)**2*h*g+rng.randrange(0,30)
            yD,yL=F(rng.randrange(1,20)),F(rng.randrange(1,20))
            nT,a=F(rng.randrange(1,11)),F(rng.randrange(1,51))
            M=F(rng.randrange(0,21)); k=max(M,F(1))+rng.randrange(0,10)
            b=a/max(M,F(1))*F(rng.randrange(0,5),4)
            bp=a/k*F(rng.randrange(0,5),4)
            L,La=[2*y*F(rng.randrange(0,5),4) for i in range(2)]
            B0,Nc=F(rng.randrange(0,50)),F(rng.randrange(0,50))
            A=nT*a; E=A*(1+M*M/k)+M*(B0+Nc); P=yD*yL*y*E
            sA=2*A*F(rng.randrange(0,5),4); lW=a*F(rng.randrange(0,5),4)
            lk=g*y*F(rng.randrange(0,5),4); lH=h*y*F(rng.randrange(0,5),4)
            dI=F(rng.randrange(0,5),2); et=K*y*A*F(rng.randrange(0,5),4)
            Xpp=a*F(rng.randrange(0,5),4)
            cD,cE,cH,cN,cS,c1,cL=[K*F(rng.randrange(0,5),4) for i in range(7)]
            T1=sA*cN*(La+M*M*La/k)
            T2a=cD*A*La; T2b=cD*M*(B0+Nc)*yD
            T3=M*cE*B0; T4=cS*A*La*(1+M/k)
            T5=lW; T6=cL*nT*M*b*yL
            T7=c1*T6+c1*nT*M*(a/k+bp)*cN*M*L+c1*Xpp+1
            U=cS*A*La*(2+M/k)+2*T3+cH*(A*La+M*B0)+sA*cN*lk+c1*M*B0+T7+b
            bounds=[4*K,2*K,K,K,4*K,1,K,5*K*K+K+1]
            assert all(z<=c*P for z,c in zip([T1,T2a,T2b,T3,T4,T5,T6,T7],bounds))
            assert U<=(5*K*K+13*K+2*K*g+2)*P
            total=sum([T1,T2a,T2b,T3,T4,T5,T6,T7])+dI*(4*lH*U+et)
            assert total<=y*y*P
            ncase+=1
    x=100000
    # Original source's weak-window model: m=nT=b=B0=Nc=1,
    # a=k=x, eps=eDiv=eLoss=1, cHH=10, etaBar=1, eBar=0.
    E=F(x)*(1+F(1,x))+2
    assert 200*4*11*2<=x
    assert x**10>x**5*E
    print('Exact rational core ledger cases',ncase)
    print('Weak-window witness: trace',x**10,'claimed ceiling',x**5*E)
if __name__=='__main__':check()
