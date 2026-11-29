from fractions import Fraction as F
from itertools import product
def check():
    n=0
    for D in range(5,151):
        for d2 in range(5,D+1):
            d=F(d2,2)
            assert (d+1)/(D-d)<=F(14,5)*d/D
            for v in (F(-7,3),F(0),F(5,2)):
                Y=d-v
                assert abs(Y+v-F(1,2))>=2
                assert abs(Y+v-F(1,2)-D)>=2
                n+=1
    print('Exact separation and local squared-factor checks',n)
    n=0
    P=F(1)
    for p in range(1,401):
        P*=1+F(2,4*p-1)
        assert P**2<=F(50,27)*(p+F(1,2))
        n+=1
    print('Exact product controls',n)
    n=0
    for den,ca in product(range(1,101),range(1,31)):
        t=F(1,den); C=F(ca,3)
        F3=1+t; E=t; e=t; A=t**3
        lhs=(1+t)*(F3*E+(1+C*t)*(1+e)*F3)+(1+1/t)*A
        assert lhs<=1+(13+8*C)*t
        n+=1
    print('Exact off-diagonal budget endpoint controls',n)
    n=0
    for x,f3,e,a in product(range(1,31),[F(1),F(3,2),F(2)],[F(0),F(1,2),F(1)],[F(0),F(1,3),F(1)]):
        assert 2*(f3*e+f3*x)+2*a<=10*x
        n+=1
    print('Exact diagonal budget controls',n)
if __name__=='__main__':check()
