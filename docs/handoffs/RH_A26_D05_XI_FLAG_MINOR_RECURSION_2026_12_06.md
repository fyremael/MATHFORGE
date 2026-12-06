# RH-A26 D05: the Heisenberg flag-minor induction

2026-12-06. Successor to #696 and #698. Thirty original
files match the locked archive byte-for-byte (capture
e6707dd6363c4f52814284b6ee9c1282; archive SHA256
9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc).
We reconstruct FormulaF, HeisAct/Mul/Inv/ConjLev, NRecHaar,
OneStepCoord/Mem/Int, AStepSucc, BStepSucc, and assemble
XiExists. Standard finite-dimensional Haar uniqueness,
the Cartan integration formula for U(p,q), and
the scalar estimates of #696 and rank-zero argument
of #698 are used. No fresh original Lean replay or
independent certification. The separate global two-sided
cell measure IntFormula/IntNormB is NOT proved here.

## 1. The actual Heisenberg chart

Use r=r'+1, d=2r'+k+1. Order the source outer first
and last vectors as e,f and denote their Euclidean
orthogonal complement by V=C^d with form H'=Hpk(k,r').
The source Hermitian pairing is linear in the first
argument, [v,w]=w*H'v on V; [e,f]=[f,e]=1, the
two outer vectors are isotropic, and [e,V]=[f,V]=0.
All stated Euclidean norms are in this orthonormal
basis. Write L(m)=diag(1,m,1) in the order e,V,f.
For y in V and t real set b=-[y,y]/2+it. Directly
from heisG, its matrix h(y,t)=heis0 is

$$
h(y,t)=
\begin{pmatrix}
1&-y^*H'&b\\
0&I&y\\
0&0&1
\end{pmatrix}.
$$

This sends e to e, v to v-[v,y]e, f to f+y+be.
Pairing these columns proves h*Hh=H: in particular
the last diagonal pairing is [y,y]+2 Re b=0 and
the middle-last pairings cancel. Conversely, a
unitary matrix fixing e induces a unitary m on
e-perp/Ce, and its block matrix must have the form
h(y,t)L(m), by its last column and the same pairing
equations. The middle block and the last column
determine all parameters uniquely. This proves
StabDecomp, with a continuous inverse (extract y,
t=Im b, and m). Restricting to the source Nset,
whose first r columns are upper unitriangular and
middle block is identity below the first r rows,
gives exactly m in Nset(k,r'). Indeed the column
conditions within V are unchanged when h(y,t)
is stripped off, and the first column is e.
Conversely every such product satisfies those
conditions. For r=0 they force identity.

Multiplication in h gives

$$
(y,t)(y',t')=(y+y',t+t'-\mathrm{Im}[y',y]).
$$

Thus inverse is (-y,-t); left and right translations
are real triangular shears of determinant one.
The parametrization is polynomial, injective,
closed onto its image (the displayed block
equations) with continuous inverse. Product
Lebesgue measure is nonzero locally finite Haar,
and is exactly muHeis. Conjugation by L(m) sends
(y,t) to (my,t), preserving it because |det_C m|=1.
Consequently the product of muHeis and any specified
Haar on the smaller N pushes forward by h L to Haar
on the larger N: left multiplication is a
measure-preserving conjugation and translation in
the first fibre, and left translation in the base.
The homeomorphism ensures local finiteness,
nonzero mass and support. This is NRecHaar
with its actual order of factors and exact
product normalization. The same argument on
the whole smaller G proves StabHaar. Any other
specified Haar on these groups is a finite
positive multiple by uniqueness.

## 2. FormulaF as one Gram determinant

Write P=r'+1 and m0=k-1. In V let v_j be phiV(k,r')
(j=0,...,P-1), and v'_j=H'v_j. Together with the
k-1 remaining positive middle vectors u_i these
form an orthonormal basis. Indeed the outer
pairs are disjoint; the last v and v' are the
sum and difference of the first positive and
last negative middle coordinates divided by sqrt(2).
In this basis H' exchanges v and v' and fixes u.
Write

$$
y=\sum_j(a_jv'_j+a'_jv_j)+\sum_i u_i^0u_i .
$$

Then a_j=[y,v_j], a'_j=[y,v'_j] and the coefficients
u_i^0 are the unchanged source middle entries.
We have [y,y]=2 Re sum a'_j conjugate(a_j)+sum |u_i^0|^2.
Set beta=t+Im sum a'_j conjugate(a_j). The map
(y,t)->(a,a',u^0,beta) is precisely hcoord: a unitary
complex basis change followed by translation of
the real coordinate by a continuous function of
the complex coordinates. It is a bijective smooth
map preserving product Lebesgue by Fubini and
real determinant |det_C U|^2=1. In particular
there is no residual scale factor in FormulaF.

The first l+1 upper-rank phiV columns, after h(y,t),
are Y_0=f+y+be, and Y_(j+1)=v_j-conj(a_j)e
for j<l (the lower vectors are lifted to V).
Let

$$
\begin{aligned}
L_\ell&=1+\sum_{j<\ell}|a_j|^2,\\
R_\ell&=1+\sum_j|a_j|^2+\sum_i|u_i^0|^2
                    +\sum_{j\ge\ell}|a'_j|^2,\\
B_\ell&=b+\sum_{j<\ell}a'_j\overline{a_j}.
\end{aligned}
$$

By the definition of beta, B_l=-sum |u_i^0|^2/2
+i beta-sum_(j>=l) a'_j conjugate(a_j), exactly
TailInt.bco. Subtract sum_(j<l) a'_j Y_(j+1)
from Y_0, a determinant-one column operation.
The resulting first vector is orthogonal to the
v_j for j<l, with e coefficient B_l and squared
norm R_l+|B_l|^2. The Gram matrix of the other
columns is I+a a*, a the column of a_j for j<l;
its determinant is L_l and a*(I+a a*)^-1 a
=(L_l-1)/L_l. The off-diagonal column of Gram
pairings with the new first vector is -B_l a
(up to the conjugate row convention). Schur
complement, including the empty l=0 case, yields

$$
\Delta_\ell^2=L_\ell R_\ell+|B_\ell|^2.
$$

All R_l,L_l>=1, so square roots are positive.
This is the exact source Del(k,r,l,h(y,t))=
de(hcoord(y,t),l) for every l, including the
final mixed middle vector. No asymptotic or
norm-comparison estimate replaces the equality.

## 3. One-step Haar integration

Write G=U(H), G1=U(H'). The nonzero null cone
Q(v)=v*Hv=0 is one G orbit: in an orthonormal
positive-negative diagonalization it consists of
pairs of nonzero vectors of equal Euclidean length;
K=U(k+r) times U(r+1) is transitive at a fixed length,
and the diagonal scale on a hyperbolic pair realizes
all positive lengths. The stabilizer of e is the
closed subgroup in section 1. Both G and that
stabilizer are unimodular. For G this follows from
the trace-zero adjoint action on its Lie algebra
and connectedness (polar decomposition); for the
stabilizer it follows from unimodularity of the
two factors and the measure-preserving action above.
Use its Haar product from section 1.

For clarity construct the invariant quotient measure
without assuming a coordinate formula. On the cone
away from the origin let nu=dS/||grad Q||, the
coarea measure of the real quadratic Q. It is
invariant under G: for smooth compact tests
supported away from the origin its integral is
the limit of (2 epsilon)^-1 times the Lebesgue
integral on |Q|<epsilon, by smooth coarea and local
submersion coordinates. Every g preserves Q and
has real determinant of absolute value one.
Apply the change of variables to the approximating
integrals and pass to the limit. This proves invariance
on the nonzero cone, then for all nonnegative
measurable functions by measure uniqueness.
In orthonormal positive-negative coordinates,
polar radii s,t give Q=s^2-t^2. Integrating the
coarea measure over equal radii gives a finite
constant times s^(2n-3) ds times the two normalized
sphere measures, n=d+2. This is locally finite
even at zero and gives zero mass to zero. The
hyperplane of zero f-coordinate has measure zero:
its restriction to the product of unit spheres
is a nontrivial complex linear function (after
the orthonormal basis change), real analytic on
the connected product. Its zero set has surface
measure zero, by the local zero-set theorem
for nonzero real analytic functions, or by
conditioning on one sphere coordinate.

On the full-measure chart of f-coordinate c !=0,
write a null vector as c(f+y+be) with b=-[y,y]/2+it.
In ambient coordinates c,y,b complex, the
Lebesgue Jacobian is |c|^(2d+2), since the middle
and e coordinates are multiplied by c. Here

$$
Q=|c|^2(2\mathrm{Re}\,b+[y,y]).
$$

Coarea in the real part of b yields (1/2)|c|^(-2)
and leaves dt. Hence the source coneMeas equals
2 nu, with coordinate density |c|^(2d) dc dy dt.
In particular it is invariant and locally finite.
It is essential to include the real constraint
Jacobian, not just the ambient complex determinant.

Let w(c) send e to cf, f to e/conj(c), and fix V.
It is unitary for c!=0. The section
h(x)^-1 w(c) maps e to c(f-y+h_b(-y,-t)e);
by inversion of h it ranges bijectively over the
cone chart with c!=0. For any g with g e in this
chart there is exactly one x determined by its
first column and the same c=[g e,e]. Then
w(c)^-1 h(x)g fixes e. Section 1 decomposes this
stabilizer element uniquely as L(g1)h(x') (move
the Heisenberg factor through L using conjugation).
All operations are continuous on the open chart.
Thus g=h(x)^-1 w(c)L(g1)h(x') gives the exact
OneStepCoord and OneStepMem. Coordinates in the
cone measure use -x instead of x, which preserves
Lebesgue. The stabilizer Haar in the order L h
is the same product measure because the conjugation
action preserves Heisenberg Haar.

The standard quotient integration formula for a
closed unimodular stabilizer in a unimodular
locally compact group now identifies the pushforward
of coneMeas times this stabilizer Haar with a
positive scalar multiple of any specified Haar
on G. For example local continuous sections and
fibre integration of compactly supported tests
construct the invariant group measure; changing
sections translates the fibre by a stabilizer
element, leaving the inner integral unchanged.
The quotient measure is invariant and nonzero,
and quotient integration is locally finite.
This also follows directly from the usual Weil
integration theorem. In this chart the omitted
cone set is null, including for the pushforward
group integral, by that theorem. Therefore, with
some finite C>0 depending only on the two Haar
normalizations,

$$
\begin{aligned}
\int_G F(g)\,dg
={}&C\int_{\mathbb C}|c|^{2d}
\int_{V\times\mathbb R}\int_{G_1}
\int_{V\times\mathbb R}\\
& F(h(x)^{-1}w(c)L(g_1)h(x'))\,dx'\,dg_1\,dx\,dc .
\end{aligned}
$$

For nonnegative measurable F use Tonelli and
monotone extension. This proves the source
OneStepInt with the exact c exponent and with
its unspecified positive scalar. It is not
the two-sided Bessel big-cell IntFormula.

## 4. BStepSucc: the phase survives reduction

Use the compact isotropic flag QR of #696 for
the lower flag: for fixed m in G1,
m v_j=sum_i tau_ij kappa v_i with tau upper
triangular, invertible, kappa in K1. Put
t0=tau_00, |t0|=Del(k,r',0,m)>0. Then the
higher prefix volumes for h(X)L(m) equal those
of h(kappa^-1 X) multiplied by the lower prefix
volume of m; the l=0 volume has no such factor.
Indeed L(kappa)^-1 h(X)L(m) is h(kappa^-1 X)
times a matrix sending the lower flag columns
to their tau combinations and fixing f.
For each prefix the change-of-columns
determinant is the product of the tau diagonal
entries in that prefix. Euclidean unitary
L(kappa) does not change volumes. The symbol
kappa^-1 X here means (kappa^-1 y,t) and
preserves product volume. This gives lev_data.

For z in the upper-rank middle space write
z=lift(z1) with Tz(z1)>0; the lift preserves
the form. Let vstar=fvec(k,r',z1,0), i.e. the
first e of the lower group if r'>0 and z1 if
r'=0. In ell, every simple-root coordinate
except the first is inherited from m. The first
coordinate is -[m vstar,y], by the action of
h on the middle block. Since cStd=-2i,

$$
\lambda(h(y,t)L(m))
=\lambda(m)-2\,\mathrm{Im}[m v_\star,y].
$$

Put Y=kappa^-1 y and w=kappa^-1 m vstar.
Then the last term is 2 Im[Y,w].
By section 2, [Y,w]=linF(eta,eta',zeta,hcoord(Y,t))
with eta_j=[v'_j,w], eta'_j=[v_j,w],
zeta_i=[u_i,w]. The important nonzero
coefficient is determined exactly:

$$
t_0\eta'_0=[m v_0,m v_\star]=[v_0,v_\star].
$$

For r'>0 this is 1. For r'=0 it is
(conj(z1_0)-conj(z1_k))/sqrt(2), nonzero
because Tz>0 forces |z1_k|>|z1_0|.
Thus, with C_z=|[v_0,vstar]|>0,
|eta'_0|=C_z/Del_0(m). This verifies the
nonvanishing used in inner_bound, uniformly
in m and without choosing a measurable QR
family: the resulting inequality involves
only continuous flag volumes and characters.

Use the notation s_l for the upper exponents
and let s'_j=s_(j+1). Applying section 2,
lev_data, the phase formula and the scalar
OS bound of #696 to the fibre gives

$$
\begin{aligned}
&\int_{HPar}\Xi_s(h(X)L(m))
 (1+|\lambda(h(X)L(m))|)^{-\delta}\,dX\\
&\le C C_z^{-\gamma}
 \Xi_{s'-\gamma e_0}(m)
 (1+|\lambda(m)|)^{-\delta/4}.
\end{aligned}
$$

The factor Del_0(m)^gamma is exactly the
loss of gamma from the first lower exponent,
not an uncontrolled power of the full matrix
norm. Here Xi_s=xiR is the product of inverse
prefix-volume powers.

Suppose BAt(k,r',delta/4) holds with allowance
e'>0. Choose gamma=min(delta/8,e'/2)>0 and
eS=min(e'/2,gamma/(4(r'+1)+4)).
If every upper deficit e_l=s0_l-s_l belongs
to (0,eS], then e_0+2 sum_(l>=1)e_l<gamma/2,
and gamma<=delta/8. In particular the scalar
OS assumptions hold for p=r', m0=k-1,
whose critical exponents s0N equal s0 of the
upper rank. After decreasing s'_0 by gamma
the lower deficits are e_(j+1)+gamma*1_(j=0),
still positive and <=e'. The lower rank BAt
therefore bounds the integral of the right-hand
side. NRecHaar from section 1 and Tonelli
prove BAt(k,r,delta) for every specified N Haar:
the positive proportionality factor is finite.
This establishes BStepSucc and completes BAt
by induction from #698. All statements concern
the source character of a negative middle vector.

## 5. AStepSucc: norm integrability after peeling a pair

Set D=2d+1=4r'+2k+3. Write s'_j=s_(j+1),
sigma=sum_l s_l, and A>=AB(k,r'+1).
From AB=2(k+r)(r+1)+1, the difference between
the successive AB values is D+1. Hence A>D
and A-D>=AB(k,r'). Also s' remains admissible.

First, for a fixed lower g in G1, let M=gN(g).
A direct column norm calculation gives exactly

$$
\begin{aligned}
&\|w(c)L(g)h(y,t)\|_F^2\\
&=|c|^2+|c|^{-2}+M^2
    +|c|^2\|y\|^2+\|gy\|^2+|c|^2|b|^2.
\end{aligned}
$$

Here the f coefficients on the middle columns
have squared sum |c|^2 ||y*H'||^2=|c|^2||y||^2;
the last column has e, V, f components
1/conj(c), gy, cb. As |b|^2>=(Im b)^2=t^2,
we may bound the norm to the negative A power
using either M^2+|c|^2(||y||^2+t^2) or
M^2+||gy||^2+|c|^2 t^2. The real dimension of
(y,t) is D. Scaling all coordinates by |c|/M
in the first bound, or (y,t)->(gy/M,|c|t/M)
in the second (real determinant of g is one),
gives

$$
EInt(c,g)\le C_A M^{D-A}
              \min(|c|^{-D},|c|^{-1}).
$$

The constant is the finite integral of
(1+||u||^2)^(-A/2) on R^D since A>D.
This proves the exact EIntBound, with no
loss hidden in the norm comparison.

Next consider the source minors Dl for the
opposite flag phiV', which is e followed by
the lifted lower phiV'. Right multiplication
by h(x') acts on each such prefix by an upper
triangular change with diagonal one. Left
multiplication by h(x)^-1 transfers h(x)
to the second argument of the Hermitian
pairing, which again acts by such a change.
The minor is unchanged in both cases.
For w(c)L(g), the pairing matrix on that
prefix is block diagonal, with c in the first
slot and the lower pairing minor of g
in the remaining slots. Thus Dl(oneStep)=
c times the corresponding lower minor for
l>=1, and D0=c. In particular FsE at the upper
rank is |c|^-sigma FsE at the lower rank
with s'. This proves FsE_oneStep, even on
zero minors in extended nonnegative arithmetic
because c is nonzero.

For fixed x write Y_l=h(x)^-1 phi2_l, where
phi2=L(H') phiV of the upper group, i.e.
f followed by the lifted lower phiV'.
Let P_l be the Euclidean prefix volume of Y
and R=P_0>0. A compact unitary kappa in K
sends f to Y_0/R: both are unit null vectors,
and the positive-negative eigenspace frame
argument of section 3 applies. The first
column of kappa^-1 h(x)^-1 w(c) is cR f.
By the stabilizer decomposition in section 1,

$$
h(x)^{-1}w(c)=\kappa w(cR)L(m)h(z)
$$

for some m in G1 and Heisenberg z. The
Euclidean prefix volume of h(x)^-1 w(c) phiV'
is |c| P_l; from the decomposition it is
|c|R times the lower opposite-flag volume
of m (for l>=1). Indeed the Heisenberg factor
only adds first-column multiples, killed by
wedging with that first column; kappa is
Euclidean unitary. Hence the lower
opposite-flag volumes are exactly P_l/R.
In the notation of HeisenbergFactsOfInductiveInput,
Dx=R and Psi=product_(l>=1)(P_l/R)^(-s_l).
This supplies the source rank-one decomposition
with its Gram factor.

The x' integration of the one-step group norm
is now exactly EInt(cR,mg). To see this, move
h(z) through L(g), then absorb the resulting
left multiplication by a fixed Heisenberg
element into the x' Haar. Remove kappa using
Euclidean unitarity. Change the g variable
to mg by lower Haar invariance. The resulting
integral against the lower FsE(m^-1 g) can
be replaced by Psi times the integral
against FsE(g), by the one-sided compact
translation formula TLeft from #696.
Its nonnegative weight EInt(cR,g) is
left K1-invariant: L(k) commutes with w(cR),
and a left Euclidean unitary factor does
not change the norm. Measurability of
EInt as a parameter integral follows by
Tonelli, and this invariance suffices for
TLeft. We use the QR identity for fixed x,
so no measurable choice of kappa,m,z is
required. The resulting bound is

$$
\begin{aligned}
&\int_{G_1}\int_{HPar}
 gN(\mathrm{oneStep}(x,c,g,x'))^{-A}
 FsE_{s'}(g)\,dx'\,dg\\
&\le C_A\Psi(x)\,m_D(cR)\,J_1,\\
&m_D(c)=\min(|c|^{-D},|c|^{-1}),\\
&J_1=JInt(G_1,A-D,s').
\end{aligned}
$$

J_1 is finite by AAt at lower rank and the
exponent check at the start of the section.
Use OneStepInt, the factor |c|^-sigma in
FsE, and Tonelli. Put a_w=2d-sigma.
The remaining upper integral is bounded
by a constant times J_1 times

$$
\int_{HPar}\Psi(x)\int_{\mathbb C}
  |c|^{a_w}m_D(cR)\,dc\,dx.
$$

The c integral by complex scaling is exactly
R^(-(a_w+2)) times the same integral with R=1.
In polar coordinates the latter has power
2d-sigma near zero and -sigma at infinity.
Admissibility gives 1<sigma<2d+1:
the sum of the critical exponents is
2(r'+1)+k=d+1, every deficit is positive
and <=1/10, and k>=1. The radial integral
is thus finite. All the operations above
are on measurable nonnegative functions.

Finally the x factor equals a scalar CH
integrand. From the definition of Psi the
exponent of P_0 is a_w+2-sum_(l>=1)s_l,
and the exponents of all other P_l are s_l.
Moreover

$$
Y=h(x)^{-1}L(H')\phi_V
  =L(H')h(-H'y,-t)\phi_V.
$$

The linear map (y,t)->(-H'y,-t) preserves
volume and L(H') preserves Euclidean prefix
volumes. FormulaF identifies P_l with the
scalar d_l after a measure-preserving change.
Writing e_l=s0_l-s_l>0, the shifted vector
of exponents above the scalar critical values is

$$
\nu_0=e_0+2\sum_{l\ge1}e_l,\qquad
\nu_l=-e_l\quad(l\ge1).
$$

Indeed 2d+2 minus the sum of the first
critical exponent and twice the remaining
critical exponents is exactly 2, the first
critical exponent. Equivalently substitute
s0_0=2 and sum_(l>=1)s0_l=d-1 directly.
Every prefix sum of nu is positive; a
prefix plus twice its complementary suffix
is e_0 plus the sum of deficits in that
prefix excluding index zero, also positive.
Thus CHCond holds and the scalar CH
theorem of #696 proves x integrability.

This establishes AStepSucc at the exact
source AB threshold, not merely for a
larger exponent. Together with #698 it
proves AAt by induction, subject only to
the rank-zero GNIntSharp premise addressed
next.

## 6. Sharp Haar norm integrability

Here we explicitly use the standard Cartan
integration theorem, rather than importing the
source conclusion GNIntSharp. In diagonal
signature (p,q)=(k+r,r+1), k>=1, p>=q,
the positive chamber has t_1>=...>=t_q>=0
with real boost parameters on q disjoint
positive-negative planes. The singular values
of the Cartan representative are exp(+t_i),
exp(-t_i) and p-q ones. Thus gN>=exp(t_1).
The restricted positive root multiplicities
are 2 for e_i-e_j and e_i+e_j (i<j),
2(p-q) for e_i, and 1 for 2e_i. These
follow by diagonalizing the boost generators
over C in the paired isotropic basis: the
weights of the defining representation are
+t_i,-t_i and p-q zeros, and the weights
on the complexified Lie algebra gl(p+q,C)
are their pairwise differences. Multiplicities
of real restricted roots are the complex
dimensions of the complexified root spaces.

By the Cartan integration formula the
density for the bi-compact-invariant norm
integrand is a constant times the product
of sinh of each positive root to its
multiplicity (compact factors have finite
mass). Since sinh u<=exp u for u>=0, the
density is bounded by

$$
\exp\left(\sum_{i=1}^q2(p+q-2i+1)t_i\right)
\le\exp(2pq\,t_1).
$$

All coefficients are positive, and their
sum is 2pq. For a fixed t_1=T the remaining
chamber has Lebesgue volume T^(q-1)/(q-1)!.
The norm integral is thus bounded by a
constant times the integral over T>=0 of
T^(q-1) exp(-(A-2pq)T), finite whenever
A>2pq. In particular AB=2pq+1 suffices.
This proves the source GNIntSharp in the
range k>=1 used here and supplies its
rank-zero input in #698. The same argument
with positive and negative signatures
exchanged works when k=0, including the
compact case q=0 after exchange, where
Haar is finite. The Cartan integration
theorem is a standard Lie-group input,
not a new formal proof of that theorem.

## 7. Assembly of XiExists and scope

Diagnostic cross-check (not proof): 120 deterministic
complex-matrix cases spanning k=1,2,4 and lower rank
0,1,2,3 checked all prefix Gram identities, the
Heisenberg law and form invariance, EInt column norm,
minor factorization and compact QR factorization.
All passed (capture 7df988c0700a4b2bac23fd13fbe9fdd0).
Private script SHA256
a8d146d8bad427ef35ac2ef54ff61fd7de47d96c7cdd65fb3c37b4962127efa6.
Rank-zero protected proof bytes verified in capture
f9ef9dc38cb0446bae8b9d2e8b93607f.

Take any source RealPlaceData D and A>=AB.
It requires k>=1 and Tz,Tz'>0, as in the
above inductions. Choose the BAt allowance
eS>0 for delta=1/2 and set every deficit to
epsilon=min(eS,1/10)>0. Thus the single
exponent vector is admissible for AAt,
and lies in the BAt range for both z,z'.
Let Xi be the exact xiN, the nonnegative
product of inverse Euclidean flag-volume
powers, on G, with the source extension to
the ambient matrix space. The scalar
functions are Borel measurable even where
a volume vanishes (with the source real
power convention), and on G all prefix
volumes are strictly positive. AAt gives
JInt finite at A; BAt gives both IInt finite
at 1/2. By CoefStep and XiIntStep from #696
these give precisely CoefBound(D,Xi,A)
and XiInt(D,Xi,2). This proves XiExists,
using its actual exponents and groups.

The previously reconstructed regularization
bound and test average in #696 consequently
have their required Xi and group-integrability
inputs, without a new conjectural majorant.
The pairing equality in #696 still requires
the separate two-sided big-cell integration
formula and its Haar normalization. OneStepInt
above is the single-pair orbit integration
formula, NOT that two-sided quotient formula.
They must not be conflated. The residual
mathematical boundary is

RH_A26_BIG_CELL_MEASURE_NORMALIZATION_OPEN:
construct the actual two-sided IntF/IntFormula,
including the section of the middle group,
regular-cell fibre uniqueness, exact product
Jacobian and null complement, and IntNormB
with its positive scalar for the prescribed
Haar measures. Then apply the existing
pairing equality and rank-one criterion of
#692/#696 to the actual Bessel setting,
checking all remaining hypotheses. The
general adjointness package remains separate.
No unconditional Bessel multiplicity-one
theorem or RH/GRH certification is claimed.
