# RH-A26 D05: finite Levi fibres and the absolute-convergence mechanism

Controller [#577](https://github.com/grandchallenge/MATHFORGE/issues/577); continuation of [#660](https://github.com/grandchallenge/MATHFORGE/pull/660). The original archive SHA256 is 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc. Twenty-three relevant source files were matched byte-for-byte to that archive (capture 9954785f1f93406bb728d59f131347ec; accompanying source-identity manifest). This is a conventional reconstruction of the actual slab convergence implication, including finite Levi multiplicity, under the identified source hypotheses. No new original Lean compilation or certification is claimed.

## 1. Exact target and the two sorts of multiplicity

SlabClosed.ooLintSumC_outright invokes SlabFinal.ooLintSumC_holds_slab with SlabMajPt.pointwise_majorant_by_columns and SlabCount.countC_holds. The conclusion, OOLintSumC, is parametrized by D, X, Y, words u,u', and assumes FoldOK for both words and FundExists. For actual GTerm indices t, let J_t be the nonnegative integral of the product of vector norms over FundOf t. The claim is that their sum is finite. The source's OOLintSum is exactly this assertion, not just summability of already totalized integrals.

There are two different multiplicities: M, a finite uniform bound on fibres of an arithmetic orbit reindexing for fixed D,X,Y,u,u'; and m(x), the folding overlap function of the discrete rational group and a compact reproducing neighbourhood. The first is not a polynomial growth exponent, the second need not be bounded globally. Neither constant establishes the uniform asymptotic error needed for Theorem S.

## 2. Positive residual space and finite Levi image

Use the Hermitian form h on V, conjugate-linear in its first argument. Write L=span(e_a), U=span(e_a,f_a,z), W=U-perp. Here h(e_a,f_b)=delta_ab, both self-Grams vanish, z is perpendicular to all e,f, and h(z,z)=-T with T>0. At every real embedding of the totally real base field, the signature has exactly r_S+1 negative directions. The vectors e_a-f_a together with z span an orthogonal negative-definite subspace of that dimension (norm squares -2 and -T). A nonzero vector in W of nonpositive norm would enlarge this to a nonpositive subspace of dimension r_S+2, impossible: projection of a nonpositive subspace to the negative coordinates of a diagonal signature form is injective. Hence h(w,w) is totally positive for nonzero w in W. The rational trace on the CM field E is twice the sum of the positive real embedding values. In particular Q(w)=Tr_(E/Q) h(w,w) is a positive-definite rational quadratic form. This is the content of wu_pos and levi_totally_positive_definite, including the zero-norm case.

The source uses the explicit orthogonal projection p=piWL onto W:

$$
p(x)=x-\sum_a h(f_a,x)e_a-\sum_a h(e_a,x)f_a-\frac{h(z,x)}{h(z,z)}z.
$$

The displayed pairings show directly p(x) in W, p(w)=w and ker p=U. For x in L-perp, x-p(x) lies in L+Ez. Let Lambda be a full O_E-lattice; the actual lattice LW is p(Lambda intersect L-perp), regarded in W. It is finitely generated since O_E is Noetherian, and spans W over E because any w in W can be multiplied by a nonzero element of O_E to lie in Lambda, hence also L-perp. It is consequently a full rational Z-lattice in W: a finite O_E generating set gives a finite Z generating set, its rational span is the underlying Q-space, and after clearing denominators in a Q-basis it lies in a scaled standard lattice. The trace form extends to a positive-definite form on the corresponding real space, by the positive Hermitian forms at all archimedean places, not merely positivity on rational points.

If g preserves LW and h restricted to W, it preserves Q. Choose a Z-basis of LW; the image of each basis vector lies in the finite lattice intersection with a compact Q-ball of the original norm. The finite product of these possible images determines g. The zero-dimensional case has just the identity. This proves the finiteness used by SlabCount.leviWFinC_of (the source invokes autFinite).

Now take a rational isometry sigma in Srat for the second word, preserving Lambda. Its flag action preserves L and sigma z-z lies in L (rational_z_condition_holds descends the finite adelic flag condition through RatLink and the rational span). Both sigma and its inverse preserve L-perp. For w in W, h(sigma z,sigma w)=0 and sigma z-z in L imply h(z,sigma w)=0. Thus sigma w-p(sigma w) lies in L, and cross-pairings with W and within L vanish. Consequently p sigma restricted to W preserves h. Also p sigma x=p sigma p x for x in L-perp, since sigma preserves L+Ez. Applying this twice shows that p sigma^-1 on W is its inverse. The projected map preserves LW, by applying sigma to lattice preimages in Lambda intersect L-perp and then using the inverse. This is psiE_iso and psiE_lat.

If tau and sigma have equal projected maps on W, decompose any x in L-perp as p x + ell + a z with ell in L. Both maps induce identity on (L+Ez)/L, and their W components agree modulo L. Therefore sigma x-tau x lies in L, so (tau^-1 sigma)x-x lies in L. In the actual NLam definition, this residual property, the flag property and preservation of Lambda by isometries imply membership. Select one actual stabilizer lift per element of the finite projected image. All stabilizer elements are covered modulo NLam. For isometries taking Lambda_2 to Lambda_1, if nonempty choose one sigma_0 taking Lambda_2 to Lambda_1; reduce by sigma_0^-1 to the stabilizer of Lambda_2 and multiply its finite lifts by sigma_0. This constructs the finite sets F(Lambda_1,Lambda_2) of LeviFinC. No claim that the entire unipotent stabilizer is finite is needed.

## 3. Actual fibre injection

Fix first lattice Lambda. In CountC, the index set I consists of pairs i=(t_i,m_i), with t_i.lam=Lambda and m_i a representative in the right transversal E(t_i) of NOlam by the joint real stabilizer ROsub. The rational lift x_i of m_i has associated isometry n_i in NLam(Lambda). Put g_i=t_i.pt^-1 x_i and A_i=t_i.lin^-1 n_i, linked by RatLink. Choose the decomposition g_i=s_i delta_i with s_i in Srat(u') and delta_i in the right transversal Y.Dt(u'); define phi(i)=delta_i.

The finite part of x_i lies in the conjugate of K2 by aB(Y,u,Lambda). Left rational invariance of Ph and right K2 covariance with character of modulus one give exactly the two norm identities hA and hB in countC_of_leviFin: the first scalar norm becomes a fixed function f(x), and the second becomes G(phi(i),x), where G(delta,x) is the second scalar norm evaluated at delta times (x,aB). The character is used only in norms here, not in a complex-valued rearrangement.

Fix delta and a reference i0 in its fibre (empty fibres require no bound). Then g_i0 g_i^-1=s_i0 s_i^-1 belongs to Srat(u'). Its associated isometry sigma_i=A_i0 A_i^-1 takes t_i.lam' to t_i0.lam'. By LeviFinC choose f_i in F(t_i0.lam',t_i.lam') such that f_i^-1 sigma_i belongs to NLam(t_i.lam'). Write L_i=t_i.lin for the selected linear isometry. Assign the label (t_i.lam',f_i). If i,j have equal labels, their primed lattices coincide, and

$$
\nu=\sigma_i^{-1}\sigma_j
=L_i^{-1}n_i n_j^{-1}L_j
$$

belongs to the corresponding primed NLam. Multiplication gives

$$
L_j=n_j n_i^{-1}L_i\,\nu.
$$

The left factor lies in NLam(Lambda); hence gterm_eq_of identifies t_i=t_j as the same double-quotient class (and therefore the chosen representative is the same). Now n_i n_j^-1 belongs to the first NLam and its conjugate by t_i.lin belongs to the second. Thus x_i x_j^-1 has real part in ROsub(t_i). Both m_i,m_j are representatives in E(t_i), so uniqueness of the transversal gives m_i=m_j and i=j. The label is injective.

The fibre cardinal is bounded by the sum of the cardinalities of F(t_i0.lam',Lambda_2) over the finite set of primed row lattices. Uniformly in delta it is bounded by M, the sum of |F(Lambda_1,Lambda_2)| over all ordered pairs of primed row lattices. Therefore, for any nonnegative weight G,

$$
\sum_i G(\phi(i))\le M\sum_\delta G(\delta).
$$

This follows by partition into fibres (or finite partial sums); the zero-fibre and M=0 cases obey the nonnegative extended-real convention. No counting of all isometries in the indefinite ambient lattice is asserted. The exact M need not be an effective or family-uniform estimate.

## 4. Finite scalar majorant with coefficient one

SlabMajPt.col_lower uses the actual finite double cosets of Gam in Hfin modulo Ku; Y.colReps gives a surjection from a finite class set, and neatness gives trivial stabilizers. The column decomposition is the direct product of duals of the finite-dimensional Vpi over those double cosets. On each coset representative choose coordinate functionals of an orthonormal basis, zero at all other representatives. For arbitrary finite component h=iotaF(gamma)c kappa, evaluation of its selected coordinate is the corresponding coordinate of piRep(iotaI(gamma)^-1)xi, multiplied by psiK(kappa), of modulus one. Unitarity preserves the norm of xi. Its Euclidean norm is at most the sum of absolute coordinate values by the triangle inequality, including the zero-dimensional case. Taking the sum over all columns can only increase it. Thus col_lower gives a finite family of columns bounding ||xi|| with constant one. The family works for all h and xi, not only each individually.

Apply this to both words. SlabMajPt.term_supp supplies the second finite component decomposition: the actual TermK, AdmN and AdmPar conditions plus Levi onto reduction make the residual element belong to K2 (unitriangular level criterion). The Ph evaluation at the resulting decomposable finite component differs by a unit-modulus level character. Multiplying the two finite norm inequalities yields MajPtC with c=1.

## 5. Folding, disjoint slabs and absolute convergence

Here the analytic input is the actual FoldOK hypothesis. For either scalar column P, on a locally compact second-countable group G with discrete rational subgroup Gamma, subgroup S of Gamma and right representatives D of S\Gamma, it provides a compact set Omega containing identity, a finite a>=0 and

$$
|P(y)|\le a\int_\Omega |P(y\omega)|\,d\mu(\omega).
$$

P is measurable and left S-invariant; for a fundamental domain F of S, the multiplicity-weighted integral is finite. For fixed x define m(x) as the supremum over y of the number of gamma in Gamma with x^-1 gamma y in Omega (FoldBound.mult). For compact Omega it is finite at each x: if one such gamma exists, all others differ by a discrete element in the compact x Omega Omega^-1 x^-1. It is at least one and Gamma-left invariant. Measurability is supplied by overlapMultiplicityProperties.

Change variables in the reproducing bound for P(delta x), tile the group by S-translates of F, and sum over delta. Invariance removes s from the coefficient; (delta,s) maps bijectively to delta^-1 s in Gamma by uniqueness of the right transversal. Tonelli and the definition of m give

$$
\sum_{\delta\in D}|P(\delta x)|\le a\,m(x)\int_F |P(y)|\,d\mu(y).
$$

Since m>=1, unweighted integrability follows from the weighted one. For two columns P,P' on possibly distinct subgroups, use a common Omega (union of the two compact reproducing sets), and write L(P)=int_F |P| and I(P')=int_F' m|P'|. Multiply the preceding estimate by the absolute folded series of P' and integrate over F_Gamma. Because m is Gamma-invariant, unfolding the second series by its unique right transversal gives I(P'). Thus the integral of the product of the two absolute folded series is at most a L(P) I(P'), finite. Equivalently, by unfolding the first series one obtains int_F |P(x)| sum_delta' |P'(delta' x)|, with the same bound. This is the nonnegative part of fold_L2_complex_of and dcSingleE; countability, measurability and left Haar invariance permit the tiling and Tonelli before finiteness is known.

For fixed first row lattice Lambda, lift the individual orbital integration to the NOlam fundamental domain Omega_rho using the right transversal E(t). The pair of scalar norms is invariant under ROsub by the same rational lift and level-character argument as in section 3 (RInvC). The union of E(t)-translates of Omega_rho is a fundamental domain for ROsub up to null sets. Hence the individual integral equals the integral of the sum over m in E(t); nonnegative Tonelli allows the further sum over t. Apply the fibre bound pointwise. This gives TermsLE with coefficient M (since c=1), an integral on Omega_rho of |P(y,aB)| times the folded absolute second column.

SlabCoverC guarantees that the slabs Omega_rho x (h_rho xu K2) cover the support of the first scalar column modulo Srat, and meet each orbit there at most once. In SlabCoverPf.slabCoverC_of coverage first reduces the finite Levi component to a chosen column class, then uses nilradical strong approximation and the lifted real fundamental-domain representative. Uniqueness uses the level decomposition, uniqueness of the column class, neatness killing the residual rational Levi element, and the real nilradical transversal followed by finite-infinite injectivity. This reconstruction uses those source lemmas, not an assumption that all adelic points are decomposable. Ph vanishes off the decomposable locus. Each slab's integral of the nonnegative product equals the real slice integral multiplied by the finite positive Haar measure mu_f(K2), because both norms are right K2-invariant. Thus the sum of slice integrals is finite by the folded product bound above; no division by a zero Haar volume is allowed. The map Lambda to its base column is injective (lamOf is a left inverse on the row set). A finite sum over these base columns is bounded by the sum over all columns.

Combining the finite scalar families, finite M and the finite integrals proves sum_t J_t<infinity, with every J_t finite individually. The norm of a rank-one operator v tensor w* equals ||v|| ||w|| by Cauchy-Schwarz with equality on w/||w|| for w nonzero (zero factors trivial). Therefore the norm of the Bochner integral OOt is bounded by J_t and the series of these operator norms converges. The source's ooLint_of, norm_OOt_le, ooAbs_of and absConvC_holds_of implement this argument. The finiteness of the nonnegative majorant precedes the use of the totalized Bochner integral.

## 6. Exact remaining boundary

This is the actual absolute-convergence mechanism conditional on FoldOK, the named decomposability, rational/level invariance, fundamental-domain and approximation inputs; not an unconditional reconstruction of those inputs. InHHClosed.foldOKC_holds_of uses InHHAlg.foldOK_of_steps, which uses WuDecay, MultPoly, IUnfold and compact reproducing kernels. WuDecay.WuWeighted requires the quotient integral of ||Wu|| times nuInf^N1, where nuInf is the infimum over the left stabilizer of the product of place operator norms, and N1=4 n^2 sqrt(2 max_v qAt(v)). WuDecayAll.coefWeighted_of_gap compares N1 to 4(2r_S+k+1)^2 sqrt(2(r_S+1)), using qAt<=r_S+1 and n=2r_S+k+1. Its input is CoefWeightedLoc; this is distinct from the Capelli eigenrelation CoefCapAll. WuDecayClosed.wuDecayOfGap_of_jsz invokes BesselNVGap, CoefWeightedLoc, DecInf, BesselMapUniq and local scalar/uniqueness reductions. The actual independent reconstruction of weighted Bessel decay, the compact reproducing kernel and multiplicity polynomial must still be done, as must the orbit bounds/cutoffs and arithmetic uniform near-orthogonality.

Source captures: 1a20769022784cedb71224f3066170a0 (majorant and closure), 49c2b2cd2d2d4c0b81ed108995744507 (fibre and slab assembly), 2807178464ad46b09a962f100a9aaf2b (fold bound and signature), 75e620223e5c4b918205bad4c93433b2 (Levi projection and finite lattice), 798d2ab2513944ef863b14f965dd90df (fold definitions and algebra), 6ed1f5a1fc7c4a6f98d693d49b6b3116 (slab cover and integrability), 2c96fc83596946bc9ebdc4a98d7caab3 (folded product proof). No original source redistributed.

Boundary RH_A26_ACTUAL_WEIGHTED_BESSEL_DECAY_AND_FOLD_DATUM_OPEN.
