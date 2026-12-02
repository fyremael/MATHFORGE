# RH-A26 D05: weighted derivative integrability and the smooth regular datum

Continues controller #577 and protected #668 (11a77f1e829c09d56a85e0725acde94145bc97c5). Original archive SHA256 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc. Sixteen source files matched the original archive in capture 02455e4a9fb341b2ac98cc8c87210dc3 (companion manifest). Conventional reconstruction of the actual ClassTwoEntries.r0bG and regular smooth-vector bridge; not a new original Lean replay or certification.

## 1. The exact analytic problem and conventions

Let G=U(p,q), J the diagonal signature matrix, n=p+q, and use the right-translation derivative R_X f(g)=d/dt f(g exp(tX)) at zero for real Lie algebra X. Its complexification on the matrix unit e_ij is E_ij, in the convention of the source's Eab. Put s_ij=+1 for equal signature and -1 otherwise. With the conjugate-linear involution on the complexified Lie algebra Z -> -J Z* J, differentiation of conjugate functions gives E_ij conjugate(f)=-s_ij conjugate(E_ji f). All differential identities below are on the group, not on arbitrary extensions off the group. The matrix-unit commutators follow by differentiating the matrix multiplication action (vector field g -> gX), and complexifying. Thus the ambient smooth functions modulo equality on G form the actual differential module used by the source.

Write C=sum_ij E_ij E_ji and C_K=sum_(same sign i,j) E_ij E_ji. The source assumes a finite-dimensional smooth function space W preserved by compact derivatives on G, with C=c on W, and with finite weighted squared norm for each w in W. For a>=0 its weight is exp(2a h(g)), h(g)=log(||g||_F²). It must prove every derivative word of every member of W has finite weighted squared norm, and then justify adjoint identities. For the datum used in the previous coefficient-identification proof, only a=0 is necessary. We reconstruct the stronger source statement.

## 2. The logarithmic radius and compact integration by parts

For n>0, g*Jg=J gives g^{-1}=Jg*J and hence |det g|=1. The squared singular values have product one, so their sum ||g||_F² is at least n. Therefore h>=0 and smooth. The case n=0 is the trivial group with no derivative operators (source convention log(0)=0). For real X in the Lie algebra,

$$
R_X h(g)=2\mathrm{Re}\,\mathrm{tr}(g^*gX)/\|g\|_F^2,
\qquad |R_X h|\le 2\|X\|_F .
$$

Indeed d/dt (g exp(tX))=gX at zero, Cauchy–Schwarz gives the first norm bound by 2||gX||_F/||g||_F, and Frobenius submultiplicativity finishes it. For E_ij decompose e_ij into the two real Lie algebra parts X+iY using the involution. Set L_ij=2(||X||_F+||Y||_F), as in lieDerivativeLogFrobeniusBound. For real smooth profile b, |E_ij b(h)|<=L_ij |b'(h)|.

The source proves compactness of the Frobenius sublevels: the defining equation is closed, bounded matrix sublevels are compact, and the inverse on this set is the continuous expression Jg*J. Haar measure on each such set is finite. Haar is right invariant as well as left invariant: for U(p,q) the adjoint action on the complexified Lie algebra gl_n is conjugation, whose complex determinant is (det g)^n(det g^{-1})^n=1. Its real restriction to the real form therefore has real determinant one. This gives unimodularity, including the compact and trivial cases. For a smooth compactly supported phi, the translated integral is constant in t. Its derivative can be taken under the integral because for |t|<=1 the derivatives have support in a fixed compact thickening of supp(phi), namely supp(phi) exp([-1,1]X), and are uniformly bounded there by continuity. Consequently integral R_X phi=0. Complexifying yields integral E_ij phi=0. This proves the two premises of r0bG rather than assuming integration by parts for functions with unverified tails.

## 3. The uniform cutoff energy estimate

Take the source's smooth nonincreasing profile chi(t)=smoothTransition(2-t), equal to one for t<=1 and zero for t>=2, with 0<=chi<=1 and derivative bounded by B. For R>=1 put chi_R(g)=chi(h(g)/R), w_R=e^{2ah} chi_R² and w=e^{2ah}. Then chi_R increases to one as R increases, w_R<=w, and

$$
|E_{ij}w_R|\le K_{ij}w\chi_R,\qquad
K_{ij}=(2B+2a)L_{ij}.
$$

Here the weight derivative is 2e^{2ah}chi_R times (E_ij chi_R+a chi_R E_ij h). The 1/R from the cutoff derivative is bounded by one. This formulation never divides by chi_R, including where it is zero.

Let u be smooth and suppose U=int w|u|² and V=int w|Tu|² are finite, where

$$
T=\sum_{ij}s_{ij}E_{ji}E_{ij}=2C_K-C.
$$

No global first derivative integrability is assumed. All terms below have compact support, so the integrals exist. Integrate the derivative of w_R u conjugate(E_ij u) using Section 2 and the complex conjugation rule. With I_ij=int w_R |E_ij u|², the identity is

$$
I_{ij}=-\int(E_{ij}w_R)u\overline{E_{ij}u}
+s_{ij}\int w_R u\overline{E_{ji}E_{ij}u}.
$$

Sum over i,j and take real parts. The first integrals have absolute values bounded by int K_ij (sqrt(w)|u|)(sqrt(w)chi_R|E_ij u|), hence by (K_ij² U+I_ij)/2. The sum of the second integrals is int w_R u conjugate(Tu), with absolute value <=(U+V)/2. Moving half of the sum of I_ij to the left gives the exact source estimate

$$
\sum_{ij} I_{ij}\le
\left(1+\sum_{ij}K_{ij}^2\right)U+V .
$$

The right-hand side is finite and independent of R. For integer radii R=N+1 the integrands are nonnegative, measurable and increase to w|E_ij u|², because h>=0. Monotone convergence proves the same bound without cutoffs. This is the actual integrable_lie_derivative_weighted implication. It is a coercive estimate involving the *signed* Casimir difference, not an elliptic estimate from the indefinite full Casimir alone.

## 4. Why the induction does not consume two extra derivatives

In the quotient of ambient smooth functions by equality on G, let W_k be the span of E-word translates of W of length at most k. All derivatives are tangent, so equal restrictions give equal derivatives. Every W_k is finite-dimensional. Compact derivatives preserve W_k: commute a compact generator to the right through a word, using the matrix-unit bracket, which replaces one matrix-unit factor by a linear combination of single factors, and apply the compact stability of W at the end. The full Casimir C commutes with every matrix unit by cancellation of reindexed bracket sums, so C=c on every W_k. Thus C_K and T=2C_K-C preserve W_k, although an individual noncompact derivative can raise k by one.

At degree zero the weighted norm is finite by assumption. If the weighted squared norms of all words of length at most k are finite, the same holds for every finite linear combination by the triangle inequality in weighted L². In particular u in W_k and Tu in W_k meet both hypotheses of Section 3. Hence every E_ij u is weighted square-integrable. These span W_(k+1) together with W, so induction proves every word has the required integrability. No compact Casimir spectral bound, classification of discrete series, or smooth-vector assumption on the L² class is needed. Smoothness of the scalar functions themselves follows at each step by differentiation of local smooth extensions.

The remaining assertion of SmoothVectorGrowthBound is the unweighted signed adjoint pairing. Since h>=0 and a>=0, w>=1, so weighted integrability implies ordinary square integrability. For u and v two arbitrary derivative words, the products (E_ij u) conjugate(v), u conjugate(E_ji v), and u conjugate(v) are integrable by Cauchy–Schwarz. Apply Section 2 to chi_R u conjugate(v). The error is bounded by (B L_ij/R)||u||_2||v||_2 and tends to zero. Dominated convergence removes the cutoff from the other two products. Therefore

$$
\int_G(E_{ij}u)\overline v
=s_{ij}\int_G u\overline{E_{ji}v}.
$$

This supplies the signed infinitesimal unitarity statement of r0bG without an earlier appeal to global adjoints of unbounded operators.

## 5. From scalar derivatives to genuine smooth representation vectors

For the Haar L² space, use R(g)f(x)=f(xg). Right invariance makes each R(g) unitary and strong continuity follows first on continuous compactly supported functions by compact-support domination and uniform continuity on a compact neighborhood, then on all L² by density and the unitary norm bound. This is the source's rregRep_cont mechanism. Write [f] for the L² class of a smooth scalar function with all matrix-unit derivative words in L² (IsSmoothL2). In real Lie algebra directions X, R_X f is a fixed linear combination of the E_ij f, so is also in L² with all its derivative words.

The scalar fundamental theorem along x exp(sX) gives f(x exp(tX))-f(x)=int_0^t (R_X f)(x exp(sX)) ds. The integrand is jointly continuous and its L² norm is constant in s. Cauchy–Schwarz on the finite interval and Tonelli give square integrability of the scalar integral. Pairing against an arbitrary L² test function is justified by Cauchy–Schwarz and Fubini, so the scalar integral represents the Bochner integral in L². Strong continuity gives

$$
\left\|\frac{R(\exp(tX))[f]-[f]}t-[R_X f]\right\|_2
\le\sup_{|s|\le |t|}\|R(\exp(sX))[R_X f]-[R_X f]\|_2
\longrightarrow0 .
$$

Thus the derivative is a norm derivative for both signs of t. Repeat on derivative words to identify iterated derivatives.

To verify the stronger ambient-local smoothness in SlmPhiCont.slm_smooth, take a smooth local retraction gamma from an open matrix neighborhood to G, identity on its intersection with G. Such a retraction follows from the embedded Lie subgroup chart theorem, or directly by the real implicit function theorem for g*Jg=J, whose derivative at g maps gX to X*J+JX, surjective onto Hermitian matrices by X=JH/2 for Hermitian H. In the source slm_exists_ret supplies this chart. On the open neighborhood the L² map is Phi(q)=R(gamma(q))[f], with proposed differential

$$
D\Phi(q)[H]=
\sum_{ij}(\gamma(q)^{-1}D\gamma(q)[H])_{ij}
R(\gamma(q))[E_{ij}f].
$$

The matrix coefficients are smooth because gamma is smooth and inverse on G is J gamma* J. The translated vectors are continuous in L². Thus the displayed linear map depends continuously on q in operator norm (finite-dimensional source space, finite sum). For a segment q+sH in the open set, the scalar chain rule applied to f(x gamma(q+sH)) gives exactly that differential integrand. The same L² Fubini argument justifies its integral; the norm of the remainder after subtracting D Phi(q)[H] is bounded by ||H|| times the supremum along the segment of the operator norm difference of the proposed differentials. This is o(||H||) by continuity. Hence Phi is genuinely C¹. Since each E_ij f again has IsSmoothL2, induction shows all translated derivative functions in the formula are C^r for any r, so Phi is C^(r+1). This proves C^infinity for every f with the hypothesis. On G, Phi equals the orbit map, giving the source's actual SmoothOnGV condition. Differentiation in the two real parts of a complex matrix unit gives smE_ij[f]=[E_ij f], precisely RightDerivativeToL2.rightDerivative_toL2. No representative evaluation on a general L² class is used.

## 6. Apply to the constructed function: exact remaining premise

In EqZeroOfDatumEmbeddingEqZero.datumFunction_isSmoothL2, fix u in the finite-dimensional compact type T.V and take W to be the image of v -> f_v, f_v(g)=<u,PsiM(g)v> (linear in the second slot). Its dimension is at most dim(T.V). The actual IsPsiFor package supplies scalar smoothness, right compact equivariance, L² of the operator norm, and C PsiM=c PsiM. Compact differentiation yields E_ij f_v=f_(d tau(e_ij)v) for equal signs. C f_v=c f_v by applying the fixed continuous coefficient functional to the operator identity. L² follows from |f_v|<=||u||||v||||PsiM||. Sections 2–4 at a=0 prove every word is in L²; Section 5 supplies the smooth regular vector and exact derivative transport. In particular the L² datum J of #665 has C=c on its image as a genuine derived representation, conditional on the remaining differential identity for PsiM. The analytic argument does not prove this identity.

## 7. Disposition and next evidence action

The weighted energy estimate, signed integration by parts, finite derivative-layer induction, and smooth regular-representation domain bridge are now reconstructed. Standard Haar regularity/density, elementary embedded Lie group calculus and finite-dimensional matrix calculus are used; source hypotheses on W are retained. The full Casimir on the actual discrete-series side was reconstructed in #668. The one material remaining premise specific to this coefficient-identification bridge is the constructed function's differential Casimir identity (together with its actual smoothness/equivariance package as applicable). Do not infer it from the previously established decay bound or from the desired coefficient identity itself.

Boundary RH_A26_PSIM_DIFFERENTIAL_CASIMIR_IDENTITY_OPEN. Deterministic next action: trace and reconstruct LholClmEventually.psiM_casimir and the scalar principal-minor/Casimir differential calculation on which it rests; check the actual normalization and smoothness of PsiM. Then reconcile the coefficient-identification inputs end to end. Bessel nonvanishing, multiplicity-one and chart/arithmetical estimates remain separate downstream leaves; no new Lean replay or certification is claimed.

Evidence: 3750072056c94ae7a7fb8abee29e0494 (actual r0bG and IsSmoothL2 statement); a0496bb10862407db3d0d2f66377f219 (log radius and compact integration); dab50ff0dfd341caae6874b6b1cdb370 (energy and induction); 486939340a4a4f6e86b12243caac0703 (signed pairing and regular representation); 6ba64cc9a4c34feaa3097c4064d9b415 (datum and regular bridge); 5ffeaf82aa5c49708c35f3c4167c837b (local segment estimate and governance). Original source identity manifest capture 02455e4a9fb341b2ac98cc8c87210dc3. Prior publication #3932 merged ecdd36c965fdf2135735434bd8ee5ba12f79321b, deployment 46891893776 succeeded, browser capture b1cabb5ae4ac4c05aaa36ba1642697ae verified 205+670 math wrappers on desktop and mobile, no errors or overflow. Evidence retained publication-paint-3932 manifest b20f548be7d5fc2d9ab08c82cc439a0a95cf13bc718d67ebef576c818ffd9f48. Oversized command rejected without execution b7597afdd26f4847b3f894acf7d144ef; recovered by splitting writes.
