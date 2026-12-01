# RH-A26 D05: actual local pin and stabilizer chart

Controller [#577](https://github.com/grandchallenge/MATHFORGE/issues/577); successor to [#659](https://github.com/grandchallenge/MATHFORGE/pull/659), protected d878fca48ae96a6c51ea5d80634742e3390d6847. Intake archive SHA256 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc. Conventional reconstruction under the identified hypotheses, not a new Lean replay or certification.

## Nonzero selection and covariance

CarrierXPinsP.kFinNZ_of uses the positive quotient L2 mass, concentrated on the unitary group, to select a smooth orbit vector v with Bv nonzero for B=bOf. B is smooth-linear with finite differential seminorm bound C P(v), not necessarily Hilbert-norm continuous. KFinDenseMain.kFinDense_main supplies density in P through KFinAvg.kDense. Choose K-finite a with P(v-a)<||Bv||/(|C|+1). Then ||Bv-Ba|| <= |C|P(v-a)<||Bv||, hence Ba cannot vanish. This proves the nonzero-selection implication conditional on positive L2 mass and smooth density. Dividing Ba and B'b by their squared norms yields coefficient product one. sclOf is separately positive by finite positive L2 mass and positive target dimension.

OffK0Closed.ampVec_genG obtains nonzero maps l,l' via ls_pair and nonzero DD pairings of rank-one form. AtFormAdmOneOfSteps.aIsL uses UniqGap: a nontrivial relation alpha B+beta l=0 on smooth vectors must have alpha nonzero since l is nonzero. Thus B=c0 l where c0=-beta/alpha, nonzero when B is nonzero. Likewise B'=c0' l'. This is multiplicity one, not coefficient normalization. The actual gap includes k>=1 and h>=120(2r+k+1)^3. uniqGap_holds is Bmu.besselMapUniqGap, through BesselMapUniqGapAlt and OrbitMult.uniq_of. That proof uses bounded orbit maps, truncated derivative limits, torus conjugacy, adjoint derivative transport and finite derivative factorization. After torus normalization, orbit_mult uses stMFix, positive Schur formal degree, integrable coefficient majorants and cutoff reconstruction to identify B(σ(τ)σ(g)w0)=c l(σ(g)w0). Smooth cyclic density extends linear dependence from the orbit to all smooth vectors. Independent proofs of stMFix, bounded, CutLim, decay and smooth density remain open.

In ampVec_genG let t=||v0||, dg=fdegH>0, K1=cN^(-1)(c0 t) conjugate(c0' t), and s the reference coefficient product. All are nonzero. The two identities J=K1 J0 and s J0=dg^(-1) OrbInt give OrbInt=κ J, κ=dg s/K1 nonzero and independent of cell variables. ampVec_carrierG specializes weight to lamD (distance zero); ccOneG is lamPl including cOf,sclOf,κ and Haar conversion. ccOne_neG also uses kapN nonzero. pinAt_oneG cancels lamPl/ccOneG=1; pinCov_ccOneG transports over the actual place equivalence. Cell convergence and cutoff estimates are still required.

## Concrete stabilizer section

For actual realized w at one place use scaled frames F=Fw, G=Gw=γ frm(u'), γ=gamW, W=[F G], ambient Hermitian matrix J, cross-Gram Z=F*JG and full Gram H=W*JW. Here * is conjugate transpose. Z is monomial with permutation reversing each consecutive block. The self-Grams vanish except possibly the last diagonal entry (-T or -T'). The positive-point gap in YcUnitary.gram_unit ensures H invertible, which does not follow from invertible Z alone.

C=Cw(c) has diagonal one and arbitrary strict-upper entries within each block only. Let A=(Z C^(-1) Z^(-1))* and D0=diag(A,C). Block reversal makes A upper-unitriangular: monomial conjugation reverses triangular support and adjoint restores it. Both preserve their last-coordinate self-Grams, and A*ZC=Z. Consequently D0*HD0=H. The actual section from RankUpdateMul.Ymat, YcUnitary.Yc and UMatMulInv.yU is

$$
Y=I+W(D_0-I)H^{-1}W^*J.
$$

Indeed YW=WD0 and Y is identity on the J-orthogonal complement of im W. Invertible H gives the orthogonal direct decomposition, hence Y preserves J. The actual inN_u and inN_u' checks use flag action and the residual perpendicular-span property; unitary preservation alone does not prove membership. OoQuotOfNuQPin.coord_eq recovers c_ij by multiplying the scaled dual pairing d^(-(r-i))c_ij by d^(r-i), d=rdE>0. C inverse is a finite polynomial in C-I, giving continuity.

For injectivity let L,R be upper-unitriangular restrictions of S^(-1), T=γ^(-1)Sγ. Unitarity implies L*Z=ZR. Monomial support forces strict-upper R entries across blocks to vanish because π(i)<π(j) across blocks but L* is lower triangular. Within blocks these are the chart entries up to nonzero scaling. Zero chart yields R=L=I. StVFix upgrades fixed flags to S=I: on q perpendicular to both isotropic e-spans, (S-I)q belongs to their intersection by the residual unipotent properties. Pairing against the first frame, monomial Z forces that intersection to be zero. For arbitrary x subtract vectors from the two fixed frames to cancel both e-pairings; the nonzero monomial entries solve those equations separately, with self-pairings zero. The remaining q is fixed, hence so is x. StVLaw transports multiplication to C multiplication; trivial kernel and explicit section yield mutual inverses.

## Haar and phase

Order free entries by increasing j-i. Left multiplication by fixed a has coordinate c_ij+a_ij+sum_(i<m<j) a_im c_mj. Extra terms use shorter gaps only. Iterated translation invariance of complex Lebesgue measure gives left invariance; inversion has diagonal -1 on complex entries and lower-gap corrections, hence real absolute Jacobian one. The pinned factor ka/(gπ) per entry remains unchanged.

For StRel use unscaled flags: the nonzero signed Z entries alternate signs on adjacent reversed columns within each block. L*Z=ZR gives R_(i,i+1)=-conjugate(L_(π(i+1),π(i))). The inverse unitriangular matrix has first superdiagonal negative of the original. Cross-block roots vanish on both sides. Summing real parts under reversal gives identical root sums and psiR characters, whose product with the conjugate is one since the exponent is purely imaginary. This is the actual phase mechanism of CarrierJointQuotStRel.rel_loc.

## Remaining analytic leaves and row route

OffK0Closed.theoremS_leaves_of_carrierG uses FormulaC=formulaCT_holds, VIndepAtAllP from uniqGap and kFinNZ_of, volume_determined, rowsSum_of_formula_volume and rowFormAllP_of. carrierP uses carrierNeedsFromD, lemma_model, liftAt3_exists and carrierXSideP_of_leaves. RowsSumCPf and AmpValAll use absConvC_outright. Next independently reconstruct actual bounded orbit and cutoff estimates, CoefCapAll, absConvC_outright and generic/nongeneric pair estimates. Totalized Bochner equality does not establish convergence; frame independence is not linear independence or near-orthogonality.

Source identities observed on CHAD: OffK0Closed.lean SHA256 6106e5135b95d995359a699850a21dab7ec7159121c67b3adf86461d10b19328; OoQuotOfNuQPin.lean 01fc02a359608edf5bf81218831fd3629903571f7cc4d1e0c76e51070412b7a2; CarrierJointQuotStRel.lean 17105cb8964426b0aba5baa8bea409029a0fa3430a6d77ba28766d4e499dad86. Captures dc6162ef5b14474ebbf7a6340af9ab2e, a69777cc891849cab481158ef68919d3, 7dd2aca0d4334080a610bb567ac19f15, f0eeaa1ef4d042b59307ab164e6e61b4, 6b8dc1b8d1c7465f949493ddf933e1db, eb3fae94d8734453a16527d3edc7d799. No original source redistribution.

Boundary RH_A26_ACTUAL_BESSEL_ORBIT_ESTIMATES_AND_ABSOLUTE_CONVERGENCE_OPEN.
