from fractions import Fraction as F
from itertools import product
def check():
    n=0
    for s0,a0,t0,h0,h1 in product(range(1,21),range(6),range(21),range(4),range(4)):
        s=F(s0,400); a=s*F(a0,10); t=F(t0,40)
        eta0=-1+(1+s/2)*F(h0,3); eta1=-1+(1+s/2)*F(h1,3)
        A=(1+eta1)*(1+eta0+(1+a)**2*s)
        B=(1+5*s)*(1-a)**2
        C=(1+5*s+3*t)*(1-a-t*t-t*a)**2
        assert 0<=A<=B<=C and 1-a-t*t-t*a>0
        n+=1
    print("Exact trace-ratio scalar controls",n)
    n=0
    for u,tau in product(range(7),range(8)):
        for xs in product(range(-3,u+1),repeat=4):
            if sum(xs)<0:continue
            # s=0, all slopes <=u, mean >=0
            bad=sum(z<-tau for z in xs)
            bound=4*F(u,u+tau) if u+tau else 0
            assert bad<=bound
            n+=1
    print("Exact slope threshold controls",n)
    n=0
    for f,T in product(range(1,41),range(3,81)):
        d=1-(1-F(1,T-1))**f
        assert 0<=d<=F(2*f,T)
        n+=1
    print("Exact ramification share controls",n)
if __name__=='__main__':check()
