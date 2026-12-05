# RH-A26 D05: multiplicity-one kernel and anti-involution symmetry

2026-12-05. Successor to #691 and the conditional uniqueness
route #660. Forty-nine files matched the original archive
SHA256 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc
(captures 15cb08de09684aa29e27fc1c3ed833d0,
9f0bbbf21032469c91f9c91f88ac1595, dba13c0890d849e7921b377d56b66e23).
Conventional reconstruction. The result isolates a smaller
actual L2 rank-one obligation, reconstructs the smooth-vector
extension leaves and the regular big-cell anti-involution
symmetry. It does not claim independent proof of the full
rank-one assertion or BesselMapUniqGap.

## 1. The reproducing kernel is the integrated Bessel pairing

Use the actual large-gap data of #688 and #691. G is the
unimodular real unitary group, S=NW=WN its closed unimodular
Bessel subgroup with unitary action rho(mh)=psi(m)pi(h).
Use the exact quotient unfolding measure, transported to
S\G as in #691, inner products linear in the second variable.
Let w be the unit lowest vector, sigma the discrete series,
d its positive formal degree with respect to the given Haar.
Write P(g)=d conjugate(<w,sigma(g)w>), so P is L1 and
P*P=P by #691. For u,v in the finite orbit span of w define

$$
T(u,v)=\int_S\langle v,\sigma(s)u\rangle\rho(s)^*\,ds.
$$

This is the source beOp in StDefs, with the specified product
Haar; no scalar depending on u or v is inserted. On orbit
vectors u=sigma(x)w, v=sigma(y)w, the integrand is the
coefficient <w,sigma(y^-1 s x)w> times a unitary matrix.
The actual pointwise decay at N_H from #688 and the inequality
||s||<=||y||||y^-1 s x||||x^-1|| give an integrable majorant
on S. Indeed the compact W factor has bounded inverse norm,
and the quadratic N chart gives the prescribed inverse-power
integral. The constants can be chosen uniformly for x,y in
fixed compact sets. Finite linearity extends absolute
integrability to the orbit span.

Define K(x,y)=d T(sigma(x)w,sigma(y)w). It is jointly
continuous by the preceding compact-uniform domination and
continuity of coefficients. Inversion preserves subgroup
Haar, and adjunction of the integrand gives
K(y,x)^*=K(x,y). If s0,t0 are in S, direct right/left Haar
changes in the integral give

$$
K(s_0x,t_0y)=\rho(s_0)K(x,y)\rho(t_0)^*.
$$

For example in T(sigma(s0)u,v), substitute t=s s0 so that
rho(s)^*=rho(s0)rho(t)^*. The other identity follows by
adjunction. For each y and eta in Vp, the function
K_y eta(x)=K(x,y)eta is exactly d times the packet of #688
with coefficient vector sigma(y)w and output eta. Its
continuity, equivariance, finite quotient L2 and absolute
pointwise reproduction by P were proved there, including
the zero-packet case (only positivity used nonvanishing).

Let E be the quotient Hilbert space from #691 and let F
be the linear space of continuous equivariant functions with
finite quotient L2 norm and pointwise absolutely convergent
P-reproduction. It injects into E: a continuous zero class
vanishes everywhere by the local lift estimate in #691.
Every K_y eta belongs to F. For any W in F, change variables
g=x^-1 t in its reproduction and unfold the absolutely
integrable function P(x^-1 t)W(t). On the fibre t=s y,
use W(sy)=rho(s)W(y), and then invert s. The result is

$$
W(x)=\int_{S\backslash G}K(x,y)W(y)\,d\nu(y).
$$

The integral after unfolding is genuinely absolutely
convergent: its norm is bounded by the unfolded absolute
integral of the original reproducing expression. Equivalently
it can be interpreted by Cauchy-Schwarz against the L2
columns K_x eta. The equality follows first on every
scalar pairing in the finite-dimensional output. Thus

$$
\langle K_x\eta,W\rangle_E=\langle\eta,W(x)\rangle.
$$

Here K_x eta is the function y -> K(y,x)eta. The choice
of representative of y cancels in the integrand by
unitary equivariance. This is the actual StMFix folding
mechanism for reproduced L2 functions, without requiring
a separate globally bounded orbit assumption or a weight
bound for all smooth coefficient vectors.

## 2. An exact rank criterion, not a rank assertion

Take W=K_y xi in the evaluation identity. The scalar kernel
on pairs I=(x,eta), J=(y,xi) is

$$
\kappa(I,J)=\langle\eta,K(x,y)\xi\rangle
=\langle K_x\eta,K_y\xi\rangle_E.
$$

Consequently every finite Gram matrix is positive
semidefinite, not just its diagonal. The family of columns
is total in F in the following precise sense: a W in F
orthogonal to all columns has W(x)=0 at every x. No
closedness or completeness of F is needed.

If every two-by-two minor of this scalar kernel vanishes,
choose a nonzero column K_0 (it exists by actual BesselNVG
and #688). For any other column K_I the principal minor
identity yields

$$
\|K_0\|_E^2\|K_I\|_E^2
=|\langle K_0,K_I\rangle_E|^2.
$$

Equality in Cauchy-Schwarz gives K_I in the line C K_0.
For any W in F subtract its orthogonal projection onto
that line. The difference is still in F, is orthogonal
to every column, and therefore vanishes pointwise.
Conversely if F has dimension at most one, every column
lies in that line and all two-by-two minors vanish. Thus
the actual reproduced L2 multiplicity-one problem is
equivalent to rank at most one of the explicit period kernel.
In this equivalence positivity and nonzero existence have
already been reconstructed, and the result suffices for
the weighted transfer in #691. No claim is made that
positive semidefiniteness alone forces rank one.

The source MinorsOn is stronger: it asserts the same
minors on all Vfl pairs, not just actual orbit vectors.
For our narrower conclusion it suffices to prove
minors_DD on DDinf, the compactly smoothed orbit vectors.
Indeed choose nonnegative smooth mass-one kernels supported
in shrinking relatively compact neighborhoods of identity
and left translate by each desired x. Their integrated
orbit vectors converge to sigma(x)w in Hilbert norm.
More importantly the period of two such vectors equals
the average of T(sigma(x')w,sigma(y')w): Fubini is valid
because the joint integrand is bounded on the compact
x',y' supports by the integrable subgroup majorant of
section 1. These periods converge to the target T by
joint continuity. Every finite minor therefore converges
to the corresponding orbit minor. This replaces the full
MinorsOnOfDD extension by an exact, smaller sufficiency
result for the present global weighted application.

For reference, if a Hermitian positive scalar pairing
kappa has all two-by-two minors zero, and kappa(I0,I0)>0,
the identity kappa(I,J)kappa(I0,I0)=kappa(I,I0)kappa(I0,J)
gives a rank-one factorization by dividing the latter
column by sqrt(kappa(I0,I0)). If all diagonal entries are
zero, the principal minors make all entries zero. In
the operator-valued pairing this corresponds to
l(u)=T(u,v0)eta0/sqrt(<eta0,T(v0,v0)eta0>), and
T(u,v) eta=l(u)<l(v),eta>. Linearity and covariance follow
from T itself. This is the algebraic rankOneMinors and
multOne_of_minors step on the orbit domain.

## 3. Smooth cyclicity, factorization and cutoff evaluation

These are separate extension results for the full source
OrbitMult.uniq_of, not premises of sections 1-2. Let H^infty
be the smooth vectors of a strongly continuous unitary
representation. For a real Lie word I write D_I for the
iterated derived operator (empty word identity). Differentiation
of the smooth orbit map gives real linearity in each Lie
letter, and

$$
D_I\sigma(g)v=\sigma(g)D_{\mathrm{Ad}(g^{-1})I}v.
$$

Indeed conjugating each one-parameter subgroup proves the
one-letter equation; induction on word length proves the
display. The derivative in t of D_I sigma(p exp(tX))v at
zero is D_I sigma(p)D_X v, by smoothness of the joint orbit
map and commuting differentiation of its real variables.
Multilinearity in finitely many Lie basis vectors gives,
for each fixed smooth v and length bound m, a finite bound
C times the product of the norms of the letters: expand
each letter in a fixed real basis and use norm equivalence
in finite dimension. This proves the actual Lie-word
versions of DsLin, DsAd, DsDer and WordBd.

For a smooth-linear B bounded by C sum ||D_I v|| over a
finite list, form the linear graph map v -> (D_I v)_I
into a finite Hilbert direct sum. The bound implies B
factors as a bounded linear map on its image (sum norm
equivalent to Hilbert norm). Extend continuously to the
closure of that image, and precompose with orthogonal
projection from the Hilbert sum. Splitting this bounded
map into coordinate restrictions gives the exact Factor
decomposition. A zero or empty list makes B zero.

For a smooth compactly supported scalar function f on G,
the integrated operator sigma(f) maps every Hilbert vector
to a smooth vector. Differentiation after left Haar change
of variables puts each derived word on left translates of
f, giving an L1-norm bound for D_I sigma(f) on the whole
Hilbert space. All higher norm derivatives exist by compact
support on a common neighborhood and dominated convergence.
If f_j are nonnegative smooth mass-one approximate
identities supported in shrinking neighborhoods, then
sigma(f_j)v -> v in every finite smooth seminorm for smooth
v, because g -> D_I sigma(g)v is continuous and equals
D_I v at identity. For nonzero smooth w of an irreducible
representation its orbit span is Hilbert dense. Given
a smooth target v and finite word seminorm, first choose
f_j so that smoothing v changes it by less than epsilon/3.
Approximate v in Hilbert norm by a finite orbit sum z so that
sigma(f_j)(v-z) is less than epsilon/3 in that seminorm,
using the just-established bounded derivatives. Finally
approximate the compact orbit integral sigma(f_j)z by
finite sums of orbit vectors in that same seminorm.
For this last assertion partition the compact support
into finitely many measurable sets where each continuous
D_I sigma(g)z varies by at most a chosen tolerance, and
weight the sample values by the integrals of f_j on those
sets. Thus the span of the orbit of w is dense in every
finite smooth seminorm, not only in H. This establishes
cyc_of_smooth and the vanishing-extension implication
used by OrbitMult without assuming the target map is
continuous in Hilbert norm.

For CutLim assume exactly the source additional hypotheses:
for every smooth v the coefficient <v,sigma(g)w> is L1,
the vector reproduction integral equals kappa v, and
B(sigma(g)w) is bounded in norm on G. Choose a smooth
ambient bump chi equal to one near zero, supported in a
compact ball, and put chi_R(g)=chi(g/R). For R>0 define

$$
v_R=\int_G\chi_R(g)\langle\sigma(g)w,v\rangle
              \sigma(g)w\,dg.
$$

The support on G is compact (G is closed). The smooth
orbit map and compact-uniform norm bounds on derivatives
allow every D_I to pass through this fixed-R integral.
This can also be seen by compact Riemann sums converging
in the derivative graph norm, with each derived generator
closed. Moving a left translation exp(tX) from the orbit
to the integration variable replaces the scalar factor by

$$
\chi_R(\exp(-tX)g)\langle\sigma(g)w,\sigma(\exp(tX))v\rangle.
$$

Differentiation yields v_R with v replaced by D_X v plus
the cutoff derivative term with cutoff
L_X chi(z)=-D chi(z)[Xz]. The same formula holds for any
smooth compactly supported ambient cutoff, not just chi.
Iterating gives a finite sum of terms with words in L_X
on chi and derived words on v; the unique term with no
cutoff derivative uses D_I v. Every nonempty cutoff word
is compactly supported, bounded, and zero at z=0
since the linear vector fields vanish there. All associated
coefficients are L1 by the hypotheses, and ||sigma(g)w||
is constant. Dominated convergence gives
D_I v_R -> kappa D_I v; terms with a cutoff derivative
tend to zero. The finite derivative seminorm of B then
gives B(v_R)->kappa B(v). For fixed R the same compact
Riemann sum argument or Factor permits B through the
integral. The globally bounded orbit of B and the assumed
L1 coefficient permit dominated convergence there as well.
Hence

$$
\kappa B(v)=\int_G\langle\sigma(g)w,v\rangle
                 B(\sigma(g)w)\,dg.
$$

This is CutDer/CutLim with the cutoff sign fixed by the
left-Haar change of variables. It does not prove the
source Bounded or all-smooth-vector decay assumptions.

## 4. Normalize the simple-root character

Use the paired Witt basis of #688: first r isotropic
vectors e_a, final paired f_a, and middle signature
(k,1). The simple-root coordinates are m_(a,a+1) for
a<r-1 and the last component (mz)_(r-1), with z in
the middle. The source character is exp(i Re sum c_a ell_a).
Take T_r=1 and recursively
T_a=cStd*T_(a+1)/c_a. Every T_a is nonzero. Define
tau=diag(T_a, identity_middle, 1/conjugate(T_a))
in paired indices. The paired Hermitian products and
middle identity give tau* H tau=H. The level-triangular
N conditions are invariant under diagonal scaling,
and the simple coordinates scale by T_a/T_(a+1),
including the last with T_r=1. Hence the normalized
character after conjugation is exactly the source
constant cStd. W fixes both outer flags pointwise and
acts on the middle, so commutes with tau. This proves
TorConj for every nonzero simple coefficient, without
requiring a positive-real scaling or discarding phases.
For r=0 the torus is the identity and the character
is trivial. The prior frame transport and Haar
normalizations continue to apply.

## 5. The regular big-cell involution

Choose a middle Hermitian frame gamma taking the last negative
unit vector to z/sqrt(T), where T=-herm(z,z)>0. This is possible
by orthonormalizing its positive orthogonal complement. Extend
gamma by the identity on the paired outer flags, obtaining E.
In this frame the Hermitian matrix is real. Consequently

$$
b(g)=E\overline{E^{-1}gE}E^{-1},\qquad
\theta(g)=b(g)^{-1}
$$

are respectively an involutive automorphism and an involutive
anti-automorphism of G. The triangular block conditions for N
and the fixed-vector conditions for W are preserved by b;
the latter follow since frame conjugation fixes z and all
outer flags. It also fixes the positive unit vector
w1=E e_0. Haar pushforward under the involution b on each
subgroup is a positive scalar multiple of Haar; applying b
twice forces this scalar to equal one. Inversion preserves
Haar on the unimodular group G and S. The simple character
coordinates are conjugated by b: in the last coordinate use
E^{-1}z=sqrt(T)e_k, which is real. Since the normalized
coefficient cStd is purely imaginary, psi(b(m)) is conjugate
to psi(m), hence psi(theta(m))=psi(m).
This reconstructs StFrame, StInvGroup and StInvChar in the
actual standard frame. Multiplication by the fixed E and
its inverse bounds the matrix norm of theta(g) by a fixed
multiple of that of g (inverse norm equals original norm
for the unitary Hermitian matrix H). The chain rule exchanges
left and right Lie derivatives under theta, with fixed real
linear maps on the Lie letters and a minus sign from inversion.
Thus the finite-order derivative decay classes are preserved
under pullback, as in StInvCC.

Write B_c for the source bigCell(c,1) in paired indexing.
It swaps e_a with c_a f_a and f_a with e_a/conjugate(c_a),
and is identity on the middle. Here every c_a is nonzero.
The paired Hermitian products show that B_c is unitary and
overline(B_c)B_c=1. It commutes with every middle matrix.
On the positive first and negative last middle directions
put s=sqrt(|d|^2-1) for |d|>1 and define the source block

$$
\mu_d=\begin{pmatrix}-\overline d&s\\-s&d\end{pmatrix}.
$$

Extend by identity on the other middle coordinates.
Direct multiplication gives mu_d^* diag(1,-1) mu_d =
diag(1,-1) and overline(mu_d)mu_d=1. In the source's
Hermitian convention linear in the first variable the
pairing of mu_d e_k with e_k is -d. The representative
g0=B_c E mu_d E^{-1}, with middle matrices understood
as embedded in the full group, satisfies theta(g0)=g0.
The compact subgroup U of W fixing w1 commutes with g0
because it fixes both boost directions and all outer flags.

For a regular source parameter q=(c,-Td), its middle
representative mu_sec has the same last diagonal d in the
gamma frame. Its last column has positive component of
length s because its Hermitian norm is -1. A positive
unitary R rotates s e_0 to that component and fixes e_k.
Then mu_d^{-1}R^{-1}mu_sec fixes e_k, hence is in the
compact stabilizer W in this frame. This proves that the
source regular representative gq is in the W by W double
orbit of g0, independently of the choice of section.
The premise is the source defining property of mu_sec;
no arbitrary orbit representative is substituted.

One more elementary property is needed. For h in W, in the
gamma frame its positive block M is unitary. Diagonalize
M=V diag(lambda_j)V^*. Let a=e_0 be the real vector fixed
by U and x=V^*a. Choose phases p_j=conjugate(x_j)/x_j for
x_j nonzero and 1 otherwise. The unitary

$$
L=\overline V\mathrm{diag}(p_j)V^*
$$

fixes a, since L a=overline V conjugate(x)=a, and
L M L^{-1}=M^T=overline M^{-1}. Extended to the full
group and conjugated back by E, it gives u in U satisfying
theta(h)=uhu^{-1}. This is StTransM, including the fixed
positive direction, not just conjugacy in the larger W.

## 6. Operator-valued symmetry without a scalarization assumption

Use the source JF D (scalF Wp f) g, written J_f(g).
With s=m h and t=m' h' in S, its integral is

$$
J_f(g)=\int_{S^2}\psi(m)\overline{\psi(m')}
 f(s^{-1}gt)\pi(hh'^{-1})\,ds\,dt.
$$

This agrees with Phi in PiInvApply and with the source
diagonal data (same W representation and Haar on both sides).
Assume absolute integrability at the regular representative;
this is the source E_f finiteness premise, not a consequence
of mere existence of a totalized integral. The unitary
matrix factor and characters have norm one when the target
is nonzero. The zero-dimensional target is trivial.
At g0 fixed by theta, apply the measure-preserving change
(s,t) -> (b(t),b(s)) to J_{f composed theta}. The character
factor returns to its original value, since b conjugates
psi and swaps the two variables. The result is the same
scalar integrand multiplied by pi(theta(hh'^{-1})) in
place of pi(hh'^{-1}). Both integrals are absolutely
convergent by equality of pointwise norms.

For u,v in W, changing the left integration variables gives
J_f(ugv^{-1})=pi(u)J_f(g)pi(v)^*. This uses W normalization
of N, invariance of psi under W, and preservation of product
Haar, all established for the actual group in #688. The
same covariance holds for the scalar function f composed
theta. Since U commutes with g0, both operators commute
with pi(U). Put Y=J_{f composed theta}(g0)-J_f(g0).
For each pair (s,t), the previous conjugacy result provides
u in U with theta(hh'^{-1})=u hh'^{-1}u^{-1}. Since Y*
commutes with pi(u), trace cyclicity gives

$$
\mathrm{tr}(Y^*\pi(\theta(hh'^{-1})))
=\mathrm{tr}(Y^*\pi(hh'^{-1})).
$$

No measurable choice of u is required: this is equality
of two already measurable scalar integrands at every pair.
Multiply by their common scalar factor and integrate.
Finite-dimensional trace is continuous, hence
tr(Y^*Y)=0 and Y=0. Covariance transports this equality
from g0 to the actual gq. This proves the regular-cell
StSym identity. The trace argument is essential because
the operator orbital integral need not be scalar.

The source bcWeight is nonnegative and vanishes outside
|q_2|^2>=T^2. Positive weight forces each outer c_a nonzero
when k>=1, by its positive powers. The equality boundary
is a circle in the complex q_2 plane and has Lebesgue
measure zero, also in the product by Tonelli. Consequently
the above pointwise regular identity implies StSymBeta
whenever the source JCont premise supplies almost-everywhere
absolute integrability of the cell integrals and the beta
pairing is defined by the stated weighted integral.
The independent JCont estimate and the regularized
orbital-integral limit have not yet been established.

## 7. Schur separability and the remaining limit bridge

The source's StCut2 is a direct Schur calculation. Write
mc(x,y)(g)=<y,sigma(g)x>, and denote the two subgroup
variables by s=m h and t=m' h'. The unregularized inner
group integral Ph pairs the translated coefficient
mc(x,y)(s^{-1}gt) times pi(hh'^{-1}) against
mc(a2,b2)(g) X0, with the source Hilbert-Schmidt pairing
linear in its first argument. Since the translated
coefficient is mc(sigma(t)x,sigma(s)y)(g), square-integrable
Schur orthogonality gives

$$
\mathrm{Ph}(s,t)=d^{-1}\langle\pi(hh'^{-1}),X_0\rangle_{\rm HS}
\,mc(x,a_2)(t)\overline{mc(y,b_2)(s)}.
$$

Multiplying by xiTau(1,1)=psi(m) conjugate(psi(m'))
turns the numerator into the Hilbert-Schmidt pairing
of beInt(y,b2)(s)^* beInt(x,a2)(t) against X0.
Absolute integrability follows from the product of
the two integrable operator norms and the finite target
dimension. Fubini then evaluates the double integral as
the pairing of T(y,b2)^* T(x,a2) against X0, divided by d.
This reconstructs the unregularized coefficient identity;
it does not identify the regularized betaInf with that
double integral.

The representation on the conjugate Hilbert space defined
by sigma'(g) conjugate(v)=conjugate(sigma(theta(g)^{-1})v)
is unitary irreducible and square integrable. If inequivalent
to sigma, the cross Schur integrals vanish. In the equivalent
case a unitary equivalence yields an antiunitary C on the
original space satisfying

$$
\langle y,\sigma(\theta(g))x\rangle
=\langle Cx,\sigma(g)Cy\rangle.
$$

The same dichotomy applies to the compact W representation,
using normalized compact Haar. This is JDichoG/JDichoW.
The first branch for G gives zero for the twisted Ph group
integral, because anti-multiplicativity of theta just
interchanges the translated vectors; orthogonality applies
to the inequivalent coefficient spaces (StCut3).

For precision, suppose the source limit bridge holds for
the actual compactly smoothed vectors and their required
twists: JCont supplies the absolute cell integrability;
lemB_of supplies beta=c_beta betaInf with c_beta>0;
StBetaInf identifies betaInf with the double subgroup
integral just evaluated. Assume also the coefficient
decay classes and integrability in these statements.
Then StSymBeta cancels the common nonzero c_beta/d.
In the equivalent G branch it gives

$$
T(b_1,b_2)^*T(a_1,a_2)
=T(Ca_1,b_2)^*T(Cb_1,a_2).
$$

Here the T integrals for twisted vectors must satisfy the
same absolute convergence hypotheses; they are not defined
merely by extending the formula on orbit vectors.
In the inequivalent branch the same calculation with the
same vector pair twice gives T(a1,a2)^*T(a1,a2)=0.

The space of compactly smoothed vectors is invariant under
group translation: left translate the compactly supported
smooth test function. Translate a1 by h in W in the displayed
identity. Equivariance of T and the intertwining identity
for C insert pi(h) on the left and pi(theta(h)) on the
right. Pair against target vectors, multiply by the conjugate
of an arbitrary compact matrix coefficient, and integrate
over normalized W Haar. Schur orthogonality gives the product
of two scalar period coefficients divided by dim Vp.
In the inequivalent compact branch the right integral is
zero and choosing identical indices forces every such
period coefficient to vanish. In the equivalent branch
the compact antiunitary C0 interchanges the two target
vectors on the right. This gives, with the combined
indices A=(a,eta) and B=(b,xi),

$$
\kappa(A,B)\overline{\kappa(E,F)}
=\alpha(A,F)\gamma(B,E),
$$

where alpha and gamma are the corresponding periods with
C and C0 applied to the swapped vectors. Here kappa is
the scalar pairing of T (or of dT with the corresponding
rescaling of alpha and gamma). The formula is the source
SepMinors separability identity. If kappa is nonzero,
fix E,F with kappa(E,F) nonzero and divide. The resulting
outer product of a function of A and a function of B
has all two-by-two minors zero. The zero branch has this
property as well. Sections 1-2 then give the desired
rank-one conclusion for the actual reproduced L2 space
once those limit-bridge premises are independently proved.
They are not consequences of the algebraic symmetry.

## 8. Scope and next obligation

Reconstructed: the actual positive reproducing kernel,
the equivalence of its rank bound with reproduced L2
multiplicity one, the reduction to compactly smoothed
vectors, smooth cyclic density and finite derivative
factorization, CutLim with its explicit hypotheses,
character normalization, the regular anti-involution
and compact conjugacy, the operator trace symmetry,
and the Schur separability implication.

Open: the independent analytic identification of the
regularized orbital pairing with the unregularized
coefficient integral. In particular XiExists, LemmaBFromXi
(lemB_of), the StepRegBound/StepRegAverage limit estimates,
StBetaInf and JCont with the required coefficient classes
must be checked in their actual parameter range. The
full source bounded-orbit and all-smooth coefficient
decay results are also not claimed; the actual reproduced
L2 route avoids requiring them. Neither full Bessel
multiplicity one nor the conditional global weighted
transfer is declared discharged here.

Next exact target: RH_A26_BESSEL_BETA_LIMIT_BRIDGE_OPEN.
Reconstruct the tail-integral majorants and regularized
limit with the actual source kernels, normalization and
parameter inequalities, then return to the rank-one
criterion. The arithmetic section estimates remain
downstream. No new Lean replay or independent certification
is claimed.
