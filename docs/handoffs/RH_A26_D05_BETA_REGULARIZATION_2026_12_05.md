# RH-A26 D05: regularized Bessel pairing and scalar tail estimates

2026-12-05. Successor to #692. Forty-nine files byte matched
the original archive SHA256
9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc
(capture 5310ef2c915c417ba03ad771bd56e5fd).
Conventional reconstruction of the regularization bridge
under precise Xi majorant hypotheses, and scalar CH,
TailFin, SUB, KER, SLOW and OS estimates feeding their
construction. The full geometric XiExists obligation
and final Bessel multiplicity-one assertion are not claimed.
No new Lean replay or independent certification.

## 1. Setting and absolute majorant

Use the actual groups G=U(H), S=NW=WN and S'=NW' of
#688/#692, with specified Haar measures, unitary compact
representations and standard characters. Write P=S times S',
p=(s,s') with s=mh and s'=m'h'. Its product measure is
D.muSS. These groups are unimodular: N has the triangular
Haar chart of #688, and compact conjugation preserves its
Haar because its modulus is a continuous positive character
of a compact group. G is unimodular as in #670.
All matrix norms below are the source Frobenius norm gN
unless specified otherwise; gN>=1.

For finite-dimensional output Hom(Wq,Wp) use the Hilbert-Schmidt
pairing linear in the first variable, as in StatementB.
The action and phase are

$$
\rho_p F(g)=\pi(h)F(s^{-1}gs')\pi'(h')^*,\qquad
e_\tau(p)=\exp(i(\tau_1\lambda(s)-\tau_2\lambda'(s'))).
$$

The two lambda functions are real homomorphisms on the
subgroups, zero on compact factors. Source Ph integrates
the Hilbert-Schmidt pairing of rho_p F(g) with F'(g) over G.
Let M_A^j(F) be the supremum of gN(g)^A times the operator
norm of each source Lie-word derivative of total length
at most j, with unit-entry Lie letters. This is CCle's
bound; InCC also requires local ambient C^j extensions.
Intrinsic C^j functions have such extensions in embedded
submanifold charts.

Assume A>=AB, the group integrability CCIntegrable,
and CoefBound(D,Xi,A) and XiInt(D,Xi,2).
Set X(p)=Xi(s)Xi(s'), L=lambda(s), L'=lambda'(s').
Product integrability required by the latter is

$$
\int_P \frac{X(p)}{(1+|L|)^2(1+|L'|)^2}\,dp<\infty.
$$

The factor dim(Wq) bounds the Hilbert-Schmidt pairing by
the product of operator norms. CoefBound bounds the
integral of its absolute value by
C M_A^0(F) M_A^0(F') X(p). In particular Ph does not
use a default value of a nonintegrable Bochner integral.
The zero-dimensional target or domain is trivial.

## 2. Compact dilations and four derivatives

Let a(t) be the actual diagonal aDil, t>0, with paired
weights r-i on e_i and -(r-i) on f_i, zero on the middle.
It preserves H, normalizes N and centralizes W,W'.
The simple-root coordinates scale by t, including the
last coordinate (mz)_(r-1). Thus lambda scales by t
under conjugation. Denote the source dilation of P by
delta_t for t=(t1,t2) positive.

Check kap directly from the polynomial A,B,K chart of #688.
Put w_i=r-i for i=0,...,r-1. Conjugation scales strict-upper
A_ij by t^(w_i-w_j), B_i,j by t^w_i, K_ij by t^(w_i+w_j),
including the purely imaginary diagonal. Indeed M=F_block^* C
transforms by the positive outer diagonal on both sides,
as does its skew part K. The real Jacobian exponent is

$$
\begin{aligned}
\kappa&=2\sum_{i<j}(w_i-w_j)+2(k+1)\sum_i w_i\\
&\quad+2\sum_{i<j}(w_i+w_j)+2\sum_i w_i\\
&=\sum_i 2(2(r-i)+k)(r-i).
\end{aligned}
$$

This equals source kap=sum 2(Mdim-1)(r-i). Lebesgue
Haar in those coordinates proves (delta_t)_*dp
=(t1 t2)^(-kap) dp, with no unknown scalar, and the
actual DilJac on N with its specified Haar.

Let A_t F(g)=F(a(t1)g a(t2)^(-1)). A left-right Haar
change of g, using centralization of h,h', gives

$$
\mathrm{Ph}(F,F';\delta_t p)=\mathrm{Ph}(A_tF,A_tF';p).
$$

This avoids differentiating a large conjugated Lie
letter depending on p. For t in [1/2,2]^2, A_t is
bounded in each M_A^j norm uniformly: conjugated Lie
letters range over a bounded set, and gN(g) is at most
a fixed multiple of gN(a1 g a2^-1). The logarithmic
generator Z is the fixed real diagonal with entries
w_i,0,-w_i in the Lie algebra. Differentiation in
t1,t2 gives left and right Z derivatives with factors
+/-1/t_i. Repeated partial derivatives of total order
<=4 are linear combinations with bounded coefficients
of translated Lie words of that order or less.
Consequently all partial derivatives of order <=4 of
Ph(A_t F,A_t F';p) are bounded by

$$
C M_A^4(F)M_A^4(F')X(p).
$$

To justify differentiation first fix p. On a compact
parameter box all derivatives of integrands are dominated
by a constant (allowed to depend on p) times gN(g)^(-2A);
use the fixed p and compact t norm inequalities. This
is integrable in the regime of CCIntegrable, or by
A>=AB and GNIntSharp. Difference quotients, chain rule
and dominated convergence give the mixed derivatives,
including order (2,2). After differentiation apply
CoefBound to each translated derivative pair to obtain
the uniform p bound. Measurability follows from continuous
functions on closed group products and zero extension
outside them. Integration of a jointly measurable
integrand with absolutely integrable sections is measurable.

Let chi be the source smooth real cutoff supported in
(1/2,2), of integral one; it need not be nonnegative.
Put j(t)=(t1 t2)^kap and

$$
B_p(t)=\chi(t_1)\chi(t_2)j(t)
\mathrm{Ph}(F,F';\delta_t p).
$$

It is C^4 with compact support, including vanishing
near the edge of the box. Its value and all partial
derivatives in D=(1-partial_1^2)(1-partial_2^2) have the
same majorant up to a fixed constant. This is precisely
regBracket and oneMinusDD, with derivative orders commuting.

## 3. Regularized bound and test averaging

Source betaInfTau is

$$
b_\infty(\tau;F,F')=\int_P
\frac{\int_{\mathbb R^2} D B_p(t)
 e^{i(\tau_1t_1L-\tau_2t_2L')}\,dt}
{(1+\tau_1^2L^2)(1+\tau_2^2L'^2)}\,dp.
$$

On a compact positive parameter box the denominator
inverse is at most a fixed multiple of
(1+|L|)^(-2)(1+|L'|)^(-2). The integral is absolutely
convergent, locally bounded by C M_A^4(F) M_A^4(F'),
continuous in tau by dominated convergence, and
sesquilinear by absolute integration and linear
differentiation. This gives StepRegBound under the
stated majorant and group integrability premises.

For each fixed p, integrate by parts twice in each
t variable. Compact support eliminates boundary terms;
each (1-partial_i^2) produces exactly 1+tau_i^2 lambda_i^2.
The result is the inner integral of B_p against the
exponential. This pointwise identity does not justify
removing the denominators before integrating over p.

Take compactly supported smooth w1,w2 in the positive
half-line, and let om(w)(u)=integral w(v) exp(iuv) dv.
Twice integrating by parts gives |om(w)(u)| <=
C_w (1+|u|)^(-2), using the L1 bound near zero.
First integrate the absolutely dominated differentiated
expression against w1 w2. Fubini applies. Then use
the fixed-p identity and the Fourier integral of the
two tests. The resulting joint t,p integral has absolute
majorant C |chi(t1)chi(t2)| X(p) times the inverse-square
weights, since t stays in the compact positive box.
Fubini now applies to this second expression. Changing
p to delta_t p cancels j(t) exactly against its
pushforward Jacobian; t_i lambda_i becomes the changed
lambda_i. The two chi integrals are one. Thus

$$
\begin{aligned}
&\int_{\mathbb R^2} w_1(\tau_1)w_2(\tau_2)
 b_\infty(\tau;F,F')\,d\tau\\
&=\int_P \mathrm{om}(w_1)(L)\mathrm{om}(w_2)(-L')
 \mathrm{Ph}(F,F';p)\,dp .
\end{aligned}
$$

The right side is absolutely convergent. This is
StepRegAverage. If Ph itself is integrable, the continuous
function integral_P e_tau Ph has the same test averages
by absolute Fubini. Two continuous functions on the
positive quadrant agreeing on all product tests are equal:
at a point of nonzero difference multiply by a unit complex
phase to make the real part positive, then take nonnegative
mass-one tests supported in a small product neighborhood.
This proves the actual StBetaInf conclusion at (1,1)
under the stated Xi, group integrability and Ph integrability
hypotheses, not by an unproved pointwise limit.

## 4. Unfolding and the exact parameter

Normalize group Haar to the source IntFormula, i.e.
the pushforward of dq dp times the nonnegative cell
weight b(q) under (q,p)->s^-1 gq s'. Write dnu=b(q)dq.
This section retains the existence and exact identity of
that measure as a geometric premise, not a guessed
Jacobian. CCIntegrable gives F in L1(G) for the coefficient
classes in use. Thus by IntFormula and Tonelli, the
absolute orbital integrand is integrable for nu-almost
every q. The source rho has unitary factors, so its norm
equals the norm of F at the corresponding group point.
The same good set of q works for every tau, and dominated
convergence there gives continuous dependence on tau.
The section and the matrix maps are measurable on the
regular parameter set. Extend the integrands by zero
outside their supporting group and parameter sets;
parameter integration gives joint measurable Jtau.
Since b(q)>0 on Qset, weighted and unweighted null
sets there agree. This establishes StepJCont with
its exact IntFormula and CCIntegrable inputs.

For nonnegative product tests w1 w2, at each good q
expand the squared Hilbert-Schmidt norm of
Jtau F(gq)=integral_P e_tau(p) rho_p F(gq) dp.
The double p integral is absolute for that q; its
absolute majorant is the square of the orbital L1
norm. Thus the bounded compact tau integration can be
performed first. The action rho is a representation
of the product group P: multiplication of the left
and right compact factors and of the arguments shows
rho_v rho_u=rho_(vu). Substitute p=v u in the first
copy of the orbital integral and leave v in the
second. The product phase e_tau(vu)conj(e_tau(v))
is e_tau(u). The common outer unitary operators
cancel in the Hilbert-Schmidt pairing, leaving

$$
\langle \rho_u F(s_v^{-1}g_q s'_v),
 F(s_v^{-1}g_q s'_v)\rangle_{\rm HS}.
$$

After tau integration the multiplier is exactly
om(w1)(lambda(u)) om(w2)(-lambda'(u)).
For integration over q,v,u, absolute integrability
now follows by applying IntFormula to the absolute
pairing at fixed u, then CoefBound and XiInt, with
the Fourier test decay. This justifies the necessary
Fubini only AFTER the tau averaging, not before it.
The unfolded result is the right side in section 3
with F'=F. Nonnegative Tonelli on the original
squared norm consequently proves finite averaged
mass and the source StepUnfold identity.

Define n(tau)=||Jtau F||^2 in the weighted quotient
Hilbert space. Joint measurability and Fatou give lower
semicontinuity, even before finiteness at each point.
The test identities imply n(tau)=b_infty(tau;F,F)
almost everywhere: n is locally integrable, and
integrals over product boxes follow by dominated
approximation of their indicators by bounded smooth
product tests. Uniqueness of locally finite measures
on boxes gives equality almost everywhere, including
zero imaginary part. Continuity of b_infty and
lower semicontinuity of n then give at every positive
tau the inequality n<=b_infty, with b_infty real
nonnegative. This supplies DiagDom and a bounded
linear orbital map from the InCC A 4 functions at
each fixed tau to the cell L2 space. Its norm on
differences is bounded by a constant times M_A^4.

For the stronger InCC A 5 class use source
dilF(t)=F(a1^-1 g a2). A compact-box mean-value
estimate gives M_A^4(dilF(t)-F)<=
C(|t1-1|+|t2-1|) M_A^5(F). To see uniformity,
differentiate the translated Lie words: coefficients
of their conjugated letters are smooth bounded functions
of t, and differentiation of the argument adds at most
one derivative. Norm comparability and bounded
derivative letters give the required uniform estimate.
This also gives DilCC's bound on M_A^5(dilF(t)).

The covariance of the actual big cell is
a1^-1 gq a2=g_(q_t), where q_t has its a-th outer
coordinate multiplied by (t1 t2)^(r-a) and its middle
coordinate unchanged. Changing p by delta_(1/t) in
Jtau(dilF(t)) gives factor j(t) and the phase tau*t.
The weighted cell measure under q->q_t has pushforward
factor j(t)^(-1): each complex outer coordinate
contributes its real dimension two and the source
weight |c_a|^(2(Mdim-2)) contributes the rest, for a
total 2(Mdim-1)(r-a). Hence exactly

$$
\|J_\tau(\mathrm{dil}F(t))\|_2^2
=j(t)\|J_{\tau t}F\|_2^2.
$$

This is DilBeta. Fix any positive tau0. Choose a sequence
of t tending to (1,1) with tau0*t in the full-measure
equality set above; positive rectangles have positive
Lebesgue measure and multiplication by tau0 is invertible.
By DiagDom and DilCC the left-hand vectors converge in
cell L2 to J_tau0 F. The right-hand side along the sequence
converges by continuity to b_infty(tau0;F,F).
Therefore equality, not merely the Fatou inequality,
holds at every positive tau0. Polarization for
sesquilinear forms (with the same linear-first convention)
extends the diagonal identity to all pairs of
InCC A 5 functions. At tau0=(1,1), Jtau=JF by
the definitions of the characters. This proves
PairingEqLimitPairing and PairingContinuityBound
under the stated geometric and Xi premises, without
asserting the unrelated adjointness clauses of LemmaB.

For arbitrary Haar normalization, if the source IntNormB
provides c>0 with normalized group Haar c dg, all the
above Ph and b_infty expressions scale by c and the
cell pairing does not change. Thus beta=c betaInf.
The same c works for every pair of test functions.
This is the precise normalization component required
by the preceding Schur argument.

## 5. Scalar tail estimates: the exact critical exponents

Use TailInt's coordinates a,b in C^p, u in C^m and real
beta. Put L_l=1+sum_(j<l)|a_j|^2, R_l=L_p+||u||^2+
sum_(j>=l)|b_j|^2, B_l=-||u||^2/2+i beta-
sum_(j>=l)b_j conjugate(a_j). Then
d_l=sqrt(L_l R_l+|B_l|^2) >= 1. The critical powers
s0N are 2 for l<p and m+1 at l=p. CHInt integrates
product_l d_l^(-s0N(l)-nu_l). The source CHCond is

$$
\sum_{j\le l}\nu_j>0,\qquad
\sum_{j\le l}\nu_j+2\sum_{j>l}\nu_j>0\quad(l<p).
$$

The first condition includes l=p. All the integrands
are nonnegative measurable. For p=0,
d_0^2=(1+||u||^2/2)^2+beta^2. Integrating beta gives
a finite constant times (1+||u||^2/2)^(-m-nu_0)
since m+1+nu_0>1. The remaining real 2m-dimensional
radial integral is finite for nu_0>0 (including m=0).

For the induction use p+1 pairs and split off a_0,b_0.
Let L=1+|a_0|^2; d_1 and B_1 do not depend on b_0.
Expansion gives the source C1 identity

$$
d_0^2=L|b_0-a_0B_1/L|^2+d_1^2/L.
$$

Write K(s)=integral_C (1+|z|^2)^(-s/2) dz, equal to
2 pi/(s-2) for s>2. Translation and radial scaling
integrate d_0^(-2-alpha) in b_0, for alpha>0, to
K(2+alpha) L^(-1+alpha/2) d_1^(-alpha).
This is the source TailInt with alpha=nu_0 and the
remaining nu vector. More generally its a_0 fibre
has a simple scaling: set t=sqrt(L), scale all remaining
complex coordinates by t and beta by t^2. Then for
every remaining index i, L_(i+1),R_(i+1),B_(i+1)
scale by L relative to the p-pair coordinates, and
d_(i+1)=L d_i. The real Jacobian is
t^(4p+2m+2)=L^(2p+m+1), exactly the sum of the
p-pair critical powers. Thus with nu now the p+1
remaining entries,

$$
\mathrm{TailInt}(p,m,\alpha,\nu)
=K(2+\alpha+2\sum_i\nu_i)\,
 \mathrm{CHInt}(p,m,\nu+\alpha e_0).
$$

The cancellation is exact, not an asymptotic equivalence.
The identity holds as nonnegative integrals with the
appropriate extended values. Under TailFin's hypotheses
both factors on the right are finite, the second by CH.
To prove CH inductively take alpha equal to the original
first nu entry, which is positive. The second CHCond
at l=0 gives alpha+2 sum(remaining nu)>0. Every prefix
and prefix-plus-twice-suffix condition of the updated
vector is the corresponding original condition with
index increased by one. This proves CH and then TailFin
in all p,m, with the exact source exponent conditions.

## 6. Three elementary uniform inequalities

SUB. Let Q(t)=c0+c1 t+c2 t^2, t in [1,2],
N=max |c_i|. For a sublevel set of positive length h
where |Q|<=v, select three points with mutual gaps at
least h/4: the first and last may be chosen near the
extremal measure quantiles and the middle near its
median, or use the cumulative length quantiles h/8,
h/2,7h/8. Differences in t are at least differences
in cumulative length. Lagrange interpolation bounds
each coefficient by C v/h^2 since all points are
in [1,2]. Hence the sublevel length is at most
min(1,C sqrt(v/N)) when N>0. For N<=1 the desired
integral is bounded trivially. For N>1 use dyadic bands for |Q|. Explicitly, on |Q|<1 the
integral is <=C N^(-1/2); on 2^j<=|Q|<2^(j+1)
it is <=2^(-j delta) min(1,C sqrt(2^(j+1)/N)).
Summing for 2^j up to N and above N gives O(N^(-delta))
for 0<delta<1/2, and O(N^(-1/2)(1+log N)) at delta=1/2.
Both imply the source uniform bound C_delta
(1+N)^(-delta/2). The zero polynomial is trivial.
No lower bound on any particular coefficient is needed.

KER. For 0<e<gamma<2, let R=sqrt(|c|^2+D^2)>0.
Scale x=Ry; after scaling, |c/R|^2+(D/R)^2=1.
The remaining dimensionless integral is uniformly
bounded. For |y|<=1/2, |y-c/R|^2+(D/R)^2
>= (1-|y|)^2 >=1/4, and |y|^-gamma integrates there.
For |y|>=2, |y-c/R|>=|y|/2 so the integrand is
bounded by C |y|^(-2+e-gamma), integrable at infinity.
For 1/2<|y|<2, bound |y|^-gamma by 2^gamma and
the other factor by |y-c/R|^(-2+e), whose integral
over a disc of radius 3 is finite uniformly in the
center. Restoring scaling gives the actual KER:

$$
\int_{\mathbb C}(|x-c|^2+D^2)^{-1+e/2}|x|^{-\gamma}\,dx
\le C (|c|^2+D^2)^{-(\gamma-e)/2}.
$$

Here D>0, and the estimates hold almost everywhere
at singular points. SLOW. For f(beta)=product_i
(A_i^2+(beta-b_i)^2)^(-t_i/2), assume A_i>=R>0,
t_i>=0, sum t_i<=T. On [-R,R] any two points give
a ratio of each square-root denominator at most 3,
by the triangle inequality and A_i>=R. Thus
f(beta)<=3^T/(2R) integral_R f for |beta|<=R
where integral_R denotes the full real-line integral.
Outside the interval, |beta|^-kappa<=R^-kappa.
Integrating |beta|^-kappa inside, for 0<kappa<1,
gives SLOW with C=1+3^T/(1-kappa). If the full
integral is infinite the bound is automatic. The same
bound applies to a singularity at any real center by
translation of all b_i.

## 7. The oscillatory scalar tail bound

Here p+1 pairs are used. Let s_l=s0N_l-e_l,
with the exact OS restrictions 0<delta<=1/2,
0<gamma<=delta/8, e_l>0, e_0+2 sum_(l>=1)e_l<gamma/2.
All s_l are positive. Write f=product d_l^-s_l,
X=linF(eta,eta',zeta), with eta'_0 nonzero.
The phase weight is (1+|2 Im X+c0|)^-delta.
Two measure-preserving transformations yield the
missing integrability. First multiply all complex
coordinates by rho(t)=(1+it)^2/(1+t^2), leaving
beta unchanged. This is unitary real rotation;
all L_l,R_l,B_l and d_l are invariant. The phase
numerator after multiplication by 1+t^2 is the
real quadratic with coefficients 2 Im X+c0,
4 Re X, c0-2 Im X. Their maximum absolute value
dominates both |c0| and |X|. Apply SUB on [1,2],
using (1+t^2)<=5, and bound
(1+max(|c0|,|X|))^-delta/2 by the product
(1+|c0|)^-delta/4 (1+|X|)^-delta/4.
Tonelli and rotation invariance then bound the
OS integral by C(1+|c0|)^-delta/4 times
integral f(1+|X|)^-delta/4.

Next scale a_0 by t and b_0 by t^-1, t in [1,2].
The real Jacobian is t^2*t^-2=1; B_l is unchanged,
L_l increases and R_l decreases by at most a factor
4. Thus d_l after scaling is >=d_l/2 and the
same holds in the reverse direction. The upper bound
in the reverse direction follows directly from
L_l(new)<=4L_l, R_l(new)<=R_l. Multiplying the
transformed X by t gives a quadratic with constant
coefficient eta'_0 b_0. Apply SUB with delta/4,
using t<=2, to obtain C(1+|eta'_0 b_0|)^-delta/8
<=C |eta'_0|^-gamma |b_0|^-gamma away from b_0=0.
The exceptional hyperplane has measure zero.
Tonelli with the bounded distortion f(new)/f(old)
and the unit interval average reduces the problem
to the finiteness of integral f |b_0|^-gamma.

The C1 identity with L=L_1 and B=B_1 gives
d_0^2=L(|b_0-a_0 B/L|^2+(d_1/L)^2).
By KER with e=e_0 and gamma, integration over b_0
bounds that factor by

$$
C L^{-1+\gamma/2} (d_0|_{b_0=0})^{-(\gamma-e_0)}.
$$

Indeed |a_0 B/L|^2+(d_1/L)^2 equals
(d_0|_{b_0=0})^2/L by C1. All other d_l are
independent of b_0. Put alpha=gamma/2-e_0>0.
On the tail b_0=0 we have
d_1<=sqrt(L)d_0 and d_0>=|beta-c|,
where c=-Im(B_1-i beta) is independent of beta.
Hence split the negative power of d_0 into powers
-alpha and -gamma/2, and bound the tail by

$$
C L^{-1+\gamma/2+\alpha/2}
 d_1^{-\alpha}\prod_{l\ge1}d_l^{-s_l}
 |\beta-c|^{-\gamma/2}.
$$

Every d_l for l>=1 is sqrt(A_l^2+(beta-b_l)^2)
with A_l>=L: L_l>=L and R_l>=L for l>=1.
Thus apply SLOW with R=L and kappa=gamma/2 to
the beta integral (the sum of the exponents is
bounded by a fixed number). The resulting factor
L^-gamma/2 leaves exactly L^-1+alpha/2 times
d_1^-alpha and the remaining product. This is
TailInt with remaining nu_i=-e_(i+1). The OS
restriction says alpha>2 sum_(l>=1)e_l, so its
updated prefix and prefix-plus-twice-suffix sums
are all positive and alpha+2 sum nu>0. Section 5
proves its finiteness. Combining the two averages
and KER/SLOW proves the actual OS bound

$$
\mathrm{OSInt}\le C|\eta'_0|^{-\gamma}
 (1+|c_0|)^{-\delta/4}.
$$

All constants are independent of eta,eta',zeta,c0.
All integrations in these scalar inequalities are
nonnegative Tonelli; no oscillatory cancellation
or unproved interchange is used. This reconstructs
the scalar analytic component of xiExists_of_in.

## 8. Remaining geometric connection and exact scope

The source Xi candidate is the product of Euclidean
flag-volume powers Del_l(x)^(-s_l), with s_l just
below 2 (outer levels) and k (last level).
The two geometric assertions AAt and BAt must still
be established for the actual Haar and Gram-minor
coordinates. AAt is the group integral of the
singular reciprocal minors FsE weighted by gN^-A;
BAt is the unipotent integral of xiR weighted by
(1+|lambda|)^-delta. The scalar CH and OS estimates
above are the required tail integrals, not by
themselves the matrix-group assertions.

For BStepSucc the source uses an inductive e'>0
at delta/4. Set gamma=min(delta/8,e'/2) and
eS=min(e'/2,gamma/(4(r'+1)+4)).
Then each deficit at most eS gives
e_0+2 sum_(l>=1)e_l<gamma/2, and lowering the first
remaining exponent by gamma keeps its deficit
<=e'. The coefficient of the nonzero first simple
root in the transformed coordinates must be checked
by the actual frame computation inner_bound.
For AStepSucc the source peels one isotropic
flag pair; the scalar radial power in AStepFin
uses aw=2(2r'+k+1)-sum_l s_l. It is the actual
one-step Haar decomposition and determinant
factorization, not merely the numerical inequality,
that must justify reducing to CH. These geometric
identities remain the next target. No all-smooth
coefficient decay assertion is made.

For the actual application it is enough to use
compactly smoothed orbit vectors, as in #692.
If the diagonal lowest-vector coefficient has
pointwise decay of order A, its translates have
the same order, uniformly on compact translating
sets. Integrating against two compact smooth
functions gives the same decay for their matrix
coefficient. Left or right Lie derivatives of
this coefficient can be placed on the corresponding
compact smooth test functions by Haar change of
variables; those derivatives are integrable and
remain compactly supported. This proves InCC A j
for every fixed j, including five, on these
smoothed coefficients. To see the uniform bound
over unit Lie letters use a real Lie basis and
finite multilinear expansion. Intrinsic smoothness
extends locally to ambient charts. Source twists
by theta preserve these classes by #692. The mixed coefficient and period convergence are
verified below with the actual exponent used.

The prior #688 pointwise exponent N_H is enough
for the corresponding group L1 bound: N_H exceeds
2n(r+1), the crude group Haar exponent from #664.
It also exceeds AB and the subgroup inverse-growth
threshold 2 dim_R N. This supplies CCIntegrable
for the actual smoothed coefficient classes at
A=N_H, without asserting the general sharp
GNIntSharp at A=AB. No general a>=4n^3 claim follows merely from N_H.

## 9. Actual mixed period exponent

In the equivalent-representation branch of #692, let C
be the antiunitary intertwiner furnished
there (no assertion C squared is the identity is needed).
Put a=N_H and b=n^2+1, the loss AG+1 of JMixed.
For a smoothed orbit vector u, the coefficient
of Cu against Cw is bounded by a constant times
gN(g)^(-a): antiunitary transport gives the coefficient
of u against w at the conjugate group element and
fixed conjugation changes gN by bounded factors.
By irreducibility and cyclicity of w choose g2
with c0=<Cw,sigma(g2)w> nonzero. The ordinary coefficient
of w against sigma(g2)w also has exponent a.
Schur orthogonality, with inner products linear
in their second variable as in JMixed, gives

$$
\begin{aligned}
c_0\langle w,\sigma(x)Cu\rangle
={}&d_\sigma\int_G
 \langle Cw,\sigma(gx)Cu\rangle\\
&\qquad\cdot\overline{\langle\sigma(g_2)w,\sigma(g)w\rangle}\,dg.
\end{aligned}
$$

Since gN(g^-1)=gN(g) in the unitary H model and
gN(x)<=gN(g)gN(gx), the product bound is at most
a constant times gN(x)^(-(a-b)) gN(g)^(-b).
Indeed both factors gN are at least one, and a>b.
The group Haar growth exponent 2n(r+1)<=n^2 gives
the integral at b=n^2+1 finite by geometric shells.
Dividing by nonzero c0 yields the required mixed
decay a-b. If the reference vector is another
smoothed orbit vector v, express it as a compact
smooth average of translates of w. Integrate the
same pointwise bound with x replaced by h^-1 x;
compactness bounds the norm factors. The reversed
coefficient follows by conjugation and inversion.
Now

$$
2\dim_{\mathbb R}N=4r^2+4rk+2r<n^2,\qquad
a-b>n^2.
$$

The quadratic inverse Haar bound of #688 therefore
makes these mixed coefficients absolutely integrable
on N, and compact W adds only a bounded factor.
This is sufficient for the actual mixed periods
in the Schur argument, rather than the stronger
universal StMixed input requiring a>=aM.

## 10. Flag translation and assembly of the Xi majorant

In the exact InductiveHeisenbergInputs coordinates,
phiV' is an orthonormal totally isotropic (r+1)-tuple
for the Hermitian involution Hpk (k>=1). Given an
independent totally isotropic tuple Y, apply Euclidean
Gram--Schmidt in its given order to write Y=Q tau,
with Q orthonormal and tau upper triangular invertible.
All Q columns are still Hpk-isotropic. Decompose into
the positive and negative eigenspaces of Hpk. The two
Gram matrices of the projected columns add to the
identity and subtract to zero; each is half the
identity. This holds also for phiV'. Independent
unitary changes of orthonormal frames on the two
eigenspaces send phiV' to Q. Their direct sum is
a Euclidean unitary kappa commuting with Hpk, hence
belongs to Kset. The leading Gram determinant of Y
is the squared absolute determinant of the leading
block of tau. This proves IW with exactly the
specified Gram factors, not a generic choice of flag.

Apply to Y=x phiV'. In the hermitian pairing defining
Dl(x^-1 g), transfer x to the second argument using
x^*Hpk x=Hpk. For each l, upper triangularity restricts
the transformed first l+1 columns to that prefix.
The determinant acquires the conjugate determinant
of the corresponding tau block. Its absolute factor
is the prefix Euclidean volume. The right translation
g y has the same computation in the linear argument
with the unconjugated determinant of tau for y.
Thus the positive factors are exactly fsR(x) and
fsR(y) in the products of inverse powers, including
zero minors in extended nonnegative arithmetic.
Haar invariance and left/right Kset invariance of
Phi give TLeft and TBoth exactly.

The operator norm of each exterior power of g is
at most gN(g)^(l+1). Since phiV' and Hpk phiV'
are orthonormal tuples, the exterior pairing
bounding Dl(g) gives |Dl(g)|<=gN(g)^(l+1).
Thus for nonnegative s_l with sum (l+1)s_l<=A,

$$
gN(g)^{-A}\le\prod_l|D_l(g)|^{-s_l}.
$$

This gives DET (zero exponents contribute one).
For SAdm, s_l>0 and sum (l+1)s_l<
(r+1)(r+k)<AB. In CoefBound the product of norms
is bounded using the weighted sup norms, then DET
on g's translated argument; applying TBoth to
Phi(g)=gN(g)^(-A) leaves exactly JInt times the
two fsR factors. To obtain the actual xiR rather
than fsR, conjugate x,y,g simultaneously by Hpk.
Hpk belongs to Kset, squares to identity, preserves
Haar and gN, and sends phiV to phiV'. Therefore
fsR(Hpk x Hpk)=xiR(x). This proves CoefStep conditional
on JInt finiteness, with the exact source candidate.

For XiIntStep, compact W stabilizes the character,
and conjugating N by W preserves its Haar.
For h in W and m in N, write mh=h(h^-1 m h).
Every prefix volume Del_l(h v) is at least
Del_l(v)/||h^-1||_op^(l+1), by the inverse exterior
operator bound. The compact factors thus cost only
a uniform constant in xiR. Substitute h^-1 m h
and use character invariance. Since the exponent
2 weight is no larger than the 1/2 weight, the
required integral is bounded by a fixed constant
times IInt(muN,z,s,1/2) times the finite Haar mass
of W. Repeat for W'. This is XiIntStep with precisely
the two BAt inputs, and measurability follows from
the positive Gram determinants on G.

Disposition: regularized averaging, conditional
orbital pairing equality, scalar tail analysis,
flag translation and majorant assembly, and the
actual mixed period estimates are reconstructed.
The residual Xi geometry is the exact boundary
RH_A26_XI_FLAG_MINOR_GEOMETRY_OPEN: AAt/AStep and
BAt/inner_bound, including the actual one-step Haar
and determinant identities, with source IntFormula
and IntNormB normalization still inputs. Only after
those are independently established may the rank-one
criterion of #692 close the actual Bessel uniqueness
argument. No general multiplicity-one theorem,
independent certification or new Lean replay is claimed.
