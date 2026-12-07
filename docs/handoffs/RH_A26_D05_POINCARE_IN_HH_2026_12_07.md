# RH-A26 D05: absolute Poincare convergence, Gram unfolding and InHH

Successor to #708, tracker #577. Source lock: 27
archive members byte matched, capture
99805e2cab8943fc8a4a50de06e7cb10, archive SHA256
9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc.
We reconstruct the general FoldBound on compact
averaging regions, PoincareSeriesFinite, MemLp
and Inner, then the actual InHH and PuLinear
under FoldOK, PhProps, level normalization,
PhInt and the specified setting witnesses.
PhInt follows from the previous large-gap
coefficient integrability in its stated scope.
No independent certification or new original-source
Lean replay; no uniform estimate across settings.

## 1. Abstract unfolding without assumed convergence

Use the source notation of FoldBound,
PoincareSeriesSquareIntegrable, InHHCut and
InHHLeaf. Let G be a locally compact second-countable
Hausdorff group, mu left Haar, Gamma a discrete
subgroup, S a subgroup of Gamma. All three discrete
sets Gamma,S and a transversal D for left S cosets
in Gamma are countable: a discrete subspace of a
second-countable space has at most countably many
points. Gamma is closed: a neighborhood V of
identity with V^-1 V meeting Gamma only at 1
makes each translate contain at most one group
element. A point of the closure must then belong
to Gamma by the Hausdorff property. Its intersection
with a compact subset is therefore finite.

A fundamental domain F_S means a null-measurable
set whose left S translates cover almost everywhere
and are pairwise disjoint almost everywhere.
These conditions in the source suffice for
all the following integrals. Indeed replacing
by a Borel representative modifies countably
many translated null sets, so we may use the
completed measure or make Borel representatives.
For any nonnegative measurable f,
partitioning up to null sets and left invariance give

$$
\int_G f(y)\,d\mu(y)=
\int_{F_S}\sum_{s\in S} f(sy)\,d\mu(y).
$$

If f is S-invariant its integral over any two
S fundamental domains is the same. To see this
partition the first by intersections with the
translates of the second; translate each piece
back by the corresponding group element.
This proves the equality by Tonelli (or by
absolute integrability for complex f).
If F_Gamma is a Gamma fundamental domain,
the union of delta F_Gamma for delta in D
is an S fundamental domain: its S translates
are exactly the Gamma translates, each once.
The delta pieces are disjoint up to null sets.
Consequently for S-invariant nonnegative f,

$$
\int_{F_\Gamma}\sum_{\delta\in D} f(\delta x)\,d\mu(x)
=\int_{F_S} f(y)\,d\mu(y).
$$

All identities so far are for nonnegative
functions, allowing infinity, and use no
assumption of convergence.

## 2. Compact overlap multiplicity

For compact Omega containing identity, the
source multiplicity is

$$
m(x)=\sup_{y\in G}\#
\{\gamma\in\Gamma:x^{-1}\gamma y\in\Omega\}.
$$

It is at least one (take y=x and gamma=1).
For any nonempty set being counted, fix one
gamma_0 in it and write t=x^-1 gamma_0 y.
For all gamma in the set,

$$
\gamma\gamma_0^{-1}\in x\Omega\Omega^{-1}x^{-1}.
$$

Thus m(x) is bounded by the cardinality of the
intersection of Gamma with this compact set,
which is finite. No uniformity in x is inferred.
Left Gamma invariance follows by relabeling
gamma in the count.

For measurability, m(x)>=j, for positive integer j,
is equivalent to the existence of a tuple of j
distinct elements gamma_i of Gamma and t in Omega
such that all x^-1 gamma_i x t belong to Omega,
where we may require gamma_1=1. Indeed, normalize
the original gamma_i by right multiplying by
gamma_0^-1, and replace y by gamma_0 y=x t;
the reverse implication follows by taking y=x t.
For each fixed tuple the condition defines a closed
set in G times Omega, as multiplication is continuous
and Omega is closed. Its projection onto G is closed
because Omega is compact. The tuples are countable;
the superlevel set is their countable union of closed
sets. Hence m is Borel measurable. This proves the
needed compact multiplicity lemma, including
noncommutative order and measurability of the
supremum, not just a pointwise count.

## 3. Absolute folding and the L2 bound

Let Phi be a measurable S-invariant complex seed
with the source reproduction inequality

$$
|\Phi(g)|\le a\int_\Omega|\Phi(g\omega)|\,d\mu(\omega),
\qquad a\ge0.
$$

Put L=int_{F_S}|Phi| and M=int_{F_S}m|Phi|.
The hypothesis multiplicityLIntegral finite is M<infty.
Since m>=1, L<=M. Define the nonnegative measurable
function A(x)=sum_{delta in D}|Phi(delta x)|.
For each delta, left invariance of mu converts the
integral in the reproduction bound to

$$
\int_G 1_\Omega(x^{-1}\delta^{-1}y)
 |\Phi(y)|\,d\mu(y).
$$

Sum in delta and unfold over F_S using the first
identity of section 1. The coefficient of |Phi(y)|
in the resulting integral is

$$
\sum_{\delta\in D}\sum_{s\in S}
 1_\Omega(x^{-1}\delta^{-1}s y).
$$

The map (delta,s) -> delta^-1 s is a bijection
onto Gamma, by inversion of the unique factorization
Gamma=S D. Hence the coefficient is at most m(x).
By Tonelli,

$$
A(x)\le a m(x)L<\infty .
$$

This is FoldBound for the compact averaging
regions used here; the intermediate Tonelli bound
also works for measurable Omega with extended
multiplicity, but finiteness is only asserted for
compact Omega. Absolute convergence is pointwise,
not just almost everywhere. It proves
PoincareSeriesFinite with the exact source
quantifiers. The complex series P(x)=sum Phi(delta x)
is measurable by countable partial sums and
|P|<=A. For a new transversal each term is unchanged
by left S invariance and relabeling. Right multiplication
of the cosets S delta by gamma in Gamma permutes
them, so both P and A are left Gamma-invariant.

Use the second unfolding identity of section 1,
first with |Phi| and then with m|Phi|, which
is S-invariant since m is Gamma-invariant. This gives

$$
\int_{F_\Gamma} A\,d\mu=L,\qquad
\int_{F_\Gamma} m A\,d\mu=M.
$$

Now multiply the pointwise folding bound by A and
integrate. All quantities are measurable, and
a,L,M are finite. The source square estimate follows:

$$
\int_{F_\Gamma}|P|^2\,d\mu
\le\int_{F_\Gamma} A^2\,d\mu
\le aLM\le a M^2.
$$

This establishes PoincareSeriesMemLp, including
its two exact inequalities. Absolute convergence
and L2 do not require cancellation of complex phases.
They are consequences of reproduction and the
weighted multiplicity integral, not uniform lattice
point control. The case a=0 is covered (Phi=0).

## 4. Mixed Gram identity by double-coset unfolding

Take another seed Phi' invariant under a subgroup
S' of Gamma and with the same compact Omega
(when different compact witnesses are supplied,
take their union), reproduction coefficient a',
integrals L',M', and series P',A'. The pointwise
bound for A immediately gives

$$
\int_{F_{S'}}|\Phi'(x)|A(x)\,d\mu(x)
\le a L M'<\infty .
$$

The product A(x)A'(x) is Gamma-invariant and
measurable. By the nonnegative unfolding identity,
its integral on F_Gamma equals the displayed
integral on F_S': expand A', and use Gamma
invariance of A. The finite bound permits the
same unfolding for P times conjugate P' by
absolute Fubini:

$$
\int_{F_\Gamma} P(x)\overline{P'(x)}\,d\mu(x)
=\int_{F_{S'}}\sum_{\delta\in D}
 \Phi(\delta x)\overline{\Phi'(x)}\,d\mu(x).
$$

Let R be a double transversal S\Gamma/S'. For
each r in R, let H_r=S' intersect r^-1 S r.
The orbit of S r under right S' multiplication
is indexed by H_r\S': S r t=S r t' iff
t t'^-1 belongs to H_r. Choose a left-coset
transversal D_r inside S'. Thus the elements r t,
for r in R and t in D_r, form a transversal
for S\Gamma. The function
x -> Phi(r x) conjugate(Phi'(x))
is H_r-invariant, since r H_r r^-1 is contained
in S and H_r in S'. Regroup the nonnegative
absolute expansion first, with countable
Tonelli, and unfold the inner sum in t
from F_S' onto the H_r fundamental domain
union_{t in D_r} t F_S'. Left translate that
domain by r: the resulting domain is fundamental
for J_r=r H_r r^-1=S intersect r S' r^-1.
Replace by any source-prescribed fundamental
domain F_r for J_r, by section 1. The resulting
identity for the absolute expansion is

$$
\sum_{r\in R}\int_{F_r}
|\Phi(y)|\,|\Phi'(r^{-1}y)|\,d\mu(y)
=\int_{F_{S'}} A(x)|\Phi'(x)|\,d\mu(x)<\infty .
$$

In particular each complex orbital integral is
absolutely integrable, and their series is
absolutely convergent. Apply the identical
regrouping to the complex expansion, now with
justified absolute Fubini:

$$
\int_{F_\Gamma} P(x)\overline{P'(x)}\,d\mu(x)
=\sum_{r\in R}\int_{F_r}
 \Phi(y)\overline{\Phi'(r^{-1}y)}\,d\mu(y).
$$

This reconstructs all clauses of the source
PoincareSeriesInner. The order of the stabilizer
intersection and the inverse on the second
argument agree with stab and IsDoubleTransversal
in PoincareSeriesSquareIntegrable. No right Haar
invariance is needed for these folding theorems.
The identity is a Gram formula, not yet a
diagonal-dominance estimate or a claim of
linear independence of the columns.

## 5. Right translation on the actual automorphic quotient

For the remaining application put G=X.B.I.GA,
Gamma=rr_GF=GFset, S=Srat. The topology and
rational lattice discreteness are those of
#704/#706: the finite part is the restricted
product of local unitary groups, locally compact
and second countable (countably many places
and a countable exhaustion by finite sets of
places); the real part is a finite product of
matrix Lie groups. Use the source left Haar
product muA. It is also right invariant.
For clarity, the local unitary algebraic group
becomes GL_n over an algebraic closure of the
local field. Conjugation on its matrix Lie algebra
has determinant det(g)^n det(g^-1)^n=1.
Hence det of the local adjoint representation is
one, by scalar extension. The left-invariant
top-degree differential density is also
right invariant, since right translation changes
it by the absolute determinant of the adjoint.
This yields unimodularity at each real and
nonarchimedean place, including split places;
the standard local analytic Haar density exists
for the smooth matrix group in characteristic
zero. On the restricted product, a fixed element
lies in the product of local groups over finitely
many places times the compact integral groups
elsewhere. Haar there is a product of local Haar
measures and compact probability measures,
up to a positive constant; right invariance on
that open subgroup implies the element has
modular function one. Thus the whole product
is unimodular.

The source B.fund_spec asserts a measurable set
F=B.fund with every orbit meeting F, and null
overlap of distinct Gamma translates. This is the
exact FundBridge to the fundamental domain used
above. If a function q on G is Gamma-invariant
and nonnegative measurable, then for every g in G

$$
\int_F q(xg)\,d\mu(x)=
\int_{Fg}q(y)\,d\mu(y)=\int_F q(y)\,d\mu(y),
$$

where Fg is again a Gamma fundamental domain
and we use right invariance of mu. This proves
the quotient measure-preservation identity,
without a measurable global topological quotient
section or finiteness of the volume of F.

For an L2 class on F, a measurable representative
extends to a measurable invariant function on
G outside a null set by assigning the unique
orbit representative in F. More explicitly
enumerate Gamma, choose the first gamma with
gamma x in F, and use this Borel measurable
first-index map. The set of points with more
than one such representative is the countable
union of translates of null overlaps and is
Gamma-invariant and null. Set the extension
equal to zero there. The lift of a null set in F
is likewise null by countably many translates,
and every right translate of a null set is null.
The specified source rep need not equal the
first-index choice everywhere, but does so
outside that exceptional set. Thus for any
Gamma-invariant measurable f representing a
class v on F, the given R_spec implies that
R(g)v is represented on F by x -> f(xg).
This is sufficient for the operator argument
below. In particular each such right translation
preserves the L2 norm by the integral identity.

## 6. Reproduction survives the infinite sum

Use the actual seed Phi=Ph X u hK T from #708,
with FoldOK and PhProps. Then the preceding
abstract theorem gives pointwise absolute
convergence, representative independence,
measurability, rational invariance and L2 on
B.fund for P=Pser. In particular PuFun uses
its MemLp branch, not its fallback zero branch.
Write phi=X.ph for the source archimedean kernel
(not the compact kernel used in the folding
bound). PhProps asserts for each y absolute
integrability and

$$
\int_{G_\infty}\phi(z)\Phi(y(z,1))\,dz=\Phi(y).
$$

Assume PhInt, i.e. phi is integrable.
This is available in the established large-gap
scope: the actual local lowest-vector matrix
coefficient has the weighted L1 estimate of #664
and its transfer in #691, with weight at least one.
Multiplication by its finite formal degree and
complex conjugation preserve L1. The source
phInf is precisely the finite product of those
local kernels by ProjRows.phInf_eq. Product
Tonelli thus gives PhInt (the same implication
as WuDecayAll.phInt_of_gap). We retain PhInt
explicitly outside this coefficient regime,
and do not infer it merely from compact
reproduction or square integrability.

To pass reproduction to P, the problem is
that the original kernel phi need not have
compact support. Do not use the compact
folding bound at arbitrarily translated y
as though its multiplicity were uniform.
Instead use A, the nonnegative absolute
series, whose quotient L1 integral is L.
Replace phi by a measurable version if
necessary; all integrals are unaffected.
Define

$$
J(y)=\int_{G_\infty}|\phi(z)|A(y(z,1))\,dz .
$$

This is measurable, nonnegative and
Gamma-invariant. Section 5 and Tonelli yield

$$
\int_F J(y)\,d\mu(y)
=\|\phi\|_1\int_F A(y)\,d\mu(y)
=\|\phi\|_1 L<\infty .
$$

Hence J is finite almost everywhere on F,
and therefore almost everywhere on all G
by Gamma invariance and countably many
left translates of F covering G. At any
such y the sum of the integrals of the
absolute values of the summands is J(y).
Thus complex Fubini, followed by the
individual seed reproduction identity,
gives

$$
\int_{G_\infty}\phi(z)P(y(z,1))\,dz
=\sum_{\delta\in D}\int_{G_\infty}
  \phi(z)\Phi(\delta y(z,1))\,dz
=P(y).
$$

This is PserRph, with the required ambient
Haar almost-everywhere assertion and absolute
integrability there, not an unjustified
pointwise identity everywhere. The exceptional
set need not be empty.

On the finite side, the seed covariance
from #708 passes termwise through the
absolutely convergent sum:

$$
P(y(1,\kappa))=\chi_2(\kappa)P(y),
\qquad \kappa\in K_2 .
$$

By the exact source e_eq and the level
normalization of #708, the finite kernel is

$$
e(\kappa)=
\frac{1_{K_2}(\kappa)\overline{\chi_2(\kappa)}}
{\mu_f(K_2)} .
$$

Since the character is unitary, its product
with P(y(1,kappa)) is exactly the constant
P(y)/mu_f(K2) on K2, and zero elsewhere.
The finite kernel is integrable with L1 norm
one. The finite convolution reproduces P
at every y:

$$
\int_{G_f}e(\kappa)P(y(1,\kappa))\,d\mu_f(\kappa)
=P(y).
$$

## 7. From function identities to the specified Hilbert operators

We give a weak-operator argument to avoid
assuming that a pointwise convolution is
automatically the specified operator on L2
equivalence classes.

Let v be represented on F by a measurable
Gamma-invariant complex f on G, with f in
L2(F). Let H be a sigma-finite measure space
with measure nu and a measurable map iota
from H into G. Suppose a complex kernel
b on H is in L1(nu) and T is a bounded
operator on the source L2 satisfying the
specified weak integral identity, with
inner product conjugate-linear in its first
argument:

$$
\langle u,Tv\rangle=
\int_H b(t)\langle u,R(\iota(t))v\rangle\,d\nu(t).
$$

Here R is exactly B.R, with R_spec.
This is the source IsOpInt/IsRConvF
convention. Choose a measurable representative
of u on F, and measurable b version.
Section 5 identifies R(iota(t))v with the
restriction of f(x iota(t)), for each t.
Joint measurability holds for the resulting
integrand on F times H. For every t,
Cauchy-Schwarz and the quotient norm
identity give the bound

$$
\int_F |u(x)|\,|f(x\iota(t))|\,d\mu(x)
\le\|u\|_2\|v\|_2 .
$$

Multiply by |b(t)| and integrate in t.
This proves absolute integrability of
the paired double integral, with bound
||b||_1 ||u||_2 ||v||_2. In particular
Fubini is valid for every test class u;
no finite measure assumption on F is
needed. If the scalar convolution equals
f(x) almost everywhere, and is absolutely
integrable in t there, then

$$
\langle u,Tv\rangle
=\int_F\overline{u(x)}
   \left(\int_H b(t)f(x\iota(t))\,d\nu(t)\right)d\mu(x)
=\langle u,v\rangle .
$$

Thus Tv=v by nondegeneracy (take u=Tv-v).
This proves the two source FixesInvariantL2
implications for the actual function P.
More generally the existence of the inner
absolute convolution for arbitrary L2 f
follows by applying the same paired bound
to indicators of finite-measure sets in F
covering F, then Tonelli; an ambient
almost-everywhere convolution identity
restricts to F. Hence the argument also
gives the general statements of InHHLeaf.fix_of
when the stated weak operator and right
regular hypotheses hold.

Apply the result first to H=G_inf, b=phi,
iota(z)=(z,1), T=X.Rph. The weak operator
identity is precisely HidaSetting.Rph_spec;
PhInt and section 6 show X.Rph v=v.
Then take H=G_f, b=e, iota(k)=(1,k),
T=X.B.Re, whose weak identity is B.Re_spec.
Section 6 gives X.B.Re v=v. Consequently

$$
X.B.Re\,(X.Rph\,v)=v,\qquad
v={\rm PuFun}(T).
$$

Here the column T in PuFun is distinct from
the arbitrary weak operator used above.
The source HHX is the range of the composition
Re.comp Rph, not a new independently
defined space. The displayed identity proves
membership in that range with preimage v.
It is stronger than mere L2 membership
and does not assume that every square-integrable
automorphic function is in HHX.

Combining sections 3, 5, 6 and 7 gives all four
clauses of the actual source InHH for every
column and every valid representative set.
The linearity of Ph in T from its choice-independent
formula passes to the absolutely convergent
series, and then to the L2 classes. Thus PuLinear
also holds, and the specified linear map
Pu into HHX is reconstructed. The mixed formula
of section 4 now applies to these columns,
and indeed to pairs of words with different
rational stabilizers: take the union of the
two compact averaging witnesses; FoldOK provides
the finite multiplicity integrals for that
larger compact set.

## 8. Exact disposition

We have proved the convergence, square estimate
and Gram unfolding in the source
PoincareSeriesSquareIntegrable; FundBridge,
PserMeas, PserRph, the finite convolution identity,
both specified Hilbert-operator fixing implications,
InHH and PuLinear in the setting and decay
scope of #708 and #664/#691/#702. All arguments
use the actual weak operator specs and finite
kernel, not invented alternative projectors.
We use standard local analytic Haar densities
and the GL_n base-change of unitary groups for
unimodularity, as well as the previously
reconstructed arithmetic topology/discreteness.

The constants are fixed-setting quantities.
The source InHH implication retains FoldOK and
PhInt; in the already established coefficient
and weighted Bessel-decay scope both hold with
the prescribed HidaSetting witnesses. We do
not claim a new unrestricted setting-existence
theorem, uniform arithmetic estimates, dimension
equality, or certification of RH. The source
mixed Gram formula is ready for the estimates
of the diagonal and nontrivial double cosets.
The next exact boundary is
RH_A26_UNIFORM_GRAM_ORBITAL_BOUNDS_OPEN:
identify the diagonal block, bound nonidentity
orbital pairings uniformly for the selected
global family, and establish the source Gram
comparison and finite column consequences.
No new original Lean replay or independent
certification.
