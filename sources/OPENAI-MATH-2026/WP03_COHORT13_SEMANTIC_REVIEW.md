# WP03 cohort 13: twenty-four-family manuscript-semantic review

Owner: [MATHFORGE #332](https://github.com/grandchallenge/MATHFORGE/issues/332). Upstream openai/math@1581d4cbdd69a0faf34b2089614fe2a814316a6a, tree 45074722c918576d65b4c8be9686c76f508ba696. Protected base dc802eb9fe4b1199e1c33f0f19753af7ca93890a. Scope: selected proposition/model correspondence only; no proof-body adjudication, promotion, or certification.

## Selection and evidence boundary

206 already admitted IDs excluded, plus separate legacy 342. Prior set including 342: 001, 002, 003, 004, 005, 006, 007, 008, 009, 010, 011, 012, 013, 017, 019, 020, 021, 023, 024, 025, 026, 027, 028, 029, 030, 032, 034, 036, 038, 042, 047, 048, 050, 054, 056, 059, 063, 064, 065, 071, 073, 075, 078, 081, 083, 084, 085, 091, 093, 094, 096, 098, 102, 103, 105, 106, 107, 108, 109, 110, 111, 112, 114, 115, 118, 120, 121, 124, 126, 127, 128, 130, 131, 132, 135, 136, 137, 139, 141, 143, 144, 145, 146, 148, 149, 150, 151, 152, 155, 156, 158, 159, 160, 161, 164, 167, 168, 169, 170, 171, 173, 176, 177, 179, 180, 181, 183, 185, 186, 187, 188, 189, 190, 191, 192, 193, 194, 195, 196, 197, 198, 202, 206, 214, 221, 230, 231, 232, 233, 234, 236, 241, 242, 244, 245, 246, 247, 248, 249, 252, 253, 255, 256, 257, 259, 261, 266, 270, 272, 273, 275, 276, 277, 279, 280, 281, 282, 287, 288, 292, 294, 295, 296, 297, 298, 299, 301, 303, 304, 306, 307, 309, 312, 314, 317, 321, 322, 323, 326, 327, 328, 329, 330, 333, 334, 335, 338, 341, 342, 343, 345, 352, 354, 355, 358, 362, 366, 367, 368, 369, 370, 371, 372, 373, 374, 375, 376. 165 nonlegacy families remained; 372 total including 342. No remaining indexed WP02 revision-risk family; three withdrawn source rows have no family IDs. Impact nominations: 039, 087, 116, 269. Ambiguous stratum: first ten remaining numbered-doc families with no source-manifest match, excluding impact nominations, ordered by manuscript count then canonical family ID: 337, 353, 363, 015, 099, 122, 134, 182, 229, 289. Baseline: all 104 remaining families with at most two manuscripts excluding impact and ambiguous strata, ranked by SHA256 of UTF-8 "1581d4cb:WP03-C13:"+ID, lexicographic digest ascending, ID tie break; first ten 208, 201, 178, 051, 060, 349, 356, 066, 319, 219. This is a reproducible conditional stratification, not uniform across 372.

24 distinct families, 52 pinned manuscript entries, 16 numbered docs, 29 configs, 36 unique selected declarations. 8 bounded no-mapping dispositions have neither numbered doc nor direct source-path match. 9 exact-name joins to historical WP01 200-entry receipt index (5 explicit acceptance, 4 without explicit acceptance), 7 distinct receipt ledgers byte-verified. These are historical technical evidence, not semantic equivalence. No fresh Lean build. Source TeX, not rendered PDF, is compared; PDF blob identifies edition. 238 retained source files byte-verified against exact local Git objects, Git blob and SHA256 identities below. Local execution is OS-account only, not independent authentication.

All full matches are model/statement correspondence, not theorem validity. Supporting corollaries outside the selected targets are explicitly distinguished. F066 local compactness lemma is not the uniform complement theorem; F269 unperturbed gap does not establish uniform disorder stability; F363 early continuity and global inequalities do not establish all-time strong continuity and local conservation.

## 015 — Torus-packet equidistribution in prime, quartic, and sextic degrees

ASSUMPTION_GAP. Sep24 prime-degree theorem fixed prime n≥5, totally real K, full Z lattice M and ordered embeddings, multiplier discriminants→∞, complete volume-weighted packet probability→Haar and tight. MainUnconditional.lean both declarations explicitly use d+1 prime≥5, finrank d+1, varying full lattice and ordered embeddings, discriminant and probability limit. Need precise packet measure/volume, Haar and arithmetic order bridge. Oct5 separate quartic theorem primitive totally real fields arbitrary orders, and sextic primitive fields, discriminant→∞, C_c convergence and no escape. Neither degree4 nor6 satisfies prime premise; primitive field does not mean prime degree. Prime5 admissible; degree4/6 excluded regardless of primitiveness. No transport of composite-degree entropy rigidity established.

- Pinned manuscript: `preprints/Equidistribution-of-Prime-Degree-Torus-Packets-with-Arbitrary-Local-Type-September-24-2026/paper.pdf`, Git blob `34cff53f83f86e96120db9f0b5988b4ca46023bc`.
- Pinned manuscript: `preprints/Equidistribution-of-Primitive-Quartic-Torus-Packets-for-Arbitrary-Orders-October-5-2026/quartic-torus-packets.pdf`, Git blob `5e9e9531cda4880ddf4c712e5a5fe42598ee7884`.
- Pinned manuscript: `preprints/Equidistribution-of-Primitive-Sextic-Torus-Packets-October-5-2026/primitive-sextic-torus-packets.pdf`, Git blob `634683e9cd920a8b7d6bd89d04a696e5f46fbaea`.
- Source statement: `preprints/Equidistribution-of-Prime-Degree-Torus-Packets-with-Arbitrary-Local-Type-September-24-2026/build/paper.tex` (label `thm:main`, blob `a6c1ef2081882a4f141b6b9569da289b05d80102`).
- Source statement: `preprints/Equidistribution-of-Primitive-Quartic-Torus-Packets-for-Arbitrary-Orders-October-5-2026/build/manuscript/introduction.tex` (label `thm:main`, blob `2b9af98d05f97ff60baa79bba97a938e33ee9af2`).
- Source statement: `preprints/Equidistribution-of-Primitive-Quartic-Torus-Packets-for-Arbitrary-Orders-October-5-2026/build/manuscript/exterior.tex` (label `thm:exterior-count`, blob `9de8933716a8f7a7a0abea76cf225c16a55ab048`).
- Source statement: `preprints/Equidistribution-of-Primitive-Quartic-Torus-Packets-for-Arbitrary-Orders-October-5-2026/build/manuscript/rigidity.tex` (label `thm:rig-tube-criterion`, blob `05e36e817344699a6ccb3484ccaf9794abe097af`).
- Source statement: `preprints/Equidistribution-of-Primitive-Sextic-Torus-Packets-October-5-2026/build/sections/introduction.tex` (label `thm:main`, blob `4ce645cfd3968647e45d4f92a6668974e24f7272`).
- Source statement: `preprints/Equidistribution-of-Primitive-Sextic-Torus-Packets-October-5-2026/build/sections/combination.tex` (label `thm:full-activity`, blob `f4f82f087a47a8933ca893e26caaa8109195b258`).
- Source statement: `preprints/Equidistribution-of-Primitive-Sextic-Torus-Packets-October-5-2026/build/sections/homogeneous.tex` (label `thm:ekl`, blob `bea7214644a84363422f9add785d199b861d2585`).
- Scope: `lean/docs/015.md` blob `41cb082d16a4e16fada3cca0229ef8b0fa2d467f`.
- Selected `OAI.DukePrimeDegree.prime_degree_packet_measure_equidistribution_unconditional`: config `lean/ComparatorChallenges/DukePrimeDegree.json` blob `24db0a827048331ce887b355ed04875c9810ea59`; configured solution `lean/OAI/NumberTheory/DukePrimeDegree/MainUnconditional.lean` blob `93dcb597c15b04d44730834a5e71dfcc2567e4ee`; actual declaration `lean/OAI/NumberTheory/DukePrimeDegree/MainUnconditional.lean` blob `93dcb597c15b04d44730834a5e71dfcc2567e4ee`. Direct imports inspected: 2.

```lean
theorem prime_degree_packet_measure_equidistribution_unconditional
    (d : ℕ) (hprime : Nat.Prime (d+1)) (hfive : 5 ≤ d+1)
    (K : ℕ → Type u) [∀ i, Field (K i)] [∀ i, NumberField (K i)]
    [∀ i, NumberField.IsTotallyReal (K i)]
    (M : ∀ i, PrimeDegreePackets.FullLattice (d+1) (K i))
    (σ : ∀ i, OrderedEmbeddings (d+1) (K i))
    (hn : ∀ i, Module.finrank ℚ (K i)=d+1)
    (hD : Tendsto (fun i => PrimeDegreePackets.multiplierDiscriminant (M i)) atTop atTop) :
    ∃ ν : Measure (X (d+1)), IsHaarProbability ν ∧
      WeakProbabilityConvergence (fun i => packetMeasure (M i) (σ i)) ν ∧
      IsTightMeasureSet (Set.range (fun i => packetMeasure (M i) (σ i)))
```

- Selected `OAI.DukePrimeDegree.prime_degree_packet_measures_tendsto_haar_unconditional`: config `lean/ComparatorChallenges/DukePrimeDegree.json` blob `24db0a827048331ce887b355ed04875c9810ea59`; configured solution `lean/OAI/NumberTheory/DukePrimeDegree/MainUnconditional.lean` blob `93dcb597c15b04d44730834a5e71dfcc2567e4ee`; actual declaration `lean/OAI/NumberTheory/DukePrimeDegree/MainUnconditional.lean` blob `93dcb597c15b04d44730834a5e71dfcc2567e4ee`. Direct imports inspected: 2.

```lean
theorem prime_degree_packet_measures_tendsto_haar_unconditional
    (d : ℕ) (hprime : Nat.Prime (d+1)) (hfive : 5 ≤ d+1)
    (K : ℕ → Type u) [∀ i, Field (K i)] [∀ i, NumberField (K i)]
    [∀ i, NumberField.IsTotallyReal (K i)]
    (M : ∀ i, PrimeDegreePackets.FullLattice (d+1) (K i))
    (σ : ∀ i, OrderedEmbeddings (d+1) (K i))
    (hn : ∀ i, Module.finrank ℚ (K i)=d+1)
    (hD : Tendsto (fun i => PrimeDegreePackets.multiplierDiscriminant (M i)) atTop atTop)
    (m : ProbabilityMeasure (X (d+1)))
    (hm : IsHaarProbability (m : Measure (X (d+1)))) :
    WeakProbabilityConvergence (fun i => packetMeasure (M i) (σ i))
      (m : Measure (X (d+1)))
```


## 039 — Nagata’s conjecture and maximal Seshadri constants

ASSUMPTION_GAP. Sep23 Nagata every r≥10 very general ordered distinct complex projective plane points, nonempty complement of countably many proper closed subsets, all nonzero effective curves and lower multiplicities, strict sum m_i<d sqrt r. FullNagata coordinates same quantifiers homogeneous nonzero F positive degree; cycles require divisor/polynomial and multiplicity equivalence, Zariski closed relative to configuration open. Additional exists_positive_degree_equation lemma only one bridge. Sep23 maximal Seshadri surfaces actual EventualMaximalSeshadri smooth integral projective Surface over C, ample L, eventual r, very general tuple, nef blowup boundary and sqrt(L²/r) equality. Oct5 two further manuscripts dimension≥3 complex and positive characteristic (latter epsilon_r, not same very-general convention); surface structure explicitly relative dimension2 and base C. Thus no inference of all dimensions/characteristics. P² line through two of r points has d=1,sum2<sqrt r for r≥10; genericity essential, r collinear points would violate. Need scheme blowup intersection and nef bridge, no proof-body adjudication.

- Pinned manuscript: `preprints/Nagatas-Conjecture-for-Plane-Curves-September-23-2026/main.pdf`, Git blob `2ec5820b47f9498fc171c3820c0a8197d4f95903`.
- Pinned manuscript: `preprints/Maximal-Seshadri-Constants-on-Arbitrary-Polarized-Surfaces-September-23-2026/main.pdf`, Git blob `8ea8e51b2f2b18eaabf26a6e45fa02e67e4089cd`.
- Pinned manuscript: `preprints/Maximal-Multipoint-Seshadri-Constants-in-Higher-Dimensions-October-5-2026/main.pdf`, Git blob `4ea2cc3f56ebda507bd51e222bfce466d3b2ecef`.
- Pinned manuscript: `preprints/Maximal-multipoint-Seshadri-constants-in-positive-characteristic-October-5-2026/seshadri-positive-characteristic.pdf`, Git blob `5379b2c7319ec5a0ce9136ea6c92ff92e2716660`.
- Source statement: `preprints/Nagatas-Conjecture-for-Plane-Curves-September-23-2026/build/sections/introduction.tex` (label `thm:main`, blob `05ef18e6e65ab68d25e9ae2686214c5f8e9c448e`).
- Source statement: `preprints/Nagatas-Conjecture-for-Plane-Curves-September-23-2026/build/sections/consequences.tex` (label `cor:fields`, blob `67905b7be2959bb33b82b52db81e257f639bec40`).
- Source statement: `preprints/Nagatas-Conjecture-for-Plane-Curves-September-23-2026/build/sections/consequences.tex` (label `cor:sesha`, blob `67905b7be2959bb33b82b52db81e257f639bec40`).
- Source statement: `preprints/Maximal-Seshadri-Constants-on-Arbitrary-Polarized-Surfaces-September-23-2026/build/sections/introduction.tex` (label `thm:main`, blob `1fd81cace5d34c18722c73ce7943e96f4a3f61cb`).
- Source statement: `preprints/Maximal-Seshadri-Constants-on-Arbitrary-Polarized-Surfaces-September-23-2026/build/sections/compression.tex` (label `cor:surface-transfer`, blob `c194f6d3a29bd96486702ef00901c3fe7d0e4039`).
- Source statement: `preprints/Maximal-Seshadri-Constants-on-Arbitrary-Polarized-Surfaces-September-23-2026/build/sections/lattice.tex` (label `cor:torus-test`, blob `62a20370fc176cace8440796e697f07c9986e28e`).
- Source statement: `preprints/Maximal-Multipoint-Seshadri-Constants-in-Higher-Dimensions-October-5-2026/build/provenance/companion/sections/introduction.tex` (label `thm:main`, blob `1fd81cace5d34c18722c73ce7943e96f4a3f61cb`).
- Source statement: `preprints/Maximal-Multipoint-Seshadri-Constants-in-Higher-Dimensions-October-5-2026/build/sections/introduction.tex` (label `thm:main`, blob `e0710f40ab0ac84ab5a6b3cf423db61d694a1bb1`).
- Source statement: `preprints/Maximal-Multipoint-Seshadri-Constants-in-Higher-Dimensions-October-5-2026/build/provenance/companion/sections/compression.tex` (label `cor:surface-transfer`, blob `c194f6d3a29bd96486702ef00901c3fe7d0e4039`).
- Source statement: `preprints/Maximal-multipoint-Seshadri-constants-in-positive-characteristic-October-5-2026/build/build/sections/01-introduction.tex` (label `thm:main`, blob `dfd79714abcbcb4b71d0777488d6b3c33c35719e`).
- Scope: `lean/docs/039.md` blob `a0287fe5262399b08105a47be6ece7aec89f0212`.
- Selected `OAI.Nagata.Workers.W30.exists_positive_degree_equation_of_homogeneous_cycle`: config `lean/ComparatorChallenges/Nagata.json` blob `954096c84dd43363642bb7fcb48d778c63af7714`; configured solution `lean/OAI/AlgebraicGeometry/PlaneCurves/Nagata.lean` blob `79e90602f8951645bf57c8b94a9cb2ccfb531177`; actual declaration `lean/OAI/AlgebraicGeometry/PlaneCurves/IdealCycles.lean` blob `a3b4306f780cad38649e22fff62e7d0d9c0d6b01`. Direct imports inspected: 1.

```lean
theorem exists_positive_degree_equation_of_homogeneous_cycle
    (D : Ideal TernaryPolynomial →₀ ℕ) (hD0 : D ≠ 0)
    (hD : ∀ I ∈ D.support, I.IsPrime ∧ I ≠ ⊥ ∧ I.IsPrincipal ∧
      I.IsHomogeneous (homogeneousSubmodule (Fin 3) ℂ)) :
    ∃ F : TernaryPolynomial, F ≠ 0 ∧ F.IsHomogeneous F.totalDegree ∧
      0 < F.totalDegree ∧ equationIdealCycle F = D
```

- Selected `OAI.Nagata.nagata_conjecture`: config `lean/ComparatorChallenges/Nagata.json` blob `954096c84dd43363642bb7fcb48d778c63af7714`; configured solution `lean/OAI/AlgebraicGeometry/PlaneCurves/Nagata.lean` blob `79e90602f8951645bf57c8b94a9cb2ccfb531177`; actual declaration `lean/OAI/AlgebraicGeometry/PlaneCurves/Nagata.lean` blob `79e90602f8951645bf57c8b94a9cb2ccfb531177`. Direct imports inspected: 2.

```lean
theorem nagata_conjecture :
    ∀ r : ℕ, 10 ≤ r →
      ∃ E : ℕ → Set (OrderedDistinctPoints r),
        (∀ n, IsConfigurationZariskiClosed (E n) ∧ E n ≠ Set.univ) ∧
        (∃ p : OrderedDistinctPoints r, ∀ n, p ∉ E n) ∧
        ∀ p : OrderedDistinctPoints r, (∀ n, p ∉ E n) →
          ∀ C : Workers.W10.EffectivePlaneCurve, ∀ m : Fin r → ℕ,
            (∀ i, m i ≤ W15.curveOrdinaryMultiplicity C (p.val i)) →
            (∑ i, (m i : ℝ)) <
              (Workers.W10.curveDegree C : ℝ) * Real.sqrt (r : ℝ)
```

- Selected `OAI.Nagata.nagata_conjecture_coordinates`: config `lean/ComparatorChallenges/Nagata.json` blob `954096c84dd43363642bb7fcb48d778c63af7714`; configured solution `lean/OAI/AlgebraicGeometry/PlaneCurves/Nagata.lean` blob `79e90602f8951645bf57c8b94a9cb2ccfb531177`; actual declaration `lean/OAI/AlgebraicGeometry/PlaneCurves/Nagata.lean` blob `79e90602f8951645bf57c8b94a9cb2ccfb531177`. Direct imports inspected: 2.

```lean
theorem nagata_conjecture_coordinates : FullNagata
```

- Selected `OAI.MaximalSeshadri.Geometry.maximalSeshadriConstants`: config `lean/ComparatorChallenges/MaximalSeshadriConstants.json` blob `965f87b11e2f2f3400fdfbbdf2799685dbdd7925`; configured solution `lean/OAI/AlgebraicGeometry/Seshadri/Main.lean` blob `29eb3f52093ba4948b90ab5b97518edfc1969778`; actual declaration `lean/OAI/AlgebraicGeometry/Seshadri/Main.lean` blob `29eb3f52093ba4948b90ab5b97518edfc1969778`. Direct imports inspected: 15.

```lean
theorem maximalSeshadriConstants (S : Surface) (L : LineBundle S.scheme)
    (hL : LineBundle.IsAmple S.scheme L) : EventualMaximalSeshadri S L
```


## 051 — Kobayashi’s canonical-ampleness conjecture

UNFORMALIZED. Sep23 compact connected positive-dimensional Kähler manifold with every holomorphic C→X constant implies ample canonical bundle and hence projective embedding by positive power. Compact genus≥2 Riemann surface is hyperbolic and canonical degree2g−2>0; elliptic curve admits nonconstant entire covering map and trivial canonical bundle. Brody hyperbolicity not simply absence of rational curves. No numbered scope/direct source-path mapping; missing complex analytic, Kähler and ampleness model.

- Pinned manuscript: `preprints/Canonical-ampleness-of-compact-hyperbolic-Kahler-manifolds-September-23-2026/canonical-ampleness.pdf`, Git blob `99b1352482b027f12faa04507f0cacc9a6a73b24`.
- Source statement: `preprints/Canonical-ampleness-of-compact-hyperbolic-Kahler-manifolds-September-23-2026/build/sections/introduction.tex` (label `thm:main`, blob `35063b9f45a1046207e5a8cb346fcba3c6446ffc`).
- Source statement: `preprints/Canonical-ampleness-of-compact-hyperbolic-Kahler-manifolds-September-23-2026/build/sections/consequences.tex` (label `cor:pluricanonical-freeness`, blob `9ec611053911973b17d09d9c6de76f196d4cd7ee`).
- Source statement: `preprints/Canonical-ampleness-of-compact-hyperbolic-Kahler-manifolds-September-23-2026/build/sections/consequences.tex` (label `cor:semialgebraic-product`, blob `9ec611053911973b17d09d9c6de76f196d4cd7ee`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 060 — The Global Spherical Shell conjecture

UNFORMALIZED. Sep24 connected compact complex surface b1=1,b2>0,Kodaira dimension−∞, minimal (no smooth rational −1 curve); open neighborhood U of unit S³ in C² minus0 biholomorphic onto open Sigma⊂X with connected complement. An ordinary smooth embedded 3-sphere or local coordinate ball does not suffice; separating shell can have disconnected complement. b2=0 class VII surfaces outside hypothesis. Missing complex surface, Betti/Kodaira and global biholomorphism/connected complement model. No numbered scope/direct source-path match.

- Pinned manuscript: `preprints/Global-Spherical-Shells-on-Minimal-Surfaces-of-Class-VII-September-24-2026/paper.pdf`, Git blob `4bc93ac0f9e284fee6e2325e7030f5085ba6197d`.
- Source statement: `preprints/Global-Spherical-Shells-on-Minimal-Surfaces-of-Class-VII-September-24-2026/build/paper.tex` (label `thm:main`, blob `f79ccb59553aa128043c866d98f9b5a7ae4824b2`).
- Source statement: `preprints/Global-Spherical-Shells-on-Minimal-Surfaces-of-Class-VII-September-24-2026/build/paper.tex` (label `cor:topology`, blob `f79ccb59553aa128043c866d98f9b5a7ae4824b2`).
- Source statement: `preprints/Global-Spherical-Shells-on-Minimal-Surfaces-of-Class-VII-September-24-2026/build/paper.tex` (label `cor:aspherical-geography`, blob `f79ccb59553aa128043c866d98f9b5a7ae4824b2`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 066 — Bounded klt complements for Fano contractions

ASSUMPTION_GAP. Sep25 bounded klt complements: uniform N(d,epsilon rational>0), normal integral characteristic0 projective surjective contraction with connected fibers, Q-Cartier K_X, epsilon-lc, relative anti-canonical ample, every closed z local effective Q-divisor B with klt and N(K_X+B) integral Cartier linearly trivial. Other Sep25 source uniform tau(d,epsilon real>0) for Fano type contraction positive base dimension, epsilon-lc rational pair and relative -(K+B) nef, nonzero effective Cartier D through z making pair lc after tau pullback; birational complement theorem distinct. Selected CartierSections.isCompact_closedChartFieldRetraction_cone only compactness of normalized weights image under continuous fraction-field retraction on closed etale chart; no contraction, discrepancy, effective divisor or uniform N/tau conclusion. P¹ over point, boundary four distinct points with coefficients 1/2 gives klt degree2 and 2(K+B) trivial, concrete complement, but local compactness alone cannot supply it globally. Positive-dimensional base needed for D. Supporting lemma not principal theorem.

- Pinned manuscript: `preprints/Bounded-klt-complements-for-Fano-contractions-September-25-2026/Bounded-klt-complements-for-Fano-contractions-September-25-2026.pdf`, Git blob `db17f60da8c63c2b2e4789dfd006a58be1b93e84`.
- Pinned manuscript: `preprints/Uniform-Cartier-sections-for-Fano-type-contractions-September-25-2026/Uniform-Cartier-sections-for-Fano-type-contractions-September-25-2026.pdf`, Git blob `f929b9fba10ac5c2ea8bc64460466e5fb3c52960`.
- Source statement: `preprints/Bounded-klt-complements-for-Fano-contractions-September-25-2026/build/sections/discrepancy-push.tex` (label `b:principal-denominators`, blob `20b9b3b129e84f3b8a5201a55de6c151403f9036`).
- Source statement: `preprints/Bounded-klt-complements-for-Fano-contractions-September-25-2026/build/sections/introduction.tex` (label `thm:main`, blob `2757ef5f1ac5c2b7f4a92d4245c1093302cc0400`).
- Source statement: `preprints/Bounded-klt-complements-for-Fano-contractions-September-25-2026/build/sections/introduction.tex` (label `cor:finite-coefficients`, blob `2757ef5f1ac5c2b7f4a92d4245c1093302cc0400`).
- Source statement: `preprints/Uniform-Cartier-sections-for-Fano-type-contractions-September-25-2026/build/sections/introduction.tex` (label `thm:main`, blob `0842c49c1b410a117801873494ebd47224505b8d`).
- Source statement: `preprints/Uniform-Cartier-sections-for-Fano-type-contractions-September-25-2026/build/sections/introduction.tex` (label `thm:birational`, blob `0842c49c1b410a117801873494ebd47224505b8d`).
- Source statement: `preprints/Uniform-Cartier-sections-for-Fano-type-contractions-September-25-2026/build/sections/A-discriminants.tex` (label `cor:A-horizontal-variants`, blob `aaaabdf8499bcf5048fd1ce98a6a3b5b4a39618d`).
- Scope: `lean/docs/066.md` blob `bdd9af20d00812cfb60525374190704cd15bdbfa`.
- Selected `OAI.CartierSections.isCompact_closedChartFieldRetraction_cone`: config `lean/ComparatorChallenges/CartierChartCompactnessSupport.json` blob `b9b3651ebd56b5cd033ad9af2308836d3152db64`; configured solution `lean/OAI/AlgebraicGeometry/CartierSections/ChartCompactness.lean` blob `85e2dc9c5d0ac1a8fcba25e59c5731f4c25ea3e7`; actual declaration `lean/OAI/AlgebraicGeometry/CartierSections/ChartCompactness.lean` blob `85e2dc9c5d0ac1a8fcba25e59c5731f4c25ea3e7`. Direct imports inspected: 2.

```lean
lemma isCompact_closedChartFieldRetraction_cone
    (a : σ → NNReal) (ha : ∀ i, 0 < a i) :
    IsCompact ((fun w : σ → NNReal => fun x : K =>
      closedChartFieldRetraction (σ
```


## 087 — The Mahler conjectures, functional inequalities and polar-product symplectic width

FULL_SEMANTIC_MATCH_PROVED. Three Sep22 principal results. SymmetricMahler coordinatePolar uses sum p_i v_i≤1 for all v∈K; finite-coordinate identification with Euclidean R^n preserves topology, convexity and standard product Lebesgue volume, compact interior body symmetric about zero. IsLinearHanner recursively positive interval, Cartesian products and convex hull of axis copies (join), then linear equivalence, exactly linear Hanner classification; intervals can be normalized by dilation, product/join commute with block linear isomorphisms. GeneralMahler polarAt uses inner(y,x−z)≤1, volumeProduct inf over interior z. Classical Santalo minimizer defining manuscript P(K) attains this infimum; factor vol K>0 independent of z. Equality simplex is convex hull of n+1 affinely independent vertices. Both inequalities same constants and n≥1. SymmetricPolar interior product, capacity pi*(norm q²+norm p²)<c, canonical omega0 inner(vq,wp)−inner(wq,vp), smooth embedding preserving derivative on open ball. Nondegeneracy forces derivative injective; source smooth map on open ball extends as arbitrary function outside, smooth on domain unchanged. Conversely Lean embedding restricts to ordinary symplectic embedding. ENNReal supremum over positive capacities exactly width, value4 with all 0<c<4 realized; does not assert c=4 attained. For [-a,a] polar [-1/a,1/a] product4, simplex in n=1 also constant4; cube and cross-polytope have product4^n/n!. Translation symmetry matters for centered polar, Santalo centering general. Functional and billiard corollaries not separately selected.

- Pinned manuscript: `preprints/The-symmetric-Mahler-conjecture-and-its-equality-cases-September-22-2026/paper.pdf`, Git blob `d124c4468dfada3cb69ccd32d576b808c2a08cb6`.
- Pinned manuscript: `preprints/The-Mahler-Conjecture-for-General-Convex-Bodies-September-22-2026/paper.pdf`, Git blob `be88f07fb7e1ede736dc0cfd2ff2cce30f31ab93`.
- Pinned manuscript: `preprints/Symplectic-Balls-in-Symmetric-Polar-Products-September-22-2026/paper.pdf`, Git blob `ff3e1de8e4d751b9de253fc8053afe2d37d6f555`.
- Source statement: `preprints/The-symmetric-Mahler-conjecture-and-its-equality-cases-September-22-2026/build/sections/introduction.tex` (label `thm:main`, blob `6add39bd8d2370e4a9c406b867df4207459f3239`).
- Source statement: `preprints/The-symmetric-Mahler-conjecture-and-its-equality-cases-September-22-2026/build/sections/introduction.tex` (label `cor:functional-mahler`, blob `6add39bd8d2370e4a9c406b867df4207459f3239`).
- Source statement: `preprints/The-symmetric-Mahler-conjecture-and-its-equality-cases-September-22-2026/build/sections/introduction.tex` (label `cor:entropy-transport`, blob `6add39bd8d2370e4a9c406b867df4207459f3239`).
- Source statement: `preprints/The-Mahler-Conjecture-for-General-Convex-Bodies-September-22-2026/build/sections/00-introduction.tex` (label `thm:mahler`, blob `1d4b1e83a4c3fba5e5fdaf53cfbc1d90343bae52`).
- Source statement: `preprints/The-Mahler-Conjecture-for-General-Convex-Bodies-September-22-2026/build/sections/00-introduction.tex` (label `cor:functional-mahler`, blob `1d4b1e83a4c3fba5e5fdaf53cfbc1d90343bae52`).
- Source statement: `preprints/The-Mahler-Conjecture-for-General-Convex-Bodies-September-22-2026/build/sections/09-consequences.tex` (label `cor:entropy-transport`, blob `13093b433ccf0faa9108d6e48aee0423b73d1250`).
- Source statement: `preprints/Symplectic-Balls-in-Symmetric-Polar-Products-September-22-2026/build/sections/introduction.tex` (label `thm:main`, blob `42a174c723dfb8322baaa7c123252a86d9529d0d`).
- Source statement: `preprints/Symplectic-Balls-in-Symmetric-Polar-Products-September-22-2026/build/sections/approximation.tex` (label `cor:mahler`, blob `8d41b8f9be801339f63810b774bd1331a506b06f`).
- Source statement: `preprints/Symplectic-Balls-in-Symmetric-Polar-Products-September-22-2026/build/sections/approximation.tex` (label `cor:polar-packings`, blob `8d41b8f9be801339f63810b774bd1331a506b06f`).
- Scope: `lean/docs/087.md` blob `52459dc8c7e37b2395a25c903c4edac14b08e032`.
- Selected `OAI.SymmetricMahler.symmetric_mahler`: config `lean/ComparatorChallenges/MahlerConjecture.json` blob `410a7c012b122da7d8a7f78e6214e1f9856e9d9b`; configured solution `lean/OAI/Analysis/Mahler/MainTheorem.lean` blob `d5c55dee7e95a66312217de1f875ea8cb7508e62`; actual declaration `lean/OAI/Analysis/Mahler/MainTheorem.lean` blob `d5c55dee7e95a66312217de1f875ea8cb7508e62`. Direct imports inspected: 2.

```lean
theorem symmetric_mahler {n : ℕ} (hn : 1 ≤ n)
    {K : Set (Fin n → ℝ)} (hK : IsCompact K) (hconv : Convex ℝ K)
    (hsym : ∀ x ∈ K, -x ∈ K) (hint : (interior K).Nonempty) :
    (4:ℝ)^n/(Nat.factorial n:ℝ) ≤
      (volume K).toReal*(volume (coordinatePolar K)).toReal
```

- Selected `OAI.SymmetricMahler.symmetric_mahler_equality`: config `lean/ComparatorChallenges/SymmetricMahlerEquality.json` blob `66a8a1cce3bf09078a04b4f9a2da2174e8d9c3d1`; configured solution `lean/OAI/Analysis/Mahler/Classification.lean` blob `60f060d2ed0bcead291a6223d18cbcbfd14e5732`; actual declaration `lean/OAI/Analysis/Mahler/Classification.lean` blob `60f060d2ed0bcead291a6223d18cbcbfd14e5732`. Direct imports inspected: 1.

```lean
theorem symmetric_mahler_equality {n : ℕ} (hn : 1 ≤ n)
    {K : Set (Fin n → ℝ)} (hK : IsCompact K) (hconv : Convex ℝ K)
    (hsym : ∀ x ∈ K, -x ∈ K) (hint : (interior K).Nonempty) :
    ((volume K).toReal * (volume (coordinatePolar K)).toReal =
      (4 : ℝ)^n / (Nat.factorial n : ℝ)) ↔ IsLinearHanner K
```

- Selected `OAI.GeneralMahler.general_mahler`: config `lean/ComparatorChallenges/GeneralMahler.json` blob `683100b6bbdcf27ab1ee1173b475fedf4df23a34`; configured solution `lean/OAI/Geometry/Convex/GeneralMahler/Theorem.lean` blob `7fed52ac196aa1d561e97cf32ef9abd5624285d9`; actual declaration `lean/OAI/Geometry/Convex/GeneralMahler/Theorem.lean` blob `7fed52ac196aa1d561e97cf32ef9abd5624285d9`. Direct imports inspected: 1.

```lean
theorem general_mahler {n : ℕ} (hn : 1 ≤ n)
    (K : Set (EuclideanSpace ℝ (Fin n)))
    (hcompact : IsCompact K) (hconvex : Convex ℝ K)
    (hinterior : (interior K).Nonempty) :
    ((n : ℝ) + 1) ^ (n + 1) / (Nat.factorial n : ℝ) ^ 2 ≤ volumeProduct K ∧
      (volumeProduct K = ((n : ℝ) + 1) ^ (n + 1) / (Nat.factorial n : ℝ) ^ 2 ↔
        ∃ vertices : Fin (n + 1) → EuclideanSpace ℝ (Fin n),
          AffineIndependent ℝ vertices ∧ K = convexHull ℝ (range vertices))
```

- Selected `OAI.SymmetricPolar.symmetric_polar_main`: config `lean/ComparatorChallenges/SymmetricPolar.json` blob `9fb1ac5bb143503a4fda4c4055d2a890951a62e0`; configured solution `lean/OAI/Geometry/PolarProducts/Main.lean` blob `1b51f466a7102e0851387484f9ed44a0c8e8ff4f`; actual declaration `lean/OAI/Geometry/PolarProducts/Main.lean` blob `1b51f466a7102e0851387484f9ed44a0c8e8ff4f`. Direct imports inspected: 1.

```lean
theorem symmetric_polar_main {n : ℕ} (hn : 2 ≤ n)
    (K : Set (Position n)) (hK : IsSymmetricConvexBody K) :
    gromovWidth (polarProduct K) = 4 ∧
      ∀ c : ℝ, 0 < c → c < 4 →
        HasSymplecticEmbedding (capacityBall n c) (polarProduct K)
```


## 099 — The sharp exponential scale of edit-distance distortion

PROPOSITION_LEVEL_ALIGNMENT. Three Sep27 sources uniform constants all finite alphabets≥2, d large, distortion exp(Theta(sqrt(log d loglog d))), binary fixed-length witness, alphabet supremum; finite circle two lower constructions and deterministic finite-dimensional upper map; tree binary lower. Actual EditDistortion.MainClaim all these global bounds, Words length≤d includes empty, distortion product of two sup ratios of injective maps to real lp1; BinaryWitness finite nonempty common length. Imported EditApproximation/Definitions.lean Step true insertion/deletion/substitution at arbitrary position, inductive Script counts edits; delete-all insert-all proves nonempty attainable length set, natural infimum is min, so exact ordinary distance. FiniteCircle.FullMain two codes, MaskWitness/ExcludedWitness, UniformUpper and alphabetSupremum; TreeEdit binary_lower_bound explicit n≥1,n≤d, cardinal≥2, binary_torus additional. For finite metric set injective f, scaling by maximum inverse ratio normalizes noncontracting and forward Lipschitz constant equals product; conversely normalized embedding gives distortion≤D. Finite-dimensional l1 is subspace of sequence l1; finite image in l1 can approximate all pair distances by truncation uniformly with arbitrarily small relative error, so least infima equal. Remaining finite-circle code and histogram map, deterministic dimension and distortion conventions across three modules need bridge. Distinct single letters distance1 by substitution, not2 as insertion/deletion-only. No computational time assertion for upper map.

- Pinned manuscript: `preprints/Edit-Distance-in-l1-Matching-Bounds-up-to-Constants-in-the-Exponent-September-27-2026/paper.pdf`, Git blob `184426ae7571f0557d33382f9032320d2bfc8f24`.
- Pinned manuscript: `preprints/Finite-Circle-Obstructions-Binary-Codes-and-Histogram-Embeddings-for-Edit-Distance-September-27-2026/paper.pdf`, Git blob `30c268c5a753df9f89204db207d7b17f40539aea`.
- Pinned manuscript: `preprints/Tree-Constructions-for-the-l1-Distortion-of-Binary-Edit-Distance-September-27-2026/paper.pdf`, Git blob `327e58a39a52c0d9b180e1fd7f6b5ff3125cb585`.
- Source statement: `preprints/Edit-Distance-in-l1-Matching-Bounds-up-to-Constants-in-the-Exponent-September-27-2026/build/sections/introduction.tex` (label `thm:main`, blob `80dbe20bf8b1ad921b2e865c5affcbd372658b1c`).
- Source statement: `preprints/Edit-Distance-in-l1-Matching-Bounds-up-to-Constants-in-the-Exponent-September-27-2026/build/sections/upper.tex` (label `thm:or`, blob `4e85bb2e707944df330858c4b5ba5f6aa707891c`).
- Source statement: `preprints/Finite-Circle-Obstructions-Binary-Codes-and-Histogram-Embeddings-for-Edit-Distance-September-27-2026/build/sections/introduction.tex` (label `thm:main`, blob `6a3216f5cc213a3e1827b900048ea3e32829c15a`).
- Source statement: `preprints/Finite-Circle-Obstructions-Binary-Codes-and-Histogram-Embeddings-for-Edit-Distance-September-27-2026/build/sections/coding.tex` (label `code:two-proofs`, blob `0755812d93982299e32a2ccfbf0e692a4e7ea0b8`).
- Source statement: `preprints/Finite-Circle-Obstructions-Binary-Codes-and-Histogram-Embeddings-for-Edit-Distance-September-27-2026/build/sections/upper.tex` (label `upper:uniform`, blob `fad238df5eff18a97dd485cfb88b6830026d3b51`).
- Source statement: `preprints/Tree-Constructions-for-the-l1-Distortion-of-Binary-Edit-Distance-September-27-2026/build/sections/introduction.tex` (label `thm:binary`, blob `c742d6d1c1fb845d28b3cd296f1442ae6c91c9ac`).
- Source statement: `preprints/Tree-Constructions-for-the-l1-Distortion-of-Binary-Edit-Distance-September-27-2026/build/sections/consequences.tex` (label `thm:companion-upper`, blob `75b39a3206ef0e10fe0fab1b26f1b46c7328c900`).
- Source statement: `preprints/Tree-Constructions-for-the-l1-Distortion-of-Binary-Edit-Distance-September-27-2026/build/sections/consequences.tex` (label `cor:matching`, blob `75b39a3206ef0e10fe0fab1b26f1b46c7328c900`).
- Scope: `lean/docs/099.md` blob `037b6f9666df52f97fe0e42a2e3e4d457e588363`.
- Selected `OAI.edit_distance_main`: config `lean/ComparatorChallenges/EditDistance.json` blob `620c985ecca6c8ed9e102eb1b662d59c7bd77741`; configured solution `lean/OAI/Combinatorics/EditDistance/Main.lean` blob `9e95ec49d6406e1d96737c1f2111bcc7919cf72b`; actual declaration `lean/OAI/Combinatorics/EditDistance/Main.lean` blob `9e95ec49d6406e1d96737c1f2111bcc7919cf72b`. Direct imports inspected: 3.

```lean
theorem edit_distance_main : EditDistortion.MainClaim.{u}
```

- Selected `OAI.finiteCircle_fullMain`: config `lean/ComparatorChallenges/FiniteCircle.json` blob `63217370189e3a2a3cae806aa8918712df51572e`; configured solution `lean/OAI/Combinatorics/FiniteCircle/Main.lean` blob `d573b80d920a3c2f93accf29d5ce0137ceb2cbc7`; actual declaration `lean/OAI/Combinatorics/FiniteCircle/Main.lean` blob `d573b80d920a3c2f93accf29d5ce0137ceb2cbc7`. Direct imports inspected: 1.

```lean
theorem finiteCircle_fullMain : FiniteCircle.FullMain
```

- Selected `OAI.TreeEdit.binary_lower_bound`: config `lean/ComparatorChallenges/BinaryEditLower.json` blob `55d6f954146758c0994dd4105032abe3b970919f`; configured solution `lean/OAI/Combinatorics/BinaryEdit/BinaryLowerBound.lean` blob `c77dda89a8b88ed0204fc93c230d173b8a5cb162`; actual declaration `lean/OAI/Combinatorics/BinaryEdit/BinaryLowerBound.lean` blob `c77dda89a8b88ed0204fc93c230d173b8a5cb162`. Direct imports inspected: 2.

```lean
theorem binary_lower_bound :
    ∃ c : ℝ, 0 < c ∧ ∃ d₀ : ℕ, ∀ d : ℕ, d₀ ≤ d →
      ∃ n : ℕ, 1 ≤ n ∧ n ≤ d ∧
        ∃ W : Finset (Word Bool n), 2 ≤ W.card ∧
          growth c d ≤ binarySetDistortion W
```

- Selected `OAI.TreeEdit.binary_torus`: config `lean/ComparatorChallenges/TreeEdit.json` blob `c2910a49767c92e1e161749affb32d61ce6e0487`; configured solution `lean/OAI/Combinatorics/TreeEdit/TorusLowerBound.lean` blob `649f62466d9c857adaa4a53017e2d7a34931b838`; actual declaration `lean/OAI/Combinatorics/TreeEdit/TorusLowerBound.lean` blob `649f62466d9c857adaa4a53017e2d7a34931b838`. Direct imports inspected: 4.

```lean
theorem binary_torus : BinaryLowerBound
```


## 116 — Uniform black-box noncommutative identity testing across characteristics

ASSUMPTION_GAP. Sep24 char0 formula universal rational matrix tuple d≤2ns² (special n=s=1 d=1), polynomial bit construction, entry bit lengths O(log(ns+1)+ns²log(n+1)); actual universal_hitting for arbitrary CharZero field, size≤s and coefficient nonzero, generator entries coerced to F, evaluation nonzero. Sep24 rational-formula hitting list actual RationalHitting.MainStatement uniform Machine, bounded dimension/output encoding/time and Hits for size s; need exact formula size, rational constants/inverse definedness, and finite machine encoding. Oct4 uniform all positive characteristics given prime p binary, n,s unary, tuple dense residues d=O(n³s⁶), polynomial in n+s+log p, nonzero every formula over every F of char p. CharZero excludes char p; rational denominators divisible by p cannot be reduced modulo p. Example scalar formula x+1 over F2 may vanish at x=1 though nonzero polynomial, illustrates field-specific evaluation. No characteristic-independent reduction of char0 tuple established.

- Pinned manuscript: `preprints/Uniform-Matrix-Hitting-Points-in-Every-Positive-Characteristic-October-4-2026/uniform-matrix-hitting-points-positive-characteristic.pdf`, Git blob `be30187300de8b11c6a5b4f62bd3fc611432b1ea`.
- Pinned manuscript: `preprints/One-Rational-Matrix-Hitting-Point-for-Noncommutative-Formulas-September-24-2026/One-Rational-Matrix-Hitting-Point-for-Noncommutative-Formulas-September-24-2026.pdf`, Git blob `1bec5c48fa4f42404dfce31245d307ad5fc61b89`.
- Pinned manuscript: `preprints/Polynomial-Hitting-Lists-for-Noncommutative-Rational-Formulas-September-24-2026/Polynomial-Hitting-Lists-for-Noncommutative-Rational-Formulas-September-24-2026.pdf`, Git blob `ced55bdc7ca5d22f0bae364bd8ea986ef2184670`.
- Source statement: `preprints/Uniform-Matrix-Hitting-Points-in-Every-Positive-Characteristic-October-4-2026/build/sections/introduction.tex` (label `thm:main`, blob `4a798efdc42349bfbe378eede3862750b5cd91b7`).
- Source statement: `preprints/Uniform-Matrix-Hitting-Points-in-Every-Positive-Characteristic-October-4-2026/build/sections/construction.tex` (label `cor:path-programs`, blob `1f8cca2bd8dca8026b18dbc332617465a23af9d9`).
- Source statement: `preprints/Uniform-Matrix-Hitting-Points-in-Every-Positive-Characteristic-October-4-2026/build/sections/order.tex` (label `thm:order`, blob `ab18a99256085b49fddba4c4d8ee2963016733de`).
- Source statement: `preprints/One-Rational-Matrix-Hitting-Point-for-Noncommutative-Formulas-September-24-2026/build/introduction.tex` (label `thm:main`, blob `bbbfbd3ff0bf7ed812cf20d23734ed9dac4bc4d6`).
- Source statement: `preprints/One-Rational-Matrix-Hitting-Point-for-Noncommutative-Formulas-September-24-2026/build/multiplicity.tex` (label `thm:multiplicity`, blob `a2dc878a572f326a042a326c2d6385cbe7fb3f5b`).
- Source statement: `preprints/Polynomial-Hitting-Lists-for-Noncommutative-Rational-Formulas-September-24-2026/build/sections/introduction.tex` (label `thm:main`, blob `62a23dfad01beab83efb0013c922226b3ffc01ad`).
- Source statement: `preprints/Polynomial-Hitting-Lists-for-Noncommutative-Rational-Formulas-September-24-2026/build/sections/generator.tex` (label `cor:pencil-hitting`, blob `61c87b1abf080f127b97cda06ed3131c5abfad33`).
- Source statement: `preprints/Polynomial-Hitting-Lists-for-Noncommutative-Rational-Formulas-September-24-2026/build/sections/rank.tex` (label `cor:rank-detecting-list`, blob `78c166d5c3ffa3efb68ddf09347c8526cf9f4cc0`).
- Scope: `lean/docs/116.md` blob `1adf3a79084ab4062a5556e0c9bbc7fec5d04897`.
- Selected `OAI.NCHitting.universal_hitting`: config `lean/ComparatorChallenges/FormulaHitting.json` blob `1b557550eb85b1f56df5b1edb8d5278e4db2401b`; configured solution `lean/OAI/Algebra/FormulaHitting/Hitting.lean` blob `e1edb8aac4b6401f5d845f1c25e2214d7e2ed7b5`; actual declaration `lean/OAI/Algebra/FormulaHitting/Hitting.lean` blob `e1edb8aac4b6401f5d845f1c25e2214d7e2ed7b5`. Direct imports inspected: 5.

```lean
theorem universal_hitting (n s : ℕ) (hn : 1 ≤ n) (hs : 1 ≤ s)
    (F : Type*) [Field F] [CharZero F] (f : Formula F n)
    (hsize : f.size ≤ s) (hf : ∃ w, f.coeff w ≠ 0) :
    f.eval (Matrix.scalar (Fin (dimension n s)))
      (fun i r q => (generator n s i r q : F)) ≠ 0
```

- Selected `OAI.RationalHitting.main`: config `lean/ComparatorChallenges/RationalHitting.json` blob `c13cb85bb4833ab52f05c20b4576fded30c0f610`; configured solution `lean/OAI/Computability/RationalHitting/Main.lean` blob `e175e44e4ed74294984eb07dab58c5232cc7eed3`; actual declaration `lean/OAI/Computability/RationalHitting/Main.lean` blob `e175e44e4ed74294984eb07dab58c5232cc7eed3`. Direct imports inspected: 1.

```lean
theorem main : MainStatement
```


## 122 — Quantitative trace-reconstruction bounds with a uniform decoder

ASSUMPTION_GAP. Sep24 quantitative lower sample bound for fixed success s∈(0,1], c∈(0,1/(4log2)), any sequence n→∞, q∈(0,1), q³log n→∞; actual three declarations match eventual ENNReal lower bound, superpolynomial one-trace min TV and sample complexity. Model Fin n→Bool masks weighted by product q deleted and 1−q retained, output only ordered retained bits, TV half L1 over all traces. Estimator stochastic kernel all outputs nonnegative sum1, independent masks product; equivalent to arbitrary randomized decoder with no computational bound (sample finite outcome by conditional law), least natural budget or infinity. q=0 gives exact whole word from one sample, outside lower-bound hypothesis. Oct5 uniform randomized multitape decoder with at most ceil(exp(C B(n,p))) traces and all-path polynomial bit work in n+input length+sample bound, for all rational retention p∈(0,1]. Lower bound on information-theoretic sample complexity cannot provide decoder, upper sample or running-time bound. Need exact B and machine construction.

- Pinned manuscript: `preprints/Uniform-quasipolynomial-time-trace-reconstruction-October-5-2026/uniform-trace-reconstruction.pdf`, Git blob `d47b37222a6a49e3b680a6158e6a6d3fa8c05ee0`.
- Pinned manuscript: `preprints/A-latest-anchor-induction-with-spectrally-compact-masks-for-worst-case-trace-reconstruction-October-5-2026/paper.pdf`, Git blob `579d305ba051329cef924c320ab3f1a8b4d14268`.
- Pinned manuscript: `preprints/quantitative-lower-bounds-for-trace-reconstruction-September-24-2026/paper.pdf`, Git blob `6ebe96a5be9a10dc3f8b32c4137638e90218d4bb`.
- Source statement: `preprints/Uniform-quasipolynomial-time-trace-reconstruction-October-5-2026/build/manuscript/main.tex` (label `thm:main`, blob `d7e8ca4834d650385e7b4077dff3d78669ba407b`).
- Source statement: `preprints/Uniform-quasipolynomial-time-trace-reconstruction-October-5-2026/build/manuscript/setup.tex` (label `thm:separation`, blob `8b7ad40250108bd328a0007a69bd40773b797379`).
- Source statement: `preprints/quantitative-lower-bounds-for-trace-reconstruction-September-24-2026/build/sections/introduction.tex` (label `thm:main`, blob `f3ec9956eb880ff56784dfd37ece9c3cc690f06b`).
- Source statement: `preprints/quantitative-lower-bounds-for-trace-reconstruction-September-24-2026/build/sections/introduction.tex` (label `thm:tv`, blob `f3ec9956eb880ff56784dfd37ece9c3cc690f06b`).
- Scope: `lean/docs/122.md` blob `75fee8107664cb88751893f163388ce2b05c5cfb`.
- Selected `OAI.TraceReconstruction.quantitative_sample_lower_bound`: config `lean/ComparatorChallenges/TraceReconstruction.json` blob `734fb3a2e226775e1f9145f0e6f37bb121a1ba32`; configured solution `lean/OAI/Probability/TraceReconstruction.lean` blob `a4f3f0f32540d93a4267678de4330fdacb8e6978`; actual declaration `lean/OAI/Probability/TraceReconstruction.lean` blob `a4f3f0f32540d93a4267678de4330fdacb8e6978`. Direct imports inspected: 2.

```lean
theorem quantitative_sample_lower_bound
    (s c : ℝ) (hs : s ∈ Set.Ioc 0 1)
    (hc : c ∈ Set.Ioo 0 (1 / (4 * Real.log 2)))
    (n : ℕ → ℕ) (q : ℕ → ℝ)
    (hn : Tendsto n atTop atTop)
    (hq : ∀ k, q k ∈ Set.Ioo 0 1)
    (hscale : Tendsto (fun k => (q k) ^ 3 * Real.log (n k)) atTop atTop) :
    ∀ᶠ k in atTop,
      ENNReal.ofReal ((n k : ℝ) ^ (c * Real.log ((q k) ^ 3 * Real.log (n k))))  ≤ 
        sampleComplexity (n k) (q k) s
```

- Selected `OAI.TraceReconstruction.superpolynomial_one_trace`: config `lean/ComparatorChallenges/TraceReconstruction.json` blob `734fb3a2e226775e1f9145f0e6f37bb121a1ba32`; configured solution `lean/OAI/Probability/TraceReconstruction.lean` blob `a4f3f0f32540d93a4267678de4330fdacb8e6978`; actual declaration `lean/OAI/Probability/TraceReconstruction.lean` blob `a4f3f0f32540d93a4267678de4330fdacb8e6978`. Direct imports inspected: 2.

```lean
theorem superpolynomial_one_trace
    (q : ℝ) (hq : q ∈ Set.Ioo 0 1) (C : ℝ) (hC : 0<C) :
    Tendsto (fun n : ℕ=>(n:ℝ)^C*minTraceTV n q) atTop (𝓝 0)
```

- Selected `OAI.TraceReconstruction.superpolynomial_sample_complexity`: config `lean/ComparatorChallenges/TraceReconstruction.json` blob `734fb3a2e226775e1f9145f0e6f37bb121a1ba32`; configured solution `lean/OAI/Probability/TraceReconstruction.lean` blob `a4f3f0f32540d93a4267678de4330fdacb8e6978`; actual declaration `lean/OAI/Probability/TraceReconstruction.lean` blob `a4f3f0f32540d93a4267678de4330fdacb8e6978`. Direct imports inspected: 2.

```lean
theorem superpolynomial_sample_complexity
    (q : ℝ) (hq : q ∈ Set.Ioo 0 1) (s : ℝ) (hs : s ∈ Set.Ioc 0 1)
    (C : ℝ) (hC : 0 < C) :
    Tendsto
      (fun n : ℕ => sampleComplexity n q s / ENNReal.ofReal ((n : ℝ) ^ C))
      atTop (𝓝 ⊤)
```


## 134 — Generalized star height at most three

FULL_SEMANTIC_MATCH_PROVED. Three Sep25 manuscripts bounds 13,4,3 for every regular language on finite alphabet. Actual GeneralizedStarHeight.main finite alphabet arbitrary Type, L.IsRegular⇒HasHeightAtMost L 3. Expression inductive zero empty language, one singleton empty word, letter singleton, union, concatenation, complement relative to all words, Kleene star; recursive language semantics exactly source by structural induction. Height leaves0, binary max, complement unchanged, star increments, equals maximum nested star count by same induction. Every generalized regular expression parsed to this inductive tree and conversely; regularity Mathlib finite automaton language, finite enumeration of alphabet preserves word operations. Existence expression height≤3 equivalent min over heights≤3 (nonempty by Kleene theorem), entails bounds4 and13 by monotonicity. Empty alphabet yields only empty language or {empty word}, height0. For a* expression height1 but complement not extra height, so ordinary star height without complement is different. No exact lower bound of3 or effective polynomial construction asserted.

- Pinned manuscript: `preprints/Finite-Monoid-Computations-and-a-Uniform-Generalized-Star-Height-Bound-September-25-2026/Finite-Monoid-Computations-and-a-Uniform-Generalized-Star-Height-Bound-September-25-2026.pdf`, Git blob `426e5652db54d2abc3474e667b2845f6b0ef2cd3`.
- Pinned manuscript: `preprints/Generalized-Star-Height-at-Most-Four-September-25-2026/Generalized-Star-Height-at-Most-Four-September-25-2026.pdf`, Git blob `3d206b97c1ec5477849912e0447df63394631502`.
- Pinned manuscript: `preprints/Generalized-Star-Height-at-Most-Three-September-25-2026/article.pdf`, Git blob `7aae5967fb8e422afa675d969308ddca54e3c9c2`.
- Source statement: `preprints/Finite-Monoid-Computations-and-a-Uniform-Generalized-Star-Height-Bound-September-25-2026/build/sections/introduction.tex` (label `thm:main`, blob `c62babe3d4ca88b483df209dd6429ea0ffe5fa2d`).
- Source statement: `preprints/Generalized-Star-Height-at-Most-Four-September-25-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `cc12141939f5b92bb27186d5921c1721ae26da36`).
- Source statement: `preprints/Generalized-Star-Height-at-Most-Three-September-25-2026/build/sections/introduction.tex` (label `thm:main`, blob `0e1a32810fcc6473d4022baf087997d946d2f56a`).
- Scope: `lean/docs/134.md` blob `2a8a786d09dd61ebc2700b0c974d551ca911aea9`.
- Selected `OAI.GeneralizedStarHeight.main`: config `lean/ComparatorChallenges/GeneralizedStarHeight.json` blob `e6827da825e0bd15e4b4f0c49d5c176973fb1cda`; configured solution `lean/OAI/Computability/StarHeight/Main.lean` blob `a2248df542f494d30fbfb129c5afa12d7f5b6f16`; actual declaration `lean/OAI/Computability/StarHeight/Main.lean` blob `a2248df542f494d30fbfb129c5afa12d7f5b6f16`. Direct imports inspected: 1.

```lean
theorem main {Alphabet : Type u} [Finite Alphabet] (L : Language Alphabet) (hL : L.IsRegular) :
    HasHeightAtMost L 3
```


## 178 — Deterministic nonbipartite Ramanujan graphs in every fixed degree

UNFORMALIZED. Sep23 each fixed integer d≥3, all sufficiently large even n, one deterministic algorithm outputs explicit adjacency list simple d-regular graph in O_d(n^k_d) bit operations; every adjacency eigenvalue on orthogonal complement of constants strictly between ±2sqrt(d−1). Connectedness follows absence of second eigenvalue d, nonbipartite from absence of −d. K4 d=3 spectrum 3 and −1 triple meets strict inequality but only one size. Existence/nonconstructive or infinitely many sizes weaker than every large even n and polynomial construction. No numbered scope/direct source-path match; missing finite machine, graph and spectral bound model.

- Pinned manuscript: `preprints/Deterministic-nonbipartite-Ramanujan-graphs-in-every-fixed-degree-September-23-2026/paper.pdf`, Git blob `de5b7fe22aab02cabf0e9d8c0bbf82f5582d0aab`.
- Source statement: `preprints/Deterministic-nonbipartite-Ramanujan-graphs-in-every-fixed-degree-September-23-2026/build/sections/introduction.tex` (label `thm:main`, blob `8e852585b860ef526505a8cae6eac39857c15d30`).
- Source statement: `preprints/Deterministic-nonbipartite-Ramanujan-graphs-in-every-fixed-degree-September-23-2026/build/sections/introduction.tex` (label `cor:target-size`, blob `8e852585b860ef526505a8cae6eac39857c15d30`).
- Source statement: `preprints/Deterministic-nonbipartite-Ramanujan-graphs-in-every-fixed-degree-September-23-2026/build/sections/accounts.tex` (label `lem:positive-excess-account`, blob `93e9ffc2b569a8a623c6207e29ae33d04bed7cb7`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 182 — Power savings for intersective polynomial differences and prime arguments

ASSUMPTION_GAP. Sep24 square difference free A⊂[N], absolute c>0,C finite power saving. Actual power_saving all N≥1, finite integer set, IsSquareDifferenceFree forbids a−b=m² for all ordered pairs and m≥1, exactly no positive square absolute difference between distinct points (swap a,b if needed); cardinal and interval same. Oct5 general intersective integer h of degree k≥2 positive leading coefficient, uniform c_k>0 with C_h,N_h dependent on h, nonzero h(N+) differences forbidden. Other Oct5 prime-intersective h and h(prime) differences, constants depending on h. Square polynomial h(t)=t² is one intersective case but not arbitrary h; prime arguments smaller set, e.g. {1,2} avoids all prime-square differences but not square differences. Square result cannot bound larger class of prime-square-free sets. Need polynomial and prime-intersectivity bridges. 

- Pinned manuscript: `preprints/A-power-saving-for-intersective-polynomial-differences-with-an-exponent-depending-only-on-the-degree-October-5-2026/power-saving-intersective-polynomial-differences.pdf`, Git blob `594c10b1c8a7ebafb8b906770e120df0910af4a5`.
- Pinned manuscript: `preprints/A-Power-Saving-for-Polynomial-Differences-at-Prime-Arguments-October-5-2026/prime-argument-polynomial-differences.pdf`, Git blob `a5ad88679a39560bef1e88c75482bf05a050e631`.
- Pinned manuscript: `preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/paper.pdf`, Git blob `18e340e799328d76a864493b806dfd532a0db964`.
- Source statement: `preprints/A-power-saving-for-intersective-polynomial-differences-with-an-exponent-depending-only-on-the-degree-October-5-2026/build/manuscript/sections/introduction.tex` (label `thm:main`, blob `e5db249b0a4de89590e048685326ea3ffe5af9ad`).
- Source statement: `preprints/A-power-saving-for-intersective-polynomial-differences-with-an-exponent-depending-only-on-the-degree-October-5-2026/build/manuscript/sections/lifts.tex` (label `lift:density`, blob `05f963c0536d6da8528d93e3dd8b68c6edf8ebbd`).
- Source statement: `preprints/A-Power-Saving-for-Polynomial-Differences-at-Prime-Arguments-October-5-2026/build/sections/introduction.tex` (label `thm:main`, blob `84b0c227d9054a710de57ec9785b08d0206dbd61`).
- Source statement: `preprints/A-Power-Saving-for-Polynomial-Differences-at-Prime-Arguments-October-5-2026/build/sections/primes.tex` (label `thm:zero-free-input`, blob `0cdefaa47b84cf7fb9b39ad158a2946e96e92ce0`).
- Source statement: `preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/introduction.tex` (label `thm:main`, blob `2c67ac5653ac2144749b4396052036d666042059`).
- Source statement: `preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/induction.tex` (label `thm:functional-decay`, blob `5e0aaf6a30574ed2be62980dda4b06d1c0fc9430`).
- Scope: `lean/docs/182.md` blob `a45c46f701d1428a9006f9082fa583f7093af5db`.
- Selected `OAI.SquareDifference.power_saving`: config `lean/ComparatorChallenges/SquareDifference.json` blob `7c49da84f0272854106666839e78c79a8432326e`; configured solution `lean/OAI/Combinatorics/SquareDifference/Main.lean` blob `0a201cdd58d5cd708528eccc7d0093bbd9483505`; actual declaration `lean/OAI/Combinatorics/SquareDifference/Main.lean` blob `0a201cdd58d5cd708528eccc7d0093bbd9483505`. Direct imports inspected: 1.

```lean
theorem power_saving :
    ∃ c C : ℝ, 0 < c ∧ ∀ N : ℕ, 1 ≤ N → ∀ A : Finset ℤ,
      A ⊆ Finset.Icc 1 (N : ℤ) → IsSquareDifferenceFree A →
        (A.card : ℝ) ≤ C * (N : ℝ) ^ (1 - c)
```


## 201 — A counterexample to Kurosh’s division-ring problem

UNFORMALIZED. Sep23 countable characteristic-zero division ring D with center F, generated as algebra by x,y (also as division ring), infinite F-dimension, every element algebraic over F. A finite-dimensional central division algebra is algebraic but fails infinite dimension; F(t) with designated subfield F is transcendental and its center is itself. If all elements algebraic, inverses of nonzero elements expressible by polynomial from minimal polynomial with nonzero constant, consistent with algebra generation rather than just rational closure. Missing noncommutative division algebra and all-element algebraicity witness; no numbered scope/direct source-path join.

- Pinned manuscript: `preprints/A-Counterexample-to-Kuroshs-Division-Ring-Problem-September-23-2026/paper.pdf`, Git blob `338cb471d5cc9e7fd02b0816035ac1170bb70960`.
- Source statement: `preprints/A-Counterexample-to-Kuroshs-Division-Ring-Problem-September-23-2026/build/sections/introduction.tex` (label `thm:main`, blob `dd6445211fdde0d51776a05061604a5cd2f600b3`).
- Source statement: `preprints/A-Counterexample-to-Kuroshs-Division-Ring-Problem-September-23-2026/build/sections/cyclic-obstruction.tex` (label `thm:cyclic-compatibility`, blob `423de574122da88a2622956c2a9546f8acd4e75f`).
- Source statement: `preprints/A-Counterexample-to-Kuroshs-Division-Ring-Problem-September-23-2026/build/sections/lifting.tex` (label `thm:lifting`, blob `2668bfe3f484a2bfec0e360dce555b2a6f927e43`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 208 — Finite symmetric tensor categories and the Verlinde tower

UNFORMALIZED. Sep24 every prime p and algebraically closed characteristic-p field k, finite symmetric tensor category C admits fiber functor to some finite Ver_{p^n}(k), n≥1. Identity on target category illustrates special case. Ordinary vector-space fiber functor is a different assertion; exact faithful symmetric monoidal functor needs compatibility of tensor, braiding and unit, not just linear functor. Incompressible classification and characteristic-two uniqueness additional corollaries. No numbered scope/direct source-path join; missing finite tensor category, Verlinde tower and exact functor model.

- Pinned manuscript: `preprints/Fiber-functors-for-finite-symmetric-tensor-categories-in-positive-characteristic-September-24-2026/paper.pdf`, Git blob `326f3213372fb58a7cd8cf32bbb9611a79aba840`.
- Source statement: `preprints/Fiber-functors-for-finite-symmetric-tensor-categories-in-positive-characteristic-September-24-2026/build/sections/introduction.tex` (label `thm:main`, blob `31139f905951450091780f95e7b118a4b2d86e44`).
- Source statement: `preprints/Fiber-functors-for-finite-symmetric-tensor-categories-in-positive-characteristic-September-24-2026/build/sections/consequences.tex` (label `cor:incompressible-classification`, blob `85e006aea5069dd3f511c0d800b5090ce0af94b4`).
- Source statement: `preprints/Fiber-functors-for-finite-symmetric-tensor-categories-in-positive-characteristic-September-24-2026/build/sections/consequences.tex` (label `cor:characteristic-two-uniqueness`, blob `85e006aea5069dd3f511c0d800b5090ce0af94b4`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 219 — GOE bulk universality for regular graphs with weak Anderson disorder

UNFORMALIZED. Two Sep23/Oct5 manuscripts. Fixed d≥3 uniform simple d-regular graphs, all admissible n>d, nd even, fixed E strictly within bulk, Laplace functional of rescaled eigenvalue point process converges to same-size GOE. Oct5 independent weak disorder with fixed w>0 sufficiently small depending d,kappa, positive continuous density of states on trimmed bulk, rescaling n*rho(E), same fixed-energy GOE comparison. Global empirical spectral law alone cannot prove microscopic point statistics: evenly spaced deterministic quantiles of a density converge weakly to that density but have rigid spacings. No n-dependent disorder limit or universality at edges claimed. Missing graph law, spectral point-process and GOE normalization; no numbered scope/direct path join for either manuscript.

- Pinned manuscript: `preprints/Fixed-energy-universality-for-weak-Anderson-disorder-on-random-regular-graphs-October-5-2026/fixed-energy-universality-weak-anderson-disorder-random-regular-graphs.pdf`, Git blob `805ba6d7de0d7ff6f87a93377798678fa85be025`.
- Pinned manuscript: `preprints/GOE-bulk-universality-for-fixed-degree-random-regular-graphs-September-23-2026/paper.pdf`, Git blob `9ecf293d616b8d164d8f926c686128cd2108fa38`.
- Source statement: `preprints/Fixed-energy-universality-for-weak-Anderson-disorder-on-random-regular-graphs-October-5-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `6b5286060ea454dd5a4738495b3497f6f4aaade2`).
- Source statement: `preprints/Fixed-energy-universality-for-weak-Anderson-disorder-on-random-regular-graphs-October-5-2026/build/sections/02-tree.tex` (label `cor:tree-density`, blob `c957bf564ba913349bda56f1d6a45f64a0b8f647`).
- Source statement: `preprints/Fixed-energy-universality-for-weak-Anderson-disorder-on-random-regular-graphs-October-5-2026/build/sections/03-local-law.tex` (label `cor:local-consequences`, blob `ce99a4bc4cd8ddf13ab8bc8952cf09eda6be4318`).
- Source statement: `preprints/GOE-bulk-universality-for-fixed-degree-random-regular-graphs-September-23-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `d2942244079d57da08454aea9afb24de922b2f4d`).
- Source statement: `preprints/GOE-bulk-universality-for-fixed-degree-random-regular-graphs-September-23-2026/build/sections/06-dbm.tex` (label `thm:dbm-input`, blob `2805d724d17d9f28e3b8b05b39eb021c4283213e`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 229 — Exact three- and four-state reconstruction thresholds and four-state tree capacity

ASSUMPTION_GAP. Sep25 symmetric three-state channel diagonal (1+2lambda)/3 and off-diagonal (1−lambda)/3, lambda∈[-1/2,1], regular branching b≥2 and Poisson mean d>1 exact reconstruction iff d lambda²>1 including nonreconstruction at equality. Actual regular_supercritical/poisson_supercritical and TreeClauses variants only sufficient strict inequality, Reconstructs positive limit of advantage; no selected converse. Oct5 four-state ferromagnetic threshold d lambda²≤1 nonreconstruction incl equality, and arbitrary bounded-child infinite rooted tree capacity criterion. Three-state supercritical result not four-state channel; even at lambda=0 root independent of descendants, advantage0; lambda=1 regular tree copies root perfectly. At d lambda²=1 strict premise false, cannot infer zero advantage. Need exact advantage/offspring law and capacity energy model, no SBM recovery corollary inferred.

- Pinned manuscript: `preprints/The-Reconstruction-Threshold-for-the-Ferromagnetic-Four-State-Potts-Model-October-5-2026/four-state-potts.pdf`, Git blob `4a1441f84a34affc6b27127da537c93b74793b76`.
- Pinned manuscript: `preprints/A-Capacity-Criterion-for-Four-State-Potts-Reconstruction-on-Trees-October-5-2026/four-state-capacity.pdf`, Git blob `bd2cde9feb0b1dc3e4637f74585d5033c3368f59`.
- Pinned manuscript: `preprints/The-exact-reconstruction-threshold-for-the-three-state-symmetric-channel-September-25-2026/paper.pdf`, Git blob `68f9dc96e61e0517561555869e6ad85e63d123c4`.
- Source statement: `preprints/The-Reconstruction-Threshold-for-the-Ferromagnetic-Four-State-Potts-Model-October-5-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `78d6055e91c5855af28d8fb03a643de96b010921`).
- Source statement: `preprints/A-Capacity-Criterion-for-Four-State-Potts-Reconstruction-on-Trees-October-5-2026/build/main.tex` (label `thm:main`, blob `90c4681d47201bea1ecc09340035003f20a50378`).
- Source statement: `preprints/The-exact-reconstruction-threshold-for-the-three-state-symmetric-channel-September-25-2026/build/sections/01-introduction.tex` (label `thm:threshold`, blob `dfa2dd02dd97075e6abfc4af4530ac64aebe9282`).
- Source statement: `preprints/The-exact-reconstruction-threshold-for-the-three-state-symmetric-channel-September-25-2026/build/sections/01-introduction.tex` (label `cor:sbm`, blob `dfa2dd02dd97075e6abfc4af4530ac64aebe9282`).
- Scope: `lean/docs/229.md` blob `627566210a40bd915908ff5fbb4d9923fd226415`.
- Selected `OAI.ThreeState.regular_supercritical`: config `lean/ComparatorChallenges/ThreeStateSupercritical.json` blob `e4789b1a164596dd7154844ad98da386b100d043`; configured solution `lean/OAI/Probability/ThreeState/Main.lean` blob `fcdfb5f0cacb148882249426c169b38b92729ac7`; actual declaration `lean/OAI/Probability/ThreeState/Supercritical.lean` blob `db425d942267c4424d32576e24cea60e7f5e9c63`. Direct imports inspected: 2.

```lean
theorem regular_supercritical (b : ℕ) (hb : 2 ≤ b) (lam : ℝ) (h : Admissible lam)
    (hcrit : 1 < (b:ℝ)*lam^2) : Reconstructs (regularAdvantage b lam h)
```

- Selected `OAI.ThreeState.poisson_supercritical`: config `lean/ComparatorChallenges/ThreeStateSupercritical.json` blob `e4789b1a164596dd7154844ad98da386b100d043`; configured solution `lean/OAI/Probability/ThreeState/Main.lean` blob `fcdfb5f0cacb148882249426c169b38b92729ac7`; actual declaration `lean/OAI/Probability/ThreeState/Supercritical.lean` blob `db425d942267c4424d32576e24cea60e7f5e9c63`. Direct imports inspected: 2.

```lean
theorem poisson_supercritical (d : ℝ) (hd : 1 < d) (lam : ℝ) (h : Admissible lam)
    (hcrit : 1 < d*lam^2) : Reconstructs (poissonAdvantage d hd lam h)
```

- Selected `OAI.ThreeState.TreeClauses.Tree.regular_reconstructs_above_KS`: config `lean/ComparatorChallenges/ThreeStateTreeClauses.json` blob `dd792c400944ee1c7238f7b14773505724f8965c`; configured solution `lean/OAI/Probability/ThreeStateClauses/Main.lean` blob `2ae82e84f729678813f3ed15db23cff7c9a1d283`; actual declaration `lean/OAI/Probability/ThreeStateClauses/RegularReconstruction.lean` blob `7105569e95c30848214c890091bce4a7f23782cc`. Direct imports inspected: 3.

```lean
theorem regular_reconstructs_above_KS (b : ℕ) (lam : ℝ) (hlam : Admissible lam)
    (hKS : 1 < (b:ℝ)*lam^2) : Reconstructs lam hlam (PMF.pure b)
```

- Selected `OAI.ThreeState.TreeClauses.Tree.poisson_reconstructs_above_KS`: config `lean/ComparatorChallenges/ThreeStateTreeClauses.json` blob `dd792c400944ee1c7238f7b14773505724f8965c`; configured solution `lean/OAI/Probability/ThreeStateClauses/Main.lean` blob `2ae82e84f729678813f3ed15db23cff7c9a1d283`; actual declaration `lean/OAI/Probability/ThreeStateClauses/PoissonReconstruction.lean` blob `978ac414f30396966974e8cce0b585c3329410a9`. Direct imports inspected: 5.

```lean
theorem poisson_reconstructs_above_KS (d : ℝ≥0) (lam : ℝ) (hlam : Admissible lam)
    (hKS : 1 < (d:ℝ)*lam^2) : Reconstructs lam hlam (poissonPMF d)
```


## 269 — Uniform Laughlin gap and stability under bounded scalar disorder

ASSUMPTION_GAP. Sep24 spherical filled flux Q=3(N−1) uniform H_N,Q≥(1/25)(I−P_L), Fock inequality H_Q²≥gamma H_Q for every 0<gamma<4616733319001/10^14 eventually uniformly Q, charge-neutral consequence. Actual LaughlinGap.MainTarget same coefficient1/25 distanceToLaughlinSq and energy on antisymmetric states; separate Laughlin MainTarget weaker1/100, thm_fock same gammaStar and positive-semidefinite inequality, planar_gap separate fullEnergy/fullSquareNorm statement. Need exact antisymmetric tensor norm, projection to polynomial Laughlin line, interaction normalization and physical Fock-space bridge. Oct5 bounded measurable scalar disorder |phi|≤1, uniform lambda_* and Delta_*>0 independent N, all |lambda|≤lambda_*, spectral gap E1−E0 and unique perturbed ground state. No selected perturbation conclusion. A gap at lambda=0 alone cannot bound perturbation uniformly in N: abstract matrices diag(0,1)+lambda diag(N,0) cross at lambda=1/N; not a physical counterexample. Need uniform locality/Toeplitz perturbation estimate, not ordinary finite-N norm continuity.

- Pinned manuscript: `preprints/Uniform-Stability-of-the-Spherical-Laughlin-Gap-October-5-2026/uniform-stability-spherical-laughlin-gap.pdf`, Git blob `2c3bd1ecb31554b611f624e8b6aacaab645249d8`.
- Pinned manuscript: `preprints/A-Fock-space-inequality-and-the-Laughlin-spectral-gap-September-24-2026/A-Fock-space-inequality-and-the-Laughlin-spectral-gap-September-24-2026.pdf`, Git blob `95188b3657ef7bb67f6d6aa81249ee8356b9a9a3`.
- Source statement: `preprints/Uniform-Stability-of-the-Spherical-Laughlin-Gap-October-5-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `c87353f6752bf9529dae32f4e0d4712b3a46a027`).
- Source statement: `preprints/Uniform-Stability-of-the-Spherical-Laughlin-Gap-October-5-2026/build/sections/02-preliminaries.tex` (label `thm:unperturbed`, blob `5993d2478f83b8e41e8dd62a36a5bfea781d2a59`).
- Source statement: `preprints/Uniform-Stability-of-the-Spherical-Laughlin-Gap-October-5-2026/build/sections/03-locality.tex` (label `locality:basic-interactions`, blob `189a267c3d7fded9b105cba86cbcb663479c8dc0`).
- Source statement: `preprints/A-Fock-space-inequality-and-the-Laughlin-spectral-gap-September-24-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `ca4c9fb728940a87567fc0dc6954b8d7407e2eb6`).
- Source statement: `preprints/A-Fock-space-inequality-and-the-Laughlin-spectral-gap-September-24-2026/build/sections/01-introduction.tex` (label `thm:fock`, blob `ca4c9fb728940a87567fc0dc6954b8d7407e2eb6`).
- Source statement: `preprints/A-Fock-space-inequality-and-the-Laughlin-spectral-gap-September-24-2026/build/sections/06-gap.tex` (label `cor:charge-neutral`, blob `cadd8d2f499095147179bfacd14d97a545406205`).
- Scope: `lean/docs/269.md` blob `7ae324d902f282192afe1e6c4ebdbcba6a16944a`.
- Selected `OAI.LaughlinGap.thm_main`: config `lean/ComparatorChallenges/LaughlinGap.json` blob `0d084b8c12cfe9eebf3325616ac4bb2ec50d7707`; configured solution `lean/OAI/Analysis/LaughlinGap/Main.lean` blob `dc4098415bdd516e6491ec63ef82b953f42d0548`; actual declaration `lean/OAI/Analysis/LaughlinGap/Main.lean` blob `dc4098415bdd516e6491ec63ef82b953f42d0548`. Direct imports inspected: 13.

```lean
theorem thm_main : MainTarget
```

- Selected `OAI.Laughlin.mainTarget_proved`: config `lean/ComparatorChallenges/Laughlin.json` blob `4a7e97904317538cc5b882a01c0531262c1a2672`; configured solution `lean/OAI/Analysis/Laughlin/Main.lean` blob `9f6bb591d42b0f1a5ea3408526e63a8e1927d699`; actual declaration `lean/OAI/Analysis/Laughlin/Main.lean` blob `9f6bb591d42b0f1a5ea3408526e63a8e1927d699`. Direct imports inspected: 3.

```lean
theorem mainTarget_proved : MainTarget
```

- Selected `OAI.LaughlinFock.thm_fock`: config `lean/ComparatorChallenges/LaughlinFock.json` blob `6211041d309797059106e63a072d280f8d96e70d`; configured solution `lean/OAI/Analysis/LaughlinFock/Main.lean` blob `71c0c563ac9b81a59a879dc701fe9d7eed48ef8b`; actual declaration `lean/OAI/Analysis/LaughlinFock/Main.lean` blob `71c0c563ac9b81a59a879dc701fe9d7eed48ef8b`. Direct imports inspected: 27.

```lean
theorem thm_fock (γ : ℝ) (_hγ : 0 < γ) (hγStar : γ < gammaStar) :
    ∃ Qγ : ℤ, 1 ≤ Qγ ∧ ∀ Q : ℤ, Qγ ≤ Q → FockInequality Q.toNat γ
```

- Selected `OAI.Laughlin.planar_gap`: config `lean/ComparatorChallenges/LaughlinPlanar.json` blob `a7600f4f7f8aebfeb1ddeaaa10fff1e67fa893fe`; configured solution `lean/OAI/Analysis/Laughlin/UniformGap.lean` blob `aad1bf4c9a3157151db98b0718a8118055d5c3e8`; actual declaration `lean/OAI/Analysis/Laughlin/UniformGap.lean` blob `aad1bf4c9a3157151db98b0718a8118055d5c3e8`. Direct imports inspected: 3.

```lean
theorem planar_gap {N : ℕ} (ψ : Planar.HomogeneousState N) :
    ENNReal.ofReal gammaStar * Planar.fullEnergy ψ≤Planar.fullSquareNorm ψ
```


## 289 — Strong Kadison–Kastler stability and its spatial boundaries

ASSUMPTION_GAP. Sep23 universal strong KK stability for unital von Neumann algebras on any complex Hilbert space, ∀epsilon>0 ∃delta>0 common, symmetric Hausdorff distance between closed unit balls <delta gives unitary conjugacy within epsilon of identity. Actual UniversalStrongStability and NearConjugacy exactly this proposition, need von Neumann algebra, unit-ball and unitary representation model. Oct5 near inclusions M→N with one-sided defect→0 but every spatial embedding unitary bounded away from identity; distinct Oct5 norm-separable unital C*-algebras A,B arbitrarily close with A''=B'' yet no spatial conjugacy. One-sided proximity weaker than symmetric, and norm-closed C*-algebra need not equal bicommutant; hence no contradiction from statements alone. Scalars contained in B(H) have zero one-sided defect but reverse defect positive for dim≥2. Same M=N trivial u=1. Neither negative manuscript selected.

- Pinned manuscript: `preprints/Universal-strong-Kadison-Kastler-stability-September-23-2026/paper.pdf`, Git blob `6970f8e77250d64f6321e8d7727b931524e375f8`.
- Pinned manuscript: `preprints/Near-Inclusions-of-von-Neumann-Algebras-Without-Small-Spatial-Embeddings-October-5-2026/near-inclusions.pdf`, Git blob `d5c75dcb9372c4775729707c59a6a5895b891c1e`.
- Pinned manuscript: `preprints/Close-Separable-Cstar-Algebras-Without-Spatial-Conjugacy-October-5-2026/paper.pdf`, Git blob `308d1215d45be1c6027b9c0066ef8ac7333f7338`.
- Source statement: `preprints/Universal-strong-Kadison-Kastler-stability-September-23-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `50b24c60258085463fad9420d194367e58edc4bd`).
- Source statement: `preprints/Universal-strong-Kadison-Kastler-stability-September-23-2026/build/sections/02-foundations.tex` (label `thm:amenable`, blob `1dea6e9aec2e2e3dc1c30bc3d2818ae01f1d5d2c`).
- Source statement: `preprints/Universal-strong-Kadison-Kastler-stability-September-23-2026/build/sections/03-amplification.tex` (label `thm:amplification`, blob `19118eb137979c03db262cbb12e191580dd00f96`).
- Source statement: `preprints/Near-Inclusions-of-von-Neumann-Algebras-Without-Small-Spatial-Embeddings-October-5-2026/build/sections/introduction.tex` (label `thm:main`, blob `c190bf1c0c0546e76acfaf6c4d04f84b11914499`).
- Source statement: `preprints/Close-Separable-Cstar-Algebras-Without-Spatial-Conjugacy-October-5-2026/build/main.tex` (label `thm:main`, blob `5484f1140b04a71cb701570d8101e78b1e325a8c`).
- Source statement: `preprints/Close-Separable-Cstar-Algebras-Without-Spatial-Conjugacy-October-5-2026/build/main.tex` (label `cor:obstruction`, blob `5484f1140b04a71cb701570d8101e78b1e325a8c`).
- Scope: `lean/docs/289.md` blob `5626f7421f04cffbbe214cc3b8ece7a90aa3db37`.
- Selected `OAI.KadisonKastler.universal_strong_stability`: config `lean/ComparatorChallenges/StrongKadisonKastler.json` blob `7c89a838dbfde3641d7baccd46cc9091df6027ec`; configured solution `lean/OAI/Analysis/KadisonKastler/StrongStability.lean` blob `3b9801f5c687755dfc044513a55497d537c5904c`; actual declaration `lean/OAI/Analysis/KadisonKastler/UnconditionalStability.lean` blob `37b3dc5951ae2d4cd13208635ed01ce8cbd9866e`. Direct imports inspected: 2.

```lean
theorem universal_strong_stability : UniversalStrongStability.{u}
```


## 319 — Counterexamples to finite generation at chromatic height two

UNFORMALIZED. Sep26 every sufficiently large prime p connective p-complete spectrum X of exact fp-type2, not in thick subcategory generated by chosen BP<2> completed at p, while finite and ordinary L2 localizations agree and telescopic T(2) and Morava K(2) localizations agree. Thick closure includes generator itself, finite cones, shifts, retracts; failure of finite generation is not just failure of one module presentation. X=generator cannot witness nonmembership. Localized equivalences alone do not determine thick membership of original object. No numbered scope/direct path match; missing chromatic spectrum, fp-type and thick-category/localization model.

- Pinned manuscript: `preprints/Counterexamples-to-the-Hahn-Wilson-conjecture-at-height-two-September-26-2026/paper.pdf`, Git blob `d30edceb88d859cdf08f5352f911e806ad010485`.
- Source statement: `preprints/Counterexamples-to-the-Hahn-Wilson-conjecture-at-height-two-September-26-2026/build/main.tex` (label `thm:main`, blob `1232983b9757fad0d6fc659478cd6198e52021a5`).
- Source statement: `preprints/Counterexamples-to-the-Hahn-Wilson-conjecture-at-height-two-September-26-2026/build/sections/comparison.tex` (label `comp:algebraicity`, blob `92eaa5634675eadb631486ce281e170909646007`).
- Source statement: `preprints/Counterexamples-to-the-Hahn-Wilson-conjecture-at-height-two-September-26-2026/build/sections/completion.tex` (label `complete:degree-two`, blob `e7f7291e8c82454c66448921ba838f76ee905d63`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 337 — Sharp Cartan–Hadamard isoperimetry and rigidity

ASSUMPTION_GAP. Sep23 CAT(0) sharp filling: proper metric space, n≥2, compactly supported integral n-cycle, integral compactly supported (n+1)-filling mass≤c_n mass(T)^((n+1)/n), coefficient optimal. Actual sharp_integral_filling and coefficient_optimal give these clauses; Model.IsCAT0 geodesic constant speed and squared Euclidean comparison of two rays at common origin. Need identify integral current representation, boundary, mass and coefficient with source Ambrosio–Kirchheim convention. Other Sep23 generalized Cartan–Hadamard theorem smooth complete simply connected dim≥2, sectional curvature≤kappa≤0, all finite-volume finite-perimeter sets, hyperbolic model profile and Euclidean equality rigidity. Integral filling bound implies Euclidean comparison in suitable oriented domain via boundary current and uniqueness top-dimensional compact filling, not automatically sharper hyperbolic profile or equality classification. Euclidean ball radius r has area (n+1)omega_{n+1}r^n and volume omega_{n+1}r^(n+1), yields exact coefficient. Zero current admits zero filling; does not prove sharpness. No general curvature-dependent conclusion inferred.

- Pinned manuscript: `preprints/Generalized-Cartan-Hadamard-isoperimetry-and-Euclidean-equality-rigidity-September-23-2026/paper.pdf`, Git blob `a9867d65d7295363f8d29dead333e942bcd689d4`.
- Pinned manuscript: `preprints/Sharp-integral-fillings-in-CAT(0)-spaces-September-23-2026/paper.pdf`, Git blob `e1d0fabcd46913047c006531d56ef1b0d12d7076`.
- Source statement: `preprints/Generalized-Cartan-Hadamard-isoperimetry-and-Euclidean-equality-rigidity-September-23-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `bd55f7a766bfa5ae72b8ffc46e809ff3e54dc612`).
- Source statement: `preprints/Generalized-Cartan-Hadamard-isoperimetry-and-Euclidean-equality-rigidity-September-23-2026/build/sections/01-introduction.tex` (label `thm:equality`, blob `bd55f7a766bfa5ae72b8ffc46e809ff3e54dc612`).
- Source statement: `preprints/Generalized-Cartan-Hadamard-isoperimetry-and-Euclidean-equality-rigidity-September-23-2026/build/sections/01-introduction.tex` (label `cor:model-ball-spectral`, blob `bd55f7a766bfa5ae72b8ffc46e809ff3e54dc612`).
- Source statement: `preprints/Sharp-integral-fillings-in-CAT(0)-spaces-September-23-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `243910c9d900228190067f1ae30bc4c24cdb43b5`).
- Source statement: `preprints/Sharp-integral-fillings-in-CAT(0)-spaces-September-23-2026/build/sections/01-introduction.tex` (label `cor:cartan-hadamard`, blob `243910c9d900228190067f1ae30bc4c24cdb43b5`).
- Source statement: `preprints/Sharp-integral-fillings-in-CAT(0)-spaces-September-23-2026/build/sections/02-currents.tex` (label `thm:current-background`, blob `ebd2380216a276181318775d6f3c8cc963453ce1`).
- Scope: `lean/docs/337.md` blob `3b520f51b57819294274727bc05c8fb425021e3e`.
- Selected `OAI.SharpIntegralFillings.coefficient_optimal`: config `lean/ComparatorChallenges/FillingCoefficient.json` blob `721ea423293d80349672a00d6537c26836688c00`; configured solution `lean/OAI/Geometry/IntegralFillings/Main.lean` blob `feb049b00e7c1062f2a13d5849f3f9306409bdbe`; actual declaration `lean/OAI/Geometry/IntegralFillings/Main.lean` blob `feb049b00e7c1062f2a13d5849f3f9306409bdbe`. Direct imports inspected: 10.

```lean
theorem coefficient_optimal (n : ℕ) (hn : 2 ≤ n) :
    ∃ T : IntegralCurrent (Euc (n + 1)) n,
      CompactlySupported T.val ∧ IsCycle T.val ∧ 0 < mass T.val ∧
      ∀ S : IntegralCurrent (Euc (n + 1)) (n + 1),
        CompactlySupported S.val → boundarySucc S.val = T.val →
        fillingCoefficient n * (mass T.val) ^ fillingPower n ≤ mass S.val
```

- Selected `OAI.CAT0Fillings.sharp_integral_filling`: config `lean/ComparatorChallenges/SharpCAT0Filling.json` blob `13e88c2beb05aac16d7a949c8d4cabf2e385be9f`; configured solution `lean/OAI/Geometry/CAT0Fillings/Main.lean` blob `a1cf3ce5de6634e0ad3d0ee674a4869cd36ddd3a`; actual declaration `lean/OAI/Geometry/CAT0Fillings/Main.lean` blob `a1cf3ce5de6634e0ad3d0ee674a4869cd36ddd3a`. Direct imports inspected: 48.

```lean
theorem sharp_integral_filling
    (X : Type u) [MetricSpace X] [MeasurableSpace X] [BorelSpace X] [ProperSpace X]
    (hX : IsCAT0 X) (n : ℕ) (hn : 2 ≤ n) (T : IntegralCurrent X n)
    (hTc : CompactlySupported T.val) (hTz : IsCycle T.val) :
    ∃ S : IntegralCurrent X (n + 1), CompactlySupported S.val ∧
      boundarySucc S.val = T.val ∧
      mass S.val ≤ fillingCoefficient n * (mass T.val) ^ fillingPower n
```


## 349 — The Solomon–Yau least-volume conjecture

UNFORMALIZED. Sep23 all closed connected smooth m≥2 manifolds minimally immersed in unit S^(m+1), image not totally geodesic implies induced volume at least a_m, minimum over Clifford products S^k(sqrt(k/m))×S^(m−k)(sqrt((m−k)/m)) for 1≤k<m. Volume counts immersion multiplicity, not merely image Hausdorff measure. Equator excluded; m=2 Clifford torus radii 1/sqrt2 gives 2pi² versus equator4pi. Immersed rather than only embedded hypothesis. Missing minimal immersion/induced volume and sharp lower bound model; no numbered scope/direct path match.

- Pinned manuscript: `preprints/The-Solomon-Yau-least-volume-theorem-September-23-2026/paper.pdf`, Git blob `cfe74fa61837000412a59de6e4ace29bedd85f1c`.
- Source statement: `preprints/The-Solomon-Yau-least-volume-theorem-September-23-2026/build/sections/introduction.tex` (label `thm:volume`, blob `873062989ce27235f73070a1660193f07e7840db`).
- Source statement: `preprints/The-Solomon-Yau-least-volume-theorem-September-23-2026/build/sections/cones.tex` (label `cor:cones-spherical-output`, blob `5a985beaaf29c27d02da5b184eabc11d318412c1`).
- Source statement: `preprints/The-Solomon-Yau-least-volume-theorem-September-23-2026/build/sections/index.tex` (label `thm:curvature-average`, blob `01e386362d37026e98561d50032d4fec6c0f1a89`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 353 — Affine Bernstein rigidity through dimension nine and a smooth dimension-ten counterexample

ASSUMPTION_GAP. Sep24 dimensions3–9 nonempty open convex Ω, smooth u positive definite Hessian, affine maximal PDE, Euclidean induced graph completeness; conclude Ω=R^n and quadratic with positive definite symmetric A, affine paraboloid image. Actual affine_bernstein same signature, Basic.lean weight det Hessian^(-(n+1)/(n+2)), cofactor det*inverse, sum products; graphPathLength integral sqrt(norm derivative²+(Du derivative)²), not product max norm. C¹ paths have same length infimum as piecewise C¹ by smooth endpoint reparametrization and concatenation, completeness sequential path metric. Coordinate differential identifies Hessian; domain convex ensures finite path distances. Quadratic |x|²/2 has constant Hessian and weight, complete graph by Euclidean lower length and local upper bound. Oct5 smooth nonquadratic positive definite entire solution n=10, exponent−11/12, not selected. Exclusion of n=10 from rigidity range does not establish counterexample there. No proof-body verdict.

- Pinned manuscript: `preprints/Smooth-Nonquadratic-Affine-Maximal-Graph-in-Dimension-Ten-October-5-2026/affine-maximal-dimension-ten.pdf`, Git blob `4e8ed2effbc2e0ddb6b838ff1156908997590714`.
- Pinned manuscript: `preprints/The-affine-Bernstein-theorem-in-dimensions-three-through-nine-September-24-2026/main.pdf`, Git blob `4fa6a9fb1488b9fe08919f3fac6486185e009a91`.
- Source statement: `preprints/Smooth-Nonquadratic-Affine-Maximal-Graph-in-Dimension-Ten-October-5-2026/build/source/main.tex` (label `thm:main`, blob `65710f4480101801551792f15d82b18db95dca13`).
- Source statement: `preprints/The-affine-Bernstein-theorem-in-dimensions-three-through-nine-September-24-2026/build/main.tex` (label `thm:main`, blob `98e35f213792d604484fd5141d71b93103a2ae68`).
- Source statement: `preprints/The-affine-Bernstein-theorem-in-dimensions-three-through-nine-September-24-2026/build/sections/geometry.tex` (label `cor:normalized-fibers`, blob `b02c890d2b5144d174be9920714ce3dc97483483`).
- Source statement: `preprints/The-affine-Bernstein-theorem-in-dimensions-three-through-nine-September-24-2026/build/sections/rigidity.tex` (label `thm:tw-interior`, blob `faa391e42a7963c1ff3c5a145e4a43053e322025`).
- Scope: `lean/docs/353.md` blob `f397f0b8b6417831c6e91065a04ea172fbf8c307`.
- Selected `OAI.AffineBernstein.affine_bernstein`: config `lean/ComparatorChallenges/AffineBernstein.json` blob `71d96afa3727b719d9c90fd988e6d551bc35b285`; configured solution `lean/OAI/Analysis/AffineBernstein/Main.lean` blob `888170d4cab7a681f93faa64e3856a44ab1a915a`; actual declaration `lean/OAI/Analysis/AffineBernstein/Main.lean` blob `888170d4cab7a681f93faa64e3856a44ab1a915a`. Direct imports inspected: 4.

```lean
theorem affine_bernstein
    (n : ℕ) (hn₃ : 3 ≤ n) (hn₉ : n ≤ 9)
    (Ω : Set (Space n)) (hΩne : Ω.Nonempty) (hΩopen : IsOpen Ω)
    (hΩconvex : Convex ℝ Ω) (u : Space n → ℝ)
    (hu : ContDiffOn ℝ ∞ u Ω)
    (hpos : ∀ x ∈ Ω, (hessian u x).PosDef)
    (hmax : AffineMaximalOn Ω u)
    (hcomplete : EuclideanGraphComplete Ω u) :
    Ω = univ ∧
      (∃ (A : Matrix (Fin n) (Fin n) ℝ) (b : Space n) (c : ℝ),
        A.IsSymm ∧ A.PosDef ∧
        ∀ x, u x = (1 / 2 : ℝ) * (∑ i : Fin n, ∑ j : Fin n, x i * A i j * x j)
          + (∑ i : Fin n, b i * x i) + c) ∧
      (∃ e : (Space n × ℝ) ≃ᵃ[ℝ] (Space n × ℝ),
        e '' standardParaboloid n = graph Ω u)
```


## 356 — Gigli’s characterization of Alexandrov curvature

ASSUMPTION_GAP. Sep24 weak Hessian theorem bounded globally Lipschitz F, bounded continuous G, full-support RCD(K,N), 1<N<∞, weak Hessian bound for compactly supported test g and nonnegative Lipschitz compact h, every constant-speed minimizing geodesic distributional second derivative≤ell²G∘sigma. Actual every_geodesic explicit CompleteSpace, separability, Borel measure finite on bounded sets, full support RCD and WeakHessianUpperBound implies CurveSecondDerivativeBound. Need exact RCD unreduced CD, Cheeger energy, test class and distribution convention, finite-on-bounded assumption transport. Other Sep24 Gigli characterization equivalence n-dimensional Alexandrov curvature≥kappa iff Hausdorff-measure RCD((n−1)kappa,n) plus distributional curvature tensor inequality. Selected weak Hessian result is supporting theorem, no curvature tensor or both directions. Euclidean F constant,G=0 gives zero curve derivative; F bounded Lipschitz alone need not satisfy arbitrary upper Hessian bound. No full characterization inferred.

- Pinned manuscript: `preprints/Giglis-distributional-curvature-characterization-of-Alexandrov-spaces-September-24-2026/main.pdf`, Git blob `720b5625aaf8d584fb4bc459f5e93b3ed9c74c17`.
- Pinned manuscript: `preprints/Weak-Hessian-bounds-along-every-geodesic-in-RCD-spaces-September-24-2026/weak-hessian-geodesics.pdf`, Git blob `a9ec1849a78128609804840e7839abd917c5e69d`.
- Source statement: `preprints/Giglis-distributional-curvature-characterization-of-Alexandrov-spaces-September-24-2026/build/sections/introduction.tex` (label `main:equivalence`, blob `36ee54fe9bc1aa1cd8351566ba5c1017d629b7e0`).
- Source statement: `preprints/Giglis-distributional-curvature-characterization-of-Alexandrov-spaces-September-24-2026/build/sections/comparison.tex` (label `weight:every-geodesic`, blob `20620828e6d6c4da3e47128aebeebf080090e987`).
- Source statement: `preprints/Giglis-distributional-curvature-characterization-of-Alexandrov-spaces-September-24-2026/build/sections/comparison.tex` (label `weight:alexandrov`, blob `20620828e6d6c4da3e47128aebeebf080090e987`).
- Source statement: `preprints/Weak-Hessian-bounds-along-every-geodesic-in-RCD-spaces-September-24-2026/build/sections/introduction.tex` (label `weight:every-geodesic`, blob `3a92b5848b6da295eabc13bfc29d18c698459f61`).
- Scope: `lean/docs/356.md` blob `189cc39d4efb65e2c3ffcda5937338a650e75a27`.
- Selected `OAI.WeakHessian.every_geodesic`: config `lean/ComparatorChallenges/WeakHessian.json` blob `942159005dddd1337ac8a1decb1a874755c03dfd`; configured solution `lean/OAI/Geometry/WeakHessian/Main.lean` blob `a7f5316e9e9494e2ca155cfae3a763b88543a021`; actual declaration `lean/OAI/Geometry/WeakHessian/Main.lean` blob `a7f5316e9e9494e2ca155cfae3a763b88543a021`. Direct imports inspected: 22.

```lean
theorem every_geodesic [CompleteSpace X] [TopologicalSpace.SeparableSpace X]
    (m : Measure X) (K N : ℝ) (hN : 1 < N)
    (hfull : FullSupport m) (hfinite : FiniteOnBoundedSets m) (hrcd : RCD m K N)
    (F G : X → ℝ) (hFbound : BoundedFunction F) (hFlip : GloballyLipschitz F)
    (hGbound : BoundedFunction G) (hGcont : Continuous G)
    (hHess : WeakHessianUpperBound m F G)
    (σ : Curve X) (hσ : IsGeodesic σ) : CurveSecondDerivativeBound F G σ
```


## 363 — Nonuniqueness with local conservation for the hard-sphere Boltzmann equation

ASSUMPTION_GAP. Sep23 global distinct admissible hard-sphere Boltzmann solutions on T³×R³, initial nonnegative finite mass/energy/absolute entropy, bounded velocity support, common positive initial interval strong L1 and gain/loss integrable. Actual nonuniqueness has same initial support, AdmissibleGlobal, StrongEarly T and some t in [0,T] not equal a.e. Admissibility.lean renormalized equation, local mass, total momentum, energy inequality and entropy inequality; StrongEarly eLpNorm continuity and integrability unweighted on boundedTimes T. Oct5 stronger two entropy solutions with local conservation, global C([0,∞);L1), every finite T and every k≥0 velocity-weighted gain/loss integrability and differing on positive spacetime measure. Early strong continuity and time-slice distinction imply positive spacetime measure near a differing time (L1 difference continuous and positive); does not extend continuity or weighted moments globally. Local mass plus global momentum/energy inequality not local momentum/energy conservation. For integrability distinction a radial tail proportional to (1+|v|)^−4 in R³ integrable but first weighted moment diverges; illustrative not solution. Need full collision/renormalization and stronger local conservation identities. 

- Pinned manuscript: `preprints/Nonuniqueness-with-local-conservation-for-the-hard-sphere-Boltzmann-equation-October-5-2026/paper.pdf`, Git blob `23dd2c0f7cdbbee7c360fb2ea2e07b2398812c08`.
- Pinned manuscript: `preprints/Nonuniqueness-for-the-periodic-hard-sphere-Boltzmann-equation-September-23-2026/paper.pdf`, Git blob `653aac461c363560dda1c71c529fd7aceffba737`.
- Source statement: `preprints/Nonuniqueness-with-local-conservation-for-the-hard-sphere-Boltzmann-equation-October-5-2026/build/paper/01-introduction.tex` (label `thm:main`, blob `6719b15488bfa545305891d42a49a32bb6eb572f`).
- Source statement: `preprints/Nonuniqueness-for-the-periodic-hard-sphere-Boltzmann-equation-September-23-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `89c3789911ce6950423182488a60d4968e17a4cb`).
- Source statement: `preprints/Nonuniqueness-for-the-periodic-hard-sphere-Boltzmann-equation-September-23-2026/build/sections/04-jets.tex` (label `jet:survival`, blob `f6b110322653dd4a33767f402510537ac40131c6`).
- Scope: `lean/docs/363.md` blob `d37205c709984e0e43c77af9070a5342cb763d31`.
- Selected `OAI.BoltzmannNonuniqueness.nonuniqueness`: config `lean/ComparatorChallenges/BoltzmannNonuniqueness.json` blob `0935cb442374f1781a9cee5bf3f2c354d665e035`; configured solution `lean/OAI/MathematicalPhysics/Boltzmann/Main.lean` blob `798fe4eb47394f3931cb680d6912193c7a8fd704`; actual declaration `lean/OAI/MathematicalPhysics/Boltzmann/Main.lean` blob `798fe4eb47394f3931cb680d6912193c7a8fd704`. Direct imports inspected: 1.

```lean
theorem nonuniqueness :
    ∃ f₀ : Density, BoundedVelocitySupport f₀ ∧
      ∃ (F G : Evolution) (T : ℝ), AdmissibleGlobal f₀ F ∧ AdmissibleGlobal f₀ G ∧
        StrongEarly T F ∧ StrongEarly T G ∧
        ∃ t ∈ Set.Icc 0 T, ¬(F t =ᵐ[MeasureTheory.volume] G t)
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
- `sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md`: blob `2d2e7d734ea26a96f2090d57d614b3e38365c320`, SHA256 `20d8ed45d45f0991b0f8aef24fc17c1089c3c2420090c385882ea4caeb0dd038`.
- `sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md`: blob `6ed89d52cc87c5e5002247e46f1c477daedca71f`, SHA256 `ea5ac49430f4d1a1325b9d5ad708556c9ef161933bcf38afeccb7ef58ce76b82`.

## Historical WP01 exact-name joins

Only protected historical receipt evidence; no fresh comparator replay. Exit zero without explicit acceptance is not explicit acceptance.
- Index 19: OAI.CartierSections.isCompact_closedChartFieldRetraction_cone; run 40965271530, artifact 12937177645, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_018_019_COMPARATOR_RECEIPT_LEDGER.json` blob `383015fd4b9a82e75eeccd327bffa731268ae6f9`, SHA256 `768ee467a955e31461d02a385db38d881cf8130daf09ae9198afadf4459c06e7`.
- Index 79: OAI.Laughlin.mainTarget_proved; run 41278594136, artifact 13073928215, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_078_080_COMPARATOR_RECEIPT_LEDGER.json` blob `e0a4e7ec95f912051c2dd7d0907429c87afd3050`, SHA256 `52bf62a7830facd284d0c21907c6870d0003752d0e30e6396620a174d18cb23f`.
- Index 95: OAI.MaximalSeshadri.Geometry.maximalSeshadriConstants; run 41338940028, artifact 13096769890, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_094_096_COMPARATOR_RECEIPT_LEDGER.json` blob `b38a803f5ea06d342898f51dbda34da227670b2c`, SHA256 `cecaeac82e06cfde262d76dd98346694553a3bf8d784e7db4d202b122c91ec08`.
- Index 99: OAI.Nagata.nagata_conjecture; run 41341755315, artifact 13098066033, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_097_099_COMPARATOR_RECEIPT_LEDGER.json` blob `66cfefcac701971a8db3a37d0022b4888a933441`, SHA256 `4e41fdf03f33bbb54d3bf5f70248100d523c14e85a8937885520622f767e0044`.
- Index 135: OAI.RationalHitting.main; run 41578119770, artifact 13204983570, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_129_136_COMPARATOR_RECEIPT_LEDGER.json` blob `016c5b92bafd245bfdf0fad636b254e4abcf293f`, SHA256 `85f92be98f7db0575670078d3d90f70ddd65f77bdc365a3c7d5305d7a977e3fe`.
- Index 162: OAI.SymmetricMahler.symmetric_mahler; run 41895509957, artifact 13355787434, hardened exit 0, explicit accepted False; protected ledger `evidence/oai26/wp01/comparator-indexed-162-167-20261104.json` blob `813cc377c510e21d76d45b2256d6640793acd03a`, SHA256 `a6eea9267e6433e092540716c7b968dc87c3779b66e64ef46c33e499c779ca7a`.
- Index 163: OAI.SymmetricMahler.symmetric_mahler_equality; run 41895516142, artifact 13356347964, hardened exit 0, explicit accepted False; protected ledger `evidence/oai26/wp01/comparator-indexed-162-167-20261104.json` blob `813cc377c510e21d76d45b2256d6640793acd03a`, SHA256 `a6eea9267e6433e092540716c7b968dc87c3779b66e64ef46c33e499c779ca7a`.
- Index 164: OAI.SymmetricPolar.symmetric_polar_main; run 41895520737, artifact 13357335571, hardened exit 0, explicit accepted False; protected ledger `evidence/oai26/wp01/comparator-indexed-162-167-20261104.json` blob `813cc377c510e21d76d45b2256d6640793acd03a`, SHA256 `a6eea9267e6433e092540716c7b968dc87c3779b66e64ef46c33e499c779ca7a`.
- Index 188: OAI.WeakHessian.every_geodesic; run 42233746777, artifact 13512841635, hardened exit 0, explicit accepted False; protected ledger `evidence/oai26/wp01/comparator-indexed-188-190-20261106.json` blob `e43bd293e0a8a392fbefd456cc18c7f6dc8bd2ac`, SHA256 `28b7e16af7fb9908fce5fed7b8bac6a3e81c2842c236e22234fffba4e21182d4`.

## Exact source packet manifest

Reproduce by git show REV:PATH; verify git rev-parse REV:PATH and SHA256 of raw bytes. This manifest includes numbered scope, comparator challenge/config, actual declarations and examined model/TeX files. Import dependencies outside retained set not independently audited.

| Path | Git blob | SHA256 |
|---|---|---|
| `lean/ComparatorChallenges/AffineBernstein.json` | `71d96afa3727b719d9c90fd988e6d551bc35b285` | `97d58ff09d48912be30b3a5e5bff6ab42c3d9513093061b9d83f9ca351690c96` |
| `lean/ComparatorChallenges/AffineBernstein.lean` | `1e9622dbdf0411591d6757ab5029296ebc43dd04` | `67061d78f2ae07474c835198ff5b19f41ac3ba4e06d9c6f03443ef68fbc9d2bf` |
| `lean/ComparatorChallenges/BinaryEditLower.json` | `55d6f954146758c0994dd4105032abe3b970919f` | `9adf2e0463ce93df2b14045c7229516428f8c930dfad33a5cb1e90f5449dc095` |
| `lean/ComparatorChallenges/BinaryEditLower.lean` | `9ebbf5f0ddbabc3ad97cabc3e7d69e2ece447a07` | `f23e7d853e4b003ab1334c281754f29caff2dee248ff4bd4b3d2ac06921af40d` |
| `lean/ComparatorChallenges/BoltzmannNonuniqueness.json` | `0935cb442374f1781a9cee5bf3f2c354d665e035` | `9ca37d7988f739deb1edf05a62b1f1bfba0c543a85e68940b1f7b6d97302ab2a` |
| `lean/ComparatorChallenges/BoltzmannNonuniqueness.lean` | `f09a521ed1a5353020f5391772a63593a2ad59d7` | `cbf1d0af983b6ca2971c7ec646740db91cd265e1f3f24a7a5ce04c245bab9791` |
| `lean/ComparatorChallenges/CartierChartCompactnessSupport.json` | `b9b3651ebd56b5cd033ad9af2308836d3152db64` | `242cadf7dd3f4675b1db7043075221e2044ddc7786837ed97971138a31b62c0f` |
| `lean/ComparatorChallenges/CartierChartCompactnessSupport.lean` | `6c79c16e103614b08895c88576d6d23f4d28c8c1` | `05de6915fb577137d01be2fcaab5ebcc252d80f628ffb913bea4bef87b54ea64` |
| `lean/ComparatorChallenges/DukePrimeDegree.json` | `24db0a827048331ce887b355ed04875c9810ea59` | `1e365bb14f0d1c1e12bffc592ba31509a42bbb3b11b322ec00d7f5746d9fc5e8` |
| `lean/ComparatorChallenges/DukePrimeDegree.lean` | `47ad89df9fa87c19d5f4fad08d0361336a3a30ab` | `a6a7425910ce1b6b486efc1fe05d0c262c523635eeef0a14481741557a1c966d` |
| `lean/ComparatorChallenges/EditDistance.json` | `620c985ecca6c8ed9e102eb1b662d59c7bd77741` | `d67ebdf3b9eb2a626f0acbba371e6d4fc2d9ddc5dfc1002aeb7a73bfd8843b68` |
| `lean/ComparatorChallenges/EditDistance.lean` | `0c4829804568035424bb26401e6adf0f55b7cf0b` | `591d428e7f1bfabf8ce1341c0e811d20aad81a8fdfdfadebead801f61e53a73e` |
| `lean/ComparatorChallenges/FillingCoefficient.json` | `721ea423293d80349672a00d6537c26836688c00` | `22cf28a9f081d5583ecde3ead05c5fbb79e1d125b7a7021067d9462129f81f1f` |
| `lean/ComparatorChallenges/FillingCoefficient.lean` | `8453c2497c1278e5224b3e08cfced6debe018829` | `e03852c06bde2dc6faa13d797350003553f0b048d2329854a99a98fd781125fc` |
| `lean/ComparatorChallenges/FiniteCircle.json` | `63217370189e3a2a3cae806aa8918712df51572e` | `903ca0fc5e5fa2eb4d0d8373a527b56810d62102ac95e109056af69456f9e923` |
| `lean/ComparatorChallenges/FiniteCircle.lean` | `01a33d656d49a0242d822910f2debb08608576ca` | `c2bf47b24a5a09d8905878247f74e2bb9e785cbe6e449903aabf7dda60671fc4` |
| `lean/ComparatorChallenges/FormulaHitting.json` | `1b557550eb85b1f56df5b1edb8d5278e4db2401b` | `a992f877ec771761914d814aefee436f030b634e811911965ade14b2112e0b2a` |
| `lean/ComparatorChallenges/FormulaHitting.lean` | `3c184de016d7f0265b9745e52a0b3540beb63da3` | `23f279f5ed50b1a8a86df490c0157866e120a279b552489f1ae180e7dd3f01bd` |
| `lean/ComparatorChallenges/GeneralMahler.json` | `683100b6bbdcf27ab1ee1173b475fedf4df23a34` | `0b86d4f6c3853938a1eee76e47874bacbac91677167b146842763a333c93d4b6` |
| `lean/ComparatorChallenges/GeneralMahler.lean` | `c44124bf2cf547a348e648e57854cd6bf3c872a7` | `4c2ff125052477b16e8ba2e85e641e65fc6790e08da7990fa309a5e9033f9364` |
| `lean/ComparatorChallenges/GeneralizedStarHeight.json` | `e6827da825e0bd15e4b4f0c49d5c176973fb1cda` | `7656891198b654ddb8ee6916df71278ff4e46f7cfa4c147ba024f52c4a1f2731` |
| `lean/ComparatorChallenges/GeneralizedStarHeight.lean` | `83f6eb37ef3b31ddc55152df57c6ed06d1e6b168` | `795709e34771f1c786ecae7c123e8a586c426d8e93c8b5bc82f2904d5340556e` |
| `lean/ComparatorChallenges/Laughlin.json` | `4a7e97904317538cc5b882a01c0531262c1a2672` | `f67e3a3b21e27fe89fb328240e56f94bd703867dcf3bae8e0136b1907f0b2f9b` |
| `lean/ComparatorChallenges/Laughlin.lean` | `ca7d6f7f749474da08c81e28d874eb00b3e96bb4` | `7e84360cbc6154a961306abe9f6def2a687aff6490b94a9df1354fa860709cce` |
| `lean/ComparatorChallenges/LaughlinFock.json` | `6211041d309797059106e63a072d280f8d96e70d` | `b2bcf9db7a53217790c506a54bdf8d32e6161afec0ce1d2372f20a7256596703` |
| `lean/ComparatorChallenges/LaughlinFock.lean` | `de3481d7be603f60000e70a9fc36050a44574b46` | `bf325bca1126710ec1fec832aad8135036848a3ddc1ebbcf5cdfea14107b84bf` |
| `lean/ComparatorChallenges/LaughlinGap.json` | `0d084b8c12cfe9eebf3325616ac4bb2ec50d7707` | `755c7bbfaf718e09bff3af255c7008784632bb8226d1275b5991177e0d69cc97` |
| `lean/ComparatorChallenges/LaughlinGap.lean` | `4512a852b1f35ec8055a31d3e18ed7b615ee772f` | `00890c4dfe7de760b3ff1e390e39ea64b867fa91422f2dc77e7a52886d10772c` |
| `lean/ComparatorChallenges/LaughlinPlanar.json` | `a7600f4f7f8aebfeb1ddeaaa10fff1e67fa893fe` | `31d3888665fb79a0caa14dbd02afe7f1a1f542bcdaf7daf762ed6d70ff63a59e` |
| `lean/ComparatorChallenges/LaughlinPlanar.lean` | `37ba51305eee1df7b49f98a1689513cef42f7ca2` | `c7efdae7e11eeffda4a8391b7151c8488cd9344fed05fdb94d7c5409aeaedf91` |
| `lean/ComparatorChallenges/MahlerConjecture.json` | `410a7c012b122da7d8a7f78e6214e1f9856e9d9b` | `fdf11d50fc36b5ae3d13aeea074aa6e40071c6bacd8de44fc399ac9ac9251959` |
| `lean/ComparatorChallenges/MahlerConjecture.lean` | `bb8fd407424ca2e0a71dc34fa6d60cf8ce84bd8d` | `40718172f61fe01f6c96b4c28324a1d76491eb84af4776d8507d8cdcb3120ea0` |
| `lean/ComparatorChallenges/MaximalSeshadriConstants.json` | `965f87b11e2f2f3400fdfbbdf2799685dbdd7925` | `49ea15b1052388a4a31fe7458ccb1e664eb482d1097e3c55b0428a3006d91c9d` |
| `lean/ComparatorChallenges/MaximalSeshadriConstants.lean` | `6e7879e23dd19a40bcdd5b488c3c4a23f3afaa4c` | `42ea49034bd96076a13ddb516698d6d112278ec0e1a7481d3ad3effd4a3b042e` |
| `lean/ComparatorChallenges/Nagata.json` | `954096c84dd43363642bb7fcb48d778c63af7714` | `7b6dd9709dea0e6e72c35b1de0aaa3d5b91d13da5edb73bb7c21d0b98ef3395e` |
| `lean/ComparatorChallenges/Nagata.lean` | `b2b453fbdef76a33643c0cf77ee62f4a39bd6f24` | `2b82cb8149a85456b0651d04caa37aa78411367dc17c4bd9aaf556022ef6eaea` |
| `lean/ComparatorChallenges/RationalHitting.json` | `c13cb85bb4833ab52f05c20b4576fded30c0f610` | `2b135eaf875cd6c699fd8dd9b9b8073f11da8ef767c581fd2e1b65d15d250dee` |
| `lean/ComparatorChallenges/RationalHitting.lean` | `7693842d66f4f3660251b4571903e2f8ec6980a8` | `c0fc0d9740d4ef195918447f4da9605e75760845cae1163c534d6299c6e4877f` |
| `lean/ComparatorChallenges/SharpCAT0Filling.json` | `13e88c2beb05aac16d7a949c8d4cabf2e385be9f` | `a864065c361144455c1f54e21d938efa6fab75932fdaf99eca3facb6b514ee77` |
| `lean/ComparatorChallenges/SharpCAT0Filling.lean` | `65e1f6264588c62968a509ef296f1d2822bcc823` | `e08a884c0c24078e6b83fc1fa758e206d3603cfe348eda0b689ec322da2a0a74` |
| `lean/ComparatorChallenges/SquareDifference.json` | `7c49da84f0272854106666839e78c79a8432326e` | `cea78397dc598f89823100ef5ab75bc9eab1d9c35c885e34784a937e4fcfb76f` |
| `lean/ComparatorChallenges/SquareDifference.lean` | `6c2ec26a1bd4115e08ca18aaca7a55052b0e7731` | `6cc7de3eec9a8283dd488c04c7867230a62cb029574a02979dfba3c92145f5fb` |
| `lean/ComparatorChallenges/StrongKadisonKastler.json` | `7c89a838dbfde3641d7baccd46cc9091df6027ec` | `d4779cb29d0becc955492641ab3afdfb214f7ae680115355fe70635e357815c2` |
| `lean/ComparatorChallenges/StrongKadisonKastler.lean` | `b827c24d923c399a14b818265bc9d8e8bca97f86` | `a3e28c6071cd68977a43738c8aed6f22f78b1ba14b3b7f6c76e1a570861b3f93` |
| `lean/ComparatorChallenges/SymmetricMahlerEquality.json` | `66a8a1cce3bf09078a04b4f9a2da2174e8d9c3d1` | `2e878c2ae80cd8ce362374b38f26731d256c27125aa4cfb970d883b0df05038a` |
| `lean/ComparatorChallenges/SymmetricMahlerEquality.lean` | `223abd8a20127f566a3e39b33c536f84d36abd86` | `9b36525c55b50fc2fc75dc600d69d68683b57ffc9978622c3303d1cf02c3faf3` |
| `lean/ComparatorChallenges/SymmetricPolar.json` | `9fb1ac5bb143503a4fda4c4055d2a890951a62e0` | `0665fbaed509ae1465a32ed1f1548988b1416b15a93f1c8eec10cdc633b06e95` |
| `lean/ComparatorChallenges/SymmetricPolar.lean` | `56be6f5aed669656141c77a4e505d3d96924d6af` | `3683f15ea0cf510f677e40d0db8aff6c2b442bac325241984ff5a57ca4d9075a` |
| `lean/ComparatorChallenges/ThreeStateSupercritical.json` | `e4789b1a164596dd7154844ad98da386b100d043` | `cc0c454095bab90ddc5c23c7905bd51fc28574708e5ca8b97ae7102d0b8a2dad` |
| `lean/ComparatorChallenges/ThreeStateSupercritical.lean` | `fe5745277c847260e359c23e1cacc8b1e66983ec` | `ba58eb22214f0b654fd1d5b4ca26b69b395c61409084e63c486f593c7e5330f8` |
| `lean/ComparatorChallenges/ThreeStateTreeClauses.json` | `dd792c400944ee1c7238f7b14773505724f8965c` | `087d30d475d9d31e46855161c13150de987779ddec113236612c95cb18c99063` |
| `lean/ComparatorChallenges/ThreeStateTreeClauses.lean` | `d0bdc7f256166c8fa888fe43e21c94427f0e3fd6` | `70eabccad9babe51e425cbdceef6be93c00b12771ea6eb6102296c15a64353f5` |
| `lean/ComparatorChallenges/TraceReconstruction.json` | `734fb3a2e226775e1f9145f0e6f37bb121a1ba32` | `551a93a8bcf750ecfae7257ec91c36de8ae6fabd1b4d2f0bd43edfad67cf276b` |
| `lean/ComparatorChallenges/TraceReconstruction.lean` | `10db783ba141d7754767bc00c211986979f0eecb` | `68df708f0b20b524cbc8fd02164731245982749eba0b2e8e0e1a520c85b0e70d` |
| `lean/ComparatorChallenges/TreeEdit.json` | `c2910a49767c92e1e161749affb32d61ce6e0487` | `69b143e3c4a983039094833ea614d8e39bc62c0ef34f46be5bc2127865d3e363` |
| `lean/ComparatorChallenges/TreeEdit.lean` | `e3abc7cc91aca049b7878a31c96037c6e2582ef1` | `65f9929fd12b58ef38436cdcafc7f232094cc745700385e0b57132ffd22b5fc7` |
| `lean/ComparatorChallenges/WeakHessian.json` | `942159005dddd1337ac8a1decb1a874755c03dfd` | `b607cbd5629f15bedb82b3c5326deb0c6d73bbbdafbe8073470828db96f3e250` |
| `lean/ComparatorChallenges/WeakHessian.lean` | `1feec821ba1b56fcf272bcb034005aba75f13691` | `a1b474ee9b1ca3514888e2705dd4b007e082eb211248f3d5a984e13f319b8b09` |
| `lean/OAI/Algebra/FormulaHitting/Hitting.lean` | `e1edb8aac4b6401f5d845f1c25e2214d7e2ed7b5` | `7d5388765abe1cb35041801422b96f55648805b3dd87da28c29a44b7301dcd30` |
| `lean/OAI/AlgebraicGeometry/CartierSections/ChartCompactness.lean` | `85e2dc9c5d0ac1a8fcba25e59c5731f4c25ea3e7` | `c51e40d84349c8cbc26f15a3444e250134090a201ab8da7d23b3a1fdfbc3a50a` |
| `lean/OAI/AlgebraicGeometry/PlaneCurves/Configuration.lean` | `d184293a79e8f4db2141242ce2104a9867920e27` | `4cb8313bffa63ce3b0c06b5cc803abeef158806d3d34c87713fe9fc6c8d287a5` |
| `lean/OAI/AlgebraicGeometry/PlaneCurves/IdealCycles.lean` | `a3b4306f780cad38649e22fff62e7d0d9c0d6b01` | `b33043fa3b094b37fbe426133744001383fb22f30ef27cfada233ec5a368a255` |
| `lean/OAI/AlgebraicGeometry/PlaneCurves/Nagata.lean` | `79e90602f8951645bf57c8b94a9cb2ccfb531177` | `64f1c8b56d0407fdaa022e2898d45591a6322f6cbada5e384ab855df6b5b8ad5` |
| `lean/OAI/AlgebraicGeometry/Seshadri/Main.lean` | `29eb3f52093ba4948b90ab5b97518edfc1969778` | `a2febc6d9f7af5bd7460cfa6021d1eae45266c02bb30ff8030be5bbb3ef49281` |
| `lean/OAI/AlgebraicGeometry/Seshadri/Model.lean` | `32e814ce2cb8bc32c5effb25d135c19db32e1458` | `8e7e4197a72f629c7033e87fa164e6260a7b0e490a52f42c9fdea14a37692d1a` |
| `lean/OAI/Analysis/AffineBernstein/Basic.lean` | `b69955d6c036b0339ed53c54f6818958c2b1759f` | `16381067dac67d437d23c2714612e9969dfd307c87a3b44e4b4ec93c627183ca` |
| `lean/OAI/Analysis/AffineBernstein/Main.lean` | `888170d4cab7a681f93faa64e3856a44ab1a915a` | `67605121171f32308b297d6c7c6c6723c20eedf56dabb7eef2e009ab391d8d9b` |
| `lean/OAI/Analysis/KadisonKastler/Basic.lean` | `770cbb07c3a588a4bc6db0d96597d43168290951` | `b1d493a121f61d8d1a6bea9378c3a6f39be2ee7e8d5a13f4dd3a98609bf7b632` |
| `lean/OAI/Analysis/KadisonKastler/StabilityStatement.lean` | `affdd52be2f720fc92ff083fa8906db581eacbf3` | `06165335e00d1c375131255abaae00c465b67db2da4c25feacfbecceda6a36ff` |
| `lean/OAI/Analysis/KadisonKastler/StrongStability.lean` | `3b9801f5c687755dfc044513a55497d537c5904c` | `51e54c66494c947518981e0c31d83bd11a303fb9483553f54376cd259a579ef1` |
| `lean/OAI/Analysis/KadisonKastler/UnconditionalStability.lean` | `37b3dc5951ae2d4cd13208635ed01ce8cbd9866e` | `fcb0d0da19afb825f6ee0092e9a3242a823aed9c4e1b0495e9203e3a84a6018b` |
| `lean/OAI/Analysis/Laughlin/Main.lean` | `9f6bb591d42b0f1a5ea3408526e63a8e1927d699` | `3e434ebd33408c4fc510ccec9b735035dcb30e5c1321da18652b471a35dfe76f` |
| `lean/OAI/Analysis/Laughlin/Model.lean` | `9b85281fb0766061ef910847f1362d275151eb3c` | `b6430433fb5bd931085916af2017bf507da8a6cf2965b8547c855696e8308ee2` |
| `lean/OAI/Analysis/Laughlin/UniformGap.lean` | `aad1bf4c9a3157151db98b0718a8118055d5c3e8` | `7925f453ef2656a82f586c75a0f6699752bdcc99b50333dbeff90ab660c8da64` |
| `lean/OAI/Analysis/LaughlinFock/Main.lean` | `71c0c563ac9b81a59a879dc701fe9d7eed48ef8b` | `a0aab47382dcfe0fbfdcd2b60fd0d6dba8d06f2b093218f1faa625191fd2b13f` |
| `lean/OAI/Analysis/LaughlinFock/Model.lean` | `38d0a57c1cd01db514cdc7e63f8e5b094348a00c` | `1923ed407d338bcd347b1e3bcfe68e3f82d8450df6f95c5fee68a85da1c29140` |
| `lean/OAI/Analysis/LaughlinGap/Basic.lean` | `5d956a6dd464ae24fa6e81c8943666caeab25bbd` | `cfafb31c7d026bf044fe262d7ff4adc9b270ce2f199cc0e423a29892be2f90ec` |
| `lean/OAI/Analysis/LaughlinGap/Main.lean` | `dc4098415bdd516e6491ec63ef82b953f42d0548` | `35e5942ccfe46e7468e1c40d14062928a560a647c9044c1978e2287e105f64ca` |
| `lean/OAI/Analysis/Mahler/ActualFiniteStrips.lean` | `12a2bd80e5feeb7716747f91c189bf1edf2a1887` | `db8fd13fcdf965677174dbd1b066a74cad74bfebccce282ce8c2ba5642eed9a7` |
| `lean/OAI/Analysis/Mahler/Classification.lean` | `60f060d2ed0bcead291a6223d18cbcbfd14e5732` | `3bab72e986a45df928d08419b18392202c827e2f8c803278414db3fa90580c65` |
| `lean/OAI/Analysis/Mahler/HannerBodies.lean` | `83f03f66f8519d0b043b8b019059bd3646342f4e` | `fd62a45c1ba55cbd78595cbb21f886eddca7c7ee1775490702bf0936ce849f58` |
| `lean/OAI/Analysis/Mahler/MainTheorem.lean` | `d5c55dee7e95a66312217de1f875ea8cb7508e62` | `ff4222bb24b6b48e571c63a481f6cbe430ce68f8c707da065c2117d7e94f058e` |
| `lean/OAI/Combinatorics/BinaryEdit/BinaryLowerBound.lean` | `c77dda89a8b88ed0204fc93c230d173b8a5cb162` | `6df083c0ddafb5cc83e58239df08b61f2ef871d98fd3765af66c2f3777e683d0` |
| `lean/OAI/Combinatorics/EditApproximation/Definitions.lean` | `c916f2f630276efc28faa4ce0bc9e371b1a18cfa` | `5b5bd3eaba1b0c3b5215e5fbd50eee30e70fb0900b260f9edf20c6ea84a260bc` |
| `lean/OAI/Combinatorics/EditDistance/Main.lean` | `9e95ec49d6406e1d96737c1f2111bcc7919cf72b` | `ff7e54d07087362c795bbe9a9d42bf335ac7bcb1da5bfa9afa7a27cc9118bcb7` |
| `lean/OAI/Combinatorics/EditDistance/Model.lean` | `9010c1c4865a14be7c09112f0dba7cfe5d88dcc5` | `9019d1814eafcba9553e183ff590ae1ce610fbc4d95cdb1c6a461c1480414e88` |
| `lean/OAI/Combinatorics/FiniteCircle/Main.lean` | `d573b80d920a3c2f93accf29d5ce0137ceb2cbc7` | `f45543ec1af7bd985db6fe5decb1deb12ed788ea51df4d03e3cb455888fd5c88` |
| `lean/OAI/Combinatorics/FiniteCircle/Model.lean` | `a82c9a159028b2236f25b227e623c5ab0b33e1b2` | `6cb3d76b6e150d3feef9d3a3baa91186710a45d64b50cc66a76d4007f9e6f183` |
| `lean/OAI/Combinatorics/SquareDifference/GaussSum.lean` | `5444feb0d5cc2ef785813bddacfbce2eae748ea7` | `87a96bc2bd9d6828975750f7f1fea9d217bd047ff4dade2e348cbfccf6dd2b14` |
| `lean/OAI/Combinatorics/SquareDifference/Main.lean` | `0a201cdd58d5cd708528eccc7d0093bbd9483505` | `92633166ef6901e086bec105f87f0828f9bcea187e74172b597c37d88ef49e60` |
| `lean/OAI/Combinatorics/SquareDifference/ResidueLift.lean` | `cf5b495f1f8d2d9f0f7a896312811412e9c19a97` | `017e1bdd1f2704c375ee54e0e9326d7d533f24e4228af7b5ec89062ccae61f9c` |
| `lean/OAI/Combinatorics/TreeEdit/Model.lean` | `406c519d0b708ccea5d76ca60fe6b18187e0fa94` | `3d38ae063014497c795efe570ae9ff901e56bd5298d9b5f2de9dcd9d587c17d9` |
| `lean/OAI/Combinatorics/TreeEdit/TorusLowerBound.lean` | `649f62466d9c857adaa4a53017e2d7a34931b838` | `2b69d738818d753a7eaafe75249cbdd345e0bb781650090f156c3c0862774522` |
| `lean/OAI/Computability/RationalHitting/Main.lean` | `e175e44e4ed74294984eb07dab58c5232cc7eed3` | `1de92103466695d67f6bbdbf44690af033aab4fb7e232228a702d3434e5203cd` |
| `lean/OAI/Computability/RationalHitting/Model.lean` | `74d820ef820f6ca0fba41a13996c4abe4317ac55` | `f771d1586a5f8ef4e32027a8a45e3a2bfdaeb35088b29abdc0cb99b512f4d2c2` |
| `lean/OAI/Computability/StarHeight/Main.lean` | `a2248df542f494d30fbfb129c5afa12d7f5b6f16` | `61ea3c45fa19bc8c428d3c4dcfe948b803386aa7057f851b745f67be5ddfe11c` |
| `lean/OAI/Computability/StarHeight/Model.lean` | `d99a0673383a6c6e67a08af1ae396db8170369ff` | `e3c7a7d3e2d198a9424726bcc0ffde005524de41654eac4ece0244e028a69bf0` |
| `lean/OAI/Geometry/CAT0Fillings/Main.lean` | `a1cf3ce5de6634e0ad3d0ee674a4869cd36ddd3a` | `23defd22f6d654759e60483db19249adc2366bf15fcb134f1b93154bf3eadfa0` |
| `lean/OAI/Geometry/CAT0Fillings/Model.lean` | `c8287ec80e44b874f5e08a34ce7ae737b494e56c` | `06cb2407a26c2bdbb100841f9357d8b4047fa53f3835af1960b386d386bafba8` |
| `lean/OAI/Geometry/Convex/GeneralMahler/Polar.lean` | `9a0a8f20966d74644afdaa5e46e45e13a3db8134` | `c032ccf0a446a062e3afae6e67a6e642f7b2e3ad20f4031c3155f0f89a132d38` |
| `lean/OAI/Geometry/Convex/GeneralMahler/SimplexCone.lean` | `c9f437cd03c8465efac4079daf0450e74097bacc` | `d05ce52fec2e8fdcbf9cd941b2f00dec0c321b28209df8d364054a850a3068a8` |
| `lean/OAI/Geometry/Convex/GeneralMahler/Theorem.lean` | `7fed52ac196aa1d561e97cf32ef9abd5624285d9` | `6d7f9cc17f55f4baeb9c9f85fcd536988ca2d0169bfc9ce3680a41cf1a9d4c47` |
| `lean/OAI/Geometry/IntegralFillings/Main.lean` | `feb049b00e7c1062f2a13d5849f3f9306409bdbe` | `82277e33ea9c613fcde4f67d5b94fe62e3201bc1c22f4c26360fc0b390795f4e` |
| `lean/OAI/Geometry/PolarProducts/Main.lean` | `1b51f466a7102e0851387484f9ed44a0c8e8ff4f` | `0b698fe6edebe1859696b5bbf7f08e51bb16df6ab64993248710884e64bc5ae2` |
| `lean/OAI/Geometry/PolarProducts/Model.lean` | `9cce72ffd69d1fc749b295f211f3298ba40a8230` | `3f2bd39ee1a0aa0acd48d3d0f50025fcca820c3ea1806d57569c15c9c6f9cf3f` |
| `lean/OAI/Geometry/WeakHessian/Main.lean` | `a7f5316e9e9494e2ca155cfae3a763b88543a021` | `951fcb06caec06f335dbd39418f441dd26d5598d21feb5e9fcf58c96e95efcf8` |
| `lean/OAI/Geometry/WeakHessian/Model.lean` | `32622657fa069404443d5930f6dd7fe202264691` | `735aac8a539b76e37b0da4e2c86029ec29e97a1b3f8c0d6dd08d10c3c6e09224` |
| `lean/OAI/MathematicalPhysics/Boltzmann/Admissibility.lean` | `1ae17bf1266c5167f053810edd943f500e2f922b` | `36a4da769b05afba4b3632d95ac64f7701e9f476d32f371e807a81a60f4f7469` |
| `lean/OAI/MathematicalPhysics/Boltzmann/Main.lean` | `798fe4eb47394f3931cb680d6912193c7a8fd704` | `d74b89d2ffc2834b46f43777b04ccba44637f3586926a0c1f2a4ad1ee2725c7a` |
| `lean/OAI/NumberTheory/DukePrimeDegree/Arithmetic/FullLattice.lean` | `b9dd751a8fe3608b6714af38e43c53b0f57ecf2b` | `5f8f4a2c1bd9c42442873c9f2e902c5a9e10d01faa941fc9cb4b79e567f86af2` |
| `lean/OAI/NumberTheory/DukePrimeDegree/Arithmetic/LatticeBasis.lean` | `1190fd1985262263723da4b9e18d9c4465a02003` | `fc70dd573b93cc9ead97180262471cc3f7c211af13f093ea2ca32f826706db4d` |
| `lean/OAI/NumberTheory/DukePrimeDegree/Arithmetic/PacketBridge.lean` | `0e9310ed21820326a11f8e9f14a813c61789314b` | `b909a53ddab26f7b6fd8d8f165834e7505047f1a8102f622b2b8ed43acf45532` |
| `lean/OAI/NumberTheory/DukePrimeDegree/Geometry/NormalizedLattice.lean` | `3a6a6dec587a4935bc760e6e046d987419881e5e` | `2f61ddddd7fb4abde8578c049a6fcebb848a6faa05c1b32b0b5835c183f3d6f8` |
| `lean/OAI/NumberTheory/DukePrimeDegree/MainUnconditional.lean` | `93dcb597c15b04d44730834a5e71dfcc2567e4ee` | `c3d3db66bb2963a3e8f32b2a1a49115b00a753cd221f29d4405fd000ec026ec7` |
| `lean/OAI/Probability/ThreeState/Basic.lean` | `f7d00d16fbca29621cc2e6fd8c848035c8e742d2` | `e149247c3b06089ea45877f05a8107b82f595254bf365bea742f20d2c0441d87` |
| `lean/OAI/Probability/ThreeState/Main.lean` | `fcdfb5f0cacb148882249426c169b38b92729ac7` | `b41bc0826829d0f61caf2ab0ee66dd7785f0188de699bd573b777df66fdfe237` |
| `lean/OAI/Probability/ThreeState/Supercritical.lean` | `db425d942267c4424d32576e24cea60e7f5e9c63` | `5660e3f4028cb64d7cb4ee9e81b6a5d2f387e742ae3267033ed38271f843f7cb` |
| `lean/OAI/Probability/ThreeStateClauses/Basic.lean` | `d863af141acb1a9183db6999caf069db71c69725` | `ca0699054ac3127a107c252b946a9c1a446e25b4e06b1571e0e72d064cc32d0c` |
| `lean/OAI/Probability/ThreeStateClauses/Main.lean` | `2ae82e84f729678813f3ed15db23cff7c9a1d283` | `4587ab00afad1bb6f74138243e40918b78bafa441822c643da92d507d86b964c` |
| `lean/OAI/Probability/ThreeStateClauses/PoissonReconstruction.lean` | `978ac414f30396966974e8cce0b585c3329410a9` | `14f49962d2f2611aac52e3dffb96caaa3d82ffd31f4d6c744888eb7672a65813` |
| `lean/OAI/Probability/ThreeStateClauses/RegularReconstruction.lean` | `7105569e95c30848214c890091bce4a7f23782cc` | `602236d2cb6f9c83691c856a34d7ce89af200fcac1b947f712e0e332c8df3077` |
| `lean/OAI/Probability/TraceReconstruction.lean` | `a4f3f0f32540d93a4267678de4330fdacb8e6978` | `e74413607c5181f58bebe218cdafef3dc527a45ebfb00c55f1695b0b4477c12d` |
| `lean/OAI/Probability/TraceReconstruction/Model.lean` | `b662bc6c2de055afe95d8158682b1a43d08cac45` | `a0d4c43bd31a46e28f4da4d17ab5ea4ccf2a6b5afc88f3d66fc668dbff7a1c7a` |
| `lean/docs/015.md` | `41cb082d16a4e16fada3cca0229ef8b0fa2d467f` | `2eb9097c27c5ff8603aab35c72e7dd5830e45f2d3b4ff7af224c55aabc3615a0` |
| `lean/docs/039.md` | `a0287fe5262399b08105a47be6ece7aec89f0212` | `6966058f029dfd9492d25d034928cb8e8eb344248888eda14e4c9cacfe843bbd` |
| `lean/docs/066.md` | `bdd9af20d00812cfb60525374190704cd15bdbfa` | `257a68ba222d05d4833e32730d8543250ac8a11f26348fad82632a9fa73cbc5d` |
| `lean/docs/087.md` | `52459dc8c7e37b2395a25c903c4edac14b08e032` | `85fdda35b4d2c609d330331cde9972b51dcda6127eef31d42e451c1bb644b0eb` |
| `lean/docs/099.md` | `037b6f9666df52f97fe0e42a2e3e4d457e588363` | `a8c5375d30d05225922161676d681963ee0f1eed2d0ec2b5b009a7116c3ed15f` |
| `lean/docs/116.md` | `1adf3a79084ab4062a5556e0c9bbc7fec5d04897` | `c3b9d25576399946bc0bdb9f63cb8cb1a7f30161edb2319f120911fded2c8a63` |
| `lean/docs/122.md` | `75fee8107664cb88751893f163388ce2b05c5cfb` | `4bd3067e31390bc08d91e69ce143afd1460fed929fa8ce70d450add0a7b50ff3` |
| `lean/docs/134.md` | `2a8a786d09dd61ebc2700b0c974d551ca911aea9` | `5b9fdccbafa415c70b8dc442e39e51472f80018c5aae90d054c74bb39ebabf3a` |
| `lean/docs/182.md` | `a45c46f701d1428a9006f9082fa583f7093af5db` | `7a8c0d6be5e30656602af80e2db041d9f495527194f4c8a319c583f4183a99a3` |
| `lean/docs/229.md` | `627566210a40bd915908ff5fbb4d9923fd226415` | `58030cb8b8a8b994f80e24a9d3f34788081ef8a1bcc90d7bb777ade0ba25d5bb` |
| `lean/docs/269.md` | `7ae324d902f282192afe1e6c4ebdbcba6a16944a` | `f229913f83b805504a4c437efbd58e108884132bcdad4d2fe2f0fc237eb58463` |
| `lean/docs/289.md` | `5626f7421f04cffbbe214cc3b8ece7a90aa3db37` | `f8fb8f23d1881646b11bc200f15333a07fd1ad0f142ea032328a2fe336a03347` |
| `lean/docs/337.md` | `3b520f51b57819294274727bc05c8fb425021e3e` | `38ba901fdf4d833c1937d2ca8260764efce5991ed07024e1619adc2a61ba643f` |
| `lean/docs/353.md` | `f397f0b8b6417831c6e91065a04ea172fbf8c307` | `0296c67be6ab5fdc8f75ab2aa20812817ecd44258d36d8a96d1ae2d2bb3f7ae5` |
| `lean/docs/356.md` | `189cc39d4efb65e2c3ffcda5937338a650e75a27` | `367a4f1df9c3bdd59c1225309870183f4b010307d27ffa76c0b6271e41374fa2` |
| `lean/docs/363.md` | `d37205c709984e0e43c77af9070a5342cb763d31` | `2e3c36a9e6f7dca7922734f496559271cef40ffc36e63afb95da8a55ffe35304` |
| `preprints/A-Capacity-Criterion-for-Four-State-Potts-Reconstruction-on-Trees-October-5-2026/build/main.tex` | `90c4681d47201bea1ecc09340035003f20a50378` | `0e73632ec22fb64a26e0d0cda579d7b670bf3a75379b1b2747e0a919a6ad2ffd` |
| `preprints/A-Counterexample-to-Kuroshs-Division-Ring-Problem-September-23-2026/build/sections/cyclic-obstruction.tex` | `423de574122da88a2622956c2a9546f8acd4e75f` | `2cb0a169cb765e966a3bf6f1835cd8ffdb7c1842a3a6484aac023eeccefa7242` |
| `preprints/A-Counterexample-to-Kuroshs-Division-Ring-Problem-September-23-2026/build/sections/introduction.tex` | `dd6445211fdde0d51776a05061604a5cd2f600b3` | `e81a12ee7a27b7237b2325a8fbde6c438e84fd816530b912b04d227f38f92155` |
| `preprints/A-Counterexample-to-Kuroshs-Division-Ring-Problem-September-23-2026/build/sections/lifting.tex` | `2668bfe3f484a2bfec0e360dce555b2a6f927e43` | `7f19b6d5aa989a49ac42aa9d0fcc1b2804dd95f2124812f3fcd3741efb6b1ac1` |
| `preprints/A-Fock-space-inequality-and-the-Laughlin-spectral-gap-September-24-2026/build/sections/01-introduction.tex` | `ca4c9fb728940a87567fc0dc6954b8d7407e2eb6` | `24a96abec7534a93d049495f5322d145b76f1b556e72d7613518da522d492a0a` |
| `preprints/A-Fock-space-inequality-and-the-Laughlin-spectral-gap-September-24-2026/build/sections/06-gap.tex` | `cadd8d2f499095147179bfacd14d97a545406205` | `2cb86b7a8136afc22639dbe2be903d372d935b9e7a25b805704ebbab6a1b8b03` |
| `preprints/A-Power-Saving-for-Polynomial-Differences-at-Prime-Arguments-October-5-2026/build/sections/introduction.tex` | `84b0c227d9054a710de57ec9785b08d0206dbd61` | `148a29e1d9cd7a4cb8449a993cd06ce8697f2426699145959597fba0dae359ed` |
| `preprints/A-Power-Saving-for-Polynomial-Differences-at-Prime-Arguments-October-5-2026/build/sections/primes.tex` | `0cdefaa47b84cf7fb9b39ad158a2946e96e92ce0` | `483df2790b8b973c50f6a38b9a7acd8c71b30f4fbd7bb88acd0c475c048ca082` |
| `preprints/A-power-saving-for-intersective-polynomial-differences-with-an-exponent-depending-only-on-the-degree-October-5-2026/build/manuscript/sections/introduction.tex` | `e5db249b0a4de89590e048685326ea3ffe5af9ad` | `5191f076a9ad612abf5c45d17e6f756fec00e820948ab99dff128717409894af` |
| `preprints/A-power-saving-for-intersective-polynomial-differences-with-an-exponent-depending-only-on-the-degree-October-5-2026/build/manuscript/sections/lifts.tex` | `05f963c0536d6da8528d93e3dd8b68c6edf8ebbd` | `e9c7cb0f05488cc5bb65fb4dfd1b9c66c3071768c57a991d34e065423a4076a2` |
| `preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/induction.tex` | `5e0aaf6a30574ed2be62980dda4b06d1c0fc9430` | `f9ac4fb3ea822ea9c17940508270bed6efb28c2299916c9a72e8b539516f4520` |
| `preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/build/sections/introduction.tex` | `2c67ac5653ac2144749b4396052036d666042059` | `ab0e277a6aba1da9b654c29e3a6501587b4322485c04eaf4bf6bb985fde54850` |
| `preprints/Bounded-klt-complements-for-Fano-contractions-September-25-2026/build/sections/discrepancy-push.tex` | `20b9b3b129e84f3b8a5201a55de6c151403f9036` | `5393b11930ba5e001c633a63f9c67b56fbadc1f917ec2b443ec2d7af85885982` |
| `preprints/Bounded-klt-complements-for-Fano-contractions-September-25-2026/build/sections/introduction.tex` | `2757ef5f1ac5c2b7f4a92d4245c1093302cc0400` | `cf6c33d92d233c991f349a2ee85a3fe8998bec471cee497dcefa01d999ff0673` |
| `preprints/Canonical-ampleness-of-compact-hyperbolic-Kahler-manifolds-September-23-2026/build/sections/consequences.tex` | `9ec611053911973b17d09d9c6de76f196d4cd7ee` | `2acc5591bfc169706e92bde22ef7570a8a71c3ec41b3287faff2b8ace070149f` |
| `preprints/Canonical-ampleness-of-compact-hyperbolic-Kahler-manifolds-September-23-2026/build/sections/introduction.tex` | `35063b9f45a1046207e5a8cb346fcba3c6446ffc` | `3267a6d300fe86667eb1d1e2b225af9467504f4b1aeb0f384eec201fb9ae7b9c` |
| `preprints/Close-Separable-Cstar-Algebras-Without-Spatial-Conjugacy-October-5-2026/build/main.tex` | `5484f1140b04a71cb701570d8101e78b1e325a8c` | `7d55d4cf0d7c31f4f58ba4026607b00c38b7a84ebceabe0abad09ac869789835` |
| `preprints/Counterexamples-to-the-Hahn-Wilson-conjecture-at-height-two-September-26-2026/build/main.tex` | `1232983b9757fad0d6fc659478cd6198e52021a5` | `68c6d1e30789f3cf726dcb5cae757bb84743b3df9f52dd9ee15153111ea04033` |
| `preprints/Counterexamples-to-the-Hahn-Wilson-conjecture-at-height-two-September-26-2026/build/sections/comparison.tex` | `92eaa5634675eadb631486ce281e170909646007` | `ca2950304a80e651902434dde7b5ec8ef2cfe4985a9fb3f3823e73544973140c` |
| `preprints/Counterexamples-to-the-Hahn-Wilson-conjecture-at-height-two-September-26-2026/build/sections/completion.tex` | `e7f7291e8c82454c66448921ba838f76ee905d63` | `6af3f1e5591c704cf5611e766b76d64494a683936cf26420db3026b3a712124b` |
| `preprints/Deterministic-nonbipartite-Ramanujan-graphs-in-every-fixed-degree-September-23-2026/build/sections/accounts.tex` | `93e9ffc2b569a8a623c6207e29ae33d04bed7cb7` | `062e3788617a1a0e08a697132c43ce50044a0d5ce6d7543f17a8c2b41a179432` |
| `preprints/Deterministic-nonbipartite-Ramanujan-graphs-in-every-fixed-degree-September-23-2026/build/sections/introduction.tex` | `8e852585b860ef526505a8cae6eac39857c15d30` | `1ba28efd51ec881f8d8b8f5af8b0b17a44ea65ed5a72dc8e7778de24acc6a6e9` |
| `preprints/Edit-Distance-in-l1-Matching-Bounds-up-to-Constants-in-the-Exponent-September-27-2026/build/sections/introduction.tex` | `80dbe20bf8b1ad921b2e865c5affcbd372658b1c` | `82324511a958f8b9c9562d681ed06495644e1dfdd6a5119fa0a7435367093cd2` |
| `preprints/Edit-Distance-in-l1-Matching-Bounds-up-to-Constants-in-the-Exponent-September-27-2026/build/sections/upper.tex` | `4e85bb2e707944df330858c4b5ba5f6aa707891c` | `21db44702cc0ff65b34c340f7a25032c733328c64385cef6f43bc613676e692a` |
| `preprints/Equidistribution-of-Prime-Degree-Torus-Packets-with-Arbitrary-Local-Type-September-24-2026/build/paper.tex` | `a6c1ef2081882a4f141b6b9569da289b05d80102` | `0d9ebbcc1a7f6e3d39d63e0041f07c5d73e0634cf4d3df081207733f45976f37` |
| `preprints/Equidistribution-of-Primitive-Quartic-Torus-Packets-for-Arbitrary-Orders-October-5-2026/build/manuscript/exterior.tex` | `9de8933716a8f7a7a0abea76cf225c16a55ab048` | `12fc273fa115d02fad2dc49945df3f15497006ede4310fee076a04a893cca34c` |
| `preprints/Equidistribution-of-Primitive-Quartic-Torus-Packets-for-Arbitrary-Orders-October-5-2026/build/manuscript/introduction.tex` | `2b9af98d05f97ff60baa79bba97a938e33ee9af2` | `169d0d758dd13dc11238caa3ddfeed1514fbe1acf8d259daf7943a764a83255f` |
| `preprints/Equidistribution-of-Primitive-Quartic-Torus-Packets-for-Arbitrary-Orders-October-5-2026/build/manuscript/rigidity.tex` | `05e36e817344699a6ccb3484ccaf9794abe097af` | `a03944255fc20888628bce39bc4f157bb9424b0781c0e77d42e50f9440392455` |
| `preprints/Equidistribution-of-Primitive-Sextic-Torus-Packets-October-5-2026/build/sections/combination.tex` | `f4f82f087a47a8933ca893e26caaa8109195b258` | `18270500d4ac6518a91faf8054829b6a565681e01e861f88391abb74096d9887` |
| `preprints/Equidistribution-of-Primitive-Sextic-Torus-Packets-October-5-2026/build/sections/homogeneous.tex` | `bea7214644a84363422f9add785d199b861d2585` | `6c0e54e864545d00059a4aeae44966ed9cccfd9cfbb4fc667cfe3361d3623cc6` |
| `preprints/Equidistribution-of-Primitive-Sextic-Torus-Packets-October-5-2026/build/sections/introduction.tex` | `4ce645cfd3968647e45d4f92a6668974e24f7272` | `d108bf10c5128b6b3a0fa3df41a8cf268fdf3c8d3c5a7413a81af066e3b1c644` |
| `preprints/Fiber-functors-for-finite-symmetric-tensor-categories-in-positive-characteristic-September-24-2026/build/sections/consequences.tex` | `85e006aea5069dd3f511c0d800b5090ce0af94b4` | `383536d66a67b84caa11bcf165c5c16f893d6031265587f9fdff284f9f17a02b` |
| `preprints/Fiber-functors-for-finite-symmetric-tensor-categories-in-positive-characteristic-September-24-2026/build/sections/introduction.tex` | `31139f905951450091780f95e7b118a4b2d86e44` | `db018f98303a2c330b95aaba67410e06950189ba71865065d72ef45863281c27` |
| `preprints/Finite-Circle-Obstructions-Binary-Codes-and-Histogram-Embeddings-for-Edit-Distance-September-27-2026/build/sections/coding.tex` | `0755812d93982299e32a2ccfbf0e692a4e7ea0b8` | `0d2034ac598b61e637475bd32b7436864d06e2ad2a93a7880ba685572a8184ca` |
| `preprints/Finite-Circle-Obstructions-Binary-Codes-and-Histogram-Embeddings-for-Edit-Distance-September-27-2026/build/sections/introduction.tex` | `6a3216f5cc213a3e1827b900048ea3e32829c15a` | `2b255c98f802c59ab3af1bb4fc05a49f151cd02767df5632365873cbf26f7d09` |
| `preprints/Finite-Circle-Obstructions-Binary-Codes-and-Histogram-Embeddings-for-Edit-Distance-September-27-2026/build/sections/upper.tex` | `fad238df5eff18a97dd485cfb88b6830026d3b51` | `d472e24b1402f9ea833d6a21cd1818891a41a31e1dc96ccc66d1d8d2a8237937` |
| `preprints/Finite-Monoid-Computations-and-a-Uniform-Generalized-Star-Height-Bound-September-25-2026/build/sections/introduction.tex` | `c62babe3d4ca88b483df209dd6429ea0ffe5fa2d` | `283a888341aa33d6112dc22821d66c6e193bfbd4465f4d4fbbdc3f009f835452` |
| `preprints/Fixed-energy-universality-for-weak-Anderson-disorder-on-random-regular-graphs-October-5-2026/build/sections/01-introduction.tex` | `6b5286060ea454dd5a4738495b3497f6f4aaade2` | `359b958e9a01dd9a6b1dac8f7b9bed9c20a97fb71401581ccf70921ece22f96d` |
| `preprints/Fixed-energy-universality-for-weak-Anderson-disorder-on-random-regular-graphs-October-5-2026/build/sections/02-tree.tex` | `c957bf564ba913349bda56f1d6a45f64a0b8f647` | `70e9feba0f6a02a62a0f249c11e17c2d0e3f6fa6959ab5af53a8a1826a4a5e4a` |
| `preprints/Fixed-energy-universality-for-weak-Anderson-disorder-on-random-regular-graphs-October-5-2026/build/sections/03-local-law.tex` | `ce99a4bc4cd8ddf13ab8bc8952cf09eda6be4318` | `daaa852ebe3ce480369b0f8348beaf5e4e80588c2ee50c166adc427f5ecae2a0` |
| `preprints/GOE-bulk-universality-for-fixed-degree-random-regular-graphs-September-23-2026/build/sections/01-introduction.tex` | `d2942244079d57da08454aea9afb24de922b2f4d` | `8a8950fcd74035ca6323f4eb22624959dbcf941be557af1d86668b30af18724f` |
| `preprints/GOE-bulk-universality-for-fixed-degree-random-regular-graphs-September-23-2026/build/sections/06-dbm.tex` | `2805d724d17d9f28e3b8b05b39eb021c4283213e` | `9dd24fc91fcc97a1ea861cf449058ae9e39149033d43a16a642a9f4e1ce083c9` |
| `preprints/Generalized-Cartan-Hadamard-isoperimetry-and-Euclidean-equality-rigidity-September-23-2026/build/sections/01-introduction.tex` | `bd55f7a766bfa5ae72b8ffc46e809ff3e54dc612` | `97f1c12bc707399c00911539386b2386d94ba71eb4d5c5bea1bb5b9e8da054d2` |
| `preprints/Generalized-Star-Height-at-Most-Four-September-25-2026/build/sections/01-introduction.tex` | `cc12141939f5b92bb27186d5921c1721ae26da36` | `f92c7434f0d2257ea0a349203b59e80a0b79359ca386132b91e0c5f42466de93` |
| `preprints/Generalized-Star-Height-at-Most-Three-September-25-2026/build/sections/introduction.tex` | `0e1a32810fcc6473d4022baf087997d946d2f56a` | `5ebbd7d5dfa184d04024f11dc78536a2252c616a014beeb39b197ab483a34557` |
| `preprints/Giglis-distributional-curvature-characterization-of-Alexandrov-spaces-September-24-2026/build/sections/comparison.tex` | `20620828e6d6c4da3e47128aebeebf080090e987` | `b5e355cb68e73886a404d5395d21464224e819dd3554295525b3f36e7c4570c0` |
| `preprints/Giglis-distributional-curvature-characterization-of-Alexandrov-spaces-September-24-2026/build/sections/introduction.tex` | `36ee54fe9bc1aa1cd8351566ba5c1017d629b7e0` | `e6dc4026be534e0528f406ac57655ab3f8ff93c5d87c58f66ba7a80eb2b1b128` |
| `preprints/Global-Spherical-Shells-on-Minimal-Surfaces-of-Class-VII-September-24-2026/build/paper.tex` | `f79ccb59553aa128043c866d98f9b5a7ae4824b2` | `be89b4335d6323208a0f4e0887116c45c88a97c594d86347a279efaa879a5cec` |
| `preprints/Maximal-Multipoint-Seshadri-Constants-in-Higher-Dimensions-October-5-2026/build/provenance/companion/sections/compression.tex` | `c194f6d3a29bd96486702ef00901c3fe7d0e4039` | `fc219b3471382efe3a0f67e512dd5fe82b0031a8520d7de0ad949798da6984b9` |
| `preprints/Maximal-Multipoint-Seshadri-Constants-in-Higher-Dimensions-October-5-2026/build/provenance/companion/sections/introduction.tex` | `1fd81cace5d34c18722c73ce7943e96f4a3f61cb` | `f662215615f5268a884ee335a8f439571cc84e425acc6a597fef04307d7ca375` |
| `preprints/Maximal-Multipoint-Seshadri-Constants-in-Higher-Dimensions-October-5-2026/build/sections/introduction.tex` | `e0710f40ab0ac84ab5a6b3cf423db61d694a1bb1` | `33a8ab73ea5ea4ac1d5f319fc43a21c2b85bee0b6fbbb9e037694a447cadff0f` |
| `preprints/Maximal-Seshadri-Constants-on-Arbitrary-Polarized-Surfaces-September-23-2026/build/sections/compression.tex` | `c194f6d3a29bd96486702ef00901c3fe7d0e4039` | `fc219b3471382efe3a0f67e512dd5fe82b0031a8520d7de0ad949798da6984b9` |
| `preprints/Maximal-Seshadri-Constants-on-Arbitrary-Polarized-Surfaces-September-23-2026/build/sections/introduction.tex` | `1fd81cace5d34c18722c73ce7943e96f4a3f61cb` | `f662215615f5268a884ee335a8f439571cc84e425acc6a597fef04307d7ca375` |
| `preprints/Maximal-Seshadri-Constants-on-Arbitrary-Polarized-Surfaces-September-23-2026/build/sections/lattice.tex` | `62a20370fc176cace8440796e697f07c9986e28e` | `f7e9fa5f09bf11ab5facdc12639455bd22c1c6c885a947d967202794ec088f43` |
| `preprints/Maximal-multipoint-Seshadri-constants-in-positive-characteristic-October-5-2026/build/build/sections/01-introduction.tex` | `dfd79714abcbcb4b71d0777488d6b3c33c35719e` | `45910663c5b97ba5ae498d807915cf2664fe44a5d325de917076e5993d7a9b95` |
| `preprints/Nagatas-Conjecture-for-Plane-Curves-September-23-2026/build/sections/consequences.tex` | `67905b7be2959bb33b82b52db81e257f639bec40` | `bdbc959612f98c0f1bf97274b23f4b053131ae9850ff9dd5a61460b86c9a8d54` |
| `preprints/Nagatas-Conjecture-for-Plane-Curves-September-23-2026/build/sections/introduction.tex` | `05ef18e6e65ab68d25e9ae2686214c5f8e9c448e` | `822c7178919fb632b1ba0f59f07f00f17a41c8148a0ecc2916b97cbc331bab3e` |
| `preprints/Near-Inclusions-of-von-Neumann-Algebras-Without-Small-Spatial-Embeddings-October-5-2026/build/sections/introduction.tex` | `c190bf1c0c0546e76acfaf6c4d04f84b11914499` | `cd231a154244ede765e03ad5b5aca2ced5efefcaf8994980b6f50a9d2bf9e54d` |
| `preprints/Nonuniqueness-for-the-periodic-hard-sphere-Boltzmann-equation-September-23-2026/build/sections/01-introduction.tex` | `89c3789911ce6950423182488a60d4968e17a4cb` | `e76dabdfef7edd7ca67bcc1b53e6dde51136e9cf11098320673349b23d39974c` |
| `preprints/Nonuniqueness-for-the-periodic-hard-sphere-Boltzmann-equation-September-23-2026/build/sections/04-jets.tex` | `f6b110322653dd4a33767f402510537ac40131c6` | `6efd27807f9ede403210e1f949bf69abfa728aade9ed6f0cc639ab09b45913b3` |
| `preprints/Nonuniqueness-with-local-conservation-for-the-hard-sphere-Boltzmann-equation-October-5-2026/build/paper/01-introduction.tex` | `6719b15488bfa545305891d42a49a32bb6eb572f` | `6529461a673bb0b0bcb3fbcf96e42bcd6cb9beaadf8f8b8adafd0d6cd7e99830` |
| `preprints/One-Rational-Matrix-Hitting-Point-for-Noncommutative-Formulas-September-24-2026/build/introduction.tex` | `bbbfbd3ff0bf7ed812cf20d23734ed9dac4bc4d6` | `9fd150af0a968515ce92e1f4755c7f587d21bd026b9424aa60d1a385e68af94a` |
| `preprints/One-Rational-Matrix-Hitting-Point-for-Noncommutative-Formulas-September-24-2026/build/multiplicity.tex` | `a2dc878a572f326a042a326c2d6385cbe7fb3f5b` | `3ab7c0323b9c7ebd3a2f26ebf96a6817583e89f8f0101a8cc655eeba7eab7ce4` |
| `preprints/Polynomial-Hitting-Lists-for-Noncommutative-Rational-Formulas-September-24-2026/build/sections/generator.tex` | `61c87b1abf080f127b97cda06ed3131c5abfad33` | `bd224d12b645db2fe851e8e88f78aa10099b02647c3d1c806c2060cc3d8d6151` |
| `preprints/Polynomial-Hitting-Lists-for-Noncommutative-Rational-Formulas-September-24-2026/build/sections/introduction.tex` | `62a23dfad01beab83efb0013c922226b3ffc01ad` | `777a2d50f0704a5697ed931b37b014793d330e3cc1911c980749ade5bcded8d1` |
| `preprints/Polynomial-Hitting-Lists-for-Noncommutative-Rational-Formulas-September-24-2026/build/sections/rank.tex` | `78c166d5c3ffa3efb68ddf09347c8526cf9f4cc0` | `c2f2b59db026c3af0508566cf2b599a33cf839816293aca0f68255cf98a6198f` |
| `preprints/Sharp-integral-fillings-in-CAT(0)-spaces-September-23-2026/build/sections/01-introduction.tex` | `243910c9d900228190067f1ae30bc4c24cdb43b5` | `56120889c1239e9d8e71fd49afc750e4f2091fd4adba3dd6f06b571b3404773f` |
| `preprints/Sharp-integral-fillings-in-CAT(0)-spaces-September-23-2026/build/sections/02-currents.tex` | `ebd2380216a276181318775d6f3c8cc963453ce1` | `bd03bdf31ffded07cbefca56ee544d1e449523796030840c57a3ccc56dc1fff6` |
| `preprints/Smooth-Nonquadratic-Affine-Maximal-Graph-in-Dimension-Ten-October-5-2026/build/source/main.tex` | `65710f4480101801551792f15d82b18db95dca13` | `72593e7c344863b0eb11abbf06b982c11b33f3b9a94c0b8d8aa66e931068ee4b` |
| `preprints/Symplectic-Balls-in-Symmetric-Polar-Products-September-22-2026/build/sections/approximation.tex` | `8d41b8f9be801339f63810b774bd1331a506b06f` | `002ae71ec23ee832da4a97434190a5cfbfcda563dc4d7fc677394c483a44bbff` |
| `preprints/Symplectic-Balls-in-Symmetric-Polar-Products-September-22-2026/build/sections/introduction.tex` | `42a174c723dfb8322baaa7c123252a86d9529d0d` | `8a83509e5e5a2c745f270c42838089dc56fb69844fe3417aa2a6f069fed82626` |
| `preprints/The-Mahler-Conjecture-for-General-Convex-Bodies-September-22-2026/build/sections/00-introduction.tex` | `1d4b1e83a4c3fba5e5fdaf53cfbc1d90343bae52` | `1df137f2396178bde4cb84f0a0d08342ab84916e2cc54b3995ca907b9e7ff9cc` |
| `preprints/The-Mahler-Conjecture-for-General-Convex-Bodies-September-22-2026/build/sections/09-consequences.tex` | `13093b433ccf0faa9108d6e48aee0423b73d1250` | `ec5d18c282285eb2c29ee63d145fde56f53198d744852b9fad45e19b72db8803` |
| `preprints/The-Reconstruction-Threshold-for-the-Ferromagnetic-Four-State-Potts-Model-October-5-2026/build/sections/01-introduction.tex` | `78d6055e91c5855af28d8fb03a643de96b010921` | `abc566020e54b794078ed8aa30b4db577a5978d1ad736de17d523e2f23c70395` |
| `preprints/The-Solomon-Yau-least-volume-theorem-September-23-2026/build/sections/cones.tex` | `5a985beaaf29c27d02da5b184eabc11d318412c1` | `30c514f02db337aa9f0a74254acb64bd681b86ff0d44cbc348b013e8dba7c771` |
| `preprints/The-Solomon-Yau-least-volume-theorem-September-23-2026/build/sections/index.tex` | `01e386362d37026e98561d50032d4fec6c0f1a89` | `6e0b160466a92979b1df03ade7d048e96ac19c77d80064f25b7152f2b539b7f8` |
| `preprints/The-Solomon-Yau-least-volume-theorem-September-23-2026/build/sections/introduction.tex` | `873062989ce27235f73070a1660193f07e7840db` | `ea933278cb1c4527578a037cf4e21f68ff60f1637b48240697cf924713ded4a1` |
| `preprints/The-affine-Bernstein-theorem-in-dimensions-three-through-nine-September-24-2026/build/main.tex` | `98e35f213792d604484fd5141d71b93103a2ae68` | `5d0e189a665462df2c86cc74253704204a0d319ddbb89d0e4b4c897df11360ba` |
| `preprints/The-affine-Bernstein-theorem-in-dimensions-three-through-nine-September-24-2026/build/sections/geometry.tex` | `b02c890d2b5144d174be9920714ce3dc97483483` | `6cb887eff4c7d0e84602631da349bd94e529b7a2a33489caf306310b986b0eea` |
| `preprints/The-affine-Bernstein-theorem-in-dimensions-three-through-nine-September-24-2026/build/sections/rigidity.tex` | `faa391e42a7963c1ff3c5a145e4a43053e322025` | `0d93ad8364098ae2a5847facaacd04a471ea924ca7681dc60d3dbe1d4d83825d` |
| `preprints/The-exact-reconstruction-threshold-for-the-three-state-symmetric-channel-September-25-2026/build/sections/01-introduction.tex` | `dfa2dd02dd97075e6abfc4af4530ac64aebe9282` | `a16263f9411f12ee15138954194a86d8577b5f078608570bc5ad464249a6156a` |
| `preprints/The-symmetric-Mahler-conjecture-and-its-equality-cases-September-22-2026/build/sections/introduction.tex` | `6add39bd8d2370e4a9c406b867df4207459f3239` | `64a324e85b52d070a01ecc902b57ecabb8022c3521b322971620fbb0a8fad497` |
| `preprints/Tree-Constructions-for-the-l1-Distortion-of-Binary-Edit-Distance-September-27-2026/build/sections/consequences.tex` | `75b39a3206ef0e10fe0fab1b26f1b46c7328c900` | `bc49da69b6ce0ba1ad787c707174849b8efcc771081c52eb18ce9f9e28cc4737` |
| `preprints/Tree-Constructions-for-the-l1-Distortion-of-Binary-Edit-Distance-September-27-2026/build/sections/introduction.tex` | `c742d6d1c1fb845d28b3cd296f1442ae6c91c9ac` | `13c0616627936955b9caed328138412f84730d6c78cc55e0b17a1f2029dd711e` |
| `preprints/Uniform-Cartier-sections-for-Fano-type-contractions-September-25-2026/build/sections/A-discriminants.tex` | `aaaabdf8499bcf5048fd1ce98a6a3b5b4a39618d` | `365fb745ac5985666ab4fe85e4d8631a45c7244180b949065fb2f7880c360cee` |
| `preprints/Uniform-Cartier-sections-for-Fano-type-contractions-September-25-2026/build/sections/introduction.tex` | `0842c49c1b410a117801873494ebd47224505b8d` | `cb987b3585fb71f0e5ae1ce134c1811619d92f3a37bb853165d5cf3e1c202402` |
| `preprints/Uniform-Matrix-Hitting-Points-in-Every-Positive-Characteristic-October-4-2026/build/sections/construction.tex` | `1f8cca2bd8dca8026b18dbc332617465a23af9d9` | `eb9afb488fa56c559b14218bc19b0cb2135e8c04e2c7538ed2a8cc0cd4e98d81` |
| `preprints/Uniform-Matrix-Hitting-Points-in-Every-Positive-Characteristic-October-4-2026/build/sections/introduction.tex` | `4a798efdc42349bfbe378eede3862750b5cd91b7` | `a83194c337b75fc6c4dae3f51f290ce1683567b5aa742b4ce96960fb44fd183a` |
| `preprints/Uniform-Matrix-Hitting-Points-in-Every-Positive-Characteristic-October-4-2026/build/sections/order.tex` | `ab18a99256085b49fddba4c4d8ee2963016733de` | `a6d30bbfc831e669aa10c307247a53e3916c1e7129db4385d3d5db96f4f198b7` |
| `preprints/Uniform-Stability-of-the-Spherical-Laughlin-Gap-October-5-2026/build/sections/01-introduction.tex` | `c87353f6752bf9529dae32f4e0d4712b3a46a027` | `fcc0b6b26ca3ab45d0e455bb4b84d8beb08e5f16662834c513205e61adf9089a` |
| `preprints/Uniform-Stability-of-the-Spherical-Laughlin-Gap-October-5-2026/build/sections/02-preliminaries.tex` | `5993d2478f83b8e41e8dd62a36a5bfea781d2a59` | `62c2f79f4b82525110457026ff82ea249a65d058c3bc08f167f94c3182cd734b` |
| `preprints/Uniform-Stability-of-the-Spherical-Laughlin-Gap-October-5-2026/build/sections/03-locality.tex` | `189a267c3d7fded9b105cba86cbcb663479c8dc0` | `aabc17e4e31988cbd2835386adb09f1c4c6f4eb6238afcf5274301e719c9a375` |
| `preprints/Uniform-quasipolynomial-time-trace-reconstruction-October-5-2026/build/manuscript/main.tex` | `d7e8ca4834d650385e7b4077dff3d78669ba407b` | `b4b4353f7c0ab2e95b1ee88fd44e66956245f50bbd566bf8d2f426e8f8ca1f1c` |
| `preprints/Uniform-quasipolynomial-time-trace-reconstruction-October-5-2026/build/manuscript/setup.tex` | `8b7ad40250108bd328a0007a69bd40773b797379` | `7cc821a1c9135bebf0ba8454ecacf137a4f98e61fc430cbf56a04f9b17bfc946` |
| `preprints/Universal-strong-Kadison-Kastler-stability-September-23-2026/build/sections/01-introduction.tex` | `50b24c60258085463fad9420d194367e58edc4bd` | `e31aae565518cba69d95578dcae352e2615b7ea46a9988e6d876fdd2d028e626` |
| `preprints/Universal-strong-Kadison-Kastler-stability-September-23-2026/build/sections/02-foundations.tex` | `1dea6e9aec2e2e3dc1c30bc3d2818ae01f1d5d2c` | `a47a1f2211bfe0b468522b58e7d7cb0f8732621a86c19e068ca4290a6761258f` |
| `preprints/Universal-strong-Kadison-Kastler-stability-September-23-2026/build/sections/03-amplification.tex` | `19118eb137979c03db262cbb12e191580dd00f96` | `60ea0b9fe62611874bde96924c71fb356a60e148b9531febfa506e560ca4f256` |
| `preprints/Weak-Hessian-bounds-along-every-geodesic-in-RCD-spaces-September-24-2026/build/sections/introduction.tex` | `3a92b5848b6da295eabc13bfc29d18c698459f61` | `f0bc665ef3338cfe7ca6c2f07e720d1d2da6b3583e397df6af5fa5a50222ae57` |
| `preprints/quantitative-lower-bounds-for-trace-reconstruction-September-24-2026/build/sections/introduction.tex` | `f3ec9956eb880ff56784dfd37ece9c3cc690f06b` | `1e553ce3e4bbad52e1632116d8fcb178b58081f1ab2ad6b0ceebf36245ed2972` |

## Disposition and cumulative coverage

{'ASSUMPTION_GAP': 13, 'UNFORMALIZED': 8, 'FULL_SEMANTIC_MATCH_PROVED': 2, 'PROPOSITION_LEVEL_ALIGNMENT': 1}. Cumulative after protected admission: 230/372 (58 full,69 aligned,47 gaps,56 no mapped); 142 remaining including separate legacy 342. No fresh compiler replay, proof certification, or campaign-wide theorem validation.
