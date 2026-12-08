# RH-A26 D05: exact orbital expansion and absolute convergence

Conventional reconstruction in the supplied Full / TypedRed / FoldOK / InHH setting. Not a fresh Lean replay, Full existence proof, or independent certification. Predecessors: MATHFORGE #704, #706, #708, #709, #716. Locked archive SHA256 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc; accompanying manifest records 49 exact member comparisons (capture 483eb0f4ea404f83979eed08be12de09).

## 1. Slabs and integrability

Write Gamma=G(F), S=N H for the rational stabilizer of one word, primes for the second word, and a_rho=h_rho x_u for a finite column representative. The seed Phi_T is supported on N_f H_f x_u K2, left S-invariant and right K2-equivariant with character chi2 (#708). The lattice group N_Lambda is exactly the rational unipotent group preserving Lambda; equivalently a_rho^-1 n_f a_rho belongs to K2 (#716). Its real projection is faithful and discrete by bounded denominators of lattice automorphisms and Minkowski discreteness. The same holds for subgroups. Exact Borel left fundamental domains exist by the countable local injective quotient neighborhoods and first-neighborhood partition of #706. Choose Omega_rho for N_Lambda in G_infty.

The slabs Omega_rho times a_rho K2 give exact representatives of S-orbits on the support. Decompose a supported finite point as n h x_u k and h=eta_f h_rho kappa by the column system. Left multiplication by eta^-1 leaves a unipotent factor before a_rho and a K2 factor after it. Rational unipotent density supplies a left rational correction putting the finite point in a_rho K2. A further left N_Lambda correction puts the real point in Omega_rho. Conversely, if s=n eta takes one slab into another then a_rho'^{-1} s_f a_rho belongs to K2. LevelDec forces h_rho'^{-1} eta_f h_rho into Ku, giving the same column. NeatKu forces eta=1. Now n belongs to N_Lambda, and exactness of Omega_rho forces n=1. This proves SlabCover on the support, not a cover of the entire quotient.

Compare any exact S-domain with the slab union by countably many intersections of translates and left Haar invariance, restricting to supported orbits. This gives equality of integrals for invariant supported nonnegative functions and absolutely integrable complex functions. Right K2-invariance and product Haar give the finite factor vol(K2). With A_T the absolute Poincare series, #709 gives

$$
\int_{S\backslash G(\mathbb A)}|\Phi_T| A_{T'}
=\int_{\Gamma\backslash G(\mathbb A)} A_T A_{T'}<\infty .
$$

The equality is nonnegative unfolding; finiteness follows from the two L2 bounds. Thus each column satisfies

$$
\int_{\Omega_\rho}|\Phi_T(y,a_\rho)| A_{T'}(y,a_\rho)\,dy<\infty .
$$

The absolute product and the complex product conjugate(Phi_T) P_T' are right K2-invariant, since the characters have modulus one and agree. This proves SlabFD and SlabAbs.

## 2. Arithmetic carriers and finite support

A carrier is GCar: a rational isometry gamma taking Lambda' onto Lambda, with IsLift, IsAdmissible and FrameOK for the transported flag (PD). Its equivalence is left and right multiplication by the respective rational lattice unipotent groups. Use base columns a,a' of the two rows. Exact local completion (#704) identifies lattice transport with membership of k=a^-1 gamma_f a' in K.

At level primes the exact transported e,f,z frames, conjugated by the column representatives, agree modulo g with e0,f0,z0 by basisApprox and xu_z; h fixes the distinguished frame. Admissibility says the transported e,z flag is related by an upper unitriangular coefficient matrix modulo g. Thus k is in NCong: each e0_a changes by preceding e0's modulo gL, and z0 changes by all e0's. Conversely if a rational gamma has a_rho^-1 gamma_f a'_rho' in K2, exact completion gives lattice transport. Isometry transports IsLift and FrameOK from the target row. The K2 congruence supplies the triangular coefficient matrix; lift its strict upper entries by the integral adelic residue map / CRT to O_E, keeping the diagonal 1 and lower entries 0. The congruence descends via exact completion. This gives IsAdmissible and TermCar with the actual row labels.

All carriers, not just meetings, have the following finite support property. Work in L_f/gL_f with its perfect Hermitian pairing, locally over g. The e,f,z Gram block is invertible, by the hyperbolic pairs and unit z norm. The split weight component bw and its paired dual bwd generate the orthogonal complement and pair perfectly by the frame and latticeSpan conditions. NCong and isometry preserve the isotropic flag and z line modulo that flag. They preserve the induced weight complement on the orthogonal quotient. The split weight block is the matrix of bwd,bw pairings, invertible and multiplicative on these flag stabilizers, with inverse adjoint on the paired component. This is Good/NCong reduction. TypedRed res_joint and res_ker identify the ew residue ring with the given product of finite fields. Upper unitriangular typed Levi is therefore equivalent to the remaining K2 weight congruences.

Onto reduction follows integrally: at each level factor the exact transported e,f,z frame spans a nondegenerate integral direct summand by its unit Gram determinant. Orthogonal projection commutes with reduction. Projected bw,bwd are residue bases of the respective split components by generation and perfect pairing. Lift a basis in the first and its paired dual in the self-dual free complement over the local DVRs; Nakayama gives actual bases. Lift any prescribed typed invertible matrix entrywise on the ew factors (determinant is a unit), and take inverse adjoint on the conjugate factors. Act by these on the complement and by identity on the exact transported frame; elsewhere use identity. This gives k0 in K fixing x_u'^{-1} times the distinguished frame and with prescribed typed Levi. In particular x_u' k0 x_u'^{-1} belongs to H_f'. Choose its Levi inverse to that of k. Then kk0 retains NCong and has Levi identity, so belongs to K2. Therefore

$$
\gamma_f^{-1}a=a'k_0(kk_0)^{-1}\in H_f' x_{u'} K2.
$$

This is term_supp for every carrier at its base source column. It does not presume that its representative meets a chosen pair of columns.

## 3. Independence of domains and representatives

The normal character chiN is multiplicative on integral NCong, not merely K2. In its simple flag pairing sum the cross term (k-1)(l-1) sends each next flag vector into the earlier flag submodule; pairing with the corresponding f0 kills this modulo g. The identity term also pairs to zero. The additive character is trivial on integral scalars and unitary by clearing denominators. Thus chiN is a unit scalar also for general carriers. For lattice unipotents chiN agrees with chi2 and with the finite unipotent character: their weight action on the quotient is identity and the normal pairings give the finite character (#708).

Put R_gamma=N_Lambda intersect gamma N'_Lambda' gamma^-1. It is discrete in its faithful real projection, so exact Borel domains exist (FundExists); cocompactness is not needed. For s in R_gamma its two conjugated finite level elements l=a^-1 s_f a and r=a'^{-1} gamma_f^-1 s_f gamma_f a' belong to K2 and satisfy lk=kr, with k the base carrier in NCong. Multiplicativity and cancellation of the nonzero chiN(k) give chiN(l)=chiN(r). The rational product identities (#708) give equality of the two real unipotent characters (ChiTrivialC). Thus both the rank-one integrand and its norm are R_gamma-invariant. Countable translate intersection partitions give independence of domain for nonnegative norm integrals, and, when finite, for the operator integral OO.

If q=n gamma n' for the respective lattice unipotents, R_q=n R_gamma n^-1. Substitute y=n_infty z in its integral, using n_infty Omega as domain. Then q_infty^-1 y=n'_infty^-1 gamma_infty^-1 z. The rank-one convention is R(v,w)xi=v inner(w,xi), with inner conjugate-linear in the first variable. Consequently OO(q) equals OO(gamma) multiplied by psi_u(n_infty) psi_u'(n'_infty), since the inverse character in the second vector is conjugated. Norm integrals are unchanged. The finite level element changes from k to lkr with l,r in K2. Meeting is preserved in both directions. Both the normal character and, for meetings, chi2 acquire exactly the inverse real phases, by rational product identities. Hence the phase-adjusted amplitudes are independent of representatives (AmpWellDef, including chiN). These arguments apply to all norm integrals before integrability is proved, and to the operator integrals after section 4; no integrability is inferred from representative independence.

## 4. Absolute convergence over all terms

Construct a finite family of column vectors T_{rho,i} using orthonormal coordinate functionals at each column. On h=eta_f h_rho kappa extend the functional by the prescribed compact character and the unitary action of eta_infty^-1. This is well defined by NeatKu; the infinite coordinate is extended by the defining equivariance. These are the source Cu vectors. Unitarity and the coordinate norm inequality give, for any h and v,

$$
\|v\|\leq\sum_i |T_i(v)(1,h)|.
$$

Here i ranges over the entire finite family, including column labels. Applying the definition of Phi and using term_supp at a base column a for Lambda, we get

$$
\|W(y)\|\|W'(\gamma_\infty^{-1}y)\|
\leq \sum_{i,j} |\Phi_i(y,a)\Phi'_j(\gamma^{-1}(y,a))|.
$$

Fix Lambda and let Omega be the domain of N_Lambda for its base column. For each term t choose representatives m of the left cosets R_t\N_Lambda. The disjoint union of m_infty Omega is an exact R_t-domain. By section 3 the norm integral equals its integral on that union. For m lifted rationally, put k_m=a^-1 m_f a in K2. Then (m_infty y,a)=m(y,a)(1,k_m^-1). Rational left invariance and the absolute values of the right level characters show that the two seed absolute values at these shifted points equal those of Phi_i(y,a) and Phi'_j(g_{t,m}(y,a)), where g_{t,m}=gamma_t^-1 m.

The map (t,m) to the left S'-coset of g_{t,m} has uniformly finite fibres for the *fixed* supplied row system. To see this, for each pair Lambda_1',Lambda_2' consider rational S'-transporters carrying Lambda_2' onto Lambda_1'. If nonempty, choose one transporter sigma0. All others are sigma0 times an S'-automorphism of Lambda_2'. That automorphism acts on the positive complement of z in U-perp/U and preserves the projected full lattice from Lambda_2' intersect U-perp. The projected lattice is finitely generated by Noetherianity and spans by denominator clearance; its positive definite archimedean norm is definite at all places. Its isometry group is finite, since images of a fixed set of lattice generators lie in bounded discrete sets. The kernel of the action is precisely N'_Lambda_2': S' already acts strictly triangularly on the isotropic flag and fixes z modulo it, and identity on its positive complement is identity on the orthogonal quotient. Hence the transporters have a finite set of representatives F(Lambda_1',Lambda_2') for right cosets modulo N'_Lambda_2'.

In any nonempty fibre fix (t0,m0). Then sigma_i=g_0 g_i^-1 is in S' and carries Lambda_i' to Lambda_0'. Assign its right-coset key (Lambda_i', f_i) with f_i in F(Lambda_0',Lambda_i'). Equal keys imply g_i g_j^-1 belongs to N'_Lambda_i' by cancelling the representative. Rearranging gives gamma_j=m_j m_i^-1 gamma_i (g_i g_j^-1); thus the source term classes coincide. Using the single chosen representative gamma_t for that class, m_i m_j^-1 lies in R_t, so the left coset representatives coincide. The key is injective. The fibre bound is therefore the finite sum M of the cardinalities of F over all target row pairs. It is not asserted uniform as the source data vary.

By Tonelli the preceding norm integrals, summed over all t with source row Lambda, are bounded by

$$
M\sum_{i,j}\int_\Omega |\Phi_i(y,a)| A'_j(y,a)\,dy<\infty.
$$

The right side is SlabAbs, already proved. Summing over the finitely many source rows gives OOLintSum, including terms not meeting the selected pair of columns. Rank-one operator norm is exactly the product of the vector norms. Thus the integrands are Bochner integrable for each term (OOIntAllC) and the OO operators are absolutely summable. Phase factors have modulus one; the row and column spaces are finite-dimensional. The finite block map has operator norm bounded by a fixed multiple of the maximum entry norm, and Hilbert-Schmidt norm by the square root of the source dimension times operator norm. The row-pair weights range over a finite set. Both op and vec in AbsConvT are consequently absolutely summable, using the fixed scale and vol(K2). The source identity finite-factor constant is positive (the product of the GL-to-unipotent cardinality ratios, as in #716). This is absolute convergence, not a uniform smallness estimate.

## 5. Support reindexing and exact orbit decomposition

Fix columns rho,rho' with finite representatives a,a'. Let B be the rational gamma with a^-1 gamma_f a' in K2. Identify two such gamma when gamma^-1 gamma' belongs to S'. Inversion identifies these classes with left S'-cosets in Gamma. The union over target columns rho' covers every coset contributing nonzero Phi'(delta(y,a)): the supported finite point delta_f a can be written nu_f eta_f a' k, by the same finite part of the slab covering argument. Then gamma=delta^-1 nu eta is in B and its inverse belongs to the given left coset. If two gamma from distinct target columns represent the same coset, LevelDec applied to gamma^-1 gamma' gives equality of the target column classes. Hence the reindexing is exact for the complex and absolute sums (cosets not covered contribute zero). Countable absolute convergence is already available.

N_Lambda acts on B modulo this equivalence by left multiplication. For each class of B its rational representative is a carrier by section 2. Replacing it by the chosen representative of its GRel class preserves meeting by section 3. Thus every orbit is represented by a meeting term t with the correct row labels. Conversely if gamma_t' = n gamma_t s' with s' in S', the two meeting conditions force a'^-1 s'_f a' in K2. LevelDec and NeatKu force s' to be in N'_Lambda' (the same stabilizer argument as for slabs). So the two terms are equivalent under GRel. The stabilizer of the orbit representative is exactly R_t, by the same reasoning applied to gamma_t^-1 n gamma_t. These are OrbitAlg and the meeting-term orbit bijection. No claim that nonmeeting terms parametrize these orbits is needed.

For a class c represented by gamma_c define

$$
F_c(y)=\overline{\Phi_T(y,a)}\Phi_{T'}(\gamma_c^{-1}(y,a)).
$$

It is independent of the right S'-coset representative by left S'-invariance. For n in N_Lambda, F_{nc}(y)=F_c(n_infty^-1 y): indeed (n_infty^-1 y,a)=n^-1(y,a)(1,k_n), and the right character factors of the two seeds cancel while the rational n on the first seed disappears. For each meeting t, take representatives m of R_t\N_Lambda. The orbit consists of the distinct classes m^-1 c_t. Hence integration over Omega converts their sum to integration of F_ct over the disjoint union of m_infty Omega, an R_t-domain. Independence of domain follows from R_t-invariance and absolute integrability. Tonelli on absolute values, with SlabAbs, justifies each regrouping. Therefore

$$
\int_\Omega \overline{\Phi_T(y,a)}
\sum_{c\in B/S'}\Phi_{T'}(\gamma_c^{-1}(y,a))\,dy
=\sum_{t\ {\rm meeting}}\int_{\Omega_t} F_{c_t}(y)\,dy.
$$

Here B/S' denotes the equivalence just defined, not an assertion that B is invariant under every right multiplication by S'. Empty sums contribute zero. This establishes OrbitUnfold and RegroupC without exchanging a conditionally convergent series.

## 6. The actual normalized Gram operator

Let v_rho=sharp(T)_rho and v'_rho'=sharp(T')_rho', the Riesz vectors of the column functionals; the inner product is conjugate-linear in its first variable. For a meeting k=a^-1 gamma_f a' in K2, the two seeds are inner(v_rho,W(y)) and conjugate(chi2(k)) inner(v'_rho',W'(gamma_infty^-1 y)). Thus the orbit integral, multiplied by the real scale scl and vol(K2), is exactly inner(blk_t v'_rho',v_rho), since blk_t uses chi2(k) OO(t) and the first slot of the inner product is conjugate-linear. Nonmeeting blocks are zero, as in the source definition. This is TermVal.

The single unfolded mixed Gram formula of #709, slab disintegration, support reindexing and the orbit identity now give, after summing the finite columns and using the absolute operator summability proved in section 4,

$$
K_{\rm form}(T,T')=\langle K\,{\rm sharp}(T'),{\rm sharp}(T)\rangle,
\qquad K=\sum_t {\rm aTerm}(t).
$$

This establishes KExpansionC in the supplied Full setting, with the actual normalizing factors (scl=(sqrt(c0 c0'))^-1). It does not use the desired lower Gram bound. Together with #716, it identifies the assembled normalized Gram operator with identity plus the nonidentity remainder; the cross-word identity contributions vanish. Absolute convergence alone is insufficient to bound that remainder by a constant less than one. The next obligation is the nonrelevant vanishing mechanism (Vanish, AvgCore, RCocompactC, NonRelCharC, LemmaVC), followed by the norm and arithmetic moment estimates. The Full existence problem and independent certification remain separate.

**Present mathematical boundary:** RH_A26_NONRELEVANT_VANISHING_AND_UNIFORM_REMAINDER_OPEN.
