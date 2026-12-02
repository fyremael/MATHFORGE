# RH-A26 D05: weighted Bessel decay and the folding datum

Successor to MATHFORGE #662, controller #577. This is a conventional reconstruction of the actual selected source route, not a new Lean replay, full Theorem S proof, or certification. Source lock: RH-A26 original lean.tar.gz SHA256 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc. The companion source-identities JSON records 31 exact archive-matched files (capture f8d170b6cf084eb5a61f0dfa9aef8547). Source notation below is normalized; the original source is unchanged.

## 1. The determinant mechanism (PhiDecayCore, DecALogLower, DecMoments, DecSum, DecLog)

Let J be the diagonal signature involution on C^n, with positive and negative dimensions p,q and q0=min(p,q). For Y in the noncompact Lie algebra, Y*=Y and JY=-YJ. Thus Y has zero same-sign blocks, trace zero, rank at most 2q0, and squared Frobenius norm s²=hs(Y). Diagonalize Y=U diag(y_j) U*. For the first m coordinate vectors form the unit exterior vector e=e_1∧...∧e_m. In the induced unitary eigenbasis, the squared coordinates of e are p_I=|det U_[m],I|², |I|=m. They sum to one. For L_I=sum_{j in I} y_j, Cauchy–Binet gives

$$
D_m(t)=\det((e^{tY})_{[m]})=\mathbb E e^{tL}.
$$

The derived exterior action A_Y replaces each wedge slot by Y applied to that vector and sums the replacements. Its diagonal coefficient on e is the trace of the leading block, zero. The nonzero remaining terms are distinct orthogonal replacement wedges indexed by b≤m<a, with coefficient ±Y_ab. Since A_Y is self-adjoint with eigenvalues L_I,

$$
\mathbb E L=0,\qquad \mathbb E L^2=V_m=\sum_{b\le m<a}|Y_{ab}|^2.
$$

Also |L|≤sqrt(2q0)s by the rank bound and Cauchy–Schwarz on the nonzero eigenvalues. This includes the final cut, for which L=trace Y=0 and D_n=1. All determinants are positive.

For s>0 and q0>0 set R=sqrt(2q0)s and t=min(1,1/R). The elementary bound exp(x)≥1+x+x²/3 on |x|≤1 follows from the integral Taylor remainder: its quadratic coefficient is at least integral_0^1 (1-u)e^{-u}du=e^{-1}>1/3. Thus E exp(tL)≥1+t²V_m/3. Since t²V_m≤1 and log(1+x)≥x/(1+x)≥3x/4 for 0≤x≤1/3, log E exp(tL)≥t²V_m/4. Jensen for the convex power 1/t gives

$$
\log D_m(1)\ge t V_m/4.
$$

At Y=0 all determinants are one. The case q0=0 is compact, not a division by zero.

In the actual PhiM formula the corrected weights mu are antitone (the Harish–Chandra weight and its rho shift); across unequal signs their ordered difference is at least the stipulated gap h. The exponent attached to each non-final leading minor is the negative adjacent weight difference. Expand the cut sum and telescope:

$$
\sum_{m=1}^{n-1}(\mu_m-\mu_{m+1})V_m
=\sum_{b<a}(\mu_b-\mu_a)|Y_{ab}|^2
\ge h s^2/2.
$$

Only unequal-sign entries contribute; the factor 1/2 comes from self-adjointness. The last minor is one, so its exponent contributes nothing. Combining these inequalities proves the actual scalar decay bound

$$
0<\Phi_M(e^Y)\le
\exp[-(h/8)\min(s^2,s/\sqrt{2q_0})].
$$

For PsiM the normalized compact average of conjugated rank-one positive projections has average I at the identity by Schur normalization. Each scalar factor on the conjugates of e^Y lies between 0 and the same bound B (compact conjugation preserves s). Positivity therefore gives 0≤PsiM(e^Y)≤BI in operator order. This proves the operator norm bound B without a spurious K-type dimension loss. The unitary K action preserves that bound. These are the mechanisms of phiM_exp_le, psiM_dec and psM_norm_le.

The actual source then identifies the lowest-K-type matrix coefficient through CoefDec.coef_dec_of_isDS, anyF and the isometric embedding of the lowest K-type whose range is the relevant lowest subspace. In that identification, a unit w becomes a unit v and the coefficient becomes <v,PsiM(g)v>. Hence its absolute value is at most the operator norm just estimated. This last representation identification is an explicit premise of our reconstruction: proving the Gelfand/Casimir construction and embedding anyF independently remains open. The determinant inequality alone does not prove it.

## 2. Why the decay exceeds the volume growth (IntegrableOfDecayVG, SignedIdentityColumns, CoefIntVG, CoefLocGap)

Here is the source's volume-growth argument in ordinary matrix terms. Choose E to be the n by q0 coordinate frame of the smaller signature sign. For g in U(p,q), the identities g*Jg=J and gJg*=J show that the squared Frobenius masses of the off-diagonal blocks coincide. The squared norm of the smaller-sign columns equals q0 plus twice that common mass. In particular

$$
\|g\|_F^2\le n+2\|gE\|_F^2.
$$

Let O be the open Frobenius ball of radius 1/4 around E in the complex n by q0 matrix space. It has finite positive Lebesgue volume. If gu=v with u,v in O, writing A=||gE||_F gives A≤sqrt(n)+1/4+||g||_F/4. Using ||g||_F≤sqrt(n)+sqrt(2)A gives A≤(1.25sqrt(n)+0.25)/(1-sqrt(2)/4)≤2.5sqrt(n)+0.5. Hence g lies in a fixed Frobenius ball of squared radius n+2(2.5sqrt(n)+0.5)². Closed bounded balls in the matrix realization of U(p,q) are compact; the defining equation ensures invertibility. This is the smallRV bound.

For R≥1, consider pairs (g,x) with ||g||_F≤R and g^{-1}x in O. The real determinant of the linear action on x is |det_C g|^{2q0}=1. Integrating first over x gives Haar(B_R) times volume(O). For each x with a nonempty g-fibre, select h in that fibre. Then h^{-1}g maps one point of O to another, so the fibre lies in h times the fixed compact ball above. Its Haar measure is uniformly bounded. Also all such x lie within an entrywise bound R(sqrt(n)+1), with real dimension 2nq0. Tonelli gives

$$
\mu_G(B_R)\le C R^{2nq_0}.
$$

C is finite for the fixed group and Haar normalization. No uniformity in arithmetic data is inferred.

In the polar decomposition g=k exp(Y), ||g||op≤exp(s) and ||g||F≤sqrt(n)exp(s). On s>1 the decay bound is exp(-hs/(8sqrt(2q0))). After multiplication by ||g||op^N the tail is bounded by exp(-a s), where a=h/(8sqrt(2q0))-N. Dyadic shells 2^j≤||g||F<2^{j+1} give s≥log(2^j/sqrt(n)); their integrals are bounded by a constant times 2^{j(2nq0-a)}. The compact core is finite by continuity. Thus

$$
h>8\sqrt{2q_0}(N+2nq_0)
\quad\Longrightarrow\quad
\int_G |\langle w,\sigma(g)w\rangle|\|g\|_{\rm op}^N\,dg<\infty
$$

conditional on the coefficient identification above.

For the actual Cayley signature n=2r+k+1, put Q=r+1 so q0≤Q≤n. CoefLocGap obtains a gap h=2M³+t+3 with M=n+2Qt, t≥n+5, from GapBig: each successive b-coordinate increment exceeds h. The first k-1 weights have positive signature, the remaining ordered -b weights alternate signs. A cross-sign ordered pair either crosses a b increment directly, or starts in the first block above -b_0 and ends at a negative-sign b index. Thus each cross-sign difference is at least h. For N=4n²sqrt(2Q),

$$
8\sqrt{2q_0}(N+2nq_0)
\le64n^2Q+32nQ^2\le96n^2Q< h.
$$

Indeed M≥3n and M≥10Q give 2M³≥180n²Q; also npq+1≤M³+1<h. This checks the threshold with slack, rather than assuming that a large gap is sufficient. The actual GapBig production from D7 remains a named source input. The CoefWeightedLoc route is CoefLoc.coefWeightedLoc → CoefWeightedG.coefWeightedN → CoefDec.coef_dec_of_isDS and CoefIntVG.integrable_opPow_of_dec. This is not the Capelli relation CoefCapAll.

## 3. From coefficient integrability to a weighted packet

The actual route through DecayR and WavePacketL1L2OfHypotheses uses a unitary Cayley conjugation, with positive finite Haar normalization factors. The operator norm is unchanged by that conjugation. Let N_H=4n²sqrt(2(r+1)), and let c(g)=<sigma(x0)w,sigma(g)w>. Left invariance and submultiplicativity give

$$
\int_G |c(g)|\|g\|^N\,dg
\le \|x_0\|^N\int_G |\langle w,\sigma(g)w\rangle|\|g\|^N\,dg .
$$

This is G_int, not an estimate for all smooth vectors without additional work.

The source packet Af averages c(sx) over the compact Levi group and unipotent group, with the conjugate character and inverse compact representation acting on a fixed vector xi. Their norms are one. Write S for the product subgroup, dmu_S for its Haar measure and dnu for the quotient measure, retaining the positive finite normalization C_S in unfold_of. Put nu_H(x)=inf_{s in S}||sx||. The norm integral inequality and nu_H(x)^N≤||sx||^N imply

$$
\int_{S\backslash G}\|Af(x)\|\nu_H(x)^N\,d\nu(x)
\le C_S\|\xi\|\int_G|c(y)|\|y\|^N\,d\mu_G(y)<\infty .
$$

The infimum is measurable (a countable dense set suffices by continuity). This is wave_packet_weighted_integrable. The unweighted assertion follows too: the indefinite-unitary inverse relation and submultiplicativity give a fixed positive lower bound for the matrix norm in the Cayley realization. One must not assume an arbitrary indefinite form has Euclidean operator norm one.

The squared norm requires another step. Set aF(x)=integral_S |c(sx)| dmu_S(s), invariant under left S by the product-subgroup Haar identity. Then ||Af||≤||xi||aF. The actual ABound input controls ||xi||aF(y)≤C||y||^{N_H}. In the squared bound, retain one aF as an integral, unfold it using the invariance of the other factor, and apply ABound at y. The resulting group integral is at most C_S C ||xi|| times the weighted coefficient integral. Thus the L² norm is finite. This is a reconstruction of the implication in wave_packet_l2_finite, conditional on the actual ABound chart and its derivative estimates.

Nonvanishing is distinct from finiteness. The actual BesselNVGap input produces a nonzero operator-valued integral. Selecting a vector xi on which it is nonzero gives a nonzero packet value. Continuity and positivity of Haar measure on nonempty open sets, together with the quotient unfolding identity, imply positive quotient L² norm. This last argument is also visible in the supplementary unpacked ANonzeroOf source inspection (capture 6cfe5c5ddafd4220b5b95121d040ae1e; not one of the 31 archive-matched files). The actual nonzero integral itself is not established by this argument. It is supplied by ReciprocityTheory.ChartRestriction.DS.Lap.TopClosed.besselNVG. Hence scWlocShape_of can normalize the packet by the reciprocal square root of its strictly positive finite L² norm, provided those inputs hold.

## 4. Compact reproduction and transfer to the given local function

HCReprodM.hcReprodDSc uses a compactly supported continuous kernel reproducing a lowest K-type vector. A conventional explanation of the construction is as follows. For nonzero w in an irreducible continuous unitary representation, the linear space of pi(f)w, f continuous of compact support, is dense: compact approximate identities approximate each orbit vector and the orbit span is dense. Harish–Chandra admissibility gives a finite-dimensional isotypic space for the specified K-type. The isotypic projection is compact character convolution and sends pi(f)w to pi(f')w with f' still continuous of compact support. Its dense image in that finite-dimensional space equals the space itself. Consequently a single compactly supported kernel (combine finitely many by linearity) reproduces w exactly. The zero case is trivial. Admissibility, lowest K-finiteness and the compact projection theorem are used here, not deduced from the determinant estimate. The source transfers this reproducer to the packet using absolute integrability and Fubini; the underlying packet interchange remains an input to the transfer.

For the given local components, WuDecayAll.localRepresentationL2 uses tensor factorization and the quotient measure witness:

$$
C\prod_v\int\|W_v(x)\|^2\,d\nu_v(x)=1,\qquad 0<C<\infty .
$$

All finitely many factors are strictly positive and finite, not merely the product bounded above. The global reproduction identity also splits by places. At a basepoint where the global tensor is nonzero every local factor is nonzero. At that point the integrals of the norms of the local convolution integrands have positive finite product: a zero factor would annihilate the reproduced global tensor. Vary one coordinate at a time to infer the required local integrability. Contract against the fixed nonzero tensor factors in all other places. This yields local scalar reproduction P_v*W_v=c_v W_v with c_v≠0.

LocScalarPf.local_scalar_reduction eliminates the scalar, rather than silently declaring c_v=1. Write P=d_v conjugate(<w,sigma(g)w>), so Schur orthogonality for the unit lowest vector gives P*P=P; coefficient integrability gives P in L¹(G). On the right-invariant quotient, W has positive finite L² norm. By Cauchy–Schwarz,

$$
\int_{S\backslash G}\|W(x)\|\|W(xgh)\|\,d\nu(x)
\le\|W\|_2^2 .
$$

Multiplication by |P(g)P(h)| and Tonelli show that the double convolution is absolutely integrable at some x where W(x)≠0 (indeed at almost every such point). This suffices: Fubini and the Haar shear (g,h)→(g,gh) give c²W(x)=cW(x), using P*P=P. Thus c=1. There is no need to assert pointwise absolute double integrability everywhere before the argument.

LocUniq.besselUniq_core now recovers the actual and reference functions as Bessel maps B and B0, respectively. Bessel multiplicity one gives aB+bB0=0 for (a,b) nonzero. Nonzero B0 implies a≠0; the two local functions are proportional. This is conditional on BesselOfW and BesselMultOne, not a consequence of scalar reproduction. LocUniqGen.locUniq_gen transports the functions using frame congruence Q and Cayley matrix P, with x'=Q^{-1}xP and g'=P^{-1}gP, so (xg)'=x'g'. The quotient measure is rescaled by the finite positive inverse normalization; the local infimum norm is bounded by ||Q||||P^{-1}|| times the transported infimum norm. Positive finite changes of norm constants and Haar factors preserve the weighted integral; pullback of the compact kernel preserves compact support. This transfers the weighted and reproduction statements from the normalized reference packet to the given local function.

WuDecayAll.wuWeighted_of_loc assembles the places using the actual tensor norm product and the quotient-measure product witness. Choose approximate minimizers in each local group and pass to the infimum, obtaining nu_global≤product_v nu_v. For the canonical unitary realization each operator norm is at least one (inverse relation with unitary J), so reducing the exponent from the local N_H to N1 is legitimate. The product integrand is invariant under the local subgroups by unitary equivariance and the modulus-one character. Tonelli gives the product of the local finite weighted integrals times a finite positive constant. The finite product of local compact kernels, with their Haar factors, reproduces the global function; the support is compact. These are WuDecay.WuWeighted and WuReprod under the stated source inputs.

## 5. The exact use of decay in the folding datum (IUnfold, InHHAlg, InHHCut)

MultPoly uses the lattice counting bound from Count.multBound_of_latCount, finite translated compact covering OmCover, and tauTrans. On a compact set CC the continuous positive tau1 has positive minimum m. With k0=4n²f, the bound for multiplicity on a translate has the form A.card C_Om/tau1(x)^k0. For x=c(g,1), tauTrans gives tau1(c)≤tau1(x)normInf(g)^{1/f}. Raising to k0 cancels f and leaves

$$
\mathrm{mult}(c(g,1))\le C_{\rm CC}\mathrm{normInf}(g)^{4n^2}
\le C_{\rm CC}\mathrm{normInf}(g)^{N_1}.
$$

The latter uses NormPow, the norm at least one and the exponent bound of the actual noncompact signature. This argument checks the exponent bookkeeping; LatCount and the arithmetic compact cover themselves remain source inputs.

For IUnfold, the source uses the compact Srat reduction C_S. If the finite component of y is outside the indicated support, Ph vanishes. Otherwise it has the prescribed decomposition with n,h,xu,k. Choose an infinite stabilizer element t with normInf(t y_inf)≤nu(y_inf)+1≤2nu(y_inf). No attained minimum is needed. Reduce (t^{-1},nh)=sigma c with sigma rational and c in C_S, so y=sigma c(1,xu k)(t y_inf,1). Rational invariance of multiplicity and MultPoly give a bound C 2^{N1}nu(y_inf)^{N1}. The column bound and unitary characters give

$$
\mathrm{mult}(y)|Ph(y)|\le K_0\,wt(y_\infty),
\qquad wt=\|W_u\|\nu^{N_1}.
$$

This inequality alone does not justify integration on the rational quotient. The actual SinfSection chooses a nonnegative cutoff a≤1 with bounded stabilizer orbit integral B and an aligned rational translate at which a=1, with the finite part in the compact open C_f. The source majorizes the left side by the sum over rational translates of K0 wt a 1_{C_f}. Unfolding this nonnegative sum and applying the quotient measure witness yields the finite bound K0 B mu_f(C_f) integral wt dnu_Q. It is essential to retain the section and compact-cover hypotheses. The previous tranche's slab summability then applies when FoldOK is established.

For PhReprod, WuReprod gives a bounded compactly supported archimedean kernel. Choose a compact identity neighborhood C in the finite level group K2 with finite positive Haar volume. Right-character equivariance preserves the absolute value. Multiplying the archimedean reproducing inequality by mu_f(C) and dividing by this positive factor produces the adelic inequality with compact support Omega_inf × C and constant a/mu_f(C). It is this inequality, not a formal convolution identity for an uncontrolled series, which supplies FoldDatum.

## 6. Disposition and next obligation

Independently reconstructed in this tranche: determinant probability moments; the log-minor estimate; cross-sign gap telescoping; positive compact averaging; Haar volume exponent by a two-fibre argument; strict Cayley gap threshold; the weighted packet estimate and conditional L² normalization; the local idempotent scalar reduction; the local-to-global weight and compact reproduction transfer; and the conditional arithmetic folding estimate.

Residual independent obligations: prove the source's PsiM identification as the actual lowest-K coefficient (Gelfand/Casimir and anyF), actual BesselNVGap nonvanishing (TopClosed.besselNVG), BesselOfW and BesselMultOne, nilpotent chart ABound and packet interchange, and the arithmetic LatCount, OmCover, SinfSection and associated section/normalization inputs. Neither actual WuWeighted nor unconditional FoldOK is independently established until these premises are discharged. The quantitative uniform near-orthogonality and subsequent headline chain remain open. This is not an unconditional closure of Theorem S.

Next boundary: RH_A26_PSIM_IDENTIFICATION_BESSEL_NONVANISHING_CHART_AND_ARITHMETIC_SECTION_OPEN.

Next proof target: reconstruct the Gelfand/Casimir identification of PsiM in CoefDec.coef_dec_of_isDS, then the actual TopClosed.besselNVG operator nonvanishing and the ABound chart estimates. Preserve the distinction between weighted integrability, positive L² mass, multiplicity one, and uniform quantitative bounds.

Evidence captures for the original source reads: 6086eb (PhiDecayCore and Haar growth), dbf88 and fe93 (log bound and moments), 862b60 and d7f99c (weighted integral and gap threshold), 70fd and d495fed2 (Bessel uniqueness and scalar convolution), cdb5 (reference packet), 519ac (compact reproducer), 99eb (smallRV and MultPoly), 4baf13 (IUnfold and PhReprod), 9b85 and 3a25 (section/unfolding and local L²), 6cfe5c5ddafd4220b5b95121d040ae1e (supplementary nonvanishing implication). Full content identities for the 31 locked files are recorded in the companion manifest. No additional source compilation or independent kernel replay is claimed.
