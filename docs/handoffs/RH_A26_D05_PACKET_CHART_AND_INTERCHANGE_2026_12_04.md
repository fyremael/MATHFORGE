# RH-A26 D05: quadratic nilpotent chart and absolute packet interchange

2026-12-04. Continues the admitted BesselNVG reconstruction (#677, #680,
#683, #686) and the weighted coefficient tranche #664. The companion
manifest identifies 34 files byte-for-byte against the locked original
archive SHA256 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc
(capture 9cbf91d3d02340f38e683b579a54d3ba).
Conventional mathematical reconstruction, not a new Lean replay or
independent certification. The source quotient-measure witness and
standard Haar and Schur orthogonality facts remain inputs.

## 1. The precise exponent and why a different chart matters

In the actual Witt signature let n=2r+k+1, with middle Hermitian matrix
D=diag(1,...,1,-1) of size k+1. Put

$$
H=\begin{pmatrix}0&0&I_r\\0&D&0\\I_r&0&0\end{pmatrix},
\qquad N_H=4n^2\sqrt{2(r+1)}.
$$

Here the final r basis vectors are indexed by the paired first-block
indices, not in their physical reverse order. H is selfadjoint and
unitary. The source opn is the Euclidean operator norm.
The earlier exponential-logarithm chart gave the bound 2rn^2 on the
Haar volume growth exponent, sufficient for the large-gap Capelli
step but not sufficient to infer NIntDecay at the prescribed N_H
for arbitrary r. We reconstruct the actual sharper block chart.

The level-triangular N description from #677 and #683, expressed
in the paired indexing, consists of matrices

$$
m=\begin{pmatrix}A&B&C\\0&I&E\\0&0&F\end{pmatrix}
$$

with A upper unitriangular, F lower unitriangular, and m*Hm=H.
Block multiplication of this last identity gives exactly
A*F=I, B*F+DE=0, and C*F+F*C+E*DE=0, plus adjoints
and the fixed middle-block identity. Therefore for arbitrary
upper unitriangular A, arbitrary complex r by (k+1) matrix B,
and arbitrary skew-Hermitian r by r matrix K, set

$$
\begin{aligned}
F&=(A^{-1})^*,& E&=-DB^*F,\\
M&=K-\tfrac12 E^*DE,& C&=AM.
\end{aligned}
$$

These give an element of N, since the three displayed block
conditions hold, and F is lower unitriangular. Conversely
recover A,B from the blocks and set M=F*C, K=(M-M*)/2.
The three conditions force all the other blocks and formulas.
This proves both inverse identities (the source phi0/psiC/psiR).
The real coordinates consist of the strict upper entries of A,
all entries of B, the strict upper entries of K, and the imaginary
diagonal of K. The real dimension is

$$
d=2r(r-1)+2r(k+1)+r=2r^2+2rk+r.
$$

The inverse of A is a finite polynomial in A-I; every chart
map and inverse coordinate is polynomial in real coordinates.
The chart is a homeomorphism onto N, a closed subgroup;
it is also a measurable embedding. When r=0 the domain and
N are singletons with positive point mass.

## 2. The Haar shear

Fix m0 in N with blocks A0,B0,C0,E0,F0. Multiplying m0 m gives
A'=A0 A, B'=A0 B+B0, F'=F0 F, and
C'=A0 C+B0 E+C0 F. Since F0*A0=I,

$$
M'=F'^*C'=M+F^*F_0^*(B_0E+C_0F).
$$

Thus the K coordinates are translated by the skew part of the
second term, depending only on A,B and not on K. In A and B
coordinates, the change in row a depends only on rows c>a,
since A0 is upper unitriangular, and on constants. Order the
rows in decreasing order, then all K coordinates. Left
multiplication is a triangular translation shear with identity
diagonal real Jacobian: each new coordinate equals the old
coordinate plus a polynomial of earlier coordinates. It has
a triangular polynomial inverse; successive changes of variables
or Fubini for nonnegative functions show that Lebesgue measure
is preserved. This proves the source lmul_coord and shear_mp
mechanism, rather than assuming that polynomial coordinates
automatically preserve Haar measure. Chart pushforward is
nonzero, locally finite (compact preimages are compact), left
invariant, and supported on N. Every specified locally finite
Haar measure on N is a finite positive multiple of it.

## 3. Quadratic inverse growth and NIntDecay

Let R=||m||_op. The middle identity implies R>=1; every
matrix entry has absolute value <=R. Entries of M=F*C are
bounded by r R^2 by the triangle inequality for the r-term sum.
Entries of its skew part and imaginary diagonal have the same
bound. In the maximum coordinate norm this gives the actual
source estimate

$$
1+\|\Phi^{-1}(m)\|_\infty\le(r+2)R^2.
$$

The dimension satisfies 2d<4n^2<=N_H for every k,r in scope
(including r=0). Hence N_H/2>d, and

$$
\int_N\|m\|_{\rm op}^{-N_H}\,dm
\le c(r+2)^{N_H/2}
\int_{\mathbb R^d}(1+\|t\|_\infty)^{-N_H/2}\,dt<\infty.
$$

The final integral follows by dyadic shells of volume at most
constant times 2^(jd); the geometric exponent d-N_H/2 is
negative. The scalar c is the finite positive Haar normalization.
This reconstructs NChart, NCoordHaar and NIntDecay using the
actual exponent, without the earlier coarse logarithmic estimate.

## 4. From weighted L1 to a pointwise majorant

Write G=U(H), W the compact stabilizer of z, and
c(y)=<sigma(x0)w,sigma(y)w> with unit lowest vector w.
By #664 and the normalized coefficient reconstruction,
J_c=integral_G |c(y)| ||y||^N_H dy is finite:
a fixed left translation of the diagonal coefficient costs at
most the fixed factor ||x0||^N_H. Fix the source compactly
supported bounded reproducer alpha with
integral_G alpha(g) sigma(g)w dg=w (HCReprodM, as reconstructed
in #664). The identity

$$
c(y)=\int_G\alpha(g)c(yg)\,dg
$$

follows by bounded linear evaluation of this Bochner integral.
On the compact support Omega let L bound ||g^-1||, and let
a bound |alpha|. By y=(yg)g^-1, left Haar change of variables
u=yg yields

$$
|c(y)|\|y\|^{N_H}
\le a L^{N_H}\int_G |c(u)|\|u\|^{N_H}\,du.
$$

This proves PtDecay at the precise required exponent directly
from weighted L1 and the compact reproducer; no derivative
assumption or supremum over all lowest vectors is needed.
A compactly supported reproducer on a unitary Cayley realization
transports under the group isomorphism by dividing its kernel
by the finite positive pushforward Haar normalization, as in
DecayR. Operator norms are invariant under that unitary change.

## 5. Absolute packet bounds, continuity and equivariance

Write s=hm, h in W, m in N, and define

$$
A(x)=\int_{W\times N}
c(hmx)\overline{\psi(m)}\pi(h^{-1})\xi\,dh\,dm.
$$

W is compact and normalizes N, as shown by the admissible
frame construction in #683. The simple character coordinates
are fixed by W: it fixes all paired outer basis vectors
and z, and preserves their Hermitian pairings. The character
is multiplicative on N, since each of its coordinates is
at level difference one. Haar measure on N is invariant
under conjugation by W: its positive scaling character on
the compact W is trivial. To see continuity of that
character, integrate a fixed nonnegative continuous compact
test function of positive integral, using a common compact
support for nearby conjugations and dominated convergence.
N is unimodular (the adjoint action on its nilpotent Lie
algebra has determinant one, or use the triangular filtration
in exponential coordinates). W is unimodular by compactness.
Thus product Haar is both left and right invariant on the
semidirect subgroup S=WN, and conjugation and right
translation used in the source substE preserve it.
The product map is injective because W fixes the outer
vectors and acts on the middle block while N has identity
middle block; the intersection is trivial. The product subgroup
is closed since W is compact and N is closed. Choose Haar on W
by transporting normalized compact Haar via its U(k) frame,
and Haar on N by section 2; their ambient pushforwards are
supported, nonzero, locally finite and sigma-finite. This supplies
HaarWN as well as the subsequent subgroup integrals.

Put K_W=max(1,sup_h ||h^-1||). For y=hmx,
m=h^-1 y x^-1. Since H is unitary and g^-1=H g* H,
||g^-1||=||g|| (for a nonunitary Hermitian realization,
retain the fixed factor ||H^-1||||H|| instead).
Section 4 and norm-one character/unitary compact action give

$$
\|c(hmx)\overline{\psi(m)}\pi(h^{-1})\xi\|
\le C_\phi K_W^{N_H}\|\xi\|\,
       \|x\|^{N_H}\|m\|^{-N_H}.
$$

This integrand is continuous on the supporting closed
subgroups, hence strongly measurable in the finite output
space. Compact W has finite Haar mass. Section 3 therefore
gives the required ABound, with a finite constant independent
of x (but depending on the fixed packet data).

In a relatively compact neighborhood of any x in G,
the same right side has a common integrable majorant
because ||x|| is locally bounded. Dominated convergence
gives continuity (ACont) and the pointwise integrability
gives AInt. No differentiation of the packet is needed.
For a fixed h0,m0, write h'=hh0 and
m'=h0^-1 m h0 m0. This change preserves product Haar,
and (hm)(h0m0)=h'm'. The inverse character factor becomes
conjugate(psi(m')) psi(m0), and
pi(h^-1)=pi(h0) pi(h'^-1). Thus

$$
A(h_0m_0x)=\psi(m_0)\pi(h_0)A(x).
$$

In particular the norm descends to S\G. This is AEquiv
with the actual character sign, not an assumption of
absolute convergence of an unbounded group convolution.

## 6. The local L1/L2 norm and the nonzero normalized packet

Retain the supplied quotient measure nu and its positive
finite unfolding normalization C_S, so that for
nonnegative measurable F,

$$
\int_{S\backslash G}\int_S F(sx)\,ds\,d\nu(x)
=C_S\int_G F(y)\,dy.
$$

The source quotient witness is not derived here. Write
q(x)=inf_s ||sx||. This is measurable by continuity in s
and a countable dense subset of S; it is invariant and at
least one since ||g||||g^-1||>=1 and H is unitary.
Define a(x)=integral_S |c(sx)| ds. It is finite everywhere
by the same absolute bound with a unit output vector,
continuous by dominated convergence and invariant by
right Haar invariance of S. Then

$$
\int_{S\backslash G}\|A(x)\|q(x)^{N_H}\,d\nu(x)
\le C_S\|\xi\|J_c.
$$

Indeed ||A||<=||xi||a, q(x)<=||sx||, and Tonelli and
unfolding apply. Since q>=1, this gives unweighted L1.
The same bound as in section 5 gives
a(y)<=C_a||y||^N_H. For L2 keep one a(x) inside its
integral representation; the other is invariant, hence

$$
\begin{aligned}
\int_{S\backslash G}a(x)^2\,d\nu(x)
&=C_S\int_G |c(y)|a(y)\,dy\\
&\le C_S C_a J_c<\infty .
\end{aligned}
$$

This completes the conditional L2 argument in #664 without
the former ABound premise. All integrals in the unfolding
step are nonnegative, so no circular L2 assumption enters.

The reconstructed actual BesselNVG (#683, #686) gives
x0,x and a nonzero operator integral. Evaluation on a suitable
xi gives A(x)!=0 by the absolutely integrable operator bound.
Continuity supplies a relatively open neighborhood O in G
where ||A||>epsilon>0. It has positive Haar measure.
Unfold the indicator of O: the positive integral shows that
the set of quotient points where integral_S 1_O(sx)ds>0
has positive nu measure. By equivariance its points have
||A(x)||>epsilon. Thus the L2 norm is strictly positive.
Dividing by its square root supplies the source normalization
l2SG=1; all linear reproduction identities and equivariance
are unaffected, and the weighted integral stays finite.

## 7. The exact packet interchange

The source AKindR proves a more general assertion than the
compact reproducer transfer. Let beta be a measurable scalar
kernel satisfying

$$
\int_G|\beta(g)|\|g\|^{N_H}\,dg<\infty,\qquad
\int_G\beta(g)\sigma(g)w\,dg=w.
$$

The vector integral is well defined since ||g||>=1 and w
is unit. At any fixed x, the joint integrand
beta(g)c(hmxg) conjugate(psi(m)) pi(h^-1)xi is strongly
measurable (continuous except for the measurable scalar
kernel; Haar measures are supported on the closed subgroups).
Its absolute integral is bounded using ABound at xg and
submultiplicativity:

$$
\begin{aligned}
&\int_G |\beta(g)|\int_{W\times N}
 |c(hmxg)|\|\xi\|\,dh\,dm\,dg\\
&\qquad\le C\|x\|^{N_H}
 \int_G|\beta(g)|\|g\|^{N_H}\,dg<\infty .
\end{aligned}
$$

This is the required absolute double-integral estimate, not
just a bound on the norm of the packet after cancellation.
Bochner Fubini now applies. For each (h,m), the map
v -> conjugate(psi(m)) <sigma(x0)w,sigma(hmx)v>
pi(h^-1)xi is bounded linear, so it commutes with the
vector integral reproducing w. Consequently

$$
\int_G\beta(g)A(xg)\,dg=A(x).
$$

There are two actual kernels. The compact alpha of section 4
has finite weighted integral by compact support and boundedness;
this gives AReprod. The other is the formal-degree kernel
P(g)=d_sigma conjugate(<w,sigma(g)w>).
Square-integrable Schur orthogonality for the unit vector w
gives d_sigma=(integral |<w,sigma(g)w>|^2)^-1>0 and
integral P(g)sigma(g)w dg=w, by pairing with arbitrary
vectors in the representation. Its weighted integral is
finite by the actual weighted coefficient estimate. This
gives AKind with the exact formal-degree normalization,
rather than an arbitrary convolution scalar.
The identities pass to the normalized packet by scaling.

These steps supply WlocExists in ScWlocExists, for the source
Hyp and the stated Haar/quotient and compact representation
inputs. They do not require a formal interchange of a
conditionally convergent integral.

## 8. Remaining local-to-global obligations

The preceding source-locked reconstruction supplies the
quadratic chart, NIntDecay, PtDecay, AInt, ABound, ACont,
AEquiv, AWeighted, AKind, AReprod and positive finite
normalized local packet, in the stated scope. The local
multiplicity-one route in WuDecayClosed uses the previously
reconstructed BesselMapUniq and its equivalence of map
definitions; the supplied local function must still be
identified as a Bessel map. BesselOfWPf.besselOfW_of_local_decomposition
depends on DecInf, DecLow, the source discrete_series_form_one
and bow_core (the two-point scalar comparison). Those are
not discharged merely by packet existence or convolution
idempotence. The arithmetic quotient measure witnesses,
LatCount, OmCover, SinfSection and later uniform estimates
also remain separate. No unconditional WuWeighted for the
given global function or FoldOK is asserted here.

Boundary: RH_A26_BESSEL_OF_W_AND_ARITHMETIC_SECTIONS_OPEN.
Next: reconstruct the DecInf/discrete_series_form_one local
period identity and bow_core for the given reproduced local
function, then close local-to-global weighted transfer before
the arithmetic section and counting estimates.

Source captures 50450115693f46d8856022e988fcc260 (closure),
ae424410e131484fa8709eaa7cbd37b2 (AKindR, BesselOfWPf),
a464ed4a7ee04132b7a780ebd5fc1493 (ABound and reproduction),
54ed8778bc524a5b87cd961bcd3877a9 (chart inverse and growth),
4b63324f60dc40c9b468e139036cece8 (Haar shear and continuity),
2c26f91ecb1441ea8bcd6a86a8ef9dec (normalization/nonzero),
7fe66b4099f045e9957d6c51d235e800 (exact WlocShape and equivariance).
Prior #4027 protected merge 4707246f00c923dee0a6d1c011603fce02f3a875
and deployment 47336152990 confirmed successful; tracker
#577 comment 7412190419 retains exact full-page browser evidence.
