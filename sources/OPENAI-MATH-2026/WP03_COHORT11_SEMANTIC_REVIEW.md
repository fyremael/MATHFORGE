# WP03 cohort 11: twenty-four-family manuscript-semantic review

Owner: [MATHFORGE #332](https://github.com/grandchallenge/MATHFORGE/issues/332). Upstream openai/math@1581d4cbdd69a0faf34b2089614fe2a814316a6a, tree 45074722c918576d65b4c8be9686c76f508ba696. Protected base eacfc2c9bf5652e9d09755dc88e5069e4be191fb. Scope: selected proposition/model correspondence only; no proof-body adjudication, promotion, or certification.

## Selection and evidence boundary

158 already admitted IDs excluded, plus separate legacy 342. Prior set including 342: 001, 002, 003, 004, 005, 006, 007, 008, 009, 010, 011, 012, 013, 017, 019, 020, 021, 023, 024, 025, 026, 027, 028, 029, 032, 034, 036, 047, 048, 050, 054, 056, 063, 064, 073, 075, 081, 083, 085, 091, 093, 094, 096, 098, 103, 105, 106, 108, 111, 112, 118, 120, 121, 124, 126, 127, 128, 131, 132, 135, 137, 139, 141, 144, 145, 146, 148, 151, 152, 155, 156, 158, 159, 160, 161, 164, 168, 169, 171, 173, 176, 177, 179, 180, 181, 183, 185, 187, 188, 189, 190, 191, 192, 194, 195, 196, 198, 214, 221, 231, 232, 233, 234, 236, 241, 242, 244, 245, 246, 248, 249, 252, 253, 255, 257, 272, 273, 276, 277, 279, 280, 287, 288, 292, 294, 295, 296, 297, 298, 299, 301, 303, 306, 309, 312, 314, 317, 321, 322, 323, 326, 327, 328, 329, 330, 333, 334, 341, 342, 343, 354, 355, 358, 362, 367, 369, 370, 375, 376. 213 nonlegacy families remained; 372 total including 342. No remaining indexed WP02 revision-risk family; three withdrawn source rows have no family IDs. Impact nominations: 030, 109, 193, 304. Ambiguous stratum: first ten remaining numbered-doc families with no source-manifest match, excluding impact nominations, ordered by manuscript count then canonical family ID: 371, 372, 373, 374, 071, 084, 110, 115, 149, 150. Baseline: all 139 remaining families with at most two manuscripts excluding impact and ambiguous strata, ranked by SHA256 of UTF-8 "1581d4cb:WP03-C11:"+ID, lexicographic digest ascending, ID tie break; first ten 259, 202, 368, 078, 281, 338, 136, 059, 352, 335. This is a reproducible conditional stratification, not uniform across 372.

24 distinct families, 34 pinned manuscript entries, 11 numbered docs, 13 configs, 43 unique selected declarations. 13 bounded no-mapping dispositions have neither numbered doc nor direct source-path match. 0 exact-name joins to historical WP01 200-entry receipt index; this is not failure or proof of lack of technical evidence outside the index. No fresh Lean build. Source TeX, not rendered PDF, is compared; PDF blob identifies edition. 143 retained source files byte-verified against exact local Git objects, Git blob and SHA256 identities below. Local execution is OS-account only, not independent authentication.

All full matches are model/statement correspondence, not theorem validity. Supporting corollaries outside the selected targets are explicitly distinguished. F372 dotted declaration and F374 five imported definition locations resolved; F084, F149, F150 and F281 retain stronger companion or principal statement gaps.

## 030 — Modularity of elliptic curves over imaginary quadratic fields

UNFORMALIZED. Oct4 main: all elliptic curves over every imaginary quadratic K, isobaric GL2 automorphic representation trivial central character weight zero, all l and embeddings, H1 etale Galois representation and finite-place Frobenius-semisimplified Weil–Deligne matching away from l with determinant twist -1/2, specified complex place parameter, L(E,s)=L(pi,s-1/2). Non-CM cuspidal; CM induction/isobaric sum. Base change of curves defined over Q gives special examples, not every E/K; matching good Euler factors alone not full local/global compatibility. No numbered scope/direct source-path join; missing elliptic cohomology, automorphic and reciprocity model.

- Pinned manuscript: `preprints/Modularity-of-elliptic-curves-over-imaginary-quadratic-fields-October-4-2026/paper.pdf`, Git blob `f3e663d967d7fc48509afa4c43f386be37db3426`.
- Source statement: `preprints/Modularity-of-elliptic-curves-over-imaginary-quadratic-fields-October-4-2026/build/sections/introduction.tex` (label `thm:main`, blob `58cd4a6be7340d21b429082ea696ba984d4cbde6`).
- Source statement: `preprints/Modularity-of-elliptic-curves-over-imaginary-quadratic-fields-October-4-2026/build/sections/automorphy-inputs.tex` (label `aut:lift`, blob `2019c1291d6f02743c25c444bdddf63d0bace373`).
- Source statement: `preprints/Modularity-of-elliptic-curves-over-imaginary-quadratic-fields-October-4-2026/build/sections/automorphy-inputs.tex` (label `aut:seed`, blob `2019c1291d6f02743c25c444bdddf63d0bace373`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 059 — Counterexamples to Zariski’s multiplicity conjecture

UNFORMALIZED. Two Sep24/Sep27 manuscripts: weighted-homogeneous reduced real-coefficient polynomials in N>3 divisible by8, isolated critical points, orders2/3, ambient complex pair homeomorphism; second convergent reduced holomorphic germs in C4 isolated critical points orders4/5, ambient pair homeomorphism. Lowest nonzero homogeneous term determines order, not Milnor number; x²+y³ and x²+y⁵ both order2 but different Milnor numbers. Homeomorphism of pairs weaker than analytic equivalence (analytic coordinate change preserves order), not function right-equivalence. No numbered scope/direct path join for either edition; missing germ, ambient pair and multiplicity witness.

- Pinned manuscript: `preprints/Ambiently-homeomorphic-isolated-hypersurfaces-of-multiplicities-two-and-three-September-24-2026/paper.pdf`, Git blob `0a388d1d0d16dd2cb75214dfba2cf834caf09e64`.
- Pinned manuscript: `preprints/Ambiently-homeomorphic-isolated-hypersurface-germs-in-C4-with-multiplicities-four-and-five-September-27-2026/paper.pdf`, Git blob `8442e691b457ecfd824226dde58ec4e50955d7b0`.
- Source statement: `preprints/Ambiently-homeomorphic-isolated-hypersurfaces-of-multiplicities-two-and-three-September-24-2026/build/sections/introduction.tex` (label `thm:main`, blob `c17f44808c859fdde6976f02ccd5e3db1dad025d`).
- Source statement: `preprints/Ambiently-homeomorphic-isolated-hypersurfaces-of-multiplicities-two-and-three-September-24-2026/build/sections/background.tex` (label `bg:milnor`, blob `8ba39524ad99af4149bfd04855c146d6324db98d`).
- Source statement: `preprints/Ambiently-homeomorphic-isolated-hypersurfaces-of-multiplicities-two-and-three-September-24-2026/build/sections/background.tex` (label `bg:ts`, blob `8ba39524ad99af4149bfd04855c146d6324db98d`).
- Source statement: `preprints/Ambiently-homeomorphic-isolated-hypersurface-germs-in-C4-with-multiplicities-four-and-five-September-27-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `716afce189428fd4ca15f87215cd7df22a63e252`).
- Source statement: `preprints/Ambiently-homeomorphic-isolated-hypersurface-germs-in-C4-with-multiplicities-four-and-five-September-27-2026/build/sections/04-tube.tex` (label `thm:tube`, blob `2f48dd5a70d2c751f4d581cb8042c166218fc88e`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 071 — Koebe’s circle-domain conjecture

PROPOSITION_LEVEL_ALIGNMENT. Both Sep23 main statements selected: Koebe all open connected U, existence of conformal equivalence to circle domain; rigidity for circle domains U,V and removable frontier U, f agrees with Mobius on U. LengthArea.lean Sphere=OnePoint C, IsCircleDomain open connected with each complement component singleton or Mobius image of closed unit disk; IsConformalEquivalence maps both directions with inverse identities. IsConnected includes nonempty. IsConformallyRemovable compact E and every orientation-preserving global homeo conformal off E equals Mobius, orientation via homotopy to identity. A circle domain itself gives identity uniformization; reflection conjugation is anticonformal, not holomorphic. Need precise complex chart conformality, GL2 action and degree-one/homotopy orientation bridge; global function extensions off domains harmless but chart definitions must be checked. Sobolev extension and finite transfer lemmas not independently audited.

- Pinned manuscript: `preprints/Removable-Boundaries-and-Rigidity-of-Circle-Domains-September-23-2026/paper.pdf`, Git blob `73baea048c913ae58c0212356ab56f47f768742a`.
- Pinned manuscript: `preprints/Koebes-Circle-Domain-Conjecture-September-23-2026/paper.pdf`, Git blob `50cd71a4be3b423b52a71366340ddc82aac526c8`.
- Source statement: `preprints/Removable-Boundaries-and-Rigidity-of-Circle-Domains-September-23-2026/build/sections/introduction.tex` (label `thm:main`, blob `0a18f1ff3ff79cdfc887d44283c6140f8a9de1d2`).
- Source statement: `preprints/Removable-Boundaries-and-Rigidity-of-Circle-Domains-September-23-2026/build/sections/sobolev.tex` (label `thm:dust-sobolev`, blob `b839a58c0ca25b058ec92ea34cf8a6d199ccffd0`).
- Source statement: `preprints/Koebes-Circle-Domain-Conjecture-September-23-2026/build/sections/00-introduction.tex` (label `thm:main`, blob `e1340931fa37f8fb1499d4037229755bf2c48fcc`).
- Source statement: `preprints/Koebes-Circle-Domain-Conjecture-September-23-2026/build/sections/02-transfer.tex` (label `thm:transfer`, blob `75044e302041abf855ae1c590f2d24222e6f7694`).
- Source statement: `preprints/Koebes-Circle-Domain-Conjecture-September-23-2026/build/sections/03-barriers.tex` (label `thm:barrier`, blob `506917161260d3abdd71b5a8d4c5d64438f80943`).
- Scope: `lean/docs/071.md` blob `8b70ae0527122dc10c3ce867a90e5ddea7f712e0`.
- Selected `OAI.Problem047.koebe_circle_domain`: config `lean/ComparatorChallenges/KoebeCircleDomains.json` blob `83ccafbf5f8430ae9a9b6561e38fb8de570b89bb`; configured solution `lean/OAI/Analysis/CircleDomains/Main.lean` blob `f2d9359ccee06105ddb424130d62427cc517b608`; actual declaration `lean/OAI/Analysis/CircleDomains/Main.lean` blob `f2d9359ccee06105ddb424130d62427cc517b608`. Direct imports inspected: 1.

```lean
theorem koebe_circle_domain :
    ∀ U : Set Sphere, IsOpen U → IsConnected U →
      ∃ (V : Set Sphere) (f : Sphere → Sphere),
        IsCircleDomain V ∧ IsConformalEquivalence f U V
```

- Selected `OAI.Problem047.removability_implies_rigidity`: config `lean/ComparatorChallenges/KoebeCircleDomains.json` blob `83ccafbf5f8430ae9a9b6561e38fb8de570b89bb`; configured solution `lean/OAI/Analysis/CircleDomains/Main.lean` blob `f2d9359ccee06105ddb424130d62427cc517b608`; actual declaration `lean/OAI/Analysis/CircleDomains/Main.lean` blob `f2d9359ccee06105ddb424130d62427cc517b608`. Direct imports inspected: 1.

```lean
theorem removability_implies_rigidity :
    ∀ (U V : Set Sphere) (f : Sphere → Sphere),
      IsCircleDomain U → IsCircleDomain V →
      IsConformallyRemovable (frontier U) → IsConformalEquivalence f U V →
      ∃ M : Mobius, ∀ p ∈ U, f p = M • p
```


## 078 — The three-dimensional Bochner–Riesz conjecture

UNFORMALIZED. Sep24 all delta>0 L³(R³) bound for Bochner–Riesz multiplier T_delta on Schwartz, unique extension by density. Fourier multiplier (1−|xi|²)_+^delta; L² bound follows Plancherel and multiplier≤1, not L³ uniform bound. delta=0 not asserted. Missing Fourier normalization, L³ operator, density and exact uniform-in-f bound; no numbered scope/direct path join.

- Pinned manuscript: `preprints/Bochner-Riesz-Multipliers-in-Three-Dimensions-September-24-2026/Bochner-Riesz-Multipliers-in-Three-Dimensions-September-24-2026.pdf`, Git blob `2dd11d2a25a1d2fc0dd86bfca549162f970d8d5b`.
- Source statement: `preprints/Bochner-Riesz-Multipliers-in-Three-Dimensions-September-24-2026/build/sections/01-introduction.tex` (label `thm:bochner-riesz`, blob `10cefe747eb4bfe7d0f48643190877cabe233e52`).
- Source statement: `preprints/Bochner-Riesz-Multipliers-in-Three-Dimensions-September-24-2026/build/sections/02-entropy.tex` (label `thm:finite-conditioning`, blob `0a5a56fda4483b3de56b30b3fe9cce6539f07735`).
- Source statement: `preprints/Bochner-Riesz-Multipliers-in-Three-Dimensions-September-24-2026/build/sections/02-entropy.tex` (label `cor:point-slicing`, blob `0a5a56fda4483b3de56b30b3fe9cce6539f07735`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 084 — The geometric case of the Erdős similarity conjecture

ASSUMPTION_GAP. Two editions: Sep25 dyadic case q=1/2, Oct5 all q in (0,1), eta in (0,1), compact E⊂[0,1] Lebesgue measure>1−eta, no full affine copy {x+s q^n:n≥1}, s≠0 includes negative scale. Actual dyadic_affine_avoidance Model.lean dyadicPoint=(2⁻¹)^n, same compact/measure/∀x,s∃n clause, so full dyadic correspondence. q=1/2 specializes geometric theorem; q=1/3 not affine image of dyadic sequence (successive gap ratios invariant under nonzero affine scaling, ordering up to sign). Thus dyadic statement not general q; no mapping identified for Oct5 quantifier. E=[0,1] contains x=0,s=1 dyadic sequence and fails avoidance despite full measure. No conclusion for arbitrary null sequence.

- Pinned manuscript: `preprints/The-geometric-case-of-the-Erdos-similarity-conjecture-October-5-2026/geometric-erdos-similarity.pdf`, Git blob `973ff9c54536fdbe2e3045435e26412928206c02`.
- Pinned manuscript: `preprints/The-dyadic-case-of-the-Erdos-similarity-conjecture-September-25-2026/paper.pdf`, Git blob `8916df0616fdc9d12afcb3433a43ce5b018bc116`.
- Source statement: `preprints/The-geometric-case-of-the-Erdos-similarity-conjecture-October-5-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `f5b867df4e87772187b0639de90b6a41626331d7`).
- Source statement: `preprints/The-dyadic-case-of-the-Erdos-similarity-conjecture-September-25-2026/build/sections/introduction.tex` (label `thm:main`, blob `a546a58cae71b7b132f3f0e189a4a81a0d2c4392`).
- Scope: `lean/docs/084.md` blob `007836d73009740dd7dc474c451e40014a2f5b7b`.
- Selected `OAI.Problem310.dyadic_affine_avoidance`: config `lean/ComparatorChallenges/DyadicAvoidance.json` blob `779a12f521bc1e9850c5fe63cbd69a8a7c658eac`; configured solution `lean/OAI/MeasureTheory/DyadicAvoidance/Main.lean` blob `0d91f25025577b1524b8cc8345f834c118a47685`; actual declaration `lean/OAI/MeasureTheory/DyadicAvoidance/Main.lean` blob `0d91f25025577b1524b8cc8345f834c118a47685`. Direct imports inspected: 73.

```lean
theorem dyadic_affine_avoidance :
    ∀ η : ℝ, 0 < η → η < 1 → ∃ E : Set ℝ, E ⊆ Set.Icc (0 : ℝ) 1 ∧ IsCompact E ∧ MeasureTheory.volume E > ENNReal.ofReal (1 - η) ∧ ∀ x s : ℝ, s ≠ 0 → ∃ n : ℕ, 1 ≤ n ∧ x + s * dyadicPoint n ∉ E
```


## 109 — Integer multiplication below $`n\log n`$

UNFORMALIZED. Sep23 single deterministic fixed finite alphabet, finitely many one-dimensional tapes, exact product of two n-bit inputs every n, worst-case O(n(log2 n)^(1−2^−182)); output exact binary product, not modular or approximate, leading zeros allowed. Grade-school multiplication exact but quadratic bit time; arbitrary unit-cost big-integer multiplication not this model. Division/sqrt corollary separate. No numbered scope/direct path join; missing explicit finite machine and worst-case complexity.

- Pinned manuscript: `preprints/Integer-multiplication-below-n-log-n-September-23-2026/paper.pdf`, Git blob `dd2a4664f65aa22510ac1c568834573d3ebcc593`.
- Source statement: `preprints/Integer-multiplication-below-n-log-n-September-23-2026/build/sections/00-introduction.tex` (label `thm:main`, blob `aa9048eef857c3e694989f5bb5020109e6422502`).
- Source statement: `preprints/Integer-multiplication-below-n-log-n-September-23-2026/build/sections/00-introduction.tex` (label `cor:exact-arithmetic`, blob `aa9048eef857c3e694989f5bb5020109e6422502`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 110 — Optimal-order randomized k-server on arbitrary metrics

PROPOSITION_LEVEL_ALIGNMENT. Two Sep24 principal results. KServer MainStatement universal C>0 all k≥2 arbitrary metric with injection Fin(k+1), initial labeled configuration Fin k→X, one history policy distribution on server labels and B≥0 (B=0 for injective s), every finite fixed request sequence expected cost ≤C log²(k+1) optimum+B. Basic recursive serve moves exactly one labeled server to request; cost sum distances; pathProbability product conditional label probabilities, finite sum expectation, offline sInf over k^length label paths attained as finite nonempty set. Arbitrary randomized history policy marginalizes internal state to conditional label law, arbitrary off-support choices; conversely sample conditional labels with independent uniforms. Thus policy/cost model matches lazy labeled k-server, no horizon input. Repeated request at occupied server admits zero move; repeated initial positions allowed. UniformKServer separate BitMachine boot and every reachable state/bit word yields label<k under polynomial requestBudget, finite B and machineExpectedCost; need exact rational metric binary encoding, machine semantics, preprocessing and log time-index budget, offline cost transport. Existence of history policy alone not uniform polynomial implementation. No adaptive-adversary guarantee.

- Pinned manuscript: `preprints/Squared-logarithmic-randomized-k-server-on-arbitrary-metrics-September-24-2026/Squared-logarithmic-randomized-k-server-on-arbitrary-metrics-September-24-2026.pdf`, Git blob `a601d04ad53cf1e46f61af0076a931f85ce0169e`.
- Pinned manuscript: `preprints/Uniform-computation-of-the-squared-logarithmic-k-server-bound-September-24-2026/Uniform-computation-of-the-squared-logarithmic-k-server-bound-September-24-2026.pdf`, Git blob `6df2ecfd0a7ab1861802dac767d8c0a5822214f5`.
- Source statement: `preprints/Squared-logarithmic-randomized-k-server-on-arbitrary-metrics-September-24-2026/build/source/latex/sections/01_introduction.tex` (label `thm:main`, blob `8475496b5fa1bbd98d7d06ebc3b4fe7fccc560f1`).
- Source statement: `preprints/Squared-logarithmic-randomized-k-server-on-arbitrary-metrics-September-24-2026/build/source/latex/sections/03_allocation_data.tex` (label `thm:allocation`, blob `3f3b966541cac3d27e730384896c7c8f7aadf47d`).
- Source statement: `preprints/Squared-logarithmic-randomized-k-server-on-arbitrary-metrics-September-24-2026/build/source/latex/sections/06_pilot.tex` (label `cor:pilot-edits`, blob `7668e68a3b78426b25f6694e1ff4e94a96c78593`).
- Source statement: `preprints/Uniform-computation-of-the-squared-logarithmic-k-server-bound-September-24-2026/build/source/sections/01-introduction.tex` (label `thm:main`, blob `230cf041fa2fd4464d93d068c6bb3afc4abfc033`).
- Source statement: `preprints/Uniform-computation-of-the-squared-logarithmic-k-server-bound-September-24-2026/build/source/sections/02-finite-tables.tex` (label `thm:existence`, blob `4452ad45b6263e56920c47a5b530988068c8cb99`).
- Scope: `lean/docs/110.md` blob `d9bebba8e2785d6ccab8d11a2fd98f25e3b8731c`.
- Selected `OAI.KServer.main_theorem`: config `lean/ComparatorChallenges/KServer.json` blob `c42e99b29b91015d3618536e4b01484e9c02bf71`; configured solution `lean/OAI/Combinatorics/KServer/Main.lean` blob `a16fdd40796c4286de409a3f34303434b3d74afc`; actual declaration `lean/OAI/Combinatorics/KServer/Main.lean` blob `a16fdd40796c4286de409a3f34303434b3d74afc`. Direct imports inspected: 2.

```lean
theorem main_theorem : MainStatement.{u}
```

- Selected `OAI.KServer.Configuration`: config `lean/ComparatorChallenges/KServer.json` blob `c42e99b29b91015d3618536e4b01484e9c02bf71`; configured solution `lean/OAI/Combinatorics/KServer/Main.lean` blob `a16fdd40796c4286de409a3f34303434b3d74afc`; actual declaration `lean/OAI/Combinatorics/KServer/Basic.lean` blob `847f8be76d6c0de5e67a50edcc4cfd4688a5a1af`. Direct imports inspected: 1.

```lean
abbrev Configuration (k : ℕ) (X : Type u)
```

- Selected `OAI.KServer.LabelDistribution`: config `lean/ComparatorChallenges/KServer.json` blob `c42e99b29b91015d3618536e4b01484e9c02bf71`; configured solution `lean/OAI/Combinatorics/KServer/Main.lean` blob `a16fdd40796c4286de409a3f34303434b3d74afc`; actual declaration `lean/OAI/Combinatorics/KServer/Basic.lean` blob `847f8be76d6c0de5e67a50edcc4cfd4688a5a1af`. Direct imports inspected: 1.

```lean
def LabelDistribution (k : ℕ)
```

- Selected `OAI.KServer.Policy`: config `lean/ComparatorChallenges/KServer.json` blob `c42e99b29b91015d3618536e4b01484e9c02bf71`; configured solution `lean/OAI/Combinatorics/KServer/Main.lean` blob `a16fdd40796c4286de409a3f34303434b3d74afc`; actual declaration `lean/OAI/Combinatorics/KServer/Basic.lean` blob `847f8be76d6c0de5e67a50edcc4cfd4688a5a1af`. Direct imports inspected: 1.

```lean
abbrev Policy (k : ℕ) (X : Type u)
```

- Selected `OAI.KServer.serve`: config `lean/ComparatorChallenges/KServer.json` blob `c42e99b29b91015d3618536e4b01484e9c02bf71`; configured solution `lean/OAI/Combinatorics/KServer/Main.lean` blob `a16fdd40796c4286de409a3f34303434b3d74afc`; actual declaration `lean/OAI/Combinatorics/KServer/Basic.lean` blob `847f8be76d6c0de5e67a50edcc4cfd4688a5a1af`. Direct imports inspected: 1.

```lean
def serve {k : ℕ} {X : Type u} (s : Configuration k X) (i : Fin k) (r : X) :
    Configuration k X
```

- Selected `OAI.KServer.serviceCost`: config `lean/ComparatorChallenges/KServer.json` blob `c42e99b29b91015d3618536e4b01484e9c02bf71`; configured solution `lean/OAI/Combinatorics/KServer/Main.lean` blob `a16fdd40796c4286de409a3f34303434b3d74afc`; actual declaration `lean/OAI/Combinatorics/KServer/Basic.lean` blob `847f8be76d6c0de5e67a50edcc4cfd4688a5a1af`. Direct imports inspected: 1.

```lean
def serviceCost {k : ℕ} {X : Type u} [MetricSpace X] (s : Configuration k X) :
    (σ : List X) → (Fin σ.length → Fin k) → ℝ
  | [], _ => 0
  | r :: rs, j =>
      dist (s (j 0)) r + serviceCost (serve s (j 0) r) rs (fun i => j i.succ)

/-- Probability of a finite label string under the successive behavioral choices. -/
def pathProbability {k : ℕ} {X : Type u} (A : Policy k X)
    (h : List (X × Fin k)) : (σ : List X) → (Fin σ.length → Fin k) → ℝ
  | [], _ => 1
  | r :: rs, j =>
      (A h r).val (j 0) * pathProbability A (h ++ [(r, j 0)]) rs (fun i => j i.succ)

/-- Exact finite expected total movement against an oblivious input. -/
def expectedCost {k : ℕ} {X : Type u} [MetricSpace X]
    (A : Policy k X) (s : Configuration k X) (σ : List X) : ℝ
```

- Selected `OAI.KServer.pathProbability`: config `lean/ComparatorChallenges/KServer.json` blob `c42e99b29b91015d3618536e4b01484e9c02bf71`; configured solution `lean/OAI/Combinatorics/KServer/Main.lean` blob `a16fdd40796c4286de409a3f34303434b3d74afc`; actual declaration `lean/OAI/Combinatorics/KServer/Basic.lean` blob `847f8be76d6c0de5e67a50edcc4cfd4688a5a1af`. Direct imports inspected: 1.

```lean
def pathProbability {k : ℕ} {X : Type u} (A : Policy k X)
    (h : List (X × Fin k)) : (σ : List X) → (Fin σ.length → Fin k) → ℝ
  | [], _ => 1
  | r :: rs, j =>
      (A h r).val (j 0) * pathProbability A (h ++ [(r, j 0)]) rs (fun i => j i.succ)

/-- Exact finite expected total movement against an oblivious input. -/
def expectedCost {k : ℕ} {X : Type u} [MetricSpace X]
    (A : Policy k X) (s : Configuration k X) (σ : List X) : ℝ
```

- Selected `OAI.KServer.expectedCost`: config `lean/ComparatorChallenges/KServer.json` blob `c42e99b29b91015d3618536e4b01484e9c02bf71`; configured solution `lean/OAI/Combinatorics/KServer/Main.lean` blob `a16fdd40796c4286de409a3f34303434b3d74afc`; actual declaration `lean/OAI/Combinatorics/KServer/Basic.lean` blob `847f8be76d6c0de5e67a50edcc4cfd4688a5a1af`. Direct imports inspected: 1.

```lean
def expectedCost {k : ℕ} {X : Type u} [MetricSpace X]
    (A : Policy k X) (s : Configuration k X) (σ : List X) : ℝ
```

- Selected `OAI.KServer.optimalCost`: config `lean/ComparatorChallenges/KServer.json` blob `c42e99b29b91015d3618536e4b01484e9c02bf71`; configured solution `lean/OAI/Combinatorics/KServer/Main.lean` blob `a16fdd40796c4286de409a3f34303434b3d74afc`; actual declaration `lean/OAI/Combinatorics/KServer/Basic.lean` blob `847f8be76d6c0de5e67a50edcc4cfd4688a5a1af`. Direct imports inspected: 1.

```lean
def optimalCost {k : ℕ} {X : Type u} [MetricSpace X]
    (s : Configuration k X) (σ : List X) : ℝ
```

- Selected `OAI.KServer.MainStatement`: config `lean/ComparatorChallenges/KServer.json` blob `c42e99b29b91015d3618536e4b01484e9c02bf71`; configured solution `lean/OAI/Combinatorics/KServer/Main.lean` blob `a16fdd40796c4286de409a3f34303434b3d74afc`; actual declaration `lean/OAI/Combinatorics/KServer/Main.lean` blob `a16fdd40796c4286de409a3f34303434b3d74afc`. Direct imports inspected: 2.

```lean
def MainStatement : Prop
```

- Selected `OAI.UniformKServer.uniform_squared_logarithmic_main`: config `lean/ComparatorChallenges/UniformKServer.json` blob `665f0b45c117682ccb801ba18bec3b60779d2cfb`; configured solution `lean/OAI/Combinatorics/UniformKServer/Main.lean` blob `9444859f6f2d9efede27f43e686730efe3ae95d0`; actual declaration `lean/OAI/Combinatorics/UniformKServer/Main.lean` blob `9444859f6f2d9efede27f43e686730efe3ae95d0`. Direct imports inspected: 12.

```lean
theorem uniform_squared_logarithmic_main : UniformAlgorithmClaim
```


## 115 — Sampling and counting contingency tables with arbitrary margins

PROPOSITION_LEVEL_ALIGNMENT. Two Sep24 sources. AlgorithmStatements BoundedSamplingStatement: arbitrary equal-total nonnegative margins, all k≥1 finite tape t=C(m+n+clog2(total+1)+k+1)^d, every tape yields feasible table, half L1 probability error≤2^-k. ExactSamplingStatement finite-prefix output only feasible on halt, tableMass limits uniform, haltMass→1, summable tail and tsum bound: E[T]=sum_{t≥0}P(T>t) by Tonelli for nonnegative integer halting time, limit halt mass one implies a.s. termination. CountingStatement positive dimensions equal totals, cell caps, rational eps/delta∈(0,1), every tape nonnegative rational, empty yields zero all tapes, good tape fraction≥1−delta, polynomial encoded length+ceil eps^-1+clog ceil delta^-1. Need machine/input/output bit-cost and bounded table enumeration/finite prefix semantics. 2×2 margins (1,1),(1,1) yield two permutation tables, uniform probability half; all caps zero infeasible for positive totals and exact zero required. Arbitrary margins sampler distinct from cell-bounded counting. Integral-flow corollary not selected.

- Pinned manuscript: `preprints/Exact-Uniform-Sampling-of-Contingency-Tables-with-Arbitrary-Margins-September-24-2026/main.pdf`, Git blob `3891b55db533313892a6ce0f95b3c65e81b18260`.
- Pinned manuscript: `preprints/An-FPRAS-for-Cell-Bounded-Contingency-Tables-September-24-2026/main.pdf`, Git blob `25335e8a8917a34fb350e013e72b74da1660ca6c`.
- Source statement: `preprints/Exact-Uniform-Sampling-of-Contingency-Tables-with-Arbitrary-Margins-September-24-2026/build/sections/introduction.tex` (label `thm:main`, blob `9825492b8833df461c6d7e6da3eafdae27210946`).
- Source statement: `preprints/Exact-Uniform-Sampling-of-Contingency-Tables-with-Arbitrary-Margins-September-24-2026/build/sections/algorithms.tex` (label `thm:almost-uniform`, blob `878d6bf097d032795e18c38b5c8755b981b9dd13`).
- Source statement: `preprints/Exact-Uniform-Sampling-of-Contingency-Tables-with-Arbitrary-Margins-September-24-2026/build/sections/algorithms.tex` (label `thm:exact-sampling`, blob `878d6bf097d032795e18c38b5c8755b981b9dd13`).
- Source statement: `preprints/An-FPRAS-for-Cell-Bounded-Contingency-Tables-September-24-2026/build/sections/introduction.tex` (label `thm:main`, blob `bfec0ddf288fa29053e052dc0ed6c6055ddd583d`).
- Source statement: `preprints/An-FPRAS-for-Cell-Bounded-Contingency-Tables-September-24-2026/build/sections/flows.tex` (label `cor:integral-flows`, blob `3a412f9dc21b22fff4f9b4543d8e7596a5890788`).
- Source statement: `preprints/An-FPRAS-for-Cell-Bounded-Contingency-Tables-September-24-2026/build/sections/integer-signatures.tex` (label `cor:hj-signatures`, blob `e5ebb3416dfb04c9407c2f7986645f58d38d6dcc`).
- Scope: `lean/docs/115.md` blob `1aa44edde15aa918b1f0773087ebfb3e98df810c`.
- Selected `OAI.ContingencyTables.boundedSampling`: config `lean/ComparatorChallenges/ContingencyTables.json` blob `3679538ca2b993d66451e3f75dc18796c8570529`; configured solution `lean/OAI/Combinatorics/ContingencyTables/UnconditionalMain.lean` blob `088d181b4e2cd032a8477807e460707c985cd1d9`; actual declaration `lean/OAI/Combinatorics/ContingencyTables/UnconditionalMain.lean` blob `088d181b4e2cd032a8477807e460707c985cd1d9`. Direct imports inspected: 6.

```lean
theorem boundedSampling : Algorithms.BoundedSamplingStatement
```

- Selected `OAI.ContingencyTables.exactSampling`: config `lean/ComparatorChallenges/ContingencyTables.json` blob `3679538ca2b993d66451e3f75dc18796c8570529`; configured solution `lean/OAI/Combinatorics/ContingencyTables/UnconditionalMain.lean` blob `088d181b4e2cd032a8477807e460707c985cd1d9`; actual declaration `lean/OAI/Combinatorics/ContingencyTables/UnconditionalMain.lean` blob `088d181b4e2cd032a8477807e460707c985cd1d9`. Direct imports inspected: 6.

```lean
theorem exactSampling : Algorithms.ExactSamplingStatement
```

- Selected `OAI.ContingencyTables.counting`: config `lean/ComparatorChallenges/ContingencyTables.json` blob `3679538ca2b993d66451e3f75dc18796c8570529`; configured solution `lean/OAI/Combinatorics/ContingencyTables/UnconditionalMain.lean` blob `088d181b4e2cd032a8477807e460707c985cd1d9`; actual declaration `lean/OAI/Combinatorics/ContingencyTables/UnconditionalMain.lean` blob `088d181b4e2cd032a8477807e460707c985cd1d9`. Direct imports inspected: 6.

```lean
theorem counting : Algorithms.CountingStatement
```


## 136 — A quasilinear PCP theorem for PPAD

UNFORMALIZED. Sep25 deterministic R,D with fixed eps<1/10,delta∈(0,1), every generalized circuit acceptable rational assignment polynomial encoding size, End-of-Line input length N reduces to full encoded circuit M≤A N ceil(log2(N+2))^b in polynomial time, EVERY acceptable assignment decodes solution in polynomial time. No randomized reduction/advice; existence of one accepted assignment insufficient for search reduction. End-of-Line a single source→sink path has endpoint witness, arbitrary assignments need not decode. Missing discrete circuits, approximation/acceptance and uniform reduction; no numbered scope/direct source match.

- Pinned manuscript: `preprints/The-PCP-for-PPAD-conjecture-a-quasilinear-reduction-September-25-2026/paper.pdf`, Git blob `fae173d34ba77031d13cba10e0be3d4b7a42d83c`.
- Source statement: `preprints/The-PCP-for-PPAD-conjecture-a-quasilinear-reduction-September-25-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `a4ab38db211310e2f24c53472cfa8ebf241b17e0`).
- Source statement: `preprints/The-PCP-for-PPAD-conjecture-a-quasilinear-reduction-September-25-2026/build/sections/03-outer-codes.tex` (label `thm:outer-codes`, blob `fef76523dabdee371a5887ba360e6b7d3ae848bc`).
- Source statement: `preprints/The-PCP-for-PPAD-conjecture-a-quasilinear-reduction-September-25-2026/build/sections/05-outer-representation.tex` (label `thm:outer-representation`, blob `456f82c8434daa0dfef73d3e5cab6f8033750233`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 149 — Classwise permanence for weakly reversible mass-action systems

ASSUMPTION_GAP. Sep25 boundedness/persistence all positive initial x0, epsilon depends on network,rates,x0, all t≥0. Actual global_bounded_persistent_solution same existential global solution and every such solution uniform bounds on all t≥0. Model complexes finite nonnegative exponent vectors, weak reversibility directed return path for every edge, positive rates, HasDerivAt for nonnegative time and initial value. Polynomial vector field locally Lipschitz gives uniqueness; removing self-loops leaves vector field unchanged. Oct5 companion stronger: for each positive stoichiometric class P one nonempty compact convex K_P⊂P forward invariant, every initial x0 eventually enters it, common epsilon_P. Selected signature has epsilon after x0 and no common absorbing set. Individual compact orbit bounds do not imply common bounds across all initial points (abstract family constant trajectories x0>0, not a counterexample within one positive class). Example A⇌B conserves total, positive class has equilibrium and common eventual neighborhood; not general proof. Need class-wide transport of quantifiers and convex invariant absorbing set.

- Pinned manuscript: `preprints/Uniform-Permanence-in-Weakly-Reversible-Mass-Action-Systems-October-5-2026/permanence.pdf`, Git blob `d51ebd4947223597b9caefe5584a6781326d0fa4`.
- Pinned manuscript: `preprints/Boundedness-and-persistence-of-weakly-reversible-mass-action-systems-September-25-2026/paper.pdf`, Git blob `2ac3adef353e176b2a2fadf10675f11235c11c2a`.
- Source statement: `preprints/Uniform-Permanence-in-Weakly-Reversible-Mass-Action-Systems-October-5-2026/build/sections/introduction.tex` (label `thm:main`, blob `e1c67222e7c247e2c9ed3daa12858ca181a71f8e`).
- Source statement: `preprints/Uniform-Permanence-in-Weakly-Reversible-Mass-Action-Systems-October-5-2026/build/sections/affine.tex` (label `cor:activity`, blob `113cae5a7d084779a11ee8b9721c3acdc6ce3538`).
- Source statement: `preprints/Boundedness-and-persistence-of-weakly-reversible-mass-action-systems-September-25-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `1a15087bd27bba24eadfd37dfbe12ad5b91068c1`).
- Source statement: `preprints/Boundedness-and-persistence-of-weakly-reversible-mass-action-systems-September-25-2026/build/sections/02-affine.tex` (label `cor:uniform-affine`, blob `66ad0e43eb70358c2e8c333da5f1c7db55ecc276`).
- Source statement: `preprints/Boundedness-and-persistence-of-weakly-reversible-mass-action-systems-September-25-2026/build/sections/03-dynamics.tex` (label `cor:positive-equilibrium`, blob `10465c6aa0daf3f6d84052a86a4429e3fb21be35`).
- Scope: `lean/docs/149.md` blob `0434973c5a6e5458ffefb3478d83cf810fe25f38`.
- Selected `OAI.Problem326.global_bounded_persistent_solution`: config `lean/ComparatorChallenges/MassAction.json` blob `1b5a55ee481e3cadb778d820ab604549f3f387e7`; configured solution `lean/OAI/Analysis/MassAction/Main.lean` blob `7b21ad16b05a6e9318c04ad5ac7579d28cabc377`; actual declaration `lean/OAI/Analysis/MassAction/Main.lean` blob `7b21ad16b05a6e9318c04ad5ac7579d28cabc377`. Direct imports inspected: 51.

```lean
theorem global_bounded_persistent_solution :
    ∀ (d : ℕ) (N : ReactionNetwork d) (κ : Reaction N → ℝ),
      0 < d → WeaklyReversible N → (∀ e, 0 < κ e) →
      ∀ x0 : Fin d → ℝ, PositiveState x0 →
      ∃ ε : ℝ, 0 < ε ∧ ε < 1 ∧
        (∃ x : ℝ → (Fin d → ℝ), IsGlobalForwardSolution N κ x0 x) ∧
        ∀ x : ℝ → (Fin d → ℝ), IsGlobalForwardSolution N κ x0 x →
        ∀ t : ℝ, 0 ≤ t → ∀ i : Fin d, ε ≤ x t i ∧ x t i ≤ ε⁻¹
```


## 150 — Weak mixing of triangular billiards with an irrational angle

ASSUMPTION_GAP. Sep25 ergodicity theorem for triangle with irrational angle/pi; normalized Liouville area×angle, exclude vertex hitting; actual MainConclusion includes full mass, a.e. unique flight chain, measure preserving flow, a.e. group law and invariant measurable sets mass0/1. Needs geometric billiard/angle/phase bridge. Oct5 companion weak mixing for same domain stronger, e.g. irrational rotation flow on circle is ergodic but nonconstant character is eigenfunction, product flow has invariant difference, not weakly mixing. Thus invariant set criterion alone not weak mixing. No quantum ergodicity corollary inferred. Rational equilateral triangle outside premise.

- Pinned manuscript: `preprints/Weak-mixing-of-triangular-billiards-with-an-irrational-angle-October-5-2026/weak-mixing-triangular-billiards.pdf`, Git blob `575ddf327834f7e77dc8d194f2b5cf888a3ef231`.
- Pinned manuscript: `preprints/Ergodicity-of-triangular-billiards-with-an-irrational-angle-September-25-2026/Ergodicity-of-triangular-billiards-with-an-irrational-angle-September-25-2026.pdf`, Git blob `ec040fdd4348c6598580383f45e1110f51ac6768`.
- Source statement: `preprints/Weak-mixing-of-triangular-billiards-with-an-irrational-angle-October-5-2026/build/sections/introduction.tex` (label `thm:main`, blob `a80940eea29c1d87e83da316e4a984cee91b4b4e`).
- Source statement: `preprints/Ergodicity-of-triangular-billiards-with-an-irrational-angle-September-25-2026/build/source/main.tex` (label `thm:main`, blob `fd20bff04432e97f00f645d4a7cd2f4b63d7e451`).
- Source statement: `preprints/Ergodicity-of-triangular-billiards-with-an-irrational-angle-September-25-2026/build/source/main.tex` (label `cor:quantum`, blob `fd20bff04432e97f00f645d4a7cd2f4b63d7e451`).
- Scope: `lean/docs/150.md` blob `80d46b5297711506dbbaf9de57f75daafe689614`.
- Selected `OAI.TriangularBilliards.irrational_triangle_billiard`: config `lean/ComparatorChallenges/IrrationalTriangleBilliard.json` blob `ae782fc475a947e29457ceffa71feb2a3bef198a`; configured solution `lean/OAI/Dynamics/TriangleBilliards/Main.lean` blob `9213fe8b040e059b7a5ab58404b068c23e83cb74`; actual declaration `lean/OAI/Dynamics/TriangleBilliards/Main.lean` blob `9213fe8b040e059b7a5ab58404b068c23e83cb74`. Direct imports inspected: 1.

```lean
theorem irrational_triangle_billiard (Q : Triangle) (hQ : Q.HasIrrationalAngle) :
    MainConclusion Q
```


## 193 — Serre’s intersection-multiplicity conjecture

UNFORMALIZED. Sep23 regular Noetherian commutative local ring R dim d, nonzero finite modules M,N, tensor finite length, complementary dimensions sum d, alternating Tor-length intersection multiplicity strictly positive, no equicharacteristic restriction. Example k[[x,y]], M=R/(x),N=R/(y), tensor=k length1, higher Tor vanish since x nonzerodivisor on N; chi=1. M=N=k when d>0 fails dimension premise; chi of self-intersection in dim1 is 0 by equal Tor0/Tor1. No numbered scope/direct path match; missing local algebra, Tor, length and dimension bridge.

- Pinned manuscript: `preprints/Positivity-of-Serres-Intersection-Multiplicity-September-23-2026/paper.pdf`, Git blob `0c9e46a8d12b36815418d5e463d566c041687b8b`.
- Source statement: `preprints/Positivity-of-Serres-Intersection-Multiplicity-September-23-2026/build/sections/introduction.tex` (label `thm:main`, blob `06d6def95bfc89c9a5ce215f450981a01dbc0a6b`).
- Source statement: `preprints/Positivity-of-Serres-Intersection-Multiplicity-September-23-2026/build/sections/introduction.tex` (label `cor:tangent-cone`, blob `06d6def95bfc89c9a5ce215f450981a01dbc0a6b`).
- Source statement: `preprints/Positivity-of-Serres-Intersection-Multiplicity-September-23-2026/build/sections/asymptotic.tex` (label `as:norm`, blob `c7bacee58273cee0a1038ac7cd5198bf855f9031`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 202 — The blockwise Alperin weight conjecture

UNFORMALIZED. Sep23 for every prime p, finite group G and p-block B, number l(B) irreducible Brauer characters equals cardinal of conjugacy classes of B-weights (radical p-subgroup and defect-zero local character with block induction condition). Trivial group has one block, one simple and one weight. Counting all ordinary irreducibles k(B) instead of modular simples changes statement (C_p principal block has p ordinary characters but one simple). Local-global corollaries separate; no numbered scope/direct path match; missing modular block/weight definitions and exact equality.

- Pinned manuscript: `preprints/The-Blockwise-Alperin-Weight-Conjecture-September-23-2026/paper.pdf`, Git blob `176e8670811c0de2cfe30dde84ea7ca69ad7275c`.
- Source statement: `preprints/The-Blockwise-Alperin-Weight-Conjecture-September-23-2026/build/sections/intro.tex` (label `thm:main`, blob `b81984ba8f9b7798f5196eac4adce8020b9b0494`).
- Source statement: `preprints/The-Blockwise-Alperin-Weight-Conjecture-September-23-2026/build/sections/intro.tex` (label `cor:block-consequences`, blob `b81984ba8f9b7798f5196eac4adce8020b9b0494`).
- Source statement: `preprints/The-Blockwise-Alperin-Weight-Conjecture-September-23-2026/build/sections/consequences.tex` (label `cor:character-data`, blob `a2f1f9ef2d89de808f1dabce3cce4210794b8361`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 259 — A group without fixed price

UNFORMALIZED. Oct5 fixed explicit finitely generated group with essentially free probability-measure-preserving actions X,Y_M, cost X≥1+eta and Y_M≤1+99/M for M>100, eta=alpha/100>0 subject to alpha<1/200,K alpha³<1/2. Choosing integer M>max(100,99/eta) gives strict separation for same group. Cost is infimum graphing measure, not generator cardinality; two different graphings of one relation need not have different costs. Free ergodic Z actions have cost1 via generator graphing and aperiodic lower bound. Missing exact group/action and measured equivalence relation model, no numbered scope/direct path match.

- Pinned manuscript: `preprints/A-group-without-fixed-price-October-5-2026/unequal-costs-rank-100-amalgam.pdf`, Git blob `5b8a4506dc39089113b376c62e86e4f1165de88a`.
- Source statement: `preprints/A-group-without-fixed-price-October-5-2026/build/introduction.tex` (label `intro:main`, blob `8fe123350cfe90d0793f7ecfefbae6ed1af4dee3`).
- Source statement: `preprints/A-group-without-fixed-price-October-5-2026/build/rank-surgery.tex` (label `rank:main`, blob `8b4e6fa0906b61758012dadc858bca1dbcedc913`).
- Source statement: `preprints/A-group-without-fixed-price-October-5-2026/build/compression.tex` (label `compression:cost-one`, blob `846dbf072ac27c5c911a2de215c0cf6808916270`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 281 — QAOA attains the SK optimum in the thermodynamic-first limit

ASSUMPTION_GAP. Sep25 QAOA source principal lim_{p→∞} Q_p=P*, thermodynamic n→∞ first at fixed depth and deterministic angles independent of n,J. Sep27 companion full support of zero-temperature SK order parameter, strict increase, diffusion moment identities; cor:value ground state martingale formula. Actual SKSupport.full_support assumes minimizing gamma, concludes Stieltjes measure support all Time, strict increase and diffusion moments; SKValue.value_consequences includes ground state sequence convergence and martingale/value identities. These support companion, not QAOA finite-depth circuit performance: no gate word or angle optimization/limit in selected signatures. Trivial zero-depth uniform state has expected zero SK energy for zero-field off-diagonal model; knowing P* or full support alone cannot supply angles attaining it. Need SK normalization, Parisi PDE/diffusion definitions, exact QAOA operator and nested limit bridge. Randomized classical algorithm corollary and regular MaxCut not inferred.

- Pinned manuscript: `preprints/QAOA-attains-the-SK-ground-state-energy-in-the-thermodynamic-first-limit-September-25-2026/QAOA-attains-the-SK-ground-state-energy-in-the-thermodynamic-first-limit-September-25-2026.pdf`, Git blob `ffdf84809c194f3af164d30853afd7cb70049b69`.
- Pinned manuscript: `preprints/Full-support-of-the-zero-temperature-Sherrington-Kirkpatrick-order-parameter-September-27-2026/main.pdf`, Git blob `5a660d9f5347aea3cbd1cdbd371549784015860e`.
- Source statement: `preprints/QAOA-attains-the-SK-ground-state-energy-in-the-thermodynamic-first-limit-September-25-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `453caa0efc98c73518eb85f3c05bf03743b22e8b`).
- Source statement: `preprints/QAOA-attains-the-SK-ground-state-energy-in-the-thermodynamic-first-limit-September-25-2026/build/sections/01-introduction.tex` (label `cor:regular-maxcut`, blob `453caa0efc98c73518eb85f3c05bf03743b22e8b`).
- Source statement: `preprints/QAOA-attains-the-SK-ground-state-energy-in-the-thermodynamic-first-limit-September-25-2026/build/sections/02-foundations.tex` (label `thm:gate-calculus`, blob `5754be6cad8d5b840de87906148835e8e666f32b`).
- Source statement: `preprints/Full-support-of-the-zero-temperature-Sherrington-Kirkpatrick-order-parameter-September-27-2026/build/algorithm-application.tex` (label `cor:algorithm`, blob `3823b717c87eeaedd20679dc11778dc3262e884b`).
- Source statement: `preprints/Full-support-of-the-zero-temperature-Sherrington-Kirkpatrick-order-parameter-September-27-2026/build/consequences.tex` (label `cor:value`, blob `59800609e066e9eff6c33d4d97b5a6f88c415d61`).
- Source statement: `preprints/Full-support-of-the-zero-temperature-Sherrington-Kirkpatrick-order-parameter-September-27-2026/build/main.tex` (label `thm:full-support`, blob `eda447c8fa5775178aef007e6a02d705776e6367`).
- Scope: `lean/docs/281.md` blob `485fb111fff726999fa12dc47c2ce4431f9d2299`.
- Selected `OAI.SKValue.value_consequences`: config `lean/ComparatorChallenges/SKValue.json` blob `e290607e35b114e0c4cda5f1bf1a12f2cb315957`; configured solution `lean/OAI/Probability/SKValue/Main.lean` blob `0fcd7ca01b0f99b90f579f69a7bed99074bcdd99`; actual declaration `lean/OAI/Probability/SKValue/Main.lean` blob `0fcd7ca01b0f99b90f579f69a7bed99074bcdd99`. Direct imports inspected: 10.

```lean
theorem value_consequences :
    (∀ (W : BrownianSpace) (γ : OrderParameter) (X : ℝ → W.Ω → ℝ),
      IsMinimizer W γ → IsDiffusion W γ X → ScalarValueConclusion W γ X) ∧
    (∀ (W : BrownianSpace) (γ : OrderParameter) (X : ℝ → W.Ω → ℝ) (T : ℝ),
      0 < T → T < 1 → IsMinimizer W γ → IsDiffusion W γ X →
      FiniteGaussianConclusion W γ X T) ∧
    (∀ (W : BrownianSpace) (γ : OrderParameter),
      IsMinimizer W γ → groundStateValue = parisi W γ)
```

- Selected `OAI.ZeroTemperatureSK.full_support`: config `lean/ComparatorChallenges/SKFullSupport.json` blob `1877a6b689adbc033c875b52fadd2d593c3a86ad`; configured solution `lean/OAI/Probability/SKSupport/Main.lean` blob `754afb2758e552895c41a93c867007cf04a35cbd`; actual declaration `lean/OAI/Probability/SKSupport/Main.lean` blob `754afb2758e552895c41a93c867007cf04a35cbd`. Direct imports inspected: 8.

```lean
theorem full_support (W : BrownianSystem Ω) (γ : OrderParameter)
    (hmin : IsMinimizer W γ) : FullSupportConclusion W γ
```


## 304 — The Hilbert–Smith conjecture in every dimension

UNFORMALIZED. Sep23 p-adic exclusion all prime p and finite n≥1, connected Hausdorff second-countable topological manifold without boundary, jointly continuous Z_p action has nonzero kernel and factors finite quotient. Nonzero closed subgroup of Z_p equals p^k Z_p, by valuation-minimal element and density of integer multiples, so finite quotient implication. Rotation action of finite cyclic quotient on circle is admissible nonfaithful example; discrete abstract group actions not necessarily jointly continuous. Hilbert–Smith corollary general locally compact group requires further structure reduction. No numbered scope/direct path match; missing action and manifold model.

- Pinned manuscript: `preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/paper.pdf`, Git blob `802f4b7a20c0a94ab9ea3157be39188c018a661e`.
- Source statement: `preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `be9139b7ddd39cf81700cf46c9c1fefc79e1bb97`).
- Source statement: `preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/build/sections/01-introduction.tex` (label `cor:lie`, blob `be9139b7ddd39cf81700cf46c9c1fefc79e1bb97`).
- Source statement: `preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/build/sections/02-categories.tex` (label `thm:homotopy`, blob `05551cdc6133ad0878b1aa952ef9d49707afb80f`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 335 — Gromov’s integral scalar-curvature bound for simplicial volume

UNFORMALIZED. Oct5 integral scalar-curvature negative part inequality ∫(Scal^-)^(n/2) dV≥a_n||M|| for all closed connected oriented smooth n≥3 and all smooth metrics, a_n>0 only dimension. Sep23 positive scalar curvature implies rational inessentiality (classifying map fundamental class zero in H_n(Bπ1;Q)), n≥2. Constant metric scaling g→c²g scales scalar c^-2, volume c^n, integral invariant. Sphere admits positive scalar curvature and classifying map to point, zero positive-degree homology and simplicial volume; merely zero simplicial volume does not imply rational inessentiality (torus has nonzero class in group homology). No numbered scope/direct path join either manuscript; missing scalar curvature, simplicial norm and rational group homology.

- Pinned manuscript: `preprints/An-integral-scalar-curvature-bound-for-real-simplicial-volume-October-5-2026/v126-proof.pdf`, Git blob `9e360feeadeee56b5a2253cd4dde796802abd7ed`.
- Pinned manuscript: `preprints/Positive-scalar-curvature-forces-rational-inessentiality-September-23-2026/paper.pdf`, Git blob `5778ef619185afe056c28f3b80209ae5fa063042`.
- Source statement: `preprints/An-integral-scalar-curvature-bound-for-real-simplicial-volume-October-5-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `dd3ff8c29c9669d4eb04b8c1327ba9c93b33e974`).
- Source statement: `preprints/An-integral-scalar-curvature-bound-for-real-simplicial-volume-October-5-2026/build/sections/02-reduction-detector.tex` (label `thm:vanishing-input`, blob `9519020d8359f03155b9d06c53d5abfdb95be122`).
- Source statement: `preprints/An-integral-scalar-curvature-bound-for-real-simplicial-volume-October-5-2026/build/sections/04-entropy.tex` (label `thm:entropy`, blob `16b62b46391b0720c646d0ad0d261b243b996676`).
- Source statement: `preprints/Positive-scalar-curvature-forces-rational-inessentiality-September-23-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `6048f1045211e4063da0824151592107e05c6979`).
- Source statement: `preprints/Positive-scalar-curvature-forces-rational-inessentiality-September-23-2026/build/sections/01-introduction.tex` (label `cor:aspherical`, blob `6048f1045211e4063da0824151592107e05c6979`).
- Source statement: `preprints/Positive-scalar-curvature-forces-rational-inessentiality-September-23-2026/build/sections/01-introduction.tex` (label `cor:aspherical-flat`, blob `6048f1045211e4063da0824151592107e05c6979`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 338 — Yau's uniformization conjecture

UNFORMALIZED. Sep23 connected noncompact complex n-manifold n≥1 with smooth complete Kähler metric strictly positive holomorphic bisectional curvature implies biholomorphic to C^n. Flat C^n has zero curvature, outside strict premise; complex dimension one cigar metric on C gives complete positive curvature example. Positive Ricci alone not same condition and diffeomorphism not biholomorphism. Missing Kähler metric/curvature and complex analytic global equivalence; no numbered scope/direct path match.

- Pinned manuscript: `preprints/Uniformization-of-complete-Kahler-manifolds-with-positive-bisectional-curvature-September-23-2026/paper.pdf`, Git blob `fdc13efe11704493937b0fbf51817c99173a989a`.
- Source statement: `preprints/Uniformization-of-complete-Kahler-manifolds-with-positive-bisectional-curvature-September-23-2026/build/sections/introduction.tex` (label `thm:uniformization`, blob `7d6da56aaf5e3017081fd7e1032ea199f06b5b78`).
- Source statement: `preprints/Uniformization-of-complete-Kahler-manifolds-with-positive-bisectional-curvature-September-23-2026/build/sections/ellipsoids.tex` (label `thm:joint-positivity`, blob `664bd10414b5be626b67422be922ce382862cb06`).
- Source statement: `preprints/Uniformization-of-complete-Kahler-manifolds-with-positive-bisectional-curvature-September-23-2026/build/sections/flow.tex` (label `thm:localized-flow`, blob `342168973c7948a2ed8f4cba95cf9dae6bd05f74`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 352 — A finite-time singularity of Calabi flow

UNFORMALIZED. Sep24 smooth U(10)-invariant Kähler form in Fubini–Study class on CP10, maximal smooth Calabi flow finite T*>0 and scalar at one p asymptotic a(T*−t)^−1/2, a>0. Fubini–Study metric itself constant scalar stationary, so no universal finite blowup. Unbounded curvature along subsequence weaker than specified asymptotic and maximal smooth interval. Product constant-scalar factors corollary separate. No numbered scope/direct path match; missing Calabi evolution, compact Kähler model and singularity statement.

- Pinned manuscript: `preprints/A-finite-time-singularity-of-Calabi-flow-on-projective-space-September-24-2026/paper.pdf`, Git blob `4fc357f5434430c36646bbf6cab0011b0b86c023`.
- Source statement: `preprints/A-finite-time-singularity-of-Calabi-flow-on-projective-space-September-24-2026/build/sections/introduction.tex` (label `thm:main`, blob `c502025e11831917b4715ce162759f7ae8922f7d`).
- Source statement: `preprints/A-finite-time-singularity-of-Calabi-flow-on-projective-space-September-24-2026/build/sections/introduction.tex` (label `cor:product-singularities`, blob `c502025e11831917b4715ce162759f7ae8922f7d`).
- Source statement: `preprints/A-finite-time-singularity-of-Calabi-flow-on-projective-space-September-24-2026/build/sections/compact.tex` (label `glue:solution`, blob `64410196d0f11fba5ac814ce325ccca24f5554e4`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 368 — The three-dimensional Ball–Evans approximation problem

UNFORMALIZED. Two Sep24 manuscripts split 1≤p≤2 and 2<p<∞; for bounded domains in R³, Sobolev homeomorphism f onto target, sequence smooth diffeomorphisms with exactly same source/target, each W^{1,p}, strong integral of value and derivative errors→0. Identity on a bounded domain is already smooth diffeomorphism. Approximation by arbitrary smooth functions does not give injectivity or exact image; uniform approximation alone does not give derivative convergence (x↦x+sin(jx)/(2j) in 1D illustrative). No numbered scope/direct path match either source; missing Sobolev weak derivative, homeomorphism/diffeomorphism and norm-convergence model.

- Pinned manuscript: `preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-1-le-p-le-2-September-24-2026/main.pdf`, Git blob `e1c22e15ea3de593a9e689b52c7a0cb25aaa1e12`.
- Pinned manuscript: `preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-p-gt-2-September-24-2026/main.pdf`, Git blob `463decc15bc14a62ec6412d7044f22db6f38cde1`.
- Source statement: `preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-1-le-p-le-2-September-24-2026/build/sections/01-introduction.tex` (label `main:theorem`, blob `e9de3c5a9bb1b8d57201f9409c9018f1771fb93d`).
- Source statement: `preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-1-le-p-le-2-September-24-2026/build/sections/02-smoothing.tex` (label `sm:smoothing`, blob `b191aa7350598b7ecca7e25c07d188e618d9062f`).
- Source statement: `preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-1-le-p-le-2-September-24-2026/build/sections/03-low-tools.tex` (label `lt:affine-crossing`, blob `dd9d6a293c988e19821c0293390337e3a8f4a1c6`).
- Source statement: `preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-p-gt-2-September-24-2026/build/sections/01-introduction.tex` (label `main:theorem`, blob `70bad84550727166c7c8a4f35bde7654da762e7b`).
- Source statement: `preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-p-gt-2-September-24-2026/build/sections/02-smoothing.tex` (label `sm:smoothing`, blob `40abafdd2844d66f49ee73e6937c6c7f10131173`).
- Source statement: `preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-p-gt-2-September-24-2026/build/sections/07-walls.tex` (label `wl:realization`, blob `022bca76243ec36426a823f0bd5349570821e69d`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 371 — Stable blowup for the defocusing Schrödinger equation

PROPOSITION_LEVEL_ALIGNMENT. Sep24 principal open set H^k(T^12,C), odd p≥3 sufficiently large, integer k>8, maximal local flow finite T and point blowup rate (T−t)^(1/(p−1))|u(t,x*)|→c>0, no H^k continuous extension. Actual stable_blowup all p0 chooses p≥p0, k nat>8, nonempty open FourierL2 U; IsClassicalDefocusingFlow maximal domain, continuous and differentiable in lower Sobolev space, generator minus i odd-power; HasFiniteTimeSelfSimilarBlowup domain contains [0,T), sup=T, weighted point value limit and no continuous extension. Gaussian theorems same fixed p,k for every alpha>k+6, positive measure open U and failure a.e. global. Need exact weighted FourierL2↔H^k norm and PDE sign, maximal-domain uniqueness, lower inclusion, torus/pointwise evaluation and Gaussian normalization. Sobolev threshold k>8 in d=12 exceeds d/2+2, consistent with pointwise classical derivatives. Zero initial datum gives global zero solution, not blowup; positive-probability event not almost-sure blowup.

- Pinned manuscript: `preprints/Stable-Self-Similar-Blowup-for-a-Supercritical-Defocusing-Schrodinger-Equation-on-the-Torus-September-24-2026/paper.pdf`, Git blob `177e4a96976b1a103c9a5c704c1364a948508acf`.
- Source statement: `preprints/Stable-Self-Similar-Blowup-for-a-Supercritical-Defocusing-Schrodinger-Equation-on-the-Torus-September-24-2026/build/main.tex` (label `thm:blowup`, blob `c20c59b8f6fc062601d8cf9cfa7de35180cd25e2`).
- Source statement: `preprints/Stable-Self-Similar-Blowup-for-a-Supercritical-Defocusing-Schrodinger-Equation-on-the-Torus-September-24-2026/build/main.tex` (label `cor:gaussian`, blob `c20c59b8f6fc062601d8cf9cfa7de35180cd25e2`).
- Source statement: `preprints/Stable-Self-Similar-Blowup-for-a-Supercritical-Defocusing-Schrodinger-Equation-on-the-Torus-September-24-2026/build/sections/linear.tex` (label `linear:decay`, blob `804f4d8a1eed5ff97e0eb326b2cea8cf3d149e88`).
- Scope: `lean/docs/371.md` blob `c39f2a5798bbc7752b972fc577e7b6bfa0aa1986`.
- Selected `OAI.DefocusingNLS.stable_blowup`: config `lean/ComparatorChallenges/DefocusingNLS.json` blob `445580c69bf7916917ce03635c51dbfc3aa18241`; configured solution `lean/OAI/MathematicalPhysics/DefocusingNLS/MainTheorems.lean` blob `ce48c385e76a4cb8de3c6f2ca5593f07621cc246`; actual declaration `lean/OAI/MathematicalPhysics/DefocusingNLS/MainTheorems.lean` blob `ce48c385e76a4cb8de3c6f2ca5593f07621cc246`. Direct imports inspected: 2.

```lean
theorem stable_blowup (p₀ : ℕ) :
    ∃ p k : ℕ, p₀ ≤ p ∧ Odd p ∧ 3 ≤ p ∧ ∃ hk : 8 < (k : ℝ),
      ∃ U : Set FourierL2, U.Nonempty ∧ IsOpen U ∧ ∀ f ∈ U,
        IsClassicalDefocusingFlow k (by linarith) ((p - 1) / 2) f ∧
        HasFiniteTimeSelfSimilarBlowup k (by linarith) ((p - 1) / 2)
          (1 / ((p : ℝ) - 1)) f
```

- Selected `OAI.DefocusingNLS.gaussian_blowup`: config `lean/ComparatorChallenges/DefocusingNLS.json` blob `445580c69bf7916917ce03635c51dbfc3aa18241`; configured solution `lean/OAI/MathematicalPhysics/DefocusingNLS/MainTheorems.lean` blob `ce48c385e76a4cb8de3c6f2ca5593f07621cc246`; actual declaration `lean/OAI/MathematicalPhysics/DefocusingNLS/MainTheorems.lean` blob `ce48c385e76a4cb8de3c6f2ca5593f07621cc246`. Direct imports inspected: 2.

```lean
theorem gaussian_blowup (p₀ : ℕ) :
    ∃ p k : ℕ, p₀ ≤ p ∧ Odd p ∧ 3 ≤ p ∧ ∃ hk : 8 < (k : ℝ),
      ∃ U : Set FourierL2, U.Nonempty ∧ IsOpen U ∧
      (∀ f ∈ U, IsClassicalDefocusingFlow k (by linarith) ((p - 1) / 2) f ∧
        HasFiniteTimeSelfSimilarBlowup k (by linarith) ((p - 1) / 2)
          (1 / ((p : ℝ) - 1)) f) ∧
      ∀ α : ℝ, (k : ℝ) + 6 < α →
        (∀ᵐ g ∂fourierGaussianLaw, Memℓp (weightedGaussianCoefficient k α g) 2) ∧
        (∀ᵐ g ∂fourierGaussianLaw, ∀ n,
          sobolevFourierCoefficient k (weightedGaussianVector k α g) n =
            (1 + ‖n‖ ^ 2) ^ (-α / 2) • g n) ∧
        0 < weightedGaussianLaw k α U
```

- Selected `OAI.DefocusingNLS.gaussian_not_almost_sure_global`: config `lean/ComparatorChallenges/DefocusingNLS.json` blob `445580c69bf7916917ce03635c51dbfc3aa18241`; configured solution `lean/OAI/MathematicalPhysics/DefocusingNLS/MainTheorems.lean` blob `ce48c385e76a4cb8de3c6f2ca5593f07621cc246`; actual declaration `lean/OAI/MathematicalPhysics/DefocusingNLS/MainTheorems.lean` blob `ce48c385e76a4cb8de3c6f2ca5593f07621cc246`. Direct imports inspected: 2.

```lean
theorem gaussian_not_almost_sure_global (p₀ : ℕ) :
    ∃ p k : ℕ, p₀ ≤ p ∧ Odd p ∧ 3 ≤ p ∧ ∃ hk : 8 < (k : ℝ),
      ∀ α : ℝ, (k : ℝ) + 6 < α →
        ¬ ∀ᵐ f ∂weightedGaussianLaw k α,
          maximalSobolevInteractionDomain k (by linarith) ((p - 1) / 2) f = univ
```

- Selected `OAI.DefocusingNLS.sobolevProduct`: config `lean/ComparatorChallenges/DefocusingNLS.json` blob `445580c69bf7916917ce03635c51dbfc3aa18241`; configured solution `lean/OAI/MathematicalPhysics/DefocusingNLS/MainTheorems.lean` blob `ce48c385e76a4cb8de3c6f2ca5593f07621cc246`; actual declaration `lean/OAI/MathematicalPhysics/DefocusingNLS/Linear/SobolevConvolution.lean` blob `f18dcbff5aa8b4bb2aa7846de36ab9eebaf56356`. Direct imports inspected: 3.

```lean
noncomputable def sobolevProduct (k : ℝ) (hk : 6 < k) (f g : FourierL2) : FourierL2
```

- Selected `OAI.DefocusingNLS.schrodingerFlow`: config `lean/ComparatorChallenges/DefocusingNLS.json` blob `445580c69bf7916917ce03635c51dbfc3aa18241`; configured solution `lean/OAI/MathematicalPhysics/DefocusingNLS/MainTheorems.lean` blob `ce48c385e76a4cb8de3c6f2ca5593f07621cc246`; actual declaration `lean/OAI/MathematicalPhysics/DefocusingNLS/Linear/SchrodingerFlow.lean` blob `cf3d9ef251b6c735dfc4735b1514c32ce588b370`. Direct imports inspected: 2.

```lean
noncomputable def schrodingerFlow (t : ℝ) : FourierL2 →ₗᵢ[ℂ] FourierL2 where
  toFun f
```

- Selected `OAI.DefocusingNLS.sobolevOddPower`: config `lean/ComparatorChallenges/DefocusingNLS.json` blob `445580c69bf7916917ce03635c51dbfc3aa18241`; configured solution `lean/OAI/MathematicalPhysics/DefocusingNLS/MainTheorems.lean` blob `ce48c385e76a4cb8de3c6f2ca5593f07621cc246`; actual declaration `lean/OAI/MathematicalPhysics/DefocusingNLS/Linear/SobolevNonlinearity.lean` blob `a4155c21fe3a639eca2c8cfbdc027157735a3579`. Direct imports inspected: 3.

```lean
noncomputable def sobolevOddPower (k : ℝ) (hk : 6 < k) : ℕ → FourierL2 → FourierL2
  | 0, f => f
  | m + 1, f => sobolevProduct k hk
      (sobolevProduct k hk (sobolevOddPower k hk m f) (fourierConjugate f)) f

/-- Sobolev odd powers have exactly the claimed pointwise values on the torus. -/
theorem sobolevOddPower_apply (k : ℝ) (hk : 6 < k) (m : ℕ)
    (f : FourierL2) (x : SchrodingerTorus) :
    sobolevTorusFunction k (sobolevOddPower k hk m f) x =
      oddPowerNonlinearity m (sobolevTorusFunction k f x)
```


## 372 — Global uniqueness in smooth isotropic elasticity

PROPOSITION_LEVEL_ALIGNMENT. Sep24 all bounded connected smooth domains R³, lambda/mu smooth up to closure and mu>0,3lambda+2mu>0, equal DN maps H^1/2→H^-1/2 imply both coefficients equal inside. Actual qualified theorem Elasticity.global_uniqueness in Uniqueness.lean (resolved dotted-name diagnostic) MainClaim with Domain/Admissible; Basic.lean smooth on neighborhood closure, same positivity, DN bilinear boundary data energy form from Dirichlet solution, no prescribed exterior agreement. Actual source_global_uniqueness uses SourceDomain and constructs common exterior via boundary jets. Need exact trace quotient BoundaryData ↔ H^1/2, dual pairing equality, elasticity strain/energy and smooth-boundary/extension equivalence. Equality of bilinear pairings for all f,g equivalent to operator equality when trace identification established. Same coefficients trivially give same DN; positivity of mu alone does not imply positive bulk modulus (lambda=-mu). No anisotropic or partial-data claim.

- Pinned manuscript: `preprints/Global-Uniqueness-for-the-Smooth-Isotropic-Elasticity-Inverse-Problem-September-24-2026/article.pdf`, Git blob `03b0e5b7ee9f83046d29b8ad8019b5808c6544db`.
- Source statement: `preprints/Global-Uniqueness-for-the-Smooth-Isotropic-Elasticity-Inverse-Problem-September-24-2026/build/sections/introduction.tex` (label `thm:main`, blob `b5aae70c38c80382af23f1c0782aaa8247e65447`).
- Source statement: `preprints/Global-Uniqueness-for-the-Smooth-Isotropic-Elasticity-Inverse-Problem-September-24-2026/build/sections/analytic-estimates.tex` (label `cor:physical-solvability`, blob `27bde62301d11eab63c9d78f9c1e61caf31e9af1`).
- Scope: `lean/docs/372.md` blob `2d818b463d3b4c98c181639b1b56d300eb3fa445`.
- Selected `OAI.Elasticity.global_uniqueness`: config `lean/ComparatorChallenges/ElasticityUniqueness.json` blob `d35e9d039a184a87f2594a57185dbf67d3facec2`; configured solution `lean/OAI/MathematicalPhysics/Elasticity/Uniqueness.lean` blob `efc1ea51d4988b3326af7165027c3b4792045026`; actual declaration `lean/OAI/MathematicalPhysics/Elasticity/Uniqueness.lean` blob `efc1ea51d4988b3326af7165027c3b4792045026`. Direct imports inspected: 2.

```lean
theorem Elasticity.global_uniqueness : Elasticity.MainClaim
```


## 373 — Nonattainment of the three-marginal Coulomb Monge problem

FULL_SEMANTIC_MATCH_PROVED. Sep25 3D source main plus equal infima. Model.lean E3 EuclideanSpace R Fin3, Triple nested Cartesian product equivalent to ordered triples. invDistance ENNReal inverse of nonnegative norm (zero→∞), sum three pair costs. densityMeasure with nonnegative rho against Lebesgue, integral1, smooth rho and sqrt rho compact support; probability explicit. IsThreeCoupling all three coordinate pushforwards same mu, probability, exactly Kantorovich feasible set. Preserves measurable (Borel on Euclidean) and pushforward, graphCost nonnegative extended integral, kantorovichValue and mongeValue infima over exact feasible objects. Attainment and strict inequality every pair of maps, plus finite-cost approximation for every epsilon>0. Infimum equality is not attainment; identity pair gives collisions and ∞, not optimal when finite attained. Coordinate isometry preserves all costs and Lebesgue measure. Riesz corollary all d≥2,s>0 not selected.

- Pinned manuscript: `preprints/A-counterexample-to-the-Monge-ansatz-for-the-three-marginal-Coulomb-cost-September-25-2026/paper.pdf`, Git blob `f2bf6349fc5ee9db3a1c4479996531b793c168eb`.
- Source statement: `preprints/A-counterexample-to-the-Monge-ansatz-for-the-three-marginal-Coulomb-cost-September-25-2026/build/sections/introduction.tex` (label `thm:main`, blob `c68e4a68f6368c116589f8353275fab8c1abc012`).
- Source statement: `preprints/A-counterexample-to-the-Monge-ansatz-for-the-three-marginal-Coulomb-cost-September-25-2026/build/sections/riesz.tex` (label `thm:riesz`, blob `1dd8b637ff41db5d9d8a17a10568995b7fcf97c6`).
- Scope: `lean/docs/373.md` blob `a79d3c0bfb68fbcca661836b18d03a9744670e99`.
- Selected `OAI.Problem356.coulomb_counterexample_and_equal_infima`: config `lean/ComparatorChallenges/CoulombCounterexample.json` blob `661f5d5fd0d9038ffe0e60f2165d1f9e950aa6a4`; configured solution `lean/OAI/Analysis/CoulombTransport/Main.lean` blob `d5c10e2a8820014586710e0c3ee3bf2f1662e351`; actual declaration `lean/OAI/Analysis/CoulombTransport/Conclusion.lean` blob `f997c3fa6a19766247f0cf937a27efa3ec1c94d3`. Direct imports inspected: 1.

```lean
theorem coulomb_counterexample_and_equal_infima :
    ∃ rho : E3 → ℝ, HasFullCoulombConclusion rho
```


## 374 — Sharp one-third stability of Brenier maps

FULL_SEMANTIC_MATCH_PROVED. Sep25 stability all compact convex K with nonempty interior in R^d,d≥2, normalized volume rho, nonempty compact Y, all supported probability mu,nu. Basic.lean E d EuclideanSpace, uniformMeasure normalized restriction, IsSupported complement null, IsCoupling probability with coordinate pushforwards, quadraticPlanCost extended integral squared norm, wasserstein2 sqrt inf costs toReal (finite since compact product bounded, independent product feasible). IsUniqueQuadraticOptimalMap measurable pushforward map, graph plan optimal among all couplings and unique optimal plan. Classical Brenier theorem for absolutely continuous rho on full-dimensional convex compact K identifies unique optimal plan with gradient of convex function, so exact source maps up to rho-a.e. equality, arbitrary representatives preserve L². mapL2Dist sqrt integral norm², same exponent and uniform C(K,Y); theorem asserts existence unique maps and estimate. Sharpness all d≥2, alpha>1/3,C>0, distinct mu,nu each exactly three distinct supported atoms with positive weights summing1, positive W2 and strict reverse bound. mu=nu gives zero distance both sides by uniqueness, Dirac target map constant, excluded from three-atom witness. No claim for arbitrary singular source. Resolved five imported definitions in Basic.lean; no fresh replay.

- Pinned manuscript: `preprints/Sharp-One-Third-Stability-of-Brenier-Maps-September-25-2026/article.pdf`, Git blob `8eb88c37c09de1f7a2aab23a722546ba5839a93e`.
- Source statement: `preprints/Sharp-One-Third-Stability-of-Brenier-Maps-September-25-2026/build/source/sections/introduction.tex` (label `main:stability`, blob `a3f79cd0ba261e054ad3ebb0a5641453788f20ef`).
- Source statement: `preprints/Sharp-One-Third-Stability-of-Brenier-Maps-September-25-2026/build/source/sections/gradient.tex` (label `gradient:finite`, blob `baebc01672a5e6e1e83838192e4fb3a56ab201b6`).
- Scope: `lean/docs/374.md` blob `b7babfc1abbf1b258182e7eab91fbdbe469cdb2f`.
- Selected `OAI.Problem358.one_third_stability`: config `lean/ComparatorChallenges/Brenier.json` blob `0e920f1bd63fc3cad52e9fac2fd00f93bd867371`; configured solution `lean/OAI/Analysis/Brenier/Stability.lean` blob `b803348af66808fc8743071003546c5a5c643a4e`; actual declaration `lean/OAI/Analysis/Brenier/Stability.lean` blob `b803348af66808fc8743071003546c5a5c643a4e`. Direct imports inspected: 9.

```lean
theorem one_third_stability :
    ∀ (d : ℕ) (K Y : Set (E d)),
      2 ≤ d → IsCompact K → Convex ℝ K → (interior K).Nonempty →
      IsCompact Y → Y.Nonempty →
      ∃ C : ℝ, 0 ≤ C ∧
        ∀ (μ ν : Measure (E d)),
          IsProbabilityMeasure μ → IsProbabilityMeasure ν →
          IsSupported μ Y → IsSupported ν Y →
          ∃ Tμ Tν : E d → E d,
            IsUniqueQuadraticOptimalMap (uniformMeasure K) μ Tμ ∧
            IsUniqueQuadraticOptimalMap (uniformMeasure K) ν Tν ∧
            mapL2Dist (uniformMeasure K) Tμ Tν ≤
              C * Real.rpow (wasserstein2 μ ν) (1 / 3 : ℝ)
```

- Selected `OAI.Problem358.one_third_exponent_is_sharp`: config `lean/ComparatorChallenges/Brenier.json` blob `0e920f1bd63fc3cad52e9fac2fd00f93bd867371`; configured solution `lean/OAI/Analysis/Brenier/Stability.lean` blob `b803348af66808fc8743071003546c5a5c643a4e`; actual declaration `lean/OAI/Analysis/Brenier/Stability.lean` blob `b803348af66808fc8743071003546c5a5c643a4e`. Direct imports inspected: 9.

```lean
theorem one_third_exponent_is_sharp :
    ∀ (d : ℕ), 2 ≤ d → ∀ α : ℝ, (1 / 3 : ℝ) < α →
      ∀ C : ℝ, 0 < C →
        ∃ (μ ν : Measure (E d)) (Tμ Tν : E d → E d),
          IsProbabilityMeasure μ ∧ IsProbabilityMeasure ν ∧
          IsSupported μ (cube d) ∧ IsSupported ν (cube d) ∧
          HasExactlyThreeAtoms μ (cube d) ∧ HasExactlyThreeAtoms ν (cube d) ∧
          μ ≠ ν ∧
          IsUniqueQuadraticOptimalMap (uniformMeasure (cube d)) μ Tμ ∧
          IsUniqueQuadraticOptimalMap (uniformMeasure (cube d)) ν Tν ∧
          0 < wasserstein2 μ ν ∧
          C * Real.rpow (wasserstein2 μ ν) α <
            mapL2Dist (uniformMeasure (cube d)) Tμ Tν
```

- Selected `OAI.Problem358.E`: config `lean/ComparatorChallenges/Brenier.json` blob `0e920f1bd63fc3cad52e9fac2fd00f93bd867371`; configured solution `lean/OAI/Analysis/Brenier/Stability.lean` blob `b803348af66808fc8743071003546c5a5c643a4e`; actual declaration `lean/OAI/Analysis/Brenier/Basic.lean` blob `b5f37b019100f1b7b29f64abfbd6a1818f08ebe2`. Direct imports inspected: 1.

```lean
abbrev E (d : ℕ)
```

- Selected `OAI.Problem358.uniformMeasure`: config `lean/ComparatorChallenges/Brenier.json` blob `0e920f1bd63fc3cad52e9fac2fd00f93bd867371`; configured solution `lean/OAI/Analysis/Brenier/Stability.lean` blob `b803348af66808fc8743071003546c5a5c643a4e`; actual declaration `lean/OAI/Analysis/Brenier/Basic.lean` blob `b5f37b019100f1b7b29f64abfbd6a1818f08ebe2`. Direct imports inspected: 1.

```lean
def uniformMeasure {d : ℕ} (K : Set (E d)) : Measure (E d)
```

- Selected `OAI.Problem358.IsSupported`: config `lean/ComparatorChallenges/Brenier.json` blob `0e920f1bd63fc3cad52e9fac2fd00f93bd867371`; configured solution `lean/OAI/Analysis/Brenier/Stability.lean` blob `b803348af66808fc8743071003546c5a5c643a4e`; actual declaration `lean/OAI/Analysis/Brenier/Basic.lean` blob `b5f37b019100f1b7b29f64abfbd6a1818f08ebe2`. Direct imports inspected: 1.

```lean
def IsSupported {d : ℕ} (μ : Measure (E d)) (Y : Set (E d)) : Prop
```

- Selected `OAI.Problem358.IsCoupling`: config `lean/ComparatorChallenges/Brenier.json` blob `0e920f1bd63fc3cad52e9fac2fd00f93bd867371`; configured solution `lean/OAI/Analysis/Brenier/Stability.lean` blob `b803348af66808fc8743071003546c5a5c643a4e`; actual declaration `lean/OAI/Analysis/Brenier/Basic.lean` blob `b5f37b019100f1b7b29f64abfbd6a1818f08ebe2`. Direct imports inspected: 1.

```lean
def IsCoupling {d : ℕ} (μ ν : Measure (E d))
    (π : Measure (E d × E d)) : Prop
```

- Selected `OAI.Problem358.quadraticPlanCost`: config `lean/ComparatorChallenges/Brenier.json` blob `0e920f1bd63fc3cad52e9fac2fd00f93bd867371`; configured solution `lean/OAI/Analysis/Brenier/Stability.lean` blob `b803348af66808fc8743071003546c5a5c643a4e`; actual declaration `lean/OAI/Analysis/Brenier/Basic.lean` blob `b5f37b019100f1b7b29f64abfbd6a1818f08ebe2`. Direct imports inspected: 1.

```lean
def quadraticPlanCost {d : ℕ} (π : Measure (E d × E d)) : ℝ≥0∞
```

- Selected `OAI.Problem358.wasserstein2`: config `lean/ComparatorChallenges/Brenier.json` blob `0e920f1bd63fc3cad52e9fac2fd00f93bd867371`; configured solution `lean/OAI/Analysis/Brenier/Stability.lean` blob `b803348af66808fc8743071003546c5a5c643a4e`; actual declaration `lean/OAI/Analysis/Brenier/Basic.lean` blob `b5f37b019100f1b7b29f64abfbd6a1818f08ebe2`. Direct imports inspected: 1.

```lean
def wasserstein2 {d : ℕ} (μ ν : Measure (E d)) : ℝ
```

- Selected `OAI.Problem358.graphPlan`: config `lean/ComparatorChallenges/Brenier.json` blob `0e920f1bd63fc3cad52e9fac2fd00f93bd867371`; configured solution `lean/OAI/Analysis/Brenier/Stability.lean` blob `b803348af66808fc8743071003546c5a5c643a4e`; actual declaration `lean/OAI/Analysis/Brenier/Basic.lean` blob `b5f37b019100f1b7b29f64abfbd6a1818f08ebe2`. Direct imports inspected: 1.

```lean
def graphPlan {d : ℕ} (ρ : Measure (E d)) (T : E d → E d) :
    Measure (E d × E d)
```

- Selected `OAI.Problem358.IsQuadraticOptimalMap`: config `lean/ComparatorChallenges/Brenier.json` blob `0e920f1bd63fc3cad52e9fac2fd00f93bd867371`; configured solution `lean/OAI/Analysis/Brenier/Stability.lean` blob `b803348af66808fc8743071003546c5a5c643a4e`; actual declaration `lean/OAI/Analysis/Brenier/Basic.lean` blob `b5f37b019100f1b7b29f64abfbd6a1818f08ebe2`. Direct imports inspected: 1.

```lean
def IsQuadraticOptimalMap {d : ℕ} (ρ μ : Measure (E d))
    (T : E d → E d) : Prop
```

- Selected `OAI.Problem358.IsUniqueQuadraticOptimalMap`: config `lean/ComparatorChallenges/Brenier.json` blob `0e920f1bd63fc3cad52e9fac2fd00f93bd867371`; configured solution `lean/OAI/Analysis/Brenier/Stability.lean` blob `b803348af66808fc8743071003546c5a5c643a4e`; actual declaration `lean/OAI/Analysis/Brenier/Basic.lean` blob `b5f37b019100f1b7b29f64abfbd6a1818f08ebe2`. Direct imports inspected: 1.

```lean
def IsUniqueQuadraticOptimalMap {d : ℕ} (ρ μ : Measure (E d))
    (T : E d → E d) : Prop
```

- Selected `OAI.Problem358.mapL2Dist`: config `lean/ComparatorChallenges/Brenier.json` blob `0e920f1bd63fc3cad52e9fac2fd00f93bd867371`; configured solution `lean/OAI/Analysis/Brenier/Stability.lean` blob `b803348af66808fc8743071003546c5a5c643a4e`; actual declaration `lean/OAI/Analysis/Brenier/Basic.lean` blob `b5f37b019100f1b7b29f64abfbd6a1818f08ebe2`. Direct imports inspected: 1.

```lean
def mapL2Dist {d : ℕ} (ρ : Measure (E d))
    (T S : E d → E d) : ℝ
```

- Selected `OAI.Problem358.cube`: config `lean/ComparatorChallenges/Brenier.json` blob `0e920f1bd63fc3cad52e9fac2fd00f93bd867371`; configured solution `lean/OAI/Analysis/Brenier/Stability.lean` blob `b803348af66808fc8743071003546c5a5c643a4e`; actual declaration `lean/OAI/Analysis/Brenier/Basic.lean` blob `b5f37b019100f1b7b29f64abfbd6a1818f08ebe2`. Direct imports inspected: 1.

```lean
def cube (d : ℕ) : Set (E d)
```

- Selected `OAI.Problem358.HasExactlyThreeAtoms`: config `lean/ComparatorChallenges/Brenier.json` blob `0e920f1bd63fc3cad52e9fac2fd00f93bd867371`; configured solution `lean/OAI/Analysis/Brenier/Stability.lean` blob `b803348af66808fc8743071003546c5a5c643a4e`; actual declaration `lean/OAI/Analysis/Brenier/Basic.lean` blob `b5f37b019100f1b7b29f64abfbd6a1818f08ebe2`. Direct imports inspected: 1.

```lean
def HasExactlyThreeAtoms {d : ℕ} (μ : Measure (E d))
    (Y : Set (E d)) : Prop
```


## Protected input identities

- `AGENTS.md`: blob `8675e69b7d833dbe62ae74ed88be9c1f4497885d`, SHA256 `83b3e82a8cf7cece27916b4f669db3fc8097e1c9737fe0fb949e6a0780fd5ec8`.
- `sources/OPENAI-MATH-2026/FORMALIZATION_CROSSWALK.json`: blob `5fc50adc9430a91f22f1c3913bdfec62fe75acda`, SHA256 `3f91ca26bd219f69914ec57c5bd36cb25ea5cd3f087f759ec62370e28e7a5b89`.
- `sources/OPENAI-MATH-2026/SOURCE_CROSSWALK_LEDGER.json`: blob `0a5d408bb9642968e4b7a4d70589c4f2011eac25`, SHA256 `b0ae2414d305e18a72cd3a6de7a90bbed4d9e796c7738d0780e426ad8083c201`.
- `sources/OPENAI-MATH-2026/WP01_COMPARATOR_200_PROTECTED_RECEIPT_INDEX.json`: blob `2766fa809aeb297c4f11dda8f90c4e5ebdc6050f`, SHA256 `c53beba13292949307b2ebe0e3a27865a11d0715a4592b879a02e4dd173235ad`.
- `sources/OPENAI-MATH-2026/WP02_CANONICAL_3_14_13_RISK_REGISTER.json`: blob `2d43ab80ca9d6a4395566d38f0afd5a464e4395e`, SHA256 `9d748bb53901c07b5bac61130def8192cc2e55d1db1fc09866a12d1a19668b6f`.
- `sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md`: blob `faa546f8b78df96d71b32ca52743d66f16db3743`, SHA256 `e16fff1bc2c2dbd48d69e0160de176eb1bc414ba86b9ab797dd879cac106e94a`.
- `sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md`: blob `2378b33faf73152cbe0c639b3f9c03a91555d9cd`, SHA256 `fc43515bd629d2898d56b9d4e0b2d9802225b504589ece64e4b555185770ec05`.
- `sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md`: blob `2f3bb9970cc0902c80a422e5a5fb6f8766fec0a9`, SHA256 `0d150f10f899338869dd15bc53df15c70ac167a0c02c63396bcf73083bcab7f6`.
- `sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md`: blob `db2b4eca129e049145969cb61fc390f0aaa07249`, SHA256 `1358d7bcd405e5e2a734542a4bd50c197b9f60f13841c575e9c9c31fd25a868b`.
- `sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md`: blob `b69cfab5bd19d2c60cff5bf0fe3f77d6338e8475`, SHA256 `f1e2777086197262e7277436f5f5940324906061ddbff6832f3424ce740210f3`.

## Exact source packet manifest

Reproduce by git show REV:PATH; verify git rev-parse REV:PATH and SHA256 of raw bytes. This manifest includes numbered scope, comparator challenge/config, actual declarations and examined model/TeX files. Import dependencies outside retained set not independently audited.

| Path | Git blob | SHA256 |
|---|---|---|
| `lean/ComparatorChallenges/Brenier.json` | `0e920f1bd63fc3cad52e9fac2fd00f93bd867371` | `e1dad7691ebf7ce32c1f09d852983ec3826c3f8c1f3663d436ff99c2b1674e66` |
| `lean/ComparatorChallenges/Brenier.lean` | `73aa94c7226db7e0548459fe11eec424c62def7f` | `f8ab00911bc6b6716cc47acdde3e40044d99b5c826abc9aa31d00536c2c9b7bb` |
| `lean/ComparatorChallenges/ContingencyTables.json` | `3679538ca2b993d66451e3f75dc18796c8570529` | `4baaa8be9da6f2c3b8664c94cad82b8f2c549b69315374584d6d01e381719a57` |
| `lean/ComparatorChallenges/ContingencyTables.lean` | `898c717347f72973521c92597d7aee9818eb13b4` | `809f0a2575fb97e579e883d47aa6f38717c9df57f4b186d21dcdeb59743118b5` |
| `lean/ComparatorChallenges/CoulombCounterexample.json` | `661f5d5fd0d9038ffe0e60f2165d1f9e950aa6a4` | `f4eadba743a750f5d8d9e931930c9b063f14dde915d9478e5b5206e9eb470833` |
| `lean/ComparatorChallenges/CoulombCounterexample.lean` | `b3184926ff734f2db7a5201fc01bcc8a7062a457` | `51186e3acf840a4f7fdfa47b1f0e097222e04c4e8ecf688761636afc44405311` |
| `lean/ComparatorChallenges/DefocusingNLS.json` | `445580c69bf7916917ce03635c51dbfc3aa18241` | `8b4ac61ab19a517a9ebe997afa0cece29c40a15d34978d6bc975983e6df38b91` |
| `lean/ComparatorChallenges/DefocusingNLS.lean` | `8a2ffe78b95a3362ac2ae01aae9dde240388e24a` | `0804a85c29daa715ecb378d4a0dbcf233429b187648c068199775fd067c1bf9c` |
| `lean/ComparatorChallenges/DyadicAvoidance.json` | `779a12f521bc1e9850c5fe63cbd69a8a7c658eac` | `6c9a6ed82b41903057288d067c578ebb58a6d4508b4855474268f41af2e781e7` |
| `lean/ComparatorChallenges/DyadicAvoidance.lean` | `d1abcefea41491bd5bbe0a3f22fe42e61a2d98d7` | `3bea183a0716a2a82c045746478382b80b5a5af310fc2a30768a627722964fd7` |
| `lean/ComparatorChallenges/ElasticityUniqueness.json` | `d35e9d039a184a87f2594a57185dbf67d3facec2` | `91b68c7c74c9e3a29813b2a205d9d078072bc69de056d9ef980304258fdf8444` |
| `lean/ComparatorChallenges/ElasticityUniqueness.lean` | `6f68a5b3ff2d69b7f43b7d2b3b4576e490b208cc` | `c4c928a811cce5bd5bc46642e8dbf7e6ffd698856f1bf6ff12a511dddfaccb20` |
| `lean/ComparatorChallenges/IrrationalTriangleBilliard.json` | `ae782fc475a947e29457ceffa71feb2a3bef198a` | `1d061632b3f927f0647236b12b6e826f835c23b9614acf92b4c358133ca3ff5b` |
| `lean/ComparatorChallenges/IrrationalTriangleBilliard.lean` | `c6a31c100effc9528ebb602b3c401d2176aee0c8` | `d238a65034c46d0b86f12833bb65e1f322beefd1927238bd870f3787e2c7a990` |
| `lean/ComparatorChallenges/KServer.json` | `c42e99b29b91015d3618536e4b01484e9c02bf71` | `e1d596679fa3adb7bc8be4d09c8e8219602df6a15ca0d8610989ae0021ad1dee` |
| `lean/ComparatorChallenges/KServer.lean` | `9c7d0901a84441ba64d4e09f480f92049c35de2c` | `e6ae7349a69c21a8466e6c8e02fe5572dba7ea9eaece17133041d1c2495daa6f` |
| `lean/ComparatorChallenges/KoebeCircleDomains.json` | `83ccafbf5f8430ae9a9b6561e38fb8de570b89bb` | `8ebfef927932379e4b309379cc35b25f5c7a291f40288fe9b76c8bc4ddd9cf52` |
| `lean/ComparatorChallenges/KoebeCircleDomains.lean` | `9bdcfa4cc65ca9c5364d29dcb769346a1c0fc764` | `b742f3cb8126eecebd33153d39de449d9109e72c7e6862f6b06cc16c8051d828` |
| `lean/ComparatorChallenges/MassAction.json` | `1b5a55ee481e3cadb778d820ab604549f3f387e7` | `ffc473821d059208f1a4d138f62ca85b957c217cb2f6bccdc231cb7607255201` |
| `lean/ComparatorChallenges/MassAction.lean` | `838d6cd67700dc8f843c67cd5cb334a5ec4b7d86` | `7fc1497663e433a087203ad3778bc85b81c48588ba4df9e3ff949a23782a0000` |
| `lean/ComparatorChallenges/SKFullSupport.json` | `1877a6b689adbc033c875b52fadd2d593c3a86ad` | `15a00a19f702bd58a30ca37d606d67e9d5cbc41aeae2334c76b5b3c50d5bea6c` |
| `lean/ComparatorChallenges/SKFullSupport.lean` | `2a4bdf1cabdbf723ea9ea2bd1705a6ee038e4f71` | `d8694501338ef2719c0b22738ccc2aca29ddb94cfe82ce048b842f71279d4085` |
| `lean/ComparatorChallenges/SKValue.json` | `e290607e35b114e0c4cda5f1bf1a12f2cb315957` | `6a6c5c7039e3a475c7f777375498ccff393b0d5334d2cee111ca3eeefab3ec11` |
| `lean/ComparatorChallenges/SKValue.lean` | `3a510a0fc583650d790619484068e330a2b4b2b7` | `1c059a9b0e733ab43a2944ee6af222191f12b27c14714582613e1d5ff99f1d6e` |
| `lean/ComparatorChallenges/UniformKServer.json` | `665f0b45c117682ccb801ba18bec3b60779d2cfb` | `efb3658f82aaa8f5f9b3d094ae8eb9759ab61281f95d3350cfa4379051280847` |
| `lean/ComparatorChallenges/UniformKServer.lean` | `254cfcd71efed615bde22b8f993d5591ab783857` | `5defbe05414f2769784983a55aeb30ccc94c692e700f0772579febbf7a7b78cb` |
| `lean/OAI/Analysis/Brenier/Basic.lean` | `b5f37b019100f1b7b29f64abfbd6a1818f08ebe2` | `1a6ccd5ee35afe99ffd5f20aceced072d2852038ed8ae82d99b215d94634b837` |
| `lean/OAI/Analysis/Brenier/Stability.lean` | `b803348af66808fc8743071003546c5a5c643a4e` | `30be40a80f4518c674b76afd9ad73c93c2bdfdb4d08cd09b302d3ea0eddfc97a` |
| `lean/OAI/Analysis/CircleDomains/LengthArea.lean` | `dcdc1565256e49c22c9e5f37b2cf9232893798bc` | `71353e0afbf2a7ecb2936d35d8b863483b4488c1581563593e77ff091418bc25` |
| `lean/OAI/Analysis/CircleDomains/Main.lean` | `f2d9359ccee06105ddb424130d62427cc517b608` | `c45c7b94e8ce8cdbce4261f965316de101b52fca3550ab96b50020e346ce0a32` |
| `lean/OAI/Analysis/CoulombTransport/Conclusion.lean` | `f997c3fa6a19766247f0cf937a27efa3ec1c94d3` | `01c6d319b2ee9b86029f57a5fe6f982335d6a7447447380c84de0b699bf17d7e` |
| `lean/OAI/Analysis/CoulombTransport/Main.lean` | `d5c10e2a8820014586710e0c3ee3bf2f1662e351` | `4f364d898e35a8896f657bba506beed742db0388dc9dc6dc4c960d566e4a65bd` |
| `lean/OAI/Analysis/CoulombTransport/Model.lean` | `499921a1bdae97a2918cef8fcf3a777b72eada51` | `f648ed948f59687e3cb3bffc1b0018b0c11b0a1e07a5895766d8fe14f027db40` |
| `lean/OAI/Analysis/MassAction/Main.lean` | `7b21ad16b05a6e9318c04ad5ac7579d28cabc377` | `60df46a3e981c51183ef9fd7d246d3c2026e508c0c5a33836cdf1a668ca821ca` |
| `lean/OAI/Analysis/MassAction/Model.lean` | `87629cc102803c1b7a8e52ebb403a6ddc9ff6259` | `a9d86f6faa923fcfaf9e300ecf9a3f3ad221e0d32dcd90a03a52d46aac36858a` |
| `lean/OAI/Combinatorics/ContingencyTables/AlgorithmStatements.lean` | `950e99864e8379d9f9c2317f4f987f545c8eeaa6` | `7d5682872dfecf8d6c433347d0f6d2ceb305f84392951d57942aa0fe2f3c3501` |
| `lean/OAI/Combinatorics/ContingencyTables/UnconditionalMain.lean` | `088d181b4e2cd032a8477807e460707c985cd1d9` | `e9991902994928a52e372d7963128e4a14567972987ec81010c09fdc3bc9aee3` |
| `lean/OAI/Combinatorics/KServer/Basic.lean` | `847f8be76d6c0de5e67a50edcc4cfd4688a5a1af` | `1b809bcf2b48b373766be41f4c907f343ebef67af92233c61e4fb0052b2878a3` |
| `lean/OAI/Combinatorics/KServer/Main.lean` | `a16fdd40796c4286de409a3f34303434b3d74afc` | `dbaf015559def63f8331aaaf00e26bcde9e04f1b62b4241786265ecee425f04d` |
| `lean/OAI/Combinatorics/UniformKServer/Basic.lean` | `5e51d08942d45014506b09a4b4bf245ee6b94507` | `3e165ad6d80bc46d795301ed16a35b8fb83e93b25390250da4fc4ca5f25dbb8d` |
| `lean/OAI/Combinatorics/UniformKServer/Main.lean` | `9444859f6f2d9efede27f43e686730efe3ae95d0` | `727f34c1763f1df4c8624493345c66dcc9ffcb6dd17b39c490c96a254b57d632` |
| `lean/OAI/Dynamics/TriangleBilliards/Main.lean` | `9213fe8b040e059b7a5ab58404b068c23e83cb74` | `8b210b3ef8858274cd01565ff6a5e91a37b95cf24540a782add5e0ba47dd0501` |
| `lean/OAI/Dynamics/TriangleBilliards/Model.lean` | `57215137ecf714b6c1033122980bd07b7bc5e97a` | `66894672846959beee4072e1a6eb24286bc05d2ac1668abd204d40493165f12d` |
| `lean/OAI/MathematicalPhysics/DefocusingNLS/Linear/SchrodingerFlow.lean` | `cf3d9ef251b6c735dfc4735b1514c32ce588b370` | `ec9a616befd5028f1efbd344f6d42840b435a6339fa58c180949a6f624a1f3a7` |
| `lean/OAI/MathematicalPhysics/DefocusingNLS/Linear/SobolevConvolution.lean` | `f18dcbff5aa8b4bb2aa7846de36ab9eebaf56356` | `b31dce333e134d6b65eec2b5d84999bfff006d81d3b505aeb9978de5cdbcd444` |
| `lean/OAI/MathematicalPhysics/DefocusingNLS/Linear/SobolevNonlinearity.lean` | `a4155c21fe3a639eca2c8cfbdc027157735a3579` | `2aacba509b881e74af97f544d334177ec9a57d8182167d36e7d606979600616c` |
| `lean/OAI/MathematicalPhysics/DefocusingNLS/MainTheorems.lean` | `ce48c385e76a4cb8de3c6f2ca5593f07621cc246` | `100a8151b80ae9aa89797d904494f32d1e237860b3cb9ea9f0ee0f875c9bcf44` |
| `lean/OAI/MathematicalPhysics/DefocusingNLS/Nonlinear/ClassicalMaximalFlow.lean` | `7bcfa6c2528a54b249ea5b07e63dea81ca965447` | `a5e6a80683a0155631c6cebfbfa9e7954ae77ce1de482014d02780fdcd921523` |
| `lean/OAI/MathematicalPhysics/DefocusingNLS/Nonlinear/GaussianRealization.lean` | `b5c211292d5df69cc6e80cdaa2844833522fb05e` | `fff816bb6ab8b6110f4d3be5bd221641e0bcebd8b0438297283be00c02527707` |
| `lean/OAI/MathematicalPhysics/DefocusingNLS/Nonlinear/PhysicalCutoffBlowup.lean` | `a921b70a1b20d727d80468d3750903d5042b2c96` | `390705d40eb35da28f8ff8d08818ec894d00a048ed8521d01e5a0a0b7fc5c43b` |
| `lean/OAI/MathematicalPhysics/Elasticity/Basic.lean` | `1199411d42d54154ec2520d8911ec0d4582bb78c` | `b956d8960fd3688037e57b66b27867db5383ea52d8907c0c81a6610609c7dcda` |
| `lean/OAI/MathematicalPhysics/Elasticity/BoundaryCharts.lean` | `a63129208a93665fb1287a35e652dc5c7a275ac0` | `d47d0e96f70c874f90d3e0257b17e555e57238b28760c52978e002aee71ca3ce` |
| `lean/OAI/MathematicalPhysics/Elasticity/Uniqueness.lean` | `efc1ea51d4988b3326af7165027c3b4792045026` | `e61417ed8ca267164c811d75019bd5097c125a519fdb512f54381ae96a4f40ad` |
| `lean/OAI/MeasureTheory/DyadicAvoidance/Main.lean` | `0d91f25025577b1524b8cc8345f834c118a47685` | `99de9ff45ef040589e9d8a45dced4c1376ac8f4b304cabddb6044e0afd6dee77` |
| `lean/OAI/MeasureTheory/DyadicAvoidance/Model.lean` | `73feaaeb63f4364b33bde44cb03af7b1b8233a1f` | `96f3a8569412eae59f8d40ac07ff2bb7c2f9b1410f305cf57b72805c1674ad4a` |
| `lean/OAI/Probability/SKSupport/Main.lean` | `754afb2758e552895c41a93c867007cf04a35cbd` | `99bee3ef9c623855a5c0194b07b4ddb47ac76c3a3ff5b925c0ffa9b6ffd68cc6` |
| `lean/OAI/Probability/SKSupport/Model.lean` | `4ad79e01ced7bd414ead755185c49a2ce22911ce` | `c72e9e5f248caa916cdc03bc307a00edf889db75170fa851fea54ff5d2cc1a10` |
| `lean/OAI/Probability/SKValue/Main.lean` | `0fcd7ca01b0f99b90f579f69a7bed99074bcdd99` | `390733e213a313ee1203cfec1be71022a601ee338b2c06202aae0bae75f83cb2` |
| `lean/OAI/Probability/SKValue/Model.lean` | `f0cc58f200a7e23fa7f43110dcd6e0794591dfce` | `5be7a2d9b1b1ae5e6677cace4d3a53bd13ac91f41e9984338cebe4ce8f2a78de` |
| `lean/docs/071.md` | `8b70ae0527122dc10c3ce867a90e5ddea7f712e0` | `4e00731663104eef9e833f3e0a3ab3a588d795818a1e335e9b89a441cb8d8d9d` |
| `lean/docs/084.md` | `007836d73009740dd7dc474c451e40014a2f5b7b` | `f99894e7555f06b3f19195bc893e910884cd473755286e6006a6b96aae5ec01f` |
| `lean/docs/110.md` | `d9bebba8e2785d6ccab8d11a2fd98f25e3b8731c` | `398ad379c334661bdba0c43c96f500483c18f73efb94123e79a79cd7b76c8afc` |
| `lean/docs/115.md` | `1aa44edde15aa918b1f0773087ebfb3e98df810c` | `7503f6655041af845dd16fb16746316e877356e75bcb3793ba68917585e02fb6` |
| `lean/docs/149.md` | `0434973c5a6e5458ffefb3478d83cf810fe25f38` | `97e1aa0f5884acd7606bbd374be3b038ecfd0425ffb9ba74981eb035e83ef15f` |
| `lean/docs/150.md` | `80d46b5297711506dbbaf9de57f75daafe689614` | `290fe54eafbe1c6c4257ffcd09f68f7cebd889bf73e9f2acb65584fd15af62aa` |
| `lean/docs/281.md` | `485fb111fff726999fa12dc47c2ce4431f9d2299` | `244155dd6e7310ab65b1b4ec342c499149057fe90ae0aba8340a0c5bd656a072` |
| `lean/docs/371.md` | `c39f2a5798bbc7752b972fc577e7b6bfa0aa1986` | `9e2834733a04bf18f06eaa7f4e62c8b6edc5c4ec24dd87f2f4959ed40d9f5c04` |
| `lean/docs/372.md` | `2d818b463d3b4c98c181639b1b56d300eb3fa445` | `5c6a8e21366181a580d561cfdc50d32306ac2f428ea487084db21bc5d603e3d6` |
| `lean/docs/373.md` | `a79d3c0bfb68fbcca661836b18d03a9744670e99` | `3a6252809a039b974f04e769fbc9c6c018cd2fd86fb861c0106f47571611cc8e` |
| `lean/docs/374.md` | `b7babfc1abbf1b258182e7eab91fbdbe469cdb2f` | `db319fc02b2a12ef2e60b7322c24b50f1ff41c16366da563da9dc9b3f11d0fa5` |
| `preprints/A-counterexample-to-the-Monge-ansatz-for-the-three-marginal-Coulomb-cost-September-25-2026/build/sections/introduction.tex` | `c68e4a68f6368c116589f8353275fab8c1abc012` | `357ddfcc0400da835941a4f9e584b11781e31fcde4abe9de685bef7219d47ed6` |
| `preprints/A-counterexample-to-the-Monge-ansatz-for-the-three-marginal-Coulomb-cost-September-25-2026/build/sections/riesz.tex` | `1dd8b637ff41db5d9d8a17a10568995b7fcf97c6` | `72a5c14573865e258f36d5073aafca05f01ff59c1be7d57a6e1b37def484e66d` |
| `preprints/A-finite-time-singularity-of-Calabi-flow-on-projective-space-September-24-2026/build/sections/compact.tex` | `64410196d0f11fba5ac814ce325ccca24f5554e4` | `cc3e85abfbb32438d6e35ab1c63e7f8d084d33cbda6ae3a673b363455827936f` |
| `preprints/A-finite-time-singularity-of-Calabi-flow-on-projective-space-September-24-2026/build/sections/introduction.tex` | `c502025e11831917b4715ce162759f7ae8922f7d` | `f4be291774a887820f282991b554a24870cf6e0de6a7c6787ba6f622092e3310` |
| `preprints/A-group-without-fixed-price-October-5-2026/build/compression.tex` | `846dbf072ac27c5c911a2de215c0cf6808916270` | `e50593230e86100c675a8021a1ca3d4f0a1993882815595ba3baaa20c8b70572` |
| `preprints/A-group-without-fixed-price-October-5-2026/build/introduction.tex` | `8fe123350cfe90d0793f7ecfefbae6ed1af4dee3` | `6cbfa027e1ddc3efc5dd435347c76c0003f67551749931cf21763e3282cfa1bc` |
| `preprints/A-group-without-fixed-price-October-5-2026/build/rank-surgery.tex` | `8b4e6fa0906b61758012dadc858bca1dbcedc913` | `03f5dedd2fd062a69f6965fa558c5382016c0dad6a308dc834a5d59e537eaf7d` |
| `preprints/Ambiently-homeomorphic-isolated-hypersurface-germs-in-C4-with-multiplicities-four-and-five-September-27-2026/build/sections/01-introduction.tex` | `716afce189428fd4ca15f87215cd7df22a63e252` | `c5a7a3649e46392fdfaf1161b88c07c3468b577b69f020ca77a1f99d3b252e7a` |
| `preprints/Ambiently-homeomorphic-isolated-hypersurface-germs-in-C4-with-multiplicities-four-and-five-September-27-2026/build/sections/04-tube.tex` | `2f48dd5a70d2c751f4d581cb8042c166218fc88e` | `7ef991665af5332453c6328b0c13a72039b3fe32da29ae35c3e8d938e19d364d` |
| `preprints/Ambiently-homeomorphic-isolated-hypersurfaces-of-multiplicities-two-and-three-September-24-2026/build/sections/background.tex` | `8ba39524ad99af4149bfd04855c146d6324db98d` | `b2224a1aec81cc0dfdf6b5be07107d79a4959047dd7538d6e626fdf6f4bba6e5` |
| `preprints/Ambiently-homeomorphic-isolated-hypersurfaces-of-multiplicities-two-and-three-September-24-2026/build/sections/introduction.tex` | `c17f44808c859fdde6976f02ccd5e3db1dad025d` | `bc4e0fccbd95ac9c6b574707fe2e46c04513737fe55c10ef5df46560b263990e` |
| `preprints/An-FPRAS-for-Cell-Bounded-Contingency-Tables-September-24-2026/build/sections/flows.tex` | `3a412f9dc21b22fff4f9b4543d8e7596a5890788` | `07de54a84f723132480bbe349492638e273a80e2184674035c129ee8883c00a8` |
| `preprints/An-FPRAS-for-Cell-Bounded-Contingency-Tables-September-24-2026/build/sections/integer-signatures.tex` | `e5ebb3416dfb04c9407c2f7986645f58d38d6dcc` | `61183a9d38031675829bb2018ec1aa2d65c03d81cd08d93c1730946d543942be` |
| `preprints/An-FPRAS-for-Cell-Bounded-Contingency-Tables-September-24-2026/build/sections/introduction.tex` | `bfec0ddf288fa29053e052dc0ed6c6055ddd583d` | `dcbce0a815f690246a36b1f0d4268d6f4fbce105b0364267d067e642541bb730` |
| `preprints/An-integral-scalar-curvature-bound-for-real-simplicial-volume-October-5-2026/build/sections/01-introduction.tex` | `dd3ff8c29c9669d4eb04b8c1327ba9c93b33e974` | `9892e5f8693d0be2bc88910e034c5f9f92f97b4243bc586f1863167e45676679` |
| `preprints/An-integral-scalar-curvature-bound-for-real-simplicial-volume-October-5-2026/build/sections/02-reduction-detector.tex` | `9519020d8359f03155b9d06c53d5abfdb95be122` | `d62125424964e3143d4715e461f49b5887ab8d46062e0cee598ce0116d911b30` |
| `preprints/An-integral-scalar-curvature-bound-for-real-simplicial-volume-October-5-2026/build/sections/04-entropy.tex` | `16b62b46391b0720c646d0ad0d261b243b996676` | `851c84d0859d541624dd3cd9a2c8e0eb9ad5f9a1a43a8713d21507f70c6546e6` |
| `preprints/Bochner-Riesz-Multipliers-in-Three-Dimensions-September-24-2026/build/sections/01-introduction.tex` | `10cefe747eb4bfe7d0f48643190877cabe233e52` | `454e3b971df9fecd5f5d027190a2be507e88a56ea4cda2c0dfb5d7a7b52e4515` |
| `preprints/Bochner-Riesz-Multipliers-in-Three-Dimensions-September-24-2026/build/sections/02-entropy.tex` | `0a5a56fda4483b3de56b30b3fe9cce6539f07735` | `9637553796d75bc6c6d8e546c73f2dd7e577b383d383e674b78fa600a2f88da9` |
| `preprints/Boundedness-and-persistence-of-weakly-reversible-mass-action-systems-September-25-2026/build/sections/01-introduction.tex` | `1a15087bd27bba24eadfd37dfbe12ad5b91068c1` | `04cd2c4b3d8991748385bfb7d50e3c3815ba4b1c250e38c95f8e672151c8c06a` |
| `preprints/Boundedness-and-persistence-of-weakly-reversible-mass-action-systems-September-25-2026/build/sections/02-affine.tex` | `66ad0e43eb70358c2e8c333da5f1c7db55ecc276` | `15977542a40ca0da44a9e242b71fe94a325ca2eb8dc7dedd47802dcbc2385cbc` |
| `preprints/Boundedness-and-persistence-of-weakly-reversible-mass-action-systems-September-25-2026/build/sections/03-dynamics.tex` | `10465c6aa0daf3f6d84052a86a4429e3fb21be35` | `df33be267c63470aa2ee876bb09e50c44074d0001ab2dadb957f8482d75172a1` |
| `preprints/Ergodicity-of-triangular-billiards-with-an-irrational-angle-September-25-2026/build/source/main.tex` | `fd20bff04432e97f00f645d4a7cd2f4b63d7e451` | `3bdd79233286c91beaf156c66a51396e137108fb1bc3bf8cd2980280f5f0bcff` |
| `preprints/Exact-Uniform-Sampling-of-Contingency-Tables-with-Arbitrary-Margins-September-24-2026/build/sections/algorithms.tex` | `878d6bf097d032795e18c38b5c8755b981b9dd13` | `ed5a846b4d6de2ff2ea2bed21aaa441107115e0a2745328cd3413e5a963c8a46` |
| `preprints/Exact-Uniform-Sampling-of-Contingency-Tables-with-Arbitrary-Margins-September-24-2026/build/sections/introduction.tex` | `9825492b8833df461c6d7e6da3eafdae27210946` | `173a0eaf3df62e2e7833be0b13abbaa4db0650f082c77a3d1faddda9ed65f242` |
| `preprints/Full-support-of-the-zero-temperature-Sherrington-Kirkpatrick-order-parameter-September-27-2026/build/algorithm-application.tex` | `3823b717c87eeaedd20679dc11778dc3262e884b` | `07a7175f47d7d940f263cc76eec11d20faab836be3a7b0e0cff110331fde1a0a` |
| `preprints/Full-support-of-the-zero-temperature-Sherrington-Kirkpatrick-order-parameter-September-27-2026/build/consequences.tex` | `59800609e066e9eff6c33d4d97b5a6f88c415d61` | `8ee82460b3e1b5711c45c35108c4238fabd15031a4908b0467beb5ce071af13a` |
| `preprints/Full-support-of-the-zero-temperature-Sherrington-Kirkpatrick-order-parameter-September-27-2026/build/main.tex` | `eda447c8fa5775178aef007e6a02d705776e6367` | `81883e687493504caf10dbc250a34445eb24b3d3e45322fc02d2b655951e4310` |
| `preprints/Global-Uniqueness-for-the-Smooth-Isotropic-Elasticity-Inverse-Problem-September-24-2026/build/sections/analytic-estimates.tex` | `27bde62301d11eab63c9d78f9c1e61caf31e9af1` | `260ae799948c889ae125b81b756216f3d085cc8c66a5954f575a54055e2c2134` |
| `preprints/Global-Uniqueness-for-the-Smooth-Isotropic-Elasticity-Inverse-Problem-September-24-2026/build/sections/introduction.tex` | `b5aae70c38c80382af23f1c0782aaa8247e65447` | `1472cc03ac1ed0546c0bacec93e0c7820bf15d5e1928af2909515c30f8156687` |
| `preprints/Integer-multiplication-below-n-log-n-September-23-2026/build/sections/00-introduction.tex` | `aa9048eef857c3e694989f5bb5020109e6422502` | `98721f03682ccf1cc7d0850b07adabaa2d8f3afe552e3861753eba9d284d0da0` |
| `preprints/Koebes-Circle-Domain-Conjecture-September-23-2026/build/sections/00-introduction.tex` | `e1340931fa37f8fb1499d4037229755bf2c48fcc` | `6a7ac11107aa590764a69482f63cb74bc93bf0fa24537716980dc5600d5d6413` |
| `preprints/Koebes-Circle-Domain-Conjecture-September-23-2026/build/sections/02-transfer.tex` | `75044e302041abf855ae1c590f2d24222e6f7694` | `024126edd426626318ce54436409f104ce699b5a9851f19dabf692ebff240142` |
| `preprints/Koebes-Circle-Domain-Conjecture-September-23-2026/build/sections/03-barriers.tex` | `506917161260d3abdd71b5a8d4c5d64438f80943` | `627f50bac7605b0e58fdec526a80e61885a7d4e0cfabdc19c7e4e893ad3c7434` |
| `preprints/Modularity-of-elliptic-curves-over-imaginary-quadratic-fields-October-4-2026/build/sections/automorphy-inputs.tex` | `2019c1291d6f02743c25c444bdddf63d0bace373` | `a595a414c000b5d6002b02c4eb68bb372b3258e2e9d0b13b105a5051972d0aec` |
| `preprints/Modularity-of-elliptic-curves-over-imaginary-quadratic-fields-October-4-2026/build/sections/introduction.tex` | `58cd4a6be7340d21b429082ea696ba984d4cbde6` | `506276f0733853241308594e0f8d4de3109cd562398fe3b78037c3d311aaf1ab` |
| `preprints/Positive-scalar-curvature-forces-rational-inessentiality-September-23-2026/build/sections/01-introduction.tex` | `6048f1045211e4063da0824151592107e05c6979` | `ab4c7592d226ae565ebf2e48a543b93bcbbc43ebec785cd6591cd2954ae78eb0` |
| `preprints/Positivity-of-Serres-Intersection-Multiplicity-September-23-2026/build/sections/asymptotic.tex` | `c7bacee58273cee0a1038ac7cd5198bf855f9031` | `2de91a02ed57468d00f0e4dac35e88e1791e336b3ed24c18e6097a87bb70b278` |
| `preprints/Positivity-of-Serres-Intersection-Multiplicity-September-23-2026/build/sections/introduction.tex` | `06d6def95bfc89c9a5ce215f450981a01dbc0a6b` | `2961d556116fc2d879bfb0a0318e624ff23597ff99d1ac35b38fb08a05148209` |
| `preprints/QAOA-attains-the-SK-ground-state-energy-in-the-thermodynamic-first-limit-September-25-2026/build/sections/01-introduction.tex` | `453caa0efc98c73518eb85f3c05bf03743b22e8b` | `b14a192b301cc839f84eeed4b36f6eb0e5842ed1da59cf09af5be37e7d767642` |
| `preprints/QAOA-attains-the-SK-ground-state-energy-in-the-thermodynamic-first-limit-September-25-2026/build/sections/02-foundations.tex` | `5754be6cad8d5b840de87906148835e8e666f32b` | `810bd9c20d6b8dcade6ffff3f69ca13d605faef052047dc371b8235a46728977` |
| `preprints/Removable-Boundaries-and-Rigidity-of-Circle-Domains-September-23-2026/build/sections/introduction.tex` | `0a18f1ff3ff79cdfc887d44283c6140f8a9de1d2` | `c28042c7f533052382320b5ec7ea9d367544169953e04a35bc7ce8dc7009ed5b` |
| `preprints/Removable-Boundaries-and-Rigidity-of-Circle-Domains-September-23-2026/build/sections/sobolev.tex` | `b839a58c0ca25b058ec92ea34cf8a6d199ccffd0` | `1358d44f742c97f44ea7b4375f39bec99e52efe43fc91062813fb3a6a0fa70e2` |
| `preprints/Sharp-One-Third-Stability-of-Brenier-Maps-September-25-2026/build/source/sections/gradient.tex` | `baebc01672a5e6e1e83838192e4fb3a56ab201b6` | `9ea85375b635fd322e71cb7c87cfc015cff8189b2b64fef3a5dbb7a12abba377` |
| `preprints/Sharp-One-Third-Stability-of-Brenier-Maps-September-25-2026/build/source/sections/introduction.tex` | `a3f79cd0ba261e054ad3ebb0a5641453788f20ef` | `73d98e5f63dc7d89b91ccb5f47737458a84a463288651ca83ae02f930c9c8b60` |
| `preprints/Squared-logarithmic-randomized-k-server-on-arbitrary-metrics-September-24-2026/build/source/latex/sections/01_introduction.tex` | `8475496b5fa1bbd98d7d06ebc3b4fe7fccc560f1` | `62579404b0f01a5bc3dc1226ab16c3eb35998ab0dbcba6bba72f7f711011cc16` |
| `preprints/Squared-logarithmic-randomized-k-server-on-arbitrary-metrics-September-24-2026/build/source/latex/sections/03_allocation_data.tex` | `3f3b966541cac3d27e730384896c7c8f7aadf47d` | `51bb610878924c13148b2e1e496f4938571394200d9f136ea33b759ef99d3c7a` |
| `preprints/Squared-logarithmic-randomized-k-server-on-arbitrary-metrics-September-24-2026/build/source/latex/sections/06_pilot.tex` | `7668e68a3b78426b25f6694e1ff4e94a96c78593` | `4c78fabe36211299bdcc1d6dfc9e42375f65ca487538bebb43ea3e38ca36f155` |
| `preprints/Stable-Self-Similar-Blowup-for-a-Supercritical-Defocusing-Schrodinger-Equation-on-the-Torus-September-24-2026/build/main.tex` | `c20c59b8f6fc062601d8cf9cfa7de35180cd25e2` | `226895d4fb9c4574e0b5e0c0903bef5345d62eeec4c4605b13dfb885d088a4fb` |
| `preprints/Stable-Self-Similar-Blowup-for-a-Supercritical-Defocusing-Schrodinger-Equation-on-the-Torus-September-24-2026/build/sections/linear.tex` | `804f4d8a1eed5ff97e0eb326b2cea8cf3d149e88` | `a277b097b5a54447b39553a200d1b90b60c0a16a7909d4d8308b1d609c92883b` |
| `preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-1-le-p-le-2-September-24-2026/build/sections/01-introduction.tex` | `e9de3c5a9bb1b8d57201f9409c9018f1771fb93d` | `4b75ccb13ba6e66a962a467129a16f85e74b539223a371bdc9c68ea8e2ac9d90` |
| `preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-1-le-p-le-2-September-24-2026/build/sections/02-smoothing.tex` | `b191aa7350598b7ecca7e25c07d188e618d9062f` | `96e599cdfca4b525ffef6cabe5711db9aa77b4eb015ec1d56881ca959a4765a6` |
| `preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-1-le-p-le-2-September-24-2026/build/sections/03-low-tools.tex` | `dd9d6a293c988e19821c0293390337e3a8f4a1c6` | `0cfee3ecfa710541d2073d0e3699a2910d9f5d1102fcc539ab10b7ca16278f98` |
| `preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-p-gt-2-September-24-2026/build/sections/01-introduction.tex` | `70bad84550727166c7c8a4f35bde7654da762e7b` | `5373691a991b4673b86eadf2f379c4acbc0caaab7e1a10766a1c5251a2332d71` |
| `preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-p-gt-2-September-24-2026/build/sections/02-smoothing.tex` | `40abafdd2844d66f49ee73e6937c6c7f10131173` | `dc5d33ed7fad30fd02a92d8a5b176b59e1563e7d195607dbaef0b56821bf1b57` |
| `preprints/Strong-diffeomorphic-approximation-in-three-dimensions-for-p-gt-2-September-24-2026/build/sections/07-walls.tex` | `022bca76243ec36426a823f0bd5349570821e69d` | `5b3d8b7e149633d955c1231fbbea736cb33b571528797932466efa506eb9ea82` |
| `preprints/The-Blockwise-Alperin-Weight-Conjecture-September-23-2026/build/sections/consequences.tex` | `a2f1f9ef2d89de808f1dabce3cce4210794b8361` | `a3ebd2a489c5170ed33b463628d87106fbfd9a73914c9b6af7114bd7851c790d` |
| `preprints/The-Blockwise-Alperin-Weight-Conjecture-September-23-2026/build/sections/intro.tex` | `b81984ba8f9b7798f5196eac4adce8020b9b0494` | `2bd331ca61d68a0fc11a236073113c04e985982a2fbf1870d60230219a56982e` |
| `preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/build/sections/01-introduction.tex` | `be9139b7ddd39cf81700cf46c9c1fefc79e1bb97` | `df283b874400b28ad668debe32a00b8921b332ccba9d135a7e97c0ec2252be60` |
| `preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/build/sections/02-categories.tex` | `05551cdc6133ad0878b1aa952ef9d49707afb80f` | `b8544d62cafd1c59099547d8ea393fb8d7dad6170132c66509e664d764953227` |
| `preprints/The-PCP-for-PPAD-conjecture-a-quasilinear-reduction-September-25-2026/build/sections/01-introduction.tex` | `a4ab38db211310e2f24c53472cfa8ebf241b17e0` | `00254ef1735cf9fff38ff3aab7dee047f6d720345eca900d1a404a755b174b25` |
| `preprints/The-PCP-for-PPAD-conjecture-a-quasilinear-reduction-September-25-2026/build/sections/03-outer-codes.tex` | `fef76523dabdee371a5887ba360e6b7d3ae848bc` | `47377c61cdbcac2507a604ef98db436e09cbd3709b2396a55987e7674ae1fb7e` |
| `preprints/The-PCP-for-PPAD-conjecture-a-quasilinear-reduction-September-25-2026/build/sections/05-outer-representation.tex` | `456f82c8434daa0dfef73d3e5cab6f8033750233` | `11ac86db961f99b82c21146e901a4ab6e85184a67d116b4d11141b1c231b4c2d` |
| `preprints/The-dyadic-case-of-the-Erdos-similarity-conjecture-September-25-2026/build/sections/introduction.tex` | `a546a58cae71b7b132f3f0e189a4a81a0d2c4392` | `c26e982dedb26a7a17b8fe91bc45c879d650e9c1fc346cbeffcc129c47df157f` |
| `preprints/The-geometric-case-of-the-Erdos-similarity-conjecture-October-5-2026/build/sections/01-introduction.tex` | `f5b867df4e87772187b0639de90b6a41626331d7` | `d9d640fb2f76bcd727147e5fc9805ab6404eace4a01e0ede2e7cdf1d81f8f45a` |
| `preprints/Uniform-Permanence-in-Weakly-Reversible-Mass-Action-Systems-October-5-2026/build/sections/affine.tex` | `113cae5a7d084779a11ee8b9721c3acdc6ce3538` | `28b8628ce97517025e22d1ac18eabbef39d0b4384f3aa7bad0463b3025d8bec0` |
| `preprints/Uniform-Permanence-in-Weakly-Reversible-Mass-Action-Systems-October-5-2026/build/sections/introduction.tex` | `e1c67222e7c247e2c9ed3daa12858ca181a71f8e` | `73122c3242d7cdcc86a4d50fc3169e1ef79ade9fbf8b0316f0ebd64cec288bb5` |
| `preprints/Uniform-computation-of-the-squared-logarithmic-k-server-bound-September-24-2026/build/source/sections/01-introduction.tex` | `230cf041fa2fd4464d93d068c6bb3afc4abfc033` | `40fcd20a5d130ad572090dffffd054923fe4809a07a3d3282a5b4c8fe281f619` |
| `preprints/Uniform-computation-of-the-squared-logarithmic-k-server-bound-September-24-2026/build/source/sections/02-finite-tables.tex` | `4452ad45b6263e56920c47a5b530988068c8cb99` | `19ba7e9da001217fdbdbe8ada0b4041ba401ed8b93966a81a12f6faf76ad89cb` |
| `preprints/Uniformization-of-complete-Kahler-manifolds-with-positive-bisectional-curvature-September-23-2026/build/sections/ellipsoids.tex` | `664bd10414b5be626b67422be922ce382862cb06` | `fcaa25f242de273c254b21a26ee6574a13d60bdcdb36e1955547c4f6112f3cb1` |
| `preprints/Uniformization-of-complete-Kahler-manifolds-with-positive-bisectional-curvature-September-23-2026/build/sections/flow.tex` | `342168973c7948a2ed8f4cba95cf9dae6bd05f74` | `4cf6bac4e0db6a9da929b91584732c497986c376f69f71560aec9f7e5f4d50ad` |
| `preprints/Uniformization-of-complete-Kahler-manifolds-with-positive-bisectional-curvature-September-23-2026/build/sections/introduction.tex` | `7d6da56aaf5e3017081fd7e1032ea199f06b5b78` | `24ba3760506e3e9ea86e7b0f4240ae5ce1126b0173102f107ee82336cde4d495` |
| `preprints/Weak-mixing-of-triangular-billiards-with-an-irrational-angle-October-5-2026/build/sections/introduction.tex` | `a80940eea29c1d87e83da316e4a984cee91b4b4e` | `404e5756b9dddcee639ce66fe708c61b291b2a1cf2abe4b9b1e7b4de9d8bf3c5` |

## Disposition and cumulative coverage

{'UNFORMALIZED': 13, 'PROPOSITION_LEVEL_ALIGNMENT': 5, 'ASSUMPTION_GAP': 4, 'FULL_SEMANTIC_MATCH_PROVED': 2}. Cumulative after protected admission: 182/372 (54 full,64 aligned,23 gaps,41 no mapped); 190 remaining including separate legacy 342. No fresh compiler replay, proof certification, or campaign-wide theorem validation.
