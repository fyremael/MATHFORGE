# RH-A26 D05: exact identity-cell Gram normalization

2026-12-07. Successor to #709, tracker #577.
29 locked archive members matched, capture
2a3d60877b574ca2b4140ca1515e5aac; original archive
SHA256 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc.
Conventional reconstruction of the identity-cell
calculation for the specified Full record, not
a new assertion of FullExists, KExpansion,
uniform off-cell bounds, or certification.
Use the actual HidaSetting, #704/#706/#708/#709.

## 1. Haar and exact fundamental domains

Write N,H,S=NH for the actual real groups
of a fixed word u; N(F),H(F) are the rational
groups identified in #706. Write W=Wu,
V=Vpi u, d=dim_C V, pi=piU, psi=psiInfU.
The given representation and tensor data
make d positive (also ||W|| squared has
integral one). H is compact and N is
unimodular by #688/#706. Their specified
nonzero sigma-finite invariant measures
muN,muH supported on the closed subgroups
are positive multiples of Haar. To justify
this even for the source IsHaarOnSet, let
lambda be a two-sided Haar on either subgroup
and mu the specified restricted measure.
For nonnegative measurable f,h use Tonelli on
f(x)h(x^-1 y) against mu(x)lambda(y).
Left invariance of mu and two-sided invariance
of lambda give

$$
\mu(f)\lambda(h)=\lambda(f)\mu(h\circ\mathrm{inv}).
$$

Choose f with positive finite mu integral
and finite lambda integral by sigma-finiteness
and a compact exhaustion; h can be a compact
neighborhood indicator of finite positive
lambda mass. The equality forces lambda(f)>0
and gives mu a positive finite multiple of
lambda by varying h. Thus compact conjugation
by H preserves muN (continuous modulus
homomorphism from compact H to positive
reals), and 0<muH(H)<infinity.

For any discrete countable Gamma_N in N, exact
Borel left fundamental domains in G_inf
exist by the first-neighborhood construction
of #706. The restriction to N is an exact
domain in N. More generally, for any exact
source IsSFund Omega for Gamma_N, the set

$$
Q_y=\{n\in N:n y\in\Omega\}
$$

is an exact fundamental domain in N:
the existence/uniqueness clauses of IsSFund
on G_inf applied to n y give both clauses
on N. Partition any two such domains by
intersections of translates, and use left
invariance of muN and countable additivity.
Their measures are equal, even if infinite.
In particular muN(Q_y)=muN(Omega), using
support of the measure. This is fund_vol,
without confusing the full real measure of
Omega with its measure on N.

If Gamma_N is cocompact, that common mass
is finite positive. For finiteness, select
the first representative in a compact
covering set C_N of N using the countable
Gamma_N enumeration and an exact Borel
domain, or partition C_N by its intersections
with translates of the domain. In the latter
argument the translated pieces cover the
domain, so its measure is at most muN(C_N).
For positivity, countably many translates
of a null domain could not cover the nonzero
Haar space N. This applies to all rational
unipotent groups with finite part in any
compact open subgroup of N_f: the polynomial
filtration and denominator clearance of #706
give cocompactness and bounded denominators
give discreteness, even for conjugated levels.
It applies to NOinf, hence to Y.FN u. Combined
with positive finite volK2 (#708), this gives
VolPosC and the positive constant

$$
c_0(u)=\frac{\mu_f(K_2)\mu_N(F_N)\mu_H(H)}{d}.
$$

Here muN(F_N) means the specified measure
on G_inf supported on N. No uniform bounds
over D or u have been deduced.

## 2. Actual compact representation and Schur average

The orthonormal frame wfr identifies H with
the product over infinite places of U(k),
by the rational complement construction in
#706. Each unitary matrix at one place can
act on the corresponding positive complement,
fixing the hyperbolic frame and z, while
acting as identity at all other places.
The actual piLoc_type supplies irreducibility
and unitarity of the local representations.
The map tensU, with product inner product
and spanning pure tensors, extends uniquely
to a unitary identification of the ordinary
finite Hilbert tensor product with V:
the squared norm of a finite linear
combination of pure tensors equals its
tensor-product squared norm, by expanding
the given inner identities. Its span is V.
Under this identification tensU_equiv is
the product action. Irreducibility follows
directly from commutants: any commuting
operator, viewed as a matrix of blocks in
the remaining tensor factors, has every
block commuting with the first irreducible
representation and thus scalar by complex
Schur (an eigenspace is invariant). It is
identity on the first factor tensor an
operator on the remaining factors. Iterate
to obtain only scalar operators. The
orthogonal projection onto any invariant
subspace commutes because the group acts
unitarily with inverses. Hence PiIrr holds.

For v in V, let R(v,w) be the source rk1:
R(v,w)xi = v <w,xi>, with conjugate-linear
first inner argument. The compact average

$$
B(v)=\int_H R(\pi(h)v,\pi(h)v)\,d\mu_H(h)
$$

is a finite-dimensional operator integral,
commutes with H by left invariance, and has
trace muH(H)||v||^2. Schur therefore gives
B(v)=muH(H)||v||^2 I/d. No probability Haar
normalization is silently imposed.

Use the actual quotient witness nuQ_weil and
the given W normalization int ||W||^2 dnuQ=1.
For Omega as in section 1 with finite
covolume, apply the nonnegative unfolding
to the indicator of Omega times ||W||^2.
The character has modulus one and pi is
unitary and trivial on N. Therefore

$$
\int_{\Omega}\|W(y)\|^2\,d\mu_\infty(y)
=\mu_N(\Omega)\mu_H(H).
$$

This proves Bochner integrability of the
rank-one operator, whose norm equals ||W||^2.
For an arbitrary pair of test vectors, use
the same unfolding for the corresponding
matrix coefficient, justified by this norm
bound (or for each positive quadratic form
then polarization). The n integral of the
indicator of Omega at n h x is muN(Omega),
and the unit phases cancel in R. The h
average is precisely B(W(x)). Thus

$$
\int_\Omega R(W(y),W(y))\,d\mu_\infty(y)
=\frac{\mu_N(\Omega)\mu_H(H)}{d}\,I_V.
$$

This is oo_eq with the actual normalizations.
If gamma^-1 is in N, the source equivariance
W(gamma^-1 y)=psi(gamma^-1)W(y) gives

$$
OO(\Omega,\gamma)
=\overline{\psi(\gamma^{-1})}
 \frac{\mu_N(\Omega)\mu_H(H)}{d}\,I_V.
$$

The conjugate is required by the second
slot of rk1. This proves oot_eq whenever
the indicated fundamental subgroup and
covolume hypotheses hold.

## 3. Exact triviality of the finite-level rational stabilizers

Fix h in H_f and eta in H(F) with
h^-1 eta_f h in Ku. Put c=h x_u.
Then s=c^-1 eta_f c belongs to K2.
The rational lattice Lambda_c=V_E intersect
c L_f has exactly the specified local
completions by #704; eta preserves it
because s preserves L_f. Its intersection
with the rational positive-definite
complement W_rat of the fixed hyperbolic
frame and z is a full O_E lattice in
W_rat. The group of isometries of this
lattice is finite: in the Minkowski
embedding, the sum of the positive local
Hermitian norms is a positive definite
real quadratic form preserved by the
isometries. Each vector in a fixed integral
Z-basis has only finitely many possible
images of its prescribed bounded norm
in a discrete lattice. Images of the
basis determine the map. Thus eta, which
fixes the other rational summands, has
finite order. This is GamFinKu.

We show that this finite order is trivial.
Let p be either of the two distinct
rational primes dividing the source modulus
g. Work in the product of local integer
rings above p, and then reduce modulo
their maximal ideals (all occurrences
of congruence mod g may be reduced
further in this manner). This product
is stable under CM conjugation.
The reference frame e0,f0,z0 agrees
modulo g with the exact transported frame
c^-1 e,c^-1 f,c^-1 z, by basisApprox,
xu_z and the fact that h fixes that
frame. The coprime multipliers are units
at p, so all these transported vectors
are integral here. Their Gram matrix
modulo g is the hyperbolic Gram matrix
plus the scalar -1 for z0; it is invertible.
Consequently the exact frame spans a
nondegenerate direct lattice summand
locally (the determinant of its Gram
matrix is a unit). Its orthogonal
projection is integral. The reduction
of its orthogonal complement is exactly
the orthogonal complement of the reference
frame in L_f/g L_f, or in the further
residue quotient. This follows by the
integral orthogonal projection, which
commutes with reduction. In particular
we do not identify a quotient of a lattice
intersection with an intersection of
arbitrary residue submodules without
the unit Gram determinant.

The residue complement is spanned by
the bw_i and bwd_i: latticeSpan gives
generation of the entire residue lattice,
and weightVectorsIntegral puts these
vectors in the complement. The reference
frame spans the other direct summand.
The integral idempotents ew and conjugate
ew are orthogonal and sum to one modulo
g by ew_full (the full lattice is faithful
locally, or just use this identity on the
module). The bw vectors belong to the
ew component, and the bwd vectors to the
conjugate component. The bw_dual Gram
relations are a perfect pairing between
these components: they are bases there,
since generation and the dual pairings
prove independence over the respective
residue factors. The pairing is understood
over the paired factors of the residue
ring; it is not a positive Hermitian form
over one finite field. No split condition
outside the level is used.

The conjugated element s fixes the exact
transported frame and preserves its
orthogonal complement. In the residue
complement the level condition on bw_i
therefore reads

$$
(s-1)bw_i\in\mathrm{span}\{bw_j:j<i\}.
$$

Indeed the possible e0 contribution is
zero in the complement by the direct
orthogonal splitting. So on the ew
component the action is unitriangular.
On the conjugate component unitarity
and the perfect dual pairing force the
conjugate inverse transpose of the first
action. It too is unipotent. On the
frame s acts as identity. Thus the
reduction of s at every prime over p
is unipotent (also if the complement
has dimension zero).

For a finite-order integral matrix over
a local DVR of residue characteristic p,
unipotent reduction implies its order
is a power of p. Indeed write its order
as p^a m with gcd(m,p)=1. The reduction
of its p^a-th power has order dividing
m and is unipotent, hence is identity,
since a nilpotent difference from identity
in characteristic p is killed by a
sufficient p-power. An element A of
prime-to-p finite order in the principal
kernel must be identity: if A=1+B is
not identity, choose the minimum valuation
l>=1 of the entries of B. In the expansion
of (1+B)^m-1, the term mB has minimum
valuation l, and all other terms have
valuation at least 2l. It cannot vanish.
The argument works in a local lattice
basis, since that module is free over
the DVR. As s is conjugate to eta_f and
the rational embedding into each local
field is injective, the order of eta
itself is a power of p. Applying this at
the two distinct rational primes gives
order one. This proves GamUnipKu and
NeatKu for the actual level, not for a
generic compact open subgroup.

## 4. Equal unipotent covolumes for every column

Keep the actual hK from #708 and put
U_h=N_f intersect (h x_u)K2(h x_u)^-1,
a compact open subgroup of N_f. Let
Gamma_h be the real projection of
rational N(F) elements with finite
component in U_h. By section 1 each
Gamma_h is discrete cocompact, with
covolume F(h) for the same muN.
The source NOinf is Gamma_1. For a
column rho, let c=h_rho x_u and
Lambda_rho=V_E intersect c L_f, the
actual lattice cs.lamOf rho by lat_eq.
NLam Lambda_rho (lf D (X.Fu u)) is
exactly the group of rational N elements
preserving Lambda_rho: the flag
conditions are precisely (n-1)U_(j+1)
subset U_j and (n-1)U^perp subset U.
The condition on z follows from the
latter; the rational frame maps to the
actual real and finite frames. The
converse descends by injectivity of
the real embeddings in a rational basis.
Lattice preservation is equivalent to
c^-1 n_f c in Kset by the exact
completion of Lambda_rho. For n in N_f,
normality under h_rho and #708 imply

$$
c^{-1}n_f c\in Kset
\quad\Longleftrightarrow\quad
c^{-1}n_f c\in K_2.
$$

Indeed h_rho^-1 n_f h_rho in N_f,
and x_u in Kset, so membership in Kset
is exactly the integral unipotent
condition for that conjugated element;
UnipotentConjugateInLevel supplies K2.
Conversely K2 is contained in Kset.
This identifies the actual NOcol rho
with Gamma_(h_rho), not merely with
some commensurable rational group.

For any g,h in H_f, put U_0=U_g intersect U_h.
Both indices [U_g:U_0] and [U_h:U_0]
are finite by compactness and openness.
The finite density of N(F) (#706)
makes each coset of U_0 in U_g meet
the finite image of N(F); that image
is identified with the real rational
projection by injectivity. Consequently

$$
[\Gamma_g:\Gamma_g\cap\Gamma_h]
=[U_g:U_g\cap U_h].
$$

The symmetric statement holds with h.
The smaller subgroup has fundamental
domain formed by the finite union of
left-coset translates of a domain
for the larger subgroup. By left
invariance its covolume is the index
times that of the larger group.
Comparing the common subgroup yields

$$
\frac{F(g)}{F(h)}
=\frac{[U_h:U_g\cap U_h]}{[U_g:U_g\cap U_h]}
=\frac{\mu_{N_f}(U_h)}{\mu_{N_f}(U_g)}
$$

for any nonzero Haar on N_f. Here
F(g),F(h) are positive finite by section
1, so division is legitimate. The
automorphism h of N_f by conjugation
scales its Haar by a positive modulus
D(h), multiplicative in h. Since
U_h=h U_1 h^-1, the ratio F(h)/F(1)
is D(h)^-1 (where D(h) denotes
mu_{N_f}(h U h^-1)/mu_{N_f}(U)).
In particular that ratio is a
homomorphism into positive reals.

For eta in H(F) and kappa in Ku,
U_(eta_f h kappa)=eta_f U_h eta_f^-1
since x_u^-1 kappa x_u is in K2.
The real lattice is conjugate by
eta_inf, whose action preserves muN
by compactness of H_inf. Hence
F(eta_f h kappa)=F(h). The given
Full.colReps is a finite class system;
alternatively #706 proves finiteness
of the H(F)-H_f-Ku classes. The
homomorphism F(h)/F(1) thus has finite
image in positive reals, and so is
identically one. This proves the
actual VolColC and positive finite
normalization of every column:

$$
F(h_\rho)=F(1)=\mu_N(Y.FN\,u).
$$

We used density at the finite places
and compactness of the rational Levi
at the infinite places; no equality of
finite Haar measures was assumed
without proof, nor a uniform bound
on the number of classes.

## 5. The identity cell is exactly one meeting per column

The rational carrier GCar has the actual
lattices Lambda,Lambda', an isometry gamma
with gamma Lambda'=Lambda and the source
admissibility PD. GRel is the double action
of NLam on the left and right of gamma.
RatLink identifies the point with diagonal
gamma, since a real embedding determines
the rational matrix. Write U_a=span(e_b:b<a)
and U=U_r.

The source IsIdF supplies a rational NLam
element taking the first flag vectors to
the second and the last vector to the
second modulo U. It implies InSF, i.e.
e'_a-e_a in U_a and z'-z in U. This is
invariant on the source TermQ: under DCRel
the frame is transformed by a left NLam
of the first flag and a right NLam of
the frame being transformed. If the
prefix spaces of the frame equal U_a,
both transformations change its a-th
vector only in U_a and its last vector
only in U. Prefix equality itself is
equivalent to equality of the transformed
prefix spaces, since the left operator
preserves each U_a and the right operator
preserves the frame's own prefix spaces.
The transformations are invertible with
the same triangular conditions for their
inverses. Once the prefix spaces agree,
the triangular differences and last-vector
difference are therefore preserved in
both directions. Thus every representative
of an identity term satisfies InSF.
This is the elementary flag constancy
used by isId_rat and inSF_of_isId.

For the same word, an identity term t
therefore has gamma in S(F). Suppose
it meets columns rho,rho' in the actual
sense of Meets, so their lattices are
t.lam,t.lam' and

$$
k=(h_\rho x_u)^{-1}\gamma_f(h_{\rho'}x_u)
\in K_2.
$$

Factor gamma=n eta with n in N(F),
eta in H(F) by #706. In the middle
of the conjugation displayed above,
the unipotent factor is h_rho^-1 n_f h_rho
and the compact-unitary factor is
q=h_rho^-1 eta_f h_rho'. The exact
LevelDec of #708 puts q in Ku. Hence

$$
h_{\rho'}=\eta_f^{-1}h_\rho q.
$$

By the unique class indices of Full.colReps,
rho=rho'. Now q=h_rho^-1 eta_f h_rho is
in Ku, so the stabilizer triviality
of section 3 gives eta=1. The rational
gamma belongs to NLam Lambda_rho by
its N conditions and lattice preservation.
This proves IdMeetKeyC in the actual
Full scope, and the first IdMeetOne
clause.

Two identity terms meeting the same
column have both lattices equal to
Lambda_rho and both representatives
in NLam Lambda_rho. They are equal as
GTerms: gamma'=(gamma'gamma^-1)gamma
is an allowed left NLam change, right
factor identity, so their GRel quotient
classes are equal. Conversely there is
the GCar for identity isometry at each
Lambda_rho: its PD holds by rowsOK,
since the row's prescribed lift and
frame conditions hold and the identity
matrix supplies the admissibility witness
(the congruence differences are zero).
This is the source idGTerm construction.
Every representative of that class is
in NLam Lambda_rho, since left and right
multiplication preserve membership and
so does the equivalence relation generated
by GRel. Any such representative maps
the fixed frame by an NLam, so isId
holds directly from IsIdF. Its k lies in
K2 by section 4. Thus each column has
exactly one meeting identity term; two
different columns may share that term
if their row is the same, but the term
cannot meet the pair of different columns.

For a meeting identity term the rational
isometry gamma is in NLam Lambda_rho.
Its real stabilizer ROinf is exactly
NOcol rho: its definition intersects
NLam Lambda_rho with the conjugate of
the same subgroup by gamma, and gamma
belongs to that subgroup. This identifies
ROinf with Gamma_(h_rho). In particular
it is discrete countable and cocompact
in N. Its exact Borel domain exists in
G_inf by section 1, and any FundOf
chosen by the source has

$$
\mu_N(\mathrm{FundOf}\,t)=F(h_\rho)
=\mu_N(Y.FN\,u).
$$

These are IdMeetRO and IdMeetVol.
For the phase, normality and H-invariance
of the unipotent character in #708
give

$$
\chi_2(k)=\psi_{\rm fin}(\gamma_f).
$$

On N the real character is likewise
multiplicative by the simple-root
coordinate computation of #708, and
unitary. Thus
conjugate(psiInf(gamma_inf^-1))=psiInf(gamma_inf).
The rational product identity of #706
now yields

$$
\chi_2(k)\overline{\psi(\gamma_\infty^{-1})}=1.
$$

This is exactly IdMeetPhase, including
the inverse in OOt.

## 6. The normalized identity block

For a meeting same-word pair, insert
section 2 with Omega=FundOf t in the
actual blk of TermOp. Its coefficient
is scl times volK2 times chi2(k) times
the conjugate character and the scalar
real operator. Since c0(u)>0, scl for
the same word equals 1/c0(u).
Sections 4 and 5 give

$$
\begin{aligned}
\mathrm{blk}_t(\rho,\rho)
&=\frac{\mu_f(K_2)}{c_0(u)}
 \frac{\mu_N(Y.FN\,u)\mu_H(H)}{d}\,I_V\\
&=I_V.
\end{aligned}
$$

Every other identity term in this block
is zero, and each off-diagonal column
block is zero for every identity term
by section 5. Thus the finite block sum
is the identity on the Hilbert direct
sum CM cs. There are finitely many
nonzero terms, at most the number of
columns: each nonzero term must meet
a pair and hence one of the diagonal
columns. This proves the operator HasSum
without relying on a rearrangement of
a potentially conditionally convergent
series, and establishes the same-word
IdCellDiagC in the actual Full scope.
The stronger assertion about the full
Gram matrix requires KExpansion; it
does not follow simply from this identity
part of the prescribed operator sum.

## 7. Distinct words: the mixed identity cell

Retain the Full record and the FundExists and
OOIntAll hypotheses of IdCellOffC. Fix an identity
term t for distinct words u and u'. By the flag
argument of section 5, its rational carrier gamma
preserves the common isotropic prefix spaces U_a,
acts unitriangularly on their ordered generators,
and maps the final generator z' to z modulo U.
In particular the final generators have the same
Hermitian norm, since U is isotropic and orthogonal
to them. If those norms differ there is no such term.

Conjugation by gamma maps S_u' onto S_u and N_u'
onto N_u. Indeed the conditions defining S are
the identity action on successive quotients of the
isotropic flag extended by the final generator;
N additionally acts trivially on U-perp/U.
These conditions are preserved in both directions.
On the extended flag, the matrices of gamma and
of s in S_u, written between their respective
ordered frames, are unitriangular. The first
superdiagonal of a product of unitriangular matrices
is the sum of the first superdiagonals. Therefore
conjugation by gamma preserves the simple-root
coordinate sum used in psiInf, including the final
coordinate involving z. With the same level g
in the character this proves

$$
\psi_{u'}(\gamma_\infty^{-1}s\gamma_\infty)
=\psi_u(s).
$$

On U-perp/U the induced isometry of gamma carries
the final distinguished line generator z' to z
and its positive orthogonal complement to the
corresponding complement. In their orthonormal
frames the resulting map is unitary at each real
place. Since piU' is trivial on N_u', the transported
representation

$$
\sigma(h)=\pi_{u'}(\gamma_\infty^{-1}h\gamma_\infty),
\qquad h\in H_u,
$$

is the product compact representation for u',
precomposed in each factor by an inner conjugation.
These conjugations do not change its isomorphism
class.

For distinct words, letter_inj supplies an index
where their letters differ. At each place the
source u_letter formula at the next index has
two distinct alternatives, by Del_pos, with the
same v parameter by hcW_v. Thus the two vectors
uS are distinct (uS_ne). The compact highest
weights lowK for the same all-positive signature
are obtained by the same fixed shift, so they
are distinct as well. By the highest-weight
classification of finite-dimensional irreducible
unitary representations of U(k), the local
representations are inequivalent. The tensor
identifications from section 2 and a block
decomposition with respect to the other factors
show that the two product representations have
no nonzero intertwiner: each block would have
to intertwine the inequivalent local representations.
The same is true after the inner conjugations
above.

Write F'=FundOf t and W'_gamma(y)=W'(gamma^-1 y).
The two functions transform under N_u H_u with
the same unitary scalar character, and with compact
representations pi_u and sigma. The ROinf group
in the source is a subgroup of the rational
unipotent group and preserves the full row lattice.
It is countable and discrete, by the bounded
finite denominators of lattice automorphisms and
discreteness of the archimedean Minkowski embedding.
It need not be assumed cocompact. The same
fundamental-domain comparison of section 1 gives
constant N-fibre mass b=muN(F'), possibly infinite.
By Tonelli on the norm of the rank-one integrand,

$$
\int_{F'}\|W(y)\|\|W'_\gamma(y)\|\,d\mu_\infty(y)
=\int \int_H\int_N
1_{F'}(nhy)\|W(y)\|\|W'_\gamma(y)\|
\,d\mu_N(n)\,d\mu_H(h)\,d\nu(y).
$$

OOIntAll makes the left side finite, since this is
exactly the norm integral of the rank-one operator.
If b is infinite, the product of the two norms
must vanish almost everywhere for the quotient
measure, and then the displayed integral is zero.
If b is finite, absolute integrability permits
operator-valued Fubini in the finite-dimensional
operator space. The compact average of
rk1(pi_u(h)W(y),sigma(h)W'_gamma(y)) intertwines
sigma and pi_u by Haar invariance. It is therefore
zero, by the inequivalence established above.
The common unitary phase cancels in the rank-one
operator. Multiplication by b and quotient
integration gives OOt=0.

Hence every block of every identity term for
u not equal to u' vanishes, including those
meeting columns. The sum of these operators is
zero. This proves IdCellOffC with the source
FundExists and OOIntAll hypotheses retained.

## 8. Disposition and next proof boundary

The same-word normalization and mixed-word
identity-cell vanishing reconstruct the identity
part of the source operator expansion. They
do not establish KExpansion, OOIntAll for all
terms, FullExists, nongeneric vanishing, or the
uniform estimate for the other cells.

Next: identify the slab decomposition of the
support quotient, justify the regrouping of the
absolutely convergent mixed Gram unfolding from
#709 into GTerm orbital operators, and obtain the
required integrability and amplitude invariance.
Then apply the nongeneric vanishing argument and
the uniform orbital estimates to the nonidentity
remainder. The exact boundary is
RH_A26_ORBITAL_SLAB_REGROUPING_AND_UNIFORM_BOUNDS_OPEN.

The mathematical reconstruction uses the supplied
HidaSetting and Full data, including the specified
Weil measure, local representation hypotheses,
and row and column witnesses. It is not a fresh
Lean replay or independent certification of the
original archive.
