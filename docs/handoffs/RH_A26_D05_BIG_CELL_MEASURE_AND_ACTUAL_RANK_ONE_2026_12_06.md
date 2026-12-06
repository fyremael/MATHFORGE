# RH-A26 D05: two-sided Bessel-cell measure and actual reproduced L2 rank one

2026-12-06. Successor to #700, #696, #692, #691
and #688. Twenty-seven exact original archive matches
(capture 0210e11c6a024d7e9cc7b76c546e283a; archive SHA256
9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc).
Protected predecessor documents read at their merge
revisions (3b35c1f2737b40a8b5ce014083e7d9d5,
0b4c8732983f4eb6867b4e68321b65c2).
Conventional mathematical reconstruction, not independent
certification or fresh Lean replay. We establish IntConst,
IntNorm and IntNormB for the actual source IsMeasData,
the prescribed section existence, the normalized pairing
bridge, and apply the already reconstructed rank criterion
to the actual large-gap reproduced L2 space. No claim of
the full source LemmaBFromXi adjointness package, general
ThmM or BesselMultOne on arbitrary smooth maps.

## 1. Iterating the source OneStepInt

Use the exact source notation G=GV(k,r), N=Nset(k,r),
M=UWb(k,r), the subgroup acting on the middle signature
(k,1) and fixing all outer e_a,f_a pointwise. It is
the embedded U(k,1): preservation of the Hermitian form
and fixed outer columns forces invariance of their
orthogonal complement. Write B_c=bigCell(k,r,c,1).
It swaps e_a with c_a f_a and f_a with
e_a/conjugate(c_a) and is identity on the middle.
Hence it is unitary for nonzero c coordinates, and
commutes with M. All embeddings are the source
iotaLev/embWb with identity on the removed hyperbolic
pairs.

Use #700 sections 1 and 3: for r=r'+1, d=2r'+k+1,
the open one-step chart has unique coordinates

$$
g=h(x)^{-1}w(c_0)L(g_1)h(x'),\qquad c_0\ne0.
$$

It has full Haar measure and integration measure a
positive finite constant times |c_0|^(2d) dc_0
dx dg1 dx'. The Heisenberg measure dx is exactly the
source pushforward of complex-vector and real
Lebesgue measure. On N, the product decomposition
h(x)L(n_1) has product Haar; the reverse order
L(n_1)h(x) has the same product Haar because
conjugation by n_1 is measure preserving.
Both are homeomorphisms with continuous inverses.

At rank zero N is the singleton identity and G=M;
its Haar is a positive multiple of the chosen
middle Haar (and singleton masses contribute only
positive finite constants). Assume the iterated
formula at lower rank, with unique regular chart
g1=n1^-1 B_c' m n1'. Substitute it into the
one-step chart. Since w(c0) commutes with L(G1),

$$
\begin{aligned}
g={}&(L(n_1)h(x))^{-1}
       w(c_0)L(B_{c'}m)(L(n'_1)h(x'))\\
={}&n^{-1}B_c m n'.
\end{aligned}
$$

Here n=L(n1)h(x), n'=L(n1')h(x'), and the
source BigCellRec identifies B_c=w(c0)L(B_c').
The decomposition of each upper N parameter
is unique, and its Haar is the product just
described, up to the scalar required by the
specified upper Haar. Tonelli allows all
rearrangements of nonnegative measurable
integrands. The omitted lower-rank null set
lifts to a null set in the full one-step
product (sigma finite factors); the omitted
first chart complement is null by #700.
Therefore the iterated chart is full Haar
measure and has unique parameters (c,n,m,n')
on it, with continuous inverse recursively.
It yields

$$
\begin{aligned}
\int_G F(g)\,dg
={}&C_N\int_{(\mathbb C^\times)^r}
   \prod_{a=0}^{r-1}|c_a|^{2(2(r-a)+k-1)}\\
&\quad\cdot\int_{N^2\times M}F(n^{-1}B_c m n')
           \,dn\,dn'\,dm\,dc.
\end{aligned}
$$

The exponent at step a is 2d_a with
d_a=2(r-a-1)+k+1=Mdim(k,r,a)-2. This proves
the exact IterInt, including its finite positive
scalar for arbitrary prescribed Haar measures.
The formula on all complex c is obtained by
discarding the coordinate hyperplanes of
Lebesgue measure zero. The chart is the regular
opposite flag chart: the leading pairing minors
are successive products of c_a (by triangular
prefix column operations as in #700), so
c_a are also the successive ratios cmin.
We will not conflate this injective N chart
with the redundant compact two-sided chart.

## 2. Middle section and actual orbit fibres

Write [u,v]=v*Hb u, linear in the first
argument, and T=-[z,z]>0, T'=-[z',z']>0
for the middle vectors. Choose Hermitian
orthonormal frames gamma,gamma' in U(k,1)
whose last columns are z/sqrt(T) and
z'/sqrt(T'). Such frames exist: the orthogonal
complement of a negative unit vector is
positive definite of complex dimension k by
Sylvester inertia, hence admit ordinary
Hermitian Gram-Schmidt there. Their stabilizers
are conjugates W=gamma diag(U(k),1) gamma^-1
and W'=gamma' diag(U(k),1) gamma'^-1, compact.
For the strict domain |zeta|^2>TT', set
d=-zeta/sqrt(TT'), s=sqrt(|d|^2-1). The middle
matrix mu_d on the first positive and last
negative directions, identity elsewhere, is

$$
\mu_d=\begin{pmatrix}-\overline d&s\\-s&d\end{pmatrix}.
$$

Its columns have Hermitian norms 1,-1
and are mutually orthogonal; hence it is
unitary. The smooth section
mu_sec(zeta)=gamma mu_d gamma'^-1 satisfies

$$
[\mu_{\rm sec}(\zeta)z',z]=-\sqrt{TT'}\,d=\zeta .
$$

Extend it arbitrarily, for instance by identity,
off the strict domain. This proves the actual
IsSection existence with the strict-domain
smoothness, not a demand for smoothness
through the boundary.

For any m in M, write gamma^-1 m z'=(v,b).
Then ||v||^2=|b|^2-T', and
zeta=[m z',z]=-sqrt(T)b. In particular
|zeta|^2>=TT'. If the inequality is strict,
v lies on the sphere of positive radius
R=sqrt(|zeta|^2/T-T'). For each fixed zeta,
W acts transitively on that sphere because
in the gamma frame it is U(k). Consequently
m=h^-1 mu_sec(zeta) h' for h in W, h' in W':
first rotate the positive vector of the
section to v, then the remaining matrix fixes
z'. The argument works for any given source
IsSection, not only the displayed one.
The group action fixes the pairing with z, so
the reverse implication holds as well.

The residual compact ambiguity is precise.
If h_i^-1 mu h_i'=m for i=1,2, then
h_2 h_1^-1=mu h_2' (h_1')^-1 mu^-1
belongs to W intersect mu W' mu^-1.
Conversely any j in this intersection takes
(h,h') to (j h,mu^-1 j mu h') and gives
the same matrix. This intersection fixes
z and mu z'. In the gamma frame it fixes
their nonzero positive component and acts
unitarily on its positive orthogonal
complement, so is isomorphic to U(k-1).
For k=1 it is trivial. Thus the regular
compact double orbit is the quotient by
this stabilizer, not in general a
one-to-one parametrization by W times W'.
This is the appropriate regular fibre
uniqueness; no artificial choice of a unique
compact pair is used in the integral.

## 3. Negative hyperboloid measure

Let Q(v,b)=||v||^2-|b|^2 on the middle C^(k+1).
The level Q=-T' is a smooth hypersurface Y,
since T'>0 excludes the origin. Its coarea
measure is dS/||grad Q||. It is invariant under
M: equivalently integrate a compactly supported
continuous test against (2 eps)^-1 times
Lebesgue on |Q+T'|<eps and pass to the limit in
local smooth submersion coordinates. Every
m in M preserves Q and has absolute real
determinant |det_C m|^2=1, so the slab
integrals are invariant. The measure is
locally finite, nonzero, and the frame
argument gives transitivity of M on Y.
The stabilizer of z' is W'; by standard
quotient Haar integration the quotient
M/W' carries precisely a positive finite
multiple of this measure.

In the gamma frame from section 2, polar
coordinates in C^k give dv=R^(2k-1) dR dOmega
with sphere surface measure dOmega. The
constraint R^2-|b|^2+T'=0, for |b|^2>T',
contributes the factor 1/(2R). Thus its
coarea measure is

$$
\frac{1}{2} (|b|^2-T')^{k-1}\,db\,d\Omega.
$$

The subset v=0 of Y has real dimension 1
(the circle |b|^2=T'), whereas Y has
real dimension 2k+1. It has zero coarea
measure, also for k=1. This establishes
the density on the full-measure chart
and excludes the singular orbit without
dividing by its zero radius. In the
linear complex variable zeta=-sqrt(T)b,
db=T^-1 d zeta, so the density becomes

$$
\frac{1}{2T^k} (|\zeta|^2-TT')^{k-1}
          \,d\zeta\,d\Omega .
$$

For fixed zeta, the pushforward of probability
Haar on W under h->h^-1 mu_sec(zeta) z'
is the probability sphere measure, because
W is transitive and the sphere is compact.
The same holds for any source section;
the sphere distribution does not depend
on its choice of direction. With an arbitrary
nonzero Haar muW, its finite positive total
mass is absorbed in the constant. Hence
the source hypMeas is a positive finite
multiple of the coarea measure on the
embedded hyperboloid, with the exact
source zWeight density. This proves HypInv,
not just an identity of radial norms.

Use quotient Haar integration for M/W'.
For any nonnegative measurable F, first
integrate F(m h') over W' with its
specified Haar; this is a function on
the quotient, independent of its chosen
representative by left invariance of
Haar on W'. Then apply the just-proved
coarea formula with the representative
h^-1 mu_sec(zeta). All constants are
positive finite because the Haar and
quotient measures are nonzero locally
finite Radon measures and W' is compact.
We obtain exactly RankOneInt:

$$
\begin{aligned}
\int_M F(m)\,dm
={}&C_M\int_{|\zeta|^2>TT'}
    (|\zeta|^2-TT')^{k-1}\\
&\cdot\int_{W\times W'}
 F(h^{-1}\mu_{\rm sec}(\zeta)h')\,dh\,dh'\,d\zeta .
\end{aligned}
$$

No division by the volume of a varying
stabilizer is needed; normalized W Haar
already implements its quotient pushforward.
The mass constants are independent of
zeta. The formula with source zWeight
over all C agrees: the exterior to the
closed allowed domain has weight zero,
and the boundary circle is null even
when exponent k-1=0. This proof uses
standard finite-dimensional coarea and
Weil integration, with their hypotheses
verified; it does not assume RankOneInt
or its Jacobian.

## 4. IntConst and the unique normalization

Insert RankOneInt in IterInt. For h in W,
h' in W', and m=h^-1 mu_sec(zeta) h',
the middle subgroup commutes with B_c,
so

$$
n^{-1}B_c m n'
=h^{-1}(hnh^{-1})^{-1}B_c\mu_{\rm sec}(\zeta)
          (h'n'(h')^{-1})h'.
$$

Conjugation by W or W' preserves the
given Haar of N. Indeed both normalize N
(they fix outer basis columns and act
unitarily on the middle); the automorphism
modulus is a continuous homomorphism
from the compact group to positive reals,
hence trivial. Alternatively the Heisenberg
recursion of #700 gives the same conclusion
from its real determinant-one actions.
Thus the two displayed conjugations are
measure-preserving changes for fixed h,h'.
Tonelli and the prescribed product
ordering yield exactly sgs of StatementB
with p=(h,n,h',n') and product muSS.
Consequently for all nonnegative measurable F,

$$
\begin{aligned}
\int_G F(g)\,d\mu_G(g)
={}&C\int b(c,\zeta)\int
 F(h^{-1}n^{-1}g_q n'h')\,d\mu_{SS}(p)\,dq,\\
b(c,\zeta)={}&
\prod_a|c_a|^{2(Mdim(k,r,a)-2)}
 zWeight(k,T,T',\zeta),
\end{aligned}
$$

where C=C_N C_M>0 is finite and independent
of F. This is IntConst with the specified
Haar data, not a convention that silently
sets C=1. Here g_q is the actual source
bigCell(c,mu_sec(zeta)). For clarity,
for each n,n',m,c in the regular N
chart, the compact representation of m
is unique modulo the U(k-1) ambiguity of
section 2. The corresponding N parameters
in sgs are recovered by the same
conjugations, hence the two-sided chart
has exactly that ambiguity and no further
regular fibres. The complement in G is
null by IterInt and the hyperboloid
boundary calculation (apply Tonelli).
The c hyperplanes and zeta circle in the
parameter space are null. The source
IsSection requires smoothness only on
the strict domain; an arbitrary extension
elsewhere does not affect the weighted
integrals, since zero-weight regions
and Lebesgue-null boundary can be omitted.
On the positive-weight regular domain all
the maps are continuous. This justifies
measurability and Fubini for the weighted
integrals: restrict the outer integral
to this domain before evaluating the
inner integral, or use the identical
a.e. measurable zero extension of the
weighted integrand.

Let I(F) denote the right-hand integral
without C. With c_Norm=1/C we have
int F d(c_Norm muG)=I(F), hence IntF.
If another positive c_Norm' works, take
the indicator of any relatively compact
open group neighborhood with positive
finite Haar mass; it is Borel in the
ambient matrix space. Equality implies
c_Norm'=c_Norm. This proves IntNorm and
IntNormB in exactly the source sense
(uniqueness of a positive finite rescaling
of muG). It works for every RealPlaceData,
independently of the representations.
It proves IntFormula for the normalized
measure, not for arbitrary muG.

We also obtain RealPlaceDataExists:
choose the prescribed positive-negative
frame section above, any nonzero Haar
on the closed groups, a smooth real
mass-one bump supported inside (1/2,2),
and the given representations, then
rescale muG by c_Norm. For diagonal
data choose the same W representation,
vector and probability Haar on both
sides. This constructs precisely the
data needed in the following application.
There is no alteration to the actual
representation, subgroup or character.

## 5. Closing the pairing hypotheses

By #700, GNIntSharp and XiExists hold
at the source threshold A>=AB. The
former gives CCIntegrable by the weighted
sup bound. The Xi majorant supplies
CoefBound and XiInt at that same A.
Use the verified DilJac and conjugation
of #696 and the normalized IntFormula
above. The proof in #696 sections 1-4
now supplies JCont, StepRegBound,
StepRegAverage, StepUnfold and the
pairing limit for InCC A 5, with all
these inputs discharged. In particular
for each fixed pair of coefficient
functions their orbital integrals on
the regular parameters are absolutely
integrable almost everywhere. Indeed
Tonelli with IntFormula converts the
integral of the absolute orbital
integrand to the L1 group norm, finite
by CCIntegrable; the source weight
is strictly positive on Qset. Thus
the two functions and their twists
have a common conull set of good
regular representatives. This supplies
the actual JCont input to #692's StSymBeta.

For the original (not necessarily
normalized) group Haar, the regularized
Ph and betaInf scale linearly with the
Haar measure; the orbital pairing beta
is independent of muG. Accordingly
#696's normalized identity gives

$$
\beta_D(F,F')=c_{\rm Norm}\beta_{\infty,D}(F,F').
$$

The same strictly positive c_Norm works
for every pair in InCC A 5. Whenever
Ph is integrable on the two-sided
subgroup product, #696's test-average
identity and continuity identify
betaInf at (1,1) with the ordinary
absolutely convergent integral of
xiTau(1,1) times Ph. This is the precise
lemB_of pairing conclusion plus
StBetaInf needed for the rank-one
proof, without claiming the general
adjointness clauses of LemmaBFromXi.

## 6. Actual coefficient classes and absolute mixed periods

Keep the actual large-gap discrete series,
unit lowest vector w and formal degree d_sigma
of #688, the source normalized character
psi and irreducible finite dimensional unitary
W representation pi. The actual diagonal decay
in Frobenius norm has exponent

$$
a=N_H=4n^2\sqrt{2(r+1)},\qquad n=2r+k+1.
$$

Equivalence of the finite-dimensional matrix
norms changes constants only. In this setting

$$
a>AB,\qquad b=n^2+1>2n(r+1),\qquad
a-b>n^2>2\dim_{\mathbb R}N.
$$

The last dimension is 2r^2+2rk+r,
as counted in #688. These inequalities hold
for k>=1 and r>=0; n>=2 and
a>=4sqrt(2)n^2. In particular the actual
argument must not assume a>=4n^3 from
the general StDefs. The stronger source
aM threshold is not needed for the
following narrower result.

Write DD for the compactly smoothed
vectors sigma(phi)w for smooth compactly
supported phi on G. This is a complex
linear, translation-invariant space.
Their coefficients mc(u,v)(g)=<v,sigma(g)u>
have the same exponent a: write them as
double compact averages of the diagonal
coefficient at y^-1 g x and use
submultiplicativity. All fixed finite
orders of left/right Lie derivatives
retain exponent a by moving derivatives
to the two compact test functions.
Uniformity over unit-entry Lie letters
follows by finite multilinearity in a
fixed Lie basis. Local intrinsic smoothness
gives the source local ambient extensions.
This proves actual InCC a 5 both for these
coefficients and for scalar multiplication
by a fixed output operator.

The anti-involution theta from #692 is
b0(g)^-1, where b0 is frame conjugation,
an involutive automorphism preserving
the normalized character in the manner
proved there. Pullback by theta exchanges
left and right Lie letters by fixed
linear transformations, and the norm
of theta(g) is comparable to that of g.
Thus the twisted coefficient also belongs
to InCC a 5. Use the unitary Schur
dichotomy: the conjugate representation
twisted by b0 is either inequivalent
to sigma or gives an antiunitary C
with

$$
\langle y,\sigma(\theta(g))x\rangle
=\langle Cx,\sigma(g)Cy\rangle,\qquad
C\sigma(h)=\sigma(b_0(h))C.
$$

No assertion C^2=1 is necessary.
In the equivalent branch, #696 section 9
gives the actual mixed coefficient bound
at a-b for Cu against w. For completeness,
the coefficient against Cw has decay a
by antiunitary transport. Choose g2 with
<Cw,sigma(g2)w> nonzero by cyclicity.
Schur convolution with the coefficient
of w against sigma(g2)w bounds the
mixed coefficient by a constant times
gN(x)^(-(a-b)) times the integral of
gN(g)^(-b) on G. That integral is finite
by #700 or #664. Indeed
gN(x)<=gN(g)gN(gx) and both norms are
at least one. For a second compact
average v of translates of w, averaging
the bound on a compact set gives the
same exponent; conjugation and inversion
give the reversed mixed coefficient.
The quadratic inverse-chart bound on
N in #688 and a-b>2 dim_R N give
absolute integrability on S=NW
for every such mixed period. For DD
pairs without C, use the original
exponent a. Compact W causes only
a fixed norm factor. These are the
actual mixed periods used below,
not universal StMixed for all smooth
vectors.

## 7. Applying the rank-one criterion

Use the diagonal data of section 4.
Probability normalization of W is
harmless: rescaling its Haar rescales
the subgroup measure by a positive
constant, and the associated quotient
Haar by the inverse constant. The
reproduced L2 space and its pointwise
conditions are unchanged; rank is
unaffected. Use the original group
Haar with its corresponding formal
degree and the factor c_Norm in section
5. Define T(u,v) exactly as in #692:
the absolutely convergent integral
of mc(u,v)(s) rho(s)^* over S.
The scalar rho here denotes the
subgroup representation psi times pi,
not the two-sided action on functions.
T is linear in u, conjugate-linear in
v, Hermitian and equivariant in the
two variables.

Take four DD vectors a1,a2,b1,b2,
and an arbitrary fixed output operator
X0. Use the scalar coefficient
f=mc(a1,b1), the operator function
F'=mc(a2,b2)X0, and F=f times identity.
The coefficient-class checks above
allow section 5's pairing limit and
JCont. The source regular-cell symmetry
of #692 sections 5-6 identifies
beta(F,F') with beta(F composed theta,F').
It applies almost everywhere by JCont
and the full-measure regular domain;
the section used here can be either
the explicit section or any source one.

For fixed subgroup variables s,t,
the absolute group pairing Ph exists
by Cauchy-Schwarz and square-integrable
Schur orthogonality. In the ordinary
branch its value is precisely

$$
d_\sigma^{-1}\langle\pi(hh'^{-1}),X_0\rangle_{\rm HS}
    mc(a_1,a_2)(t)\overline{mc(b_1,b_2)(s)}.
$$

Here s=mh,t=m'h' and the Hilbert-Schmidt
inner product is linear in its first
variable. This is the exact calculation
of #692 section 7; its absolute value
is integrable over s,t by the separately
proved period bounds. For the twisted
coefficient, the inequivalent G branch
has Ph identically zero by cross Schur
orthogonality. In the equivalent G
branch it is the same formula with
a1,b1 replaced by Cb1,Ca1; its absolute
integrability is exactly the mixed
period estimate of section 6. Thus
StBetaInf applies to both pairings,
without any assumption of absolute
integration of the unregularized triple
integral. Only the already evaluated
Ph is integrated over s,t.

Use the same c_Norm/d_sigma, nonzero
in both pairings, and cancel it.
In the inequivalent G branch one
may take b1=a1,b2=a2: this gives
T(a1,a2)^* T(a1,a2)=0, hence T=0
on DD pairs. In the equivalent branch,
nondegeneracy of the HS pairing for
all X0 gives

$$
T(b_1,b_2)^*T(a_1,a_2)
=T(Ca_1,b_2)^*T(Cb_1,a_2).
$$

For h in W replace a1 by sigma(h)a1,
still in DD. Covariance and the
intertwining relation for C, together
with adjunction, insert pi(h) on the
left and pi(theta(h)) on the right:

$$
T(b_1,b_2)^*\pi(h)T(a_1,a_2)
=T(Ca_1,b_2)^*\pi(\theta(h))T(Cb_1,a_2).
$$

Here theta(h)=b0(h)^-1, and
T(C sigma(h)a1,b2)^* equals
T(Ca1,b2)^* pi(b0(h))^*,
as required. This is the exact
compact Schur bridge, not a statement
that the period operators are scalar.

Let u,v,eta,eta' be arbitrary output
vectors and put A=T(a1,a2)u,
B=T(b1,b2)v, A'=T(Cb1,a2)u,
B'=T(Ca1,b2)v. Scalar-pair the
display to give

$$
\langle B,\pi(h)A\rangle
=\langle B',\pi(\theta(h))A'\rangle .
$$

Inner products here are linear in
the second variable. Multiply by
the conjugate of <eta',pi(h)eta>
and integrate over probability W
Haar. If the conjugate twisted
compact representation is inequivalent,
the right Schur pairing vanishes.
The left is <B,eta'><eta,A>/dim Wp.
Taking identical pairs and vectors
forces T=0 on DD. If it is equivalent,
there is an antiunitary C0 of Wp
giving <B',pi(theta(h))A'>=
<C0 A',pi(h) C0 B'>.
Schur orthogonality then gives

$$
\langle\eta,A\rangle\langle B,\eta'\rangle
=\langle\eta,C_0B'\rangle
 \langle C_0A',\eta'\rangle .
$$

This factorizes the product of two
scalar periods with swapped index
pairs: the first right factor depends
only on (a1,eta),(b2,v), and the
second only on (a2,u),(b1,eta').
For a nonzero scalar period fix the
second pair at which it is nonzero
and divide, as in source sep_minors.
All two-by-two minors vanish.
The zero cases also have vanishing
minors. Hence on DD pairs we have
the full rank-one scalar kernel
identity, with no outstanding Xi,
normalization, mixed-period or
regularized-pairing premise.

## 8. Actual reproduced space and next boundary

Finite algebra diagnostic (not proof): 72 deterministic
cases k=1,2,4 and r=0,1,2,3 check the actual section,
residual compact fibre action, recursive recovery of both
N factors and middle matrix, and coarea Gram ratio.
All passed in capture a1b012e8d33a4694ba3f6e4d777e1610;
script SHA256
0d1f5464907cef491f80df210639509a7f7beea6e19e14b193817adc94ccd799.


Transfer from compactly smoothed
vectors to actual orbit vectors
sigma(x)w by the compact approximate
identities of #692 section 2.
The subgroup integrands for two
translates in fixed compact sets
are dominated by the integrable
norm power from #688. Fubini and
dominated convergence therefore
give convergence of the period
operators, not just Hilbert norm
convergence of the input vectors.
All scalar two-by-two minors of
the actual evaluation kernel
K(x,y)=d_sigma T(sigma(x)w,sigma(y)w)
vanish. The positive reproducing
kernel argument of #692 section 2
gives dimension at most one for
continuous equivariant quotient-L2
functions with absolute pointwise
P-reproduction, P the actual L1
idempotent coefficient. The nonzero
reference packet from #688 belongs
to this space by its local estimates
and #692. Therefore the dimension
is exactly one for these actual
large-gap data. This is not a
dimension assertion about all
smooth Bessel maps or arbitrary
discrete series.

The given local factors from #691
are in precisely this reproduced
L2 space, after the established
frame/character transport and
convolution-projector normalization.
Each is a scalar multiple of the
reference packet, hence inherits
its weighted quotient integral at
N_H. In particular the previous
conditional uniqueness input in
the local-to-global weighted transfer
of #691 is discharged by the narrower
kernel route. The product quotient
witness and the prescribed finite
tensor data in #691 remain hypotheses;
under those hypotheses Tonelli yields
the stated global weighted integral
at N1<=N_H and absolute compact
reproduction. No independent claim
is made about other source arithmetic
or quotient witnesses.

Disposition: IntConst, IntNorm,
IntNormB, section existence,
the coefficient pairing bridge,
and actual reproduced-L2 uniqueness
are reconstructed. The next
mathematical work is the arithmetic
section estimates (LatCount, OmCover,
SinfSection), then the downstream
uniform global growth and selected
family estimates. The full general
LemmaBFromXi adjointness clauses,
ThmM on Vfl, BesselMultOne for
arbitrary smooth Bessel maps,
DecInf/DecLow and independent
Lean certification remain outside
the proved scope. The next exact
boundary is
RH_A26_ARITHMETIC_SECTION_ESTIMATES_OPEN.
