# RH-A26 D05: compact adelic stabilizer reduction

Successor to #704; steward expressly requested SCompact.
Source lock: 33 original archive members byte matched
in capture b8fc0634dc2e49b68f0684dbe1ec7c0b, archive
SHA256 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc.
We reconstruct the actual FinLevi, rational Levi factorization,
NDenseAt, NOCocompact, ClassFin, SCompact and ColBound.
The IUnfold implication follows with its stated source
hypotheses, not an unconditional claim of FoldOK.
Standard number-field lattice theory, CRT and
Minkowski's second theorem are used; no new original
Lean replay or independent certification.

## 1. Identify the actual groups over all the places

Fix the source HidaSetting X and word u. Write F for
its totally real field, E for its CM extension, bar for
CM conjugation, V=E^n for its Hermitian space. Use the
rational e_a,f_a,z supplied by ee,ff,ef,zu_orth,zu_norm
and the transport of the form by the source coordinate
basis. With r=rS and k the rank of the positive complement,
n=2r+k+1. The Gram matrix on the e,f pair of spans
has zero diagonal blocks and identity off-diagonal blocks.
The vector z has norm -T with T a positive prime integer,
orthogonal to both spans. Put U=span(e_a), U_a=span(e_b:b<a),
U'=span(f_a), W0=(U+U')^perp and W=W0 intersect z^perp.
The Gram projection formula gives the direct orthogonal
splitting of the hyperbolic summand and W0, and
W0=Ez orthogonal-sum W since -T is invertible.
These are rational direct summands and remain so after
base change to any F-algebra R. Here the coefficient
ring is E_R=E tensor_F R with its induced involution.
The actual finite adele scalar ring and its integral
ring are the identifications in #704, including split
and ramified primes. The Gram relations and signature
transport persist at each place. There are r negative
directions in the hyperbolic summand and one in Ez;
the k orthonormal wfr vectors supplied by X lie in W
and span its k-dimensional complexification. Hence
W is positive definite at every real place. The group
H=U(W) extended by identity on U+U'+Ez is precisely
the pointwise stabilizer of fixSet. In particular
H_infty is compact (a finite product of U(k)'s).

Define S(R) by the source equations: g is unitary,
(g-1)e_a belongs to U_a, and (g-1)z belongs to U.
Define N(R) by those equations and (g-1)U^perp
subset U. These are exactly InS/InN and Sfin/Nfin
under the source coordinates, for R=R at the real
places and R=A_F,f for the finite adeles. For the
latter the span and annihilator conditions are over
E_R; the hyperbolic duals give U^perp=U+W0 over
that ring, with no division by a nonunit. In the
ordered blocks U,W0,U', g stabilizes U and U^perp:
the first assertion follows from the unitriangular
action on U; the second from unitarity and the
invertible action on U. Thus g has block upper
triangular matrix with diagonal blocks A,B,D.
Here A is unitriangular on the ordered e_a,
D=(A*)^-1 from the e,f pairing, and B preserves
the nondegenerate form on W0 from the middle
pairing. Since g z=z modulo U, Bz=z, so B
restricts to a unitary operator on W. Let h be
identity on the hyperbolic pair and B on W0.
Then h is in H(R), and h^-1 g lies in N(R)
because its middle block is identity. Conversely
H and N satisfy the S equations; N is the kernel
of the middle-block homomorphism S->H, and
H intersects N trivially. Thus

$$
S(R)=N(R)\rtimes H(R)=H(R)N(R)=N(R)H(R).
$$

The factors are obtained by middle-block projection
and multiplication, so are rational and continuous
in the usual matrix topology. This proves FinLevi,
the real Levi factorization and the corresponding
rational one. For a rational point in S at the real
and finite places, the equations descend to F:
the embeddings are injective and all the conditions
are entries vanishing in a rational basis (including
the middle condition on z). Hence the rational
group Srat equals diagonal S(F), and Gam equals
diagonal H(F). In the source Srat uses subgroup
closure in the algebraic sense; since the defining
product set is a subgroup, that closure adds no
elements. This is not topological density of S(F).

## 2. Strict filtration and polynomial coordinates

Use the source UnipBasis grading (shifted by one):
e_a has level a, W0 level r, f_a level 2r-a
for a=0,...,r-1. The Gram matrix pairs only
levels summing to 2r. Let P_d for d>=1 be the
linear space of matrices that lower levels by
at least d. Then P_i P_j subset P_(i+j),
P_(2r+1)=0. The Gram adjoint
A^dagger=J_B^-1 A* J_B preserves each P_d,
since the Gram pairs complementary levels.
By the block proof N(R) consists exactly of
unitary matrices 1+A with A in P_1:
the e flag and identity middle block imply
the indicated strict pattern, and the forced
dual block is lower triangular in the f index,
hence strictly lowering relative to its
reversed levels. Conversely the pattern implies
the three source N conditions. For r=0 P_1=0
and N is trivial.

Define the F-vector spaces

$$
\mathfrak n_d=\{Y\in P_d(E):Y^\dagger=-Y\}.
$$

Adjoint is F-linear (not E-linear). Taking
kernels of linear equations commutes with
extension of scalars over F. Thus these
describe the actual real and finite adelic
skew-pattern matrices by tensoring with R.
Define N_d=N intersect (1+P_d). Over an
F-algebra the finite series

$$
\exp Y=\sum_{j=0}^{2r}Y^j/j!,
\qquad
\log(1+A)=\sum_{j=1}^{2r}(-1)^{j+1}A^j/j
$$

are inverse polynomial maps. The formal identities
hold in the truncated one-variable polynomial
ring, so apply to any nilpotent matrix. Since
Y^dagger=-Y, exp(Y)^dagger=exp(-Y)=exp(Y)^-1;
if g is unitary then log(g)^dagger=log(g^-1)
=-log(g). Thus exp identifies n_d(R) with
N_d(R). These coordinates replace the source
polynomial Cayley map; no denominators are
inverted in an integral ring, only in the
F-algebra. For finite integrality below
all polynomial denominators are cleared.

Modulo P_(d+1) products of two P_d terms vanish.
It follows that N_d/N_(d+1) is identified
with the additive space n_d/n_(d+1), and
that log and exp agree with g-1 and 1+Y
respectively modulo that layer. This gives
the elementary group filtration required
for reduction. It also establishes N is
normal in S and unimodular at infinity as
previously proved by triangular Haar charts.

## 3. Match the finite topology and level

Let O=O_E, L be the full source lattice,
Ohat the product of local integer rings
of E. Choose a rational matrix basis and
a positive integer b with
b Ohat^n subset L_f subset b^-1 Ohat^n.
This is possible by finite generation and
fullness; a change of rational basis only
changes b. If g and g^-1 differ from identity
by matrices in m Ohat with m divisible by
b^2 q, they preserve L_f and their differences
carry L_f into q L_f; hence g is in Kg(q).
Conversely Kg(q) implies g-1 has entries
in (q/b^2) Ohat, by applying it to b times
the standard basis. Integer-indexed sets
m Ohat form a neighborhood basis at zero
in the finite adele matrix ring (only
finitely many primes need specified powers).
These comparisons prove equality of the
source topology topf_basis/topf_open and
the usual restricted-product unitary
matrix topology. The inverse is
J^-1 g* J, so inverse continuity follows
from the matrix formula. The congruence
topology also shows Kset is compact: it
is a closed subset of matrices with entries
in b^-2 Ohat, characterized by unitary and
lattice preservation for g and its inverse.
The adjoint formula supplies a two-sided
inverse on the unitary locus (a left
inverse of a square matrix over a
commutative ring is a two-sided inverse).

The modulus g=B.g is positive, since it is
a product of two positive primes. All
reference flag vectors e0,z0,bw are in L_f
by vectorsInLattice. Therefore Kg(g) subset K2
directly from K2cong: differences of
these vectors lie in g L_f and satisfy
the indicated InMod conditions with
zero flag term. The principal Kg(g)
is a compact open subgroup: the
stabilizer acts on L_f/g L_f, the
principal subgroup is the kernel of
that action and is open by topf_open.
It is then closed in Kset. Put

$$
K_* = x_u K_g(g)x_u^{-1}.
$$

This compact open subgroup lies in
x_u K2 x_u^-1. It suffices for the
construction of SCompact and NOinf
without assuming any character property
of K2. When hK=LevelSubgroupCharacter
is given, K2 is a subgroup, open since
it contains Kg(g), closed since an open
subgroup has open complement, and
contained in compact Kset. The actual
Ku is H_f intersect x_u K2 x_u^-1.
The actual NOinf is the real projection
of diagonal N(F) whose finite part is
in x_u K2 x_u^-1. Neither of these
level conditions can be discarded.

## 4. Finite-place density, with a rational lift

Write A_f for A_F,f in this section.
The diagonal F is dense in A_f: for
a in A_f and a neighborhood a+m Ohat_F,
choose positive integer D with D a
in Ohat_F. The finite quotient
Ohat_F/(Dm)Ohat_F is O_F/(Dm)O_F
by local completion and the Chinese
remainder theorem. Choose b in O_F
representing D a there. Then b/D
belongs to the specified neighborhood.
This also proves density in every finite
dimensional F-vector space by choosing
a basis and approximating each coefficient.
In particular, n_1(F) is dense in
n_1(A_f) with its actual matrix topology,
by the rational linear identification in
section 2. Polynomial exp and log are
continuous mutually inverse maps in
this topology (all denominators are
fixed nonzero elements of F).
Thus

$$
\overline{N(F)}^{\,N_f}=N_f .
$$

More precisely, for each n_f in N_f
and each open neighborhood in the
ambient G_f, take its preimage under
exp in n_1(A_f). Choose rational Y
in it. Then exp(Y) is a rational
unitary matrix satisfying the N
conditions both at real and finite
places, and its finite component is
in the required neighborhood.
This is NDenseAt (and the source
NDense), not strong approximation
for an arbitrary reductive group.

## 5. Real cocompactness at the prescribed finite level

For each d from 1 through 2r choose
an F-linear complement L_d to
n_(d+1) in n_d, and an F-basis of L_d.
These are rational linear spaces;
the coefficients in a chosen basis
are coordinates over F. There is a
positive integer m, common to these
finitely many basis vectors, such that
for every d and every Y in m times
the O_F span of its basis vectors,
exp(Y)_f belongs to K_*.
To see this, K_* is an open identity
neighborhood, so contains Kg(q)
for some q by topf_basis. All entries
of the finitely many basis vectors
have a common denominator. The
finite polynomial for exp(Y)-1 and
exp(-Y)-1 has no constant term,
so by making m divisible by that
denominator, the factorials and the
integer b^2 q from section 3, both
matrix differences are in b^2 q Ohat.
Then exp(Y) belongs to Kg(q) by
section 3. This argument covers the
bad primes including 2 and those
dividing T; it assumes neither an
integral exponential chart nor a
unit determinant of the chosen basis.

Let Gamma_N be the real projection
of rational N elements whose finite
component lies in K_*. It is a
subgroup contained in NOinf.
It is discrete: finite components
in a compact set have uniformly
bounded denominators, so their
rational matrix entries belong to a
fixed fractional O_E lattice. The
archimedean embeddings are a
discrete lattice in the product
matrix space (the source changes
of basis are fixed invertible maps).
The rational element is uniquely
determined by its real projection.
With hK the same argument proves
the actual NOinf is a discrete subgroup,
since the full conjugated level
is then compact.

The embedded m O_F basis lattice
is a full real lattice in each
L_d tensor_F F_infty, by the
Minkowski embedding of the totally
real field. Choose a compact
fundamental parallelepiped Q_d
for it. For x in N_d(infty), the
projection of log x to L_d(infty)
can be written Y+Z, with Y in that
rational lattice and Z in Q_d.
Modulo N_(d+1), exp(Y) and exp(Z)
have sum of these coordinates,
so

$$
x=\exp(Y)\,x'\,\exp(Z),
\qquad x'\in N_{d+1}(\infty).
$$

Indeed take x'=exp(-Y)x exp(-Z);
the layer computation gives membership.
The rational factor exp(Y) belongs
to Gamma_N by construction, and
the final factor is in the compact
exp(Q_d). Iterating through the
finite filtration N_(2r+1)={1}
gives the compact set

$$
C_N=\exp(Q_{2r})\cdots\exp(Q_1),
\qquad N_\infty=\Gamma_N C_N .
$$

The order of the compact factors
is reversed relative to the successive
rational corrections, since at each
step x' is reduced in the middle.
For r=0 take C_N={1}. This proves
NOCocompact in precisely the actual
NOinf with the required finite
level, and in fact for the smaller
principal-level subgroup. The real
cocompactness argument is distinct
from finite-place density: it uses
integral coefficients in a fixed
finite level and compact real
remainders, not density at infinity.

## 6. Finite classes of the positive-definite complement

We now prove the class finiteness for the actual H,
rather than invoke compactness of its real group as
if that alone gave finite adelic classes. Choose a
full O_E lattice M in W (an E-basis gives one).
If W=0 the group is trivial and the following
argument is unnecessary. By section 1, W is positive
definite at every real place. On its underlying
rational space use the positive-definite symmetric
bilinear form

$$
B(w,w')=a\,\mathrm{Tr}_{E/\mathbb Q} h(w,w')
$$

where a is a positive integer chosen so that
B is integral on M. Existence follows from finite
generation and rationality of the traces.
The trace is real and symmetric by CM conjugation;
positivity is the sum of positive local Hermitian
norms. For h_f in H_f let

$$
M(h_f)=W\cap h_f\widehat M
$$

where the intersection is diagonal in the finite
adeles of W. The commensurability and CRT
argument in #704 proves this is a full finite
O_E lattice and its completions are exactly
h_f Mhat. The form B is integral on it:
the finite adele trace pairing is preserved by
h_f, so its values on the completed lattice
are in the product of Z_p, hence rational
values on M(h_f) are integers. In particular
every nonzero vector has B-length >=1.

The real Euclidean covolume in the B metric
is the same for all these lattices. To see
this, identify W with a rational space of
dimension d=2[F:Q] dim_E W. At every rational
prime p, the determinant of the Q_p-linear
action of h_f is the product of the norms
of its E-local determinants over primes
above p. Since h_f preserves the Hermitian
form, conjugate(det) det=1 in the finite
E algebra; its norm from E to F is one,
and the further norm to Q_p is one.
This includes pairs of conjugate split
primes, which must be considered together.
The local lattice volume ratios are thus
one. The global ratio is the product of
the local ratios: take the common finite
index intersection M intersect M(h_f)
and factor each finite additive index
over rational primes. This proves the
assertion for covolumes in the fixed B
metric. Denote their common value by D0>0.

For completeness, Minkowski's second theorem
in real Euclidean dimension d states that the
product of the successive minima of a full
lattice for the unit ball is at most
2^d times its covolume divided by the
unit-ball volume. Here each minimum is
>=1 and the covolume is D0, so the largest
minimum is uniformly bounded. Choose d
independent lattice vectors with lengths
bounded by twice this bound. The Z-span
of these vectors has covolume at most
the product of their lengths, so its
index in the full lattice is a positive
integer bounded independently of h_f.
Every superlattice of Z^d of index
at most J is contained in (1/J!)Z^d
because each finite quotient has order
dividing J!. There are finitely many
such intermediate subgroups, and each
is a full free Z lattice with a chosen
basis. Expressing M(h_f) in the coordinates
of the d independent bounded vectors
thus gives a Z-basis of M(h_f) with
uniformly bounded B-lengths. This derives
the required bounded bases from the
successive-minima theorem, not from
a global free O_E basis assumption.

The integral Gram matrix of any such
basis for B has bounded entries by
Cauchy-Schwarz, hence finitely many
possibilities. Also choose a fixed
integral Z-basis of O_E, and consider
the action matrix of each of its
elements on the Z-basis of M(h_f).
These action matrices have integer
entries since M(h_f) is an O_E lattice.
They are uniformly bounded: the
basis matrix in fixed B-orthonormal
real coordinates has bounded operator
norm and absolute determinant D0,
so its inverse is uniformly bounded
by the singular-value product; each
fixed O_E multiplication has a fixed
finite operator norm. Conjugating it
by the basis matrix gives the stated
bound. Thus the simultaneous Gram
and action data have finitely many
possibilities.

Two lattices with identical data
have an isomorphism taking the
chosen Z-basis to the other one.
It preserves B and commutes with
the O_E action, hence is E-linear
on the rational spans. It preserves
the full E-valued Hermitian form:
for all c in E, preservation of
B(w,c w') gives equality of traces
of c times the two Hermitian values.
The trace pairing on the separable
field E is nondegenerate. Therefore
this isometry lies in H(F).
We have proved finite H(F)-orbits
of these lattices.

The reference lattice stabilizer
K_M in H_f is compact open. In an
E-basis of W its finite matrix
description is exactly as in
section 3 for the full lattice M;
its topology agrees with that of
the subgroup of G_f by the
rational block extension
h->identity on the frame plus h on W.
The full local completions identity
shows that the H(F)-orbits of
M(h_f) correspond exactly to the
double cosets H(F)\H_f/K_M.
Indeed M(h'_f)=eta M(h_f) gives
h'_f Mhat=eta_f h_f Mhat,
so h'_f belongs to eta_f h_f K_M;
the converse is immediate.

The open subgroup K_* intersect H_f
has an open intersection with K_M
of finite index in K_M, by compactness
and the open coset cover. Refining the
finite double coset cover by this
finite index yields finitely many
representatives h_j with

$$
H_f=\bigcup_{j=1}^{J}
 H(F)_f\,h_j\,(H_f\cap K_*).
$$

Since H_f intersect K_* is contained
in the source Ku when hK is given,
this proves the actual ClassFin for
the double cosets of iotaF(Gam) and Ku.
The diagonal H(F) identifies with Gam
by section 1, not an independent
finite-place rational surrogate.
No uniform class-number bound in
D or u is asserted. This class finiteness
proof uses the positive-definite complement
specific to X; an indefinite complement
would not give the positive B argument.

## 7. Assemble compact adelic reduction with the actual order

Use the same principal-level subgroup K_* throughout,
the real compact set C_N of section 5, and the
finite representatives h_j of section 6.
Define the compact sets

$$
C_H=\bigcup_{j=1}^{J}h_j K_*,
\qquad C_S=(C_N H_\infty)\times(K_* C_H).
$$

They are compact by finite union and continuous
multiplication. It is not necessary for all of C_S
to lie in S, although the representatives obtained
below do lie there. Take any y=(y_i,y_f) in
S_infty times S_f. By the local factorization,
write y_i=h_i n_i and y_f=h_f n_f.
Choose eta in diagonal H(F) and a representative
h_j with eta_f^-1 h_f=h_j kappa=a_f,
where kappa is in H_f intersect K_*.
Let a_i=eta_i^-1 h_i, which belongs to H_infty.
Normality of N gives

$$
\eta^{-1}y=(m_i a_i,m_f a_f),\qquad
m_i=a_i n_i a_i^{-1},\quad
m_f=a_f n_f a_f^{-1}.
$$

Use NDenseAt with the open neighborhood
m_f K_* of m_f, equivalently the set
of w such that w^-1 m_f belongs to K_*.
Choose diagonal nu in N(F) with
nu_f^-1 m_f in K_*; its infinite component
need not be bounded. Now apply the real
cocompactness at the same level to obtain
diagonal gamma in N(F) with gamma_f in K_*
and c_N in C_N such that

$$
\nu_i^{-1}m_i=\gamma_i c_N .
$$

Then set

$$
\begin{aligned}
\sigma&=\eta\nu\gamma\in S_{\rm rat},\\
c&=(c_N a_i,(\gamma_f^{-1}\nu_f^{-1}m_f)a_f).
\end{aligned}
$$

The finite residual before a_f lies in K_*
because both gamma_f and nu_f^-1 m_f do.
Also a_f is in C_H and a_i is in H_infty.
Thus c belongs to C_S. Direct multiplication
in the displayed order gives y=sigma c in
both components; no commutation of the
rational factors is used. This proves the
exact source SCompact:

$$
S_\infty\times S_f=S_{\rm rat}(C_S\cap(S_\infty\times S_f)).
$$

In particular the quotient by the diagonal
rational stabilizer has compact representatives.
The choice of nu precedes the real reduction:
using a real correction first would not
control the new real component of nu.
Using the smaller principal subgroup K_*
ensures the constructed cover does not
depend on proving character multiplicativity.
This is the same factor order as the source
RightInvOfLattice.sCompact_of.

## 8. Column bound, rational character and fundamental domain

Given hK, the finite representatives above
also cover the actual Ku double cosets.
For T in Cu, evaluate T at (1,h_j) to get
a linear functional L_j on the finite-dimensional
space Vpi u (finite dimensionality is part
of HidaSetting). Its operator norm is finite.
For any h_f=eta_f h_j kappa with eta diagonal
H(F), kappa in Ku, the defining column covariance
and the unitary representation piRep give

$$
T(\xi)(1,h_f)
=\psi_K(\kappa)L_j(\pi_{\rm Rep}(\eta_i^{-1})\xi),
\qquad
|T(\xi)(1,h_f)|\le\|L_j\|\|\xi\|.
$$

The level character has absolute value one
by hK; the real operator is isometric by
the specified piU_rep. Taking the finite
maximum (or sum) yields ColBound with
constant depending on T and X,u, not h_f.
There is no uniform bound over all T claimed.

The finite additive character is automatically
unit modulus on the whole finite scalar ring:
for any scalar a_f choose positive integer
m with m a_f integral. Then psiEf(a_f)^m
=psiEf(m a_f)=1 by additivity and psiEf_int.
Hence PsiUnit holds. For a rational nu in
N(F), write

$$
a=\frac1g\sum_{b=0}^{r-1}
h(f_b,\nu\,\mathrm{nxt}(e,z,b))\in E .
$$

The finite character is psiEf of the
diagonally included a, by base change.
The infinite character is psiEinf(a):
the rational Hermitian transport gives
the embedded root coordinates and CM
conjugation becomes complex conjugation.
The modulus g is a rational integer,
so conjugation fixes it. By psiEf_rat
their product is one. This proves PsiProd.
The same scalar formula with an empty
sum handles r=0.

The ambient rational subgroup is countable
because E is a number field. It is discrete
in G_A: in a compact finite neighborhood
its rational matrices have uniformly bounded
denominators, giving a discrete Minkowski
lattice at infinity. A sufficiently small
real neighborhood of identity then excludes
every nonidentity rational point. This
also implies the subgroup is closed:
choose an identity neighborhood V with
V^-1 V meeting it only at identity;
each translate of V contains at most one
of its points (shrink symmetrically for
the corresponding right or left quotient).
A limit point must equal that single point.
The same applies to the subgroup Srat.
The ambient group is locally compact,
Hausdorff and second countable from the
finite restricted-product and finite real
matrix topologies. Its finite topology
agrees with the source by section 3.

For each x in G_A choose an open
neighborhood W of x with W W^-1
meeting Srat only at identity. This
is possible by continuity at (x,x)
and discreteness. Distinct elements
of W cannot be in the same left
Srat orbit. Second countability
gives a countable cover W_j by
such neighborhoods. Set

$$
F_S=\bigcup_j\left(W_j\setminus
                  \bigcup_{i<j}S_{\rm rat} W_i\right).
$$

The rational group is countable and all
its translates of each W_i are open,
so F_S is Borel. Each orbit meets the
first W_j that it encounters exactly
once, and no later layer. Hence F_S
is an exact left fundamental domain.
For the specified left Haar measure,
the countably many rational translates
are measurable, pairwise disjoint and
cover the group. Thus it satisfies
the source SratFund measure condition.
This is independent of the compact
reduction of S itself; F_S is a
domain in the full ambient G_A.

## 9. Consequence and remaining boundary

The source IUnfold(hK) is an implication:
given MultPoly, WuDecay and PhWellDef,
for each column T, compact Omega and
measurable Srat fundamental domain Fs,
the multiplicity-weighted L1 integral
of Ph over Fs is finite. This is not
an assertion of PhWellDef itself.
The proof of #704 section 8 used
SCompact as its remaining arithmetic
compact-reduction hypothesis. Sections
1--7 now supply it for the actual
groups; section 3 gives the required
compact open K2 given hK; section 8
gives ColBound, PsiUnit and SratFund.
Equivariance and Haar witnesses are
the specified HidaSetting data, and
the weight is measurable as in #704.
Therefore IUnfold is reconstructed
as exactly that implication. Combining
with #704's MultPoly and SinfSection
and #702's weighted decay in its
established scope gives the finite
integral once PhWellDef is available.
This does not infer the existence of
the source setting, general Bessel
uniqueness, or any unproved premise.

The remaining next boundary is
RH_A26_FOLD_WELL_DEFINEDNESS_AND_REPRODUCTION_OPEN:
actual finite flag level splitting KsetSplit,
UnipotentConjugateInLevel and PhWellDef,
measurability, rational covariance and
reproduction needed for FoldOK, then
InHH and the global uniform estimates.
RatLevi, PsiProd and SratFund now have
the conventional proofs above. No
uniform estimates in D,u are implied
by the fixed-setting compact reduction.
This is not independent certification
or a fresh replay of the original Lean
archive.
