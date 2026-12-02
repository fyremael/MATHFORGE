# RH-A26 D05: reconstruct the Bochner rigidity inequality

Continues protected MATHFORGE #665 (091975b5eba8a7c117f9ad1d13448e8792829b18), controller #577. Original archive SHA256 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc; 23 files matched archive bytes in capture a8f713e25729487496f6f960f30fce29. Conventional reconstruction, not a new Lean replay or certification.

## 1. The actual finite-dimensional model

Let epsilon label the two signatures, n=p+q, E_ab the complexified derived matrix-unit operators. Use the commutator [E_ab,E_cd]=delta_bc E_ad-delta_da E_cb and signed adjoint E_ab*=E_ba for equal signs, -E_ba for opposite signs, on the common invariant domain. V is finite dimensional, compact irreducible of highest weight Lambda=lambda+rho_N-rho_C, and the full quadratic Casimir acts on V as c=||lambda||²-||rho||². The latter is an explicit hypothesis, not established here for arbitrary IsDS. The parameter is strictly decreasing and each cross-sign weight difference has absolute value at least h>npq+1.

Write H for the finite-dimensional Hilbert space spanned by opposite-sign matrix units with the Frobenius inner product. The source's ncV at degree m is exactly H^{tensor m} tensor V, realized by arrays supported on noncompact index words, with sum of squared coordinate norms. The factor action is A_ab X=[e_ab,X] on a matrix slot, and M_ab acts on V. For compact a,b, these preserve H and V, and A_ab*=A_ba, M_ab*=M_ba. The diagonal action is B_ab=M_ab+sum_i A_ab^(i). The contraction Phi_m sends a word tensor to its corresponding product of E's applied to the last vector. The commutator product rule makes Phi_m intertwine B and E.

Set C_K(D)=sum_{a,b same sign} D_ab D_ba. Define X_i=sum_{a,b same sign} A_ab^(i) M_ba. Each X_i is self-adjoint: interchange a,b after taking adjoints and commute the independent slots. It commutes with B_cd for same-sign c,d. Indeed, the contribution from [M_cd,M_ba]=delta_db M_ca-delta_ac M_bd cancels the two contributions from [A_cd,A_ab]=delta_da A_cb-delta_bc A_ad after reindexing the compact pairs. The other slots commute. Thus each eigenspace of X_i is a compact submodule. These are the actual crossOp symmetry and commutation identities.

On one noncompact slot the compact factor Casimir is nI: on Hom(C^q,C^p), the two blocks act by left multiplication and negative right multiplication, with no mixed terms because a compact matrix unit lies in just one block. The left sum gives pI and the right sum qI; the reverse block gives the same nI. At degree m, the factor Casimir for the sum of slots is nonnegative, since its quadratic form is a sum of ||(sum_i A_ba^(i))P||². The V action contributes c_K(Lambda)I. For any highest weight mu, the compact Casimir is c_K(mu)=||mu+rho_C||²-||rho_C||²: commute the paired compact lowering and raising operators, use the highest-vector annihilation and sum diagonal terms. Centrality extends this scalar to the compact module it generates.

## 2. The precise one-slot spectral gap

For a nonzero eigenspace of X=X_0 at degree one, choose a compact highest vector (finite dimensional, commuting diagonal self-adjoint operators, maximal weight under compact raising). Its weight is Lambda+root(r,s) for an opposite-sign pair. Here is the actual khw_big_weight argument, which works for any degree m and does not rely on a blanket tensor-product weight assertion. In its finite array choose a nonzero coordinate indexed by kappa maximizing sum_i (r_i-s_i). The diagonal equations give its weight as mu-sum_i root(r_i,s_i). In the raising equation for a<b of the same sign, both factor terms refer to coordinates with larger index sum, because replacing a first index a by b or a second index b by a increases the sum by b-a. Both vanish by maximality. The selected coordinate is therefore a nonzero highest vector in V and has weight Lambda, by compact irreducibility/highest-weight uniqueness (the standard lowering-word proof applies). This yields the stated weight, and in degree m yields a sum of m noncompact roots.

Expanding the one-slot Casimir gives 2X=C_K(B)-C_K(M)-nI. On this highest vector its eigenvalue theta satisfies

$$
\theta=\lambda_r-\lambda_s+(\rho_N)_r-(\rho_N)_s+1-n/2.
$$

Let U_a and D_a count opposite-sign indices above and below a in the chosen ordering; rho_N(a)=(U_a-D_a)/2. For opposite r,s their opposite-sign counts add to n. If r<s, U_r>=1 and D_s>=1, so rho_N(r)-rho_N(s)>=2-n/2. Indeed, (U_r+D_s)-(D_r+U_s)=2(U_r+D_s)-n, giving rho_N(r)-rho_N(s)>=2-n/2. In particular theta>=h-n+1, the source bound. If s<r, D_r>=1 and U_s>=1, giving rho_N(r)-rho_N(s)<=n/2-2, hence theta<=-h-1. Both statements hold with the source's constants. The compact case p q=0 has no nonzero slot; otherwise p,q>=1 and h>npq+1>=n+1. No zero eigenvalue is possible. Negative eigenspaces can only have highest weight Lambda-root(a,b), a<b opposite signs. Orthogonal spectral decomposition on H tensor V gives W_minus and W_plus, and on W_plus

$$
\langle Xz,z\rangle\ge(h-n+1)\|z\|^2.
$$

No claim that the different X_i commute with one another is needed.

## 3. Why negative modes disappear: signed Casimir identity

For a compact highest vector v of weight mu with full Casimir c, use each unordered pair once: orient compact pairs a<b and noncompact pairs a>b. For oriented (a,b), the sum of the two products is E_aa-E_bb+2 E_ba E_ab. Compact raising kills v, while the opposite-sign adjoint identity makes the noncompact quadratic term negative. Diagonal terms sum to ||mu||²||v||² and the signed linear contributions sum to 2<mu,rho_C-rho_N>||v||². Thus the source's signed identity is

$$
c\|v\|^2=(\|\mu+\rho_C-\rho_N\|^2-\|\rho_C-\rho_N\|^2)\|v\|^2
-2\sum_{a<b,\ \epsilon_a\ne\epsilon_b}\|E_{ba}v\|^2.
$$

If v is nonzero and mu=Lambda-root(a,b) for a<b of unequal signature, substitute c=||lambda||²-||rho_C+rho_N||² and mu+rho_C-rho_N=lambda-root(a,b). Dropping the nonnegative squared norms forces

$$
\lambda_a-\lambda_b\le1+2\langle\rho_C,\rho_N\rangle.
$$

This contradicts the hypothesis: |2rho_C(a)|<=n, |2rho_N(a)|<= number of opposite-sign indices; summing the bound for the product, the latter counts total 2pq, yields 2<rho_C,rho_N><=npq. Thus h>npq+1 excludes the lower-root highest vector. This is the actual KhwLowKSubRootEqZero calculation, not an assumption of multiplicity one.

The contraction Phi_1 kills all of W_minus. If the compact-invariant image were nonzero, it would contain a highest vector. Take its preimage in W_minus orthogonal to the kernel of Phi_1; that complement is compact stable because the compact adjoints preserve the kernel, so the preimage is highest of the same weight. It has negative cross-op type as above (or choose a highest vector in a nonzero negative eigenspace image directly). Centrality of the full Casimir propagates c from V to all derivative words, including that image. The preceding signed identity forces the image vector to vanish, a contradiction. This proves phi_one_Wm without using the later Bochner bound.

## 4. Pass from the one-slot bound to every new derivative layer

Let L_m be the span of all words of at most m noncompact derivatives applied to V. It is finite dimensional and compact stable: commute a compact generator through a word, using that its bracket with a noncompact generator is noncompact, and use compact stability of V. Every derivative of a vector in L_m is in L_(m+1); compact derivatives in fact remain in L_m. Its union is the derived module. The word contraction has image of degree m and L_m=L_(m-1)+im Phi_m.

If all slices in a fixed slot of F belong to W_minus, move that slot to the rightmost derivative position. Each slice then contracts to zero by Phi_1 W_minus=0, and hence the reordered contraction vanishes. Reordering words changes the contraction only by elements of L_(m-1): an adjacent swap replaces two factors by their commutator, a linear combination of single matrix-unit operators. Every such resulting term belongs to the lower layer. Therefore Phi_m F lies in L_(m-1). This is phi_Wm_position. It is a filtered argument, not commutativity of the noncompact derivatives.

Now let w be a nonzero compact highest vector in L_m perpendicular to L_(m-1), with m>=1. On H^{tensor m} tensor V define Q=(I-P_(m-1)) Phi_m, where P_(m-1) is the orthogonal projection onto the previous layer. This is compact-equivariant, because that layer and its orthogonal complement are preserved by the compact operators. Q is onto the new orthogonal layer. Choose the unique P in ker(Q)^perp with QP=w. Existence and uniqueness follow by orthogonal splitting in the finite-dimensional domain. The kernel and its complement are compact stable, so applying a raising operator, or a diagonal operator minus the weight, to P gives an element in the complement with Q-image zero. Hence P is a highest vector of the same weight mu, and P is nonzero.

For each slot i, fix all the other noncompact indices r. Decompose its slice into W_minus plus W_plus. Make F supported only on that fixed r, with the negative part of this slice in slot i. By the preceding filtered argument, F belongs to ker Q. The inner product <F,P> is exactly the squared norm of the negative part (orthogonality of the two spectral sectors). Since P is orthogonal to ker Q this norm vanishes. This argument works independently for each slot and each fixed r; it does not require simultaneous diagonalization of different cross operators. Thus every slice belongs to W_plus. Summation of its one-slot Rayleigh bound gives

$$
\langle X_i P,P\rangle\ge(h-n+1)\|P\|^2 .
$$

The full compact Casimir expands exactly as

$$
C_K(B)=C_K(\sum_i A^{(i)})+C_K(M)+2\sum_i X_i .
$$

The first term is nonnegative in quadratic form and the second is c_K(Lambda)I. Consequently the energy of P is at least (c_K(Lambda)+2m(h-n+1))||P||². Since P is a highest vector it is a compact Casimir eigenvector of eigenvalue c_K(mu). Division by its strictly positive squared norm yields

$$
c_K(\mu)-c_K(\Lambda)\ge 2m(h-n+1).
$$

This reconstructs LayerBound.khw_layer_succ_bound, including the essential lift, position and permutation arguments, under its stated full-Casimir premise. The weight is also Lambda plus a sum of m noncompact roots, by the maximum-coordinate argument in Section 2. If the signature is compact, all positive-degree orthogonal layers are zero and the positive-degree statement is vacuous.

## 5. Consequence for the analytic-vector estimate

For completeness, the upper bound on derivative growth can be obtained from the same filtration, independently of the lower bound. Each compact highest vector in L_k lies in an irreducible constituent of the sum of the word images of degrees 0 through k. Those images are compact quotients of the corresponding finite tensor spaces, and a highest vector lifts to the orthogonal complement of the kernel. By Section 2 its highest weight mu differs from Lambda by a sum of j<=k noncompact roots, each of Euclidean norm sqrt(2). Thus

$$
c_K(\mu)\le(\|\Lambda+\rho_C\|+\sqrt2 k)^2-\|\rho_C\|^2 .
$$

Orthogonal decomposition into compact irreducibles yields this as a quadratic-form upper bound for C_K on L_k. The signed adjoint formula gives the exact identity
sum_(a,b opposite) ||E_ab v||² = <v,(C_K-C)v>, with C the full Casimir. Since C=cI on the generated module, for v in L_k this sum is at most ((R+sqrt(2)k)^2-d)||v||² with R=||Lambda+rho_C||, d=||rho_C||²+c. This reconstructs the estimate used in Analytic.exists_orbit_bound; the scalar can safely be majorized by (A+sqrt(2)k)^2 with A=R+sqrt(max(0,-d)). For noncompact X, Cauchy-Schwarz gives ||d sigma(X)v|| <= ||X||_F(A+sqrt(2)k)||v||. Iterate using the fact each noncompact derivative increases degree by at most one. This proves the Taylor majorant retained as a premise in #665, under the same full Casimir and smooth-datum assumptions. The L² smooth-vector bridge (the pointwise Casimir eigenfunction derivative integrability) is a separate estimate and is not proved by this argument.

## 6. Disposition

Reconstructed from the defining matrix-unit identities and finite-dimensional compact representation theory: one-slot cross-op self-adjointness and compact equivariance, its strict positive/negative spectral gap, signed full-Casimir lower-root exclusion, elimination of negative modes modulo lower layers, orthogonal highest-weight lifting, positive slot energy and the complete Bochner layer estimate; also the derivative growth majorant. The standard compact highest-weight existence/uniqueness and complete reducibility are used, not independently formalized here. The source's full Casimir scalar on the actual discrete series is still a separate input; the Fock/Dirac proof in CFPrime, PsiM's smooth Casimir identity and the smooth L² bridge remain open in the independent reconstruction. No unconditional identification, weighted Bessel decay or RH/GRH certification is asserted. No new Lean replay.

Next target: actual CFPrime.casimir_eq_casVal_of_no, starting with lowFock_exists, tens_khw_vanish and two_D_sq; verify the Vogan-root exclusion and the exact Casimir scalar. Then the smooth L² bridge and PsiM Casimir input. Boundary RH_A26_ACTUAL_FOCK_DIRAC_CASIMIR_AND_SMOOTH_L2_INPUTS_OPEN.

Evidence captures: 25a39383767f4cf5b1349994a82acba6 (slot and Bochner); dec45511e7ee40da913f9b99c778f126 (one-slot decomposition, contraction); c04f063fdc81438a884d4957e7acea2d (eigenvalue gap, signed Casimir); 53ae88e52f1740018a0ddc1e55e8e5ed (lift, highest weight, numerical constants, factor Casimir); 5c0d0b14fa4f4a51b0fce49fda26bd0e (rho count, permutations); b599dad4791b41eb9f74c337a31f9325 (layer and commutation). Companion manifest records exact bytes for all 23 archive-matched files. Prior public #3930 merged 8baef9539701c64014c04bf5056f90135084e558, deployment 46884025065 success, browser readback c365eaba52354f7fb9ee4aca9a7eb00a, 184+652 math wrappers rendered at 1200 and 390 CSS px; no errors or overflow. Retained publication-paint-3930 manifest a00ae14eaded25549d0d1d7964b27a316a955dbf753b4d638214dfdaf2ee92e4.
