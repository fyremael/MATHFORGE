# RH-A26 D05: principal-minor Casimir, compact averaging and the actual coefficient

Continues #577 and protected #670 (e45116c8bc8b2dbc0b9e3f6345d61082875b198d). Original archive SHA256 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc; 33 archive-matched files in capture 6c8732ab203d409d9d978b815c020ec4. Conventional reconstruction of PhiCas, CasLPsM, PsMInfNhd, PsiMLocal, LholClmEventually and normalization/equivariance, with reconciliation against #664, #665, #667, #668 and #670. No new original kernel replay or certification.

## 1. Scalar principal-minor eigenfunction

Use 1-based indices. Let rho_a=(n+1-2a)/2, mu=lambda+rho integral by the source's IsHCParam (lambda_a-(n-1)/2 integral). Write Delta_r(z) for the leading r by r minor, Omega for their common nonvanishing domain, and mu_(n+1)=0. The actual PhiM is

$$
\Phi_\mu(z)=\prod_{r=1}^n\Delta_r(z)^{-(\mu_r-\mu_{r+1})}.
$$

Integer powers are single-valued holomorphic on Omega. For invertible lower triangular l and upper triangular u, the leading block of lzu factors into the three leading blocks, so Delta_r(lzu)=Delta_r(z) product_(a<=r) l_aa u_aa. This preserves Omega and telescopes to Phi(lzu)=Phi(z) product_a(l_aa u_aa)^(-mu_a). The derivative L_X F(z)=DF(z)[Xz] therefore satisfies L_ab Phi=0 for a>b and L_aa Phi=-mu_a Phi; the right derivative R_X F=DF[zX] kills upper triangular off-diagonal units and has the same diagonal eigenvalue. These identities hold on an open set, not merely at a single point.

The commutator [L_X,L_Y]=-L_[X,Y] follows by the chain rule: the second derivative terms cancel by symmetry, leaving D F[(YX-XY)z]. Thus L_ab L_ba Phi is zero for a<b, mu_a² Phi for a=b, and (mu_a-mu_b) Phi for a>b. In the last case commute the lower operator past the upper one, using its annihilation on Phi and the diagonal formula. The coefficient sum is

$$
\sum_a\mu_a^2+\sum_{b<a}(\mu_a-\mu_b)
=\sum_a(\mu_a^2-2\rho_a\mu_a)
=\|\lambda\|^2-\|\rho\|^2.
$$

This reconstructs PhiCas and PhiCasB with the actual minus sign in the left differential bracket. Write c for this scalar.

## 2. Compact average and holomorphic domain

Let K=U(p)×U(q) in the original signature ordering, tau the unitary irreducible compact type of highest weight Lambda=lambda+rho_N-rho_C, V its finite-dimensional space, v0 its unit highest vector, P its rank-one projection. Put P_k=tau(k)P tau(k)^(-1). The actual psM is S(z)=d int_K Phi(k^-1 z k)P_k dk with d=dim V and normalized Haar. This agrees with the source factor dim(V)/muK(K). The domain U0={z: k^-1 z k in Omega for every k in K} is open: at any point its compact conjugacy family has nonzero minima of the absolute values of the finitely many minors. A small closed matrix ball stays in the domain uniformly in k. All positive definite Hermitian matrices are in U0 by positivity of their compressed blocks. On each such ball, derivatives of all fixed finite orders of the integrand are jointly continuous and bounded, because all denominators are separated from zero, and K is compact. Differentiation of the integral is justified by the segment remainder bound, uniformly on K. This gives holomorphic S and its holomorphic differentiated functions on U0.

For fixed k, L_X of Phi(k^-1 z k) is L_(Ad(k^-1)X) Phi evaluated at k^-1 z k, with the same identity for iteration. The trace pairing tr(XY) on gl_n is nondegenerate, with dual basis e_ab,e_ba. Conjugation preserves the pairing, so the tensor sum e_ab tensor e_ba is fixed by simultaneous conjugation (expand in a basis and its trace dual, or use its correspondence to the identity map). Hence sum L_ab L_ba commutes with conjugation of the argument. Apply Section 1 under the compact integral and take the finite sum. The result is casL(S)=c S on U0, including the actual CasLPsM second derivative terms.

Compact Haar substitution gives S(k z k^-1)=tau(k)S(z)tau(k)^-1. Since Phi(I)=1, S(I)=d int P_k=I: the average commutes with tau by Haar invariance, Schur gives scalar, and trace one for each P_k fixes its value to 1/d. The signature matrix J is central in K, so tau(J) is scalar. For Hermitian X anticommutes with J, J exp(X)J=exp(-X); covariance gives S(exp(-X))=S(exp X). Thus both apparent inverse conventions in PsiMExpFormula give the same operator, not merely comparable bounds.

## 3. The compact root correction in the differential covariance

For x positive definite and A block diagonal Hermitian, write z=k^-1 x k, B=k^-1 A k, F(k)=Phi(z)P_k, and D=lowMinusUp B=B_lower-B_upper (strict triangular parts). The scalar triangular identities show

$$
D\Phi(z)[Bz+zB]=D\Phi(z)[zD-Dz]-2\sum_a\mu_a B_{aa}\Phi(z).
$$

Indeed B+D=2B_lower+B_diag is lower triangular and B-D=2B_upper+B_diag is upper triangular. Subtract zD-Dz from Bz+zB and apply the two triangular derivative formulas. On the representation factor, d tau(B_upper)v0=0, and by adjunction P d tau(B_lower)=0; the diagonal acts on v0 with scalar sum Lambda_a B_aa (real for Hermitian B). Thus

$$
d\tau(B)P+P d\tau(B)=[d\tau(D),P]+2\sum_a\Lambda_a B_{aa}P .
$$

For clarity define partial derivative D_Y^K F for Y in the complexified compact Lie algebra by complexifying the right-translation derivative of F on K. Chain rule gives
D_Y^K F=D Phi(z)[zY-Yz]P_k+Phi(z)tau(k)[d tau(Y),P]tau(k)^-1.
For each fixed compact matrix unit Y=e_ab, Haar invariance gives zero integral of D_Y^K applied to any smooth finite-dimensional operator-valued function (real directions first, then linear extension). In particular differentiate B_ab F along e_ab. Since D_Y^K B=[B,Y], the derivative of B_ab along e_ab is B_aa-B_bb. Set t_ab=+1 if a>b and -1 if a<b, sum over off-diagonal same-sign pairs. The sum of derivatives is

$$
\sum_{a,b}t_{ab}D_{e_{ab}}^K(B_{ab}F)
=D_D^K F-4\sum_a(\rho_C)_a B_{aa}F.
$$

Here D_D^K F denotes linear combination of fixed-direction derivatives with pointwise coefficients, not an assumption that D is constant. The scalar sum is -4 rho_C because each unordered compact pair occurs twice. It is precisely the Ssum of LowMinusUpExpand; its integral is zero. Combining the two preceding pointwise identities gives
D Phi(z)[Bz+zB]P_k + d tau(A)F+F d tau(A)
= D_D^K F - 2 sum_a(mu_a-Lambda_a) B_aa F.
Since mu-Lambda=2rho_C, this equals Ssum. Integrate and use the normalization constant to obtain

$$
DS(x)[Ax+xA]=-d\tau(A)S(x)-S(x)d\tau(A).
$$

This reconstructs psM_inf_herm without presuming bi-equivariance on the complexified group. No integration over an unbounded complexified compact group is used.

## 4. Extend covariance to a complex neighborhood

For block skew-Hermitian A, differentiating compact conjugation gives DS(x)[xA-Ax]=S(x)d tau(A)-d tau(A)S(x). Apply Section 3 to iA, which is Hermitian, and use complex linearity to obtain the sum equation for A. Adding and subtracting gives

$$
DS(x)[xA]=-d\tau(A)S(x),\qquad
DS(x)[Ax]=-S(x)d\tau(A).
$$

Every complex block matrix is a complex linear combination of two skew-Hermitian matrices, so both hold for arbitrary block Y on the positive cone. To extend, fix positive x and choose r>0 such that the complex 3r ball about x is contained in U0 and the Hermitian 3r ball is positive definite (smallest eigenvalue positive). If ||z-x||<r in Frobenius norm, write z=A+iB with A,B Hermitian. Both ||A-x|| and ||B|| are bounded by ||z-x||. Thus A+sB stays in U0 for |s|<2, and is positive for real |s|<2. For fixed Y the functions
DS(A+sB)[(A+sB)Y]+d tau(Y)S(A+sB)
and its left analogue are holomorphic in the disk, vanish on the real interval, and hence vanish at s=i by the one-variable identity theorem applied componentwise. The union of these r balls is an open U containing the positive cone. Both equations hold throughout U. This is the actual extension mechanism of PsMInfNhd, rather than analytic continuation from a real subset without justification.

## 5. Construct the smooth operator on the group

For g in G=U(p,q), polar decomposition g=k exp X with k in K, X Hermitian anticommuting with J. For completeness H=(g*g)^(1/2) is positive and J(g*g)J=(g*g)^-1; functional calculus gives JHJ=H^-1 and X=log H has JXJ=-X. Then k=gH^-1 is unitary and preserves J, so commutes with J. Both factors are unique by ordinary positive polar uniqueness, and vary continuously. Define Psi(g)=tau(k)S(exp X), precisely PsiM. Section 2 gives Psi(1)=I and bi-K equivariance: k1 g k2=(k1 k k2) exp(Ad(k2^-1)X), with S transforming by conjugation. No global smoothness of the choice of polar factors is necessary.

Fix g0=k0 exp X0. For g=k exp X sufficiently close to g0, k^-1 k0 is close to 1 in K, and has a small skew-Hermitian block logarithm Y. The matrix path exp(-X) exp(tY), 0<=t<=1, remains in U by continuity and compactness of the parameter interval (at g0 the path is constant exp(-X0)). The right covariance equation of Section 4 implies the matrix differential equation
d/dt S(exp(-X)exp(tY))=-d tau(Y)S(exp(-X)exp(tY)).
Its solution is tau(exp(-tY)) S(exp(-X)). Therefore
S(g^-1 k0)=tau(k0^-1 k)S(exp(-X))=tau(k0^-1 k)S(exp X).
The second equality uses central signature symmetry from Section 2. Thus on a neighborhood of g0 in G,

$$
\Psi(g)=\tau(k_0)S(g^{-1}k_0).
$$

This is the source's psiM_local, including the inversion and constant k0. Shrink the ambient open neighborhood so g is invertible and g^-1 k0 lies in U0. The right-hand side is holomorphic as a matrix function there (inverse is rational with nonzero determinant), hence supplies an ambient real smooth extension. This proves psiM_smooth and continuity.

For the real derivative along g exp(tY), the argument g^-1 k0 becomes exp(-tY)g^-1 k0. Thus the right-translation derivative acts by minus L_Y on S, with constant left factor tau(k0). Complexification to matrix units preserves this equality locally. The first derivative formula holds on the whole group neighborhood, and the holomorphic differentiated S is defined on U0, so it can be differentiated again. Each pair of minus signs cancels. Summing over all pairs and applying Section 2,

$$
\mathcal C\Psi(g)=\tau(k_0)\,\mathrm{casL}(S)(g^{-1}k_0)
=c\,\Psi(g).
$$

This establishes the source's LholClmEventually.psiM_casimir, not just the eigenfunction assertion on the positive cone. The calculation is independent of identification as a representation coefficient.

## 6. Reconcile the coefficient bridge and retain exact scope

Under the actual source Harish-Chandra integrality and strict cross-sign gap hypotheses, standard finite compact highest-weight theory supplies T at Lambda: for consecutive equal-sign indices a<b in their block, Lambda_a-Lambda_b=lambda_a-lambda_b+(b-a-1)-1, a nonnegative integer by integral strictly positive lambda differences. The present tranche establishes normalization, bi-K equivariance, smoothness and the actual differential Casimir of PsiM. The previously reconstructed #664 positive compact average and weighted principal-minor decay apply to S(exp X); Section 2 verifies the inverse in PsiMExpFormula is equal to that same operator. Its norm is bounded by exp[-h/8 min(||X||_F²,||X||_F/sqrt(2q0))]. The crude Haar-ball bound independently reconstructed there gives L² and all required weighted L¹ integrals for the actual large-gap Cayley parameter, not the sharp general source threshold. For weighted L¹ exponent N the sufficient inequality used in #664 was h>8 sqrt(2q0)(N+2nq0), checked there from GapBig; this also suffices for L² since ||Psi||<=1. Compact signature is immediate by compactness. The sharper general source HaarPolar threshold h>8nq0 for L² is not claimed independently reconstructed here.

At a=0 #670 now applies to each scalar coefficient <u,Psi(g)v>, giving genuine smooth regular-representation datum and exact differentiated Casimir. On the actual discrete-series side #668 supplies its scalar by Fock/Dirac; #667 supplies the layer gap, derivative growth and analytic closure given the two scalar identities. #665 then supplies Schur normalization of J, compact averaging with justified continuous representatives, direct-sum orthogonality, orbit Gram isometry, and a genuine isometric compact-type embedding j with full lowest-type range. Thus the exact normalized compression

$$
j^*\sigma(g)j=\Psi(g)
$$

holds in the actual large-gap regime using these reconstructed implications and standard finite-dimensional compact highest-weight and Lie group/Haar facts. This discharges the previously retained differential Casimir and smooth-vector premises for that bridge. It implies the weighted matrix coefficient decay needed in the #664 local reference construction, not nonvanishing of the projected Bessel packet. We have not independently reconstructed every auxiliary theorem in HW.kType_exists or every sharper general source threshold; the bridge is conventional mathematics under the explicit standard compact inputs and actual parameter inequalities, not a new source kernel replay or certification.

## 7. Disposition

Boundary RH_A26_ACTUAL_BESSEL_NONVANISHING_AND_CHART_ESTIMATES_OPEN. Next reconstruct actual TopClosed.besselNVG (LaplaceOperators/BesselVectors/Closed.lean) and its operator nonvanishing, followed by BesselOfW, BesselMultOne and ABound/chart packet interchange. Do not infer Bessel nonvanishing from positive definite matrix coefficients, nor multiplicity one from the lowest K-type rigidity. Arithmetic LatCount, OmCover, SinfSection and uniform scalar-pair/row estimates and headline theta/Green chain remain separate. No new original Lean replay or certification.

Source captures: 209cdf7e77c341c98f99f4ef9faeb3cf (scalar Casimir and compact average); 1990d0f8dfcd4824857d1977f9456fd1 (local polar extension); 514427b592c94619a4fa75db4fa13be3 (actual definitions, normalization, inverse); 716af2dc066a4944a5aaa4bd98ddbb25 (holomorphic neighborhood); 9010ba8580f1441b95fc44235bc92d10 (infinitesimal covariance); d424b4a714cd475eb7592c753dc4a069 and 789e74f6ff3d410b8893982434a6f0d7 (compact root correction, derivative chain); fb4e29b7ec564352b355f6d3c0e26ba5 (weight integrality and actual Ssum); 6dc7e9bb48e54e389052b5e772a1b819 (CoefDec and distinction of integrability thresholds). Companion manifest 6c8732ab203d409d9d978b815c020ec4 matches 33 files to original bytes. Prior #3934 merged e92e78285de81738f0eae99ed1153a55dbc645c8; current deployed descendant 8c5232e65b90b90f0f29b8cfb6275af9927655c6 succeeded deployment 46907640155; live browser capture 716af2dc066a4944a5aaa4bd98ddbb25 verified 214+679 math wrappers at desktop/mobile, no errors or overflow. Retained manifest b14c043a8364d1a27df8d6154e6039d1ef028b94a2d14417db7d1ec52a85fc06. Oversized command 134af0592c2e40eb9e3e1cb759fd19f6 rejected without execution and recovered by bounded writes.
