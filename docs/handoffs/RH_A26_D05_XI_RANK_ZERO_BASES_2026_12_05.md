# RH-A26 D05: rank-zero flag-minor integrability by compact averaging

2026-12-05. Conventional source-bound reconstruction of AStepBase and BStepBase, successor to #696. Not an independent replay, multiplicity-one closure, or certification. The rank-zero parameter is r=0, with k>=1; this is not an assertion that the whole group is compact. Retain the actual source InductiveHeisenbergInputs Haar hypotheses, specifically GNIntSharp and NBase. We give a shorter proof of the A base than the source's explicit U0 angular kernel estimates. AStepSucc, BStepSucc, FormulaF, the one-step Haar/determinant identities and IntFormula/IntNormB are not discharged here.

## Exact source contract

Original archive SHA256 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc. Four original extracted files match the previously archive-matched #696 identities (fresh hash capture fec75f0b1ca14698b7e8d12619e1b19a). Paths relative to src/ReciprocityTheory/ReductiveGroups/DiscreteSeries/TailIntegrals/:

| File | SHA256 | Statement |
| --- | --- | --- |
| InductiveHeisenbergInputs.lean | 64ed42e2ec4d59698a268b89e07b98db579f43e6426a6974a068c0ee8ed75629 | AAt, BAt, SAdm, JInt, IInt, phiV, phiV', s0, AStepBase, BStepBase |
| MeasurableHaarKernelTriple.lean | 3ae53a65810dce0cf4968c0ed73c3eee362fa5b8cbebe90005df81e942fee069 | aStepBase_of |
| BStepSuccOf.lean | 3b89d0a0a0cf53406558e3a0b26029698bd1623a19481eb710171bca4c988956 | bStepBase_of, bStepSucc_of |
| XiExistsOfIn.lean | 3f0631f2dca555ad143162207205672f209399416825815c476fb9eb107057a3 | xiExists_of_in |

At r=0 the Hermitian form Hpk is diag(1,...,1,-1) on complex dimension k+1. Write H for this diagonal form. The actual source phiV(0) is (e_1+e_last)/sqrt(2), and phiV'(0)=v=(e_1-e_last)/sqrt(2). The sole minor D_0(g) has absolute value |v* H g v| (the source herm convention may conjugate this expression). The sole admissible exponent satisfies k-1/10<=s<k, in particular s>0. AAt asks finiteness of

$$
J=\int_{U(k,1)} gN(g)^{-A}|v^*Hgv|^{-s}\,d\mu_G(g)
$$

for every source Haar measure and A>=AB(k,0). The gN is the source Frobenius norm. The source hypothesis GNIntSharp supplies finiteness of the integral of gN(g)^(-A) at this very A; we do not strengthen the decay exponent. The source AStepBase proof invokes TBoth and a U0 double average. The following direct compact double average uses the same underlying mechanism without the extra flag-translation step.

## 1. Compact angular singularity

Let Z denote the first coordinate of a uniformly distributed complex unit vector in C^k. For k=1 it is uniform on the unit circle. For k>=2, its density on the unit disk is (k-1)/pi times (1-|z|^2)^(k-2): divide independent standard complex Gaussian coordinates by their Euclidean norm, so the coordinate squared moduli before normalization are independent exponential variables and |Z|^2 has Beta(1,k-1) density; the phase is uniform. This uses only normalized Haar on U(k), not a choice of normalization for mu_G.

For 0<s<k, define

$$
C_{k,s}=\sup_{0\le t\le1}\mathbb E|1-tZ|^{-s}.
$$

This is finite. For t<=1/2 the integrand is at most 2^s. Otherwise, because Re(1-Z)>=0, the norm of (1-t)+t(1-Z) is at least t|1-Z|. Hence it suffices to integrate |1-Z|^(-s). In the circle case |1-exp(i theta)|=2|sin(theta/2)|, giving local integrability for s<1. In the disk case 1-|z|^2 <=2|1-z|, so near z=1 the density times the singularity is bounded by a constant times |1-z|^(k-2-s). Polar area measure gives radial integral int_0^1 rho^(k-1-s) d rho, finite exactly in the needed range. Away from 1 no singularity occurs. This explicitly handles k=1 separately; a disk density with negative exponent must not be substituted in that case.

## 2. Two independent compact averages control the group minor uniformly

Take the compact subgroup L=diag(U(k),1) with probability Haar. For an arbitrary nonzero isotropic vector w=(w_+,w_-) let R=|w_-|=||w_+||>0. For l in L the first positive coordinate of l w is distributed as R Z. Consequently

$$
\int_L |v^*Hlw|^{-s}dl
=2^{s/2}R^{-s}\mathbb E|1-Z|^{-s}
\le 2^{s/2}R^{-s}C_{k,s}.
$$

A single left average is not uniformly bounded in g: a Lorentz boost can contract v. Use the right compact average to control R rather than paying for the contraction in the noncompact norm weight.

Write the last row of g as (a,d), with a a complex row of length k. From g H g*=H, |d|^2-||a||^2=1, so |d|>=1 and t=||a||/|d|<1. For independent l' in L, the vector w=g l' v is nonzero isotropic and its last coordinate is (a U e_1-d)/sqrt(2). By rotational invariance,

$$
\int_L |(gl'v)_-|^{-s}dl'
=2^{s/2}|d|^{-s}\mathbb E|1-tZ|^{-s}
\le 2^{s/2} C_{k,s}.
$$

The case a=0 gives t=0 and the same bound. Combining the averages by Tonelli yields

$$
\int_L\int_L |v^*H l g l'v|^{-s}dl\,dl'
\le 2^s C_{k,s}^2.
$$

The inverse powers are nonnegative extended-valued functions, with infinity allowed at a zero minor. The integral argument bounds their total contribution rather than declaring those zeros absent.

The source Frobenius norm is unchanged by both l and l'. Haar on the group is invariant under left translation and under right multiplication by elements of L: the modular function restricted to a compact subgroup is trivial. Thus Tonelli and change of variables give exactly

$$
J=\int_G gN(g)^{-A}
  \int_L\int_L |v^*H l g l'v|^{-s}dl\,dl'\,d\mu_G(g)
\le 2^s C_{k,s}^2\int_G gN(g)^{-A}d\mu_G(g)<\infty.
$$

Probability Haar avoids any extra scalar. This proves the conventional rank-zero AAt statement under the same source GNIntSharp hypothesis. No claim that the original Lean tactic proof has been replayed or that GNIntSharp at every rank has been established anew.

## 3. BStepBase and what the induction still needs

At r=0 the source NBase states Nset(k,0)={I}. The specified Haar measure is supported on this compact singleton and finite there. The Gram prefix is the unit vector phiV(0), so Del=1 at I. The remaining real-valued factor (1+|lam(I)|)^(-delta) is finite (indeed at most one for positive delta). Hence IInt is finite for every source s,z,delta>0; choose eS=1 as the source does. This gives BStepBase under NBase, without a decay estimate.

The two bases fit exactly XiExistsOfIn via XiExists2. In the successors the source requires the concrete determinant formula FormulaF, its measure-preserving coordinate map, the one-step Haar chart and the inner-bound geometric argument. These are not consequences of compact averaging at r=0.

The next finite action is to reconstruct FormulaF at the actual Heisenberg flag coordinates (DelFormula.lean, IndexEmbeddingBijective.lean and their exact dependencies): use a Gram determinant of the actual prefix columns and the unitary coordinate transformation plus shear, keeping the Haar Jacobian. Check the rank and k=1 edge cases, then join to AStepFin and InnerBound. The later arithmetic row, selected-family and global estimates remain open.

**Boundary:** RH_A26_XI_RANK_ZERO_BASES_RECONSTRUCTED_CONDITIONAL_ON_SOURCE_HAAR_INPUTS__SUCCESSOR_FLAG_GEOMETRY_OPEN. No new mathematical certification, no fresh Lean replay, and no independent-system review claimed.
