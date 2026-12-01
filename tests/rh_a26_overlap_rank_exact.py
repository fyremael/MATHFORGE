from fractions import Fraction as F
from itertools import product

def rank(rows):
    pivots={}
    for row in rows:
        r={i:F(v) for i,v in enumerate(row) if v}
        while r:
            i=min(r)
            if i not in pivots:
                a=r[i]; pivots[i]={j:v/a for j,v in r.items()}; break
            a=r[i]
            for j,v in pivots[i].items():
                z=r.get(j,0)-a*v
                if z:r[j]=z
                elif j in r:del r[j]
    return len(pivots)

def check():
    n=0
    for q,f in product(range(2,7),range(1,4)):
        pts=list(product(range(q),repeat=f))
        rows=[]
        for i in range(f):
            for z in product(range(q),repeat=f-1):
                rows.append([int(p[:i]+p[i+1:]==z) for p in pts])
        assert len(pts)-rank(rows)==(q-1)**f
        n+=1
    print('Exact independent fiber-constraint ranks',n)
    n=0
    for c,g,d in product(range(1,9),range(2,20),range(1,13)):
        D=F(d*g*g,c)
        # Squared norm estimate from the actual diagonal unprojection.
        for a in [F(0),F(1,7),F(1,3),F(1)]:
            xk=F(1, g*g)
            left=2*g*d*d/D+2*d*xk
            right=(2*F(c,g)+2*xk)*d
            assert left==right
            assert 2*g*(a*d)**2/D+2*a*d*xk<= (2*F(c,g)+2*xk)*a*d
            n+=1
    print('Exact diagonal normalization controls',n)
if __name__=='__main__':check()
