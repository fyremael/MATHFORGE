from fractions import Fraction as Q
# Exact algebra controls: source tail constants and ceiling losses.
n=0
for i in range(1,41):
 for j in range(1,26):
  delta=Q(i,j);l=2+6/delta;M=l*(1+delta);sigma=M*(2+l)
  A=sigma-2-l;B=sigma-2+l;a=(1+delta/2)*sigma
  assert A>0 and B>0 and sigma>2 and a>=1
  assert a==M*(M-1) and (sigma-A)/A==1/(M-1)
  assert (1+delta/2)*(l-2)==l+1 and l*B<=(l+1)*sigma
  for U in (Q(1),Q(17,13),Q(100),Q(1001,7)):
   k=-(-(a*U).numerator//(a*U).denominator)
   assert k>=U
   assert -l*(1+delta)*U+k*(sigma-A)/A<=1
   assert l*U+k*(sigma-B)/B<=0
   n+=1
print('Exact rational tail controls',n)
