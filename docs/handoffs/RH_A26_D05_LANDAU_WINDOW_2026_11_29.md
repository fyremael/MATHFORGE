# RH-A26: conditional reconstruction of the final Landau window criterion

Scope: MATHFORGE #577, D05/D06 analytic comprehension. Original November 20 archive SHA256 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc. Source manifest reconciles 28 inspected files to exact original archive members. No proof promotion, independent kernel attestation or change to active SSD replay.

## Actual target and exponent

CharFamily defines the ramp S_chi(y)=sum_{n<=y} Lambda(n) chi(n) (y/n-1), Lambda von Mangoldt. For nonprincipal chi, G_chi=S_chi+y L'_chi(1)/L_chi(1); at modulus one, G=S-y log y+(1+EulerGamma)y. Gm is the weighted sum of real parts for a fixed finite family with strictly positive weights, principal only at modulus one. It is signed, not an absolute error. LevelFamily identifies the actual level quantity with such a family. PrimitiveCosets/Imports proves FormB via zeroFree_of_rpow_window. For 0<theta<1 and fixed delta>0, every lower threshold must admit a Y above it with Gm(y)<=C y^theta throughout [Y,Y^(1+delta)]. No density of windows, global bound, positivity of Gm or absolute-value bound is needed.

TopWin.level_of_tiedWin receives uniform eD,eL, an epsilon range, and for each epsilon a family with arbitrarily large windows and tied estimates. ChebyshevInequalityOnWindows and core_gm supply Gm(x)<=x^(1/2+(eD+eL+7)epsilon) on sufficiently large windows. Given a proposed zero with real part beta>1/2, put h=min(beta-1/2,1/2)/2 and theta=1/2+h. Choose epsilon=min(epsilon1/2,h/(|eD+eL+7|+1)). Then 0<epsilon<epsilon1 and (eD+eL+7)epsilon<=h, theta<beta and theta<1. Restrict to x>=1. FormB excludes that zero. The fixed exponents precede the epsilon choice; allowing them to depend arbitrarily on epsilon would invalidate the deduction. The actual headline uses la=3/2, delta=1/2 and Level.cyc psi containing psi.

## From prime powers to genuine poles

For Re(s)>1, integrate each ramp term: integral_n^infinity (y/n-1)y^(-s-1)dy=n^(-s)/(s(s-1)). Absolute convergence follows from Lambda(n)<=log n and |chi(n)|<=1. The Euler-product logarithmic derivative gives sum Lambda(n)chi(n)n^(-s)=-L'/L(s). For nonprincipal chi the Mellin transform is -(L'/L(s)-s L'/L(1)/L(1))/(s(s-1)). For zeta the correction transforms as -1/(s-1)^2+(1+EulerGamma)/(s-1); equivalently let f(s)=(s-1)zeta(s), f(1)=1, and use -(f'/f(s)-s f'/f(1)+(1-s))/(s(s-1)). Both extend regularly at s=1 because their numerators vanish there. If L has a zero of multiplicity m at rho (not 0 or 1), factor f(s)=(s-rho)^m h(s) locally with h nonzero; f'/f=m/(s-rho)+h'/h. The resulting residue is -m/[rho(rho-1)].

Writing u=log y and g(u)=Gm(exp u), Phi is the Laplace transform for Re(s)>2. Real parts are implemented by averaging each character and its inverse using conjugation; at a shared zero the residue is -S/[rho(rho-1)], S=sum a_i(m_i+m'_i)/2>0. Hence shared poles cannot cancel; at a real zero 0<rho<1 the residue is positive real. Classical nonvanishing for Re(s)>=1 and analyticity/isolated zeros of the nonprincipal L-functions and pole-removed zeta are explicit analytic inputs. The growth bound |g(u)|<=C0 exp(2u) follows from finite ramp sum (sum log n/n <= O(log^2 y)) and linear/log corrections. This reconstructs poleData using standard analytic facts, not every formal dependency of those facts.

## Localize derivatives on an entire window

Define A_k(z)=(-1)^k Phi^(k)(z)/k!. Differentiation under the integral is justified on Re(z)>2 by exponential domination on compact neighborhoods. Thus A_k(sigma+i gamma)=integral_0^infinity g(u)w(u)exp(-i gamma u)du, w=u^k exp(-sigma u)/k!>=0. A power-bound window gives R(u)=|C| exp(theta u)>=g(u), R>=0, on [U,(1+delta)U], U=log Y. Its weighted mass integral R exp(-theta u)=|C|delta U <= exp(eta U) for every eta>0 at sufficiently large U. More generally this is exactly WindowHypU.

The signed inequality is |A_k(sigma+i gamma)|+Re A_k(sigma) <= integral (|g|+g)w. On the window |g|+g=2 max(g,0)<=2R. By the exponential series, w<=exp(-theta u)/(sigma-theta)^k. Outside, (|g|+g)w<=2C0 u^k exp(-(sigma-2)u)/k!. No unjustified absolute bound on g is used.

Let l=2+6/delta, M=l(1+delta), sigma=M(2+l), k=ceil((1+delta/2)sigma U), U>=1. Then k>=U. Put a=sigma-2-l>0, b=sigma-2+l>0. Multiplication by exp(l(u-V)) on u>V and exp(l(U-u)) on u<U, V=(1+delta)U, and the Gamma integral give tail <=exp(-l V)/a^(k+1)+exp(l U)/b^(k+1). The inequalities log(sigma/a)<=(sigma-a)/a and its b analogue give a bound K/sigma^k with K=exp(1)/a+1/b: indeed (1+delta/2)sigma=M(M-1), (sigma-a)/a=1/(M-1), and -l V+k/(M-1)<=1. Also (1+delta/2)(l-2)=l+1 and l b<=(l+1)sigma imply l U-k(l-2)/b<=0. These are the exact source constants. 4000 rational controls checked algebra and ceiling losses; not a substitute for universal proof.

Hence for all gamma, for every eta>0 and arbitrarily large U, some integer k>=U satisfies |A_k(sigma+i gamma)|+Re A_k(sigma)<=K' exp(eta U)/(sigma-theta)^k, K'=2+2C0 K. Sigma,K' do not depend on U,k,gamma or eta.

## The pole contradicts the derivative bound

Let E=sigma-theta. Suppose a pole has real part>theta. All poles are isolated and lie to the left of sigma (Laplace holomorphy on Re>2). Every closed disk compactly contained in Re>0 contains finitely many poles. At the real center sigma take nearest pole distance D capped at E (D=E if the closed disk contains none).

Case A: some pole has horizontal distance sigma-Re(rho1)<D. Move the center vertically to near Im(rho1). In a sufficiently small interval of center heights, only finitely many competing poles can lie within distance D (use a slightly enlarged compact disk within Re>0). For distinct poles, squared-distance equality holds at at most one height unless imaginary parts agree; in the latter case distinct real parts strictly left of sigma imply unequal distances. Avoid the finite exceptional heights. There is a unique closest pole rho at distance d<D. Choose r>d with r<=D and no other pole inside the shifted disk. Take d<e<r. The real disk of radius D is pole-free. Subtract c/(s-rho) on the shifted disk and remove the singularity. Cauchy's estimate on radius e gives |A_k(z)-c/(z-rho)^(k+1)|<=M1/e^k and |A_k(sigma)|<=M2/e^k. Thus |A_k(z)|+Re A_k(sigma)>=(|c|/d)/d^k-(M1+M2)/e^k.

Case B: no pole has horizontal distance<D. Since an offending pole exists, D<E and the minimum is attained. A nearest pole to real sigma must be exactly beta=sigma-D real: squared distance equals D^2 and horizontal distance is at least D. It is unique. Choose r>D, r<=E excluding all others. Residue c is positive real. Subtract the pole and use Cauchy on D<e<r to obtain Re A_k(sigma)>=(c/D)/D^k-M1/e^k. The norm term is nonnegative. This is why positivity of the real-axis residue matters.

Both cases imply c0/d^k<=M0/e^k+K' exp(eta U)/E^k, c0>0, 0<d<e<=E. Multiply by d^k and select eta=log(e/d)/2>0. Since k>=U, both right terms tend to zero as U grows along available windows: (d/e)^k<=exp(-2eta U), exp(eta U)(d/E)^k<=exp(-eta U). Contradiction. This proves the conditional abstract Landau window theorem, not the existence of its arithmetic window.

## Remaining boundary

Exact upstream next target: PrimitiveCosets/CoreGm.core_gm, Deduction.ch_core and ch_top on the actual tied host, GmAEq, SigALe and derivation of CoreAtH from ChainTied. Then reconstruct FamilyClassConnected as actually defined (existential families with uniform constants, not topological connectedness alone), and the theta/Green/definite-side constructions furnishing it. No claim Lemma K alone supplies the required prime-power bound. No local Lean replay of this analytic closure or certification.

Source-match and rational-control receipt ed25baae511c4fe0b5dfb8a055254946; source manifest SHA256 f46e1588d836c68586354030176990318bbfb96a75bfeed3aae02526f81227db. Prior reads 76b0c4664e5b465389ffdab5d4d7f8fd, b4cdfff6fb274ef8b5e8a4d43c7bb0cd, 72c3ebebafbd4b46ad497b75e8631798, b0a9e20bfedd49ca80cdc8bd68b9884e, 3d1edea3ac0a4c0b96a7d72e79982e47.
