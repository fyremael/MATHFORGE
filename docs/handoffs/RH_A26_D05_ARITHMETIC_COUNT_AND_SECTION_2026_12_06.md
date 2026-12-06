# RH-A26 D05: arithmetic counting, covering and bounded section

2026-12-06. Successor to #702. Thirty-two source files
matched the original archive, SHA256
9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc,
capture 717cd2e9b6474092bd9466355f545045.
Conventional reconstruction using standard Dedekind
lattice theory, Minkowski embedding, Minkowski's
first theorem and Cartan decomposition. The actual
LatCount, ReductionTau, OmCover, MultPoly and
SinfSection estimates are obtained. No independent
certification, new original-source Lean replay or
claim of the remaining global arithmetic bounds.

## 1. The actual arithmetic lattices

Use AutInst in GlobAut, with CM extension E/F,
f=[F:Q], dimension n, O=O_E, nondegenerate
Hermitian matrix J, and full finitely generated
self-dual O lattice L. Self-duality is a source
hypothesis L_dual, not automatic for an arbitrary
Hermitian lattice. Each real place v of F selects
one complex embedding phi_v of E; these embeddings
and their conjugates exhaust the embeddings of E.
The source finite adelic scalar ring is the finite
adele ring of E, in its E tensor_F A_F realization;
its integral ring is the product of local integer
rings. We use the usual finite-adele base-change
identification, which follows from the local
decomposition E tensor_F F_p=product E_w and
the integral lattice tensor product. For the integral ring, take a finite projective O_F presentation of O_E and complete: tensoring the finite projective summand commutes with products, so the resulting integral tensor ring identifies with the product of O_{E,w} even at ramified primes. The same argument applies to L. Thus Lf
is the product of local completions of L.

For x=(x_inf,x_f) put Lambda_x=E^n intersect
x_f Lf, with E^n diagonally embedded. This is the
exact latSet. Here and below write x_f for its
matrix when acting on vectors. To see that it is
a full finite O lattice, choose an integer m>=1
such that at every finite place
m L_w subset x_f L_w subset m^-1 L_w.
Only finitely many places need denominators,
because x_f and its inverse are integral in a
lattice basis almost everywhere. Then
mL subset Lambda_x subset m^-1 L by integrality
at every finite place. It is full and finitely
generated since O is Noetherian. Moreover its
completion at each w equals x_f L_w. Indeed the
lattices between mL and m^-1 L correspond to
submodules of the finite module m^-1 L/mL;
its decomposition into primary parts is the CRT.
Choosing the prescribed local submodules of that
finite module and taking their inverse image
gives exactly Lambda_x and recovers each local
completion. This proves the finite-adelic
intersection/completion assertion without
assuming a global free O basis.

The Hermitian dual of L localizes to the dual of
its local lattice: locally choose a basis over
the DVR and use the invertible matrix of the
pairing (at split primes, conjugation exchanges
the two factors). Equivalently the dual is the
conjugate of the O-linear Hom into O, transported
by J, and Hom of a finite projective module
commutes with localization/completion.
Thus L_dual implies Lf is self-dual for the
integral adelic pairing. Since x_f is unitary,
x_f Lf is self-dual too. If the pairing of a
rational vector u with every vector of Lambda_x
is integral, its continuity and the completion
identity imply the same for the finite local
lattice, hence u belongs to each x_f L_w.
Conversely membership gives integral pairing
at every finite place and so in O.
This is the stronger equality behind DualIncl.

Define the archimedean coordinate map

$$
Q_{x,v}u=uMat(x_v)^{-1}P_v^{-1}\phi_v(u).
$$

As a real linear map on the Minkowski space it
is invertible, so Lambda_x is a discrete full
Euclidean lattice in the product C^n. In the
actual source a submodule datum of rank j>=1
consists of a rank-j O submodule B of Lambda_x
and an E basis b of its span drawn from B.
Let B0 be the O span of b and i=[B:B0].
These indices are finite positive: both
modules are full in the same E span and
finite over O, so the quotient is finite torsion.
The exact source height and size are

$$
H_x(B,b)=\frac{\prod_v\det(C_v^*C_v)}{i},
\qquad s_x(B,b)=H_x(B,b)^{1/(2fj)}
$$

where C_v has columns Q_x,v b_a. Gram
determinants are strictly positive by the
field independence and injective embeddings.
The two source Sub/Size records coincide
field by field (LevelSubgroupProperties);
hence their infima tau1 agree.

## 2. Positivity, continuity and translation of tau1

Let c_E be the Euclidean covolume of O in the
selected complex embeddings, with ordinary
real Lebesgue measure on C^f. The real
covolume of B0 in its real span after Q_x
is c_E^j times the product of Gram
determinants. Indeed the real volume
multiplier of an injective complex linear
map with columns C is the product of
squares of its singular values, det(C*C).
Dividing by the finite index gives

$$
\mathrm{covol}(Q_x B)=c_E^j H_x(B,b).
$$

In particular the height is basis independent,
with precisely one index in the denominator.
The dimension is 2fj. Minkowski's first theorem
gives a nonzero vector of squared length at most
a dimension-dependent constant times covolume
to the power 2/(2fj). For example choose a
closed ball with volume strictly larger than
2^(2fj) covolume, and apply the theorem.
Taking the maximum constant over 1<=j<=n
gives C_I finite positive, independent of x,B,b,
such that

$$
\|Q_x u\|^2\le C_I s_x(B,b)^2
$$

for some nonzero u in B. On the full discrete
lattice Q_x Lambda_x the shortest nonzero
length is bounded below by a positive l_x.
Consequently every size is at least l_x/sqrt(C_I).
The rank-one submodule generated by any nonzero
lattice vector gives a nonempty indexing family
for n>=1. Thus tau1(x)=min(1/2,inf s_x)>0.

Locally in x the finite lattice is unchanged:
Kset is a subgroup stabilizing Lf, and open
by topf_open at level 1 (the extra congruence
is automatic on the stabilizer). For x' with
x_f^-1 x_f' in Kset the same B,b range over
the same submodule data. If x_inf' is near
x_inf, the maps Q_x',v Q_x,v^-1 have all
singular values uniformly near 1. For each
rank j, the Gram determinant ratio lies between
the corresponding minimum and maximum
singular values to power 2j. After the
size root the power j cancels. For every
R>1, in a neighborhood of x all sizes
are between R^-1 and R times their old values,
uniformly over B,b. The same inequalities
hold for their infimum, and for its cap
min(1/2,inf). This proves continuity,
positivity and the cap bound of ReductionTau.
No attainment of the infimum is asserted.

If x'=x(g,1), finite lattices agree and
Q_x,v=uMat(g_v) Q_x',v. The induced map on
exterior degree j has norm at most ||g_v||op^j.
Thus every size satisfies s_x<=P s_x'
with P=normI(g)^(1/f), normI=product ||g_v||op.
Every unitary-indefinite matrix preserves a
form with unitary matrix J_v, so its inverse
has the same operator norm and that norm
is at least one for n>=1. Hence P>=1;
infimum and the cap preserve the inequality:

$$
\tau_1(x)\le \tau_1(x(g,1))\,normI(g)^{1/f}.
$$

This proves TauTrans. The n=0 case of LatCount
has no positive tau1 in the source (empty
submodule family has real infimum zero).

## 3. The exact index relation for a nonzero map

Let delta:E^n->E^n be a nonzero linear map
sending Lambda_y into Lambda_x, rank j.
Set K=ker delta, U=K^perp for the nondegenerate
Hermitian form J, not for a chosen positive
Euclidean metric. The Hermitian pairing
between U and E^n/K is perfect: the form
identifies U with the conjugate dual of E^n/K
and both dimensions are j. Choose u_1,...,u_j
in Lambda_y whose images under delta form
a basis of im delta; such vectors exist by
fullness. Choose b'_1,...,b'_j in Lambda_y
intersect U forming an E basis of U, possible
by clearing denominators in a full lattice.
Write B=delta Lambda_y, B'=Lambda_y intersect U.
These are admissible submodules at x and y.
Their indices relative to the displayed
bases are i_1 and i_2 respectively.

Let R be the coordinate lattice of B relative
to delta u_c, with column coordinates t.
Let Q be the conjugate row coordinate lattice
of B' relative to b'_a, so a vector of B'
is written sum conjugate(s_a)b'_a for s in Q.
Then R and Q contain O^j, and the indices
[R:O^j]=i_1 and [Q:O^j]=i_2 are unchanged by
the conjugation. Let M be the j by j matrix
M_ac=h(b'_a,u_c), with h conjugate-linear
in its first variable. By perfection M is
invertible. If w in U, pairing with any
z in Lambda_y depends only on delta z.
Hence self-duality of Lambda_y proves

$$
Q M=R^\vee,\qquad
R^\vee=\{s: s t\in O\ \hbox{for every }t\in R\}.
$$

Indeed the condition s M t in O for every
t in R is exactly membership of the vector
sum conjugate(s_a)b'_a in the self-dual
Lambda_y, and it already belongs to U.
In particular M has integral entries since
b' and u lie in Lambda_y. The index of
R^vee in O^j equals [R:O^j]: locally over a
DVR, a full superlattice R of O^j has
elementary divisors pi^(-e_l) with e_l>=0,
and the dual has elementary divisors
pi^(e_l) in the dual coordinates. Both
indices contribute the same residue-field
power, and the global finite indices are
the products over primes. This also proves
the relation in the nonprincipal ideal case.
Multiplication by M identifies Q/O^j with
R^vee/(O^j M). Thus

$$
|\mathrm{Norm}_{E/\mathbb Q}\det M|
=[O^j:O^j M]
=[O^j:R^\vee][R^\vee:O^j M]
=i_1i_2 .
$$

The first equality follows either by local
DVR elementary divisors or by taking the
determinant of the induced Q-linear map on
the underlying Z lattice (whose absolute
determinant is the field norm of the E
determinant). This is stronger than the
source IndexIneq, which only needs <=.
The equality uses full self-duality and
the saturated annihilator lattice B',
not self-duality of the image lattice B.

## 4. Archimedean separation

At a real place write A_v=Q_x,v delta Q_y,v^-1
for the complex matrix acting on coordinates,
C_v the columns Q_y,v u_c, and D_v the
columns J_v Q_y,v b'_a. The source relation
P_v^* J P_v=J_v and unitarity of x_v,y_v
give the archimedean realization of the
Hermitian form. The matrix D_v has full
column rank, ker D_v^*=ker A_v by the
annihilator property and rank equality.
Also

$$
D_v^* C_v=\phi_v(M),\qquad
D_v^*D_v=gramV(y,v,b').
$$

The latter uses J_v^*J_v=1. In particular
ordinary Euclidean orthogonal projection
onto the column space of D_v is
P_D=D_v(D_v^*D_v)^-1 D_v^*. Since A_v
annihilates its orthogonal complement,
A_v C_v=A_v P_D C_v. The exterior-power
norm estimate for A_v on j-vectors is
at most ||A_v||op^j<=||A_v||F^j.
Since

$$
\det((P_D C_v)^*P_D C_v)
=\frac{|\det(D_v^* C_v)|^2}{\det(D_v^* D_v)},
$$

we obtain

$$
\det((A_v C_v)^*A_v C_v)\det(D_v^*D_v)
\le \|A_v\|_F^{2j}|\phi_v(\det M)|^2.
$$

This proves ArchIneq in the actual full
column rank case and ArchPlace. The source
general ArchIneq is also valid if D has
dependent columns: both sides vanish then;
otherwise the same projection proof applies.
The norm bound in that statement is
||A||op^2<=kappa. The field norm of M
is the product over the f selected
complex embeddings of |phi_v(det M)|^2.
Multiply the preceding estimates and
divide by i_1 i_2. The height definition
and section 3 yield

$$
\begin{aligned}
(\tau_1(x)\tau_1(y))^{2fj}
&\le H_x(B,\delta u)H_y(B',b')\\
&\le \prod_v\|A_v\|_F^{2j}.
\end{aligned}
$$

Take the positive 2j-th root:

$$
(\tau_1(x)\tau_1(y))^f
\le\prod_v\|A_v\|_F .
$$

This is the exact source Sep, including
the product exponent. It is a separation
of maps, even those of deficient rank;
a determinant argument for invertible
matrices alone would miss the differences
of two rational group elements.

## 5. Packing the rational matrices: LatCount

A rational group element gamma satisfying
(x^-1 gamma y)_f in Kset maps Lambda_y to
Lambda_x, because the finite lattice
stabilizer transports y_f Lf to x_f Lf.
The difference delta of any distinct two
such rational matrices also sends Lambda_y
into Lambda_x, by additivity. The rational
matrix representing gamma is unique since
the field embedding is injective and its
adelic components are prescribed in GFset.
For each gamma use the coordinate matrices
A_gamma,v=Q_x,v gamma Q_y,v^-1; these
are exactly the archimedean components
of x^-1 gamma y. Put rho=tau1(x)tau1(y).
The separation estimate implies that any
two different gamma have some v with
||A_gamma,v-A_gamma',v||F>=rho:
otherwise their product is <rho^f.
No lower bound at every place is claimed.

For the Cartan distance of the source,
ordinary matrix polar decomposition gives
g=k exp X with k commuting with the
signature matrix, X Hermitian and
anti-commuting with it. The positive
factor is unique, so the infimum in
cartanDistance equals ||X||F. To check,
g*g satisfies J_v(g*g)J_v=(g*g)^-1,
so its positive square root and its log
have the required symmetry, and k=g exp(-X)
is unitary and preserves J_v. Thus
||g||F<=sqrt(n) exp(cartanDistance(g)).
This proves BoxBound, and the count
hypothesis places A_gamma,v in the
Frobenius ball of radius R_v=sqrt(n)e^(r_v).

In the real Euclidean space of complex
n by n matrices, dimension 2n^2, center
open balls of radius rho/2 on each
coordinate of each gamma. Their products
are mutually disjoint because some coordinate
of each pair is separated by rho. All
products lie inside the product of balls
of radii R_v+rho/2. Compare Lebesgue
volumes (the common unit-ball constants
cancel), giving

$$
|S|\le\prod_v(1+2R_v/\rho)^{2n^2}.
$$

Since 0<rho<=1/4 and R_v>=1, this is at most

$$
|S|\le
\left(\frac{3\sqrt n}{\tau_1(x)\tau_1(y)}\right)^{2n^2 f}
\exp\left(2n^2\sum_v r_v\right).
$$

Thus Count.LatCount holds with its exact
constant and exponents, after the identical
Sub records are identified. This proves it
for every finite set S; an infinite set
satisfying the count conditions would have
finite subsets exceeding the bound, so
the same finite bound holds for its full
cardinality. No discrete subgroup counting
asymptotic or uniform-in-field Minkowski
constant was used. The Minkowski constant
above was needed only for positivity of
tau1, not the explicit count constant.

## 6. Multiplicity, compact covering and the weighted exponent

For the Cartan triangle inequality, let l(g)
be the descending vector of logarithms of the
singular values. The Cartan norm above is
||l(g)||2, since the singular values of g=k exp X
are the eigenvalues of exp X. For each j,
submultiplicativity on exterior powers gives
sum of the first j coordinates of l(gh)
at most the same sum for l(g)+l(h).
At j=n equality follows from determinants.
Thus l(gh) is majorized by l(g)+l(h).
The squared Euclidean norm is Schur-convex
(by the elementary convex majorization
inequality for t^2), hence

$$
d(gh)\le\|l(g)+l(h)\|_2\le d(g)+d(h).
$$

Inversion reverses and negates the log singular
values and preserves their squared sum.
These facts give the actual DistTri and dV_inv.

Fix the source Omega=Om(r,K') with K' a
subgroup of Kset. Its multiplicity at x is
the supremum over y of the cardinalities
of the sets of rational gamma with
x^-1 gamma y in Omega. For any nonempty
finite subset of that set choose gamma0
in it. The map gamma->gamma gamma0^-1
is injective, and

$$
x^{-1}\gamma\gamma_0^{-1}x
=(x^{-1}\gamma y)(x^{-1}\gamma_0 y)^{-1}.
$$

Its finite part belongs to K' and its
Cartan distances are at most 2r_v.
Apply LatCount at (x,x), then take the
supremum over finite subsets and over y:

$$
mult(\Omega,x)\le
\frac{C_\Omega(r)}{\tau_1(x)^{4n^2f}},
\quad
C_\Omega(r)=(3\sqrt n)^{2n^2 f}
 e^{4n^2\sum_v r_v}.
$$

The choice of gamma0 is only for a finite
subset; no measurable choice is needed.
This is MultBound. The use of x twice,
rather than a lower bound for tau1(y)
uniform in arbitrary y, is essential.

For general compact Omega in G_A, its
finite projection is compact and covered
by open right cosets Kset a. Take a finite
subcover indexed by a in a finite set A.
At the archimedean places choose nonnegative
r_v bounding the continuous Cartan distance
on the compact projection. The distance is
continuous from the continuous positive
matrix log in the polar decomposition.
Right translation by (1,a)^-1 does not
affect the infinite component; hence

$$
\Omega\subset
\bigcup_{a\in A}\mathrm{Om}(r,Kset)(1,a).
$$

This proves OmCover with K'=Kset itself,
without an additional finite-index hypothesis.
Multiplicity is monotone in its set,
subadditive for finite unions, and unchanged
by translating the set on the right:
the latter substitutes y a^-1 for y
in the defining supremum. Thus for compact
Omega the previous bound is multiplied by
|A|. Left multiplication of x by a rational
group element also preserves multiplicity,
by relabeling gamma.

Let CC be another compact set in G_A.
If it is empty the estimate is vacuous;
otherwise positivity and continuity give
m=min_{c in CC} tau1(c)>0. By TauTrans
at x=c(g,1), with k0=4n^2f,

$$
mult(\Omega,c(g,1))\le
\frac{|A| C_\Omega(r)}{m^{4n^2 f}}
        normI(g)^{4n^2}.
$$

The exponent is exactly 4n^2, because the
factor f in k0 cancels the 1/f in TauTrans.
If some negative signature exists then
N1=4n^2 sqrt(2 max_v qAt(v))>=4n^2;
otherwise every local matrix is ordinary
unitary and normI(g)=1. Thus the bound is
at most C normI(g)^N1, the source MultPoly.
There is no stronger decay requirement
than the established N1 in #702.
The constant depends on the fixed setting
and compact sets, not on the variable g;
this is not yet uniform across the selected
arithmetic families.

## 7. A measurable thick section with bounded fibre mass

Use the actual real stabilizer S=SinfU(u),
its unipotent radical N=NinfU(u), and compact
H=Hinf(u). The frame and triangular-chart
arguments of #688 and #700 identify S=NH=HN
as a closed Lie subgroup, with N closed and
unimodular, H compact and normalizing N.
In more detail the fixed isotropic flag
conditions and the condition on z define
closed sets by linear equations modulo
closed subspaces. In the Witt frame their
matrices have the block-upper form used
in #688; the induced action on the middle
quotient fixes the negative vector, so is
in the compact unitary group on its positive
orthogonal complement. Removing this action
gives an N matrix. The factors are unique
(their intersection is trivial) and recovered
continuously from the middle block and the
remaining matrix. The finite product of
these charts gives the actual global real
decomposition. The source specified Haar
on N is a positive multiple of the chart
Haar, and on H has finite mass by compactness.
Compact conjugation preserves N Haar and
N is unimodular by its triangular chart.
Consequently the product muN x muH pushed
forward by (n,h)->nh is two-sided Haar on S.
This follows directly by left/right change of
variables in the semidirect product; the
only additional factor could be the compact
conjugation modulus, which is one. It removes
the NOCocompact premise used by the source
sinfSection_of solely for right invariance.
No new claim about that arithmetic lattice
is needed for this real section.

Take a compact set C in G_inf and put
C'=C intersect S, compact since S is closed.
Choose a compact identity neighborhood V
with nonempty interior containing identity.
Second countability gives a countable cover
W_i=(interior V)g_i of G_inf by right
translates, indexed by nonnegative integers.
If the cover is finite repeat an entry.
Define the open sets O_i=S W_i and
P_i=C' W_i. Both are unions of open left
translates (C' need not be open).
O_i is saturated under S. Put

$$
A=\bigcup_{i\ge0}
       \left(P_i\setminus\bigcup_{j<i}O_j\right),
\qquad a=1_A .
$$

This is Borel and 0<=a<=1. Each orbit
has a first i with x in O_i, since the
W_i cover. Choose t in S with t x in W_i.
For each c in C', c t x belongs to P_i,
and is not in any earlier O_j by orbit
saturation. Hence a(c t x)=1, exactly the
pointwise coverage demanded by SinfSection.
If C' is empty, the condition is vacuous
and a=0 works.

To bound the fibre mass, fix x and this
same i,t. For s in S with a(s x)=1,
the defining index of A must be i:
membership in P_j implies x in O_j,
while j>i is excluded by saturation.
Thus s x=c v g_i for c in C',
v in interior V, and t x=w g_i with
w in interior V. Their quotient gives

$$
s t^{-1}=c v w^{-1}\in C' V V^{-1}\cap S=:K.
$$

The set K is compact. By right Haar
invariance on S and monotonicity,

$$
\int_{N\times H}a(nh x)\,d\mu_N\,d\mu_H
=\int_S a(sx)\,d\mu_S(s)
\le \mu_S(K)=:B<\infty .
$$

This B is independent of x. All integrands
are measurable; no measurable selector
t(x) is required because it is used only
to prove the pointwise assertions and the
uniform bound. The constructed a and B
satisfy SinfSection with the actual given
product measures. This is a slightly
shorter proof than the source section
bound using a translated compact subset
of N; both rely on precisely the same
first-index construction.

## 8. Consequence for the unfolding

The reconstructed MultPoly and SinfSection
are exactly the inputs of IUnfold.
For clarity we retain the other source
inputs: a compact adelic rational reduction
SCompact for the stabilizer, a compact open
level subgroup K2, finite column bound,
unitary characters and equivariance, the
specified product quotient Haar witness,
and the weighted local-to-global decay
of #702. In particular SCompact is not a
consequence of SinfSection.

The norm of the given W_u is left S-invariant
by the source unitary equivariance. The
infimum nuInf of the product matrix norms
is also left S-invariant by relabeling t,
is >=1, and is upper semicontinuous
(the infimum of continuous functions),
hence measurable. Write w(x)=||W_u(x)||
nuInf(x)^N1. Under the specified quotient
unfolding, section 7 gives

$$
\int_{G_\infty} w(x)a(x)\,dx
\le B\int_{S\backslash G_\infty} w(x)\,d\nu_Q(x)
<\infty
$$

by Tonelli, invariant w and #702.
This is the actual weighted section integral.

Given the compact reduction SCompact
with compact representatives CS, finite
support of the test section lies in
S_f x_u K2. The finite compact set
Cf=pr_f(CS) x_u K2 has finite Haar
mass and is open as a union of translates
of K2. For a point y in that support,
choose t in S with normInf(t y_inf)
<nuInf(y_inf)+1<=2 nuInf(y_inf).
Reduce (t^-1,n h) by Srat to c in CS.
It expresses y as sigma c (1,x_u k)
(t y_inf,1), so left rational invariance
and MultPoly bound its multiplicity by
C 2^N1 nuInf(y_inf)^N1, with C uniform
for the compact set CS(1,x_u K2).
Together with the finite column bound
the weighted magnitude of the test
section is at most C' w(y_inf).
Independently choose the section t'
from SinfSection for C=pr_inf(CS),
and reduce (t'^-1,n h) by Srat to
c' in CS. The first component c'_inf
lies in S because both other factors do.
Thus the rational translate sigma'^-1 y
has finite part in Cf and a=1 at its
real part c'_inf t' y_inf; w is unchanged.
One term of the rational orbit sum of
C' w a 1_Cf therefore dominates the
weighted magnitude at y. This proof
does not require the approximate
norm minimizer t to be the section
selector t'.

Integrating the orbit sum over a
measurable fundamental domain for Srat
unfolds to the full integral by left
invariance and Tonelli, because the
rational translates cover up to null
sets and are disjoint up to null sets.
The majorant has finite integral,
bounded by C' B mu_f(Cf) times the
weighted quotient norm. This proves
the IUnfold implication with the
explicit retained hypotheses. It does
not yet prove the separate SCompact
and arithmetic subgroup class-finiteness
inputs, or the rest of FoldOK.

Disposition: LatCount, ReductionTau,
TauTrans, DistTri, MultBound, OmCover,
MultPoly and SinfSection reconstructed.
The next boundary is
RH_A26_ARITHMETIC_COMPACT_REDUCTION_OPEN:
the actual SCompact input, rational
unipotent lattice/finite density,
finite Levi and compact-unitary class
reduction, followed by FoldOK and the
uniform global selected-family bounds.
The general adjointness and arbitrary
smooth-map Bessel uniqueness statements
remain outside the previously proved
scope, as do independent certification
and fresh original-source Lean replay.
