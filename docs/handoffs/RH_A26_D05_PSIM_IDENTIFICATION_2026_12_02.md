# RH-A26 D05: lowest-K coefficient identification by rigidity

Continuation of #577 and protected #664 (5b37ca0c3f497856859815f3178dfc7562b4695f). Original archive SHA256 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc. Companion manifest records 25 exact archive-matched files (capture be117a5cbd284aefb34e4b399cb882cc). Conventional reconstruction of the selected CoefDec route; not a new kernel replay, certification, or independent proof of every input below.

## 1. Realize the constructed function as a datum in the regular representation

Use inner products linear in the second argument. Let G=U(p,q), K its compact subgroup, T the irreducible finite-dimensional unitary lowest K-type, W its space, and Lambda=lowK(epsilon,lambda). The actual IsPsiFor requires bi-K equivariance, Psi(1)=I, smoothness, right Casimir eigenvalue c=casVal(lambda)=||lambda||²-||rho||², and operator-valued L² for Haar measure. PsiGelfand.psiExists and exists_isPsiFor supply it from the actual PsiM construction and the stipulated gap. The explicit decay was reconstructed in #664; the smooth Casimir identity of PsiM is a separate source input (LholClmEventually.psiM_casimir).

Fix nonzero u in W. Define Jv in L²(G) by (Jv)(x)=<u,Psi(x)v>. The L² condition on Psi bounds the norm of each scalar function. The source uses right regular action R(g)f(x)=f(xg); G is unimodular. Right K-equivariance gives R(k)Jv=JT(k)v. The kernel of J is K-stable, and J is nonzero since Ju(1)=||u||²>0, continuity and Haar positivity make its L² class nonzero. Thus J is injective by irreducibility. The positive operator J*J commutes with T(K), so Schur gives J*J=bI with b=||Jw||²>0 for any unit w, in particular T.w. This proves the actual inner_uniformisationL2_eq_norm_sq_mul_inner used by ffa_form. It does not presume Psi is a positive-definite group function.

The finite-dimensional space J(W) is preserved by compact derived operators and has the indicated Casimir eigenvalue by scalar evaluation. Smoothness as an L² vector is stronger than pointwise smoothness. The actual IsSmoothL2OfCasimirEigen.isSmoothL2_of_casimir_eigen invokes ClassTwoEntries.r0bG to obtain L² for every derivative word, then the regular representation smooth-vector bridge. This uses the integration-by-parts/log-Frobenius cutoff estimate square_integrable_of_lipschitz, not formal differentiability of an arbitrary L² function. Retain this as an analytic input. Given it, J(W) is an irreducible smooth lowest-K datum of eigenvalue c.

## 2. The algebraic spectral separation and analytic closure

In source notation E_ab are the complexified matrix-unit operators on the smooth vectors, satisfying the gl commutator and signed infinitesimal adjoint relations. Let V be a finite-dimensional irreducible smooth K-datum of weight Lambda and Casimir c. Let L_m be the filtration by at most m noncompact matrix-unit applications to V. Compact commutators preserve each L_m, each layer is finite-dimensional, and the union is the enveloping-algebra generated subspace M. Let H_V be its Hilbert closure.

The crucial exact source inequality is LayerBound.khw_layer_succ_bound: a nonzero K-highest vector of weight mu in L_m orthogonal to L_(m-1), m>=1, satisfies

$$
c_K(\mu)\ge c_K(\Lambda)+2m(h-n+1),\qquad h-n+1>0.
$$

It also has mu-Lambda a sum of m noncompact roots in the specified orientation. Its proof uses lift_layer, position_perp, phi_Wm_position and bochner_ineq, including the gap h>npq+1. The compact Casimir scalar is obtained by the highest-weight calculation. The lifted P is nonzero, so its squared norm can be divided out. The Bochner inequality itself and the position lemma are not independently reconstructed in this tranche.

The orthogonal differences L_m minus L_(m-1) are K-stable, since the compact operators and their adjoints preserve the layers. Decompose any highest vector by the orthogonal layer projections; each component satisfies the same compact weight and raising equations. For mu=Lambda no positive-degree component can be nonzero by strict positivity above. Thus every Lambda highest vector of M belongs to V. This reconstructs khw_lowK_mem from the exact layer bound, not from an unqualified assertion of multiplicity one.

For the Hilbert closure, derivative stability alone is insufficient. The actual AnalyticVectors.Analytic.exists_orbit_bound derives for v in L_k, X noncompact, s=||X||_F,

$$
\|d\sigma(X)^m v\|\le s^m\|v\|\prod_{\ell=0}^{m-1}(A+\sqrt2(k+\ell)).
$$

A>=0 is a fixed constant arising from the compact Casimir bound and the given full Casimir value. Given this bound, the ratio of successive Taylor majorants tends to sqrt(2)s|t|, so the series converges on |t|sqrt(2)s<1 (zero factors or X=0 are trivial). The norm of the Taylor integral remainder is bounded by the next derivative term, using the unitary orbit and its differentiability; hence the sum represents the orbit. Subdivide arbitrary time into small intervals and use invariance of the closed span under each small step; compact directions are handled by K-stability of the layers. Polar decomposition yields G-stability of H_V. Conversely, a closed G-invariant subspace containing V contains its derived words by difference quotients. Thus H_V equals the closed span of G-orbits of V. The derivative norm estimate's input exists_sum_nc_norm_sq_le is a residual source premise; the convergence and closure steps are reconstructed.

## 3. Orthogonality propagates from V to H_V

Here is the actual RorthFunctionalEqZero mechanism, reconstructed without assuming the conclusion. Let B:V->H be a K-intertwiner whose image is orthogonal to V. For a highest vector w of V put f(y)=<Bw,y> on M. By differentiating the compact equivariance in the second slot (no smoothness of Bw in noncompact directions is required),

$$
f(E_{aa}y)=\Lambda_a f(y),\qquad f(E_{ba}y)=0
$$

for a<b of the same signature in the second equation. On each finite-dimensional L_m represent the restricted functional by its Riesz vector z_m: f(y)=<z_m,y>. The compact adjoint identities and invariance of L_m imply E_aa z_m=Lambda_a z_m and E_ab z_m=0 for the compact raising pairs. For example, test the diagonal difference against every element of the layer; test the raising image against every layer vector using its adjoint E_ba. Thus z_m is a highest vector of weight Lambda. Section 2 gives z_m in V. As f vanishes on V, ||z_m||²=f(z_m)=0. Consequently f is zero on every layer and on M.

The set of v in V for which <Bv,M>=0 is a compact-invariant subspace: use compact equivariance, compact stability of M (or its closure), and unitarity. It contains the nonzero highest vector, so equals V. Continuity extends the orthogonality to H_V. This is rigid_orth_closure. If the range of B is in H_V then B=0, the actual rigid_multOne conclusion. In particular any other irreducible lowest-K copy in H_V must equal V: subtract its orthogonal projection onto V from an isomorphism into that copy, yielding such a B; its range is then in V, and irreducibility gives equality. This avoids silently upgrading an algebraic highest-vector statement to a Hilbert one.

## 4. Recover Psi by compression: FormulaF

Apply the preceding result in H_V for V=J(W), with R the regular action. Fix g in G and v in W. Since J is an isomorphism onto its closed finite-dimensional range, there is a unique q in W with P_V R(g)Jv=Jq. Set x=R(g)Jv-Jq, in H_V and perpendicular to V. Let a=Psi(g)v-q. The compact average

$$
B_a(z)=\int_K \langle T(k)a,z\rangle R(k)x\,dk
$$

is a bounded linear map from W into H_V, and is a K-intertwiner by left Haar invariance: changing k to k0 k transforms B_a(T(k0)z) into R(k0)B_a(z). Because V is K-stable, every R(k)x is orthogonal to V. Section 3 forces B_a=0. The source proves this through ffaB_equiv, ffaB_mem and ffa_kmap_zero (the latter also gives a graph-of-intertwiner argument using I+B J*).

We must not evaluate an arbitrary L² class at the identity. Here x has the continuous representative F(y)=<u,Psi(yg)v-Psi(y)q>. The compact averaging integral has continuous representative

$$
b_z(y)=\int_K \langle T(k)a,z\rangle F(yk)\,dk.
$$

To justify the representative, pair the Bochner L² integral with each indicator of a compact measurable set S, and use Fubini on S times K, where the integrand is continuous and bounded. The resulting integrals agree with those of b_z. Since B_a(z)=0, all such compact-set integrals vanish. Local Haar regularity and full support then imply b_z=0 pointwise (a nonzero continuous complex function would have a suitably rotated real part strictly positive on a compact neighborhood of positive measure). This reconstructs ffa_eval without point evaluation on L².

At y=1, z=u, left K-equivariance and Psi(1)=I give F(k)=<u,T(k)a>. Hence

$$
0=b_u(1)=\int_K|\langle u,T(k)a\rangle|^2\,dk
=\frac{\mu_K(K)}{\dim W}\|u\|^2\|a\|^2.
$$

The Haar mass and dimension are positive finite and u is nonzero. Thus a=0, i.e. q=Psi(g)v. Since J*J=bI,

$$
J^*R(g)J=b\Psi(g).
$$

This is the actual formulaF, with b the squared norm of the image of the unit highest vector. It is an identity for every group element, not an asymptotic or an almost-everywhere statement. In particular Psi has a genuine positive-definite matrix-valued coefficient realization.

## 5. Identify the regular realization with the given discrete series

Suppose two unitary representations have smooth lowest-K data V1,V2 with the same Lambda and the same Casimir value c under the gap. Finite-dimensional compact highest-weight uniqueness supplies an isometric K-isomorphism phi:V1->V2. In their Hilbert direct sum consider the diagonal datum (v,phi(v)) and the anti-diagonal K-map v'->(v',-phi(v')). The diagonal datum retains the same compact type and Casimir scalar; the anti-diagonal map is perpendicular to it at the identity. Section 3, applied to the direct sum, extends that orthogonality to all diagonal translates. Thus for all g,

$$
\langle v',\sigma_1(g)v\rangle
=\langle\phi(v'),\sigma_2(g)\phi(v)\rangle.
$$

This is rigid_universal. It does not assume that the two generated subspaces are equivalent.

For arbitrary orbit vectors the Gram matrices agree, since the pair of group elements reduces by unitarity to g^{-1}g'. Define the linear map on finite orbit sums sending sum_i sigma1(g_i)v_i to sum_i sigma2(g_i)phi(v_i). Equality of squared norms proves independence of the presentation, isometry and injectivity. Its image is dense in the second orbit closure. Completion extends it to a surjective isometry intertwining each group element, by continuity and the group law. This is PropsEquiv.data_unitary_equiv. The orbit closure of a nonzero datum in the irreducible actual representation is all H. For the regular realization it is precisely H_V. No circular appeal to classification or positive definiteness of Psi occurs in these steps.

The actual IsDS assumptions include a lowest K-type and Vogan-norm minimality. The source first produces a smooth datum by compact-equivariant mollification on the finite-dimensional K-type. A smooth compactly supported kernel sufficiently concentrated at the identity approximates the identity uniformly on the unit sphere of that finite-dimensional space; average the kernel under compact conjugation to commute with K, preserving the approximation on that sphere. Convolution gives smooth vectors by translating and differentiating the compact kernel in the integral. The resulting map is injective (error norm <1), so its image is the same irreducible K-type, though not necessarily the original subspace. This yields the datum required by Arbitrary.exists_datum_of_isKTypeOf.

The source does not simply assume its quadratic Casimir value. CompactIsDSUniqueOfCas.cfa_no_of_vogan rules out a nonzero compact highest vector of weight Lambda-root(a,b) in the first layer for a<b of unequal signature: it would generate a finite-dimensional compact irreducible subspace with strictly smaller Vogan norm, contradicting IsDS. The strict weight inequality is vNormSq_lowK_sub_root_lt. CFPrime.casimir_eq_casVal_of_no then uses a nonzero highest-weight vector in V tensor Fock, annihilation by dOp and dOp' via tens_khw_vanish, and the identity two_D_sq. The squared-Dirac relation yields the Casimir eigenvalue on that tensor vector. Contract a nonzero Fock coefficient to obtain a nonzero vector in V in the desired eigenspace. Centrality and compact irreducibility force the entire datum to have that eigenvalue. The Fock vector construction, vanishing and squared-Dirac identity remain to be independently proved. They are the genuine source route to the Casimir premise, not supplied by Schur or Vogan minimality alone. Likewise the smooth datum derivation is distinct from the L² derivative bridge for the regular datum.

Now let U:H_V->H be the resulting unitary equivalence. Define j=b^{-1/2}UJ. By the Gram identity j is isometric, K-equivariant, and its range is the full lowest K-isotypic subspace by Section 3. From Section 4 and intertwining,

$$
j^*\sigma(g)j=\Psi(g).
$$

For a unit lowest-K vector w_actual=jv, the vector v is unit. Thus the actual matrix coefficient has norm at most ||Psi(g)||. This reconstructs the exact compression and normalization in anyF and CoefDec.coef_dec_of_isDS, conditional on the named analytic and algebraic inputs. The previous weighted integral now follows under those same inputs.

## 6. Scope and deterministic continuation

Established here in conventional mathematics: the nonzero injective L² embedding and scalar Gram form; propagation of orthogonality using finite-layer Riesz duality; layer-gap implication excluding other lowest-K copies; closure implication from the Taylor norm bound; compact averaging and continuous representative recovery yielding FormulaF; direct-sum rigidity, orbit Gram extension, and exact normalized compression. The source's IsDS-to-Casimir mechanism is traced and its tensor contraction/centrality step reconstructed, not its full Fock algebra. These proofs are conditional on the source inputs explicitly retained above.

Next independent obligations:
- LayerBound: lift_layer, position_perp, phi_Wm_position, bochner_ineq; verify the actual Bochner lower bound and its sign/gap constants.
- AnalyticVectors: exists_sum_nc_norm_sq_le; verify the uniform per-layer derivative norm estimate. Also ClassTwoEntries.r0bG and the smooth L² derivative bridge.
- CFPrime: lowFock_exists, tens_khw_vanish, two_D_sq and the strict Vogan root inequality; verify the actual Casimir scalar for arbitrary IsDS.
- PsiM smooth Casimir identity LholClmEventually.psiM_casimir, and compact highest-weight existence/uniqueness and smooth compact datum inputs.

The deterministic next mathematical action is reconstruct LayerBound's actual Bochner estimate (BochIneq.bochner_ineq and its source position lemmas), then the Fock/Casimir and analytic-vector estimates. These remaining premises prevent unconditional coefficient identification and weighted decay; actual BesselNVGap, BesselOfW, BesselMultOne, ABound, arithmetic sections and uniform row estimates remain open.

Boundary RH_A26_BOCHNER_RIGIDITY_CASIMIR_FOCK_AND_SMOOTH_VECTOR_INPUTS_OPEN.

Evidence: 9f3cc76f1433410182536327b93ed389 (anyF, datum); dc9a5254290641e8bdc8b360997374a7 (FormulaF, equivalence); a3796d80ef2b41aa98d05722b10598bd (Arbitrary and formula dependencies); 3366b4e0c52549e9acd69e1959c25cc8 (compact averaging and evaluation); 0a6b677cb5f54312a0ea45f2abc759af (Fock route); 156ddd74dfb24b9cb69be9ba639293b2 (Gram extension, lowK, smooth L²); af1c20d181d942aa81119bd61b3c7100 (direct-sum rigidity and Vogan); ccd773fe75ff49b8b575fe1a80567774 (closure); 63bd0e49646941fdba4d96332e5819ce (Riesz and layer/analytic estimates); 82279f81b3a544d9af9cde151263703d (layer bound and Casimir contraction). Supplemental inspection 36071d01d1c844fba2c246780d7d522d locates future inputs, not additional archive-matched evidence. No new compiler replay or independent-system attestation claimed.
