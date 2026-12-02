# RH-A26 D05: the actual Fock–Dirac Casimir scalar

Continuation of #577 and protected #667 (0c567e1072cdb44fc1b2c32f65de7574b1c1f3c4). Original archive SHA256 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc; 21 source files byte-matched in capture afb65cf3f57541b39cc00281eae337e2. Conventional reconstruction of CFPrime.casimir_eq_casVal_of_no, using standard finite-dimensional compact highest-weight theory and the smooth discrete-series datum. No original-source recompilation or certification.

## 1. Exclude the lower-root compact types without using the Casimir scalar

Retain the matrix-unit and adjoint conventions from #667. Write I and A for the plus and minus index sets of sizes p,q, n=p+q. The parameter lambda is strictly decreasing. Let rho_C and rho_N be the half sums of compact and noncompact roots in the increasing-index order, rho=rho_C+rho_N, and Lambda=lambda+rho_N-rho_C.

The Vogan norm squared of weight mu is ||mu+2rho_C||². For a<b of opposite sign and alpha=e_a-e_b, its change from Lambda to Lambda-alpha is

$$
\|\lambda+\rho-\alpha\|^2-\|\lambda+\rho\|^2
=2-2(\lambda_a-\lambda_b+b-a)<0.
$$

Indeed rho_a-rho_b=b-a in zero-based index coordinates. A nonzero compact highest vector of that weight in L_1 (the finite first derivative layer) generates a compact irreducible component of the same highest weight. The layer is stable under compact generators by the commutator rule. In the actual continuous unitary representation, a finite-dimensional smooth derived compact submodule is invariant under compact exponentials: the finite matrix differential equation has its solution in the submodule, and uniqueness identifies it with the original orbit. Products of exponentials cover the connected compact U(p)×U(q). Compact highest-weight uniqueness and the lowering-word description of its weights identify this with the source's IsKTypeOf. IsDS Vogan minimality forbids the smaller norm. This proves the hNo premise of CFPrime for the given smooth lowest-K datum, using the source's compact-type bridge. In particular this step does not assume the full Casimir eigenvalue; it is not the signed-Casimir exclusion from #667.

## 2. Exterior algebra and a nonzero tensor highest vector

The source's Fock n is the exterior algebra on all n² matrix-index modes, with physical subspace spanned by wedge monomials in modes (i,a) with i in I and a in A. Let c_ia create (wedge on the left) and b_ia contract the coordinate. On an ordered wedge basis contraction removes an occupied mode with its alternating sign, or gives zero. The wedge and contraction rules give

$$
\{c_u,c_v\}=\{b_u,b_v\}=0,\qquad \{b_u,c_v\}=\delta_{uv}I.
$$

They act on the Fock factor and commute with every material E_ab on the first factor. With the wedge basis orthonormal, c_u*=b_u. Define the compact spin action S_ij=sum_a c_ia b_ja on the plus block and S_ab=-sum_i c_ib b_ia on the minus block; off-block entries are zero. The relation [c_u b_v,c_w b_z]=delta_vw c_u b_z-delta_zu c_w b_v follows by cancellation of quartic terms via CAR, giving the compact matrix-unit commutators and S_ab*=S_ba. Let B_ab=E_ab+S_ab on the tensor. These are exactly sgE and diagE (unshifted spin action, not half-shifted Clifford generators).

Every Fock wedge basis vector is a diagonal weight vector with weight nu(S)=sum_(i,a occupied physical) (e_i-e_a); all nonphysical modes have zero weight. Let rho_H be q/2 on plus indices and -p/2 on minus indices. Occupy precisely the physical modes (i,a) with a<i. The resulting nonzero wedge f0 has weight nu0=rho_H-rho_N by counting occupied modes at each index. It is killed by compact lowering S_ab with b<a and equal signs: on plus indices it attempts to replace an occupied mode (b,x) by (a,x), already occupied; on minus indices it attempts to replace (i,a) by (i,b), already occupied. If the removed mode is absent, the term is zero. Furthermore every wedge weight satisfies

$$
\langle\nu(S),\lambda\rangle\ge\langle\nu_0,\lambda\rangle.
$$

Each physical mode contributes lambda_i-lambda_a, strictly negative exactly for a<i. The minimum subset sum includes all negative terms and no positive ones; nonphysical modes do not change it. This is fockWt_dot_ge, including the full exterior algebra.

The target tensor weight is mu=Lambda+nu0=lambda-rho_C+rho_H. It is compact dominant: for consecutive equal-sign indices a<b in their sign block, rho_C(a)-rho_C(b)=1 and rho_N(a)-rho_N(b) is the integer count k of opposite-sign indices strictly between them. Compact integrality gives Lambda_a-Lambda_b=m in the nonnegative integers. Hence lambda_a-lambda_b=m+1-k is a strictly positive integer, at least one, giving mu_a-mu_b=lambda_a-lambda_b-1>=0. Chain consecutive pairs to cover the block. Differences of mu within each block are integral.

For clarity the actual PRV construction can be reconstructed without assuming that V tensor Fock contains the desired highest component. By standard compact highest-weight existence, construct an irreducible finite-dimensional module T of weight mu (for fractional weights, take the integral floors and shift the central diagonal in each block by the common fractional part, exactly as ParthasarathyTensorMatrix). Let t be its nonzero highest vector. In T tensor F_phys^*, the dual vector f0^* (the Riesz functional of f0) is highest of weight -nu0 by the compact adjoint and lowering annihilation. Thus t tensor f0^* is highest of weight Lambda. The compact submodule it generates is irreducible of that weight: in a finite orthogonal irreducible decomposition its nonzero projections are highest vectors of weight Lambda, and the diagonal cyclic span is one copy by highest-weight uniqueness. Equivalently use the source's graph of paired highest vectors and lowering words. There is an intertwiner Q:T tensor F_phys^* -> V sending t tensor f0^* to a chosen nonzero highest vector w of V, extended by zero on the invariant orthogonal complement. Currying Q gives an intertwiner T -> V tensor F_phys. Its value x at t is nonzero because contracting with f0^* gives w, and it is highest of weight mu. This proves lowFock_exists using precisely the source's dominance, compact duality, and graph mechanism. The compact highest-weight existence/uniqueness and integrality theorem are standard finite-dimensional inputs, not independently formalized here.

## 3. Dirac annihilation via an extremal Fock coefficient

On the full tensor define d=sum_(i in I,a in A) E_ai c_ia and d'=-sum_(i,a) E_ia b_ia. The E_ai commute with one another, as do E_ia, so antisymmetry of the creation or annihilation factors proves d²=(d')²=0. Each commutes with the diagonal compact action B: on the plus block, [E_jk,E_ai]=-delta_ij E_ak while [S_jk,c_ia]=delta_ki c_ja, giving cancelling sums. On the minus block [E_ab,E_ci]=delta_bc E_ai while [S_ab,c_ic]=-delta_ac c_ib, again cancelling. The annihilation factors transform dually and give the same cancellation for d'. This establishes the exact compact intertwining used in CFPrime.

Let Z=sum_(i in I) E_ii on the material factor, and z0=sum_(i in I) Lambda_i. Z commutes with every compact generator; irreducibility gives Z=z0 on V. Its commutator with E_ai is -E_ai and with E_ia is +E_ia. Thus y=d x or d' x is a diagonal compact highest vector of weight mu, with all its material coefficients in L_1 and Z-eigenvalue z0-1 or z0+1, respectively. Suppose y is nonzero. Expand y in the full wedge basis and select a nonzero material coefficient v_s with minimal <nu(s),lambda>. The diagonal equation shows v_s has material weight eta=mu-nu(s). The compact raising equations imply it is highest: the spin raising term contributing to this coefficient could only originate from a coefficient v_t of spin weight nu(t)=nu(s)-root(a,b), a<b of equal signs. Its pairing with lambda would be strictly smaller, so that coefficient vanishes. This is the actual khw_extract argument and does not require the spin weights to be distinct.

By the finite tensor layer weight argument of #667 (no full Casimir premise needed for that argument), a nonzero highest vector in L_1 has weight Lambda or Lambda+root(r,s) for opposite signs. The first case contradicts the shifted Z eigenvalue. In the second case, if r<s then the selected spin weight would be nu0-root(r,s), with pairing with lambda strictly below the minimum in Section 2, impossible. If s<r then the material weight is Lambda-root(s,r), excluded by the Vogan minimality of Section 1. Hence y=0 in both cases. Therefore d x=d' x=0 for the actual nonzero highest tensor x. This proof has not used any Casimir eigenvalue assumption.

## 4. Exact squared-Dirac identity

Write C(E)=sum_ab E_ab E_ba (all pairs), C_K(E) the same sum restricted to equal signs, and T=sum_(a,b same sign) E_ab S_ba. The matrix-unit commutator and CAR give termwise

$$
\{E_{ai}c_{ia},E_{jb}b_{jb}\}
=[E_{ai},E_{jb}]c_{ia}b_{jb}+\delta_{ij}\delta_{ab}E_{jb}E_{ai}.
$$

The bracket is delta_ij E_ab-delta_ba E_ji. Summing with the minus sign in d' yields dd'+d'd=-sum_(i,a) E_ia E_ai+T. The compact expansion is C_K(B)=C_K(E)+2T+C_K(S), since the two factors commute.

For the spin Casimir put N=sum_(i,a)c_ia b_ia. The plus-block sum, after moving annihilators past creators, is pN minus the quartic sum Q=sum_(i,j,a,b)c_ia c_jb b_ja b_ib. The minus-block sum is qN minus the corresponding quartic sum sum_(i,j,a,b)c_ib c_ja b_ia b_jb. Interchanging the dummy a,b in the second sum and swapping the annihilators gives -Q, including coincident indices by CAR. Consequently C_K(S)=nN. This equals 2sum_a rho_H(a) S_aa, because the plus diagonal trace is N and the minus diagonal trace is -N. The material commutator E_ai E_ia=E_ia E_ai+E_aa-E_ii gives

$$
C(E)=C_K(E)+2\sum_{i,a}E_{ia}E_{ai}-2\sum_a(\rho_H)_aE_{aa}.
$$

Combining these exact identities with d²=(d')²=0 gives the source's two_D_sq:

$$
2(d+d')^2=-C(E)+C_K(B)-2\sum_a(\rho_H)_a B_{aa}.
$$

There is no positivity assumption on the material Casimir, no guessed sign of the Dirac square, and no implicit Casimir shift. All calculations are algebraic on the common smooth module tensored with a finite exterior algebra; no assertion of a self-adjoint extension of unbounded Dirac operators is required.

## 5. Evaluate on the nonzero tensor

By Section 3 the left side annihilates x. By compact highest-weight evaluation, C_K(B)x=(||mu+rho_C||²-||rho_C||²)x and B_aa x=mu_a x. Therefore the material Casimir on the tensor satisfies

$$
(C\otimes I)x=
(\|\mu+\rho_C\|^2-\|\rho_C\|^2-2\langle\rho_H,\mu\rangle)x .
$$

The compact rho sums to zero in each sign block, so <rho_C,rho_H>=0. Substituting mu=lambda-rho_C+rho_H reduces this scalar to ||lambda||²-||rho_C||²-||rho_H||². The squared norm of the ordinary A_(n-1) rho is n(n²-1)/12 by summing ((n-1)/2-j)², j=0,...,n-1. Similarly ||rho_C||²=[p(p²-1)+q(q²-1)]/12 and ||rho_H||²=pq(p+q)/4. Their sum is exactly ||rho||² by n=p+q, including compact cases p=0 or q=0. Thus

$$
(C\otimes I)x=(\|\lambda\|^2-\|\rho\|^2)x .
$$

Expansion in the wedge basis yields at least one nonzero coefficient v in V satisfying C v=c v. Centrality follows directly from the matrix-unit commutator: in [E_cd,sum_ab E_ab E_ba], the four resulting sums cancel pairwise after reindexing. Therefore the intersection of V with ker(C-c) is compact invariant and nonzero, so equals V by irreducibility. This establishes the actual CFPrime.casimir_eq_casVal_of_no for the smooth lowest-K datum. Section 1 supplies hNo from the IsDS Vogan minimality, independently of c.

Centrality extends this scalar to every word in the generated algebraic module. The derivative growth and analytic closure reconstructed in #667 give the full closed orbit span, equal to H for an irreducible representation. To extend the identity to any smooth vector z, use the signed adjoint relation to see C is symmetric on the smooth domain (each paired product has real sign twice when interchanged). Then (C-c)z is orthogonal to the dense generated algebraic module, and is zero. This recovers the conventional CasOnSmooth implication of CompactIsDSUniqueOfCas. It does not establish smoothness of an L² class merely from pointwise smoothness.

## 6. Disposition and next objective

The full Casimir eigenvalue for the actual smooth IsDS datum is now reconstructed from its lowest-type condition and standard finite compact highest-weight theory, via the source's Fock/Dirac argument. No dependence on the Bochner lower bound or assumed Casimir scalar enters the Dirac annihilation. In conjunction with #667 this removes the full-Casimir premise of the actual discrete-series side of #665. The constructed PsiM still needs its own smooth Casimir identity (LholClmEventually.psiM_casimir) and the pointwise-to-smooth L² derivative bridge (ClassTwoEntries.r0bG, IsSmoothL2OfCasimirEigen). These remain substantive premises for the exact coefficient identification; Bessel nonvanishing, uniqueness, ABound, arithmetic sections and uniform row estimates remain separate. Standard compact highest-weight theory and the smooth datum/derived compact bridge are used; no new formal proof or certification.

Next boundary RH_A26_PSIM_CASIMIR_AND_SMOOTH_L2_DERIVATIVE_BRIDGE_OPEN. Next reconstruct the actual ClassTwoEntries.r0bG cutoff/derivative integrability argument, then the PsiM differential Casimir identity. Do not reopen completed Fock/Dirac algebra unless contrary evidence appears.

Source captures: 4a86b6856781492bb3255adc89d2c3eb (CFPrime); af71c174f9b74661b6143d422fcb2b85 (lowFock and coefficient extraction); 21cac1b5c1b84ace8687e34fa03a74ae (CAR, Dirac square, Vogan); da190a1aec374af6a20256bb799efa60 (wedge, dominance, spin Casimir); 97d6bdb1416b4adead3165655d8a28be (minimum Fock weight and actual IsDS bridge); 4244bf010ca84698ae5cc4e8a85d8ef0 and f423774775854af5b1945ea252a31e85 (PRV and graph); 0c10b964019a4117b77d0c194efe26ff (graph, CAR and rho). Broad search timed out f0b23ebf8a864eca947a834fbc927ca1; recovered via targeted imports. Prior publication #3931 merged bd6fab9ccbe0dd1ad0e41138bb925135ccf61f5b, deploy 46886779377 successful; capture 4244bf010ca84698ae5cc4e8a85d8ef0 verified 191+659 math wrappers at 1200 and 390 CSS px with no errors or overflow; retained manifest b84b110fc2791a09f4bb77a3ce5e926812039d05c1c0293e4a1e6e6330bf5661.

Supplementary exact-integer diagnostic (capture fb6cd030036b41558bf2474c69b86a9c): standard matrix-unit representation tensored with the physical wedge basis, signatures (0,2), (1,1), (1,2), (2,2), (3,2), Fock dimensions 1,2,4,16,64. All five verified the spin Casimir nN, separate nilpotence, both compact commutations and the squared-Dirac identity by exact integer matrix arithmetic. These are finite algebra checks, not discrete-series tests or a replacement for the general proof. The initial oversized command was rejected without execution and split into bounded writes (b70014d6881e4aafb7b784f7d8ce61f2).
