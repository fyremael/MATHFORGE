# RH-A26 D05: identify the given Bessel function by a convolution projector

2026-12-05 UTC. Alternative conventional proof of the BesselOfW
implication needed in WuDecayAll, in the actual large-gap setting of
#664, #665, #670, #672, #683, #686 and #688. 21 source files matched
the locked original archive SHA256
9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc
(capture c549173c6b0e4a99a6273814c6d53640). The source
BesselOfWPf.besselOfW_of_local_decomposition uses DecInf, DecLow,
discrete_series_form_one and bow_core. We replace that route for the
specific L2 reproduced function, not claim a proof of DecInf or its
stronger rank-one period identity for all derived vectors.
Use the actual weighted coefficient result (in particular L1 of
the formal-degree kernel), standard Schur orthogonality,
smoothness of the lowest vector, local Sobolev embedding,
and the earlier conditional Bessel uniqueness route (#660).
No new Lean replay or independent certification.

## 1. Make the quotient measure and representation precise

Let G be the real unitary group in the source Cayley realization,
S=WN the closed stabilizer from #688, and rho(hm)=psi(m)pi(h)
its finite-dimensional unitary representation. This is a
representation because W normalizes N and fixes psi; W intersects N
trivially. G and S are unimodular, with the specified positive Haar
normalizations. Use inner products linear in the second variable.
The actual source IsQuotMeas is a measure nu on ambient matrices
satisfying nonnegative unfolding with product subgroup Haar:

$$
\int_G f(g)\,dg=\int \int_S f(sx)\,ds\,d\nu(x).
$$

Taking the indicator of the complement of G proves that nu is
concentrated on G, since sx belongs to G exactly when x does
on the supporting S. Let q:G->S\G be the quotient projection
and nu_Q its pushforward. Here S\G is a smooth second-countable
manifold since S is a closed Lie subgroup. It admits local smooth
sections tau on countably many relatively compact open sets U.
For a nonnegative measurable function phi supported in U,
choose a nonnegative compactly supported continuous function
eta on S of Haar integral one. On q^-1(U) define
f(s tau(b))=eta(s)phi(b), and set it to zero elsewhere.
By right Haar invariance on S, the fibre integral of f is
phi(q(x)), independent of representative. Thus the source
unfolding uniquely determines nu_Q on each U by these f.
In particular nu_Q is locally finite (choose compact quotient
support in U, giving compact support in G), and sigma finite.
It is the usual quotient measure: for t in G, replace f(x)
by f(xt) in unfolding, use right Haar invariance on G,
and test all such phi to obtain invariance of nu_Q under
b->bt. No invariance of the ambient representative measure
nu itself is required. Positive mass on nonempty open U
follows from a nonnegative compact test phi supported there
and the nonzero test f on G. For equivariant functions the
source norm l2SG nu agrees with the quotient norm.

Let E be the Hilbert space of square-integrable measurable
rho-equivariant sections, with equality almost everywhere
in nu_Q. Concretely the local coordinates tau identify sections
with Vp-valued functions, transition maps being unitary, so
ordinary local L2 completeness and countable patching give
completeness. The lift F to G is defined almost everywhere
by F(s tau(b))=rho(s)F(tau(b)); these lifts agree locally
almost everywhere. R(t)F(x)=F(xt) acts unitarily on E
by quotient invariance. It is strongly continuous: continuous
compactly supported sections are dense by local coordinates,
finite partitions of unity and ordinary L2 approximation.
For these sections nearby translates have support in a common
compact subset of the quotient, and their norms converge
uniformly there by continuity in local bundle coordinates.
Dominated convergence and unitarity extend this to E.

We will need an explicit bridge from quotient L2 to local
ordinary L2 on G. For any compact K in G, the fibre integral
of 1_K is uniformly bounded by
M_K=mu_S(S intersect K K^-1), finite by local finiteness.
Indeed if s0 x belongs to K, any s with sx in K satisfies
s s0^-1 in S intersect K K^-1; use right Haar invariance.
If the fibre is empty the bound is automatic.
Using unfolding with 1_K ||F||^2 gives

$$
\int_K\|F(x)\|^2\,dx\le M_K\|F\|_E^2.
$$

Consequently lifting is a continuous map into L2_loc(G).
This estimate also shows a continuous lift representing the
zero vector must vanish everywhere by full support of Haar.

## 2. The exact rank-one convolution identity

Let sigma be the actual irreducible square-integrable unitary
representation, w its unit lowest vector (smooth by the
earlier lowest-type argument). Write d>0 for its formal
degree relative to the actual Haar measure and

$$
P(g)=d\overline{\langle w,\sigma(g)w\rangle}.
$$

This is exactly eFun of the source, since ||w||=1 and
Schur gives integral |<w,sigma(g)w>|^2=1/d.
By #664 and the actual coefficient identification P is in
L1(G) in the large-gap setting. The following argument only
needs L1, not the prescribed weight or estimates for arbitrary
smooth vectors. Define convolution with left Haar by
(f*k)(y)=integral f(g)k(g^-1 y)dg. For t in G write
delta_t for its Dirac mass. Both shifted kernels are L1.
Schur orthogonality gives

$$
(P*\delta_t*P)(y)=\langle w,\sigma(t)w\rangle P(y).
$$

Indeed, expanding the integral, its integrand divided by d^2
is

$$
\overline{\langle w,\sigma(g)w\rangle}
\langle\sigma(y)w,\sigma(g)\sigma(t)w\rangle.
$$

Cauchy-Schwarz and square integrability give absolute convergence
for each y. Orthogonality evaluates its integral as
d^-1 <w,sigma(t)w><sigma(y)w,w>, proving the identity.
In particular P*P=P and the convolution involution P-star equals P, since conjugate(P(g^-1))=P(g).
For any strongly continuous unitary representation, integrated
L1 convolution is bounded by the L1 norm and multiplicative
by Bochner Fubini. Thus Q=R(P) on E is a self-adjoint
projection and Q R(t) Q=<w,sigma(t)w>Q. The same algebra
on sigma gives the rank-one projection onto Cw.
No assertion that Q has rank one on the whole quotient
representation is made; multiplicity is the later issue.

## 3. The reproduced function generates an isometric copy

Let W be the source given local continuous equivariant
function with positive finite quotient L2 norm and
pointwise absolute reproduction integral by P. View W
as a nonzero vector of E. Then QW=W in E: the pointwise
integral represents the Bochner integral in E. For a
compact K in G, the lift estimate from section 1 and
unitarity give

$$
\int_G |P(g)|\|R(g)W\|_{L^2(K)}\,dg
\le M_K^{1/2}\|W\|_E\|P\|_1 .
$$

Cauchy-Schwarz on the finite Haar mass of K gives joint
absolute L1 on K times G, so scalar/vector Fubini verifies
the pointwise identification almost everywhere there.
A compact exhaustion of G covers all local lifts.
Equality of lifts implies equality of sections: on a local
quotient chart with compact subsets, unfold a fibre test
eta of positive integral supported in S, and use equivariance.
Thus the pointwise reproduction gives QW=W without assuming
bounded evaluation on E.

For x,y in G,

$$
\begin{aligned}
\langle R(x)W,R(y)W\rangle_E
&=\langle W,Q R(x^{-1}y)Q W\rangle_E\\
&=\|W\|_E^2\langle\sigma(x)w,\sigma(y)w\rangle.
\end{aligned}
$$

The Gram identity proves that the linear rule

$$
J\left(\sum_i a_i\sigma(x_i)w\right)
=\sum_i a_i R(x_i)W
$$

is well defined, with ||Jv||_E=||W||_E ||v||.
By irreducibility the span of the sigma-orbit of w is dense.
Extend J by completeness to all H; it is an injective
bounded intertwiner, since equivariance holds on the dense
span and both actions are continuous. Its image is the closed
cyclic subspace generated by W. This is stronger than a
formal equality on finitely many translates; it supplies an
actual Hilbert representation embedding.

## 4. Smooth-vector evaluation is continuous in a finite derivative seminorm

Evaluation at the identity is not defined on arbitrary L2
classes. Establish it on smooth vectors using the lift bound.
Let X_1,...,X_D be a real Lie algebra basis, D=dim_R G.
For v smooth, intertwining and boundedness of J give

$$
dR(X_{i_1})\cdots dR(X_{i_j})Jv
=J\,d\sigma(X_{i_1})\cdots d\sigma(X_{i_j})v .
$$

Differentiation is in Hilbert norm; derivatives of smooth
orbit maps are smooth by differentiation of the group
multiplication map. The continuous lift to L2_loc gives
the corresponding distribution derivatives on G. Indeed
the left-invariant vector field at x is the derivative of
x exp(tX). Pair its difference quotient against a smooth
compactly supported test function, change variables using
right Haar invariance, and pass to the limit in local L2.
The derivative on the test function has opposite sign.
This identifies the weak derivative with the lift of J d sigma(X)v.
Iterate for every word.

Take a relatively compact coordinate neighborhood of
identity and a smooth cutoff equal to one near identity.
Coordinate derivatives are smooth linear combinations of
invariant vector fields; the product rule gives bounded
coefficients on the compact support for each fixed order.
Haar density is smooth and positive, comparable with
Lebesgue measure there. The ordinary Euclidean Sobolev
norm of the cutoff lift, extended by zero, of integer
order j is therefore bounded by a constant times

$$
\|W\|_E\sum_{|I|\le j}\|d\sigma(X_I)v\|.
$$

The finite word set includes the empty word. Use section 1
for every lifted derivative. This works in a chart about any
point and every j. For j>D/2 the Euclidean H^j estimate
controls point evaluation and yields a continuous representative.
It follows by Fourier inversion and Cauchy-Schwarz with the
integrable weight (1+|xi|^2)^(-j); Plancherel identifies the
other factor with the Sobolev norm up to a finite constant.
Taking j>D/2+l yields l continuous derivatives. Applying
this for every l and patching gives a unique smooth lift
F_v of Jv. Representatives agree almost everywhere and
therefore everywhere on overlaps by full support of Haar.
This uses standard local Lie group and Sobolev theory,
not decay estimates for general smooth matrix coefficients.

For s in S and t in G the identities
F_v(sx)=rho(s)F_v(x) and F_{sigma(t)v}(x)=F_v(xt)
hold first as measurable lifts by construction/intertwining.
Continuity and Haar null-set preservation give equality
everywhere, separately for each s,t. The same reasoning
gives linearity in smooth v. Define B(v)=F_v(1) on smooth
vectors and zero outside that domain (the source only
requires linearity on the smooth domain). Then

$$
B(\sigma(hm)v)=\psi(m)\pi(h)B(v),
$$

and for one fixed integer j>D/2,

$$
\|B(v)\|\le C\|W\|_E\sum_{|I|\le j}\|d\sigma(X_I)v\|.
$$

This is the finite real-Lie-word bound of IsCWCont,
not a Hilbert-norm bound for B. Since Jw=W and W is
continuous, F_w agrees with W everywhere. Thus
B(sigma(x)w)=W(x) for every x. This proves the required
BesselOfW implication in the actual setting with integrable P
and the source quotient witness. No appeal to multiplicity one
or a rank-one local period formula was needed. The construction
is not circular through the reference packet. We do not claim
the universal source proposition outside the established
range of the L1 kernel and other hypotheses.

## 5. Transfer to the actual function and the global tensor

Apply sections 1-4 both to the given W and the normalized
reference packet W0 from #688. They give Bessel maps B
and B0 with the exact source equivariance, smooth domain
and finite derivative seminorm. If BesselMultOne (or the
large-gap UniqGap with constant nonzero simple character
coordinates) holds, there exist a,b not both zero such that
aB+bB0=0 on smooth vectors. Since W0 is nonzero, a!=0.
Evaluation on sigma(x)w yields W=-(b/a)W0 pointwise.
The scalar is nonzero by positive L2 mass. Thus W inherits
the weighted integral and same compact reproducer.
This is LocUniq.besselUniq_core without an additional
decay estimate on the given W.

Scope correction: #660 records the source uniqueness route
through OrbitMult.uniq_of, but leaves independent stMFix,
bounded, CutLim, decay and smooth-density proofs open.
Do not treat this as an independently discharged
BesselMultOne. Retain the source theorem as input for this
transfer; this tranche removes BesselOfW, not uniqueness.
DecInf, DecLow and discrete_series_form_one also remain
open where independently needed elsewhere in the chain.

For the global W_u, the finite tensor product of local
L2 norms squared times the finite positive quotient witness
C equals one. Thus each local factor has positive finite
mass. Global formal-degree reproduction with absolute
integral splits at a point where the tensor is nonzero.
Positivity/finiteness of the product of absolute integrals
gives positive finite local factors. Vary one place with all
others fixed to obtain local absolute integrability everywhere.
Contract the tensor identity with fixed nonzero factors to
obtain local reproduction up to nonzero c_v. Since P_v is
an L1 idempotent, its integrated action on the local quotient
is a projection. Section 3 identifies it with c_v W_v, hence
c_v^2 W_v=c_v W_v and c_v=1. This is an alternative to the
pointwise double-convolution scalar proof of #664.

The previously reconstructed frame and Cayley transport
(#664, #683) puts each local factor in standard coordinates.
Representation/character transport and positive finite Haar
factors preserve reproduction when the kernel is rescaled
by the inverse Haar factor. The affine frame map
x -> Q^-1 x P compares quotient infimum norms by fixed
multiplicative constants in both directions. With uniqueness
retained, the local weighted norm at N_H is finite. Canonical
group norms are at least one, and N1<=N_H, so the required
lower exponent N1 is integrable too.

Write q_v for the infimum norm at v and q_inf for the
global infimum of the product. Approximate local minimizers
in the independent finite product give q_inf<=product q_v.
The tensor norm is the product of local norms. Under the
specified product quotient witness,

$$
\begin{aligned}
\int\|W_u(x)\|q_\infty(x)^{N_1}\,d\nu_Q(x)
&\le C\prod_v\int \|W_v(x_v)\|q_v(x_v)^{N_1}\,d\nu_v(x_v)\\
&<\infty .
\end{aligned}
$$

The integrands are invariant by norm-one equivariance.
Tonelli supplies the product with the specified C, not
equality of ambient representative measures. The product of
compact reproducing kernels is bounded with compact support;
absolute integrability of the tensor norm gives Bochner
Fubini, hence reproduction. This proves the global
WuWeighted/WuReprod implication with remaining uniqueness
and quotient/source-data witnesses, not unconditional
WuDecayOfGap or FoldOK. The product P_v is L1 by #664.

## 6. Disposition

BesselOfW in the actual large-gap reproduced L2 setting
is reconstructed by a different proof. The original DecInf,
DecLow and discrete_series_form_one are not reconstructed
here. The latter gives a stronger period identity; it is not
needed for this identification. The next mathematical
target is independent Bessel uniqueness (the #660 analytic
leaves), then the arithmetic LatCount, OmCover and SinfSection.
Boundary: RH_A26_BESSEL_MULT_ONE_AND_ARITHMETIC_SECTIONS_OPEN.

Source inspections: 9b90e51e6a6449d1accfdba1e082b5a5
(DecInfPf and BesselOfWPf); 5564ed7debc7411f8c95859dfbe0201d
(DecSm); 49606792e5b14e7780f65d942d31fd9d
(PmInduction and inputs); e3603e4038c343a989ca0c7d33f41c49
(tensor decay); 79891b2c642b4c67bcbf8e68947fc6c2
(BesselOfW and IsBesselMapSm); 23186091719f480fb0725f169d95a279,
d3fedc4d9ef14b1dae06120a9ff40ea4, 2ca7e51dc4ab445592d1360b7946c4a4,
194ff7ffc5f14a88b37b81f6e9e73b44 (quotient and transfer);
28c46fd3372246169830f3640ad947e7 (#660 scope correction).

Previous public #4043 merged 5e432c9e955d9f9eea6570c3dba6af8a20c350dc,
deployment 47352221253 success, exact protected hashes matched
(5564ed7debc7411f8c95859dfbe0201d). Live guide 247/247 and
audit 797/797 expressions at 1200 and 390, no overflow or errors
(d3fedc4d9ef14b1dae06120a9ff40ea4, 48f56c2516b44d30aaa5e919f36010fb,
45960334ac2149e7aaeda3497a41e05a). Retained manifest SHA256
0511ca02ec2e419d8f51f346b4f1838cfbe9dde3a4e1e7d0664b26bfea3e7653
at ~/gcl-evidence/RH-A26/publication-paint-4043.
