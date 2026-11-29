from fractions import Fraction as Q
from itertools import product
def check():
 ncase=0
 for p,q,t in product(range(1,5),range(16,25),range(3,6)):
  if p*4>q:continue
  def xp(a):
   z=Q(a)*8*q*t
   assert z.denominator==1
   return Q(2)**int(z)
  ep=Q(p,q); x=xp(1); n=x
  for m,nt,nt2,b,C in product([xp(Q(1,2)-ep),xp(Q(1,2)+ep/2)],[n*xp(-ep/8)/2,n],[n*xp(-ep),n],[Q(1),Q(7,3)],[0,3,8]):
   assert all(z.denominator==1 for z in (m,nt,nt2,n))
   assert xp(3*ep/8)>=26
   for k in (x*m,n*n*xp(Q(1,2)-ep)):
    assert x*m<=k<=n*n*xp(Q(1,2)-ep)
    a=2*x*b; delta=nt2/n; P=xp(C*ep); Y=xp(Q(1,2)+13*ep/8)
    terms=(a/(m*b),a*m/(b*k),2*n*m*xp(ep)/nt,nt2*k*xp(2*ep)/(n*n*nt))
    assert all(u<=v for u,v in zip(terms,(2*Y,2*Y,4*Y,2*Y)))
    G=4*xp(Q(1,2)+ep)+2*(P*sum(terms)+2/x)/delta
    assert G<=xp(Q(1,2)+(C+3)*ep)
    ncase+=1
 print("Exact size-window endpoint controls",ncase)
if __name__=='__main__':check()
