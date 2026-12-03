# RH-A26: geometric transport and actual-data Bessel nonvanishing

Continuation of #677 (Gaussian seed and walk) and #680 (Capelli shifts).
Conventional reconstruction of TransportGeo, TransportInt, Transport
and BesselVectors/Closed. Thirty files in the companion manifest
match the locked original archive (SHA256
9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc);
comparison capture 78ee37f7a21346fd8d8b3442830be9ae.
All claims inherit the explicit source K-type shift premises of #680
(k2V/k2Vd, k3V/k3Vd), earlier coefficient and rigidity reconstructions
and standard compact representation theory and Haar/Schur facts.
No independent verification, new Lean replay or certification.

## 1. The admissible geometry

Use zero-based indices, $n=k+2r+1$, with $k\ge1$. Write the Witt
space as $L\oplus M\oplus L^*$, where L and its dual have dimension r
and M has signature $(k,1)$. The Hermitian matrix H has paired outer
basis vectors $e_j,e_{n-1-j}$ and diagonal middle block
$\mathrm{diag}(1,\ldots,1,-1)$. Thus $H^*=H=H^{-1}$.
Use the source Hermitian convention $[x,y]=y^*Hx$.
Let $G_H=\{g:g^*Hg=H\}$, and write $z,z'\in M$ for admissible
negative vectors, $T_z=-[z,z]>0$ and $T_{z'}>0$.
The compact group $W_z$ fixes all outer basis vectors and z.
The outer span is nondegenerate, hence an isometry fixing it
pointwise preserves its orthogonal complement M. Inside M,
the complement of a negative vector is positive definite of
dimension k (Sylvester inertia). Consequently $W_z\simeq U(k)$.
It is a closed subgroup; all its norms and inverse norms are bounded.
Choose the negative unit coordinate $e_{r+k}=z_0$. A frame g is
an H-isometry fixing the outer basis and taking $z_0$ to
$z/\sqrt{T_z}$. Its stabilizer coordinates are $g\mathrm{blockW}(h)g^{-1}$
with $h\in U(k)$. Existence follows from the next reflection argument.

The N subgroup is the unitary intersection of identity plus
strictly level-increasing matrices, with levels 0 through 2r
and all of M at level r. Multiplication and inversion of these
unipotents follow from the finite filtration. This is the NChart
description used in #677 and #680. With nonzero character entries
$c_0,\ldots,c_{r-1}$, put
$\ell_j(m)=e_j^*m e_{j+1}$ for $j<r-1$ and
$\ell_{r-1}(m)=e_{r-1}^*m z$ for $r>0$.
The source character is

$$
\psi_{z,c}(m)=\exp\left(i\,\mathrm{Re}\sum_{j=0}^{r-1}c_j\ell_j(m)\right).
$$

For r=0 this is identically one and N is trivial.

## 2. Explicit conjugacy, including phases

Set $s=\sqrt{T_z/T_{z'}}>0$, $x=z$, $y=sz'$, so $[x,x]=[y,y]\ne0$.
For $v=x-y$ and $\alpha=[x,v]\ne0$ define $R=v v^*H$ and
$b=I-\alpha^{-1}R$. Then $Rv=[v,v]v$, $R^*H=HR$,
$R^2=[v,v]R$, and $[v,v]=\alpha+\bar\alpha$.
Expansion gives

$$
b^*Hb=H+HR\left(-1/\alpha-1/\bar\alpha+
(\alpha+\bar\alpha)/|\alpha|^2\right)=H.
$$

Also $bx=x-v=y$ and b fixes the outer basis by orthogonality.
If $\alpha=0$, map x to -y and then -y to y; both denominators
are twice the common nonzero Hermitian norm. Their product gives
b with the same required properties. This proves the source witt
lemma without any assumption that the rank-one direction v is
nonisotropic. In particular the frame exists.

Define nonzero complex numbers by the backward recursion

$$
\delta_r=s,\qquad
\delta_j=\delta_{j+1}\frac{c_j}{c'_j},\quad j=r-1,\ldots,0.
$$

Let d scale $e_j$ by $\delta_j$, $e_{n-1-j}$ by
$1/\bar\delta_j$, and act as identity on M. Then $d^*Hd=H$.
Set $a=db$. It sends z to $sz'$ and outer basis vectors
to nonzero multiples of themselves. Thus $a W_z a^{-1}=W_{z'}$,
including the reverse inclusion by applying $a^{-1}$.
Both a and its inverse preserve levels, so conjugating a strictly
level-increasing matrix preserves the same strict condition. This
proves $aNa^{-1}=N$.

For $j<r-1$, the j-th row of a is $\delta_j e_j^*$ and
$a^{-1}e_{j+1}=\delta_{j+1}^{-1}e_{j+1}$; for the final term
$a^{-1}z'=s^{-1}z$. Consequently, writing $\ell'_j$ for the
target character coordinate,

$$
c'_j\ell'_j(ama^{-1})=c_j\ell_j(m)
$$

for each j individually. In the last term use $\delta_r=s$.
This proves $\psi_{z',c'}(ama^{-1})=\psi_{z,c}(m)$, with no
restriction on the complex phases of c. For r=0 the recursion
and outer diagonal are empty and the assertion is vacuous.

If g is a frame for z, then $g'=bg$ is a frame for z':
$bgz_0=sz'/\sqrt{T_z}=z'/\sqrt{T_{z'}}$. The diagonal d
commutes with every operator fixing the outer basis and
preserving M. Hence the compact coordinates are transported
without changing their parameter:

$$
a\,g\mathrm{blockW}(h)g^{-1}a^{-1}
=g'\mathrm{blockW}(h)(g')^{-1}.
$$

This establishes all four components of conj_data in TransportGeo.

## 3. Compact representation transport

Let $\pi,\pi'$ be admissible representations of $W_z,W_{z'}$
with the same Harish-Chandra parameter u. Pull back along g and
$g'$ to U(k). The target datum may originally be specified
using another frame $g_2$. Since $g_2^{-1}g'$ fixes the outer
basis and $z_0$, it equals $\mathrm{blockW}(h_0)$ for
$h_0\in U(k)$. Thus the target pullback in the transported
frame is the old pullback conjugated by $h_0$.
By compact highest-weight uniqueness there is a unitary
intertwiner $U_0$ between the original pullbacks; composing
with $\pi'(g_2\mathrm{blockW}(h_0)g_2^{-1})$ gives a unitary U
such that

$$
\pi'(aha^{-1})U=U\pi(h)\quad(h\in W_z).
$$

The same identity holds for inverse h. This includes arbitrary
admissible choices of frames, rather than just the chosen one.
The compact representation uniqueness used here is the
standard finite-dimensional unitary highest-weight theorem,
not an extra Bessel multiplicity-one assumption.

## 4. Haar transport and integrability

The two stabilizers and N are closed subgroups of a finite-dimensional
matrix group. Conjugation by a is a continuous group isomorphism
with continuous inverse. Pushforward takes the source supported
nonzero sigma-finite left-invariant measures to measures with the
same properties on the target. By uniqueness of Haar measure
(up to positive scale, also for the source sigma-finite supported
form), there are finite $t_W,t_N>0$ such that

$$
(a\,\cdot\,a^{-1})_*\mu_W=t_W\mu'_W,\qquad
(a\,\cdot\,a^{-1})_*\mu_N=t_N\mu'_N.
$$

The product of these pushforwards is the pushforward of the product
measure: check on rectangles and use sigma-finiteness. No invariance
of the originally chosen normalizations under conjugation is asserted.

Fix a Cayley map P with $P^*JP=H$ and observation points
$x_0,x\in G_H$. For lowest-type coefficient
$f(g)=\langle v_2,\Psi_M(g)v_1\rangle$, define the period

$$
A(v_1,v_2,\xi;x_0,x)
=\int_{W_z\times N} f(Px_0^{-1}hm xP^{-1})
\,\overline{\psi_{z,c}(m)}\,\pi(h^{-1})\xi\,d\mu_W d\mu_N.
$$

All integrands here are Bochner integrable, not merely assigned
an integral by a totalized convention. In the source GapLap regime
let $p=k+r$, $q=r+1$, $q_0=\min(p,q)$,
$b_S=2rn^2$, $b_G=2nq_0$ and $a_h=h/(8\sqrt{2q_0})$.
Sylvester inertia gives p,q from any invertible Cayley map
(or diagonalize each outer pair into one positive and one negative
vector). Since $k\ge1$, $q_0=q$. The third term in hNeed gives
$a_h-1>4\max(b_G,b_S)$. The bound in #680 for N Haar sublevels
is $O(R^{b_S})$, using the finite logarithm and Haar chart; it
also holds for WN with product Haar and all fixed translates
and fixed conjugations, using bounded inverses of W and
submultiplicativity. Thus the source IntS estimate applies at
$a_h>b_S$, including r=0. From the preceding normalized
coefficient construction and decay,

$$
|f(g)|\le C\|g\|_F^{-a_h}.
$$

For $g\in G_H$ one has
$\|g\|_F\le\|P^{-1}\|_F\|PgP^{-1}\|_F\|P\|_F$.
The scalar character has modulus one, and $\pi(h^{-1})$ is
unitary, so the vector integrand norm is dominated by an integrable
constant multiple of $\|x_0^{-1}hm x\|_F^{-a_h}\|\xi\|$.
Continuity on the closed product subgroup gives strong measurability
(the continuous image of a second-countable space is separable);
the ambient measures are supported there. This proves IntCoef
without invoking the sharper subgroup estimate or general
matrix coefficient decay outside the established gap range.

Use the change of variables $(h',m')=(aha^{-1},ama^{-1})$.
The identities in sections 2 and 3 give the integrand equality
after applying U, because

$$
x_0^{-1}aha^{-1}ama^{-1}x
=(a^{-1}x_0)^{-1}hm(a^{-1}x).
$$

The unitary U is bounded and commutes with the Bochner integral.
Writing $\kappa=(t_Wt_N)^{-1}>0$, obtain

$$
A'(v_1,v_2,U\xi;x_0,x)
=\kappa U A(v_1,v_2,\xi;a^{-1}x_0,a^{-1}x).
$$

Every observation point remains in the group. This is the exact
aaFun_data identity. In particular a reference witness survives
at the target observations $ax_0,ax$.

## 5. Independence of Cayley map and lowest compact realization

If $P_0^*JP_0=P^*JP=H$ then $b=P_0^{-1}P\in G_H$.
For every h,m in the support and group observations,

$$
P(x_0b)^{-1}hm(xb)P^{-1}
=P_0x_0^{-1}hm x P_0^{-1}.
$$

Thus replace both observations by right multiplication by b
when moving from $P_0$ to P. No Haar measure change is needed
for this step.

The integer parameter $\mu_i=\lambda_i+(n-1)/2-i$ is unique.
For two compact realizations T,T' at the same weight,
compact highest-weight uniqueness gives a unitary intertwiner
V mapping normalized highest vectors to one another (phase
adjustment if necessary). It intertwines highest-line orthogonal
projections. The compact integral defining psM then intertwines
under V, since conjugation by V preserves products, the dimension
factor and the integral. The polar formula for PsiM extends
this to every group argument. In particular coefficients for
$Vv_1,Vv_2$ equal the original coefficients. This proves
psiM_iso on the domain used here.

After applying these three transports (Cayley, data and compact
realization), BesselNZ supplies a nonzero period for some pair
$v_1,v_2$ in any specified datum. Fix its output test vector
$\xi$ for the rest of this argument.

## 6. Every nonzero prescribed lowest-type vector

The source BesselAll asks for the same arbitrary nonzero v in
both coefficient slots, not merely some pair. The period is
linear in its first slot and conjugate-linear in its second,
by absolute integrability. Bi-compact covariance gives, for
$k_1,k_2\in K$,

$$
A(\tau(k_1)v,\tau(k_2)v,\xi;x_0,x)
=A(v,v,\xi;x_0P^{-1}k_2P,xP^{-1}k_1P).
$$

The inverse on the second compact factor is supplied by the
adjoint of its unitary action, so the observation on that
side is right multiplied by $P^{-1}k_2P$, not its inverse.
If all diagonal periods for v vanished at all observations,
this identity would imply that all periods between its compact
translates vanished. The complex linear span of its compact
orbit is the whole finite irreducible T, since v is nonzero.
Sesquilinearity would then force all periods, including the
transported witness, to vanish. Contradiction. In particular
the fixed test vector from the transported witness works with
some observations for each v. This direct span proof is equivalent
to the source two null-subspace irreducibility arguments.

We have reconstructed BesselNZ implies BesselAll with the exact
admissible quantifiers in EquivariantL2Space. Combined with the
previous conditional seed/shift chain, this proves NVStatement
relative to the retained K-type premises.

## 7. Verify the actual numerical hypotheses

For the source signature eps48 the negative coordinates have
indices $k,k+2,\ldots,k+2r$. Thus $p=k+r$, $q=r+1$,
$q_0=q$ for $k\ge1$. The first $k-1$ weights are the reverse
ordered v block and the remaining weights are the negative b
block; at indices $i\ge k$ the adjacent weight difference is
$b_{i-k+1}-b_{i-k}$. Let h be the minimum of these $2r+1$
successive b gaps. Strict ordering and the fact that every
cross-sign pair has its later index at least k imply that
each cross-sign gap is at least h, by comparison with the
last adjacent difference. This is the exact GapBigLap argument.

For $Q=r+1$, GapBig supplies an integer $t\ge n+5$ and
$h>2(n+2Qt)^3+t+3$. Put $S=n+2Qt$. Since
$(n+5)^3\ge17n^2$ (expand to $n^3-2n^2+75n+125\ge0$
for $n\ge2$), we have

$$
2S^3\ge16Q^3t^3\ge272Q^3n^2\ge160Q^2n^2.
$$

All three expressions in hNeed are bounded by
$160Q^2n^2$ for $n\ge2$, $Q\ge1$, $p\le n$, $q_0\le Q$:
the first is at most $2+\max(3n/2,1+n^2Q)$; the second at
most $16nQ+16Q+2$; the third at most
$16Q(8Qn^2+1)$ since $\sqrt{2q_0}\le2Q$ and the inner
maximum is at most $2Qn^2$. Each bound is below or equal to
$160Q^2n^2$ by $n\ge2$, $Q\ge1$. Hence $h>hNeed$ strictly.
The first and third terms give StepGap, including its h-2
margin. The actual k even and $k\ge2$, interlacing and
half-integral conditions are exactly those used by the source
walk. No new numerical lower threshold is claimed.
This checks that the admissible actual data lie in the
established reconstruction range.

## 8. Actual representation and operator-valued period

The source BesselNVG starts from any actual unitary discrete
series $\sigma$ on $G_H$ with specified parameter and any
unit vector w in its full lowest compact type. Both
IsDSHpk and IsLowUnitH supply unitary Cayley maps (possibly
different). If $P_0,P_1$ are such maps then
$P_1P_0^{-1}$ is unitary for both the positive form and J;
hence it belongs to K. The two representations on the
diagonal-signature group differ by inner K-conjugation,
implemented by a unitary representation operator. Their
compact type subspaces are unchanged: the K actions have
the same set of operators after the inner reindexing, and
the representations on each invariant subspace are isomorphic.
Irreducibility and square integrability are preserved by
inner conjugation (Haar transforms by a positive scalar).
Thus the actual w can be taken in the lowest type for the
same Cayley realization as the discrete series.

Use the previous D05 normalized compression and actual-side
Casimir/rigidity chain (#665, #667, #668, #670, #672).
For clarity, the reference cyclic model of PsiM has a
genuine smooth L2 datum, the same Casimir and lowest weight,
and a unique lowest type; its closed cyclic representation
is irreducible. The actual lowest type and the model one
are isomorphic, and rigidity extends their compact isometry
to a unitary equivalence of the cyclic representations
(the actual one is irreducible). It preserves all lowest
types, since the intertwining map and its inverse preserve
each compact subspace and its highest weight. In the model
the lowest space is the range of the injective uniformization
map J0, with $J_0^*J_0=b_0 I$, $b_0>0$, and the exact
formula $J_0^*R(g)J_0=b_0\Psi_M(g)$. Consequently there is
$v\ne0$ such that, on all $g\in G_H$,

$$
\langle w,\sigma(g)w\rangle
=b_0\langle v,\Psi_M(PgP^{-1})v\rangle.
$$

One could absorb $b_0$ into v; retaining it follows the source
SigZeroTop and DSUniv construction. This is a reuse of prior
rigidity, not an assumption of Bessel nonvanishing for the
actual representation. Applying BesselAll to precisely this
T, v, P, z, c, $\pi$ and Haar measures gives a nonzero vector
period for some $\xi,x_0,x$. Unitarity gives

$$
\langle\sigma(x_0)w,\sigma(hm)\sigma(x)w\rangle
=\langle w,\sigma(x_0^{-1}hm x)w\rangle.
$$

Thus the actual vector period is the transported reference
period times the positive $b_0$. For the finite-dimensional
compact output space, put

$$
s(h,m)=\langle\sigma(x_0)w,\sigma(hm)\sigma(x)w\rangle
\overline{\psi_{z,c}(m)},\qquad B(h,m)=\pi(h^{-1}).
$$

Here B is unitary and continuous on the support. The scalar
is absolutely integrable by section 4 and the coefficient
identity, so the operator-valued integrand $sB$ is Bochner
integrable, with operator norm $|s|$. Evaluation at $\xi$
is bounded linear and commutes with integration. Therefore

$$
\mathcal B=\int_{W_z\times N}s(h,m)B(h,m)\,d\mu_Wd\mu_N
\ne0,
$$

since $\mathcal B\xi\ne0$. This is the exact conclusion
of TopNV.BesselNVG, with the source actual-data quantifiers
and GapBig, not the stronger BesselNV0 without the gap.
It also avoids relying on a convention for integrals of
nonintegrable functions. No claim is made that every pair
of observation points works, or that the period is nonzero
for every output test vector.

## Disposition and next boundary

The geometric transport, absolute integrability, arbitrary
lowest-vector argument, and actual-data coefficient/operator
bridge are reconstructed. Together with #677 and #680 this
reaches BesselNVG relative to the retained source K-type
shift lemmas and prior D05 results. The source weight-cone
analysis behind those lemmas is still a conventional
reconstruction obligation; the original Lemma K replay
already recorded in #661 is not repeated. The next useful
independent reconstruction step is k2V/k2Vd and k3V/k3Vd:
derive the exact shifted highest-line and quotient-highest-type
claims, thereby removing the explicit dependency in #680.
Subsequent local Bessel uniqueness, arithmetic folding, packet
interchange and uniform lattice/moment estimates remain separate.
No RH/GRH certification or protected claim promotion.

Boundary: RH_A26_BESSEL_SHIFT_KTYPE_PREMISES_OPEN.

Source anchors: TransportGeo.witt_one/witt/conj_data/pi_conj;
Transport.haar_conj/aaFun_data/aaFun_cayley/psiM_iso/aaFun_K/transport;
TransportInt.integrable_coef_of/transport_of; GapBigLap.gapBig_gapLap;
GapNum.gapNum_real; GapStep.gapLap_stepGap; DSUniv.dsUniv;
SigZeroTop.sigZero; BesselNV.besselNVG_of; BesselNVGOfNv.besselNVG_of_nv;
BesselVectors.Closed.besselNVG. Exact read captures:
86e8934cfbd241c499bdf948c70d5727,
5d7a2b960265497bab42e1725ace628c,
72c0b795b6b0403b96aecdde26d4c04c,
ee2a94c486da4d09898d2b34a06c0ad7,
246b4e95e6c341e89b027aa14a142a79,
50d6096a18614b77924fe2af6c93d94e,
8c492d52fecb447d92a62931bbebf2a5,
884fd193e3ce40a4ac3084f7177c1f38,
c558df2521a84d5cbff9f26cf074b4e4.
