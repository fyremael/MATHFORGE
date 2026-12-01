# RH-A26 D05: constant-one mass normalization and generic density corrections

Controller #577; successor to #654 (protected c7a6e60722ea48aa9b1def17933108be86ce32b8). Original archive SHA256 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc. Conventional reconstruction conditional on actual arithmetic data. No new kernel replay or certification.

## Exact mass cancellation

Use MassData in MemParahoricTimesPrincipalCongruenceIff and LocalVolumePositivity. Write g=Gam1, U=unitLevelVolume, K=muK, Kpp=muKpp, S=muSpp, S'=muSpp', M=MM, V=volHa, V'=volHa', G=volG, B=volB, h=deg, d,d'=column dimensions, pi=dimPi. All are positive under Pos. InIndices gives muKnatp=ga(p)*muKppp by multiplying the two local index ratios. InTyped gives muSp=ga(p)*muSppp and its primed analog. Multiply ordinary and typed mass identities: one g in numerator and two in denominator. Hence M/U=K*Kpp/(g*S*S'). InVolumes gives B=V*V'/G. InMasses and InVolumes give volN=1/muN, while InColumns gives d=pi*V/(volH*muHpp). Consequently c0=volN*volH/pi=V/(d*S), using InLevelS. Similarly c0'=V'/(d'*S'). Also rho0=V/(volH*muH)=d/(pi*g).

Set Z=volZZ, C=Coo, n0=n0c. InMass states n0*rho0=B*C*M/(Z*K). InJacMod gives IntN=Z/U*IntC; InNu and InInfinity give IntC<=1/(C*h). Therefore
(d/pi)*n0*IntN/(c0*c0') <= g*B*(M/U)/(K*h*c0*c0')
= (g/(c0*c0'))*(V*V'/G)*Kpp/(g*S*S'*h)
= d*d'*Kpp/(h*G) = d*d'/Dstar.
Here Dstar=h*G/Kpp. All normalization factors cancel exactly, not asymptotically. This proves massData_const directly under its data hypotheses without the auxiliary B' record. All divisors positive.

InKernel, InDens, InTheoremA, InForm give KV<=e1*n0*(1+delta)*IntN/(c0*c0') and GS=tt*(d/pi)*KV=tt*g*Sig. Thus GS and Kgs2 (via InTwoA) <=(1+delta)*e1*tt*d*d'/Dstar. This reconstructs mass_formula_constant_one within its data contract; realization by actual automorphic counts, measures, indices and integrals remains separate.

## Prime-density corrections

Let f=[F:Q], s=k-m=k-2r-2, q_p=N(p). For t>=2 each rational prime l has at most f prime ideals above it by degree decomposition and q_p>=l. Thus sum_p q_p^{-t}<=f sum_{n>=2}n^{-t}<=f*2^{2-t}. For the last estimate use intervals [2^j,2^{j+1}), j>=1: sum<=sum_j 2^{j(1-t)}<=2^{2-t}. Nonnegative bounded finite partial sums also establish summability. This reconstructs primeSum_fin and primeSum_summable. The residue-field identity card_resid is required for the local factors and its detailed proof has not been independently replayed.

Under m>=2, m^4<=f<=k, we have k>=16 and m<=k/8. Hence 32f<=32k<=2^{k-m}: k<4*2^{floor(k/4)} by n+1<=2^n for n>=1; floor(k/4)+7<=k-m follows from k>=16 and m<=k/8. Put S0=sum q_p^{-s}, X=sum q_p^{-(s-1)}, Q=sum q_p^{-k}. Then S0<=1/8, X<=1/4, 2S0<=X, Q<=X/8 since m+1>=3 and q_p>=2.

For 0<=z<=1/2, exp(z)<=1/(1-z)<=1+2z. Hence exp(4S0)<=1+8S0<=1+4X<=2, proving PrimeSumStep for Ce0=4. If the local density factor <=exp(4 q_p^{-s}), its product over any finite set <=exp(4S0), yielding the same bound for densT via the source total-product lemma. Thus Dsup=exp(4S0) in [1,2], Dsup<=1+4X. Also exp(8Q)<=1+2X, so
(1+4X)exp(8Q)<=(1+4X)(1+2X)=1+6X+8X^2<=1+8X.
For Ce>=8 this is density_factor_absorbed, eSum(Ce)=Ce*X. The exponent k-2r-3 is essential; do not interchange it with k or k-2r-2. Uniform accumulation established conditional on actual local density estimates.

## Positive kernel comparison and generic normalization

SmoothBigCellSectionsExist.theorem_S_of_estimates uses SpectralWeightsCM to rewrite gaG*sum gsFam=(d/pi)*sum formTerm (complex identity, absolute summability). The arithmetic global model supplies L0 and positive cW, with n0(w)*phi(w)^2=cW*n(w), n(w)=ptWeightG. ColumnDecomposition supplies coefficients c0_r(w) supported where n(w)>0, finite-rank Gram kernels C_R<=Kgs, plus domination of the original form by their infinite row sum. Normalized coefficients c_r(w)=c0_r(w)/(sqrt(cW)*sqrt(n(w))) satisfy c_r(w)*sqrt(n(w))=c0_r(w)/sqrt(cW), including zero support by totalized inverse. On good points let P=diag(1/phi), A=diag(1/sqrt(n0)), with totalized inverses where appropriate. The two assumed PSD inequalities Dsup*Kt-A*Kgs*A>=0 and Kgs-C_R>=0 imply
P(Dsup*Kt-A*Kgs*A)P+PA(Kgs-C_R)AP>=0.
Their sum is the normalized kernel comparison; on coefficient support PA=diag(1/sqrt(cW*n)). Off good points rows vanish, model kernel is PSD and mixed blocks vanish by kind condition. Thus comparison holds on every finite set. Normalized row squared forms scale by 1/cW; absolute summability preserved. This reconstructs the mechanism of quad_rows, column_bound_of_decomposition, good_abstract and dom_abstract, not a derivation of input PSD inequalities from entrywise bounds.

Theorem A (admA) bounds the normalized row form by (1+CA*(r+1)*(CA/Th)^f)*Dsup*jNorm2One; the product of 1+Kd.e equals Dsup because all earlier errors vanish. ConstantBoundAlt gives (d/pi)*cW*jNorm2One<=exp(8Q)*d*d'/Dstar via ParamsBound and mass normalization above. For the possibly signed original form the source uses ENNReal.ofReal, monotonically truncating below zero; the final RHS is nonnegative, so the real upper bound follows without assuming positivity of the original form. SpectralWeightsCM transports back to genScal and multiplies by F3. By the prime correction bound,
genScal <= (1+CA*(r+1)*(CA/Th)^f)*(1+Ce*X)*F3*d*d'/Dstar.
This is LocalBesselAndTopKernel.Conclusion1, consumed by adm9. The #654 word separation supplies the small Th correction once genuine cTvF is established.

## Remaining boundary

Source route inspected: S0.family_statements_all -> supplied s27a -> LocalBesselAndTopKernel.Conclusion1. Matching conventional producer SchurRelationsDiscreteSeries.schur_family_of_open -> family_theorem_S_of_estimates -> theorem_S_of_estimates requires eventual AmplitudeIsBesselCoefficient, ColumnDecomposition, ParamsBound. Exact binding of this producer to headline s27a not independently established. The scalar prime error conditions are reconstructed; actual arithmetic realization of MassData identities, local density, positive kernel domination and Theorem A remains open. Next trace actual s27a binding and producer of ParamsBound, then local density and Theorem A. Nongeneric local gain and Kpp coset count remain separate. No original source changes or competing Lean compilation.

Controls: 10,000 exact rational cancellation identities with dependent data constructed from stated identities, 88 rank threshold checks, 1,001 density absorption checks. Receipt 26f873ec703042fabffa87c5552f5ca1. Algebra diagnostics, not evidence for arithmetic family existence. Oversized command rejected and recovered by splitting.

Source manifest 06cc01b5a9e2260141f653ee9949c2ab4510052a2f171008d9d109e95c0bde40, nine original archive members, receipt 24bb9fcf70ff455db599d27b42042508. Controls SHA256 978152f56e4b4ad98c372a0b6903bcaa6a868eee0a99704ec78404dadebf8c0b. Source receipts 7b8f7fbb0bfe4a61b2fa297f7c00f571, 3b12acec155b415c9481c74b2faa62fa, 97bddfffd43248f38c452caee1a108fa, 9b8dac9d48804b828c6599eeedc65b8d, 2284ee317c4a473a8ee7b7c7e464ad06, 9f4ae51e258140afaf5906d25e652158, 9857880ddebe40f3917baec796f0367a, bce2d1071e3c4ee0875cc64b2d0091e2. Local OS execution only.
