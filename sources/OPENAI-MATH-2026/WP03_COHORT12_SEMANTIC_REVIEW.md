# WP03 cohort 12: twenty-four-family manuscript-semantic review

Owner: [MATHFORGE #332](https://github.com/grandchallenge/MATHFORGE/issues/332). Upstream openai/math@1581d4cbdd69a0faf34b2089614fe2a814316a6a, tree 45074722c918576d65b4c8be9686c76f508ba696. Protected base 0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de. Scope: selected proposition/model correspondence only; no proof-body adjudication, promotion, or certification.

## Selection and evidence boundary

182 already admitted IDs excluded, plus separate legacy 342. Prior set including 342: 001, 002, 003, 004, 005, 006, 007, 008, 009, 010, 011, 012, 013, 017, 019, 020, 021, 023, 024, 025, 026, 027, 028, 029, 030, 032, 034, 036, 047, 048, 050, 054, 056, 059, 063, 064, 071, 073, 075, 078, 081, 083, 084, 085, 091, 093, 094, 096, 098, 103, 105, 106, 108, 109, 110, 111, 112, 115, 118, 120, 121, 124, 126, 127, 128, 131, 132, 135, 136, 137, 139, 141, 144, 145, 146, 148, 149, 150, 151, 152, 155, 156, 158, 159, 160, 161, 164, 168, 169, 171, 173, 176, 177, 179, 180, 181, 183, 185, 187, 188, 189, 190, 191, 192, 193, 194, 195, 196, 198, 202, 214, 221, 231, 232, 233, 234, 236, 241, 242, 244, 245, 246, 248, 249, 252, 253, 255, 257, 259, 272, 273, 276, 277, 279, 280, 281, 287, 288, 292, 294, 295, 296, 297, 298, 299, 301, 303, 304, 306, 309, 312, 314, 317, 321, 322, 323, 326, 327, 328, 329, 330, 333, 334, 335, 338, 341, 342, 343, 352, 354, 355, 358, 362, 367, 368, 369, 370, 371, 372, 373, 374, 375, 376. 189 nonlegacy families remained; 372 total including 342. No remaining indexed WP02 revision-risk family; three withdrawn source rows have no family IDs. Impact nominations: 102, 107, 197, 282. Ambiguous stratum: first ten remaining numbered-doc families with no source-manifest match, excluding impact nominations, ordered by manuscript count then canonical family ID: 170, 186, 206, 230, 247, 256, 261, 266, 275, 307. Baseline: all 118 remaining families with at most two manuscripts excluding impact and ambiguous strata, ranked by SHA256 of UTF-8 "1581d4cb:WP03-C12:"+ID, lexicographic digest ascending, ID tie break; first ten 270, 366, 143, 130, 114, 038, 042, 167, 345, 065. This is a reproducible conditional stratification, not uniform across 372.

24 distinct families, 49 pinned manuscript entries, 17 numbered docs, 29 configs, 34 unique selected declarations. 7 bounded no-mapping dispositions have neither numbered doc nor direct source-path match. 16 exact-name joins to historical WP01 200-entry receipt index (13 explicit acceptance, 3 exit-zero only), 13 distinct receipt ledgers byte-verified. These are historical technical evidence, not semantic equivalence. No fresh Lean build. Source TeX, not rendered PDF, is compared; PDF blob identifies edition. 232 retained source files byte-verified against exact local Git objects, Git blob and SHA256 identities below. Local execution is OS-account only, not independent authentication.

All full matches are model/statement correspondence, not theorem validity. Supporting corollaries outside the selected targets are explicitly distinguished. F042 narrower indexed K3 manuscript scope distinguished from family headline; F197 torsion-free and F266 computer-assisted exact-three claims remain distinct from selected weaker results.

## 038 — Fujita’s freeness conjecture

UNFORMALIZED. Sep23 all smooth connected projective complex varieties dimension n≥1 and ample L, K_X+(n+1)L globally generated. On P^n with L=O(1) this is O, generated; K_X+nL=O(-1) not generated, distinguishes threshold. Global generation is evaluation surjective at every point, not merely existence of section or very ampleness. No numbered scope/direct source-path mapping.

- Pinned manuscript: `preprints/Fujitas-freeness-conjecture-September-23-2026/Fujitas-freeness-conjecture-September-23-2026.pdf`, Git blob `c91c48b4c31f0fa53f5885d808d1a5dcc5a9d8f6`.
- Source statement: `preprints/Fujitas-freeness-conjecture-September-23-2026/build/main.tex` (label `thm:main`, blob `95f2100f9733f99988457dcd95624a9c8451dd91`).
- Source statement: `preprints/Fujitas-freeness-conjecture-September-23-2026/build/main.tex` (label `cor:all-powers`, blob `95f2100f9733f99988457dcd95624a9c8451dd91`).
- Source statement: `preprints/Fujitas-freeness-conjecture-September-23-2026/build/sections/preliminaries.tex` (label `thm:kv`, blob `394f99a34deac379689064e59551e1c203973ffd`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 042 — Oka classification for minimal compact complex surfaces: Kodaira dimension zero and class VII

UNFORMALIZED. Pinned Sep23 manuscript is Every complex K3 surface is Oka: for m≥1 compact convex K⊂C^m, neighborhood U, holomorphic f:U→X and ε>0, entire holomorphic F uniformly ε-close on K in Hermitian distance. Constant f extends identically; approximation only on compact sets, not extension of arbitrary germ unchanged. Family headline broader than this indexed manuscript: no class VII classification inferred. Missing exact complex analytic approximation target in bounded crosswalk.

- Pinned manuscript: `preprints/Every-complex-K3-surface-is-Oka-September-23-2026/paper.pdf`, Git blob `472a8f0be07a335c4c49eeda76ae15e2bbe8830f`.
- Source statement: `preprints/Every-complex-K3-surface-is-Oka-September-23-2026/build/sections/introduction.tex` (label `thm:main`, blob `7cd8812db52c5b2d8388ca9b7c4106215fda9247`).
- Source statement: `preprints/Every-complex-K3-surface-is-Oka-September-23-2026/build/sections/introduction.tex` (label `cor:dense`, blob `7cd8812db52c5b2d8388ca9b7c4106215fda9247`).
- Source statement: `preprints/Every-complex-K3-surface-is-Oka-September-23-2026/build/sections/dense.tex` (label `cor:oka1`, blob `14caa9d71050ba5de9bcf422430b4fd0e4f3db60`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 065 — Virasoro constraints for complete intersections and projective-bundle towers

UNFORMALIZED. Sep24 smooth projective complete intersection ordinary unreduced total descendant potential satisfies Virasoro constraints all genera/classes and arbitrary insertions including primitive cohomology. Oct5 smooth projective base B, algebraic vector bundle rank≥2, lines convention X=P_B(E), V(B)⇒V(X). Trivial E yields product with projective space; does not cover arbitrary bundle automatically. Genus zero or ambient insertions alone weaker; reduced theory different. No numbered scope/direct path joins for either manuscript; missing GW descendant and Virasoro operator model.

- Pinned manuscript: `preprints/Virasoro-Constraints-under-Projectivization-October-5-2026/virasoro-constraints-under-projectivization.pdf`, Git blob `7ce0483ecff0e115ff210ee13b70741707e1aa28`.
- Pinned manuscript: `preprints/Virasoro-Constraints-for-Projective-Complete-Intersections-September-24-2026/article.pdf`, Git blob `55cc3d645cfa164aec59ed9583624d37acf8bbb2`.
- Source statement: `preprints/Virasoro-Constraints-under-Projectivization-October-5-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `6f67ded4ac2812ed1eea6a0118d60dfc501077ce`).
- Source statement: `preprints/Virasoro-Constraints-under-Projectivization-October-5-2026/build/sections/08-continuation.tex` (label `cont:exact`, blob `970851a58f3907c135487b58520a4c3fe3528ac9`).
- Source statement: `preprints/Virasoro-Constraints-for-Projective-Complete-Intersections-September-24-2026/build/sections/introduction.tex` (label `thm:main`, blob `ebb642830fb749af87d6c26e322a3ae34ad4250e`).
- Source statement: `preprints/Virasoro-Constraints-for-Projective-Complete-Intersections-September-24-2026/build/sections/detection.tex` (label `det:detection`, blob `00ad35ef6d4a0eccdd8b70ba726ce0788fe34317`).
- Source statement: `preprints/Virasoro-Constraints-for-Projective-Complete-Intersections-September-24-2026/build/sections/sewing.tex` (label `sew:transport`, blob `c84582b114dd98092c420dffddae69eda6f39322`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 102 — The Unique Games Conjecture and optimal approximation thresholds

PROPOSITION_LEVEL_ALIGNMENT. Five Sep23 manuscripts. UniqueGames BinaryGapReduction has fixed dimension≥1, alphabet bijection binary vector, simple bipartite graph translations, TM2 polynomial computation finite alphabet, all yes input ∃ labeling ≥1−ε, all no ∀ labeling ≤δ. MaxCut MainStatement all alphaGW<α≤1 gap reduction; VertexCover GapReduction strict yes <(1/2+1/m)n and no >(1−1/m)n, m≥4, explicit polynomial output; ratio tends to2, so choose m with ratio>α. every_fixed_factor_below_two transforms hypothetical approximation to ThreeSATDecision. MinUncut Reduction one finite alphabet machine with polynomial per fixed K≥2, yes opt≤threshold, no opt>K threshold. DirectedFeedback MainStatement all A≥1 and NP languages, gap reduction. Need exact 3SAT bit language, graph encodings/value normalization, nonempty edge/threshold and promise conventions, GW constant and NP machine correspondence. On one edge MaxCut optimum1 and MinUncut0, vertex cover1; maximizing satisfied vs minimizing unsatisfied are not same multiplicative objective. Translation subclass stronger than arbitrary permutation UG; no P≠NP established. 

- Pinned manuscript: `preprints/The-Unique-Games-Theorem-September-23-2026/paper.pdf`, Git blob `aa63747a898023b70df64f3988fe7ad465c84c68`.
- Pinned manuscript: `preprints/A-Direct-Proof-of-Optimal-Max-Cut-Hardness-September-23-2026/paper.pdf`, Git blob `06787a30a9409d724ed6e293db14156dd4d80621`.
- Pinned manuscript: `preprints/The-Factor-Two-Hardness-Threshold-for-Vertex-Cover-September-23-2026/paper.pdf`, Git blob `0ef808568ed51c689d7ce3f6e5899e1d9c01f4e5`.
- Pinned manuscript: `preprints/Constant-factor-hardness-of-Min-UnCut-September-23-2026/paper.pdf`, Git blob `c78f753bd60429a458620771008fe98ef1c50c92`.
- Pinned manuscript: `preprints/Constant-factor-hardness-of-directed-feedback-vertex-set-September-23-2026/paper.pdf`, Git blob `a3e5e059a5d0d359ca11fc5e258176171734e456`.
- Source statement: `preprints/The-Unique-Games-Theorem-September-23-2026/build/sections/00-introduction.tex` (label `thm:ugc`, blob `da53e7ca7263cebd6ed268b786e8b08ef71ffa16`).
- Source statement: `preprints/The-Unique-Games-Theorem-September-23-2026/build/sections/03-game.tex` (label `thm:parity`, blob `f6a8844a5ee70336d1e92c5bcfa089e5515f3bff`).
- Source statement: `preprints/The-Unique-Games-Theorem-September-23-2026/build/sections/04-matrix.tex` (label `thm:shortcode`, blob `0cb7fcbc340c3961cacd44c16cf90fed55f79428`).
- Source statement: `preprints/A-Direct-Proof-of-Optimal-Max-Cut-Hardness-September-23-2026/build/sections/introduction.tex` (label `thm:main`, blob `912186f714f2465079c48e9d1555bd904afa97d2`).
- Source statement: `preprints/A-Direct-Proof-of-Optimal-Max-Cut-Hardness-September-23-2026/build/sections/introduction.tex` (label `thm:gap`, blob `912186f714f2465079c48e9d1555bd904afa97d2`).
- Source statement: `preprints/The-Factor-Two-Hardness-Threshold-for-Vertex-Cover-September-23-2026/build/sections/introduction.tex` (label `thm:gap`, blob `8bbe13595c5ce217086b897cbee3d17254f23faa`).
- Source statement: `preprints/The-Factor-Two-Hardness-Threshold-for-Vertex-Cover-September-23-2026/build/sections/introduction.tex` (label `thm:hardness`, blob `8bbe13595c5ce217086b897cbee3d17254f23faa`).
- Source statement: `preprints/The-Factor-Two-Hardness-Threshold-for-Vertex-Cover-September-23-2026/build/sections/decoding.tex` (label `dec:soundness`, blob `2410384b306c989fbfb1ac81e4743a2d40262bf1`).
- Source statement: `preprints/Constant-factor-hardness-of-Min-UnCut-September-23-2026/build/sections/introduction.tex` (label `thm:main`, blob `5c6cbd2c0db17ac21ae231e3868e9f2632c0539e`).
- Source statement: `preprints/Constant-factor-hardness-of-Min-UnCut-September-23-2026/build/sections/introduction.tex` (label `cor:min-2cnf-deletion`, blob `5c6cbd2c0db17ac21ae231e3868e9f2632c0539e`).
- Source statement: `preprints/Constant-factor-hardness-of-Min-UnCut-September-23-2026/build/sections/inner-smoothing.tex` (label `thm:inner`, blob `f24be08c8d0d91d281e914eb35eee2795466e7d1`).
- Source statement: `preprints/Constant-factor-hardness-of-directed-feedback-vertex-set-September-23-2026/build/sections/introduction.tex` (label `thm:main`, blob `a65d64342c0ebfbbffa14a145cd4266d228e9752`).
- Source statement: `preprints/Constant-factor-hardness-of-directed-feedback-vertex-set-September-23-2026/build/sections/preliminaries.tex` (label `thm:games`, blob `07aff48db2b4452b0b4ba7d34306210e4aa86b24`).
- Source statement: `preprints/Constant-factor-hardness-of-directed-feedback-vertex-set-September-23-2026/build/sections/preliminaries.tex` (label `thm:friedgut`, blob `07aff48db2b4452b0b4ba7d34306210e4aa86b24`).
- Scope: `lean/docs/102.md` blob `6d70843b135770e41906c99f37f2fe3859067089`.
- Selected `OAI.UniqueGamesTheorem.theorem11`: config `lean/ComparatorChallenges/UniqueGamesTheorem.json` blob `9eafa9cbbd76b1d3bbaa0ad85fe3a6af483cd78b`; configured solution `lean/OAI/Computability/UniqueGames/Main.lean` blob `5f568e978156537b8ed92bcceb02943b2751a898`; actual declaration `lean/OAI/Computability/UniqueGames/Theorem.lean` blob `5946d0262d07a5b1e55778ab984ecf9b6d5b8a4c`. Direct imports inspected: 2.

```lean
theorem theorem11 (ε δ : ℝ)
    (hε : 0 < ε) (hεhalf : ε < 1 / 2)
    (hδ : 0 < δ) (hδhalf : δ < 1 / 2) :
    Nonempty (Explicit.MachineOutputContract.BinaryGapReduction ε δ)
```

- Selected `OAI.OptimalMaxCut.main`: config `lean/ComparatorChallenges/OptimalMaxCut.json` blob `f33d3ea92b14827b02eb4653bb74187eb108b8d0`; configured solution `lean/OAI/Computability/MaxCut/Main.lean` blob `ba1155880978dd1c4deb62c163d6086c36a233d9`; actual declaration `lean/OAI/Computability/MaxCut/Main.lean` blob `ba1155880978dd1c4deb62c163d6086c36a233d9`. Direct imports inspected: 10.

```lean
theorem main : MainStatement
```

- Selected `OAI.VertexCover.explicit_cover_gap`: config `lean/ComparatorChallenges/VertexCover.json` blob `c53e8279ecb8e1952aa49294c5788d1b3be4f1bf`; configured solution `lean/OAI/Computability/VertexCover/Main.lean` blob `073e2397866c1b22b34df5ccd2db964c9173b295`; actual declaration `lean/OAI/Computability/VertexCover/Main.lean` blob `073e2397866c1b22b34df5ccd2db964c9173b295`. Direct imports inspected: 6.

```lean
theorem explicit_cover_gap (m : ℕ) (hm : 4 ≤ m) : Nonempty (GapReduction m)
```

- Selected `OAI.VertexCover.every_fixed_factor_below_two`: config `lean/ComparatorChallenges/VertexCover.json` blob `c53e8279ecb8e1952aa49294c5788d1b3be4f1bf`; configured solution `lean/OAI/Computability/VertexCover/Main.lean` blob `073e2397866c1b22b34df5ccd2db964c9173b295`; actual declaration `lean/OAI/Computability/VertexCover/Main.lean` blob `073e2397866c1b22b34df5ccd2db964c9173b295`. Direct imports inspected: 6.

```lean
theorem every_fixed_factor_below_two (α : ℝ) (hα : 1 ≤ α) (hα2 : α < 2)
    (algorithm : Approximation α) : Nonempty ThreeSATDecision
```

- Selected `OAI.MinUncut.main`: config `lean/ComparatorChallenges/MinUncut.json` blob `212f6a5434499d004c7cf59c162cb7bdea2bfb25`; configured solution `lean/OAI/Computability/MinUncut/Main.lean` blob `93eb304eb102be38880f3e94e57dfbcbc5ad9feb`; actual declaration `lean/OAI/Computability/MinUncut/Main.lean` blob `93eb304eb102be38880f3e94e57dfbcbc5ad9feb`. Direct imports inspected: 5.

```lean
theorem main : Nonempty Reduction
```

- Selected `OAI.DirectedFeedback.main`: config `lean/ComparatorChallenges/DirectedFeedback.json` blob `025ba13479cd3a28faa0c76028399fdc28ce9705`; configured solution `lean/OAI/Computability/DirectedFeedback/Main.lean` blob `f85f7db5da3c288a149fa1b82965fae34d16a4c0`; actual declaration `lean/OAI/Computability/DirectedFeedback/Main.lean` blob `f85f7db5da3c288a149fa1b82965fae34d16a4c0`. Direct imports inspected: 4.

```lean
theorem main : MainStatement
```


## 107 — Matrix multiplication with exponent at most 9/4

PROPOSITION_LEVEL_ALIGNMENT. Three manuscripts Oct2 complex omega≤9/4, Sep24 complex omega<2.258, dual alpha>0.465, rectangular w(.709)<2.092, every field omega<2.371054886006746. Actual four declarations state omega≤9/4 (implies <2.258), alpha>93/200, rectangular omega<523/250, all fields exact strict rational bound. Model AdmissibleExponent ∀ε>0 ∃C>0 ∀n≥1 ∃correct MatrixAlgorithm cost≤C n^(τ+ε), omega inf, rectangular inner ceil(n^k), dual supremum k∈[0,1] with exponent2. Infimum≤τ entails for every ε an admissible exponent <τ+ε/2 provided admissible set nonempty/bounded below; naive cubic algorithm nonempty, nonnegative exponent lower bound from distinct output arithmetic obligations needs model check. Need exact arithmetic instruction/cost and uniformity conventions, not bit complexity or floating precision. n=1 scalar multiplication cost1; no claim of attained exact n^2.25 cost without epsilon. All-field constant not 9/4.

- Pinned manuscript: `preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/paper.pdf`, Git blob `2906d12b2a41d8b87bb47666ac7a26641078d62e`.
- Pinned manuscript: `preprints/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026.pdf`, Git blob `e2b0111de2c71532f25b1107ccbd45fe0aebb5d1`.
- Pinned manuscript: `preprints/Staggered-extraction-for-exact-matrix-multiplication-over-every-field-September-24-2026/Staggered-extraction-for-exact-matrix-multiplication-over-every-field-September-24-2026.pdf`, Git blob `e69d6ae52b88a6e72b55b809a8fa758340224bb3`.
- Source statement: `preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/build/paper.tex` (label `thm:main`, blob `4492e66c707b9329f763c46e7cc113ff21d2edc0`).
- Source statement: `preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/build/paper.tex` (label `cor:entropy`, blob `4492e66c707b9329f763c46e7cc113ff21d2edc0`).
- Source statement: `preprints/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026/build/introduction.tex` (label `thm:main`, blob `6b5dd1a6ac7f36b8dc046833960735094ca4e73f`).
- Source statement: `preprints/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026/build/rectangular/04-label-trees.tex` (label `thm:entropy`, blob `d5d8e4102af49d025017dc155394a6fa85b88e33`).
- Source statement: `preprints/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026/build/rectangular/04-label-trees.tex` (label `cor:balance`, blob `d5d8e4102af49d025017dc155394a6fa85b88e33`).
- Source statement: `preprints/Staggered-extraction-for-exact-matrix-multiplication-over-every-field-September-24-2026/build/sections/introduction.tex` (label `thm:main`, blob `c0d0654947cc5e4eafb50d8c59246f8768b7093d`).
- Source statement: `preprints/Staggered-extraction-for-exact-matrix-multiplication-over-every-field-September-24-2026/build/sections/joint-extraction.tex` (label `thm:joint-step`, blob `c884b8693be1793b8930c9710ae6e25c7f3c06e5`).
- Scope: `lean/docs/107.md` blob `b80de2d2cbef9b933a637978c6ea79a394a89b72`.
- Selected `OAI.MatrixMultiplication.complex_omega_le_nine_quarters`: config `lean/ComparatorChallenges/MatrixMultiplication.json` blob `05b80f27b970063376d5b76b83cdc9558f3aeef9`; configured solution `lean/OAI/LinearAlgebra/MatrixMultiplication/Main.lean` blob `7608542c58cf1d6e2955038e8b35f0a5fb127d0a`; actual declaration `lean/OAI/LinearAlgebra/MatrixMultiplication/Main.lean` blob `7608542c58cf1d6e2955038e8b35f0a5fb127d0a`. Direct imports inspected: 5.

```lean
theorem complex_omega_le_nine_quarters :
    Arithmetic.omega ℂ ≤ (9 : ℝ) / 4
```

- Selected `OAI.MatrixMultiplication.complex_alpha_gt_93_div_200`: config `lean/ComparatorChallenges/MatrixMultiplication.json` blob `05b80f27b970063376d5b76b83cdc9558f3aeef9`; configured solution `lean/OAI/LinearAlgebra/MatrixMultiplication/Main.lean` blob `7608542c58cf1d6e2955038e8b35f0a5fb127d0a`; actual declaration `lean/OAI/LinearAlgebra/MatrixMultiplication/Main.lean` blob `7608542c58cf1d6e2955038e8b35f0a5fb127d0a`. Direct imports inspected: 5.

```lean
theorem complex_alpha_gt_93_div_200 :
    (93 : ℝ) / 200 < Arithmetic.complexAlpha
```

- Selected `OAI.MatrixMultiplication.complex_rectangular_omega_lt_523_div_250`: config `lean/ComparatorChallenges/MatrixMultiplication.json` blob `05b80f27b970063376d5b76b83cdc9558f3aeef9`; configured solution `lean/OAI/LinearAlgebra/MatrixMultiplication/Main.lean` blob `7608542c58cf1d6e2955038e8b35f0a5fb127d0a`; actual declaration `lean/OAI/LinearAlgebra/MatrixMultiplication/Main.lean` blob `7608542c58cf1d6e2955038e8b35f0a5fb127d0a`. Direct imports inspected: 5.

```lean
theorem complex_rectangular_omega_lt_523_div_250 :
    Arithmetic.rectangularOmega ℂ ((709 : ℝ) / 1000) < (523 : ℝ) / 250
```

- Selected `OAI.MatrixAllFields.MatrixMultiplication.AllFieldMain.omega_lt_source_constant`: config `lean/ComparatorChallenges/MatrixFields.json` blob `ea0bc98d111a6298b8a786a17b024d9597eb1a2a`; configured solution `lean/OAI/LinearAlgebra/MatrixFields/Main.lean` blob `0b11e1d4cfb14928a79252bec978287718ebb470`; actual declaration `lean/OAI/LinearAlgebra/MatrixFields/Conclusions/AllFieldsBound.lean` blob `16e2687447f1512b599c65e24f07b608b19d9155`. Direct imports inspected: 3.

```lean
theorem omega_lt_source_constant (F : Type u) [Field F] :
    Arithmetic.omega F < (2371054886006746 : ℝ) / 10 ^ 15 ∧
    (2371054886006746 : ℝ) / 10 ^ 15 < (2371056 : ℝ) / 10 ^ 6
```


## 114 — Approximate counting of common integer polymatroid bases

ASSUMPTION_GAP. Sep23 common bases of two matroids on [n] rank r with independence oracles; CommonBasesFPRAS.MainTheorem finite Program, exact oracles, uniform resource bound, all random streams valid nonnegative rational output and exact zero if Z=0, fraction of finite bit tapes good≥1−δ. Oct5 common integer polymatroid bases with binary capacities and rank oracles, arbitrary integral vectors, stronger domain and bit bound. Matroid bases are 0/1 vectors; integer polymatroid on one coordinate rank2 has base (2), not a matroid subset of original ground set. Expanding binary capacities into copies may be exponential in bit length; no polynomial bridge established. Need machine/accuracy model for first and separate binary-capacity theorem. 

- Pinned manuscript: `preprints/An-FPRAS-for-Common-Integer-Polymatroid-Bases-with-Binary-Capacities-October-5-2026/polymatroid-fpras.pdf`, Git blob `e14bfb3d53cdab44e281d04c77cc26d8ec4e9876`.
- Pinned manuscript: `preprints/Approximate-counting-of-common-bases-of-two-matroids-September-23-2026/main.pdf`, Git blob `a021f085465d68d6309660f9d011b6afb02f7e38`.
- Source statement: `preprints/An-FPRAS-for-Common-Integer-Polymatroid-Bases-with-Binary-Capacities-October-5-2026/build/sections/introduction.tex` (label `thm:main`, blob `c74bce3869be3469749091b6f3ab60dbf61a81fa`).
- Source statement: `preprints/Approximate-counting-of-common-bases-of-two-matroids-September-23-2026/build/main.tex` (label `thm:main`, blob `dcfd7658e2aa165774ea1f41430e8f1d5574d128`).
- Source statement: `preprints/Approximate-counting-of-common-bases-of-two-matroids-September-23-2026/build/main.tex` (label `thm:BH`, blob `dcfd7658e2aa165774ea1f41430e8f1d5574d128`).
- Source statement: `preprints/Approximate-counting-of-common-bases-of-two-matroids-September-23-2026/build/main.tex` (label `cor:intersection`, blob `dcfd7658e2aa165774ea1f41430e8f1d5574d128`).
- Scope: `lean/docs/114.md` blob `b8e106e9c6c21ef6709291eb1a7af477f505b73a`.
- Selected `OAI.common_bases_fpras`: config `lean/ComparatorChallenges/CommonBasesFPRAS.json` blob `7505bbf7576e64badd350f647c4f526b1e405058`; configured solution `lean/OAI/Combinatorics/MatroidCounting/CommonBases.lean` blob `83e7e510797b85b7ef65b93d5983303245c3246b`; actual declaration `lean/OAI/Combinatorics/MatroidCounting/CommonBases.lean` blob `83e7e510797b85b7ef65b93d5983303245c3246b`. Direct imports inspected: 1.

```lean
theorem common_bases_fpras : CommonBasesFPRAS.MainTheorem
```


## 130 — Exact Fourier transforms below $`n\log n`$

PROPOSITION_LEVEL_ALIGNMENT. Two Sep25 papers. FourierCircuit MainStatement ∀c>0,N0≥2 ∃n≥N0 correct circuit size<c n log2 n, equivalent liminf0 of nonnegative normalized minimum circuit count (finite circuit exists by dense linear expression). DFTGoal and ConvGoal require one order program and solve program, root order positive <1024n³ (convolution <1024(2n−1)³), polynomial address cap, exact output, work includes order+root+solve, TimeBounds paperTime n(log n)^theta(loglog n)^(4−theta), decimalTime and little-o nlogn. Need exact field scalar/root primitive, allowed gate and word/tape cost model, theta constants and DFT normalization. n=1 identity and convolution scalar product; approximate FFT not exact. Subsequence circuit result alone not uniform all n algorithm. 

- Pinned manuscript: `preprints/An-explicit-power-saving-for-the-exact-discrete-Fourier-transform-September-25-2026/main.pdf`, Git blob `aa2790a4addefbaea542e5be40739ca7c645b090`.
- Pinned manuscript: `preprints/Finite-tensor-savings-and-exact-Fourier-circuits-September-25-2026/main.pdf`, Git blob `502242e4b5079187e46d4c991360dca17063820b`.
- Source statement: `preprints/An-explicit-power-saving-for-the-exact-discrete-Fourier-transform-September-25-2026/build/sections/introduction.tex` (label `thm:main`, blob `22171e11e7c43a367b823725514c7f424527217d`).
- Source statement: `preprints/An-explicit-power-saving-for-the-exact-discrete-Fourier-transform-September-25-2026/build/sections/introduction.tex` (label `cor:decimal`, blob `22171e11e7c43a367b823725514c7f424527217d`).
- Source statement: `preprints/An-explicit-power-saving-for-the-exact-discrete-Fourier-transform-September-25-2026/build/sections/introduction.tex` (label `cor:polynomial-multiplication`, blob `22171e11e7c43a367b823725514c7f424527217d`).
- Source statement: `preprints/Finite-tensor-savings-and-exact-Fourier-circuits-September-25-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `2f95210b98f4157658aaa494a218cbddccb35b94`).
- Source statement: `preprints/Finite-tensor-savings-and-exact-Fourier-circuits-September-25-2026/build/sections/04-packing-prices.tex` (label `thm:prices`, blob `f03044fea29598170e9276a05f59c843807b0b7a`).
- Source statement: `preprints/Finite-tensor-savings-and-exact-Fourier-circuits-September-25-2026/build/sections/04-packing-prices.tex` (label `price:word-bounds`, blob `f03044fea29598170e9276a05f59c843807b0b7a`).
- Scope: `lean/docs/130.md` blob `c4419a9add293ab5f0fd51c72a193238875affb3`.
- Selected `OAI.ExactFourier.main_theorem`: config `lean/ComparatorChallenges/ExactFourier.json` blob `eadf04c3e09caf9407a677899121c391909ea52a`; configured solution `lean/OAI/Computability/FourierCircuit/Main.lean` blob `a054afb45c1792326ba43360828d94f7edc22d08`; actual declaration `lean/OAI/Computability/FourierCircuit/Main.lean` blob `a054afb45c1792326ba43360828d94f7edc22d08`. Direct imports inspected: 1.

```lean
theorem main_theorem : MainStatement
```

- Selected `OAI.PowerSaving.transform_main`: config `lean/ComparatorChallenges/UniformFourier.json` blob `1979fcdcaa71194fc71859229091d9fd96deee51`; configured solution `lean/OAI/Computability/FourierTransform/Main.lean` blob `86ef40a7050feddb8de005b7a2f96fd9fcc2f24c`; actual declaration `lean/OAI/Computability/FourierTransform/Main.lean` blob `86ef40a7050feddb8de005b7a2f96fd9fcc2f24c`. Direct imports inspected: 2.

```lean
theorem transform_main : DFTGoal
```

- Selected `OAI.PowerSaving.convolution_main`: config `lean/ComparatorChallenges/UniformFourier.json` blob `1979fcdcaa71194fc71859229091d9fd96deee51`; configured solution `lean/OAI/Computability/FourierTransform/Main.lean` blob `86ef40a7050feddb8de005b7a2f96fd9fcc2f24c`; actual declaration `lean/OAI/Computability/FourierTransform/Main.lean` blob `86ef40a7050feddb8de005b7a2f96fd9fcc2f24c`. Direct imports inspected: 2.

```lean
theorem convolution_main : ConvGoal
```


## 143 — Hilbert's sixteenth problem: uniform bounds for limit cycles

ASSUMPTION_GAP. Sep24 Hilbert16 uniform B(d) for all planar real polynomial vector fields degree≤d in whole plane. Companion quintic Lienard exact maximum2. Actual QuinticLienard.main all polynomial F degree≤5, limit cycle defined nonconstant periodic solution image isolated in open neighborhood, cardinal≤2 and attained. Need check exact vector field equation convention. Restricted family not arbitrary planar polynomial vector fields: general system x'=x,y'=y not of Lienard form x'=y−F(x),y'=−x. Circle family of periodic orbits in harmonic oscillator not isolated and no limit cycles. No uniform arbitrary-d bound follows.

- Pinned manuscript: `preprints/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026.pdf`, Git blob `117d34d19bd49347be28adf8fc97fde82c20430c`.
- Pinned manuscript: `preprints/two-limit-cycles-for-quintic-lienard-systems-September-24-2026/two-limit-cycles-for-quintic-lienard-systems-September-24-2026.pdf`, Git blob `8cfa3edcd17b0bc5170f4e72485393a4c541f88c`.
- Source statement: `preprints/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026/build/sections/01-introduction.tex` (label `thm:uniform`, blob `5a2884e91fad9203ccaa8a33bd977ca952bf2fbc`).
- Source statement: `preprints/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026/build/sections/03-separation.tex` (label `thm:separation`, blob `32c6ea9d1301e6e348a10b9769d3407ae2e54d14`).
- Source statement: `preprints/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026/build/sections/04-calculus.tex` (label `thm:calculus`, blob `5046d23f5d0af4795d858c3ceacdc68a7b11b85d`).
- Source statement: `preprints/two-limit-cycles-for-quintic-lienard-systems-September-24-2026/build/sections/introduction.tex` (label `thm:main`, blob `cc2673312bd4a5e31104b9ca6ffe40efb9772032`).
- Source statement: `preprints/two-limit-cycles-for-quintic-lienard-systems-September-24-2026/build/sections/fitting.tex` (label `thm:quadratic-fit`, blob `c26d249d214025b4e66ca3e8a072236cd8c585d5`).
- Source statement: `preprints/two-limit-cycles-for-quintic-lienard-systems-September-24-2026/build/sections/model.tex` (label `thm:model-inequality`, blob `9bd170482cb2aff2314cda463783b514e3a8dca2`).
- Scope: `lean/docs/143.md` blob `c5bd183a050b32edf8c9c59f585de18e73a352bd`.
- Selected `OAI.QuinticLienard.main`: config `lean/ComparatorChallenges/QuinticLienard.json` blob `89f4500a1b15d5455e81e76f583faf1751db83b1`; configured solution `lean/OAI/Analysis/LienardCycles/Main.lean` blob `f8db625152ccc3b35e4d723f2ee41caf3f5bc803`; actual declaration `lean/OAI/Analysis/LienardCycles/Main.lean` blob `f8db625152ccc3b35e4d723f2ee41caf3f5bc803`. Direct imports inspected: 1.

```lean
theorem main :
    (∀ F : Polynomial ℝ, F.degree ≤ 5 → {C : Set Plane | IsLimitCycle F C}.encard ≤ 2) ∧
    (∃ F : Polynomial ℝ, F.degree ≤ 5 ∧ {C : Set Plane | IsLimitCycle F C}.encard = 2)
```


## 167 — Planar distinct distances and unit-distance bounds

FULL_SEMANTIC_MATCH_PROVED. Both Sep23 principal statements. PinnedDistances/Model defines Plane as EuclideanSpace R Fin2; distanceFiber excludes x and filters equal distance from x, richPairs ordered distinct (x,y) with multiplicity≥n^s. For any n≥2, denominator n(n−1) is number of ordered distinct pairs; F is supremum over exact n-point finite sets, same as source. Cardinalities range finitely among 0,…,n(n−1), so sup attained, no hidden compactness requirement. F=0 for n<2 irrelevant limit. UnitDistances Basic defines Sym2 unordered pairs, diagonal fails distance1, each pair counted once; u(n) sup over finite n-point sets, nonempty bounded by n² and actual max proved. Euclidean coordinate isometry preserves both definitions. Two distinct points at unit distance give u(2)=1; equilateral triangle gives three unordered unit pairs and six ordered ones; s>1 makes richPairs empty. Selected exact limit and exponent with 1≤β<4/3. Pinned corollary B(n,eps) not separately selected.

- Pinned manuscript: `preprints/The-weak-pinned-planar-distance-theorem-September-23-2026/paper.pdf`, Git blob `bf80b588b45c4c0dbbb49e5e128fbcbe4bc31d46`.
- Pinned manuscript: `preprints/A-power-saving-for-planar-unit-distances-September-23-2026/paper.pdf`, Git blob `bbca9448d3355cb94058420976795eb499032881`.
- Source statement: `preprints/The-weak-pinned-planar-distance-theorem-September-23-2026/build/sections/introduction.tex` (label `thm:main`, blob `ac5a73671f19cae8e88b3932faac2b08666bb60b`).
- Source statement: `preprints/The-weak-pinned-planar-distance-theorem-September-23-2026/build/sections/introduction.tex` (label `cor:pins`, blob `ac5a73671f19cae8e88b3932faac2b08666bb60b`).
- Source statement: `preprints/A-power-saving-for-planar-unit-distances-September-23-2026/build/sections/00-introduction.tex` (label `thm:main`, blob `9aa7ef1e02d2c940061b5a7ad84d3f385ae6d0d9`).
- Source statement: `preprints/A-power-saving-for-planar-unit-distances-September-23-2026/build/sections/02-prediction.tex` (label `pred:acceptance`, blob `ffb998bab6ff778f40fc276c94f81f68b3ac53e8`).
- Source statement: `preprints/A-power-saving-for-planar-unit-distances-September-23-2026/build/sections/02-prediction.tex` (label `pred:cross`, blob `ffb998bab6ff778f40fc276c94f81f68b3ac53e8`).
- Scope: `lean/docs/167.md` blob `80d4f1e938e4e1f6dd01ca0a4aaa5c52548967f1`.
- Selected `OAI.WeakPinned.main`: config `lean/ComparatorChallenges/PinnedDistances.json` blob `d813c8063702368cb97058d3dd77055176a9a764`; configured solution `lean/OAI/Geometry/PinnedDistances/Main.lean` blob `c81398d15d7539560d4ef2fee00f61ec022cc46c`; actual declaration `lean/OAI/Geometry/PinnedDistances/Main.lean` blob `c81398d15d7539560d4ef2fee00f61ec022cc46c`. Direct imports inspected: 1.

```lean
theorem main (s : ℝ) (hs : 0<s) : Tendsto (fun n : ℕ => F n s) atTop (𝓝 0)
```

- Selected `OAI.PlanarUnitDistances.main`: config `lean/ComparatorChallenges/PlanarUnitDistances.json` blob `6cf673e92784682bce651b4b8842e1cfe5d28d10`; configured solution `lean/OAI/Geometry/UnitDistances/Main.lean` blob `dde343f21e69f76a29facf701845859529c4460d`; actual declaration `lean/OAI/Geometry/UnitDistances/Main.lean` blob `dde343f21e69f76a29facf701845859529c4460d`. Direct imports inspected: 1.

```lean
theorem main : ∃ C β : ℝ, 0 < C ∧ 1 ≤ β ∧ β < (4 : ℝ) / 3 ∧
    ∀ n : ℕ, (u n : ℝ) ≤ C * (n : ℝ) ^ β
```


## 170 — Sharp logarithmic exponents for off-diagonal Ramsey numbers

FULL_SEMANTIC_MATCH_PROVED. Both Sep24 sources s=5 and every s≥6. Model RamseyProperty ∀ simple graphs on Fin n, s-clique or t-independent set, ramsey s t natural infimum. Two-color complete graph corresponds bijectively to simple graph of first-color edges, complement edges second color; clique and independent set precisely monochromatic complete subgraphs. Every finite n-vertex graph relabels to Fin n and preserves these properties. Classical finite Ramsey theorem ensures nonempty admissible set; least natural infimum exact. SharpBounds/MainBounds same C uniform in t,eps with threshold allowed to depend eps; s−1,s−2 natural subtraction agrees integer for s≥6. SharpExponent/MainLimit exact logarithm quotient and natural atTop. For s,t≥2, complete graph of size s−1 gives lower bound s; no edge graph of t−1 gives lower t. r(2,t)=t sanity case outside selected range. Lower and upper bounds imply log exponent by squeeze for t large (constant log C/loglog t→0); no exact leading coefficient claimed.

- Pinned manuscript: `preprints/The-Sharp-Logarithmic-Exponent-of-r-5-t-September-24-2026/paper.pdf`, Git blob `fa3a49742e9fb15c52ca4e191fd073342816851d`.
- Pinned manuscript: `preprints/Sharp-Logarithmic-Exponents-for-Fixed-Off-Diagonal-Ramsey-Numbers-September-24-2026/paper.pdf`, Git blob `fbd9cd4ef7a16a85482ae8759e1c4cb4a3970204`.
- Source statement: `preprints/The-Sharp-Logarithmic-Exponent-of-r-5-t-September-24-2026/build/introduction.tex` (label `thm:main`, blob `29d956efe69009b577043a62193aeaf65d0928ab`).
- Source statement: `preprints/The-Sharp-Logarithmic-Exponent-of-r-5-t-September-24-2026/build/compression-tree.tex` (label `thm:stream`, blob `29cf87f9639e2e2564952adb0f440d0f9926cc00`).
- Source statement: `preprints/The-Sharp-Logarithmic-Exponent-of-r-5-t-September-24-2026/build/predictor-statement.tex` (label `thm:predictor`, blob `bc3ba02a95f4d1e7c886e842efd0b4558d062b85`).
- Source statement: `preprints/Sharp-Logarithmic-Exponents-for-Fixed-Off-Diagonal-Ramsey-Numbers-September-24-2026/build/sections/00-introduction.tex` (label `intro:main`, blob `098eb1c1e1a155c7d5b4dc608527758523a5942a`).
- Source statement: `preprints/Sharp-Logarithmic-Exponents-for-Fixed-Off-Diagonal-Ramsey-Numbers-September-24-2026/build/sections/00-introduction.tex` (label `intro:prime-construction`, blob `098eb1c1e1a155c7d5b4dc608527758523a5942a`).
- Scope: `lean/docs/170.md` blob `70efd2165a2a8641719db2d532ec88a72e5eb56e`.
- Selected `OAI.SharpRamseyFive.main`: config `lean/ComparatorChallenges/RamseyFive.json` blob `7a2fb30b864b78af93d8e28cc8293cabe4d81a53`; configured solution `lean/OAI/Combinatorics/RamseyFive/Main.lean` blob `aa552a79bd96916e70578ef9975665b40045ad2b`; actual declaration `lean/OAI/Combinatorics/RamseyFive/Main.lean` blob `aa552a79bd96916e70578ef9975665b40045ad2b`. Direct imports inspected: 11.

```lean
theorem main : SharpBounds ∧ SharpExponent
```

- Selected `OAI.SharpLogRamsey.main`: config `lean/ComparatorChallenges/SharpLogRamsey.json` blob `edc379f2dc405744108216a889c034683e385e50`; configured solution `lean/OAI/Combinatorics/SharpRamsey/Main.lean` blob `7f055ba49c2d72958422e3ec7077904b4817168b`; actual declaration `lean/OAI/Combinatorics/SharpRamsey/Main.lean` blob `7f055ba49c2d72958422e3ec7077904b4817168b`. Direct imports inspected: 3.

```lean
theorem main (s : ℕ) (hs : 6 ≤ s) : MainBounds s ∧ MainLimit s
```


## 186 — Uniform influence and sharp thresholds for graph and hypergraph properties

ASSUMPTION_GAP. Sep25 graph sharp threshold for increasing nontrivial vertex-invariant Boolean properties n≥2, ε∈(0,1/2), same constant2^19 and log(1/(2ε))/log² n. Model graphQuantile inf p∈[0,1] mean≥a. Increasing nontrivial implies mean0 at p0 and mean1 at p1, polynomial continuity gives quantile crossing (strict monotonicity inside follows existence pivotal configuration). Model VertexInvariant all permutations, IncreasingGraphProperty coordinatewise. Sep25 variance bound for arbitrary nonmonotone invariant f with constant2^17, and Oct5 uniform hypergraph influence bound r≥3, C_r/log^(r/(r−1)) n, no monotonicity. Selected threshold does not express these variance inequalities. Parity of edge count invariant but nonmonotone; 3-uniform edge parity has different edge index space. Threshold width only constrains increasing family, no conclusion for arbitrary f. No proof-body failure inferred.

- Pinned manuscript: `preprints/A-uniform-influence-bound-for-hypergraph-properties-October-5-2026/hypergraph-influences.pdf`, Git blob `cfbe1ad082ee6080fa6e22d8461d887ad48c0d59`.
- Pinned manuscript: `preprints/A-Sharp-Threshold-Bound-for-Monotone-Graph-Properties-September-25-2026/paper.pdf`, Git blob `1186415677b71510274419449caac18e80361b7b`.
- Source statement: `preprints/A-uniform-influence-bound-for-hypergraph-properties-October-5-2026/build/introduction.tex` (label `thm:main`, blob `2aa63019182243bfcf968ab12862ae850b43ad90`).
- Source statement: `preprints/A-uniform-influence-bound-for-hypergraph-properties-October-5-2026/build/completion.tex` (label `cor:threshold`, blob `12326ab64ab5db954d8ee03c0261f617c42297f2`).
- Source statement: `preprints/A-Sharp-Threshold-Bound-for-Monotone-Graph-Properties-September-25-2026/build/sections/introduction.tex` (label `thm:threshold`, blob `62f8fb9cfdc4e34cc244ca9eac7ca294e52a74f7`).
- Source statement: `preprints/A-Sharp-Threshold-Bound-for-Monotone-Graph-Properties-September-25-2026/build/sections/introduction.tex` (label `thm:variance`, blob `62f8fb9cfdc4e34cc244ca9eac7ca294e52a74f7`).
- Scope: `lean/docs/186.md` blob `d3a23b263256b152d43fe6db36b04a2b390b323b`.
- Selected `OAI.Problem313.sharp_threshold_width`: config `lean/ComparatorChallenges/SharpThreshold.json` blob `5ee7a3ad4c64a57b23e49e668015636f2250e7b5`; configured solution `lean/OAI/Combinatorics/SharpThreshold/Main.lean` blob `521192a7b91503183b1ebb3973e5dd957553bdb6`; actual declaration `lean/OAI/Combinatorics/SharpThreshold/Main.lean` blob `521192a7b91503183b1ebb3973e5dd957553bdb6`. Direct imports inspected: 16.

```lean
theorem sharp_threshold_width :
    ∀ (n : ℕ) (f : GraphConfig n → Bool) (ε : ℝ), 2 ≤ n → VertexInvariant f → IncreasingGraphProperty f → NontrivialGraphProperty f → 0 < ε → ε < (1 / 2 : ℝ) → graphQuantile (1 - ε) f - graphQuantile ε f ≤ ((2 : ℝ) ^ 19 / (Real.log (n : ℝ)) ^ 2) * Real.log (1 / (2 * ε))
```


## 197 — A torsion-free group algebra that is not directly finite

ASSUMPTION_GAP. Four sources: Sep23 finite char2 field and finitely presented group with odd prime torsion, ab=1≠ba; Sep23 determinant conjecture integer group matrix invertible over rational group algebra and Fuglede–Kadison determinant strictly between0,1; Sep26 explicit odd prime min factor (choose(1200,600)!²+1), field p^4, finitely generated torsion group. Actual three corresponding targets plus general char2 main FG, direct finiteness witness; Odd parameters exact Nat.choose and Nat.minFac; determinant MainStatement rational unit, regular operator and positive determinant<1. Need exact finite group-ring arithmetic, representation, determinant spectral trace and constructive prescription bridges. Oct4 torsion-free finitely presented G over F2, ab=1, ac=0,c≠0, finite two-dimensional K(G,1), not among selected. In any ring ab=1 and ac=0,c≠0 implies ba≠1, else c=bac=0; conversely ab=1,ba≠1 yields c=1−ba with ac=0 and c≠0. This algebraic bridge does not transfer torsion-containing witness to torsion-free group or establish classifying complex. Finite group rings finite-dimensional over field are directly finite by injective/surjective multiplication, so finite group witness impossible.

- Pinned manuscript: `preprints/A-Torsion-Free-Group-Algebra-That-Is-Not-Directly-Finite-October-4-2026/direct-finiteness.pdf`, Git blob `fcfaf05635bf7dec540bedf00c68e6d561639be7`.
- Pinned manuscript: `preprints/A-Counterexample-to-Kaplanskys-Direct-Finiteness-Conjecture-in-Characteristic-Two-September-23-2026/paper.pdf`, Git blob `074ca0ef4637d9866d8ca388b0af865265a247a2`.
- Pinned manuscript: `preprints/A-Counterexample-to-the-Group-Ring-Determinant-Conjecture-September-23-2026/paper.pdf`, Git blob `523c58e2bd483ecbe0a59770fcdebffbf9cd47cd`.
- Pinned manuscript: `preprints/A-Counterexample-to-Kaplanskys-Direct-Finiteness-Conjecture-in-Odd-Characteristic-September-26-2026/paper.pdf`, Git blob `d4b0c77438bbc4ba53edc6829063740dce82569e`.
- Source statement: `preprints/A-Torsion-Free-Group-Algebra-That-Is-Not-Directly-Finite-October-4-2026/build/sections/introduction.tex` (label `thm:main`, blob `107081be5082fc34cb579c0419f2a5f597661ef2`).
- Source statement: `preprints/A-Torsion-Free-Group-Algebra-That-Is-Not-Directly-Finite-October-4-2026/build/sections/patterns.tex` (label `thm:bounded-patterns`, blob `aa487dedb44f64112ae61d7afa412efac7e97f5d`).
- Source statement: `preprints/A-Torsion-Free-Group-Algebra-That-Is-Not-Directly-Finite-October-4-2026/build/sections/planar.tex` (label `thm:no-arrangements`, blob `8a40e298e0299108e2f382ef16c4c7626d659f4b`).
- Source statement: `preprints/A-Counterexample-to-Kaplanskys-Direct-Finiteness-Conjecture-in-Characteristic-Two-September-23-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `f041ab793caffa97721683f2da19b629c8ec8f90`).
- Source statement: `preprints/A-Counterexample-to-Kaplanskys-Direct-Finiteness-Conjecture-in-Characteristic-Two-September-23-2026/build/sections/02-criterion.tex` (label `thm:criterion`, blob `69f49023ce062692a06675d7d4abc29a458e6eac`).
- Source statement: `preprints/A-Counterexample-to-Kaplanskys-Direct-Finiteness-Conjecture-in-Characteristic-Two-September-23-2026/build/sections/04-hypergraph.tex` (label `thm:hypergraph`, blob `28f0cf0f46f14204de8e74454b5e3922aed47887`).
- Source statement: `preprints/A-Counterexample-to-the-Group-Ring-Determinant-Conjecture-September-23-2026/build/main.tex` (label `thm:main`, blob `6e83920d90c433084d39127fd6696e1d6b8c812a`).
- Source statement: `preprints/A-Counterexample-to-the-Group-Ring-Determinant-Conjecture-September-23-2026/build/main.tex` (label `thm:input`, blob `6e83920d90c433084d39127fd6696e1d6b8c812a`).
- Source statement: `preprints/A-Counterexample-to-Kaplanskys-Direct-Finiteness-Conjecture-in-Odd-Characteristic-September-26-2026/build/sections/01-introduction.tex` (label `op:main`, blob `b9f59e8f5c0676ed8e2632b757ebc351e8e76e78`).
- Source statement: `preprints/A-Counterexample-to-Kaplanskys-Direct-Finiteness-Conjecture-in-Odd-Characteristic-September-26-2026/build/sections/03-modular.tex` (label `op:edge-zero`, blob `438357a9bbad67e892ee77f554a66cf5e1c742e5`).
- Source statement: `preprints/A-Counterexample-to-Kaplanskys-Direct-Finiteness-Conjecture-in-Odd-Characteristic-September-26-2026/build/sections/06-scalar-cellular.tex` (label `op:scalar`, blob `5354c938e9be87e38693f26715f887d9650439b9`).
- Scope: `lean/docs/197.md` blob `4fea1727a756f9d11ae5470f840000ce1bf70cf2`.
- Selected `OAI.KaplanskyCounterexample.finitelyPresented_counterexample`: config `lean/ComparatorChallenges/KaplanskyFinitelyPresented.json` blob `24d978aa6f9357ca3be7f5e52091760c77e98e07`; configured solution `lean/OAI/RingTheory/DirectFiniteness/FinitelyPresented.lean` blob `bbae66f5e9e8df3319e38d0935a5077dd46bef1e`; actual declaration `lean/OAI/RingTheory/DirectFiniteness/FinitelyPresented.lean` blob `bbae66f5e9e8df3319e38d0935a5077dd46bef1e`. Direct imports inspected: 4.

```lean
theorem finitelyPresented_counterexample :
    ∃ (K : Type) (_ : Field K) (_ : Fintype K) (_ : CharP K 2),
      ∃ (G : Type) (_ : Group G) (_ : Group.IsFinitelyPresented G),
        (∃ (ℓ : ℕ) (_ : ℓ.Prime) (_ : Odd ℓ) (g : G), orderOf g = ℓ) ∧
        ∃ a_out b_out : MonoidAlgebra K G, a_out * b_out = 1 ∧ b_out * a_out ≠ 1
```

- Selected `OAI.KaplanskyCounterexample.main_theorem`: config `lean/ComparatorChallenges/KaplanskyDirectFiniteness.json` blob `62b606d4571e59d0a677987277a0152797ee5d5e`; configured solution `lean/OAI/RingTheory/DirectFiniteness/Main.lean` blob `7a3f278c34d2aab0be5eae84210c79706c1b92c7`; actual declaration `lean/OAI/RingTheory/DirectFiniteness/Main.lean` blob `7a3f278c34d2aab0be5eae84210c79706c1b92c7`. Direct imports inspected: 1.

```lean
theorem main_theorem : MainClaim
```

- Selected `OAI.GroupRingDeterminant.main`: config `lean/ComparatorChallenges/GroupRingDeterminant.json` blob `ec8808475e4db1030986436736186289966ea077`; configured solution `lean/OAI/Analysis/GroupDeterminants/Main.lean` blob `96862b7e30d07bd89b8ef95f2c8b571d1e1b38fc`; actual declaration `lean/OAI/Analysis/GroupDeterminants/Main.lean` blob `96862b7e30d07bd89b8ef95f2c8b571d1e1b38fc`. Direct imports inspected: 2.

```lean
theorem main : MainStatement
```

- Selected `OAI.OddKaplansky.main_theorem`: config `lean/ComparatorChallenges/OddKaplansky.json` blob `9b0b049b08448c310984913e8cf0af637f19f3d4`; configured solution `lean/OAI/Algebra/OddKaplansky/Main.lean` blob `2c7a4d935a390a27d8ffc3062673cfa19344ce71`; actual declaration `lean/OAI/Algebra/OddKaplansky/Main.lean` blob `2c7a4d935a390a27d8ffc3062673cfa19344ce71`. Direct imports inspected: 1.

```lean
theorem main_theorem : MainClaim
```


## 206 — Finite lattice representation and undecidability

ASSUMPTION_GAP. Sep24 characterization/undecidability main four clauses: representable iff graph criterion, finite test at each size, undecidability, minimal nonrepresentable lattice >7, undecidable subgroup intervals. Companion negative solution existence nonrepresentable finite lattice and subgroup interval failure. Actual graph_criterion on finite lattice with bottom gives Representable↔HasGraphWitness; model finite algebra on Fin positive size and order isomorphism Congruence, colored graph existential. Finite nonempty lattice has bottom. Need graph-color constraints/finite test and signature model correspondence. Iff ∃ finite graph does not prove any no instance or undecidability; decidability per candidate size provides semi-decision only by unbounded search. Two-element lattice congruences of two-element set with no operations (or identity unary) representable; one-element lattice singleton. Missing minimality and both negative existence and decision lower bounds.

- Pinned manuscript: `preprints/Finite-Congruence-Lattices-Characterization-and-Undecidability-September-24-2026/paper.pdf`, Git blob `8141075329c18cea2e56af1cdb641c2e34c96007`.
- Pinned manuscript: `preprints/A-Negative-Solution-to-the-Finite-Lattice-Representation-Problem-September-24-2026/paper.pdf`, Git blob `40efd546716ed67ed8f005b71cc8876c21e5e8bf`.
- Source statement: `preprints/Finite-Congruence-Lattices-Characterization-and-Undecidability-September-24-2026/build/sections/introduction.tex` (label `m:main`, blob `84a808225a36543c040a3fcb9799c6a81f2f04ce`).
- Source statement: `preprints/Finite-Congruence-Lattices-Characterization-and-Undecidability-September-24-2026/build/sections/affine.tex` (label `f:negative-family`, blob `741c68830980fe81c6895dbf38badc7c3ccd11c7`).
- Source statement: `preprints/Finite-Congruence-Lattices-Characterization-and-Undecidability-September-24-2026/build/sections/affine.tex` (label `f:thm-almost-simple-reduction`, blob `741c68830980fe81c6895dbf38badc7c3ccd11c7`).
- Source statement: `preprints/A-Negative-Solution-to-the-Finite-Lattice-Representation-Problem-September-24-2026/build/sections/introduction.tex` (label `main:congruences`, blob `2847174936d9c83bed4f88f73d732fb67a3952fe`).
- Source statement: `preprints/A-Negative-Solution-to-the-Finite-Lattice-Representation-Problem-September-24-2026/build/sections/introduction.tex` (label `main:group`, blob `2847174936d9c83bed4f88f73d732fb67a3952fe`).
- Source statement: `preprints/A-Negative-Solution-to-the-Finite-Lattice-Representation-Problem-September-24-2026/build/sections/classification.tex` (label `cls:chain-rigidity`, blob `6044865a15f75edcfb9c2c2ce488912f36358569`).
- Scope: `lean/docs/206.md` blob `92f5bd40d2852719dea28d044acd61ee21db4c03`.
- Selected `OAI.FiniteCongruence.graph_criterion`: config `lean/ComparatorChallenges/FiniteCongruenceGraph.json` blob `d905b8d3b1408ddad902d49717f7b61f4043adb9`; configured solution `lean/OAI/Algebra/Universal/GraphCriterion.lean` blob `05cf6ad1cfee35a14417a28941df4ca1598a8d16`; actual declaration `lean/OAI/Algebra/Universal/GraphCriterion.lean` blob `05cf6ad1cfee35a14417a28941df4ca1598a8d16`. Direct imports inspected: 5.

```lean
theorem graph_criterion (Lat : Type) [Fintype Lat] [Lattice Lat] [OrderBot Lat] :
    Representable Lat ↔ HasGraphWitness Lat
```


## 230 — Exact Hausdorff gauges for SLE

ASSUMPTION_GAP. Sep25 deterministic gauge exists positive finite H^h on all real 0<s<t simultaneously a.s. Sep26 explicit h(r)=r^d(loglog(1/r))^(p/2), d=1+κ/8,p=2−d, bounded-region expectation finite and larger gauge non-sigma-finite corollary. Actual SourceLowerMainTarget all probability spaces and ordinary chordal SLE, 0<κ<8, every gauge with specified small radius formula, a.s. ∀s,t NNReal, positive measure only. HausdorffLimits hFormula same dimension and codimension/2; needs exact Loewner Brownian normalization and Hausdorff gauge covers. Positivity allows ∞; countable interval intersection alone cannot establish finite measure without upper estimates. For ordinary line interval dimension1, length gauge gives finite positive length while r^(1/2) gauge gives infinite measure; illustrative distinction, not SLE counterexample. No upper/expectation or non-sigma-finite result inferred.

- Pinned manuscript: `preprints/An-exact-Hausdorff-gauge-for-SLE-September-25-2026/An-exact-Hausdorff-gauge-for-SLE-September-25-2026.pdf`, Git blob `0c34b88a848e4848f07c8a9269ea077a8f78f7fa`.
- Pinned manuscript: `preprints/An-explicit-exact-Hausdorff-gauge-for-SLE-September-26-2026/An-explicit-exact-Hausdorff-gauge-for-SLE-September-26-2026.pdf`, Git blob `8132de95e2d4af846864ac29cf5bed17d5a4c39f`.
- Source statement: `preprints/An-exact-Hausdorff-gauge-for-SLE-September-25-2026/build/sections/introduction.tex` (label `thm:main`, blob `696998a572ce876db440f874fd3861de648365cf`).
- Source statement: `preprints/An-exact-Hausdorff-gauge-for-SLE-September-25-2026/build/sections/mass.tex` (label `mass:first-visit`, blob `06e4dc4aad2975410830460444d8a2fea9b04293`).
- Source statement: `preprints/An-exact-Hausdorff-gauge-for-SLE-September-25-2026/build/sections/multipoint.tex` (label `mp:level-moments`, blob `632ea694c92db7115db1bb81116f5e875284efdf`).
- Source statement: `preprints/An-explicit-exact-Hausdorff-gauge-for-SLE-September-26-2026/build/sections/introduction.tex` (label `thm:main`, blob `9047af46e134e13923940807a2b978fe631afae7`).
- Source statement: `preprints/An-explicit-exact-Hausdorff-gauge-for-SLE-September-26-2026/build/sections/introduction.tex` (label `cor:larger-gauge`, blob `9047af46e134e13923940807a2b978fe631afae7`).
- Source statement: `preprints/An-explicit-exact-Hausdorff-gauge-for-SLE-September-26-2026/build/sections/geometry.tex` (label `geom:restart-support`, blob `a11294d247d476e46d86a85b428267cfa82d7b20`).
- Scope: `lean/docs/230.md` blob `4a365b3f912f57f59ddbd8ddb8de07cd904b9768`.
- Selected `OAI.SLEExactGauge.sourceLowerMain_proved`: config `lean/ComparatorChallenges/SLELowerPositivity.json` blob `1c583f388f765a4e8dce2c084ea0b06ec66f155a`; configured solution `lean/OAI/Probability/SLE/LowerPositivity.lean` blob `7dbd420f4539ff70d5bb14ea1eb71ec607b07e23`; actual declaration `lean/OAI/Probability/SLE/LowerPositivity.lean` blob `7dbd420f4539ff70d5bb14ea1eb71ec607b07e23`. Direct imports inspected: 2.

```lean
theorem sourceLowerMain_proved : SourceLowerMainTarget
```


## 247 — An infinite finitely presented residually finite 2-group and a finitely presented nil algebra

ASSUMPTION_GAP. Sep23 infinite finitely presented periodic group, specifically St12 of F2 algebra R, and graded algebra augmentation ideal matrix-nil for all sizes in supporting theorem. Actual SourceBurnside.MainStatement and BurnsideStatement existential infinite finitely presented group periodic (∀g∃m>0,g^m=1), specific Steinberg 12 ring. Oct5 stronger infinite residually finite finitely presented 2-group (all orders finite powers of2), not expressed by Periodic or current selected conclusions. C3 periodic but not 2-group; finite groups residually finite but periodic alone does not imply residual finiteness. Need presentation/Steinberg model and separate finite quotient separation, 2-power order and matrix-nil algebra scope. Property T corollary not selected.

- Pinned manuscript: `preprints/An-infinite-finitely-presented-residually-finite-2-group-October-5-2026/residually-finite-torsion.pdf`, Git blob `9a633a8f56f4fc09d2fc9b7e64a6fcf3e2a82b8b`.
- Pinned manuscript: `preprints/An-infinite-finitely-presented-periodic-group-September-23-2026/paper.pdf`, Git blob `42fb13703affa2a113b2ba80c56a175cfa53a2bb`.
- Source statement: `preprints/An-infinite-finitely-presented-residually-finite-2-group-October-5-2026/build/sections/introduction.tex` (label `thm:main`, blob `7eafd5fbf392093f5eaf7873ad890311250dc176`).
- Source statement: `preprints/An-infinite-finitely-presented-residually-finite-2-group-October-5-2026/build/sections/detection.tex` (label `thm:detection`, blob `d7a827ba29221576b3bb1776b70925699afe383b`).
- Source statement: `preprints/An-infinite-finitely-presented-residually-finite-2-group-October-5-2026/build/sections/ring-phases.tex` (label `cor:phase-products`, blob `3efd117f158209e3365fc4d953b6bb64aa53d9d7`).
- Source statement: `preprints/An-infinite-finitely-presented-periodic-group-September-23-2026/build/paper.tex` (label `thm:main`, blob `3df3cc9d09211c25a626d33ea2041c22d0173f5d`).
- Source statement: `preprints/An-infinite-finitely-presented-periodic-group-September-23-2026/build/paper.tex` (label `cor:kazhdan`, blob `3df3cc9d09211c25a626d33ea2041c22d0173f5d`).
- Source statement: `preprints/An-infinite-finitely-presented-periodic-group-September-23-2026/build/sections/cancellation.tex` (label `thm:algebra`, blob `b52ff630b3a50878ee59f3d7a0e3cf70d0d38bdb`).
- Scope: `lean/docs/247.md` blob `48b7524fc27a628da6dcad6b41798ce7eaafd3b2`.
- Selected `OAI.SourceBurnside.thm_main`: config `lean/ComparatorChallenges/PeriodicGroup.json` blob `1dcbfe6db0fdcb67a65181b5b0f143f3fc8174e6`; configured solution `lean/OAI/GroupTheory/PeriodicGroups/Main.lean` blob `5f68f2b436bca63ab79f215158ddcf0f21ab3253`; actual declaration `lean/OAI/GroupTheory/PeriodicGroups/Main.lean` blob `5f68f2b436bca63ab79f215158ddcf0f21ab3253`. Direct imports inspected: 2.

```lean
theorem thm_main : MainStatement ∧ BurnsideStatement
```


## 256 — Nonsingular systems of equations over arbitrary groups

ASSUMPTION_GAP. Sep24 arbitrary group A, word in A*<t> exponent sum ±1, coefficient inclusion into normal-closure quotient injective. Actual Kervaire Model WordGroup=Monoid.Coprod A (Multiplicative ℤ), Unimodular exponent ±1, coefficientMap composite coproduct inclusion and quotient. Free product universal property and quotient by normal closure give precisely canonical group map. Oct5 m≤n system with rational full row rank, arbitrary nonzero determinants not necessarily ±1, all words killed simultaneously; selected single unimodular word does not cover even x²=a (exponent2). Rank0 word a≠1 would kill coefficient element, illustrating necessity of some premise. Need multivariable/free-group and simultaneous nonsingular theorem. Nontrivial quotient for arbitrary word companion corollary not established by selected unimodular interface alone.

- Pinned manuscript: `preprints/Nonsingular-systems-of-equations-over-arbitrary-groups-October-5-2026/nonsingular-systems-over-arbitrary-groups.pdf`, Git blob `48694a86b0e54c20faa0dcd29686039740e5f674`.
- Pinned manuscript: `preprints/The-Kervaire-Theorem-for-Groups-September-24-2026/The-Kervaire-Theorem-for-Groups-September-24-2026.pdf`, Git blob `b1363f19fb03b27e5615f3fe6d00f4b4555789f6`.
- Source statement: `preprints/Nonsingular-systems-of-equations-over-arbitrary-groups-October-5-2026/build/sections/introduction.tex` (label `thm:main`, blob `5b5ab071d895dc38c2675fe41bf6c4add37d911a`).
- Source statement: `preprints/Nonsingular-systems-of-equations-over-arbitrary-groups-October-5-2026/build/sections/fixed-space.tex` (label `thm:fixed-space`, blob `239951edce5480f672b4a3a85a5be4f9062324ac`).
- Source statement: `preprints/The-Kervaire-Theorem-for-Groups-September-24-2026/build/sections/introduction.tex` (label `thm:main`, blob `ba812a50604fc94127cf966f4290900b11a5e995`).
- Source statement: `preprints/The-Kervaire-Theorem-for-Groups-September-24-2026/build/sections/introduction.tex` (label `cor:kervaire`, blob `ba812a50604fc94127cf966f4290900b11a5e995`).
- Source statement: `preprints/The-Kervaire-Theorem-for-Groups-September-24-2026/build/sections/diagram.tex` (label `thm:planar`, blob `85e6b34341d7d6559b9c374c66e58e3eb967fa49`).
- Scope: `lean/docs/256.md` blob `d84092b79c3b5384daf059e00f0d18fb25453dcf`.
- Selected `OAI.Kervaire.coefficient_injective`: config `lean/ComparatorChallenges/Kervaire.json` blob `26c9bb1351e63e805cc7c67cbd71f451b530218e`; configured solution `lean/OAI/GroupTheory/Kervaire/Main.lean` blob `4e49368257d060a0339236acb8e04a5d338c8a6f`; actual declaration `lean/OAI/GroupTheory/Kervaire/Main.lean` blob `4e49368257d060a0339236acb8e04a5d338c8a6f`. Direct imports inspected: 1.

```lean
theorem coefficient_injective (A : Type u) [Group A] (w : WordGroup A)
    (hw : Unimodular w) : Function.Injective (coefficientMap w)
```


## 261 — Localization and delocalization in the Anderson model

ASSUMPTION_GAP. Sep23 2D pure point a.s., complete orthonormal eigenbasis, dense eigenvalues in [-4-h,4+h] for all fixed h>0. Actual PlanarAnderson.anderson_spectrum_ae gives existence bounded selfadjoint nearest-neighbor plus diagonal operator, spectrum exactly complex-real interval; disorderLaw infinite product conditional volume on [-h,h]. This is spectral set, not spectral type. Multiplication by x on L²([a,b],dx) has spectrum [a,b] purely ac; diagonal on ℓ² with dense entries has same spectrum pure point. Oct separate weak-disorder d≥3 ac windows and edge localization coexistence not selected. Need spectral projections, eigenbasis and a.c. measure theorem, sign convention for hopping (alternating lattice sign unitarily reverses nearest-neighbor hopping), probability fixed h not uniform event over h.

- Pinned manuscript: `preprints/Absolutely-Continuous-Spectrum-for-Weak-Disorder-Anderson-Models-in-Dimensions-at-Least-Three-September-23-2026/paper.pdf`, Git blob `a46f40b6cf413f7fdbb75678a7e789490f1ac377`.
- Pinned manuscript: `preprints/Pure-Point-Spectrum-for-the-Two-Dimensional-Anderson-Model-at-Every-Positive-Disorder-September-23-2026/paper.pdf`, Git blob `35751bee6663d24fe3266108244ce5b8ea5bc47a`.
- Source statement: `preprints/Absolutely-Continuous-Spectrum-for-Weak-Disorder-Anderson-Models-in-Dimensions-at-Least-Three-September-23-2026/build/01-introduction.tex` (label `thm:main`, blob `c9097dc71f5439b5e7beb207ac76f64d9f335757`).
- Source statement: `preprints/Absolutely-Continuous-Spectrum-for-Weak-Disorder-Anderson-Models-in-Dimensions-at-Least-Three-September-23-2026/build/01-introduction.tex` (label `cor:coexistence`, blob `c9097dc71f5439b5e7beb207ac76f64d9f335757`).
- Source statement: `preprints/Absolutely-Continuous-Spectrum-for-Weak-Disorder-Anderson-Models-in-Dimensions-at-Least-Three-September-23-2026/build/06-clearing.tex` (label `cor:core-decay`, blob `b77123ac72792f7a0946ec2027de6d07893ad989`).
- Source statement: `preprints/Pure-Point-Spectrum-for-the-Two-Dimensional-Anderson-Model-at-Every-Positive-Disorder-September-23-2026/build/sections/introduction.tex` (label `main:theorem`, blob `8390141d73f582f92a16935c03242512e664181c`).
- Source statement: `preprints/Pure-Point-Spectrum-for-the-Two-Dimensional-Anderson-Model-at-Every-Positive-Disorder-September-23-2026/build/sections/bootstrap.tex` (label `boot:fractional`, blob `8a95ff038526a7ca8f585a121091b7f39e8756dc`).
- Source statement: `preprints/Pure-Point-Spectrum-for-the-Two-Dimensional-Anderson-Model-at-Every-Positive-Disorder-September-23-2026/build/sections/hierarchy.tex` (label `hier:comparison`, blob `b918e6049d7ddc94317f8875a0b4dde863ad6b6b`).
- Scope: `lean/docs/261.md` blob `cd3caead32a1843ae8254752c3619a4944363a2f`.
- Selected `OAI.PlanarAnderson.anderson_spectrum_ae`: config `lean/ComparatorChallenges/PlanarAndersonSpectrum.json` blob `76020286d5aad5bec182ab2195de815d398cda53`; configured solution `lean/OAI/MathematicalPhysics/PlanarAnderson/Spectrum.lean` blob `7014cba07672bbf74e60a603123bb13a6a1d2336`; actual declaration `lean/OAI/MathematicalPhysics/PlanarAnderson/Spectrum.lean` blob `7014cba07672bbf74e60a603123bb13a6a1d2336`. Direct imports inspected: 1.

```lean
theorem anderson_spectrum_ae {h : ℝ} (hh : 0 < h) :
    ∀ᵐ v ∂disorderLaw h, ∃ H : Hilbert →L[ℂ] Hilbert,
      IsAndersonOperator v H ∧ IsSelfAdjoint H ∧ spectrum ℂ H = spectralInterval h
```


## 266 — Exactly three mutually unbiased bases in dimension six

ASSUMPTION_GAP. Sep24 maximum MUB N(6)=3 conditional on specified arithmetic/compiler complete execution; separate no seven bases and Fourier vanishing for non-Tao Hadamard. Actual fourier_and_family_bound states same Fourier vanishing model and all attainable n≤5, stronger than no seven but weaker than no four; HadamardSix rowRatio_cubeFiber_sum_zero auxiliary assumes both H and entrywiseSquare Hadamard and two distinct cube fibers. Need Hadamard equivalence/Fourier charge normalization and orthonormal basis model. n≤5 excludes 6,7 but permits4,5, so cannot establish exact3. Standard basis and normalized DFT give two mutually unbiased bases by each coefficient modulus1/sqrt6; no computational exclusion of fourth verified here. No replay of manuscript's rounding/compiler run, no conflation of formal bound with observed certificate.

- Pinned manuscript: `preprints/The-maximum-number-of-mutually-unbiased-bases-in-dimension-six-September-24-2026/The-maximum-number-of-mutually-unbiased-bases-in-dimension-six-September-24-2026.pdf`, Git blob `f875d0608aecd9138f1a027695c69c3b10fab419`.
- Pinned manuscript: `preprints/Exact-Fourier-certificates-for-complex-Hadamard-matrices-of-order-six-September-24-2026/Exact-Fourier-certificates-for-complex-Hadamard-matrices-of-order-six-September-24-2026.pdf`, Git blob `9bb19ac5f119f87b3b042be5e7df4fe2154472d7`.
- Source statement: `preprints/The-maximum-number-of-mutually-unbiased-bases-in-dimension-six-September-24-2026/build/sections/introduction.tex` (label `thm:main`, blob `9dc4d63c743c09531b4f62897ce17536987769be`).
- Source statement: `preprints/The-maximum-number-of-mutually-unbiased-bases-in-dimension-six-September-24-2026/build/sections/introduction.tex` (label `cor:adjoint-cartan`, blob `9dc4d63c743c09531b4f62897ce17536987769be`).
- Source statement: `preprints/The-maximum-number-of-mutually-unbiased-bases-in-dimension-six-September-24-2026/build/sections/completion.tex` (label `completion:dual-certificates`, blob `3c975874e02af8fc919f98b43aeae9e73df7fad8`).
- Source statement: `preprints/Exact-Fourier-certificates-for-complex-Hadamard-matrices-of-order-six-September-24-2026/build/paper.tex` (label `thm:main`, blob `19a2e5df32c2df1a24e73be45a6b86216100c872`).
- Source statement: `preprints/Exact-Fourier-certificates-for-complex-Hadamard-matrices-of-order-six-September-24-2026/build/paper.tex` (label `thm:fourier`, blob `19a2e5df32c2df1a24e73be45a6b86216100c872`).
- Source statement: `preprints/Exact-Fourier-certificates-for-complex-Hadamard-matrices-of-order-six-September-24-2026/build/sections/02-pair-moments.tex` (label `cor:dichotomy`, blob `bb7e7f1de3ed9608b655865ff6e7f11734198665`).
- Scope: `lean/docs/266.md` blob `7c20d45303024a7e0ac7db1e65e95b24eec0f81d`.
- Selected `OAI.MUB6.fourier_and_family_bound`: config `lean/ComparatorChallenges/MUBSix.json` blob `e7ca6af996cfe93e34d55bba7a9c78e42bd01769`; configured solution `lean/OAI/Analysis/MutuallyUnbiased/Main.lean` blob `ce99ba709ed15dc843452a3a3deddc9f1f9df3e9`; actual declaration `lean/OAI/Analysis/MutuallyUnbiased/Main.lean` blob `ce99ba709ed15dc843452a3a3deddc9f1f9df3e9`. Direct imports inspected: 16.

```lean
theorem fourier_and_family_bound :
    (∀ H : CMatrix, IsHadamard H → ¬Equivalent H tao →
      ∀ π : Equiv.Perm Coord, g H (permuteCharge π alpha) = 0) ∧
    (∀ n : ℕ, Attainable n → n ≤ 5)
```

- Selected `OAI.HadamardSix.rowRatio_cubeFiber_sum_zero`: config `lean/ComparatorChallenges/HadamardCubeFiber.json` blob `523adb1af0185b2c893afe948daa80eb1aedb349`; configured solution `lean/OAI/LinearAlgebra/Hadamard/Main.lean` blob `b500e234334003ebdd4e2eaee29dfe8120e6f18e`; actual declaration `lean/OAI/LinearAlgebra/Hadamard/CubeFibers.lean` blob `bca9eee495054610dd221ca08e874fd9d215a5a5`. Direct imports inspected: 1.

```lean
lemma rowRatio_cubeFiber_sum_zero {H : Matrix6} (hH : IsComplexHadamard H)
    (hs : IsComplexHadamard (entrywiseSquare H)) {i j : Index} (hij : i ≠ j)
    (a b : ℂ) (hne : a ≠ b)
    (hab : ∀ k, rowRatio H i j k ^ 3 = a ∨ rowRatio H i j k ^ 3 = b) :
    ∑ k ∈ cubeFiber (rowRatio H i j) a, H i k * star (H j k) = 0
```


## 270 — Threshold and positive-energy bound states of the BFSS matrix model

UNFORMALIZED. Sep24 SU(N) BFSS Hamiltonian physical gauge-invariant Hilbert space kernel dimension1 for every N≥2, Spin(9)-invariant and even fermion grading. Oct5 relative SU2 BFSS positive-energy orthonormal eigenvectors sequence E_j>0→∞ in operator domain. Threshold kernel claim and positive point spectrum distinct: e.g. diagonal operator on ℓ² with entries 0,1,2,… satisfies both spectral patterns but says nothing about BFSS; unique ground state alone doesn't imply positive eigenvalues (operator direct sum zero and multiplication by x on L²(1,∞)). Need supersymmetric Hamiltonian domain, gauge constraints and physical spectral definitions. No numbered scope/direct path joins.

- Pinned manuscript: `preprints/The-unique-threshold-bound-state-of-the-SU-N-BFSS-model-September-24-2026/paper.pdf`, Git blob `c19590484e2264521ab8cc87223dbf2386afcf26`.
- Pinned manuscript: `preprints/Positive-eigenvalues-of-the-relative-SU-2-BFSS-Hamiltonian-October-5-2026/positive-eigenvalues-relative-su2-bfss.pdf`, Git blob `cca4d207595c1da59d77ed78b3cce276e509674a`.
- Source statement: `preprints/The-unique-threshold-bound-state-of-the-SU-N-BFSS-model-September-24-2026/build/manuscript/sections/01-introduction.tex` (label `thm:main`, blob `92e36f929d437f2ea83ebd5877d973e421179900`).
- Source statement: `preprints/The-unique-threshold-bound-state-of-the-SU-N-BFSS-model-September-24-2026/build/manuscript/sections/06-profiles.tex` (label `prof:full-exhaustion`, blob `bae66e2cb8760418ed3e3b4627dfec1bca68a111`).
- Source statement: `preprints/Positive-eigenvalues-of-the-relative-SU-2-BFSS-Hamiltonian-October-5-2026/build/positive-eigenvalues-relative-su2-bfss.tex` (label `thm:main`, blob `12c5fffb5f90b48856f60fb0e93c18e2490c5f1b`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 275 — QMA-hardness of continuum Coulomb energy

PROPOSITION_LEVEL_ALIGNMENT. Sep24 unit and binary nuclear charges promise problems: rational distinct positions, unary electron number, rational thresholds gap≥1/L, fermionic electronic Coulomb energy, classical deterministic poly many-one reduction, output gap≥1 and polynomial resource sizes. Actual unit_coulomb_qmaHard and binary_coulomb_qmaHard use encoded PromiseProblem, valid inputs, EReal energy≤lower vs≥upper; QMAHard ∀ bit promises in InQMA, Nonempty polynomial many-one. Need valid-input encoding length, charge convention, antisymmetric Sobolev Hilbert form and groundEnergy equality, QMA verifier/uniform computation and reduction output gap1 beyond generic gap validity. A gap-positive promise separates yes/no; exact threshold degeneracy excluded. No membership in QMA claimed, no finite discretized surrogate accepted as continuum.

- Pinned manuscript: `preprints/Continuum-Coulomb-hardness-with-binary-nuclear-charges-September-24-2026/Continuum-Coulomb-hardness-with-binary-nuclear-charges-September-24-2026.pdf`, Git blob `983df0d6be0b54c38e2cd88072540bcfad0c5689`.
- Pinned manuscript: `preprints/QMA-hardness-of-continuum-Coulomb-energy-with-unit-nuclear-charges-September-24-2026/QMA-hardness-of-continuum-Coulomb-energy-with-unit-nuclear-charges-September-24-2026.pdf`, Git blob `b039d0f9ba7654939e9e4a9f268575e576d5c2b0`.
- Source statement: `preprints/Continuum-Coulomb-hardness-with-binary-nuclear-charges-September-24-2026/build/sections/00-introduction.tex` (label `thm:main`, blob `d7e26e2ab009efd167ae1a9b65a8f4e040cf78d3`).
- Source statement: `preprints/Continuum-Coulomb-hardness-with-binary-nuclear-charges-September-24-2026/build/sections/01-finite-models.tex` (label `thm:source`, blob `609eb0752e3db56cb7fab8033c2e622ce86c922b`).
- Source statement: `preprints/QMA-hardness-of-continuum-Coulomb-energy-with-unit-nuclear-charges-September-24-2026/build/introduction.tex` (label `thm:main`, blob `582ad0d9d0c300496702155bec662036ccabf9bd`).
- Scope: `lean/docs/275.md` blob `85c1f1f8df0a30bb4a69c87d689eefe0e5e6c3e4`.
- Selected `OAI.ContinuumCoulomb.unit_coulomb_qmaHard`: config `lean/ComparatorChallenges/ContinuumCoulombHardness.json` blob `8e14b260a545147e056f55ce399a8690f69075c2`; configured solution `lean/OAI/MathematicalPhysics/ContinuumCoulomb/Reduction/Hardness.lean` blob `89e66252aab11bea3b02553d397098d7212bd235`; actual declaration `lean/OAI/MathematicalPhysics/ContinuumCoulomb/Reduction/Hardness.lean` blob `89e66252aab11bea3b02553d397098d7212bd235`. Direct imports inspected: 2.

```lean
theorem unit_coulomb_qmaHard : QMAHard unitCoulombCodec.encode unitCoulombPromise
```

- Selected `OAI.ContinuumCoulomb.binary_coulomb_qmaHard`: config `lean/ComparatorChallenges/ContinuumCoulombHardness.json` blob `8e14b260a545147e056f55ce399a8690f69075c2`; configured solution `lean/OAI/MathematicalPhysics/ContinuumCoulomb/Reduction/Hardness.lean` blob `89e66252aab11bea3b02553d397098d7212bd235`; actual declaration `lean/OAI/MathematicalPhysics/ContinuumCoulomb/Reduction/Hardness.lean` blob `89e66252aab11bea3b02553d397098d7212bd235`. Direct imports inspected: 2.

```lean
theorem binary_coulomb_qmaHard : QMAHard binaryCoulombCodec.encode binaryCoulombPromise
```


## 282 — From scale symmetry to local conformal symmetry in four-dimensional QFT

UNFORMALIZED. Sep26 conditional operational QFT theorem, full Assumption framework including finite scaling support of each original field. T^(4),V^(3) affine Ward components, Hermitian dimension2 scalar L, div V=Box L; improve T by (∂μ∂ν−ημνBox)L/3, symmetric conserved traceless and preserves affine charges, local conformal Killing Ward identities. In flat 4D improvement divergence vanishes by commuting derivatives, trace (1−4)Box L/3=−Box L, consistent with trace Ward identity. This algebra does not construct L or prove Ward framework; scale invariance alone not stated sufficient. No numbered scope/direct path match; missing operator-valued distribution/physical field and Ward model.

- Pinned manuscript: `preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/main.pdf`, Git blob `4972c7bf7f0941d12b34f29d4880ec24abc3cd40`.
- Source statement: `preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `67c260abc546d7a74a1917c755653b27d094e2a2`).
- Source statement: `preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/build/sections/03-null-current.tex` (label `N:reflected-agreement`, blob `4eacb1f5ef0beb8ffd97e41f5d17e539003fcf1f`).
- Source statement: `preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/build/sections/05-charges-cones.tex` (label `C:canonical-Pi`, blob `57ffc86bea2cc0a970b7e93838e2def072fe4141`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 307 — Failure of rational injectivity for maximal coarse assembly

ASSUMPTION_GAP. Sep23 reduced/ordinary coarse assembly for separated union finite connected graphs bounded degree, infinite-order alpha in KX1 mapped zero to K1(C*(X)). Actual bounded_geometry_graph_counterexample_unconditional supplies graph finiteness/connectedness, uniform degree, proper uniformly discrete uniform finite balls, n·alpha nonzero all nonzero integers, constructedCoarseAssembly alpha=0 and rational noninjectivity. Need exact Rips K-homology and Roe algebra map correspondence. Oct5 maximal coarse assembly target stronger: maximal completion surjects onto reduced, reduced zero image does not imply maximal zero; abstract projection Z⊕Z→Z kills second coordinate, so reduced vanishing may leave nonzero maximal class. No maximal target in selected conclusion. Infinite order ensures nonzero tensor Q by localization; finite-order class would disappear.

- Pinned manuscript: `preprints/Failure-of-rational-injectivity-for-maximal-coarse-assembly-October-5-2026/paper.pdf`, Git blob `e573012646001787e0aa57badf79ffae51bc468d`.
- Pinned manuscript: `preprints/A-counterexample-to-the-coarse-Novikov-conjecture-September-23-2026/paper.pdf`, Git blob `388e1752343301c9f4e444b6956bdaed7cb22460`.
- Source statement: `preprints/Failure-of-rational-injectivity-for-maximal-coarse-assembly-October-5-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `cb6597b0c9e6f38773a61192ab61c352cf08e71c`).
- Source statement: `preprints/A-counterexample-to-the-coarse-Novikov-conjecture-September-23-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `39faa6d20b81e95f8f0cb66f7739226dd3e9b7c8`).
- Scope: `lean/docs/307.md` blob `c8e04530f3808bd9a4073e9731db397e4b5e396a`.
- Selected `OAI.CoarseAssembly.bounded_geometry_graph_counterexample_unconditional`: config `lean/ComparatorChallenges/CoarseAssembly.json` blob `a1e80e4fa21d1c36f6bb416ac573121716807c29`; configured solution `lean/OAI/Topology/CoarseAssembly.lean` blob `243560dd4aeb27c7dac15a401aad3d9545a24e25`; actual declaration `lean/OAI/Topology/CoarseAssembly/UnconditionalConclusion.lean` blob `a4ff18ccc4a11dc7dbf6ce764752c6288b6eade0`. Direct imports inspected: 3.

```lean
theorem bounded_geometry_graph_counterexample_unconditional :
    (∀ j, Finite (FiberVertex j) ∧
      (fiberedGraph elementaryMoves chosenHolonomyUnit j).Connected) ∧
    (∃ D : ℕ, ∀ j (x : FiberVertex j),
      Nat.card {y // (fiberedGraph elementaryMoves chosenHolonomyUnit j).Adj x y} ≤ D) ∧
    ProperSpace VertexUnion ∧ UniformFiniteBalls VertexUnion ∧
      (∀ x y : VertexUnion, x ≠ y → 1 ≤ dist x y) ∧
      ∃ α : KX1 VertexUnion,
        (∀ n : ℤ, n ≠ 0 → n • α ≠ 0) ∧ constructedCoarseAssembly α = 0 ∧
        (1 : ℚ) ⊗ₜ[ℤ] α ≠ 0 ∧
        ¬ Function.Injective constructedCoarseAssembly ∧
        ¬ Function.Injective (constructedCoarseAssembly.toIntLinearMap.lTensor ℚ)
```


## 345 — Infinitely many closed geodesics on Riemannian spheres and closed three-manifolds

UNFORMALIZED. Sep24 every smooth metric on standard S^n n≥2 infinitely many prime closed geodesics with pairwise distinct images; finite spherical cover and all closed smooth three-manifolds corollaries. Round sphere has infinitely many great circles; iterates of one geodesic do not count (same image and nonprime). No assertion of infinitely many simple embedded geodesics. Missing Riemannian closed geodesic, period and geometric distinctness model; no numbered scope/direct source match.

- Pinned manuscript: `preprints/Infinitely-many-closed-geodesic-images-on-every-Riemannian-sphere-September-24-2026/paper.pdf`, Git blob `94fbddbb1d21dab6964c868640fcc2c233c990d1`.
- Source statement: `preprints/Infinitely-many-closed-geodesic-images-on-every-Riemannian-sphere-September-24-2026/build/sections/introduction.tex` (label `thm:spheres`, blob `21397caf12e39706280d3b1f45f76e8c90bfb604`).
- Source statement: `preprints/Infinitely-many-closed-geodesic-images-on-every-Riemannian-sphere-September-24-2026/build/sections/introduction.tex` (label `cor:finite-cover`, blob `21397caf12e39706280d3b1f45f76e8c90bfb604`).
- Source statement: `preprints/Infinitely-many-closed-geodesic-images-on-every-Riemannian-sphere-September-24-2026/build/sections/introduction.tex` (label `cor:three-manifolds`, blob `21397caf12e39706280d3b1f45f76e8c90bfb604`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 366 — The planar Mumford–Shah regularity conjecture and local weak-L4 gradient bounds

UNFORMALIZED. Sep24 reduced absolute Mumford–Shah minimizer (u,K) bounded Lipschitz planar domain, bounded g; every interior K point locally one C^{1,alpha} arc, endpoint arc, or three arcs meeting 120 degrees; finitely many global connected components meeting each U compactly contained. Weak-L4 gradient corollary tail ≤C_U t^-4; layer-cake gives L^p for p<4 locally, not strong L4. Constant datum with u=g constant and K empty zero energy; crossing four arms is not one of allowed configurations. Nonminimal stationary configurations not covered. Missing reduced minimizer, free discontinuity energy, local structure and gradient distribution model. No numbered scope/direct path match.

- Pinned manuscript: `preprints/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026.pdf`, Git blob `0c7629c6249952a3da83a6ab83d8ba966aa555bb`.
- Source statement: `preprints/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026/build/sections/introduction.tex` (label `thm:main`, blob `08411dfa90594fe0d046287f2a94f2c088440ab7`).
- Source statement: `preprints/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026/build/sections/completion.tex` (label `cor:classification`, blob `f198bad762754e73844d69e3a875a0cee54856a0`).
- Source statement: `preprints/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026/build/sections/completion.tex` (label `cor:weak-l4`, blob `f198bad762754e73844d69e3a875a0cee54856a0`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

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

## Historical WP01 exact-name joins

Only protected historical receipt evidence; no fresh comparator replay. Exit zero without explicit acceptance is not explicit acceptance.
- Index 53: OAI.ExactFourier.main_theorem; run 41157097083, artifact 13025788408, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_053_COMPARATOR_RECEIPT_LEDGER.json` blob `40c720d0f03a3ef0cc4fbfd3e62f6b7a24f46077`, SHA256 `5b827cb15abc4e421d1f0acff475a4ad8fe0226f501a28339d134297bf9affed`.
- Index 65: OAI.GroupRingDeterminant.main; run 41223599230, artifact 13051482620, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_065_COMPARATOR_RECEIPT_LEDGER.json` blob `b5fbc03e97900e8ba600fac80e69475a8dca8bf3`, SHA256 `47002daa35ebfea5d57f8aa4cbd2473b689cec5d95e371d25d4aacc76cbd98a0`.
- Index 76: OAI.KaplanskyCounterexample.finitelyPresented_counterexample; run 41274755288, artifact 13071560435, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_074_076_077_COMPARATOR_RECEIPT_LEDGER.json` blob `3beac78230640ba762afb617cebe9e26da3440ad`, SHA256 `241c1f6ebe3f28aa8745a2650094e0550fd374adc90fb9e59454a04d361d373f`.
- Index 91: OAI.MatrixAllFields.MatrixMultiplication.AllFieldMain.omega_lt_source_constant; run 41329053496, artifact 13095070810, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_091_093_COMPARATOR_RECEIPT_LEDGER.json` blob `87fb635a6a2770f01ef7f23077929b4231285a76`, SHA256 `9823c622ea7fd66c1a7f2d76c7be05b9698ed5b1af42a2ab0ba7b74df5da9bed`.
- Index 92: OAI.MatrixMultiplication.complex_alpha_gt_93_div_200; run 41329255688, artifact 13093515393, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_091_093_COMPARATOR_RECEIPT_LEDGER.json` blob `87fb635a6a2770f01ef7f23077929b4231285a76`, SHA256 `9823c622ea7fd66c1a7f2d76c7be05b9698ed5b1af42a2ab0ba7b74df5da9bed`.
- Index 93: OAI.MatrixMultiplication.complex_omega_le_nine_quarters; run 41329450414, artifact 13093385611, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_091_093_COMPARATOR_RECEIPT_LEDGER.json` blob `87fb635a6a2770f01ef7f23077929b4231285a76`, SHA256 `9823c622ea7fd66c1a7f2d76c7be05b9698ed5b1af42a2ab0ba7b74df5da9bed`.
- Index 94: OAI.MatrixMultiplication.complex_rectangular_omega_lt_523_div_250; run 41338756191, artifact 13097266734, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_094_096_COMPARATOR_RECEIPT_LEDGER.json` blob `b38a803f5ea06d342898f51dbda34da227670b2c`, SHA256 `cecaeac82e06cfde262d76dd98346694553a3bf8d784e7db4d202b122c91ec08`.
- Index 100: OAI.OddKaplansky.main_theorem; run 41357783454, artifact 13103918296, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_100_COMPARATOR_RECEIPT_LEDGER.json` blob `be5d8417c33de39f0cf48375c31cd38d2c7145ee`, SHA256 `bfce3d700633892b2d77a8f9d7a97263bb9ac3de00ab6153002b0d71199451b9`.
- Index 102: OAI.OptimalMaxCut.main; run 41382993291, artifact 13114369810, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_102_103_COMPARATOR_RECEIPT_LEDGER.json` blob `64ecd27362e12b592b37f244fb25ddc740695641`, SHA256 `34767df816bb91d17c73de21cf900847576e311c63fb560af522f4f853fa6499`.
- Index 116: OAI.PowerSaving.convolution_main; run 41499056441, artifact 13168870590, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_116_124_COMPARATOR_RECEIPT_LEDGER.json` blob `735cebb16a92f8f50e979216bf5f8eff8590a9e6`, SHA256 `9bf13469911a41ced37f6f67d177e8ca636225cf3d599109e2c9c9bc64f5d4a5`.
- Index 117: OAI.PowerSaving.transform_main; run 41499295148, artifact 13167488861, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_116_124_COMPARATOR_RECEIPT_LEDGER.json` blob `735cebb16a92f8f50e979216bf5f8eff8590a9e6`, SHA256 `9bf13469911a41ced37f6f67d177e8ca636225cf3d599109e2c9c9bc64f5d4a5`.
- Index 132: OAI.QuinticLienard.main; run 41570867769, artifact 13201978215, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_129_136_COMPARATOR_RECEIPT_LEDGER.json` blob `016c5b92bafd245bfdf0fad636b254e4abcf293f`, SHA256 `85f92be98f7db0575670078d3d90f70ddd65f77bdc365a3c7d5305d7a977e3fe`.
- Index 184: OAI.UniqueGamesTheorem.theorem11; run 42095400841, artifact 13449081326, hardened exit 0, explicit accepted False; protected ledger `evidence/oai26/wp01/comparator-indexed-182-184-20261105.json` blob `b917eb2361d464e62c573d71b947dd5dc6fd3a56`, SHA256 `2831dbc014d589af6c194244810eda5d1ca70a4207c202a71426ec26ec00e37a`.
- Index 187: OAI.VertexCover.every_fixed_factor_below_two; run 42112035944, artifact 13455716967, hardened exit 0, explicit accepted False; protected ledger `evidence/oai26/wp01/comparator-indexed-185-187-20261105.json` blob `f54b1e72ef9a8baff549a641cc36739756c2f829`, SHA256 `50b7e38f41e95b3cd4192245e28b912279860f0f72a6fac1e9727ab653807aa4`.
- Index 191: OAI.WeakPinned.main; run 42260488283, artifact 13525556168, hardened exit 0, explicit accepted False; protected ledger `evidence/oai26/wp01/comparator-indexed-191-193-20261106.json` blob `e843d18c9774a8de3d3bc7de89512fbb70c9a4f5`, SHA256 `2d878b04be93e74811d3be53d4ccedf1061c697306941e2f3ff0708ca672747e`.
- Index 197: OAI.common_bases_fpras; run 42292093406, artifact 13540956634, hardened exit 0, explicit accepted True; protected ledger `evidence/oai26/wp01/comparator-indexed-197-198-20261106.json` blob `1d8aff2dda5d683ef5db07c6d0b29de8184763cb`, SHA256 `d6c3e1630c5fa0bd6d89e24c1eb5e3b45f53dc83104df4ad8dd384ebc0d71d83`.

## Exact source packet manifest

Reproduce by git show REV:PATH; verify git rev-parse REV:PATH and SHA256 of raw bytes. This manifest includes numbered scope, comparator challenge/config, actual declarations and examined model/TeX files. Import dependencies outside retained set not independently audited.

| Path | Git blob | SHA256 |
|---|---|---|
| `lean/ComparatorChallenges/CoarseAssembly.json` | `a1e80e4fa21d1c36f6bb416ac573121716807c29` | `50843cbcf09950a83822d1c008cad51a184886fa2a75b1d391b8719becfeb10d` |
| `lean/ComparatorChallenges/CoarseAssembly.lean` | `d62b6a1210309ad42b5cca23a8e27babaddf223e` | `3bb933e58228d945cece0455156965d9f4c7c7beac013c15706f758922c87cfe` |
| `lean/ComparatorChallenges/CommonBasesFPRAS.json` | `7505bbf7576e64badd350f647c4f526b1e405058` | `b4d68930a3d2d6b026c00c72104ffa7276b7691ab36569a1ee060a20f2ddd667` |
| `lean/ComparatorChallenges/CommonBasesFPRAS.lean` | `b03428bbdc26dbe79be12218920c3313a5df5695` | `f20d91f7fe7f1cccee71d1312754a258c0b4f69925be9485ba80957b76d09f95` |
| `lean/ComparatorChallenges/ContinuumCoulombHardness.json` | `8e14b260a545147e056f55ce399a8690f69075c2` | `4474513026235160eb611d1907fcec23a32938f7a6fc1d5ed18469cd6584384f` |
| `lean/ComparatorChallenges/ContinuumCoulombHardness.lean` | `1ac01a012aafbdf4a6e0128856d438bbd66f0f41` | `aef4f4ebda8fc13ab772618abcebd4e2c67d5f25af41ba87b804f80fb3a22666` |
| `lean/ComparatorChallenges/DirectedFeedback.json` | `025ba13479cd3a28faa0c76028399fdc28ce9705` | `243bd7b7a30350edb07bca38d28c6ebd5b439d8ae3519677b949f9bd8f306a38` |
| `lean/ComparatorChallenges/DirectedFeedback.lean` | `e06dfe4c76191215806a7e504f75089868898110` | `b39acb53f884f196d8faa3b68978808e0259ac390ae9849dcf031fdf9f09a375` |
| `lean/ComparatorChallenges/ExactFourier.json` | `eadf04c3e09caf9407a677899121c391909ea52a` | `5c80971062c12f3ec364ae482fbd1e0d954c81c36437f3faa0b2c56562d1892c` |
| `lean/ComparatorChallenges/ExactFourier.lean` | `35b81d31dcf1a9b30d0e1511092be5b26f7989d9` | `93b33a2b9f6543dd0b893c3a5a504df19a1a39476072c6d7ebe18133a820ef6d` |
| `lean/ComparatorChallenges/FiniteCongruenceGraph.json` | `d905b8d3b1408ddad902d49717f7b61f4043adb9` | `4527a9b96cf508c538af6e5c40654257f25bab583ac40fa5e88cb963ee56e66a` |
| `lean/ComparatorChallenges/FiniteCongruenceGraph.lean` | `99c6b56b02e6c1ee007a0b87352eddff08d5edd8` | `2ee495def2e1228bf13df520f6c66699ec22b2cd3bc1ae7383a30957aae9f967` |
| `lean/ComparatorChallenges/GroupRingDeterminant.json` | `ec8808475e4db1030986436736186289966ea077` | `18793264972faa50d5b4ea87daeda86a1b18259a9ca807460048d2f3390a31d2` |
| `lean/ComparatorChallenges/GroupRingDeterminant.lean` | `565a9603826ed4033e6aa35abd52a80b39bcc0f5` | `4100354a6076d4108fee4bb23e41fed8da04098510d5330e56f3508e446239ac` |
| `lean/ComparatorChallenges/HadamardCubeFiber.json` | `523adb1af0185b2c893afe948daa80eb1aedb349` | `bcb65530d2cee7c6377770c945ff888b1b3534a42195091a9abbb92976178698` |
| `lean/ComparatorChallenges/HadamardCubeFiber.lean` | `815e8a2d54b071bf057655eddf2301ac544d84c4` | `9f412781be8b38c88a6efb3a4528d4c990071a233cd931612d4710213d6366a1` |
| `lean/ComparatorChallenges/KaplanskyDirectFiniteness.json` | `62b606d4571e59d0a677987277a0152797ee5d5e` | `744022e6c6946f696745f8b781aa7adf5c1039f7bd617d100a17ead2ca719c34` |
| `lean/ComparatorChallenges/KaplanskyDirectFiniteness.lean` | `3c79842accde59474d4b5a873bf23ef70f89238d` | `f576c3207dcde3eeefd59aef6f2d5a8f28a1f6df4f35307399e38528dcb6c52a` |
| `lean/ComparatorChallenges/KaplanskyFinitelyPresented.json` | `24d978aa6f9357ca3be7f5e52091760c77e98e07` | `abb9081593480bf6cb2b2b4a76905ef0c14796470562285c36e9366fdf7a1c8c` |
| `lean/ComparatorChallenges/KaplanskyFinitelyPresented.lean` | `5eb5f9cacc7b82fa773f498285cd0c2b9806d972` | `1f7ec0c0ee0fed8abd5fabd58dfeb116f5afc0bc37d7041b2975412aca4f1638` |
| `lean/ComparatorChallenges/Kervaire.json` | `26c9bb1351e63e805cc7c67cbd71f451b530218e` | `2a6ecc10a5f668e73b13274c2e13f3e9e7595b3e915252250cc63014c17fab74` |
| `lean/ComparatorChallenges/Kervaire.lean` | `faf3e5c7338cd5d4d9ed496aa39d5699301f5704` | `c0ca6bc43b25344f7340899007c2fc0150d7d63cf6b91c49edf1f574d1c9431f` |
| `lean/ComparatorChallenges/MUBSix.json` | `e7ca6af996cfe93e34d55bba7a9c78e42bd01769` | `44b6a812682454988656f7c4cc85629d1cba5b3725f8cf3c03677c4f2535358f` |
| `lean/ComparatorChallenges/MUBSix.lean` | `c4175d7e59389fdc09abcff6935902c4df73122e` | `7a634ee492b54abe357901a69272c42aa8dfc85b7a3401eef723468bb0c6c355` |
| `lean/ComparatorChallenges/MatrixFields.json` | `ea0bc98d111a6298b8a786a17b024d9597eb1a2a` | `7982a57ecaab76e22ab14d62e1145f30e98672ae690101ff96f78bb2a311a72d` |
| `lean/ComparatorChallenges/MatrixFields.lean` | `e11c17d138ef17d88bda99570ca2cc2d5825d551` | `fe4f7ef409f69f7ef9542c6672e091c9cb6505e0d17c41cda01a2924c2729bc6` |
| `lean/ComparatorChallenges/MatrixMultiplication.json` | `05b80f27b970063376d5b76b83cdc9558f3aeef9` | `95a2e1557bef8931bdaa3da5c0ae969e5991f53199798b512d69e907f8a81288` |
| `lean/ComparatorChallenges/MatrixMultiplication.lean` | `877d7ee3901c51382cf5bcb059a50d8dbb3cde77` | `9a411f75929179604218e1cf84de34792e05acf40b15096ad4178ba21defa8eb` |
| `lean/ComparatorChallenges/MinUncut.json` | `212f6a5434499d004c7cf59c162cb7bdea2bfb25` | `25c4db50f05701c143ffe3584fbb5a47a5ec3d2eb8d3c4bee1c190f41c8f0226` |
| `lean/ComparatorChallenges/MinUncut.lean` | `f4631616d289df94cdec11e3f010fb5b8669623c` | `92934869d5f570e8593a88eb8b6cb7ff0bc53876d4cdeda9c1e293283b9d9784` |
| `lean/ComparatorChallenges/OddKaplansky.json` | `9b0b049b08448c310984913e8cf0af637f19f3d4` | `aec211304ad49f15d11ae58b8017e71a0990c5be785b33412d641a43f977df65` |
| `lean/ComparatorChallenges/OddKaplansky.lean` | `6599090468963d820e62f8313fb66233f6d55bfa` | `3bd3e91af01329f0681ba4842517d02771348d62907bb4d3861de3c419b799af` |
| `lean/ComparatorChallenges/OptimalMaxCut.json` | `f33d3ea92b14827b02eb4653bb74187eb108b8d0` | `4f644dcb199a2442b84d6bf808beecbceb2cf4162cc53eb136119314fbe1578f` |
| `lean/ComparatorChallenges/OptimalMaxCut.lean` | `0e200abdca45813740899ec408377a275e9141e5` | `a30ac1bd42af8f3602bbfb73c689c755fd2d8c74cae8fd58b63a8ed42c5e6b0d` |
| `lean/ComparatorChallenges/PeriodicGroup.json` | `1dcbfe6db0fdcb67a65181b5b0f143f3fc8174e6` | `2403d03f74333df5f7dbda45ffb8b25762b0567a5b3f603a12393467b7900413` |
| `lean/ComparatorChallenges/PeriodicGroup.lean` | `7656ab1dcbfc8aefbd95c1c68a2d9a97f8f58fd9` | `35b1da8dd0460e97619cdbca9f9fae19ecd0310664a58d248317542ea157ae2b` |
| `lean/ComparatorChallenges/PinnedDistances.json` | `d813c8063702368cb97058d3dd77055176a9a764` | `563f10bb8bc44e82342037189cbcd53eaa3bf420dd89c2e2b8f03e915fd52d83` |
| `lean/ComparatorChallenges/PinnedDistances.lean` | `b21ebbe370ea1424d956a10613471e9ff4c5a8fd` | `7af4512ae986b608a8d52712434df3e7bb1d4c2ed423624e5abffb8d5eb1da01` |
| `lean/ComparatorChallenges/PlanarAndersonSpectrum.json` | `76020286d5aad5bec182ab2195de815d398cda53` | `8a9842028104663fa83f3840d7acb8882bee5c1d520c84f8f0e867a514434aff` |
| `lean/ComparatorChallenges/PlanarAndersonSpectrum.lean` | `aac6e079c38b70768c57c325ea97467682e19697` | `476c0769acc7d2ba1dbb2ae1b451a4c03786cc79df4affaa9cdd03c5669ff2cf` |
| `lean/ComparatorChallenges/PlanarUnitDistances.json` | `6cf673e92784682bce651b4b8842e1cfe5d28d10` | `f5240b3b7c2cad9ce25ca972a7d0ffd0ffd9a319ed73b1c9c61c8e21fb38c8bc` |
| `lean/ComparatorChallenges/PlanarUnitDistances.lean` | `92866ae695092215b79a72c636d9687bfe958304` | `53f3c2bcac83ead098019853e329f352cdbeaddbfbae82853607ad5cff93bb10` |
| `lean/ComparatorChallenges/QuinticLienard.json` | `89f4500a1b15d5455e81e76f583faf1751db83b1` | `52e78108c45ce22cf96adafd9826f378ad61b6e222891b5dbade39ab1e805d95` |
| `lean/ComparatorChallenges/QuinticLienard.lean` | `aaa3712a73aa86b4c6a7a0e0a6007eb62feb135a` | `cb34f454db432f46902a17036812adde4c73fe276d6d7a8a8b21797ace40d000` |
| `lean/ComparatorChallenges/RamseyFive.json` | `7a2fb30b864b78af93d8e28cc8293cabe4d81a53` | `8c18bb1703ababc9ac0604fa3aa47871c2c55443ddde448c1a40742829275964` |
| `lean/ComparatorChallenges/RamseyFive.lean` | `783fa994079892d567045b968487655b9ca20dcc` | `9c1d7199f41464d13e0f86715733990dc44b5b3002064ee2794ac5751a043918` |
| `lean/ComparatorChallenges/SLELowerPositivity.json` | `1c583f388f765a4e8dce2c084ea0b06ec66f155a` | `1225c1b45522cd87c771099ba63d69deb79ef03d91d361c1dfc0878b2e64be3f` |
| `lean/ComparatorChallenges/SLELowerPositivity.lean` | `263176269e19986fc030c344da18d511b9a635b2` | `f550800b9a60db513d4c9a2a85f710d0036a6a9b8f717ee0e64c38edd35f606a` |
| `lean/ComparatorChallenges/SharpLogRamsey.json` | `edc379f2dc405744108216a889c034683e385e50` | `8c58145d157f934a59cea7cabfaad0ac2e60e93bdcbae608d66a7b279aac5f67` |
| `lean/ComparatorChallenges/SharpLogRamsey.lean` | `0e9f633cf8b6d93794e79d1fe1b05c9d2a9e1b1c` | `a47b22011f304a35ccc9dac49ff7342c7f1312caa1860b7ca759ab4aeb6dda47` |
| `lean/ComparatorChallenges/SharpThreshold.json` | `5ee7a3ad4c64a57b23e49e668015636f2250e7b5` | `4714789f5474a6e71c0f8732a1feae92fbb2b9c92128161ad4027bd6c3dc7682` |
| `lean/ComparatorChallenges/SharpThreshold.lean` | `ef4ccc6106955d4c332dc3d8e6893a1fbe3248d0` | `cba7d3b237607fab7d01f9ec4bdb9952eb25f6f9b0593d13feddea0025b862a4` |
| `lean/ComparatorChallenges/UniformFourier.json` | `1979fcdcaa71194fc71859229091d9fd96deee51` | `757bd302c164fa79741d846ac3c3c17de8bb12cf63ecfa9df64864745e0b4eb2` |
| `lean/ComparatorChallenges/UniformFourier.lean` | `5f9657e76f7cfdbba065921d95444ef0bc08ceba` | `4c571f275bd7506c3ccd1e6d78f2fca77e07112c969c1c62ad8359d61544ec74` |
| `lean/ComparatorChallenges/UniqueGamesTheorem.json` | `9eafa9cbbd76b1d3bbaa0ad85fe3a6af483cd78b` | `bff621deccd4007c2b213201d4d97938b095ed0411cfd5fed3f66a65d4358050` |
| `lean/ComparatorChallenges/UniqueGamesTheorem.lean` | `5e0e18daac92b039a30dc500decc576b91fddb91` | `c82b5f04d79075ffca1e8048243fc86f256668030173a497a177a981429533a0` |
| `lean/ComparatorChallenges/VertexCover.json` | `c53e8279ecb8e1952aa49294c5788d1b3be4f1bf` | `d8dc74e3b1871d939862817f39e6f9517c52d2f8b3321cb6e85a624e0c838b41` |
| `lean/ComparatorChallenges/VertexCover.lean` | `ffb0647a3284257c9db8b1872945c1ddc6d27c5e` | `18604792a302754d02561f6901f4cc3eaf22aecae127f24f539d22371a513e36` |
| `lean/OAI/Algebra/OddKaplansky/Main.lean` | `2c7a4d935a390a27d8ffc3062673cfa19344ce71` | `45a5a7acc43a95dc63f7edff9a8e38578c42f94b2d2950d36751630911d5b909` |
| `lean/OAI/Algebra/OddKaplansky/Parameters.lean` | `eab3ad75c261ca49767483bce2e99e4b3cb9edcf` | `dca8d5f1e10239299a5a662d472fdf5a009d628ac6edb78d6bae43703e26e694` |
| `lean/OAI/Algebra/Universal/Congruence.lean` | `ca97a3bf6ebc2028ef25f8b52b70d6895a00f4a7` | `30e9201344dcf4069ca9ace276c76dc3b1507d09f0f6bfbf5a7c5d693ac9716c` |
| `lean/OAI/Algebra/Universal/GraphCriterion.lean` | `05cf6ad1cfee35a14417a28941df4ca1598a8d16` | `bd80c2bea95ee1b4f7118fc8dc272aebac7b23038ba93cdafd386dc1b688fb50` |
| `lean/OAI/Analysis/GroupDeterminants/Main.lean` | `96862b7e30d07bd89b8ef95f2c8b571d1e1b38fc` | `512a780cfff315c90a4f85297569cd118c31a6054ffc4f61f090b944d85920c3` |
| `lean/OAI/Analysis/GroupDeterminants/Model.lean` | `3b5a8c00526ba2af2ee0940beeb04ed5656785b5` | `abc6f2acb3dc771674dfa72ca51ebde8e821228e2678cd46da5e17033af8a3d0` |
| `lean/OAI/Analysis/LienardCycles/Main.lean` | `f8db625152ccc3b35e4d723f2ee41caf3f5bc803` | `13baacc8e7d7def3b6104d31b329dc0f4da0cb0e6adc1f87e367e416d9ac00c5` |
| `lean/OAI/Analysis/LienardCycles/Model.lean` | `f14d759292211c2138b548652bfa4c1dcc46dd2f` | `7feed17423586223101ad947ab6aa135a8ec47170929c62df784943ae16035af` |
| `lean/OAI/Analysis/MutuallyUnbiased/Main.lean` | `ce99ba709ed15dc843452a3a3deddc9f1f9df3e9` | `13495f1c2248552ad2766a12b80e5593cf682dab271a24c7b9f7df7052f724d4` |
| `lean/OAI/Analysis/MutuallyUnbiased/Model.lean` | `c08c93b86a9be00f32a0f4074319f1426668b1fb` | `ce243d2537bca07981e1adc9ae8cde829600dc0a8278b4ec32c14f0e96945c24` |
| `lean/OAI/Combinatorics/MatroidCounting/CommonBases.lean` | `83e7e510797b85b7ef65b93d5983303245c3246b` | `0e5fa4d146154656ca6f89fad0d255159ca3e895b76b8bc3af731882e28725a9` |
| `lean/OAI/Combinatorics/RamseyFive/Main.lean` | `aa552a79bd96916e70578ef9975665b40045ad2b` | `3569ad050429bba24ae364d5f7b3cdd4e9877f2ac5efb83d825570524b8bc297` |
| `lean/OAI/Combinatorics/RamseyFive/Model.lean` | `83bc75778eea7d95a92fc538379b534659a4f1d7` | `22e2b2e7be9d8903c9485f31fc88c06a690e994c01864bd0545c0d737ceab612` |
| `lean/OAI/Combinatorics/SharpRamsey/Main.lean` | `7f055ba49c2d72958422e3ec7077904b4817168b` | `d90c4b537351b9f14b0558830097325c7cb1e85b0f488c1b7bbfc3188b597ef7` |
| `lean/OAI/Combinatorics/SharpRamsey/Model.lean` | `b5538508a1f1971b78b98dd62fff2644692317e0` | `96b1a9d94a8afe4ee2ef197869e3905be0e21a4f2b8af05f015653da8c20a3ed` |
| `lean/OAI/Combinatorics/SharpThreshold/Main.lean` | `521192a7b91503183b1ebb3973e5dd957553bdb6` | `c627097efdd985a02c2de412a175030d1b0b47efb6f3f48686650f34a76f923b` |
| `lean/OAI/Combinatorics/SharpThreshold/Model.lean` | `635b528dce20b4a43e6ed5c83644c90464717208` | `356b3bd7227c834e46f41357b749fc87918a142cb0dd7ec0041ec411075ef73d` |
| `lean/OAI/Computability/DirectedFeedback/Main.lean` | `f85f7db5da3c288a149fa1b82965fae34d16a4c0` | `e01424edbdcdb65a92fdda8c9f11326ff4a9b34f6d6d428496eda8c2ae63e267` |
| `lean/OAI/Computability/DirectedFeedback/Model.lean` | `860ba4c1df31b9a5503efeeef1a2eda582035561` | `c9e616df708a4807afe83d6e2758bb8c2d9e1359a39945dc04403c1d1821b5c2` |
| `lean/OAI/Computability/DirectedFeedback/RankGraph/SumBox.lean` | `302faaacd4b0a9d49c1103269ee0ee9aca28687a` | `914d27bdf48a8a202cdd7ed251dbcf14e384f0b11e9f2158c8fe404127681e64` |
| `lean/OAI/Computability/FourierCircuit/Core.lean` | `60a4af2dae8058e57961ec9b7978b8535e5b5c9b` | `45fd659a66b3bb93ea9e55ebf0c06fde26a3038e2c7fb369cbd8dada371603a6` |
| `lean/OAI/Computability/FourierCircuit/Main.lean` | `a054afb45c1792326ba43360828d94f7edc22d08` | `ff1fb1bc4b5ec26f1722d41d9603898b3361844af1cb4a78e0233a6bc6de582b` |
| `lean/OAI/Computability/FourierTransform/Goal.lean` | `888326d1feb3380476f893314324019a474a681e` | `879a7d19393b7f162e1711fba08e10626444b9e34b5183ead3b7832ba462c344` |
| `lean/OAI/Computability/FourierTransform/Main.lean` | `86ef40a7050feddb8de005b7a2f96fd9fcc2f24c` | `0b2b9f758ff41d4b13b6420451d04fbbd84826a8a2594eb8d5b2311a3861ef55` |
| `lean/OAI/Computability/MaxCut/Main.lean` | `ba1155880978dd1c4deb62c163d6086c36a233d9` | `2adfe150548ca1dbc957482565f3de763ac9b45b25638a836a5072d427214283` |
| `lean/OAI/Computability/MaxCut/Model.lean` | `95428c609b1978236ff45e4df5d20c8fbedc1904` | `0168934d5ab9b527d36c9ecae891559666525af388f8a084d919b9eedcc75f24` |
| `lean/OAI/Computability/MinUncut/Main.lean` | `93eb304eb102be38880f3e94e57dfbcbc5ad9feb` | `712f79edba040b55076cd2e69219629d8b2e237cd80afa6dcbaa77cd9621feb4` |
| `lean/OAI/Computability/MinUncut/Model.lean` | `408e6bb859e427b2cc7333047990e32a4910983d` | `aa8eb9072b720f10e839f2c1ffefaa6137e9d996c0c55de108e2d321a0a61e10` |
| `lean/OAI/Computability/MinUncut/PCP/Hastad.lean` | `aa6015090de76cd72383c3c001e5857653f1e230` | `a57ddf0d1e0d7c33c0332b4db311b32f417116241efb704136f0b40d7672e821` |
| `lean/OAI/Computability/UniqueGames/Main.lean` | `5f568e978156537b8ed92bcceb02943b2751a898` | `9e7e35725c628a249b873ba29d8c97e6f4f6344fa89d090f0048c083b027e909` |
| `lean/OAI/Computability/UniqueGames/Model.lean` | `748ef33de28fd4154206ab82f501e72cdb7b439b` | `7e320a904db5c51eadcf4959604758de2d6a7a37ca924e4897522b17d280f12d` |
| `lean/OAI/Computability/UniqueGames/Theorem.lean` | `5946d0262d07a5b1e55778ab984ecf9b6d5b8a4c` | `9d440290260c3fad2905780465be3a49f2cfa83445a28b1df8d33454ee4350ab` |
| `lean/OAI/Computability/VertexCover/Basic.lean` | `1879bb002f891c0b5acc4e3ca56766c087c281d0` | `410afe1fcaf42d4b92fc77a710f0d243e1c8877ea7e420ef1dee4606c2e043f7` |
| `lean/OAI/Computability/VertexCover/Main.lean` | `073e2397866c1b22b34df5ccd2db964c9173b295` | `76c21aead1b0ed5797e6e4a6d211b797070b3b2dd4e46666fe92bd4c96196e0c` |
| `lean/OAI/Geometry/PinnedDistances/Main.lean` | `c81398d15d7539560d4ef2fee00f61ec022cc46c` | `8c2795061a55fb0841f758a05f46832b5e943a038f57d423f8bd0840b99f3e6b` |
| `lean/OAI/Geometry/PinnedDistances/Model.lean` | `4ff245fa9d2626d1f320b070536e2f35259631d4` | `f85d0ffa803c0c96835a504b126a820e5522b03da1c4400dfa21d730f6c5a812` |
| `lean/OAI/Geometry/UnitDistances/Basic.lean` | `04e378c32199c5f16cfdc35831dc0da485ac638b` | `c43b8cb32d323948d6ba22b94fc0dced33a69994d2c706cc27a0cd7b251ba288` |
| `lean/OAI/Geometry/UnitDistances/Main.lean` | `dde343f21e69f76a29facf701845859529c4460d` | `eced7bf9ee2bdcb5a7ce512fb61b60337dda8d46ff9d5fad3f38734fad160897` |
| `lean/OAI/GroupTheory/Kervaire/Main.lean` | `4e49368257d060a0339236acb8e04a5d338c8a6f` | `458eafdcecf2ed10a80be80ce9c3d5d191fb853cee9a3542ea41fe7de47683bb` |
| `lean/OAI/GroupTheory/Kervaire/Model.lean` | `e6fc37e2423005a2b6c68bd3b3640a833803710e` | `4114ed078df3f218d7d76585f87c4bafa1089f0a87821ac3bcbfcb4869bf6d38` |
| `lean/OAI/GroupTheory/PeriodicGroups/Main.lean` | `5f68f2b436bca63ab79f215158ddcf0f21ab3253` | `c10549fce81b0c9b4c0da5f3980bb49796c0e4c9651a0cf87f9309d2013b7f90` |
| `lean/OAI/GroupTheory/PeriodicGroups/Steinberg/PresentationModel.lean` | `ee12d0e50bd0605f2e169e243adbe4cee24f0739` | `7da462efa749f2f3e2b7f8615ae7f143b0fceeef7a1bd9748ebebacf0ad0a9af` |
| `lean/OAI/LinearAlgebra/Hadamard/CubeFibers.lean` | `bca9eee495054610dd221ca08e874fd9d215a5a5` | `ba19bc66ae04490e7ab0fc8a94dab2aa27419ab8e7a645c2890ef5cb183a7158` |
| `lean/OAI/LinearAlgebra/Hadamard/Main.lean` | `b500e234334003ebdd4e2eaee29dfe8120e6f18e` | `e12766697f77067f7f923650162d19a0c38d58e021c11190042210c26bc80be2` |
| `lean/OAI/LinearAlgebra/MatrixFields/Conclusions/AllFieldsBound.lean` | `16e2687447f1512b599c65e24f07b608b19d9155` | `a500381b4027670a79654ccd982212c5948462b1ca9af6cf3e464cb08a2215eb` |
| `lean/OAI/LinearAlgebra/MatrixFields/Main.lean` | `0b11e1d4cfb14928a79252bec978287718ebb470` | `470a03d05a0ce7b45c5e4d3fe4c3aefc59fe75138a8bfc2f421f9d8534069726` |
| `lean/OAI/LinearAlgebra/MatrixMultiplication/AuxiliarySeparation/Arithmetic/Exponent.lean` | `9bf25d253ffbfd8e99f5c4ca6ed4d6f35e049ead` | `0fd1fa39a42feb50fcd90807e8e04fa789331a7b6e534e2e744b50dfd2c0d42a` |
| `lean/OAI/LinearAlgebra/MatrixMultiplication/ComplexArithmetic/Complexity.lean` | `37c2e0a2c9d693bc8c2e65770db871b352b66a54` | `bf2b0cdc78e07740d56aa5d76b9c14b445db7ba8375a0fc521462242791d768f` |
| `lean/OAI/LinearAlgebra/MatrixMultiplication/Main.lean` | `7608542c58cf1d6e2955038e8b35f0a5fb127d0a` | `9c2108c42436ad48ee6e348b4a18d9465a2caadd08dc6b8bb0915ef483eff816` |
| `lean/OAI/LinearAlgebra/MatrixMultiplication/Model.lean` | `6391818d80e13292e0c1819594a4c57cc4fcc582` | `eafe9983c1968b1b5ffa56d0ebc4a8ce123d8c82323e01ae05d1fd0281fe16f5` |
| `lean/OAI/MathematicalPhysics/ContinuumCoulomb/Nuclei/NuclearPromise.lean` | `74e7bc42321e92f250282376e0db41a399d4ccde` | `6ebc253422b5f201df24ec3686b01effcf6cda26b784889f1e924f639b0b1aef` |
| `lean/OAI/MathematicalPhysics/ContinuumCoulomb/Quantum/QuantumVerifier.lean` | `5807dc33dcb000b1eb90183e4abcaaa0a91b339f` | `ba0f63752a90ee4a4fdfb56fbde6ab12607698a369cee5dad5cfa09c3477a35a` |
| `lean/OAI/MathematicalPhysics/ContinuumCoulomb/Reduction/Hardness.lean` | `89e66252aab11bea3b02553d397098d7212bd235` | `95c2cae11660209928a065adc2d3f301a1791e3e13864057fdaa8c184accf595` |
| `lean/OAI/MathematicalPhysics/PlanarAnderson/Spectrum.lean` | `7014cba07672bbf74e60a603123bb13a6a1d2336` | `dcbc0fed2d27a452c4fa748924491a3c593a158e64dde6868767baee6f330e7b` |
| `lean/OAI/Probability/SLE/HausdorffLimits.lean` | `671663624376f8f1f1bd7047441dc3a980f48dba` | `c92d271e412f5ee2e6dedc7a1f3aa478341e4bc3a83455da442a5c2387b6ab68` |
| `lean/OAI/Probability/SLE/LowerPositivity.lean` | `7dbd420f4539ff70d5bb14ea1eb71ec607b07e23` | `ad50abf616041c9200ff2c0f194fa59383d4639cfcb36d95cd281a53540e906f` |
| `lean/OAI/RingTheory/DirectFiniteness/FinitelyPresented.lean` | `bbae66f5e9e8df3319e38d0935a5077dd46bef1e` | `b7a90d24bd01b71d1a31a4a07c32b722bca3788b981f1f9e58e67ecf602686b2` |
| `lean/OAI/RingTheory/DirectFiniteness/Main.lean` | `7a3f278c34d2aab0be5eae84210c79706c1b92c7` | `2520ae0523d460d73ef250faccf7073794da1b533027ef44c094d1cff95e10da` |
| `lean/OAI/RingTheory/DirectFiniteness/Model.lean` | `e3aa6241725d033c448647d0a62e5eff036808ac` | `a5f3f5c135ffa3bfc3743e0f66f24c66f028d70759cb29d3eaeb3722f90aedec` |
| `lean/OAI/Topology/CoarseAssembly.lean` | `243560dd4aeb27c7dac15a401aad3d9545a24e25` | `7aa4407acba8f7eee36a0e79f0851cf500bab71553b9fb7a255e943fb0291c0b` |
| `lean/OAI/Topology/CoarseAssembly/UnconditionalConclusion.lean` | `a4ff18ccc4a11dc7dbf6ce764752c6288b6eade0` | `b3a3104914109f9b55742703ed33edd634f171c7ec972e46bba8068dac2fde27` |
| `lean/docs/102.md` | `6d70843b135770e41906c99f37f2fe3859067089` | `c3e96a746042bf5aeb2f0ef8cdc8e27360785a7da8ac37ed69d6fd8c132f572f` |
| `lean/docs/107.md` | `b80de2d2cbef9b933a637978c6ea79a394a89b72` | `7c7263cfecc5a16d20165952ac3010598c3770b441d7d8fe2c5ceb8eda1c3347` |
| `lean/docs/114.md` | `b8e106e9c6c21ef6709291eb1a7af477f505b73a` | `cd25483c953693a061aeb0da2ea51c152a749c9026cf48df17755f8d45884190` |
| `lean/docs/130.md` | `c4419a9add293ab5f0fd51c72a193238875affb3` | `233cdd3c7fb22ee4cb8ba8d170a79dd3e3d4e30f513c940db55ec244a291c209` |
| `lean/docs/143.md` | `c5bd183a050b32edf8c9c59f585de18e73a352bd` | `eba1a207ef82be58eaf4ad9f6f1bfa1f49fda20099a2145f43144188c8344161` |
| `lean/docs/167.md` | `80d4f1e938e4e1f6dd01ca0a4aaa5c52548967f1` | `271b91f6541dbb56317d94bb6aa7bfcf64ee5c026ef1113fc6b8e762c790b80d` |
| `lean/docs/170.md` | `70efd2165a2a8641719db2d532ec88a72e5eb56e` | `ff3d74c0d4a490d2892bcf42530e7c0929b2c0f439b50d71bf6296f3505162c9` |
| `lean/docs/186.md` | `d3a23b263256b152d43fe6db36b04a2b390b323b` | `51f459fd17a7497d3285c2762835d2b8d7927e023b656b15b491ff4220c454cd` |
| `lean/docs/197.md` | `4fea1727a756f9d11ae5470f840000ce1bf70cf2` | `c9bd633a2d69dc39581a08db24f2a5ceac6d6395c47c938fc9f0f59b60fdca46` |
| `lean/docs/206.md` | `92f5bd40d2852719dea28d044acd61ee21db4c03` | `7ec6b952d44f014dc470bfd16f594ac3ef9d07ecc3a396b5e0684194f3a577c1` |
| `lean/docs/230.md` | `4a365b3f912f57f59ddbd8ddb8de07cd904b9768` | `49930254a299e52e97bd89d72c7b7fa4b4b498ebc2bac782d48b93b40ca773e4` |
| `lean/docs/247.md` | `48b7524fc27a628da6dcad6b41798ce7eaafd3b2` | `11c93070f0c0e176f76029d4528506aa60ec7d4dc5de4804d1b484100f7f8b83` |
| `lean/docs/256.md` | `d84092b79c3b5384daf059e00f0d18fb25453dcf` | `cfdd3d6f0f0b54ca063598a73c8498b61485361292333d49ebd0974aba4e76b9` |
| `lean/docs/261.md` | `cd3caead32a1843ae8254752c3619a4944363a2f` | `05afb984b4c333c19850e62fbd2a7a119784802e9ff506809ec30e4cd42a4126` |
| `lean/docs/266.md` | `7c20d45303024a7e0ac7db1e65e95b24eec0f81d` | `3141714e25026b26a4028e27ee001e70295310bad4290b5a8f7c9fd546e8a174` |
| `lean/docs/275.md` | `85c1f1f8df0a30bb4a69c87d689eefe0e5e6c3e4` | `db247624d3208ad9de7f1b3e56111a09d4d73d2f7b5ebf7fa48be1dcc92bd5d6` |
| `lean/docs/307.md` | `c8e04530f3808bd9a4073e9731db397e4b5e396a` | `849a787ee8675660b6c4f3e0a14a44b1207a9a2a495e656bf08d4b95aa287389` |
| `preprints/A-Counterexample-to-Kaplanskys-Direct-Finiteness-Conjecture-in-Characteristic-Two-September-23-2026/build/sections/01-introduction.tex` | `f041ab793caffa97721683f2da19b629c8ec8f90` | `4abc0e82c2118a7d066af596d7f6eede2563e41789eadf42f09bbc8fc01f5de6` |
| `preprints/A-Counterexample-to-Kaplanskys-Direct-Finiteness-Conjecture-in-Characteristic-Two-September-23-2026/build/sections/02-criterion.tex` | `69f49023ce062692a06675d7d4abc29a458e6eac` | `6bdbad302b4fb8daae849fbe2395ea281996423d2d4989d017e8163b40276116` |
| `preprints/A-Counterexample-to-Kaplanskys-Direct-Finiteness-Conjecture-in-Characteristic-Two-September-23-2026/build/sections/04-hypergraph.tex` | `28f0cf0f46f14204de8e74454b5e3922aed47887` | `a838ae959b81069633be48f688486cdec573cf90b8cb54029a6b71bf383287a5` |
| `preprints/A-Counterexample-to-Kaplanskys-Direct-Finiteness-Conjecture-in-Odd-Characteristic-September-26-2026/build/sections/01-introduction.tex` | `b9f59e8f5c0676ed8e2632b757ebc351e8e76e78` | `726e3c3b8df888f750c44121c3cac7b8d59640a0c8d29192f21503710b2f0bb7` |
| `preprints/A-Counterexample-to-Kaplanskys-Direct-Finiteness-Conjecture-in-Odd-Characteristic-September-26-2026/build/sections/03-modular.tex` | `438357a9bbad67e892ee77f554a66cf5e1c742e5` | `bfd579565afb3fb60aa6c4d4139b123f22d752b7408828a27ab9fad71b446b83` |
| `preprints/A-Counterexample-to-Kaplanskys-Direct-Finiteness-Conjecture-in-Odd-Characteristic-September-26-2026/build/sections/06-scalar-cellular.tex` | `5354c938e9be87e38693f26715f887d9650439b9` | `8a135d0c980f41ab44d7a74980e8730b50d661411a149e1262153067d89a7143` |
| `preprints/A-Counterexample-to-the-Group-Ring-Determinant-Conjecture-September-23-2026/build/main.tex` | `6e83920d90c433084d39127fd6696e1d6b8c812a` | `a6fac81486c2fdb52c8d3f6ddf48f6e72ea148d4a71163d12a93a0b934e442c5` |
| `preprints/A-Direct-Proof-of-Optimal-Max-Cut-Hardness-September-23-2026/build/sections/introduction.tex` | `912186f714f2465079c48e9d1555bd904afa97d2` | `10149bce0692ec9b7c4fd1d32698bb4bd2c614f6116f4960768d494e7bb5e14f` |
| `preprints/A-Negative-Solution-to-the-Finite-Lattice-Representation-Problem-September-24-2026/build/sections/classification.tex` | `6044865a15f75edcfb9c2c2ce488912f36358569` | `82b8460efb8a9ef1c9c5bcf85f429ec25cc7c47cacc569db4b46326bc35a8289` |
| `preprints/A-Negative-Solution-to-the-Finite-Lattice-Representation-Problem-September-24-2026/build/sections/introduction.tex` | `2847174936d9c83bed4f88f73d732fb67a3952fe` | `37a159ba2ff84f9839fb59ad9773f6b6ae4d63114f7476b594c4caf9e7af4a06` |
| `preprints/A-Sharp-Threshold-Bound-for-Monotone-Graph-Properties-September-25-2026/build/sections/introduction.tex` | `62f8fb9cfdc4e34cc244ca9eac7ca294e52a74f7` | `cd3abc513a53ac5a59ec073bd18862f4acdfba8cfbc5a88fac48e95b94075316` |
| `preprints/A-Torsion-Free-Group-Algebra-That-Is-Not-Directly-Finite-October-4-2026/build/sections/introduction.tex` | `107081be5082fc34cb579c0419f2a5f597661ef2` | `36fe03e677170d688e3688750456a79cf19b41685dd9c9f46b3f81d2997ede2f` |
| `preprints/A-Torsion-Free-Group-Algebra-That-Is-Not-Directly-Finite-October-4-2026/build/sections/patterns.tex` | `aa487dedb44f64112ae61d7afa412efac7e97f5d` | `20c6cc1f3fb035150831e5091c98313f04e7a9d8aaa347507020b176394ed4ea` |
| `preprints/A-Torsion-Free-Group-Algebra-That-Is-Not-Directly-Finite-October-4-2026/build/sections/planar.tex` | `8a40e298e0299108e2f382ef16c4c7626d659f4b` | `e3a1a4e23dd6871a9746ffde05d32297e695f3167b8efa0f0a4cad5da8c9ae6b` |
| `preprints/A-counterexample-to-the-coarse-Novikov-conjecture-September-23-2026/build/sections/01-introduction.tex` | `39faa6d20b81e95f8f0cb66f7739226dd3e9b7c8` | `28019783ee08a5f84233532401f9eea0735ca48d754a82e0c3449eca1c8d7b3f` |
| `preprints/A-power-saving-for-planar-unit-distances-September-23-2026/build/sections/00-introduction.tex` | `9aa7ef1e02d2c940061b5a7ad84d3f385ae6d0d9` | `25a795fb4910068bd35b81b5d656033ac396d752a5702a6408c49d77179066fb` |
| `preprints/A-power-saving-for-planar-unit-distances-September-23-2026/build/sections/02-prediction.tex` | `ffb998bab6ff778f40fc276c94f81f68b3ac53e8` | `e8317ebc5d3341b03a076185528fcc967569a5f95b566cf1d560616e0dad17ce` |
| `preprints/A-uniform-influence-bound-for-hypergraph-properties-October-5-2026/build/completion.tex` | `12326ab64ab5db954d8ee03c0261f617c42297f2` | `19efb6edec1b0c26571ad9abd96bdb654136b138cebbba65eba74e01ff53648a` |
| `preprints/A-uniform-influence-bound-for-hypergraph-properties-October-5-2026/build/introduction.tex` | `2aa63019182243bfcf968ab12862ae850b43ad90` | `733be790675a8561b31a665b04bc0482a0462b6f06a74f268556fe5007b9e4cc` |
| `preprints/Absolutely-Continuous-Spectrum-for-Weak-Disorder-Anderson-Models-in-Dimensions-at-Least-Three-September-23-2026/build/01-introduction.tex` | `c9097dc71f5439b5e7beb207ac76f64d9f335757` | `119e8703471d57d2ecdf8fcc699016efaa6d9ebca8185afad8c8fef00cc29192` |
| `preprints/Absolutely-Continuous-Spectrum-for-Weak-Disorder-Anderson-Models-in-Dimensions-at-Least-Three-September-23-2026/build/06-clearing.tex` | `b77123ac72792f7a0946ec2027de6d07893ad989` | `7de3eab95b0036ef102141dd4ab9a1c16c3fcad3c8fa09450c6c655a84c5a2f0` |
| `preprints/An-FPRAS-for-Common-Integer-Polymatroid-Bases-with-Binary-Capacities-October-5-2026/build/sections/introduction.tex` | `c74bce3869be3469749091b6f3ab60dbf61a81fa` | `a01b3b784016e2f32ccdc67068ad3ea52d8707de98518d185a80237b108f110a` |
| `preprints/An-exact-Hausdorff-gauge-for-SLE-September-25-2026/build/sections/introduction.tex` | `696998a572ce876db440f874fd3861de648365cf` | `2b3f3b6ac47b68ed59cfae595f5f48cfe9f8519ed71791f9dbad429d1a9dcf8a` |
| `preprints/An-exact-Hausdorff-gauge-for-SLE-September-25-2026/build/sections/mass.tex` | `06e4dc4aad2975410830460444d8a2fea9b04293` | `ab227dca4bd8b036d8944c3979588d9ba55c29c0b23a0a725456aa03cdead926` |
| `preprints/An-exact-Hausdorff-gauge-for-SLE-September-25-2026/build/sections/multipoint.tex` | `632ea694c92db7115db1bb81116f5e875284efdf` | `fe6bcfbaf38e29f78bdfd730398edb7c0bede38e02b1375ec4b9930951ad366a` |
| `preprints/An-explicit-exact-Hausdorff-gauge-for-SLE-September-26-2026/build/sections/geometry.tex` | `a11294d247d476e46d86a85b428267cfa82d7b20` | `5b38121098b435a2081ebc49ad50774e619905c60f926c642c8c60a6817b1018` |
| `preprints/An-explicit-exact-Hausdorff-gauge-for-SLE-September-26-2026/build/sections/introduction.tex` | `9047af46e134e13923940807a2b978fe631afae7` | `487db27220bf9c27f18f41a8e7f0c67a6d206a85b9d54514e511b8d1a7a9e11c` |
| `preprints/An-explicit-power-saving-for-the-exact-discrete-Fourier-transform-September-25-2026/build/sections/introduction.tex` | `22171e11e7c43a367b823725514c7f424527217d` | `341e2b3f2fad1db94305d7b5efc4eb29cc7bd3c6ec69ea68cf9775840ebc3523` |
| `preprints/An-infinite-finitely-presented-periodic-group-September-23-2026/build/paper.tex` | `3df3cc9d09211c25a626d33ea2041c22d0173f5d` | `2230759301f5c148d2ca3576fedb48f3f2d2537c6e5a27b45348e68676eeaa58` |
| `preprints/An-infinite-finitely-presented-periodic-group-September-23-2026/build/sections/cancellation.tex` | `b52ff630b3a50878ee59f3d7a0e3cf70d0d38bdb` | `105759c220c6c048c888273302ffab5811a409b7d90a09bbfc8211c67638ef1c` |
| `preprints/An-infinite-finitely-presented-residually-finite-2-group-October-5-2026/build/sections/detection.tex` | `d7a827ba29221576b3bb1776b70925699afe383b` | `b726e7c9c51c0a939da406326ed340402711f2960f2dfc8874521f8af4f3e00f` |
| `preprints/An-infinite-finitely-presented-residually-finite-2-group-October-5-2026/build/sections/introduction.tex` | `7eafd5fbf392093f5eaf7873ad890311250dc176` | `8965f145aec104bc0def72c00ba126ace945860c67e2bab24be733184d30b30c` |
| `preprints/An-infinite-finitely-presented-residually-finite-2-group-October-5-2026/build/sections/ring-phases.tex` | `3efd117f158209e3365fc4d953b6bb64aa53d9d7` | `ce216bb7044c72e8efb6c336d180ea2ef4fb3aeb0275d2d0b7c8968090b272a3` |
| `preprints/Approximate-counting-of-common-bases-of-two-matroids-September-23-2026/build/main.tex` | `dcfd7658e2aa165774ea1f41430e8f1d5574d128` | `dbe14950d1ad4a065878f1bdb1e9c346d3fd7f6f564024580a8dfdc287b7fab9` |
| `preprints/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026/build/introduction.tex` | `6b5dd1a6ac7f36b8dc046833960735094ca4e73f` | `d8cdaf01471b51ac7b88fe576916180bd751fb8438717e155bab00d9b1b9f011` |
| `preprints/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026/build/rectangular/04-label-trees.tex` | `d5d8e4102af49d025017dc155394a6fa85b88e33` | `ed721a7a5a31633b1b141e6a986f5f7ebdc794b96fc30254ee610de214c66d45` |
| `preprints/Constant-factor-hardness-of-Min-UnCut-September-23-2026/build/sections/inner-smoothing.tex` | `f24be08c8d0d91d281e914eb35eee2795466e7d1` | `7b3224b0e256859fb655d660fa1d9e67621a6f9325d48bf982fecb7a7ede1889` |
| `preprints/Constant-factor-hardness-of-Min-UnCut-September-23-2026/build/sections/introduction.tex` | `5c6cbd2c0db17ac21ae231e3868e9f2632c0539e` | `1edc7ba448093bd7889c5a2ba611869efcd3c2a371982d7e7438339caa85e8ff` |
| `preprints/Constant-factor-hardness-of-directed-feedback-vertex-set-September-23-2026/build/sections/introduction.tex` | `a65d64342c0ebfbbffa14a145cd4266d228e9752` | `199166b37f9bcaed2684051d0be1e35700ff4f1636133a53b1776d86a500b4f4` |
| `preprints/Constant-factor-hardness-of-directed-feedback-vertex-set-September-23-2026/build/sections/preliminaries.tex` | `07aff48db2b4452b0b4ba7d34306210e4aa86b24` | `3b01bf649333aabc3a7d328c8649007a4d55894c5208a3aed3ca153b53290ca8` |
| `preprints/Continuum-Coulomb-hardness-with-binary-nuclear-charges-September-24-2026/build/sections/00-introduction.tex` | `d7e26e2ab009efd167ae1a9b65a8f4e040cf78d3` | `3abf4bcde0470906d5fd5f31650a338dfc9f40dfdc490831ddcb3252a1166b44` |
| `preprints/Continuum-Coulomb-hardness-with-binary-nuclear-charges-September-24-2026/build/sections/01-finite-models.tex` | `609eb0752e3db56cb7fab8033c2e622ce86c922b` | `0ec9f1b71d63ec0f5f3388e6bc960739e9ba971eae96b5abcac9eea9c6d449ad` |
| `preprints/Every-complex-K3-surface-is-Oka-September-23-2026/build/sections/dense.tex` | `14caa9d71050ba5de9bcf422430b4fd0e4f3db60` | `f290e3f3d17ffc24d3e2802c19dbd80070d2a8ae220e1f95c01f3f387e25ca64` |
| `preprints/Every-complex-K3-surface-is-Oka-September-23-2026/build/sections/introduction.tex` | `7cd8812db52c5b2d8388ca9b7c4106215fda9247` | `c183326587a0a2f6e4559f1f9b362bebb27fd5ccdf4547f20349b8d4796c9205` |
| `preprints/Exact-Fourier-certificates-for-complex-Hadamard-matrices-of-order-six-September-24-2026/build/paper.tex` | `19a2e5df32c2df1a24e73be45a6b86216100c872` | `ee580236688b01d573c6da67babcc1e96cbe86fcaa17fcce2d631dc232afdc3c` |
| `preprints/Exact-Fourier-certificates-for-complex-Hadamard-matrices-of-order-six-September-24-2026/build/sections/02-pair-moments.tex` | `bb7e7f1de3ed9608b655865ff6e7f11734198665` | `74120b901392dd2d31d72df024d7e384a6ac5b7e885fb88251a694d1fc76dfd2` |
| `preprints/Failure-of-rational-injectivity-for-maximal-coarse-assembly-October-5-2026/build/sections/01-introduction.tex` | `cb6597b0c9e6f38773a61192ab61c352cf08e71c` | `e1ec34e68029c5a5cb96385835c29164bb3fc48cfb7d8b56e624cfeac04bc795` |
| `preprints/Finite-Congruence-Lattices-Characterization-and-Undecidability-September-24-2026/build/sections/affine.tex` | `741c68830980fe81c6895dbf38badc7c3ccd11c7` | `3bf7bd607edb9c6859ac3499e38498a27f39e95e8bdf152a74f38ca775144ccc` |
| `preprints/Finite-Congruence-Lattices-Characterization-and-Undecidability-September-24-2026/build/sections/introduction.tex` | `84a808225a36543c040a3fcb9799c6a81f2f04ce` | `a9072071c213b93f51893501ae4d7ba8c9741f60687a02ab6e65542983d9109b` |
| `preprints/Finite-tensor-savings-and-exact-Fourier-circuits-September-25-2026/build/sections/01-introduction.tex` | `2f95210b98f4157658aaa494a218cbddccb35b94` | `7d7df83a197091ab04737eca2ddbe5f97e99d02b7a133f2710ee69c00bd3cad7` |
| `preprints/Finite-tensor-savings-and-exact-Fourier-circuits-September-25-2026/build/sections/04-packing-prices.tex` | `f03044fea29598170e9276a05f59c843807b0b7a` | `b9dbde917c789fdd0f323ce5fbdbc5167c8d717a9ff584ed98356ab5ecdf9d0a` |
| `preprints/Fujitas-freeness-conjecture-September-23-2026/build/main.tex` | `95f2100f9733f99988457dcd95624a9c8451dd91` | `afaa6fd4138d6e7f987b2167f7f8cdbea85fb8e865c0d9d0f45ab458fbc7f5f2` |
| `preprints/Fujitas-freeness-conjecture-September-23-2026/build/sections/preliminaries.tex` | `394f99a34deac379689064e59551e1c203973ffd` | `56be73f9b84eb1e75ff7baa7a9a0d0b070179d4c572ed274b234279210722285` |
| `preprints/Infinitely-many-closed-geodesic-images-on-every-Riemannian-sphere-September-24-2026/build/sections/introduction.tex` | `21397caf12e39706280d3b1f45f76e8c90bfb604` | `aabf93f9606b358ef9f9ca1370ff058c119e8551d288c1062bda761926ef90d9` |
| `preprints/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026/build/sections/completion.tex` | `f198bad762754e73844d69e3a875a0cee54856a0` | `c1c048e254cf9cfe72deb7584b2ba4c78ef208c766f23cb5fda792c54c8d155f` |
| `preprints/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026/build/sections/introduction.tex` | `08411dfa90594fe0d046287f2a94f2c088440ab7` | `0308a981225f7e724597279b1799df232e1d6e96491a1ea0053509120b98c728` |
| `preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/build/paper.tex` | `4492e66c707b9329f763c46e7cc113ff21d2edc0` | `c396f2580a711b8b9e51ecf1265cb0e691acd745943f81bfc14ec0df209e1028` |
| `preprints/Nonsingular-systems-of-equations-over-arbitrary-groups-October-5-2026/build/sections/fixed-space.tex` | `239951edce5480f672b4a3a85a5be4f9062324ac` | `5951248853437b62d60eada07d029a5f91ab8ab01038a2e9df6d8b28a7566233` |
| `preprints/Nonsingular-systems-of-equations-over-arbitrary-groups-October-5-2026/build/sections/introduction.tex` | `5b5ab071d895dc38c2675fe41bf6c4add37d911a` | `a90eec91a71d4e2223efc65169fc45a639a918632c7f9272b5108c3e782dade4` |
| `preprints/Positive-eigenvalues-of-the-relative-SU-2-BFSS-Hamiltonian-October-5-2026/build/positive-eigenvalues-relative-su2-bfss.tex` | `12c5fffb5f90b48856f60fb0e93c18e2490c5f1b` | `c6d02247561556ab27c8015579045a8a71f20214261a14c810175979970621ce` |
| `preprints/Pure-Point-Spectrum-for-the-Two-Dimensional-Anderson-Model-at-Every-Positive-Disorder-September-23-2026/build/sections/bootstrap.tex` | `8a95ff038526a7ca8f585a121091b7f39e8756dc` | `c43da70c4b9bd317ea72b19592e927a7a7051ec0eb9d6abff12a51c0278cbfea` |
| `preprints/Pure-Point-Spectrum-for-the-Two-Dimensional-Anderson-Model-at-Every-Positive-Disorder-September-23-2026/build/sections/hierarchy.tex` | `b918e6049d7ddc94317f8875a0b4dde863ad6b6b` | `20c422dd92f2ecdeeaa936127c110b9ea5b365bbfe673b08e96fdd69723777b4` |
| `preprints/Pure-Point-Spectrum-for-the-Two-Dimensional-Anderson-Model-at-Every-Positive-Disorder-September-23-2026/build/sections/introduction.tex` | `8390141d73f582f92a16935c03242512e664181c` | `8556210d7d0d039d4bc4083e4850d1b5ee2471150585e392b0e51163a7fa47b2` |
| `preprints/QMA-hardness-of-continuum-Coulomb-energy-with-unit-nuclear-charges-September-24-2026/build/introduction.tex` | `582ad0d9d0c300496702155bec662036ccabf9bd` | `261ece870550daef7098ce2e480ec4e034c943ef2415f6969ab93ed081bb92bc` |
| `preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/build/sections/01-introduction.tex` | `67c260abc546d7a74a1917c755653b27d094e2a2` | `bfaabcd6a636f5addede75414bd8077985162584be8bb1cf5f0485305f70991f` |
| `preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/build/sections/03-null-current.tex` | `4eacb1f5ef0beb8ffd97e41f5d17e539003fcf1f` | `be405225d946dc3d7f9789118123e311840661a381d3163703f16351be3822d6` |
| `preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/build/sections/05-charges-cones.tex` | `57ffc86bea2cc0a970b7e93838e2def072fe4141` | `4d272a330b2bcc4af2c25035cac512ea6e45b9ee943c23f7ee83c40e09dbf041` |
| `preprints/Sharp-Logarithmic-Exponents-for-Fixed-Off-Diagonal-Ramsey-Numbers-September-24-2026/build/sections/00-introduction.tex` | `098eb1c1e1a155c7d5b4dc608527758523a5942a` | `5f1b890804a43990fa99c19782f0e1d983c56167dadc2cf67e155946b30cc7a1` |
| `preprints/Staggered-extraction-for-exact-matrix-multiplication-over-every-field-September-24-2026/build/sections/introduction.tex` | `c0d0654947cc5e4eafb50d8c59246f8768b7093d` | `e3127684f7901c346b02ebd596bc94adafc5fc3d2472ff2c86e8188435fcfb99` |
| `preprints/Staggered-extraction-for-exact-matrix-multiplication-over-every-field-September-24-2026/build/sections/joint-extraction.tex` | `c884b8693be1793b8930c9710ae6e25c7f3c06e5` | `c9db330d781ad3c1b10c160edd0d3128370335d1e8cd76237ed5e9f81382e326` |
| `preprints/The-Factor-Two-Hardness-Threshold-for-Vertex-Cover-September-23-2026/build/sections/decoding.tex` | `2410384b306c989fbfb1ac81e4743a2d40262bf1` | `30f05b338f38599670dc028188117a49c452e71593cd6b557b27dd2673c1b1e1` |
| `preprints/The-Factor-Two-Hardness-Threshold-for-Vertex-Cover-September-23-2026/build/sections/introduction.tex` | `8bbe13595c5ce217086b897cbee3d17254f23faa` | `bedaabac1360f2abe811a89e91bdae1ede102f0cbe2f4c7b89b48b30076326d1` |
| `preprints/The-Kervaire-Theorem-for-Groups-September-24-2026/build/sections/diagram.tex` | `85e6b34341d7d6559b9c374c66e58e3eb967fa49` | `46a2c69d6709b7e556060f9901381037d4d04e880ff801e99646840a65fc3b28` |
| `preprints/The-Kervaire-Theorem-for-Groups-September-24-2026/build/sections/introduction.tex` | `ba812a50604fc94127cf966f4290900b11a5e995` | `f9222724c85672dc18661e35d0db12e019ed505707ccdd78332d25eae5987b08` |
| `preprints/The-Sharp-Logarithmic-Exponent-of-r-5-t-September-24-2026/build/compression-tree.tex` | `29cf87f9639e2e2564952adb0f440d0f9926cc00` | `ddcec75429a48960ae4bb073e37a59e95d703947d10a9a1945ed680d6012662f` |
| `preprints/The-Sharp-Logarithmic-Exponent-of-r-5-t-September-24-2026/build/introduction.tex` | `29d956efe69009b577043a62193aeaf65d0928ab` | `d7ffbe8e1545c4a6d4d2ce8913d37577eeef5e27ceb1d5d08c5aea9087845b9e` |
| `preprints/The-Sharp-Logarithmic-Exponent-of-r-5-t-September-24-2026/build/predictor-statement.tex` | `bc3ba02a95f4d1e7c886e842efd0b4558d062b85` | `6e8d79488a97e4681deed98ada37593ee61fd7579fc66e12f3a613da8fbd4334` |
| `preprints/The-Unique-Games-Theorem-September-23-2026/build/sections/00-introduction.tex` | `da53e7ca7263cebd6ed268b786e8b08ef71ffa16` | `500522d4bf64a2b4891cf8d9db872c0f3e0a116db9e707f2768f2f9023987879` |
| `preprints/The-Unique-Games-Theorem-September-23-2026/build/sections/03-game.tex` | `f6a8844a5ee70336d1e92c5bcfa089e5515f3bff` | `5e721242c7a3ba038f6f571bbf8a03da412f4f21cc5b7e2188a61bdb2bd2fa4a` |
| `preprints/The-Unique-Games-Theorem-September-23-2026/build/sections/04-matrix.tex` | `0cb7fcbc340c3961cacd44c16cf90fed55f79428` | `9d3bd9032b1d863317b7b9552eb4562301f1ffbe38814bd9c803791692814eaf` |
| `preprints/The-maximum-number-of-mutually-unbiased-bases-in-dimension-six-September-24-2026/build/sections/completion.tex` | `3c975874e02af8fc919f98b43aeae9e73df7fad8` | `fe678a621cc2d239b54a5cf03109f09cbc59f9a8529915dad63e39963e21bfc3` |
| `preprints/The-maximum-number-of-mutually-unbiased-bases-in-dimension-six-September-24-2026/build/sections/introduction.tex` | `9dc4d63c743c09531b4f62897ce17536987769be` | `416f298956ccc6a070fb17e69482eb6da0c7cf0fd9b6eedd4781df93b2b3c466` |
| `preprints/The-unique-threshold-bound-state-of-the-SU-N-BFSS-model-September-24-2026/build/manuscript/sections/01-introduction.tex` | `92e36f929d437f2ea83ebd5877d973e421179900` | `83590f2e0294301cde099285722295d69526c3b9a9927aac4dfcd3561679a0b9` |
| `preprints/The-unique-threshold-bound-state-of-the-SU-N-BFSS-model-September-24-2026/build/manuscript/sections/06-profiles.tex` | `bae66e2cb8760418ed3e3b4627dfec1bca68a111` | `3096c6c7eba012b1597e5d85e5493734a68c2f388e7b838b029719a087d9c617` |
| `preprints/The-weak-pinned-planar-distance-theorem-September-23-2026/build/sections/introduction.tex` | `ac5a73671f19cae8e88b3932faac2b08666bb60b` | `db49a356b9a8f2dee5aace7729c57e373650332d591c6db7d8ded8f73cf3d50d` |
| `preprints/Virasoro-Constraints-for-Projective-Complete-Intersections-September-24-2026/build/sections/detection.tex` | `00ad35ef6d4a0eccdd8b70ba726ce0788fe34317` | `c81cc6a5cdd919b23211dac69e766224b356aeb34e38995060971fe592a3c55c` |
| `preprints/Virasoro-Constraints-for-Projective-Complete-Intersections-September-24-2026/build/sections/introduction.tex` | `ebb642830fb749af87d6c26e322a3ae34ad4250e` | `d8c4bd6135b1cc308a50ceb2d7fe91c67944cc0ce9c1c3e320660381626a0ce1` |
| `preprints/Virasoro-Constraints-for-Projective-Complete-Intersections-September-24-2026/build/sections/sewing.tex` | `c84582b114dd98092c420dffddae69eda6f39322` | `2efa554e1f57bc87100c7cc599d953f845433cca8ae03b7d26203a1b886b4211` |
| `preprints/Virasoro-Constraints-under-Projectivization-October-5-2026/build/sections/01-introduction.tex` | `6f67ded4ac2812ed1eea6a0118d60dfc501077ce` | `382baec624aa0ea2b408e030fd9d6358ce97f635c5c178b6c2d0e95dc5a8f4a0` |
| `preprints/Virasoro-Constraints-under-Projectivization-October-5-2026/build/sections/08-continuation.tex` | `970851a58f3907c135487b58520a4c3fe3528ac9` | `2e67cb1ddef37619e20d4571e6dd5ea63a621cb3595f15f52d6685ac7bf2681f` |
| `preprints/two-limit-cycles-for-quintic-lienard-systems-September-24-2026/build/sections/fitting.tex` | `c26d249d214025b4e66ca3e8a072236cd8c585d5` | `2156335e3c6184543c46eb2cb03538da80c3dc6e54787429215d212e150816da` |
| `preprints/two-limit-cycles-for-quintic-lienard-systems-September-24-2026/build/sections/introduction.tex` | `cc2673312bd4a5e31104b9ca6ffe40efb9772032` | `9136346f39b057f0f599e2778cf99abc4305f7bb25fa7a704db2c4a8f012e75a` |
| `preprints/two-limit-cycles-for-quintic-lienard-systems-September-24-2026/build/sections/model.tex` | `9bd170482cb2aff2314cda463783b514e3a8dca2` | `de7b43cd2312928a2a4429954d91a660123c0b5f865719ccfd23150ca1bc7b60` |
| `preprints/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026/build/sections/01-introduction.tex` | `5a2884e91fad9203ccaa8a33bd977ca952bf2fbc` | `d075ec950d5df9c5cefd3c09a1fd97c015116a253f0f5df0a713c6de38fb137b` |
| `preprints/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026/build/sections/03-separation.tex` | `32c6ea9d1301e6e348a10b9769d3407ae2e54d14` | `7d023134f2936cea6ed10cb12b1b91ead15fcb1cb035b78148a9ac2e27142bf6` |
| `preprints/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026/build/sections/04-calculus.tex` | `5046d23f5d0af4795d858c3ceacdc68a7b11b85d` | `8db92ef324b35ab3d41c3d3388b6f55c50e3c0c62e202c7685980a4c935355f6` |

## Disposition and cumulative coverage

{'UNFORMALIZED': 7, 'PROPOSITION_LEVEL_ALIGNMENT': 4, 'ASSUMPTION_GAP': 11, 'FULL_SEMANTIC_MATCH_PROVED': 2}. Cumulative after protected admission: 206/372 (56 full,68 aligned,34 gaps,48 no mapped); 166 remaining including separate legacy 342. No fresh compiler replay, proof certification, or campaign-wide theorem validation.
