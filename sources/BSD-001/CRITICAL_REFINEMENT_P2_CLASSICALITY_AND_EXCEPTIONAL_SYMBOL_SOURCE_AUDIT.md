# BSD literal-p=2 critical-refinement source interface audit

Status: bounded source reconnaissance; no BSD claim, no integral Kato comparison.
Depends on MATHSOLVE #1396, protected #1403 merge 2ca76148dee96081c916e0e239fdf36220632bc0.
Source checkpoint 2026-12-03; all digests SHA-256 of retrieved PDF bytes.

| Source | Location | SHA-256 |
|---|---|---|
| Bellaïche–Dimitrov, On the eigencurve at classical weight one points | https://arxiv.org/pdf/1301.0712v2 | 03b142852499b21378455bd41da29b05e63528108db91867e8b776da1ec3271a |
| Coleman, Classical and overconvergent modular forms of higher level | https://www.numdam.org/item/JTNB_1997__9_2_395_0.pdf | c5e7a6eb9a6d78c826ab422cf748f08eb17e51eef646f56e8fba3c70fc28c88b |
| Howe, Slope classicality via completed cohomology | https://arxiv.org/pdf/2111.15576v1 | 7ef1b46e10256027c0835f79b6609e25f0fb1d6943546bf60d529ebb41dc1c54 |
| Colmez–Wang, La conjecture principale ... (author PDF KE.pdf; use actual document heading rather than inferring edition from filename) | https://webusers.imj-prg.fr/~pierre.colmez/KE.pdf | 2e8ca214f3682dc54b3563b7527e4c3de953a858b12b1db9beffa21e1623693e |

## 1. Geometric input and strict slope bound

Bellaïche–Dimitrov §5, printed p.15: reduced tame-level eigencurve, weight morphism flat and locally finite, invertible analytic U_p, analytic away-level T_l, continuous pseudocharacter with Frobenius traces T_l. Intro fixes an arbitrary prime. These structural statements, not their weight-one smoothness theorem or ordinary-local Proposition 5.1, are relevant to the critical refinement of the weight-two point. Finite local charts and a normalized branch dominating a weight neighborhood are the intended use. No assertion that the branch is étale at the selected point, or that a weight parameter itself is its local parameter.

Coleman 1996 introductory prime restriction must not be silently ignored. The 1997 higher-level paper states its classicality result in general level setting. For a direct independent source use Howe Theorem 1, arXiv v1 printed p.2: for integral t != 0 the restriction in degree zero is an isomorphism in slope < |t| at weight 1+t, at level X_1(p^n) with sufficiently small tame compact open. The proof bounds the double coset operator by p^{-|t|} using unitarity and applies for p=2; no odd-prime restriction. For the proposed weights k_j=2+2^j (j>=2), the desired slope 1 satisfies 1<k_j-1. Must match the precise U_2 normalization in Howe §2, small-tame-level condition (or justify changing level and descending), trivial finite character, and the same eigencurve chart. This source input is an available strict classicality theorem, not evidence that all those chart/level identifications have been effected.

Conditional deduction on the correctly matched branch: a critical ordinary weight-two refinement has v_2(U_2)=1. Shrinking its normalized branch fixes this valuation. Finite dominant weight map gives points above approaching high even weights, with the selected trivial finite character. At sufficiently high weights a 2-new form of trivial character and level exponent one has slope (k-2)/2, not 1; subject to verification of the classical newform/level convention the forms are 2-old and their local crystalline Frobenius slopes are 1,k-2. A crystalline reducible rank-two representation with Hodge weights 0,k-1 would have a crystalline rank-one subobject with Newton slope equal to one of its Hodge weights. Neither 1 nor k-2 is 0 or k-1. Hence the desired characteristic-zero local irreducibility on those points. This is a conditional argument; the local level and Newton/Hodge comparison sources must still be pinned and matched. It does not apply at weight two.

## 2. Exceptional local symbol interface

CW §3.1.1 and §3.3, Remark 3.3: distinguish Hecke-linear dual and coefficient-linear topological dual. In the exceptional residual shape the source provides an injection in the dual sheaf direction with finite-type discrepancy, not a general inverse. Specialization at a non-pathological point is described separately; the generic-fiber statement cannot be interpreted as integral base change at arbitrary quotients. At p=2 the mod-p cyclotomic character is trivial. For our nonscalar reducible local controls this exceptional case cannot be bypassed by appealing to non-exceptional isomorphisms. The previously audited CW Theorem 10.1 literal-two nonscalar/reducible case and Theorem 13.11 integral factorization remain the narrower admitted inputs. Chapter 15 explicitly assumes p != 2; neither its entire interpolation theorem nor its denominator-removal argument is imported.

CW Proposition 2.2, §15.2 (printed pp.147–148): one-way restriction of a diagonal-invariant functional into D^{psi=1} is enough for a local class. CURVE-11 isolates the abstract equivariant implication. Need naturality of the actual injection, restriction, and Tate/dual conventions across the concrete coefficient ring A and the same characteristic-zero irreducible points; compare CW Remark 3.3(iii),(iv) and Theorem 14.18 direct case, rather than assuming the full family result. CW Remark 14.2 and Corollary 14.4 describe the determinant-character twist and diagonal relation. Record the exact tame vector and local normalization; these are not proved merely by the abstract one-way argument.

## 3. Formal integral twist (candidate supporting calculation, not source theorem)

For a continuous character eta: Gamma -> O^times, Gamma=Z_2^times, define theta_eta([g])=eta(g)^{-1}[g] on the completed group ring O[[Gamma]]. The inverse is theta_{eta^{-1}}. If the diagonal G action on a tensor with V uses [g] and the source representation has additional eta(g), theta_eta on the group-ring factor cancels the twist: eta(g) theta_eta([g])=[g]. In an inverse-Gamma convention reverse the sign of the exponent. This integral identity treats the entire Gamma, including its order-two factor; a character odd on -1 swaps rational sign factors rather than requiring an integral sign projector. It provides a formal candidate for avoiding a determinant square-root coordinate. To transport the actual CW symbol, match reciprocity, action, T-linear/continuous dual and tame-level convention to Remark 14.2 before asserting a comparison.

## Disposition

Source reconnaissance supports the strict classicality input at literal 2 and the structural eigencurve input; the concrete normalization and level comparison, exceptional local-family specialization, and integral height-one (2) comparison remain open. No BSD proof, primitive Kato class, full rational family theorem or MATHCERT certification. Next exact boundary: MISSING_P2_CRITICAL_REFINEMENT_ACTUAL_HECKE_AND_EXCEPTIONAL_SYMBOL_SPECIALIZATION. Do not promote merely conditional interfaces.
