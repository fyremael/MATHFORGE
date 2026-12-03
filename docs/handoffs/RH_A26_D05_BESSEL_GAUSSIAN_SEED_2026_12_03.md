# RH-A26 D05: Bessel nonvanishing, the Gaussian seed and the interlacing walk

Status: conventional mathematical reconstruction, not a new Lean replay or certification. This note reconstructs the asymptotic seed of Base.stepIBase, the combinatorial walk conditional on the analytic unit-shift theorems, and the terminal operator-integral implication. It does not establish TopClosed.besselNVG unconditionally. Source identity manifest: 42 files compared byte-for-byte with the original locked archive (capture d14a0b5d664d4d1f8fd04b10e51a9d9a). Preceding coefficient result: MATHFORGE #672, protected merge 345c043628d41d4b6c94f58a9e7169f27f196c08. Original archive SHA256 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc.

## 1. What must be proved

The source BesselNZ is existential in admissible compact and unipotent data and permits mixed lowest-type coefficients. BesselAll is universal in admissible data and requires a nonzero diagonal coefficient integral for every nonzero lowest-type vector, with the two group shifts and a compact-type test vector allowed to vary. The final BesselNVG asserts nonvanishing of an operator-valued integral for the actual representation. These are different obligations.

Closed.lean uses nvAll, then TopFinal.besselNVG_of_nv. ParitySignEqGapSign.nv_of first uses Base.stepIBase, then the interlacing walk with stepDown and stepUp, then TransportInt.transport_of. The latter uses IntS and DecDeriv. The seed does not eliminate these subsequent premises.

## 2. The family and the character

Use zero-based indices, n = 2r+k+1, k >= 1. The sign sequence consists of k positive entries followed by alternating negative and positive entries, ending negative. The target parameter has first k-1 entries v_i and tail -b_j for 0 <= j <= 2r+1. The interlacing hypotheses are u_i > v_i > u_(i+1) and u_(k-1) > -b_0. The half-integrality hypotheses give u_i-1/2 minus the corresponding target coordinate a nonnegative integer. All u differences are integral, and the Harish-Chandra lattice for u has the appropriate parity because n-k is odd.

Set d_i=0 for i<k, d_(k-1+j)=-j for 1<=j<=2r+1. Define lambda_t by replacing the first k entries of the target by u_i-1/2 and the remaining tail by -b_j-jt. Its lowest compact weight is Lambda_t=lambda_t+rho_N-rho_C=t d+Lambda_0. In the first k positions rho_N=(r+1)/2 and rho_C=(k+r-1-2i)/2, so Lambda_t equals u_i-(k-1-2i)/2 there, the compact lowest (highest-weight) type specified by u. Different signs imply different d values, separated by at least one. The fixed offset therefore gives cross-sign gaps >=t/2 for sufficiently large integer t. Within the first k coordinates strict order follows from interlacing. Elsewhere the negative slope gives eventual strict order. The lattice condition is preserved and any fixed gap threshold is eventually exceeded.

The special Cayley matrix in BasePointPsiExpFormula is not chosen arbitrarily: it encodes the phase of the unipotent character. In Witt coordinates H pairs e_a and f_a, 0<=a<r, and has a positive k-dimensional middle block and one negative vector z_0. In diagonal coordinates let D=diag(d). On its alternating-sign tail the eigenvalues are x_s=-(s+1), 0<=s<=2r, with metric signs (-1)^(s+1). Lagrange interpolation, by taking the coefficient of degree 2r, gives

$$
\sum_s\frac{x_s^m}{\prod_{j\ne s}(x_s-x_j)}=\delta_{m,2r}\qquad(0\le m\le 2r).
$$

The real positive numbers c_s given by c_s^2=(-1)^s/product_(j!=s)(x_s-x_j) exist, since the denominator has sign (-1)^s. Write g_m=(x_s^m c_s)_s. Their signed inner products equal -delta_(i+j,2r) for i+j<=2r. Take e_a=g_a, z=g_r. The vectors g_0,...,g_(2r) form a basis by Vandermonde invertibility. Choose f'_a by signed duality with this basis, <f'_a,g_i>=delta_(a,i), and set f_a=f'_a-1/2 sum_b <f'_a,f'_b>e_b. These real vectors satisfy the exact Witt pairings, including f-f isotropy and orthogonality to z; z has norm -1. Together with the first k coordinate vectors they define the invertible Cayley matrix P, P*JP=H, mapping the positive middle block to the first k positions. D maps e_a to e_(a+1), or to z at a=r-1, and kills the positive middle block.

For the nilpotent Lie algebra, use the level function a on the e-block, r on the middle block including z_0, and a-k on the remaining indices a>r+k. A nonzero entry Y_ij must have level(j)>level(i), and H Y*H=-Y. This is the NChart.Nset_eq and lieOf_Nset_eq identification: the fixed lower entries of the first r columns and of the middle columns are the identity entries; H-unitarity forces the remaining lower entries in reverse paired rows by induction on the first r columns. Conversely the level-triangular identity conditions imply these defining column conditions. Differentiating gives the Lie conditions, and exponentiating gives the converse.

Let Xi=P^-1 D P, and A be the sum of the matrix units mapping each e_a to its successor (including z_0). Xi is H-selfadjoint. R=Xi-A-H A*H has zero columns with index <r+k by the column identities above. H-selfadjointness gives zero rows with index >r+k. Hence tr(RY)=0 by strict level triangularity. Cyclicity and the H-skew-adjoint identity give tr(H A*H Y)=-conj(tr(AY)). Each character entry is of level difference one and therefore unchanged in exp(Y), since every term Y^m, m>=2, increases level by at least two. Consequently the source character with cBase=-2it satisfies exactly

$$
\psi_t(\exp Y)=\exp\bigl(t\,\mathrm{tr}(D PYP^{-1})\bigr).
$$

This is a unit phase. The sign is fixed by i Re(-2it ell)=t(ell-conj ell). In particular the conjugate character cancels, rather than doubles, the leading coefficient oscillation.

## 3. Haar coordinates and the uniform majorant

The strict level filtration makes the matrix algebra nilpotent. The polynomial exponential and logarithm are inverse, and the H-adjoint reverses products, so the logarithm of an H-unitary unipotent element is H-skew-adjoint. In real Lie coordinates E, multiplication by a fixed element has polynomial coordinate map Y -> log(s exp Y), with polynomial inverse. Modulo each successive filtration level it is a translation plus a triangular shear depending only on preceding levels. Indeed every mixed monomial involving an increment in a given filtration layer and at least one further factor raises its layer. Its derivative has identity on the successive graded quotients; its determinant is one. Change of variables therefore makes exp-pushforward of Lebesgue measure a left Haar measure. The realification uses the Frobenius Euclidean norm. These arguments reconstruct the finite-polynomial mechanism of ExpChart, NChart and b4. For r=0 the nilpotent space is zero-dimensional, with its unit point mass.

The finite log series implies ||Y||_F <= C ||exp Y-I||_F (1+||exp Y-I||_F)^m with fixed C,m. Put g=P exp(Y)P^-1=k_0 exp X in the source polar decomposition. Since tr(g)=n and k_0 is unitary,

$$
\|g-I\|_F^2=\mathrm{tr}(\exp(2X))-n.
$$

X is Hermitian, anticommutes with J and has trace zero. For s=||X||_F<=1 Taylor's formula bounds the right side by C s^2; for s>=1 it is at most n exp(2s). Conjugation by P and its inverse changes the norm by fixed factors. Applying the polynomial log bound in these two regions gives log(1+||Y||_F^2)<=A min(s^2,s) for a fixed positive A. Thus for some a>0 the minimum in the previously reconstructed coefficient decay, min(s^2,s/sqrt(2q_0)), dominates a log(1+||Y||_F^2). Since the cross-sign gap is t/2, the prior decay theorem yields

$$
\|\Psi_t(P\exp(Y)P^{-1})\|
\le (1+\|Y\|_F^2)^{-\gamma t},\qquad \gamma=a/16>0.
$$

This is the actual role of b5. No t-dependent constant is hidden in this estimate. The sufficient large-gap threshold from #672 holds for all sufficiently large t, since n and the signature are fixed. The normalized regular L2 datum of #665, #670 and #672 provides a unit smooth highest-weight vector w_t with the Casimir and coefficient required by link. This does not assume existence of a Bessel functional.

## 4. Uniform infinitesimal estimates and phase cancellation

Write E_ab for the complexified infinitesimal action and normalize w=w_t. The signed adjoint identity of the preceding Casimir reconstruction gives, for a<b, compact lowering norm squared Lambda_a-Lambda_b (compact raising kills w), and for noncompact roots

$$
\|E_{ab}w\|^2-\|E_{ba}w\|^2=\Lambda_a-\Lambda_b.
$$

The full signed Casimir identity, with scalar ||lambda_t||^2-||rho||^2, then gives

$$
2\sum_{a<b,\ \epsilon_a\ne\epsilon_b}\|E_{ba}w\|^2
=\|\rho\|^2-\|\rho_N-\rho_C\|^2.
$$

This follows by summing the compact norm differences and the noncompact signed pair sums, then substituting Lambda=lambda+rho_N-rho_C. In particular every noncompact lowering norm is uniformly bounded, whereas noncompact raising norms are O(sqrt(t)). The compact lowerings between equal d entries are uniformly bounded; the others are O(sqrt(t)). Diagonal action minus t d_a is fixed. Thus for phi_t(M)=d sigma_t(M)w and ell(M)=tr(DM), the centered bound is ||phi_t(M)-t ell(M)w|| <= C sqrt(t)||M||_F. All constants depend on the fixed family, not t.

Decompose M=PYP^-1 into M_l (equal-d compact entries, including diagonal), M_+ (compact upper entries with unequal d and noncompact lower entries) and M_- (remaining entries). For st(M)=JM*J the preceding bounds give ||phi_t(M_+)||, ||phi_t(st(M_-))||, and ||phi_t(M_l)-t ell(M)w|| all O(1) for fixed M. Also ell(M) is purely imaginary and ell(st Z)=conj(ell(Z)).

Let U_t(s)=<w,sigma_t(exp(sM/sqrt(t)))w>, 0<=s<=1, with inner product linear in the second slot. Its derivative is t^(-1/2)<w,sigma_t(exp(sM/sqrt(t)))phi_t(M)>. Move the M_- term to the first slot using the signed adjoint and covariance:

$$
\langle w,\sigma_t(g)\phi_t(M_-)\rangle
=\langle\phi_t(\mathrm{st}(\mathrm{Ad}_g M_-)),\sigma_t(g)w\rangle.
$$

The adjoint expansion is M_-+s[M,M_-]/sqrt(t)+O(t^-1), uniformly for 0<=s<=1. Apply the centered estimate to the difference, the O(1) bound to st(M_-), and conjugate the scalar when moving out of the first slot. The centered error after division by sqrt(t) is O(t^-1/2), as is the scalar Taylor remainder t times O(t^-1) divided by sqrt(t). The M_l and M_+ errors have the same bound. Consequently

$$
U_t'(s)=(\sqrt t\,\ell(M)+s\,b(M))U_t(s)+O(t^{-1/2}),
\qquad b(M)=\ell([M,M_-]).
$$

With U_t(0)=1, multiplication by the integrating factor exp(-s sqrt(t) ell(M)-s^2 b(M)/2) and integration on [0,1] show that U_t(1) exp(-sqrt(t)ell(M)) differs from exp(b(M)/2) by O(t^-1/2). The factor from b is bounded for each fixed M, and the leading phase has modulus one. This is the one-parameter ODE mechanism, with the source quadratic form qForm=-b.

## 5. Nonzero Gaussian limit and compact projection

Define f_t(Y)=<w_t,Psi_t(P exp(Y) P^-1)w_t> conj(psi_t(exp Y)), using the compact lowest-type vector in Psi_t and its isometric image in the regular datum interchangeably. Sections 2 and 4 give

$$
f_t(Y/\sqrt t)\longrightarrow \exp(-B(Y,Y)),\qquad
B(Y,Y)=qForm(PYP^{-1})/2 .
$$

Here B is the complex-valued real bilinear form obtained by polarizing the quadratic expression. Choose T with 2 gamma T>dim E. For t>=T, (1+x/t)^t is nondecreasing for x>=0 (differentiate its logarithm). The uniform majorant from section 3 gives

$$
|f_t(Y/\sqrt t)|\le (1+\|Y\|_F^2/T)^{-\gamma T}.
$$

This is integrable by radial shells. For Y!=0 the right side is strictly below one. Taking the pointwise limit forces Re B(Y,Y)>0. Hence the real part of the symmetrized quadratic form is positive definite, not merely semidefinite. Whiten the real part by its positive square root and orthogonally diagonalize the resulting real symmetric imaginary part. The Gaussian integral becomes a positive Jacobian factor times a product of one-dimensional integrals of exp(-(1+ic_j)x^2). Each equals sqrt(pi)/(1+ic_j)^(1/2), by the real Gaussian integral and holomorphic continuation in the right half-plane (dominated on compact subsets). The product is nonzero. In dimension zero it is the empty product one.

Dominated convergence and change of scale now give

$$
t^{\dim E/2}\int_E f_t(Y)\,dY
\longrightarrow\int_E e^{-B(Y,Y)}\,dY\ne0.
$$

Each original integral is absolutely convergent for large t. It follows that the unscaled integral is nonzero for every sufficiently large integer t; the proof does not supply a numerical threshold.

To connect this scalar to BesselNZ, use the compact subgroup U(k) fixing the Witt data and z_0, and normalize its Haar measure to probability. The Cayley matrix sends it to the first k compact coordinates. The cyclic span of the compact highest-weight vector under this U(k) is the irreducible compact type of weight u_i-(k-1-2i)/2 by highest-weight uniqueness; identify it isometrically with the specified representation pi, taking a unit xi to w_t. The unipotent character has nonzero parameters c_a=-2it (vacuously when r=0). The source base point z_0 satisfies the Wb and Tz conditions, with Tz=1. For the vector integral aaFun at x_0=x=I with v_1=v_2=w_t, the integrand is absolutely integrable: the compact representation is isometric, the character has modulus one, and the coefficient is dominated by the integrable majorant of section 3. Compact Schur orthogonality, applied to the projection of Psi_t(P m P^-1)w_t onto the cyclic U(k)-type, gives the exact identity

$$
\langle \xi,\mathrm{aaFun}(w_t,w_t,\xi;I,I)\rangle
=\frac{1}{\dim V_\pi}\int_E f_t(Y)\,dY .
$$

Indeed integrating <w_t,tau(h)a> pi(h)^-1 xi over h yields the scalar <w_t,a>/dim V_pi after pairing with xi, by compact matrix coefficient orthogonality. Fubini is justified by the same majorant. The right side is nonzero eventually. This reconstructs the Gaussian seed of Base.stepIBase, not just a nonzero limiting function. It supplies actual admissible existential data for BesselNZ.

## 6. Interlacing walk (conditional on analytic unit shifts)

Suppose the source StepDown and StepUp implications hold: a unit coordinate shift preserves BesselNZ when strict order, the lattice and the cross-sign gap h hold at both endpoints, and no compact parameter u_l equals the midpoint of the shift. Assume the target LowGaps b_(j+1)-b_j>=h>0.

First raise the coordinates -b_j-jt to -b_j, one at a time in order j=1,...,2r+1. Each preceding tail coordinate has already reached its target, each succeeding tail coordinate is still below its target. The preceding coordinate for j=1 is u_(k-1)-1/2>=-b_0. Thus adjacent tail gaps remain >=h and the entire vector is strictly decreasing; every opposite-sign pair spans at least one such adjacent gap. Each shift is on the lattice. Before an upward step the midpoint is at most -b_j-1/2, strictly below u_(k-1), so it avoids all u_l.

Next lower coordinates i=k-1,...,0 from u_i-1/2 to the target coordinate lambda_i, by integer steps. Interlacing and half-integrality make the upper endpoint >= the target. Earlier coordinates remain u_l-1/2; later coordinates have reached their targets. Consequently strict order is preserved. The last positive position always stays >=-b_0, preserving the gap to -b_1; all other tail gaps are fixed. Before a downward step the coordinate y is in [lambda_i+1,u_i-1/2]. Its midpoint y-1/2 is strictly below all u_l with l<=i, and strictly above all u_l with l>i (the latter by interlacing with lambda_i). The midpoint avoids resonance. This gives the stated walk by finite induction, with no uniform bound on the number of steps required. The analytic implications StepUp and StepDown are not consequences of this combinatorial argument. The source proofs use evalP/evalM, Capelli eigenvalue identities, quotP/quotM and finStep; these are the next reconstruction obligation.

## 7. Transport and the operator-valued conclusion (conditional)

The source first transports existential BesselNZ to BesselAll. Here are the exact additional requirements and the mechanism. A change of Cayley matrix from P_0 to P with Q=P_0^-1 P in the original unitary group is absorbed by right shifts of x_0 and x by Q. Compact type uniqueness supplies a unitary intertwiner of the lowest-type representations, intertwining PsiM by its compact averaging formula and the highest-weight projection; the integer mu is fixed by lambda. TransportGeo.conj_data supplies a conjugator a for the two admissible geometric data, conjugating both subgroups and the character, together with the compact-frame intertwiner. Transport of Haar measures changes them by strictly positive scalar factors. Therefore changing the data and translating the two group arguments on the left by a changes the vector integral by a positive scalar and an isometric intertwiner, preserving its nonzero value. This argument retains TransportGeo.conj_data as a geometric premise.

For fixed data, the integral as a function of its two coefficient vectors is sesquilinear, provided the integrability required by TransportInt is established. The source IntS bound concerns the shifted subgroup product, not just the unshifted nilpotent chart of section 3. Its integrability exponent is bS=2rn^2. The coefficient-decay exponent a=h/(8 sqrt(2q_0)) exceeds bS under hNeed. Conjugation by a fixed Cayley matrix changes the norm by fixed factors; the character and compact inverse action are isometric. This reduces the integrability of the transported coefficient to IntS using the empty derivative word in DecDeriv. The shifted subgroup bound and the full derivative estimates used in the unit-shift proof are not proved here.

If for one nonzero lowest-type vector v all diagonal integrals vanished at every pair of shifts, covariance under the compact group would make all mixed integrals with coefficient vectors in the two compact orbits of v vanish, since the independent shifts absorb those compact actions. Each orbit spans the irreducible lowest type. Sesquilinearity would force all mixed integrals to vanish, contradicting the transported existential witness. This gives BesselAll, conditional on the premises just stated and the target BesselNZ.

The final BesselNVG proof uses the actual/reference coefficient comparison (SigZero, CayleyIndep and dsUniv in the source). The preceding admitted normalized coefficient reconstruction provides the relevant lowest-type comparison in its sufficient large-gap range. In the source the actual diagonal coefficient is a nonzero scalar multiple of a PsiM coefficient. A witness of BesselAll therefore gives a nonzero vector integral for the actual coefficient. This step requires the actual/reference comparison in the relevant parameter range; it is not a consequence of asymptotic nonvanishing alone.

The terminal TopClm.integral_ne_zero_of_apply implication is elementary but important. Write the operator integrand as s(p)A(p), where A(p)=pi(h^-1) is an isometry almost everywhere and is strongly measurable in finite dimension. Suppose the vector integral applied to xi is nonzero. Then xi!=0 and the vector integrand is integrable (in Lean's totalized Bochner convention a nonintegrable function has zero integral). Since

$$
s(p)=\frac{\langle A(p)\xi,s(p)A(p)\xi\rangle}{\|\xi\|^2},
$$

the scalar s is measurable almost everywhere, and ||s(p)A(p)|| <= ||s(p)A(p)xi||/||xi||. The operator integrand is therefore integrable. Evaluation at xi is a continuous linear map commuting with the Bochner integral. The operator integral cannot be zero, because its evaluation at xi is nonzero. This proves the last operator lift, conditional on obtaining the actual vector witness.

## 8. Disposition and next boundary

Established here: the affine weight family, phase-matching Cayley construction, polynomial nilpotent Haar chart, uniform majorant, signed-Casimir infinitesimal bounds, phase-corrected Gaussian limit, nonzero eventual integral, compact projection to the asymptotic BesselNZ seed, and the nonresonant interlacing walk and terminal lift under their explicit premises.

Not established here: the analytic Capelli shift implications evalM/evalP -> eigenvalue selection -> quotM/quotP -> finStep, the shifted subgroup integrability IntS, full DecDeriv used for shift derivatives, the geometric conjugacy TransportGeo.conj_data, and any additional range obligations of the actual/reference comparison beyond the sufficient gap previously reconstructed. Hence the actual target TopClosed.besselNVG remains open in the conventional reconstruction. This is not a claim about the correctness of the supplied Lean theorem.

Next boundary: RH_A26_BESSEL_CAPELLI_SHIFTS_AND_SUBGROUP_INTEGRABILITY_OPEN. Start with the exact evalM/evalP nonresonance mechanism and its period integration by parts; then the Capelli character selection and quotient construction, retaining the necessary analytic estimates. Do not rerun the completed Lemma K replay or coefficient reconstruction. The source manifest binds all 42 read files to original archive bytes.

Evidence: source captures 790439397a11415d9be44cbe2a09df28 (closure), e04d02444de742d08ef5b58b915a21f6 (nv route), ae667ff3f22847848fad97d5113fba08 (assembly), 3cbbf03666d040ddb7a802ee7619e19a (B6 and estimates), d66e5d7561e2442ab6f424c8e4b5ebee (Cayley frame), 4df66410d4e84f48b0054920a220de7e (trace and chart), 4f4b76cb2a994967b6a067fe43bdd0cf (NChart, StepDown and operator lift), 3353d2ba5c774ea38bd65ea666aca8ea (StepUp). Initial broad source search timed out; recovered by targeted source reads. Source identity check capture d14a0b5d664d4d1f8fd04b10e51a9d9a.
