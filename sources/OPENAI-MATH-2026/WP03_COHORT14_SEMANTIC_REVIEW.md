# WP03 cohort 14: twenty-four-family manuscript-semantic review

Owner: [MATHFORGE #332](https://github.com/grandchallenge/MATHFORGE/issues/332). Upstream openai/math@1581d4cbdd69a0faf34b2089614fe2a814316a6a, tree 45074722c918576d65b4c8be9686c76f508ba696. Protected base ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f. Scope: selected proposition/model correspondence only; no proof-body adjudication, promotion, or certification.

## Selection and evidence boundary

230 already admitted IDs excluded, plus separate legacy 342. Prior set including 342: 001, 002, 003, 004, 005, 006, 007, 008, 009, 010, 011, 012, 013, 015, 017, 019, 020, 021, 023, 024, 025, 026, 027, 028, 029, 030, 032, 034, 036, 038, 039, 042, 047, 048, 050, 051, 054, 056, 059, 060, 063, 064, 065, 066, 071, 073, 075, 078, 081, 083, 084, 085, 087, 091, 093, 094, 096, 098, 099, 102, 103, 105, 106, 107, 108, 109, 110, 111, 112, 114, 115, 116, 118, 120, 121, 122, 124, 126, 127, 128, 130, 131, 132, 134, 135, 136, 137, 139, 141, 143, 144, 145, 146, 148, 149, 150, 151, 152, 155, 156, 158, 159, 160, 161, 164, 167, 168, 169, 170, 171, 173, 176, 177, 178, 179, 180, 181, 182, 183, 185, 186, 187, 188, 189, 190, 191, 192, 193, 194, 195, 196, 197, 198, 201, 202, 206, 208, 214, 219, 221, 229, 230, 231, 232, 233, 234, 236, 241, 242, 244, 245, 246, 247, 248, 249, 252, 253, 255, 256, 257, 259, 261, 266, 269, 270, 272, 273, 275, 276, 277, 279, 280, 281, 282, 287, 288, 289, 292, 294, 295, 296, 297, 298, 299, 301, 303, 304, 306, 307, 309, 312, 314, 317, 319, 321, 322, 323, 326, 327, 328, 329, 330, 333, 334, 335, 337, 338, 341, 342, 343, 345, 349, 352, 353, 354, 355, 356, 358, 362, 363, 366, 367, 368, 369, 370, 371, 372, 373, 374, 375, 376. 141 nonlegacy families remained; 372 total including 342. No remaining indexed WP02 revision-risk family; three withdrawn source rows have no family IDs. Impact nominations: 033, 104, 133, 274. Ambiguous stratum: first ten remaining numbered-doc families with no source-manifest match, excluding impact nominations, ordered by manuscript count then canonical family ID: 348, 090, 100, 222, 235, 271, 267, 218, 211, 260. Baseline: all 93 remaining families with at most two manuscripts excluding impact and ambiguous strata, ranked by SHA256 of UTF-8 "1581d4cb:WP03-C14:"+ID, lexicographic digest ascending, ID tie break; first ten 203, 360, 052, 041, 243, 344, 053, 162, 290, 138. This is a reproducible conditional stratification, not uniform across 372.

24 distinct families, 87 pinned manuscript entries, 19 numbered docs, 39 configs, 42 unique selected declarations. 5 bounded no-mapping dispositions have neither numbered doc nor direct source-path match. 10 exact-name joins to historical WP01 200-entry receipt index (7 explicit acceptance, 3 without explicit acceptance), 7 distinct receipt ledgers byte-verified. These are historical technical evidence, not semantic equivalence. No fresh Lean build. Source TeX, not rendered PDF, is compared; PDF blob identifies edition. 340 retained source files byte-verified against exact local Git objects, Git blob and SHA256 identities below. Local execution is OS-account only, not independent authentication.

All full matches are model/statement correspondence, not theorem validity. Supporting corollaries outside the selected targets are explicitly distinguished. F133 dotted fixed-dimension lower-bound declaration located; F235 logarithmic variance upper bound does not establish linear variance for k=3; F260 end replacement and equality examples do not establish the full Penrose inequalities.

## 033 — Iitaka subadditivity, variation, and logarithmic additivity

ASSUMPTION_GAP. Five source editions: orbifold subadditivity in Fujiki class C with rational SNC boundary and orbifold base; logarithmic variation for projective quasi-projective fibration and projective Iitaka–Viehweg inequality with max(base Kodaira dimension, variation); reverse log inequality and additivity; ordinary projective Iitaka subadditivity in char0 and Hodge-line positivity; compact Kähler moduli b-semiampleness as actual Q-line bundle descending and globally generated after multiple. Selected FiberNegative.lean veryGenerally_fiber_negative_branch has smooth projective varieties, reduced SNC boundaries and StratumSmoothFibration, very general point outside boundary, fiber log Kodaira bottom implies total equals base+fiber and every positive pluriform section zero. This matches only negative-fiber branch of reverse inequality. It does not address finite Kodaira dimensions, variation, orbifold multiplicities, arbitrary Kähler class C or actual section generation. Product with P¹ and no fiber boundary has no positive canonical sections on fiber, illustrating negative branch; product of elliptic curves has finite Kodaira dimension zero and is outside it. Need exact pluriform and geometric generic/very general bridge. No transfer of numerical to line-bundle semiampleness.

- Pinned manuscript: `preprints/Orbifold-and-logarithmic-Iitaka-subadditivity-September-26-2026/paper.pdf`, Git blob `8c7c0a3059e70213b9d7a1a5004463d47fa41389`.
- Pinned manuscript: `preprints/Logarithmic-Kodaira-dimension-and-whole-fiber-variation-September-26-2026/paper.pdf`, Git blob `b2df82fceb2c6475fcfc357123d6ee6807a6a310`.
- Pinned manuscript: `preprints/The-reverse-logarithmic-Kodaira-inequality-and-additivity-September-26-2026/paper.pdf`, Git blob `4391f45593e293d513875efbdc7fc3e1664fc64f`.
- Pinned manuscript: `preprints/Projective-Hodge-lines-and-ordinary-Iitaka-subadditivity-September-27-2026/paper.pdf`, Git blob `4dfdcf0210b4ef8dbb25a24cb28c2b8ea28472c7`.
- Pinned manuscript: `preprints/B-semiampleness-for-compact-log-smooth-Kahler-fibrations-September-10-2026/paper.pdf`, Git blob `962c83bbe77317a10de83fb1bd1d512d334f092e`.
- Source statement: `preprints/Orbifold-and-logarithmic-Iitaka-subadditivity-September-26-2026/build/sections/introduction.tex` (label `main:orbifold`, blob `89a7bd12f4411f963dfbc4ab00e2266b40e3d185`).
- Source statement: `preprints/Orbifold-and-logarithmic-Iitaka-subadditivity-September-26-2026/build/sections/adjoint-addition.tex` (label `period:adjoint`, blob `eaacdfa11ae42481d37b26f057e6b08f41490734`).
- Source statement: `preprints/Orbifold-and-logarithmic-Iitaka-subadditivity-September-26-2026/build/sections/applications.tex` (label `spec:logarithmic`, blob `59dec4dd59104fae00a5a07af42f2e7bbede8e16`).
- Source statement: `preprints/Logarithmic-Kodaira-dimension-and-whole-fiber-variation-September-26-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `671d836ae17b7b4fc82ea55512ea6ecbfa887330`).
- Source statement: `preprints/Logarithmic-Kodaira-dimension-and-whole-fiber-variation-September-26-2026/build/sections/08-numerical-extension.tex` (label `num:main`, blob `4d729ced205ade2dd2d984f7370550c2716dcbef`).
- Source statement: `preprints/Logarithmic-Kodaira-dimension-and-whole-fiber-variation-September-26-2026/build/sections/01-introduction.tex` (label `thm:projective-variation`, blob `671d836ae17b7b4fc82ea55512ea6ecbfa887330`).
- Source statement: `preprints/The-reverse-logarithmic-Kodaira-inequality-and-additivity-September-26-2026/build/sections/introduction.tex` (label `thm:upper-bound`, blob `c944b5f536b3bacab98bc997f91d37e1d28a58c3`).
- Source statement: `preprints/The-reverse-logarithmic-Kodaira-inequality-and-additivity-September-26-2026/build/sections/introduction.tex` (label `cor:additivity`, blob `c944b5f536b3bacab98bc997f91d37e1d28a58c3`).
- Source statement: `preprints/The-reverse-logarithmic-Kodaira-inequality-and-additivity-September-26-2026/build/sections/nonvanishing.tex` (label `thm:log-iitaka`, blob `8ce08fb507362ac25d18a51c0fd67f961418bc21`).
- Source statement: `preprints/Projective-Hodge-lines-and-ordinary-Iitaka-subadditivity-September-27-2026/build/sections/01-introduction.tex` (label `thm:ordinary`, blob `e88eb57f829edc7377794f79466b111b50e1c978`).
- Source statement: `preprints/Projective-Hodge-lines-and-ordinary-Iitaka-subadditivity-September-27-2026/build/sections/01-introduction.tex` (label `thm:adjoint`, blob `e88eb57f829edc7377794f79466b111b50e1c978`).
- Source statement: `preprints/Projective-Hodge-lines-and-ordinary-Iitaka-subadditivity-September-27-2026/build/sections/03-limits.tex` (label `altord:h:inputs`, blob `8455ec53dbd5e9c32474ad69d2ebd114fdc46066`).
- Source statement: `preprints/B-semiampleness-for-compact-log-smooth-Kahler-fibrations-September-10-2026/build/sections/introduction.tex` (label `thm:main`, blob `627188fbb857aa6fbeb2394dc24363b1aad49f29`).
- Source statement: `preprints/B-semiampleness-for-compact-log-smooth-Kahler-fibrations-September-10-2026/build/sections/orders.tex` (label `orders:trace`, blob `0ebd258ad6401cc9371896512a984eac1fab0596`).
- Source statement: `preprints/B-semiampleness-for-compact-log-smooth-Kahler-fibrations-September-10-2026/build/sections/orders.tex` (label `orders:bdescent`, blob `0ebd258ad6401cc9371896512a984eac1fab0596`).
- Scope: `lean/docs/033.md` blob `f3524758d7b3ab1688df48551dc2bce8d817d5d0`.
- Selected `OAI.ReverseLogKodaira.SmoothProjectiveVariety.veryGenerally_fiber_negative_branch`: config `lean/ComparatorChallenges/LogKodairaFiberNegative.json` blob `ce98b6e80190efca2332a2bccb8c9f5383c43d99`; configured solution `lean/OAI/AlgebraicGeometry/LogKodaira/FiberNegative.lean` blob `5ed8ceefd940ac5e068bfc0a87b5a5faf112a70b`; actual declaration `lean/OAI/AlgebraicGeometry/LogKodaira/FiberNegative.lean` blob `5ed8ceefd940ac5e068bfc0a87b5a5faf112a70b`. Direct imports inspected: 2.

```lean
theorem veryGenerally_fiber_negative_branch
    {X Y : SmoothProjectiveVariety} {E : X.ReducedSNCBoundary} {D : Y.ReducedSNCBoundary}
    (f : StratumSmoothFibration X Y E D) :
    VeryGenerally Y fun y => y.point ∈ D.complement ∧
      ∀ F : FiberModel f.toBoundaryFibration y, F.boundary.kodaira = ⊥ →
        E.kodaira = D.kodaira + F.boundary.kodaira ∧
        ∀ (m : ℕ), 0 < m → ∀ s : X.RationalPluriform m, s ∈ E.sections m → s = 0
```


## 041 — Hyperkähler SYZ and projective-space bases

UNFORMALIZED. Two Sep23 manuscripts: compact IHS Kähler X complex dim2n, nonzero nef isotropic c1(L) for Beauville–Bogomolov q implies positive tensor power pulled back from ample line on normal projective n-dimensional base, connected fibers all pure n-dimensional Lagrangian components. Separate projective Lagrangian fibration with same dimension and purity hypotheses implies base is P^n. Elliptic K3 fibration over P¹ is a special example; trivial L excluded by c1 nonzero, arbitrary nef bundle not assumed isotropic. Semiampleness is not numerical nefness. No numbered scope/direct source path join for either; missing IHS, q, actual line bundle and fibration model.

- Pinned manuscript: `preprints/Projective-Space-Bases-of-Lagrangian-Fibrations-September-23-2026/main.pdf`, Git blob `60829d37596cd66f667df465c5ed0612b06117c0`.
- Pinned manuscript: `preprints/The-Strong-Hyperkahler-SYZ-Conjecture-September-23-2026/main.pdf`, Git blob `97ea992a86a237ac66b16432ebfff0646296f787`.
- Source statement: `preprints/Projective-Space-Bases-of-Lagrangian-Fibrations-September-23-2026/build/source/sections/01-introduction.tex` (label `thm:main`, blob `6ef3895ff42a1432074e6d4c3699504c4747e094`).
- Source statement: `preprints/Projective-Space-Bases-of-Lagrangian-Fibrations-September-23-2026/build/source/sections/02-setup.tex` (label `cor:tangent-rigidity`, blob `bbcaee32d01a7415c610df3810b2f9a0ea08681b`).
- Source statement: `preprints/Projective-Space-Bases-of-Lagrangian-Fibrations-September-23-2026/build/source/sections/02-setup.tex` (label `thm:strong-syz`, blob `bbcaee32d01a7415c610df3810b2f9a0ea08681b`).
- Source statement: `preprints/The-Strong-Hyperkahler-SYZ-Conjecture-September-23-2026/build/sections/introduction.tex` (label `thm:main`, blob `359f0184334d292de4b888b69f5969fd8d8ea824`).
- Source statement: `preprints/The-Strong-Hyperkahler-SYZ-Conjecture-September-23-2026/build/sections/introduction.tex` (label `cor:finiteness`, blob `359f0184334d292de4b888b69f5969fd8d8ea824`).
- Source statement: `preprints/The-Strong-Hyperkahler-SYZ-Conjecture-September-23-2026/build/sections/introduction.tex` (label `cor:projective-base`, blob `359f0184334d292de4b888b69f5969fd8d8ea824`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 052 — Tangent splittings and product decompositions

PROPOSITION_LEVEL_ALIGNMENT. Two Sep23 principal claims: compact connected Kähler X dim≥2 specified integrable splitting into positive-rank holomorphic subbundles implies ordinary universal cover biholomorphic to product of simply connected complex manifolds with differential carrying pulled-back subbundles to factor tangents; projective rationally connected X any holomorphic splitting automatically integrable. Actual UniversalCoverSplitting.main uses KahlerMetric, HolomorphicSplitting projection and complement integrability, OrdinaryUniversalCover with covering and local biholomorphism, CompatibleProduct homeomorphism complex differentiable both ways, derivative maps preimages of range/kernel to kernels of factor projections, exact displayed endpoint. SplitTangent.IntegrabilityStatement compact connected projective embedding rational connectedness and both subbundles integrable. Need exact projection↔bundle, integrability↔Lie bracket closure, projective rational connection and complex chart model. Product of two projective lines has factor splitting and simply connected product; arbitrary smooth splitting need not holomorphic/integrable. Nef-big canonical corollary and rational quotient variants not selected.

- Pinned manuscript: `preprints/Universal-cover-splitting-for-compact-Kahler-manifolds-September-23-2026/paper.pdf`, Git blob `4869a892ebd2192cf9acb780d8263179f78255bf`.
- Pinned manuscript: `preprints/Integrability-of-split-tangent-bundles-on-rationally-connected-manifolds-September-23-2026/main.pdf`, Git blob `e07d0c5e6ad37a020f67fca8c10c770ae00fb9fd`.
- Source statement: `preprints/Universal-cover-splitting-for-compact-Kahler-manifolds-September-23-2026/build/intro.tex` (label `thm:main`, blob `f37f965a73223e0a3999a8f7cb652748a8d72c2c`).
- Source statement: `preprints/Universal-cover-splitting-for-compact-Kahler-manifolds-September-23-2026/build/intro.tex` (label `cor:non-uniruled`, blob `f37f965a73223e0a3999a8f7cb652748a8d72c2c`).
- Source statement: `preprints/Universal-cover-splitting-for-compact-Kahler-manifolds-September-23-2026/build/intro.tex` (label `thm:nef-big`, blob `f37f965a73223e0a3999a8f7cb652748a8d72c2c`).
- Source statement: `preprints/Integrability-of-split-tangent-bundles-on-rationally-connected-manifolds-September-23-2026/build/sections/introduction.tex` (label ``, blob `cd46bddaabdabbbdd0579b52d2b654597aa3fad7`).
- Source statement: `preprints/Integrability-of-split-tangent-bundles-on-rationally-connected-manifolds-September-23-2026/build/sections/introduction.tex` (label ``, blob `cd46bddaabdabbbdd0579b52d2b654597aa3fad7`).
- Source statement: `preprints/Integrability-of-split-tangent-bundles-on-rationally-connected-manifolds-September-23-2026/build/sections/consequences.tex` (label ``, blob `fc5906684544bdea8e86f309b54257de1f6552e5`).
- Scope: `lean/docs/052.md` blob `510edec7a3f990c7f8ab25bd214c19f4f1030a0f`.
- Selected `OAI.UniversalCoverSplitting.main`: config `lean/ComparatorChallenges/KahlerSplitting.json` blob `60a69e89e1977b3a473525a79d876bba39f82532`; configured solution `lean/OAI/Geometry/KahlerSplitting/Main.lean` blob `d849609f2c19f7d22f15ecf368c048782589422b`; actual declaration `lean/OAI/Geometry/KahlerSplitting/Main.lean` blob `d849609f2c19f7d22f15ecf368c048782589422b`. Direct imports inspected: 1.

```lean
theorem main (X : ComplexManifold.{u} n) [CompactSpace X.Carrier]
    [ConnectedSpace X.Carrier] (hn : 2 ≤ n) (hr₁ : 0 < r₁) (hr₂ : 0 < r₂)
    (g : KahlerMetric X) (S : HolomorphicSplitting X r₁ r₂)
    (h₁ : Integrable S.projection) (h₂ : Integrable (complementaryProjection S))
    (Z : ComplexManifold.{v} n) (π : OrdinaryUniversalCover X Z) :
    ∃ (Y₁ : ComplexManifold.{v} r₁) (Y₂ : ComplexManifold.{v} r₂),
      ConnectedSpace Y₁.Carrier ∧ ConnectedSpace Y₂.Carrier ∧
      SimplyConnectedSpace Y₁.Carrier ∧ SimplyConnectedSpace Y₂.Carrier ∧
      CompatibleProduct S π Y₁ Y₂
```

- Selected `OAI.SplitTangent.integrability_main`: config `lean/ComparatorChallenges/SplitTangentIntegrability.json` blob `77167031e980a1afac9c3d6e3b3691e9141d2cbb`; configured solution `lean/OAI/Geometry/SplitTangent/RationalVariation.lean` blob `3648fff52dfaed1a0cc5d8615a37b92703166bd2`; actual declaration `lean/OAI/Geometry/SplitTangent/RationalVariation.lean` blob `3648fff52dfaed1a0cc5d8615a37b92703166bd2`. Direct imports inspected: 6.

```lean
theorem integrability_main : IntegrabilityStatement.{u}
```


## 053 — A counterexample to Pixton completeness in Chow

UNFORMALIZED. Sep24 g=10^60,D*=choose(g,3),n=3D*, explicit class Y degree2D* in strata algebra with q(Y)=0 yet Y outside Pixton original span. Kernel membership alone not counterexample; zero class lies in span. Need exact graph/decoration strata algebra, Chow realization and relation subspace plus explicit class nonmembership. No numbered scope/direct source-path match. No inference from cohomology-only relations.

- Pinned manuscript: `preprints/A-high-arity-counterexample-to-Pixton-completeness-in-Chow-September-24-2026/paper.pdf`, Git blob `2cec8f308a6fcc1688b634247120b371470a8408`.
- Source statement: `preprints/A-high-arity-counterexample-to-Pixton-completeness-in-Chow-September-24-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `bfa29bfa7ea899b14b27360ac697e65c220890b4`).
- Source statement: `preprints/A-high-arity-counterexample-to-Pixton-completeness-in-Chow-September-24-2026/build/sections/01-introduction.tex` (label `cor:cohomological-incompleteness`, blob `bfa29bfa7ea899b14b27360ac697e65c220890b4`).
- Source statement: `preprints/A-high-arity-counterexample-to-Pixton-completeness-in-Chow-September-24-2026/build/sections/05-quot.tex` (label `thm:surface`, blob `02db5f6821a0b577a8871bc6407b03619c4f0eb0`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 090 — Triangular-lattice optimality, long-range Riesz and Coulomb energies, and spherical logarithmic energy

ASSUMPTION_GAP. Four manuscripts: atomic Gaussian minorants for all alpha>0 with real radial Schwartz, pointwise below Gaussian, Fourier nonnegative, interpolation on nonzero triangular lattice and dual, alpha≥1 explicit atomic construction; two universal optimality statements for nonnegative smooth completely monotone potential and centered disk density1, extended nonnegative energy. Actual minorants signatures and universal_energy_minimum with AdmissiblePotential derivative signs, DensityOne normalized disk count and energy liminf of diskEnergy match these clauses at proposition level. PlanarPacking sharp_fourier_certificate auxiliary for packing. Sep23 Coulomb renormalized field E∈A1 and arbitrary cutoff family, triangular W-minimum, torus energy and sphere logarithmic asymptotic with explicit linear coefficient, are distinct: positive potential energy may be infinite (g=1 yields infinite lattice sum), renormalized Coulomb subtracts divergent terms; extended ∞≤∞ cannot establish finite renormalized bound. Need exact Fourier convention, lattice scaling, disk pair averaging and renormalization bridge; spherical logarithmic coefficient not selected.

- Pinned manuscript: `preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/paper.pdf`, Git blob `70092bc9dc23cafb8ae291d7290053b9fd4132d0`.
- Pinned manuscript: `preprints/Universal-optimality-of-the-triangular-lattice-September-23-2026/paper.pdf`, Git blob `80b9c5403f18f370d001ba9b54a93554f75d5cce`.
- Pinned manuscript: `preprints/A-sharp-Fourier-certificate-for-planar-circle-packing-September-23-2026/paper.pdf`, Git blob `910dd8200589277a04bbb416c94767bf1913c4eb`.
- Pinned manuscript: `preprints/Triangular-minimality-for-planar-Coulomb-renormalized-energy-September-23-2026/paper.pdf`, Git blob `a2c04a5e81e997a77776eb689394e5ddd7b4bc76`.
- Source statement: `preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/build/main.tex` (label `thm:universal`, blob `dad316cc2ad861a7482d79b46b6f840ed83d2a5e`).
- Source statement: `preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/build/main.tex` (label `thm:gaussian`, blob `dad316cc2ad861a7482d79b46b6f840ed83d2a5e`).
- Source statement: `preprints/Universal-optimality-of-the-triangular-lattice-September-23-2026/build/sections/01-uniform-gaussian-theorem.tex` (label `thm:universal`, blob `76cc9856d3d16333848dc80ab60e06a73a372823`).
- Source statement: `preprints/Universal-optimality-of-the-triangular-lattice-September-23-2026/build/sections/02-cardinal-fourier.tex` (label `thm:normalized-pair`, blob `ea43b26441ef4d8e8e3946f8a2fe9fd716b2012b`).
- Source statement: `preprints/Universal-optimality-of-the-triangular-lattice-September-23-2026/build/sections/08-renormalized-jellium.tex` (label `cor:riesz-jellium`, blob `92bea05abd8287af50d31bb53e9969c0331dffa1`).
- Source statement: `preprints/A-sharp-Fourier-certificate-for-planar-circle-packing-September-23-2026/build/sections/introduction.tex` (label `intro:main`, blob `9292ad7549152501aab97208b24a8be0a3f89391`).
- Source statement: `preprints/A-sharp-Fourier-certificate-for-planar-circle-packing-September-23-2026/build/sections/normalization.tex` (label `normalization:periodic-uniqueness`, blob `c559a6037b296055211ffc486eeb412b1c5f740f`).
- Source statement: `preprints/Triangular-minimality-for-planar-Coulomb-renormalized-energy-September-23-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `4d3c59f8817b0d411a7568dc3b0441cfe3873275`).
- Source statement: `preprints/Triangular-minimality-for-planar-Coulomb-renormalized-energy-September-23-2026/build/sections/01-introduction.tex` (label `thm:torus`, blob `4d3c59f8817b0d411a7568dc3b0441cfe3873275`).
- Source statement: `preprints/Triangular-minimality-for-planar-Coulomb-renormalized-energy-September-23-2026/build/sections/01-introduction.tex` (label `cor:bhs`, blob `4d3c59f8817b0d411a7568dc3b0441cfe3873275`).
- Scope: `lean/docs/090.md` blob `6ef2b6dbb33cd23f6a6a82a509003b3707427b71`.
- Selected `OAI.AtomicTriangular.sharp_gaussian_minorants_atomic`: config `lean/ComparatorChallenges/AtomicGaussian.json` blob `48e8da7c902b866d6716f81386f2619d28f98dc3`; configured solution `lean/OAI/Analysis/Triangular/Main.lean` blob `7c673bde297afccf2f246051adc62a0b843eef2c`; actual declaration `lean/OAI/Analysis/Triangular/Main.lean` blob `7c673bde297afccf2f246051adc62a0b843eef2c`. Direct imports inspected: 1.

```lean
theorem sharp_gaussian_minorants_atomic (α : ℝ) (hα : 0 < α) :
    ∃ f : SchwartzMap Plane ℝ,
      Radial f ∧ (∀ x, f x ≤ gaussian α x) ∧
      (∀ w, (realFourier f w).im = 0 ∧ 0 ≤ (realFourier f w).re) ∧
      (∀ a ∈ A, a ≠ 0 → f a = gaussian α a) ∧
      (∀ w ∈ dualA, w ≠ 0 → realFourier f w = 0) ∧
      (1 ≤ α → Construction.HasAtomicConstruction α f)
```

- Selected `OAI.AtomicTriangular.universal_energy_minimum`: config `lean/ComparatorChallenges/TriangularEnergy.json` blob `ade9cd84320b2effaa4cb9fd109d45ea6a5f0c26`; configured solution `lean/OAI/Analysis/Triangular/Energy/Universal.lean` blob `67105df7ccf22afc7930a13a56bb2128478982e7`; actual declaration `lean/OAI/Analysis/Triangular/Energy/Universal.lean` blob `67105df7ccf22afc7930a13a56bb2128478982e7`. Direct imports inspected: 2.

```lean
theorem universal_energy_minimum (g : ℝ → ℝ) (C : Set Plane)
    (hg : AdmissiblePotential g) (_hC : LocallyFinite C) (hd : DensityOne C) :
    latticeEnergy g ≤ energy g C ∧ latticeEnergy g = energy g A
```

- Selected `OAI.AtomicTriangular.sharp_gaussian_minorants_with_construction`: config `lean/ComparatorChallenges/TriangularGaussian.json` blob `6c88cf8f2127cc1606e9ac6063f4905809d55f69`; configured solution `lean/OAI/Analysis/Triangular/GaussianMinorants.lean` blob `4fc8755e2a961872e6656a0f55f19be7cf8ff706`; actual declaration `lean/OAI/Analysis/Triangular/GaussianMinorants.lean` blob `4fc8755e2a961872e6656a0f55f19be7cf8ff706`. Direct imports inspected: 1.

```lean
theorem sharp_gaussian_minorants_with_construction (α : ℝ) (hα : 0 < α) :
    ∃ f : SchwartzMap Plane ℝ,
      Radial f ∧ (∀ x, f x ≤ gaussian α x) ∧
      (∀ w, (realFourier f w).im = 0 ∧ 0 ≤ (realFourier f w).re) ∧
      (∀ a ∈ A, a ≠ 0 → f a = gaussian α a) ∧
      (∀ w ∈ dualA, w ≠ 0 → realFourier f w = 0) ∧
      (1 ≤ α → AtomicConstruction α f)
```

- Selected `OAI.sharp_fourier_certificate`: config `lean/ComparatorChallenges/PlanarPacking.json` blob `f1575ad9294afa3c93c5507bbb0e3089c9f84d39`; configured solution `lean/OAI/Analysis/PlanarPacking/Main.lean` blob `66f74b4b7791f6019b35f6791639c57330d42ba9`; actual declaration `lean/OAI/Analysis/PlanarPacking/Main.lean` blob `66f74b4b7791f6019b35f6791639c57330d42ba9`. Direct imports inspected: 2.

```lean
theorem sharp_fourier_certificate :
    ∃ f : SchwartzMap SharpPlanar.Plane ℝ, SharpPlanar.SharpCertificate f
```


## 100 — Cylinder coverings below the half-area bound

ASSUMPTION_GAP. Four Sep27 sources. ExplicitAngularStatement has A_min=H and all 0<eps≤1/2000, 2*n eps triangles, cover and exact normalized area error≤2eps^4 from 1/2−13eps²/6000, both strict costs. MainAsymptotic weaker existential delta,C. fourPaperMain includes hyperbolic and nilpotent C1 ruled approximation and regular tetrahedron compact parallelogram/open covers; RuledApproximation.fullMain has seven conditions incl physical hyperbolic, product/log/grid/nilpotent/singular. Remaining radial sweep manuscript every finite arbitrary partition with arbitrary tags and convergence uniformly as mesh→0, both frozen triangular and actual projected bases. Selected AlignedStatement tags indexed by N and IsTagged uniform mesh; ActualSweepStatement only eventual upper bound and limsup≤weightedArea, not equality of limit. Uniform-grid convergence does not imply arbitrary partitions convergence absent a separate mesh estimate, upper bound alone permits zero limit below positive area. Need axes/base projection, minimum shadow, area, all affine tetrahedra transfer and exact mesh generalization. Parallel cylinder over a projection covers K with ratio1, not <1/2. 

- Pinned manuscript: `preprints/Finite-angular-cylinder-covers-below-the-half-area-bound-September-27-2026/main.pdf`, Git blob `4946dc42304978d94d778b4d620947a05997f2e1`.
- Pinned manuscript: `preprints/Finite-cylinder-approximation-of-ruled-sets-September-27-2026/main.pdf`, Git blob `e465a965c2d856a87e034e0769297494a8c9cb00`.
- Pinned manuscript: `preprints/Slope-field-perturbations-of-the-two-cylinder-covering-September-27-2026/main.pdf`, Git blob `359ac4335f13aa0c07b235a0fb48c48bb28dd7eb`.
- Pinned manuscript: `preprints/Finite-triangular-approximation-of-radial-sweeps-September-27-2026/main.pdf`, Git blob `7e3a12c6889a45ea3a256babd9ae66b5f099a630`.
- Source statement: `preprints/Finite-angular-cylinder-covers-below-the-half-area-bound-September-27-2026/build/sections/introduction.tex` (label `thm:counterexample`, blob `1fbec22e026926799ddfa3efa75230557a0c9e11`).
- Source statement: `preprints/Finite-angular-cylinder-covers-below-the-half-area-bound-September-27-2026/build/sections/introduction.tex` (label `cor:normalized-covering`, blob `1fbec22e026926799ddfa3efa75230557a0c9e11`).
- Source statement: `preprints/Finite-angular-cylinder-covers-below-the-half-area-bound-September-27-2026/build/sections/angular-extensions.tex` (label `ext:general-cap`, blob `2e68bf3e20206f09b28981f9a39bfb01320b2228`).
- Source statement: `preprints/Finite-cylinder-approximation-of-ruled-sets-September-27-2026/build/sections/introduction.tex` (label `b:approximation`, blob `d7545325807f4063bef02593a83fcc5fecb2c63f`).
- Source statement: `preprints/Finite-cylinder-approximation-of-ruled-sets-September-27-2026/build/sections/product-methods.tex` (label `b:product`, blob `2230a5a92185673923a8fcaae92ddba34a899b6e`).
- Source statement: `preprints/Finite-cylinder-approximation-of-ruled-sets-September-27-2026/build/sections/product-methods.tex` (label `b:logarithmic`, blob `2230a5a92185673923a8fcaae92ddba34a899b6e`).
- Source statement: `preprints/Slope-field-perturbations-of-the-two-cylinder-covering-September-27-2026/build/sections/introduction.tex` (label `c:main`, blob `151f23226892eaea865f0f4225d8a75aec1f1abe`).
- Source statement: `preprints/Slope-field-perturbations-of-the-two-cylinder-covering-September-27-2026/build/sections/introduction.tex` (label `c:affine-tetrahedra`, blob `151f23226892eaea865f0f4225d8a75aec1f1abe`).
- Source statement: `preprints/Slope-field-perturbations-of-the-two-cylinder-covering-September-27-2026/build/sections/singular.tex` (label `c:sing-theorem`, blob `d8b3284c37a3429418e20f998a6a9bac3ae22718`).
- Source statement: `preprints/Finite-triangular-approximation-of-radial-sweeps-September-27-2026/build/introduction.tex` (label `thm:radial`, blob `6431cb8c13433c65a5e21a2b6cc732e6cbc2294b`).
- Source statement: `preprints/Finite-triangular-approximation-of-radial-sweeps-September-27-2026/build/introduction.tex` (label `cor:tetrahedron`, blob `6431cb8c13433c65a5e21a2b6cc732e6cbc2294b`).
- Scope: `lean/docs/100.md` blob `15ce0d568caa0538de2a8aab35bf3822260424d6`.
- Selected `OAI.CylinderCovering.fourPaperMain`: config `lean/ComparatorChallenges/CylinderCovering.json` blob `cf34af8012f871328f266767a207e62b6ccaa54c`; configured solution `lean/OAI/Geometry/CylinderCovering/Main.lean` blob `5b31ad7fc33f060b002f855b45f08059aa34c026`; actual declaration `lean/OAI/Geometry/CylinderCovering/Main.lean` blob `5b31ad7fc33f060b002f855b45f08059aa34c026`. Direct imports inspected: 38.

```lean
theorem fourPaperMain :
    AngularExplicitStatement ∧
    RuledApproximation.HyperbolicStatement ∧
    RuledApproximation.NilpotentC1Statement ∧
    RegularParallelogramCounterexampleStatement ∧
    RegularOpenCounterexampleStatement ∧
    RadialSweep.AlignedStatement ∧
    RadialSweep.ActualSweepStatement
```

- Selected `OAI.TriangularCovering.main`: config `lean/ComparatorChallenges/TriangularCovering.json` blob `a6513114a7cc77398841a4b0ffe53593b1c03eb8`; configured solution `lean/OAI/Geometry/TriangularCovering/Main.lean` blob `f933958dbfc844c24e6d201d09081c98aa50837a`; actual declaration `lean/OAI/Geometry/TriangularCovering/Main.lean` blob `f933958dbfc844c24e6d201d09081c98aa50837a`. Direct imports inspected: 2.

```lean
theorem main : A_min = H ∧ MainAsymptotic ∧ NormalizedCounterexample
```

- Selected `OAI.RuledApproximation.fullMain`: config `lean/ComparatorChallenges/RuledCovering.json` blob `3a400c06f1989017a2ba24592301e84987e0456d`; configured solution `lean/OAI/Geometry/RuledCovering/Main.lean` blob `e47148fb07f1ac3a049bdf5c36a7645a1e5597a1`; actual declaration `lean/OAI/Geometry/RuledCovering/Main.lean` blob `e47148fb07f1ac3a049bdf5c36a7645a1e5597a1`. Direct imports inspected: 2.

```lean
theorem fullMain : FullMain
```


## 104 — Quasipolynomial algorithms for mean-payoff, stochastic and parity games

ASSUMPTION_GAP. Four editions Sep25 randomized and deterministic mean-payoff, Oct5 deterministic stochastic mean-payoff and mean-payoff parity. Actual MeanPayoff.MainClaim one finite multitape Machine, all games ∃T≤2^(C log2(input length+2)^2), all T-bit tapes halt, 7*2^T≤8*correct tape count, CorrectOutput exact entire winning-set tape incl false for losers and no extraneous outputs. This matches randomized 7/8 worst-case scope, not deterministic algorithm. DeterministicMainClaim is a definition, not selected proof. Finite Truffet counterexample refutes one tropical execution's optimality, not existence of another solver. Chance vertices and parity priorities absent in randomized selected model. A single vertex with zero self-loop is winning (threshold≥0); changing objective to >0 changes output. Need exact game encoding, behavioral/path payoff and bit machine bridge; deterministic seed enumeration may take exponential in T and cannot infer quasipoly. No deterministic/stochastic/parity conclusion inferred.

- Pinned manuscript: `preprints/Turn-Based-Stochastic-Mean-Payoff-Games-in-Deterministic-Quasipolynomial-Time-October-5-2026/stochastic-mean-payoff-games.pdf`, Git blob `9822ecf41f16f6c944ae4a97e1a5c2e46d5dcfa9`.
- Pinned manuscript: `preprints/Mean-payoff-parity-games-in-quasipolynomial-time-October-5-2026/mean-payoff-parity.pdf`, Git blob `153813d3c3345e6dd62fba419670128cd1459799`.
- Pinned manuscript: `preprints/Deterministic-quasipolynomial-time-mean-payoff-games-September-25-2026/paper.pdf`, Git blob `bd86aa0e3433b23bde4511da4fc1ce549c1718a8`.
- Pinned manuscript: `preprints/Randomized-quasipolynomial-time-mean-payoff-games-September-25-2026/paper.pdf`, Git blob `9ca3c44a7c48c2725b89f4ce932786c11f777257`.
- Source statement: `preprints/Turn-Based-Stochastic-Mean-Payoff-Games-in-Deterministic-Quasipolynomial-Time-October-5-2026/build/build/sections/introduction.tex` (label `thm:main`, blob `6c06e4b06b3275b0e824756e53f585d46ad7d019`).
- Source statement: `preprints/Turn-Based-Stochastic-Mean-Payoff-Games-in-Deterministic-Quasipolynomial-Time-October-5-2026/build/build/sections/discount.tex` (label `thm:discount`, blob `c43ee98ab61fff5cc9f39c22a87922865014e66a`).
- Source statement: `preprints/Turn-Based-Stochastic-Mean-Payoff-Games-in-Deterministic-Quasipolynomial-Time-October-5-2026/build/build/sections/labeling.tex` (label `thm:labeling`, blob `06859f3057e8bd55ade6900d309a79ee571e3f3c`).
- Source statement: `preprints/Mean-payoff-parity-games-in-quasipolynomial-time-October-5-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `5caefe70b7ab839d5d20ba32aa5084f8999b44c8`).
- Source statement: `preprints/Mean-payoff-parity-games-in-quasipolynomial-time-October-5-2026/build/sections/03-strategies.tex` (label `thm:determinacy`, blob `8c082c20e643093c8f8eed2269b9fd9e011c9a56`).
- Source statement: `preprints/Mean-payoff-parity-games-in-quasipolynomial-time-October-5-2026/build/sections/04-algorithm.tex` (label `thm:labels`, blob `0f8a562c6da09969de0ab7957789e8ad72321cf9`).
- Source statement: `preprints/Deterministic-quasipolynomial-time-mean-payoff-games-September-25-2026/build/source/sections/01-introduction.tex` (label `thm:main`, blob `d96cccadb855aa53f59afef7d6925ed05f40bc6c`).
- Source statement: `preprints/Deterministic-quasipolynomial-time-mean-payoff-games-September-25-2026/build/source/sections/02-boxes.tex` (label `thm:labelling`, blob `163c9c80c571650333054dda32db838460c72c81`).
- Source statement: `preprints/Deterministic-quasipolynomial-time-mean-payoff-games-September-25-2026/build/source/sections/07-values-and-strategies.tex` (label `cor:full-solution`, blob `1a3aa050cf742e8518c19f0a04207f50bff01e95`).
- Source statement: `preprints/Randomized-quasipolynomial-time-mean-payoff-games-September-25-2026/build/source/sections/01-introduction.tex` (label `thm:main`, blob `c2f6fcbc353355f3d2723debf49972803c827738`).
- Source statement: `preprints/Randomized-quasipolynomial-time-mean-payoff-games-September-25-2026/build/source/sections/06-solving.tex` (label `thm:solve-comparisons`, blob `f534c479bf839a79c8128bfb821fdbda66e15520`).
- Source statement: `preprints/Randomized-quasipolynomial-time-mean-payoff-games-September-25-2026/build/source/sections/06-solving.tex` (label `cor:top-success`, blob `f534c479bf839a79c8128bfb821fdbda66e15520`).
- Scope: `lean/docs/104.md` blob `65cebab021a088b1f33434be79a1316be6a4b512`.
- Selected `OAI.TruffetV4Counterexample.finite_execution_not_optimal`: config `lean/ComparatorChallenges/TruffetCounterexample.json` blob `e21e84c674b6ae3bd25a667caf8f13927eb2ec1a`; configured solution `lean/OAI/Optimization/Tropical/TruffetCounterexample.lean` blob `81050a8f502c5f87c1bdf0f50d2a76dedfbff204`; actual declaration `lean/OAI/Optimization/Tropical/TruffetCounterexample.lean` blob `81050a8f502c5f87c1bdf0f50d2a76dedfbff204`. Direct imports inspected: 1.

```lean
theorem finite_execution_not_optimal :
    crossRowRestriction initial ∧
    ForcedSingletonStep initial middle 0 1 ∧
    ForcedSingletonStep middle finalState 1 0 ∧
    (¬ ∃ j, finalState.remaining j) ∧ stop finalState ∧
    feasible initial output ∧ feasible initial better ∧
    output 2 = 0 ∧ better 2 = 0 ∧
    (output 1 : Coeff) = eval (lowerForm initial 0 1) output ∧
    (output 0 : Coeff) = eval (lowerForm middle 1 0) output ∧
    eval initial.cost output = eval finalState.cost output ∧
    eval initial.cost better < eval finalState.cost output
```

- Selected `OAI.randomized_quasipolynomial_mean_payoff`: config `lean/ComparatorChallenges/RandomizedMeanPayoff.json` blob `293f8308c91f1423d36b711d7738262fdb95f89e`; configured solution `lean/OAI/Computability/RandomMean/Main.lean` blob `3a704090bf1117948a4afa153266b55f20b85e13`; actual declaration `lean/OAI/Computability/RandomMean/Main.lean` blob `3a704090bf1117948a4afa153266b55f20b85e13`. Direct imports inspected: 1.

```lean
theorem randomized_quasipolynomial_mean_payoff : MeanPayoff.MainClaim
```


## 133 — The computational complexity of Weisfeiler–Leman refinement

PROPOSITION_LEVEL_ALIGNMENT. Four Sep25 manuscripts. ParityLifts.ParityReductionStatement ∀k≥4 both conventions, choice systems, equal-size graph lifts, order factor bound, both separate and pure-union equivalence iff unsuccessful, fixed-round detection. WLIdentification.dimensionLanguage explicit nonempty graph and canonical binary k, WLdim≤k, EXPTIMEComplete. VariableWL.main both WL and SubWL EXPTIME complete. WLTime.unconditional_time_lower_bound located as qualified declaration in Main.lean, MainClaim ∃c>0,k0 ∀fixed k≥k0 both conventions/input classes/model A, Decides implies ∃n0 ∀n≥n0 worstTime≥n^(ck). Distinguish conditional ETH lower bound from unconditional actual target; identification of graph vs equivalence of two graphs different decision problem. Need concrete encodings, choice graph lifts and replacement multiset semantics, lower bound model word-RAM/TM resource and diameter2 restrictions, EXPTIME reductions and output normalization. Identical graph pair always equivalent but graph may not be identified among all others by that dimension. No unary encoding corollary inferred.

- Pinned manuscript: `preprints/Parity-lifts-and-bounded-treewidth-witnesses-for-Weisfeiler-Leman-equivalence-September-25-2026/paper.pdf`, Git blob `294f25fb06e70d7f9b7e32acc12ba8d2049679ec`.
- Pinned manuscript: `preprints/The-complexity-of-identifying-a-graph-by-Weisfeiler-Leman-refinement-September-25-2026/paper.pdf`, Git blob `832aa4b7176b01540e9ff673eb8ebab10ed7c0c2`.
- Pinned manuscript: `preprints/Unconditional-time-lower-bounds-for-Weisfeiler-Leman-equivalence-September-25-2026/paper.pdf`, Git blob `8adc5d566b3c20da980c3b70f2a3055426906ff4`.
- Pinned manuscript: `preprints/Variable-dimension-Weisfeiler-Leman-equivalence-on-general-and-subcubic-graphs-September-25-2026/paper.pdf`, Git blob `f7683bc3f228d3871be2ab5c9fb69bbaa4b1e16e`.
- Source statement: `preprints/Parity-lifts-and-bounded-treewidth-witnesses-for-Weisfeiler-Leman-equivalence-September-25-2026/build/sections/01-introduction.tex` (label `thm:choice-reduction`, blob `b528ab7a91dad33d6ff302c15b24626056829c5e`).
- Source statement: `preprints/Parity-lifts-and-bounded-treewidth-witnesses-for-Weisfeiler-Leman-equivalence-September-25-2026/build/sections/01-introduction.tex` (label `thm:eth`, blob `b528ab7a91dad33d6ff302c15b24626056829c5e`).
- Source statement: `preprints/The-complexity-of-identifying-a-graph-by-Weisfeiler-Leman-refinement-September-25-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `faec75528482c7e78ef18939d552da421dfa0f8d`).
- Source statement: `preprints/The-complexity-of-identifying-a-graph-by-Weisfeiler-Leman-refinement-September-25-2026/build/sections/05-projection.tex` (label `thm:special-twist`, blob `825c5ed2df30bfeab984c3d84b58a931acbf449d`).
- Source statement: `preprints/The-complexity-of-identifying-a-graph-by-Weisfeiler-Leman-refinement-September-25-2026/build/sections/07-identification.tex` (label `cor:unary`, blob `8d3d6da6ed59202d970ee9c13a93233beb22c382`).
- Source statement: `preprints/Unconditional-time-lower-bounds-for-Weisfeiler-Leman-equivalence-September-25-2026/build/main.tex` (label `thm:main`, blob `6b0c8009dd0866de2b40eb61dbae47644ee90f2b`).
- Source statement: `preprints/Unconditional-time-lower-bounds-for-Weisfeiler-Leman-equivalence-September-25-2026/build/sections/02-compression.tex` (label `comp:reduction`, blob `bf83d3a17a656a7b98355cd26aa6eb95a1053110`).
- Source statement: `preprints/Unconditional-time-lower-bounds-for-Weisfeiler-Leman-equivalence-September-25-2026/build/sections/03-circuits.tex` (label `circ:computation`, blob `79b28e0dac8e89dcc73d6b8affe4eb4025fab825`).
- Source statement: `preprints/Variable-dimension-Weisfeiler-Leman-equivalence-on-general-and-subcubic-graphs-September-25-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `66ffd185d36a79e6102511c8931ff52f6d746b07`).
- Source statement: `preprints/Variable-dimension-Weisfeiler-Leman-equivalence-on-general-and-subcubic-graphs-September-25-2026/build/sections/03-computation-images.tex` (label `prop:computation-images`, blob `d01aa201c45838b444efa4af318ea088cc8d93f2`).
- Source statement: `preprints/Variable-dimension-Weisfeiler-Leman-equivalence-on-general-and-subcubic-graphs-September-25-2026/build/sections/06-subcubic-realization.tex` (label `cor:subcubic-game`, blob `83684aba8836214cd25082eb32f0984b8c8a9c4f`).
- Scope: `lean/docs/133.md` blob `bd1d08cc0f4623af1276fbe4588de00ddff81156`.
- Selected `OAI.ParityWL.parity_reduction`: config `lean/ComparatorChallenges/ParityLifts.json` blob `43b61fa49cb141ef49e5cd6172d5a03d8b77a9c7`; configured solution `lean/OAI/Combinatorics/ParityLifts/Main.lean` blob `b199a12418a6f4dd4c658b8fefc06a403d9281dd`; actual declaration `lean/OAI/Combinatorics/ParityLifts/Main.lean` blob `b199a12418a6f4dd4c658b8fefc06a403d9281dd`. Direct imports inspected: 1.

```lean
theorem parity_reduction : ParityReductionStatement
```

- Selected `OAI.WLIdentification.main`: config `lean/ComparatorChallenges/WLIdentification.json` blob `c0008253f706cede39936f53b21a992a98ab80d5`; configured solution `lean/OAI/Computability/WLIdentification/Main.lean` blob `d704f56aed13a99407cbb766f2e76bd0241010dd`; actual declaration `lean/OAI/Computability/WLIdentification/Main.lean` blob `d704f56aed13a99407cbb766f2e76bd0241010dd`. Direct imports inspected: 1.

```lean
theorem main : EXPTIMEComplete dimensionLanguage
```

- Selected `OAI.WLTime.unconditional_time_lower_bound`: config `lean/ComparatorChallenges/WeisfeilerLeman.json` blob `5e52feda9f499f0c3b3c462c845d4e8e1e897f7e`; configured solution `lean/OAI/Computability/WeisfeilerLeman/Main.lean` blob `c34463d137ca2913e7af29d80d365c9c88936e1b`; actual declaration `lean/OAI/Computability/WeisfeilerLeman/Main.lean` blob `c34463d137ca2913e7af29d80d365c9c88936e1b`. Direct imports inspected: 1.

```lean
theorem WLTime.unconditional_time_lower_bound : WLTime.MainClaim
```

- Selected `OAI.VariableWL.main`: config `lean/ComparatorChallenges/VariableWL.json` blob `950e87ae11edcfbceb2d8cfcf4fa8e6c3e187b0b`; configured solution `lean/OAI/Combinatorics/VariableWL/Completeness.lean` blob `c9f78446e0227ee2f69a0c65489558439a12becf`; actual declaration `lean/OAI/Combinatorics/VariableWL/Completeness.lean` blob `c9f78446e0227ee2f69a0c65489558439a12becf`. Direct imports inspected: 1.

```lean
theorem main : EXPTIMEComplete WL ∧ EXPTIMEComplete SubWL
```


## 138 — Subset Sum in $`O(2^{0.49n})`$ time

UNFORMALIZED. Oct4 one uniform randomized classical word-RAM Subset Sum decider all n≥2 inputs, every path halts, success≥2/3, for each fixed bit length exponent c and b≤n^c eventual all-path cost C_c 2^(0.49n), program independent c. Sep26 one-sided-error randomized algorithm never false YES, success≥2/3 on YES, time A_c n^k_c 2^(n/2), writable words A_c(n+b+2)^15 2^(0.199n). Example [2,5] target7 yes; target4 no; modular equality does not imply exact equality. Meet-in-middle 2^(n/2) time does not attain 0.49 exponent. Time bound not memory bound, two-sided not one-sided error. No numbered scope/direct source-path match for either; missing word-RAM cost and actual uniform algorithms.

- Pinned manuscript: `preprints/Subset-Sum-in-Time-2-power-0-49n-October-4-2026/subset-sum.pdf`, Git blob `9e5e9c5ce69013c7c3daa276bdda8fc41d639fd6`.
- Pinned manuscript: `preprints/A-Low-Space-Algorithm-for-Worst-Case-Subset-Sum-September-26-2026/paper.pdf`, Git blob `e5d71ba00c076ce8a470a74db07279f603104f4e`.
- Source statement: `preprints/Subset-Sum-in-Time-2-power-0-49n-October-4-2026/build/sections/introduction.tex` (label `thm:main`, blob `052634c7597641f4d0bba6d09413ffe3c7c99b8d`).
- Source statement: `preprints/Subset-Sum-in-Time-2-power-0-49n-October-4-2026/build/sections/aliases.tex` (label `thm:aliases`, blob `7926a962f4881c148daf2f86bc01c2ffffc147bb`).
- Source statement: `preprints/Subset-Sum-in-Time-2-power-0-49n-October-4-2026/build/sections/checksum.tex` (label `thm:checksum`, blob `54d5006b574d2d42ab9584e78ed8d0001dbee418`).
- Source statement: `preprints/A-Low-Space-Algorithm-for-Worst-Case-Subset-Sum-September-26-2026/build/introduction.tex` (label `thm:main`, blob `b40bf9c43f7d8e6ee7596a54ef0d03e0bfc10e94`).
- Source statement: `preprints/A-Low-Space-Algorithm-for-Worst-Case-Subset-Sum-September-26-2026/build/introduction.tex` (label `cor:target`, blob `b40bf9c43f7d8e6ee7596a54ef0d03e0bfc10e94`).
- Source statement: `preprints/A-Low-Space-Algorithm-for-Worst-Case-Subset-Sum-September-26-2026/build/separators.tex` (label `cor:separator-reuse`, blob `cc311dd89785f7e5626893a958c7f630246be6a4`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 162 — Counterexamples to Ryser’s covering conjecture

PROPOSITION_LEVEL_ALIGNMENT. Sep27 balanced prime orders q sufficiently large, intersecting (q+1)-partite uniform hypergraph with each part q+1, nonisolated vertices, cover number q+1. BalancedCounterexample q uses PartiteHypergraph(q+1)(q+1), Intersecting, Nonisolated, HasCoverNumber. Sep23 odd-degree powers of every sufficiently large prime p=2 mod3, eventual every odd degree≥3. Actual exists_prime_eventually_counterexampleRank one prime and prime degree narrower; RyserOdd.eventualOddFailures_and_infinite explicit all large qualifying primes and all sufficiently large odd degrees, matching strengthened scope; ExplicitFailureAt includes matching1, cover rank and strict violation. Need exact partite encoding, covers and finite cardinal min/max, existence of nonempty parts and edge coverage, no assumption balanced for prime-power second theorem. One edge meeting r parts has matching1 but cover1, not counterexample for r≥2. Any whole part covers every edge, so balanced size r establishes upper bound r, lower bound needs proof. No implication for all small ranks.

- Pinned manuscript: `preprints/Balanced-Counterexamples-to-Rysers-Conjecture-at-Prime-Orders-September-27-2026/paper.pdf`, Git blob `1b1c13f116f464a57298370143df96bd2bf5bb41`.
- Pinned manuscript: `preprints/A-Counterexample-to-Rysers-Covering-Conjecture-September-23-2026/paper.pdf`, Git blob `935dabdbcd5362c9ca4c449535760c302d315a9c`.
- Source statement: `preprints/Balanced-Counterexamples-to-Rysers-Conjecture-at-Prime-Orders-September-27-2026/build/paper.tex` (label `thm:main`, blob `93b277615495c01754b4575b045cba89a95f82a1`).
- Source statement: `preprints/Balanced-Counterexamples-to-Rysers-Conjecture-at-Prime-Orders-September-27-2026/build/deletion.tex` (label `thm:deletion`, blob `e1fbaba7646b1fb908c09f6d55fe3d73b2935e1c`).
- Source statement: `preprints/Balanced-Counterexamples-to-Rysers-Conjecture-at-Prime-Orders-September-27-2026/build/deletion.tex` (label `cor:core-pencil`, blob `e1fbaba7646b1fb908c09f6d55fe3d73b2935e1c`).
- Source statement: `preprints/A-Counterexample-to-Rysers-Covering-Conjecture-September-23-2026/build/paper.tex` (label `thm:main`, blob `141ed64572de469c899d6d12d21790ee066128fa`).
- Source statement: `preprints/A-Counterexample-to-Rysers-Covering-Conjecture-September-23-2026/build/incidence.tex` (label `thm:incidence`, blob `085724f311bcda6ddd4c110201fb61f2499b8b9b`).
- Source statement: `preprints/A-Counterexample-to-Rysers-Covering-Conjecture-September-23-2026/build/paper.tex` (label `cor:tree-cover`, blob `141ed64572de469c899d6d12d21790ee066128fa`).
- Scope: `lean/docs/162.md` blob `598ccda6d875af9faf2e568589d074a00960b683`.
- Selected `OAI.Balanced.main_result`: config `lean/ComparatorChallenges/BalancedRyser.json` blob `5f4f500a43b5253b5e05221929b9c82f1f33f6fd`; configured solution `lean/OAI/Combinatorics/BalancedRyser/Main.lean` blob `39887116b60e29a001721da14dcc185b340bda1e`; actual declaration `lean/OAI/Combinatorics/BalancedRyser/Results.lean` blob `0584f9f1db81b0a6601023569394a8ad23d34be1`. Direct imports inspected: 337.

```lean
theorem main_result : MainResult
```

- Selected `OAI.RyserCoveringCounterexample.exists_prime_eventually_counterexampleRank`: config `lean/ComparatorChallenges/RyserCovering.json` blob `e35a0eb6789730d6cf32828f48c4cdf7371e9f76`; configured solution `lean/OAI/Combinatorics/Ryser/Construction/Main.lean` blob `20f5b060cf3cec3ffcd2086395ded1abcc5303be`; actual declaration `lean/OAI/Combinatorics/Ryser/Construction/Main.lean` blob `20f5b060cf3cec3ffcd2086395ded1abcc5303be`. Direct imports inspected: 4.

```lean
theorem exists_prime_eventually_counterexampleRank :
    ∃ p : ℕ, p.Prime ∧ 5 < p ∧ p % 3 = 2 ∧
      ∃ N : ℕ, ∀ n : ℕ, N ≤ n → n.Prime → 2 < n →
        CounterexampleRank (p ^ n + 1)
```

- Selected `OAI.RyserOdd.eventualOddFailures_and_infinite`: config `lean/ComparatorChallenges/RyserOddExtensions.json` blob `89d0069c0e2bd85ea4f4efdd6f5ac2f211054f0d`; configured solution `lean/OAI/Combinatorics/Ryser/OddExtensions.lean` blob `3ab8a3a9bc6270a76acd4c4edf9af8a98ef5d00d`; actual declaration `lean/OAI/Combinatorics/Ryser/OddExtensions.lean` blob `3ab8a3a9bc6270a76acd4c4edf9af8a98ef5d00d`. Direct imports inspected: 4.

```lean
theorem eventualOddFailures_and_infinite :
    (∃ primeThreshold : ℕ, ∀ prime : ℕ, primeThreshold ≤ prime →
      prime.Prime → prime % 3 = 2 →
      ∃ degreeThreshold : ℕ, 3 ≤ degreeThreshold ∧
        ∀ degree : ℕ, degreeThreshold ≤ degree → Odd degree →
          Specification.ExplicitFailureAt (prime ^ degree + 1)) ∧
    Set.Infinite {rank : ℕ | Specification.ExplicitFailureAt rank}
```


## 203 — Donovan's conjecture over fields and complete mixed-characteristic DVRs

UNFORMALIZED. Sep24 fix prime p, algebraically closed field K of char p and bound M on defect group orders, finitely many K-linear Morita classes of all finite group blocks. Title narrower than displayed arbitrary algebraically closed K. Sep25 integral version over complete Witt DVR W(algebraic closure F_p), finite O-linear Morita classes. Reduction modulo p need not identify integral lifts; Morita equivalence is stronger than equal number of simple modules. For trivial group block is coefficient ring, one class, does not prove all finite groups. Missing block idempotents, defect, module-category equivalence and integral lifts; neither source directly mapped.

- Pinned manuscript: `preprints/Donovans-Conjecture-over-Algebraic-Closures-of-Prime-Fields-September-24-2026/main.pdf`, Git blob `713c07d1ad9d2352dd2f8af66cd75238b368e46c`.
- Pinned manuscript: `preprints/Integral-Donovan-Finiteness-over-Witt-Vectors-September-25-2026/main.pdf`, Git blob `93730a3fe76b83aad0d1cc8d374549cb14395507`.
- Source statement: `preprints/Donovans-Conjecture-over-Algebraic-Closures-of-Prime-Fields-September-24-2026/build/sections/00_introduction.tex` (label `thm:donovan`, blob `bf06c98a70ac6367df589e6438691556b4ac0f7c`).
- Source statement: `preprints/Donovans-Conjecture-over-Algebraic-Closures-of-Prime-Fields-September-24-2026/build/sections/02_geometry.tex` (label `thm:geometric-cartan`, blob `a00fbca6d6af0aa6b1eb5675ef9e12562341319f`).
- Source statement: `preprints/Donovans-Conjecture-over-Algebraic-Closures-of-Prime-Fields-September-24-2026/build/sections/03_families.tex` (label `thm:quasisimple-cartan`, blob `5525761100c6c44baa2629d6af7fc209b565a192`).
- Source statement: `preprints/Integral-Donovan-Finiteness-over-Witt-Vectors-September-25-2026/build/sections/01_introduction.tex` (label `thm:main`, blob `13f55e0a93fe77423fd861472f49ac17f7a6138f`).
- Source statement: `preprints/Integral-Donovan-Finiteness-over-Witt-Vectors-September-25-2026/build/sections/01_introduction.tex` (label `cor:complete-dvr`, blob `13f55e0a93fe77423fd861472f49ac17f7a6138f`).
- Source statement: `preprints/Integral-Donovan-Finiteness-over-Witt-Vectors-September-25-2026/build/sections/03_rigidity.tex` (label `thm:gradings`, blob `911d9fe196a3f639fa0a28be3f611c577163f353`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 211 — The geometric phase diagram, diffusion, and spectra of random planar maps

ASSUMPTION_GAP. Seven manuscripts. Sep24 q>4 FK maps rescaled c(q)n^(-1/2) GHP law→Brownian CRT. Actual FKCRT.MainStatement all q>4 ∃c>0, independent three Brownian motions on arbitrary probability space, tests IsGHPTest, finiteExpectation at c/sqrt(n+1) and brownianExpectation. Need exact finite FK law, metric-measure quotient/test class and Brownian excursion construction; n+1 index shift immaterial only if matching enumeration. Other Sep24 q∈(0,4) and spanning-tree LQG GHP, subcritical canonical embedding joint area/distance graph/loops, q=4 critical area-marked sphere plus joint metric/loops; Oct5 conditional FK-Ising walk limit assuming geometry, linear clock for tree-weighted maps with conditional path laws, joint spectral convergence eigenvalues/heat trace and compact resolvent. q>4 CRT statement does not cover q=4 or q<4; GHP marginal cannot determine walk time normalization or spectra, even multiplying a generator by 2 leaves metric space and measure fixed but changes clock and eigenvalues. Need separate conformal, process and energy-form models. No general joint convergence inferred.

- Pinned manuscript: `preprints/Random-Walks-on-Critical-FK-Ising-Maps-and-Liouville-Brownian-Motion-October-5-2026/fk-ising-walk-limit.pdf`, Git blob `17532cbcdcd0c181cff5f0a4f1392dbd80c9b9ec`.
- Pinned manuscript: `preprints/Spectral-convergence-for-critical-FK-Ising-planar-maps-October-5-2026/spectral-convergence-critical-fk-ising-planar-maps.pdf`, Git blob `6928f01cf4a1bc72b8e23c51562350c0d53850f4`.
- Pinned manuscript: `preprints/A-Linear-Clock-for-Random-Walk-on-Tree-Weighted-Planar-Maps-October-5-2026/linear-clock-random-walk-tree-weighted-planar-maps.pdf`, Git blob `44a8214a59703bddee3044ab3ef56901a888b646`.
- Pinned manuscript: `preprints/Canonical-conformal-limits-of-subcritical-FK-planar-maps-September-24-2026/main.pdf`, Git blob `574fc8d76c5cb0548465e704a7837a6d08a3d4be`.
- Pinned manuscript: `preprints/The-critical-Liouville-quantum-sphere-and-geometric-limits-of-FK-maps-at-q-equals-4-September-24-2026/main.pdf`, Git blob `d5fbe64dae7061badda03f7538d62ddcbada7db2`.
- Pinned manuscript: `preprints/Metric-measure-limits-of-subcritical-FK-and-spanning-tree-planar-maps-September-24-2026/main.pdf`, Git blob `f78a0b9d6c7b567d41f6cea0ad9e7c8c3c7ef7b1`.
- Pinned manuscript: `preprints/Brownian-continuum-random-tree-limits-of-finite-Fortuin-Kasteleyn-maps-above-four-September-24-2026/main.pdf`, Git blob `6dd2ad7c395e02e80b81e859d59f9328e0047197`.
- Source statement: `preprints/Random-Walks-on-Critical-FK-Ising-Maps-and-Liouville-Brownian-Motion-October-5-2026/build/sections/introduction.tex` (label `thm:main`, blob `b5bd2938f4aa46b37e941bdc4617eb51b612b1c0`).
- Source statement: `preprints/Spectral-convergence-for-critical-FK-Ising-planar-maps-October-5-2026/build/tex/01-introduction.tex` (label `thm:main`, blob `18aaa6bbdeeace13775900a36eb03e9bb900e90e`).
- Source statement: `preprints/Spectral-convergence-for-critical-FK-Ising-planar-maps-October-5-2026/build/tex/04-network.tex` (label `thm:network-bounds`, blob `6b69c80ec75b5dae690cc3cb5b61043ac1f945c7`).
- Source statement: `preprints/Spectral-convergence-for-critical-FK-Ising-planar-maps-October-5-2026/build/tex/05-compactness.tex` (label `thm:block-approximation`, blob `e6f9b704bfdcf63ae05ebafeebfb0feb9bd0906e`).
- Source statement: `preprints/A-Linear-Clock-for-Random-Walk-on-Tree-Weighted-Planar-Maps-October-5-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `b1ed7b8350412af684ec023fb752a47716345c7a`).
- Source statement: `preprints/A-Linear-Clock-for-Random-Walk-on-Tree-Weighted-Planar-Maps-October-5-2026/build/sections/04-energy.tex` (label `en:variational`, blob `6e0031e25b6fea9ef17432b56cf7e5fee1994aa5`).
- Source statement: `preprints/A-Linear-Clock-for-Random-Walk-on-Tree-Weighted-Planar-Maps-October-5-2026/build/sections/05-sphere.tex` (label `sph:energy`, blob `10840441ecd202474118c36eaaab25ce7d6a3899`).
- Source statement: `preprints/Canonical-conformal-limits-of-subcritical-FK-planar-maps-September-24-2026/build/sections/01-introduction.tex` (label `intro:main`, blob `090a8c94794d59068a51ebe45e73bd106fc5d162`).
- Source statement: `preprints/Canonical-conformal-limits-of-subcritical-FK-planar-maps-September-24-2026/build/sections/01-introduction.tex` (label `intro:intrinsic-input`, blob `090a8c94794d59068a51ebe45e73bd106fc5d162`).
- Source statement: `preprints/Canonical-conformal-limits-of-subcritical-FK-planar-maps-September-24-2026/build/sections/03-encoding.tex` (label `enc:contour-limits`, blob `b41a638bac6d4d733c3703552a590e3780008be4`).
- Source statement: `preprints/The-critical-Liouville-quantum-sphere-and-geometric-limits-of-FK-maps-at-q-equals-4-September-24-2026/build/sections/00-introduction.tex` (label `thm:main`, blob `e06762c99456ea6a6d9e24f2f983f1144366e348`).
- Source statement: `preprints/The-critical-Liouville-quantum-sphere-and-geometric-limits-of-FK-maps-at-q-equals-4-September-24-2026/build/sections/00-introduction.tex` (label `thm:continuum`, blob `e06762c99456ea6a6d9e24f2f983f1144366e348`).
- Source statement: `preprints/The-critical-Liouville-quantum-sphere-and-geometric-limits-of-FK-maps-at-q-equals-4-September-24-2026/build/sections/00-introduction.tex` (label `intro:ghp`, blob `e06762c99456ea6a6d9e24f2f983f1144366e348`).
- Source statement: `preprints/Metric-measure-limits-of-subcritical-FK-and-spanning-tree-planar-maps-September-24-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `e05e8194c9623306356379b0135ab3ce3d1057ac`).
- Source statement: `preprints/Metric-measure-limits-of-subcritical-FK-and-spanning-tree-planar-maps-September-24-2026/build/sections/02-framework.tex` (label `bg:continuum-inputs`, blob `05630967a5ac5c34526c02d5d18de0d94d86529a`).
- Source statement: `preprints/Metric-measure-limits-of-subcritical-FK-and-spanning-tree-planar-maps-September-24-2026/build/sections/02-framework.tex` (label `bg:metric-inputs`, blob `05630967a5ac5c34526c02d5d18de0d94d86529a`).
- Source statement: `preprints/Brownian-continuum-random-tree-limits-of-finite-Fortuin-Kasteleyn-maps-above-four-September-24-2026/build/main.tex` (label `thm:main`, blob `38abb881a5870eee148c38e4cf8271560b9d102d`).
- Source statement: `preprints/Brownian-continuum-random-tree-limits-of-finite-Fortuin-Kasteleyn-maps-above-four-September-24-2026/build/sections/trees.tex` (label `tree:maxdegree`, blob `4c90d76c79f976ce95d83d396b4a19b17680b359`).
- Source statement: `preprints/Brownian-continuum-random-tree-limits-of-finite-Fortuin-Kasteleyn-maps-above-four-September-24-2026/build/sections/trees.tex` (label `tree:paths`, blob `4c90d76c79f976ce95d83d396b4a19b17680b359`).
- Scope: `lean/docs/211.md` blob `b6a3cc8d15093310ffde4c611750d809d866e9cb`.
- Selected `OAI.FKCRT.finite_fk_maps_converge_to_brownian_crt`: config `lean/ComparatorChallenges/FKCRT.json` blob `0a71a9a3b1dafb132b322be22be4c4982fd698cf`; configured solution `lean/OAI/Probability/FKMaps/Convergence.lean` blob `310f82b6367b6366944f43920f461e71f7887a2f`; actual declaration `lean/OAI/Probability/FKMaps/Convergence.lean` blob `310f82b6367b6366944f43920f461e71f7887a2f`. Direct imports inspected: 1.

```lean
theorem finite_fk_maps_converge_to_brownian_crt : MainStatement
```


## 218 — Conformal universality for weakly interacting and random-bond Ising models

ASSUMPTION_GAP. Six manuscripts. Sep23 Buffered comparison theorem finite nearest-neighbor graph conditional likelihood ratio exp(±4 artanh q0), common pins and arbitrary mixtures, plus finite stopping-band resolution. Actual finite_graph_comparison finite graph, disjoint terminal/pin sets, nonnegative normalized mixtures, same ratio bound using qZero. Need finite-graph Gibbs conditional model, terminal selection and comparison q0 bridge; no stopping-band resolution signature. Other Sep23 weak finite-range interactions SLE3 interface limit and bulk correlations with critical temperature/amplitudes; Oct5 two quenched random-bond SLE3 convergence in probability for symmetric two-point/general law, conditional logarithmic relative fluctuations exponent1/4. A finite bound on density ratios does not imply convergence to a particular continuum law (two distinct fixed Bernoulli probabilities have bounded positive density ratio); a quenched limit stronger than annealed statement. Missing scaling, criticality, SLE and fluctuation model, no universality inferred from auxiliary bound.

- Pinned manuscript: `preprints/Quenched-SLE3-limits-for-general-weak-random-bond-Ising-models-October-5-2026/general-weak-random-bond-ising.pdf`, Git blob `eaacb197541b66bac9dfcc28770192fe389e4e30`.
- Pinned manuscript: `preprints/Quenched-SLE3-Universality-for-the-Weak-Random-Bond-Ising-Model-October-5-2026/quenched-sle3-weak-random-bond-ising.pdf`, Git blob `3654986109d06123ba16354d0ce32b039c01fb2c`.
- Pinned manuscript: `preprints/Logarithmic-Relative-Fluctuations-in-the-Weakly-Disordered-Planar-Ising-Model-October-5-2026/critical-relative-second-moment-weak-random-bond-ising.pdf`, Git blob `8390414fc2be617416722d73a57ae1605dc87682`.
- Pinned manuscript: `preprints/Conformal-universality-of-bulk-Ising-correlations-under-weak-interactions-September-23-2026/paper.pdf`, Git blob `d9f3010851ef542a512f78a4bf5f27d6afa78c43`.
- Pinned manuscript: `preprints/SLE3-universality-for-weak-finite-range-Ising-interactions-September-23-2026/paper.pdf`, Git blob `526f3c7f647144e2b889ef625f659441a751e7a3`.
- Pinned manuscript: `preprints/Buffered-comparison-and-stopping-band-resolution-in-critical-Ising-September-23-2026/paper.pdf`, Git blob `2084fd178d4ef21bc0f5a7e060bea2a3292f71ef`.
- Source statement: `preprints/Quenched-SLE3-limits-for-general-weak-random-bond-Ising-models-October-5-2026/build/sections/introduction.tex` (label `thm:main`, blob `291de6c90dca4f253df78744842947994d14b3e2`).
- Source statement: `preprints/Quenched-SLE3-limits-for-general-weak-random-bond-Ising-models-October-5-2026/build/sections/crossings.tex` (label `cor:four-passages`, blob `6424a112e992f50cd1f7a14275581f9d76fda8be`).
- Source statement: `preprints/Quenched-SLE3-Universality-for-the-Weak-Random-Bond-Ising-Model-October-5-2026/build/sections/introduction.tex` (label `thm:main`, blob `3ab00c94a82942dee9c7178f8d0b332b0d1a0a46`).
- Source statement: `preprints/Quenched-SLE3-Universality-for-the-Weak-Random-Bond-Ising-Model-October-5-2026/build/sections/criticality.tex` (label `crit:physical`, blob `6696f28500bb5d687ad736d238884bb8d2740a35`).
- Source statement: `preprints/Quenched-SLE3-Universality-for-the-Weak-Random-Bond-Ising-Model-October-5-2026/build/sections/crossings.tex` (label `cross:four-passages`, blob `399c0caab2ca6adb520330f1fa9103de46e8e239`).
- Source statement: `preprints/Logarithmic-Relative-Fluctuations-in-the-Weakly-Disordered-Planar-Ising-Model-October-5-2026/build/sections/introduction.tex` (label `thm:main`, blob `520288942a19341893d09ae421450e1fb23a9c94`).
- Source statement: `preprints/Logarithmic-Relative-Fluctuations-in-the-Weakly-Disordered-Planar-Ising-Model-October-5-2026/build/sections/blocking.tex` (label `block:diameter`, blob `ce2ae7be6cbe0b4400c488c846a7c37aa3dab841`).
- Source statement: `preprints/Logarithmic-Relative-Fluctuations-in-the-Weakly-Disordered-Planar-Ising-Model-October-5-2026/build/sections/blocking.tex` (label `block:tails`, blob `ce2ae7be6cbe0b4400c488c846a7c37aa3dab841`).
- Source statement: `preprints/Conformal-universality-of-bulk-Ising-correlations-under-weak-interactions-September-23-2026/build/sections/model.tex` (label `model:main`, blob `e950389cba08037e273aeaf41a5ac4474ea235d2`).
- Source statement: `preprints/Conformal-universality-of-bulk-Ising-correlations-under-weak-interactions-September-23-2026/build/sections/inputs.tex` (label `in:patch`, blob `ddff0a0e59652d18403f879f2ff0f473c5b566e2`).
- Source statement: `preprints/Conformal-universality-of-bulk-Ising-correlations-under-weak-interactions-September-23-2026/build/sections/inputs.tex` (label `in:ordered`, blob `ddff0a0e59652d18403f879f2ff0f473c5b566e2`).
- Source statement: `preprints/SLE3-universality-for-weak-finite-range-Ising-interactions-September-23-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `be73ae84c52eca810e2451096ee435170b549e3e`).
- Source statement: `preprints/SLE3-universality-for-weak-finite-range-Ising-interactions-September-23-2026/build/sections/02-pure-inputs.tex` (label `cor:pure-annular`, blob `9257bac935b9c743f106c268b8eca254a8bfbca0`).
- Source statement: `preprints/SLE3-universality-for-weak-finite-range-Ising-interactions-September-23-2026/build/sections/02-pure-inputs.tex` (label `cor:line-prediction`, blob `9257bac935b9c743f106c268b8eca254a8bfbca0`).
- Source statement: `preprints/Buffered-comparison-and-stopping-band-resolution-in-critical-Ising-September-23-2026/build/sections/introduction.tex` (label `in:comparison`, blob `b53b43103eb4d171d0b27caa632849b462ccf1ab`).
- Source statement: `preprints/Buffered-comparison-and-stopping-band-resolution-in-critical-Ising-September-23-2026/build/sections/introduction.tex` (label `in:resolution`, blob `b53b43103eb4d171d0b27caa632849b462ccf1ab`).
- Source statement: `preprints/Buffered-comparison-and-stopping-band-resolution-in-critical-Ising-September-23-2026/build/sections/descriptors.tex` (label `if:band-transfer`, blob `48b04fa897c0367ffc6b6c727847b10fc5e3d764`).
- Scope: `lean/docs/218.md` blob `6feb544826f55a49569828ffe41cbbcc197b97f1`.
- Selected `OAI.BufferedIsing.finite_graph_comparison`: config `lean/ComparatorChallenges/BufferedIsing.json` blob `d13fd8c327fde144903dcb0c76e544495eb55f7a`; configured solution `lean/OAI/Probability/Ising/Main.lean` blob `f102005440ab4657a7e8d78a131e564f1df7e3fe`; actual declaration `lean/OAI/Probability/Ising/Main.lean` blob `f102005440ab4657a7e8d78a131e564f1df7e3fe`. Direct imports inspected: 2.

```lean
theorem finite_graph_comparison {n m : ℕ} (G : FiniteGraph n m)
    (h : Fin n → ℝ) (I J F : Finset (Fin n))
    (hIJ : Disjoint I J) (hIF : Disjoint I F) (hJF : Disjoint J F)
    (i j : KeptVertex F) (hi : i.val ∈ I) (hj : j.val ∈ J)
    (a τ : Spins n) (mix mix' : Spins n → ℝ)
    (hmix : ∀ b, 0 ≤ mix b) (hmix' : ∀ b, 0 ≤ mix' b)
    (hmixsum : ∑ b, mix b = 1) (hmix'sum : ∑ b, mix' b = 1) :
    Real.exp (-4 * Real.artanh (qZero G I J F i j)) ≤
        mixtureProb G h I J F a τ mix / mixtureProb G h I J F a τ mix' ∧
      mixtureProb G h I J F a τ mix / mixtureProb G h I J F a τ mix' ≤
        Real.exp (4 * Real.artanh (qZero G I J F i j))
```


## 222 — Perceptron free energies and microscopic jamming exponents

ASSUMPTION_GAP. Four Sep24 manuscripts. Spherical Gaussian free energy for alpha,beta>0 bounded continuous activation, variational infimum and convergence in expectation/probability. Actual SphericalPerceptronFreeEnergy.main same with Brownian probability model, expectedPressure and patternLaw. Ising random perceptron extends to bounded Borel f, full convergence and finite variational value; selected IsingPerceptron.variationalValue_real_of_continuous only finite value for bounded continuous f. SphericalLinearFieldFormula concerns finite-step monotone dual field and uniform bounded quantile approximation, not full orthogonally invariant-disorder singular-value formula. Negative spherical jamming threshold, ordered microscopic gap/force limits, exponents and universality across coordinate laws unselected. Constant activation f gives deterministic pressure (normalized partition measure convention) proportional to number of patterns; convergence of expected pressure alone does not imply concentration nor microscopic observables. Need exact variational trial and entropy, normalization, disorder and ordered-limit definitions. Do not infer universality across ensembles from Gaussian theorem.

- Pinned manuscript: `preprints/The-free-energy-of-the-Ising-random-perceptron-September-24-2026/The-free-energy-of-the-Ising-random-perceptron-September-24-2026.pdf`, Git blob `8cc77fb88c51e04d82328368112e944183f290a7`.
- Pinned manuscript: `preprints/Microscopic-jamming-in-the-negative-spherical-perceptron-September-24-2026/Microscopic-jamming-in-the-negative-spherical-perceptron-September-24-2026.pdf`, Git blob `7e4391ec89fb9ad4247a52e265fb44f645b3783f`.
- Pinned manuscript: `preprints/The-spherical-perceptron-with-bi-orthogonally-invariant-disorder-September-24-2026/The-spherical-perceptron-with-bi-orthogonally-invariant-disorder-September-24-2026.pdf`, Git blob `cbd3c24b90de62eaf45165a3e45e7a78304bf238`.
- Pinned manuscript: `preprints/The-free-energy-of-the-spherical-random-perceptron-September-24-2026/The-free-energy-of-the-spherical-random-perceptron-September-24-2026.pdf`, Git blob `190e9ca4d8da5a065bfbb8a073a05fb7c037c02e`.
- Source statement: `preprints/The-free-energy-of-the-Ising-random-perceptron-September-24-2026/build/sections/model.tex` (label `thm:main`, blob `bcb7e9f8d704ea2003a4593e7aafb56e08303550`).
- Source statement: `preprints/The-free-energy-of-the-Ising-random-perceptron-September-24-2026/build/sections/arrays.tex` (label `arr:ultrametric`, blob `b393d9a7b5c9e7d7dc0639897cb974849a27693f`).
- Source statement: `preprints/The-free-energy-of-the-Ising-random-perceptron-September-24-2026/build/sections/extensions.tex` (label `ext:integrable`, blob `728f48f7bb3c5ff0aec37d0f913dd686d3b66569`).
- Source statement: `preprints/Microscopic-jamming-in-the-negative-spherical-perceptron-September-24-2026/build/main.tex` (label `thm:main`, blob `16edd8d96c9f36d0d3de584418790ef8b3620f32`).
- Source statement: `preprints/Microscopic-jamming-in-the-negative-spherical-perceptron-September-24-2026/build/main.tex` (label `cor:conc-hinge-stability`, blob `16edd8d96c9f36d0d3de584418790ef8b3620f32`).
- Source statement: `preprints/Microscopic-jamming-in-the-negative-spherical-perceptron-September-24-2026/build/main.tex` (label `cor:conc-convex-loss`, blob `16edd8d96c9f36d0d3de584418790ef8b3620f32`).
- Source statement: `preprints/The-spherical-perceptron-with-bi-orthogonally-invariant-disorder-September-24-2026/build/paper.tex` (label `thm:main`, blob `d3989008b169555d3fd8759be9765d1edbf3b672`).
- Source statement: `preprints/The-spherical-perceptron-with-bi-orthogonally-invariant-disorder-September-24-2026/build/paper.tex` (label `thm:angular`, blob `d3989008b169555d3fd8759be9765d1edbf3b672`).
- Source statement: `preprints/The-spherical-perceptron-with-bi-orthogonally-invariant-disorder-September-24-2026/build/paper.tex` (label `thm:Gaussian`, blob `d3989008b169555d3fd8759be9765d1edbf3b672`).
- Source statement: `preprints/The-free-energy-of-the-spherical-random-perceptron-September-24-2026/build/paper.tex` (label `thm:main`, blob `c11ae02520dc29940bc41028e1ff12f142b044af`).
- Scope: `lean/docs/222.md` blob `e5e3b913b789e243430257f54d9e9c5f6378e1b8`.
- Selected `OAI.IsingPerceptron.variationalValue_real_of_continuous`: config `lean/ComparatorChallenges/IsingFiniteness.json` blob `e92b742c2f00e0287193aedd9f31457706ed6f8c`; configured solution `lean/OAI/Probability/IsingPerceptron/VariationalFiniteness.lean` blob `1a9a8442c4214f42975a38a85f0901573395a6ec`; actual declaration `lean/OAI/Probability/IsingPerceptron/VariationalFiniteness.lean` blob `1a9a8442c4214f42975a38a85f0901573395a6ec`. Direct imports inspected: 2.

```lean
theorem variationalValue_real_of_continuous {α : ℝ} (hα : 0 ≤ α)
    {f : ℝ → ℝ} (hf : Continuous f) (hbounded : ∃ K : ℝ, ∀ x, |f x| ≤ K) :
    ∃ p : ℝ, variationalValue α f = (p : EReal)
```

- Selected `OAI.SphericalPerceptronFreeEnergy.main`: config `lean/ComparatorChallenges/PerceptronFreeEnergy.json` blob `c25886ed2ea74a10813757dc99d38f03cc8a301d`; configured solution `lean/OAI/Probability/Perceptron/Main.lean` blob `1d8114c59ca04ca78a686655d22babf0c94d14b2`; actual declaration `lean/OAI/Probability/Perceptron/Main.lean` blob `1d8114c59ca04ca78a686655d22babf0c94d14b2`. Direct imports inspected: 4.

```lean
theorem main (P : Measure BrownianPath) [IsProbabilityMeasure P]
    (hB : IsBrownianReal brownianEval P)
    (α β : ℝ) (hα : 0 < α) (_hβ : 0 < β) (φ : ℝ →ᵇ ℝ) :
    ∃ p : ℝ, variationalValue P α β φ = (p : EReal) ∧
      Tendsto (fun N : ℕ => expectedPressure α β φ (N + 1)) atTop (𝓝 p) ∧
      ∀ ε : ℝ, 0 < ε →
        Tendsto (fun N : ℕ => patternLaw α (N + 1)
          {g | ε < |pressure α β φ (N + 1) g - p|}) atTop (𝓝 0)
```

- Selected `OAI.SphericalPerceptron.spherical_linear_field_formula`: config `lean/ComparatorChallenges/SphericalField.json` blob `338e7b17f345c68ac6dedf9f31dc35d8da995b01`; configured solution `lean/OAI/Probability/SphericalField/Main.lean` blob `fe2f41ed61aa3ef1f90d3a923169d22bbf87e1ea`; actual declaration `lean/OAI/Probability/SphericalField/Main.lean` blob `fe2f41ed61aa3ef1f90d3a923169d22bbf87e1ea`. Direct imports inspected: 15.

```lean
theorem spherical_linear_field_formula : SphericalLinearFieldFormula
```


## 235 — Limiting random SAT thresholds, sharp variance and computability

ASSUMPTION_GAP. Four source editions. FixedClauseThreshold.HasLimitingThreshold all fixed k≥3, α>0 finite real, independent proper clauses with floor(cn), limits 1 below and0 above, no threshold equality assertion. SATComputability.MainStatement same k=3 and single partial-recursive code total rational approximants error≤2^(-r), no runtime bound. SATVariance.variance_main H and truncated T_B upper C n ell(k,n), lower cn eventually, T_B lower B>U_k; Model ell=log(e n) for k=3 else1. sharpness includes block-kill/lifetime exponents and asymptotically sharp gap. Oct5 linear Var(H_n)≤Cn for k=3 is not expressed by selected upper Cn log(en). Sequence n log n obeys weaker upper and linear lower but not linear upper; for k≥4 selected bound already linear. Need proper signed distinct-variable clause law, hitting time and variance integrability, partial recursive computation equivalence. No algorithmic SAT decision bound from computability of threshold.

- Pinned manuscript: `preprints/A-Limiting-Satisfiability-Threshold-for-Every-Fixed-Clause-Size-September-25-2026/article.pdf`, Git blob `031aaa48e475c42928f71cbbf3dd1e611bb20d50`.
- Pinned manuscript: `preprints/Linear-Variance-of-the-Random-3-SAT-Hitting-Time-October-5-2026/linear-variance-of-the-random-3-sat-hitting-time.pdf`, Git blob `f287f3015dfbe1fd3f2d1dfba81b99c98997aa44`.
- Pinned manuscript: `preprints/Variance-of-the-Random-k-SAT-Hitting-Time-September-27-2026/article.pdf`, Git blob `5defebcb2ffa5a0dc389c55e61d2118963585cd1`.
- Pinned manuscript: `preprints/Computing-the-Random-3-SAT-Threshold-September-27-2026/article.pdf`, Git blob `68db5294b2b32b3cafda90443311d881fa2d95d1`.
- Source statement: `preprints/A-Limiting-Satisfiability-Threshold-for-Every-Fixed-Clause-Size-September-25-2026/build/source/sections/introduction.tex` (label `thm:main`, blob `3242f011a4513e5e1dac217733af1279270a3228`).
- Source statement: `preprints/A-Limiting-Satisfiability-Threshold-for-Every-Fixed-Clause-Size-September-25-2026/build/source/sections/convergence.tex` (label `thm:concentration-to-convergence`, blob `d174e828fd0d10f31896f27ef983ba8dd2ccdf16`).
- Source statement: `preprints/Linear-Variance-of-the-Random-3-SAT-Hitting-Time-October-5-2026/build/source/main.tex` (label `thm:main`, blob `eb0b6e2a506d84638e02224c8e41414cdc020713`).
- Source statement: `preprints/Linear-Variance-of-the-Random-3-SAT-Hitting-Time-October-5-2026/build/source/main.tex` (label `cor:duration`, blob `eb0b6e2a506d84638e02224c8e41414cdc020713`).
- Source statement: `preprints/Linear-Variance-of-the-Random-3-SAT-Hitting-Time-October-5-2026/build/source/main.tex` (label `thm:wilson`, blob `eb0b6e2a506d84638e02224c8e41414cdc020713`).
- Source statement: `preprints/Variance-of-the-Random-k-SAT-Hitting-Time-September-27-2026/build/source/sections/introduction.tex` (label `thm:variance`, blob `3ccd464692c9a815f254e0b59354443d2f472e4f`).
- Source statement: `preprints/Variance-of-the-Random-k-SAT-Hitting-Time-September-27-2026/build/source/sections/appendix-c.tex` (label `thm:prefix-variance`, blob `280745d00955cbb778f410fc9bb9514db45620ba`).
- Source statement: `preprints/Variance-of-the-Random-k-SAT-Hitting-Time-September-27-2026/build/source/sections/appendix-c.tex` (label `cor:prefix-consequences`, blob `280745d00955cbb778f410fc9bb9514db45620ba`).
- Source statement: `preprints/Computing-the-Random-3-SAT-Threshold-September-27-2026/build/sections/introduction.tex` (label `thm:main`, blob `12ca1e984e69c16200889acf8b0633b228e15a06`).
- Source statement: `preprints/Computing-the-Random-3-SAT-Threshold-September-27-2026/build/sections/closure.tex` (label `cc:complete`, blob `e9ae2c60c0cd0a6b63e5636b5813f15c84f2ca8f`).
- Source statement: `preprints/Computing-the-Random-3-SAT-Threshold-September-27-2026/build/sections/probability.tex` (label `cp:threshold`, blob `146da76420f840c5945f35a037d6dffd0bb7366c`).
- Scope: `lean/docs/235.md` blob `5974e018344467e649fc50dc4f46e06703b2c6b3`.
- Selected `OAI.FixedClauseThreshold.main`: config `lean/ComparatorChallenges/FixedClauseThreshold.json` blob `7897da92a1789760b0fb3759b095f61a9a95a686`; configured solution `lean/OAI/Probability/RandomSAT/Main.lean` blob `30540d9a10c1d86955b05f15e1fc2c2920b37176`; actual declaration `lean/OAI/Probability/RandomSAT/Main.lean` blob `30540d9a10c1d86955b05f15e1fc2c2920b37176`. Direct imports inspected: 1.

```lean
theorem main (k : ℕ) (hk : 3 ≤ k) : HasLimitingThreshold k
```

- Selected `OAI.RandomKSAT.sharpness`: config `lean/ComparatorChallenges/SATSharpness.json` blob `af9e8972a1696b8180f0175384799cb40605d3dd`; configured solution `lean/OAI/Probability/SATVariance/Sharpness.lean` blob `5781bfeb6607e57757bace59a569484775f4fb58`; actual declaration `lean/OAI/Probability/SATVariance/Sharpness.lean` blob `5781bfeb6607e57757bace59a569484775f4fb58`. Direct imports inspected: 1.

```lean
theorem sharpness (k : ℕ) (hk : 3 ≤ k) :
    (∀ γ D A : ℝ, γ < (k : ℝ) / ((k-1 : ℕ) : ℝ) → 0 < D → 0 < A →
      ∀ N : ℕ, ∃ u : ℕ, N ≤ u ∧ k ≤ u ∧ ∃ S : Finset (Assignment u),
        S.Nonempty ∧ A * (u : ℝ) ^ (-((k-1 : ℕ) : ℝ)) ≤ blockKill u (k-1) S 1 ∧
        D * (blockKill u (k-1) S 1) ^ (-γ) < lifetime u k S) ∧
    (∃ u : ℕ → ℕ, ∃ S : ∀ g, Finset (Assignment (u g)),
      (∀ g, 2 ≤ g → k ≤ u g ∧ (S g).Nonempty) ∧
      Asymptotics.IsEquivalent Filter.atTop
        (fun g => blockKill (u g) (k-1) (S g) 1 - blockKill (u g) k (S g) g)
        (fun g => ((2 : ℝ)^k)⁻¹ * (g : ℝ)^(-((k-1 : ℕ) : ℝ)))) ∧
    (¬ ∃ e : ℕ → ℝ,
      Asymptotics.IsLittleO Filter.atTop e (fun g => (g : ℝ)^(-((k-1 : ℕ) : ℝ))) ∧
      ∀ u, k ≤ u → ∀ S : Finset (Assignment u), S.Nonempty → ∀ g, 2 ≤ g →
        blockKill u (k-1) S 1 - e g ≤ blockKill u k S g)
```

- Selected `OAI.RandomKSAT.variance_main`: config `lean/ComparatorChallenges/SATVariance.json` blob `a59131c3efb38968d4e9c94c4bf34fc2ea974244`; configured solution `lean/OAI/Probability/SATVariance/Main.lean` blob `7a4532a058a40fb9581ba64bb218e76d24c8e36b`; actual declaration `lean/OAI/Probability/SATVariance/Main.lean` blob `7a4532a058a40fb9581ba64bb218e76d24c8e36b`. Direct imports inspected: 3.

```lean
theorem variance_main (k : ℕ) (hk : 3 ≤ k) :
    (∃ C : ℝ, 0 ≤ C ∧ ∀ n : ℕ, k ≤ n →
      variance (H : Stream n k → ℝ) (streamLaw n k) ≤ C * n * ell k n) ∧
    (∀ B : ℝ, 0 < B → ∃ C : ℝ, 0 ≤ C ∧ ∀ n : ℕ, k ≤ n →
      variance (T B : Stream n k → ℝ) (streamLaw n k) ≤ C * n * ell k n) ∧
    (∃ c : ℝ, 0 < c ∧
      (∃ N : ℕ, ∀ n : ℕ, N ≤ n → k ≤ n →
        c * n ≤ variance (H : Stream n k → ℝ) (streamLaw n k)) ∧
      (∀ B : ℝ, U k < B → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → k ≤ n →
        c * n ≤ variance (T B : Stream n k → ℝ) (streamLaw n k)))
```

- Selected `OAI.FixedClauseThreshold.Computability.main`: config `lean/ComparatorChallenges/SATComputability.json` blob `4a92f97765737cd809d7c951fe3f6098ebcbbd7e`; configured solution `lean/OAI/Probability/SATComputability/Main.lean` blob `12611645c42456aa9bddacc38b9cd017ff95e3d6`; actual declaration `lean/OAI/Probability/SATComputability/Main.lean` blob `12611645c42456aa9bddacc38b9cd017ff95e3d6`. Direct imports inspected: 4.

```lean
theorem main : MainStatement
```


## 243 — Separating choiceless counting from polynomial time and witnessed choice

PROPOSITION_LEVEL_ALIGNMENT. Sep23 separation for fixed eight binary relation vocabulary query Q, isomorphism-invariant, ordinary deterministic polynomial-time and not definable in full CPT with counting/unbounded finite rank. Actual CPTSeparation.main all finite type inputs S.Iso T implies query equivalence, OrdinaryPolynomialTime and not FullCPT.EvaluationDefinable. Sep24 witnessed symmetric choice single occurrence, fixed polynomial budget, Boolean all finite structures, no CPT sentence same true models. Actual BGS.MainStatement exists Sentence wscCount1, BooleanOnAllInputs and all CPT sentences unequal TrueModels. Need precise vocabulary/encoding, explicit query construction, evaluation and polynomial bounds, full hereditarily finite semantics and witnessed automorphism group choices. Ordinary polynomial-time on externally ordered encodings does not yield choiceless definability; arbitrary choice of a vertex is not invariant unless witness handles symmetry. One-vertex structure trivial symmetry not enough for separation. No general complexity-class collapse inferred.

- Pinned manuscript: `preprints/Choiceless-polynomial-time-with-counting-does-not-capture-polynomial-time-September-23-2026/paper.pdf`, Git blob `7eb0bb3df2e91b02cae7fa8b97d994bbd325938b`.
- Pinned manuscript: `preprints/Witnessed-symmetric-choice-is-strictly-stronger-than-choiceless-polynomial-time-with-counting-September-24-2026/paper.pdf`, Git blob `d524f1840d76600c6b9e2a339f6b7e90e5809790`.
- Source statement: `preprints/Choiceless-polynomial-time-with-counting-does-not-capture-polynomial-time-September-23-2026/build/sections/00-introduction.tex` (label `thm:main`, blob `dce1925dfa627c6eacd46c54b1f11d8d4de4f56b`).
- Source statement: `preprints/Choiceless-polynomial-time-with-counting-does-not-capture-polynomial-time-September-23-2026/build/sections/00-introduction.tex` (label `cor:linear-algebraic-logics`, blob `dce1925dfa627c6eacd46c54b1f11d8d4de4f56b`).
- Source statement: `preprints/Choiceless-polynomial-time-with-counting-does-not-capture-polynomial-time-September-23-2026/build/sections/03-support.tex` (label `cor:transitive-support`, blob `b3d1b6f21122961d8df5873ca619bbca502639de`).
- Source statement: `preprints/Witnessed-symmetric-choice-is-strictly-stronger-than-choiceless-polynomial-time-with-counting-September-24-2026/build/sections/00-introduction.tex` (label `thm:main`, blob `1a9d54a1ec1cc1bdb4465cfd83159f6364598095`).
- Source statement: `preprints/Witnessed-symmetric-choice-is-strictly-stronger-than-choiceless-polynomial-time-with-counting-September-24-2026/build/sections/04-grid-behavior.tex` (label `grid:separation`, blob `331c0f4e81b562e94fd01e4ac384e30602aa1d88`).
- Source statement: `preprints/Witnessed-symmetric-choice-is-strictly-stronger-than-choiceless-polynomial-time-with-counting-September-24-2026/build/sections/05-support.tex` (label `sup:hereditary`, blob `85cc0959f7f278d1d7632dfecd3e366f14d4f85c`).
- Scope: `lean/docs/243.md` blob `107bc77eda4fa98af2252539cd189a621188001b`.
- Selected `OAI.CPTSeparation.main`: config `lean/ComparatorChallenges/ChoicelessPolynomialTime.json` blob `5bbf4246a23d110ce1783708e6cf32431db3ff94`; configured solution `lean/OAI/ModelTheory/Choiceless/Separation.lean` blob `f286a0e8c78aed6717e3f82df085cada632c6868`; actual declaration `lean/OAI/ModelTheory/Choiceless/Separation.lean` blob `f286a0e8c78aed6717e3f82df085cada632c6868`. Direct imports inspected: 1.

```lean
theorem main :
    (∀ (A B : Type) [Fintype A] [Fintype B] (S : Input A) (T : Input B),
      S.Iso T → (S.query ↔ T.query)) ∧
    OrdinaryPolynomialTime ∧
    ¬ FullCPT.EvaluationDefinable (fun {_} [_] I => I.query)
```

- Selected `OAI.WitnessedChoice.main`: config `lean/ComparatorChallenges/WitnessedChoice.json` blob `1b08416ca1e343a3dad84e8415fe9225fd3ccd2f`; configured solution `lean/OAI/Computability/WitnessedChoice/Main.lean` blob `2134c38e29ed9adb78a4b51c8ded2ddba055e85c`; actual declaration `lean/OAI/Computability/WitnessedChoice/Main.lean` blob `2134c38e29ed9adb78a4b51c8ded2ddba055e85c`. Direct imports inspected: 1.

```lean
theorem main : BGS.MainStatement
```


## 260 — Spacetime Penrose inequalities: enclosing area, charge, rotation, and anti-de Sitter extensions

ASSUMPTION_GAP. Thirteen source editions. Selected area_controlled_end_replacement is CKS three-dimensional source data g,K with DEC, complete compact boundary, timelike Bondi charge; produces rest-frame chart, errors→0 and large-radius replacements preserving interior data and DEC, lower metric comparison and area control. Schwarzschild equality examples parameter m>0 only. Other claims include all-dimension asymptotically flat enclosing-area Penrose bound m≥(A_min/omega)^((n−2)/(n−1))/2, weaker-decay n=3,4, original-data rigidity, boundary graph deformation and minimizing-frontier conformal flow; charge and connected horizon rigidity, conditional charged reduction n≥4, Kerr–Newman axisymmetric inequality with conditions and electromagnetic-tail counterexamples, maximal/nonmaximal AH mass≥(r_A+r_A³)/2 and local TT-seed perturbation. Distinct asymptotics, dimensions, charges and assumptions must not be collapsed into CKS replacement. Even exact Schwarzschild horizon A=16pi m² gives equality in n=3 uncharged case, not inequality on arbitrary data or its converse. AH expression includes r_A³ term, not flat bound. End replacement does not itself assert global Penrose inequality or rigidity. Need exact ADM/Bondi/AH mass, enclosing area, horizon, DEC and spacelike embedding bridges. No contradictory verdict across different electrovacuum hypotheses.

- Pinned manuscript: `preprints/The-spacetime-Penrose-inequality-with-charge-and-original-data-rigidity-October-5-2026/paper.pdf`, Git blob `032f17301779dc26bf25dfa65540b2c4e5282b94`.
- Pinned manuscript: `preprints/A-Charged-Reduction-of-the-Spacetime-Penrose-Inequality-in-Spatial-Dimensions-at-Least-Four-October-5-2026/paper.pdf`, Git blob `badb83078b9cfd75f96ba51bb58bc07e4f5f6d4b`.
- Pinned manuscript: `preprints/Spacetime-Penrose-inequalities-enclosing-area-charge-and-rigidity-October-5-2026/paper.pdf`, Git blob `3007ca7006488910aba09ff88b3221cd8abb24f5`.
- Pinned manuscript: `preprints/The-Kerr-Newman-Penrose-Inequality-for-Axisymmetric-Electrovacuum-Exteriors-October-5-2026/paper.pdf`, Git blob `5da586f96fe1256453b43bc62e7778eb129c3764`.
- Pinned manuscript: `preprints/Electromagnetic-tails-and-the-Kerr-Newman-Penrose-inequality-October-5-2026/paper.pdf`, Git blob `6880f1e5e6fd7fcc2d7f6110ea95f02caed1572b`.
- Pinned manuscript: `preprints/The-nonmaximal-anti-de-Sitter-Penrose-Inequality-and-original-data-rigidity-October-5-2026/paper.pdf`, Git blob `e0bee6036df187ca18832090d21c6ac5ca79dc8f`.
- Pinned manuscript: `preprints/The-Penrose-inequality-for-maximal-asymptotically-hyperbolic-initial-data-October-5-2026/paper.pdf`, Git blob `8213da515428c70d52e85669623595196e8f4c88`.
- Pinned manuscript: `preprints/A-local-Penrose-inequality-for-conformal-perturbations-of-Schwarzschild-anti-de-Sitter-data-October-5-2026/paper.pdf`, Git blob `d392c852f383a8a6f2cd7c63e1c5c321f31afc0e`.
- Pinned manuscript: `preprints/The-spacetime-Penrose-inequality-and-enclosing-area-September-27-2026/paper.pdf`, Git blob `06bd891876011908cd71ece516d21a4aa583f813`.
- Pinned manuscript: `preprints/Conformal-flow-and-the-Riemannian-Penrose-inequality-with-minimizing-frontiers-September-27-2026/paper.pdf`, Git blob `17dd1e6e95ec55e927eb8fb4668bce09e11e572d`.
- Pinned manuscript: `preprints/Equality-and-rigidity-in-the-spacetime-Penrose-inequality-September-27-2026/paper.pdf`, Git blob `64314712aba6fdfb31ff13dc2b235f38ed2d3930`.
- Pinned manuscript: `preprints/Boundary-graph-deformations-for-the-spacetime-Penrose-inequality-September-27-2026/paper.pdf`, Git blob `24e218749aad5e8ca9d96cea168ddda1b65c4494`.
- Pinned manuscript: `preprints/Area-controlled-end-replacement-and-the-Bondi-Penrose-inequality-in-the-CKS-class-September-27-2026/paper.pdf`, Git blob `c3adaaedf60f9de6b89bf9753008e6fc410caeb6`.
- Source statement: `preprints/The-spacetime-Penrose-inequality-with-charge-and-original-data-rigidity-October-5-2026/build/sections/cuts.tex` (label `ct:minimal-obstacle`, blob `bdcde6efdbe243bbccfd553b8fbd519d53974b62`).
- Source statement: `preprints/The-spacetime-Penrose-inequality-with-charge-and-original-data-rigidity-October-5-2026/build/sections/cuts.tex` (label `ct:metric-comparison`, blob `bdcde6efdbe243bbccfd553b8fbd519d53974b62`).
- Source statement: `preprints/The-spacetime-Penrose-inequality-with-charge-and-original-data-rigidity-October-5-2026/build/sections/elliptic_solver.tex` (label `so:filled-solver`, blob `a06c1a5566d253ad2c220a1d44df3123dc873407`).
- Source statement: `preprints/A-Charged-Reduction-of-the-Spacetime-Penrose-Inequality-in-Spatial-Dimensions-at-Least-Four-October-5-2026/build/sections/01-statements.tex` (label `thm:neutral-input`, blob `d10cafb1cfd94a9fe6601130542d0321f92e849d`).
- Source statement: `preprints/A-Charged-Reduction-of-the-Spacetime-Penrose-Inequality-in-Spatial-Dimensions-at-Least-Four-October-5-2026/build/sections/01-statements.tex` (label `thm:numerical`, blob `d10cafb1cfd94a9fe6601130542d0321f92e849d`).
- Source statement: `preprints/A-Charged-Reduction-of-the-Spacetime-Penrose-Inequality-in-Spatial-Dimensions-at-Least-Four-October-5-2026/build/sections/01-statements.tex` (label `thm:rigidity`, blob `d10cafb1cfd94a9fe6601130542d0321f92e849d`).
- Source statement: `preprints/Spacetime-Penrose-inequalities-enclosing-area-charge-and-rigidity-October-5-2026/build/sections/ads/sections/01-setting.tex` (label `ads:thm:main`, blob `fcccb375d68a5ed3a10ed3e2b423ba160c14f525`).
- Source statement: `preprints/Spacetime-Penrose-inequalities-enclosing-area-charge-and-rigidity-October-5-2026/build/sections/charged/sections/02-preliminaries.tex` (label `ch:intro:main`, blob `40191f5a42ba20d0dc2c4fda90646235d706f09b`).
- Source statement: `preprints/Spacetime-Penrose-inequalities-enclosing-area-charge-and-rigidity-October-5-2026/build/sections/four/setup.tex` (label `four:thm:main`, blob `aba8103cf4256bc89a7c5dd0f36c28ed1a2117dd`).
- Source statement: `preprints/The-Kerr-Newman-Penrose-Inequality-for-Axisymmetric-Electrovacuum-Exteriors-October-5-2026/build/main.tex` (label `m:main`, blob `4abd5904f5bb8f159822f65c7ee1fdfff4274d64`).
- Source statement: `preprints/The-Kerr-Newman-Penrose-Inequality-for-Axisymmetric-Electrovacuum-Exteriors-October-5-2026/build/sections/comparison.tex` (label `r:optimized`, blob `587ce0df0076d0c3dd0c84454f0ffaa341ad9117`).
- Source statement: `preprints/The-Kerr-Newman-Penrose-Inequality-for-Axisymmetric-Electrovacuum-Exteriors-October-5-2026/build/sections/reduction.tex` (label `d:deformation`, blob `34d9d52b11c6cac4ce977ace571942cfeca65e38`).
- Source statement: `preprints/Electromagnetic-tails-and-the-Kerr-Newman-Penrose-inequality-October-5-2026/build/sections/00-introduction.tex` (label `thm:main`, blob `294709230251354913793ce597ebf1b2a851a9ab`).
- Source statement: `preprints/The-nonmaximal-anti-de-Sitter-Penrose-Inequality-and-original-data-rigidity-October-5-2026/build/sections/01-introduction.tex` (label `thm:main-numerical`, blob `3e2b7fef8603104e9e0cfc102ec87d372093bf9e`).
- Source statement: `preprints/The-nonmaximal-anti-de-Sitter-Penrose-Inequality-and-original-data-rigidity-October-5-2026/build/sections/01-introduction.tex` (label `thm:main-rigidity`, blob `3e2b7fef8603104e9e0cfc102ec87d372093bf9e`).
- Source statement: `preprints/The-nonmaximal-anti-de-Sitter-Penrose-Inequality-and-original-data-rigidity-October-5-2026/build/sections/03-stress-bending.tex` (label `thm:str-one-sign`, blob `e72fc6ce8fb85d99762cdae0c680de17737087a7`).
- Source statement: `preprints/The-Penrose-inequality-for-maximal-asymptotically-hyperbolic-initial-data-October-5-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `0c99f977169f45df5574959b420f8ef38bea3c8a`).
- Source statement: `preprints/The-Penrose-inequality-for-maximal-asymptotically-hyperbolic-initial-data-October-5-2026/build/sections/01-introduction.tex` (label `thm:ts`, blob `0c99f977169f45df5574959b420f8ef38bea3c8a`).
- Source statement: `preprints/The-Penrose-inequality-for-maximal-asymptotically-hyperbolic-initial-data-October-5-2026/build/sections/02-preliminaries.tex` (label `thm:af-penrose`, blob `2735192b573b14f3ea170913c06fadd603eb13f9`).
- Source statement: `preprints/A-local-Penrose-inequality-for-conformal-perturbations-of-Schwarzschild-anti-de-Sitter-data-October-5-2026/build/sections/01-setting.tex` (label `thm:main`, blob `aa2dc7e1983ab5cd70b56d0323bc9c4c429a0a39`).
- Source statement: `preprints/A-local-Penrose-inequality-for-conformal-perturbations-of-Schwarzschild-anti-de-Sitter-data-October-5-2026/build/sections/01-setting.tex` (label `cor:penrose`, blob `aa2dc7e1983ab5cd70b56d0323bc9c4c429a0a39`).
- Source statement: `preprints/A-local-Penrose-inequality-for-conformal-perturbations-of-Schwarzschild-anti-de-Sitter-data-October-5-2026/build/sections/04-quadratic.tex` (label `cor:kernel`, blob `4ff0c59b7d5e8733b8ae94218236a69ec1ea3c97`).
- Source statement: `preprints/The-spacetime-Penrose-inequality-and-enclosing-area-September-27-2026/build/sections/introduction.tex` (label `thm:main`, blob `e2dbe32ef0351e9dc89a9cca79d7e102c3a417fa`).
- Source statement: `preprints/The-spacetime-Penrose-inequality-and-enclosing-area-September-27-2026/build/sections/introduction.tex` (label `cor:automatic-timelikeness`, blob `e2dbe32ef0351e9dc89a9cca79d7e102c3a417fa`).
- Source statement: `preprints/The-spacetime-Penrose-inequality-and-enclosing-area-September-27-2026/build/sections/introduction.tex` (label `thm:low`, blob `e2dbe32ef0351e9dc89a9cca79d7e102c3a417fa`).
- Source statement: `preprints/Conformal-flow-and-the-Riemannian-Penrose-inequality-with-minimizing-frontiers-September-27-2026/build/sections/introduction.tex` (label `thm:rpi`, blob `06b1c3d06ead60ffcca09b86f4ca66525bc6b0a6`).
- Source statement: `preprints/Conformal-flow-and-the-Riemannian-Penrose-inequality-with-minimizing-frontiers-September-27-2026/build/geometry/geometry.tex` (label `cor:g-strict-barrier-penrose`, blob `5bdddf1f28542b9b9634acadc233c43432446114`).
- Source statement: `preprints/Conformal-flow-and-the-Riemannian-Penrose-inequality-with-minimizing-frontiers-September-27-2026/build/separation/regularity-separation.tex` (label `cor:rpi:flow-detachment`, blob `a753c896631885056262838678d65091caa81b69`).
- Source statement: `preprints/Equality-and-rigidity-in-the-spacetime-Penrose-inequality-September-27-2026/build/four/04-adjoint.tex` (label `q4:adj:causal-field`, blob `53e47cde6ecce5699c30fef62454f2f8240cfd1d`).
- Source statement: `preprints/Equality-and-rigidity-in-the-spacetime-Penrose-inequality-September-27-2026/build/four/setup.tex` (label `q4:thm:numerical-provider`, blob `4ac900ab539b3457d59133149806031e2b2af283`).
- Source statement: `preprints/Equality-and-rigidity-in-the-spacetime-Penrose-inequality-September-27-2026/build/four/setup.tex` (label `q4:thm:rigidity`, blob `4ac900ab539b3457d59133149806031e2b2af283`).
- Source statement: `preprints/Boundary-graph-deformations-for-the-spacetime-Penrose-inequality-September-27-2026/build/maximal/maximal-method.tex` (label `four:maximal:thm:main`, blob `4a01023ce1aa625d4b0c1816779cf585335d7340`).
- Source statement: `preprints/Boundary-graph-deformations-for-the-spacetime-Penrose-inequality-September-27-2026/build/neutral/01-domains.tex` (label `n3:domains:region-theorem`, blob `8f60bb6c58db24c8d3e0b240c15809f232004e87`).
- Source statement: `preprints/Boundary-graph-deformations-for-the-spacetime-Penrose-inequality-September-27-2026/build/four-transfer.tex` (label `b:four-weak`, blob `182fb549267321a5400829d26549c4e354a76ef9`).
- Source statement: `preprints/Area-controlled-end-replacement-and-the-Bondi-Penrose-inequality-in-the-CKS-class-September-27-2026/build/sections/00-introduction.tex` (label `prop:replacement`, blob `22986df03bb81f4a4fcb8cd8c385f4f95d16a4d6`).
- Source statement: `preprints/Area-controlled-end-replacement-and-the-Bondi-Penrose-inequality-in-the-CKS-class-September-27-2026/build/sections/00-introduction.tex` (label `cor:cks-inequality`, blob `22986df03bb81f4a4fcb8cd8c385f4f95d16a4d6`).
- Source statement: `preprints/Area-controlled-end-replacement-and-the-Bondi-Penrose-inequality-in-the-CKS-class-September-27-2026/build/sections/04-transfer.tex` (label `ass:af`, blob `081284afa39e3ff6366714f2c38c3ce255798875`).
- Scope: `lean/docs/260.md` blob `10b828bcc4a7bbfa89e30b209fd8d83fb8890dc8`.
- Selected `OAI.CKSSourceExterior.area_controlled_end_replacement`: config `lean/ComparatorChallenges/CKSBondiPenrose.json` blob `b0d9ece889afcd5bdc136112396a78b0bbffe30a`; configured solution `lean/OAI/Geometry/Relativity/CKS/ComparatorMain.lean` blob `e8bdca73caeae0232f9fb1a099400f3b860baef7`; actual declaration `lean/OAI/Geometry/Relativity/CKS/SourceReplacement.lean` blob `b619e9e0049821f4fe8faefe0821360cbe568bc8`. Direct imports inspected: 5.

```lean
theorem area_controlled_end_replacement
    (g : SmoothMetric I3 (M
```

- Selected `OAI.CKSMain.schwarzschild_equality_examples`: config `lean/ComparatorChallenges/CKSBondiPenrose.json` blob `b0d9ece889afcd5bdc136112396a78b0bbffe30a`; configured solution `lean/OAI/Geometry/Relativity/CKS/ComparatorMain.lean` blob `e8bdca73caeae0232f9fb1a099400f3b860baef7`; actual declaration `lean/OAI/Geometry/Relativity/CKS/ComparatorMain.lean` blob `e8bdca73caeae0232f9fb1a099400f3b860baef7`. Direct imports inspected: 1.

```lean
theorem schwarzschild_equality_examples (m : ℝ) (hm : 0 < m) :
    SchwarzschildExample.{v} m hm
```


## 267 — Positive-temperature Bose–Einstein condensation and exact quantum depletion

ASSUMPTION_GAP. Five manuscripts. Sep24 ground state hard sphere gas fixed a,rho>0 sufficiently dilute, every sequence N,L→∞ density rho and all normalized bosonic ground eigenvectors or mixed ground-supported density operators liminf condensate occupation fraction≥absolute c0. Actual HardSphere.condensation_with_mixed matches those quantifiers and Jet, GroundSupported, occupation/mixedOccupation predicates. Need exact Dirichlet hard-core configuration, Hamiltonian, bosonic normalization and one-body reduced density trace model. Oct5 positive fixed temperature hard sphere condensation and hard-sphere scaled momentum measure convergence, bounded repulsive potential depletion coefficient 8/(3sqrt pi); Sep27 density-uniform lower bound for bounded potentials all T≤rho². Ground-state support is not thermal Gibbs support, ground fraction≥c0 does not give asymptotic depletion coefficient or full momentum law. For finite two-level system ground vector can occupy one mode while thermal mixture distributes population; no thermodynamic uniform conclusion without control. Need finite T Gibbs and dilute asymptotic uniformity, no interchange of thermodynamic and density limits.

- Pinned manuscript: `preprints/Bose-Einstein-condensation-at-positive-temperature-in-the-dilute-hard-sphere-gas-October-5-2026/positive-temperature-hard-spheres.pdf`, Git blob `3b3ac0e96176248992a895a1805e412e5314b47c`.
- Pinned manuscript: `preprints/Quantum-Depletion-and-Momentum-Distribution-in-the-Dilute-Hard-Sphere-Bose-Gas-October-5-2026/Quantum-Depletion-in-the-Dilute-Hard-Sphere-Bose-Gas.pdf`, Git blob `4bc5db4ca567f50b73dc58c553b27e4c652a5ed9`.
- Pinned manuscript: `preprints/Quantum-Depletion-for-Fixed-Bounded-Repulsive-Potentials-October-5-2026/fixed-repulsion-quantum-depletion.pdf`, Git blob `05dfd0fc9d4a33a3785d6df9ea06c837bdb067e5`.
- Pinned manuscript: `preprints/A-density-uniform-condensate-bound-for-dilute-Bose-gases-September-27-2026/paper.pdf`, Git blob `4a5279577683d3cf45bc7fcc345c8980f5139267`.
- Pinned manuscript: `preprints/Ground-state-condensation-in-the-dilute-hard-sphere-gas-September-24-2026/paper.pdf`, Git blob `9ca698bf53376f251602f32539dbe530ce2fdc59`.
- Source statement: `preprints/Bose-Einstein-condensation-at-positive-temperature-in-the-dilute-hard-sphere-gas-October-5-2026/build/sections/introduction.tex` (label `thm:main`, blob `aa85a79a0b02bf5a725492283c879ee952ae7d88`).
- Source statement: `preprints/Bose-Einstein-condensation-at-positive-temperature-in-the-dilute-hard-sphere-gas-October-5-2026/build/sections/bridges.tex` (label `cor:success-supply`, blob `f9b0a15053f995c064d71e21c3c2799c1bc6276a`).
- Source statement: `preprints/Bose-Einstein-condensation-at-positive-temperature-in-the-dilute-hard-sphere-gas-October-5-2026/build/sections/setup.tex` (label `thm:scaled`, blob `3b5bdb47f6e2acee25cc88362ee1dd1aadb449c4`).
- Source statement: `preprints/Quantum-Depletion-and-Momentum-Distribution-in-the-Dilute-Hard-Sphere-Bose-Gas-October-5-2026/build/sections/introduction.tex` (label `thm:main`, blob `c96c3ba06209f57fdf6b9726dcfd4813f5468b95`).
- Source statement: `preprints/Quantum-Depletion-and-Momentum-Distribution-in-the-Dilute-Hard-Sphere-Bose-Gas-October-5-2026/build/sections/introduction.tex` (label `cor:depletion`, blob `c96c3ba06209f57fdf6b9726dcfd4813f5468b95`).
- Source statement: `preprints/Quantum-Depletion-and-Momentum-Distribution-in-the-Dilute-Hard-Sphere-Bose-Gas-October-5-2026/build/sections/local-paths.tex` (label `lp:trial-density`, blob `3b43f5f8cf28153da505cf85fa0b2dfb7344ec9c`).
- Source statement: `preprints/Quantum-Depletion-for-Fixed-Bounded-Repulsive-Potentials-October-5-2026/build/source/sections/introduction.tex` (label `thm:main`, blob `dee4d9f8cbda9fd4c4dcc836b91290d3290f46c6`).
- Source statement: `preprints/Quantum-Depletion-for-Fixed-Bounded-Repulsive-Potentials-October-5-2026/build/source/sections/paths.tex` (label `cor:bridge-domination`, blob `d3044244b8897369ca86db7d246bd8fa20116124`).
- Source statement: `preprints/A-density-uniform-condensate-bound-for-dilute-Bose-gases-September-27-2026/build/sections/introduction.tex` (label `thm:main`, blob `f9bc72e44db5879ddf4a05179ae72fca4e46c8dc`).
- Source statement: `preprints/Ground-state-condensation-in-the-dilute-hard-sphere-gas-September-24-2026/build/sections/introduction.tex` (label `main:theorem`, blob `626fea5dfbfb88ddded50ab5029e3d4e86e21a55`).
- Source statement: `preprints/Ground-state-condensation-in-the-dilute-hard-sphere-gas-September-24-2026/build/sections/introduction.tex` (label `main:mixed`, blob `626fea5dfbfb88ddded50ab5029e3d4e86e21a55`).
- Source statement: `preprints/Ground-state-condensation-in-the-dilute-hard-sphere-gas-September-24-2026/build/sections/bridges.tex` (label `bridge:success-supply`, blob `3566279f57fd3f90bfbc5bfca138fb740151a54f`).
- Scope: `lean/docs/267.md` blob `c1cbf6be21bfb41bf18c72eb2174280879f3b38f`.
- Selected `OAI.HardSphere.condensation_with_mixed`: config `lean/ComparatorChallenges/HardSphere.json` blob `86d10e93e2ed42548b91ac991775434084e02079`; configured solution `lean/OAI/Analysis/HardSphere/Main.lean` blob `3a2d1fc35dbfce61e520c824511b43a889f77319`; actual declaration `lean/OAI/Analysis/HardSphere/Thermodynamics/MixedCondensation.lean` blob `06cd7e705083e2a2e350c32e496ee321353cab35`. Direct imports inspected: 4.

```lean
theorem condensation_with_mixed :
    ∃ε₀ c₀ : ℝ,0<ε₀ ∧ 0<c₀ ∧
    ∀a ρ : ℝ,0<a → 0<ρ → ρ*a^3<ε₀ →
    ∀(N : ℕ→ℕ) (L : ℕ→Length) (hN : ∀k,0<N k),
      Tendsto N atTop atTop → Tendsto (fun k ↦ (L k).val) atTop atTop →
      Tendsto (fun k ↦ (N k:ℝ)/(L k).val^3) atTop (𝓝 ρ) →
      (∀Ψ : (k : ℕ)→Jet (N k) (L k),
        (∀k,IsGroundVector (N k) (L k) a (Ψ k)) →
        c₀≤liminf (fun k ↦ occupation (hN k) (Ψ k).1) atTop) ∧
      (∀T : (k : ℕ)→Density.Operator (ScalarL2 (N k) (L k)),
        (∀k,GroundSupported a (T k)) →
        c₀≤liminf (fun k ↦ mixedOccupation (hN k) (T k)) atTop)
```


## 271 — Bloch's law, its lattice correction, and the spherical magnetization law

ASSUMPTION_GAP. Four manuscripts. Sep24 translation invariant β-KMS state for d≥3 spin S=half positive integer, all sufficiently large β, magnetization≥S/4. Actual spontaneous_magnetization d,ell≥1 with ell/8 real spinZ expectation and DynamicsConverges; intended ell=2S, so lower bound S/4. Need quasi-local spin algebra, KMS and dynamics bridge. Oct5 finite-range three-dimensional Bloch law β^(3/2)(S−m)→ζ(3/2)/(8pi^(3/2)sqrt det D); first lattice correction residual o((βS)^(-5/2)) after subtracting spin-wave occupation; spherical magnetization law finite-volume zero-field exponential moment→sinh(m|t|)/(m|t|), second moments. Positive lower bound on one state does not fix low-temperature saturation rate or zero-field distribution. Abstract constant m=S/2 satisfies lower bound but scaled deficit diverges; rotationally invariant law on sphere has zero first moment and nonzero second, unlike chosen oriented state. No expansion coefficient or state mixture limit inferred.

- Pinned manuscript: `preprints/Blochs-Law-for-Finite-Range-Heisenberg-Ferromagnets-in-Three-Dimensions-October-5-2026/bloch-law-heisenberg.pdf`, Git blob `0d62a46b36849144839154f019a4375dc9c111ff`.
- Pinned manuscript: `preprints/The-first-lattice-correction-to-Blochs-law-October-5-2026/first-lattice-correction-bloch-law.pdf`, Git blob `3c95b379f08308914e7971ba05305cab233fc767`.
- Pinned manuscript: `preprints/The-spherical-magnetization-law-for-the-three-dimensional-quantum-Heisenberg-ferromagnet-October-5-2026/spherical-magnetization.pdf`, Git blob `8c858d193d7baf92987eb04f7ddef3f88c1225e9`.
- Pinned manuscript: `preprints/Spontaneous-magnetization-in-the-quantum-Heisenberg-ferromagnet-September-24-2026/paper.pdf`, Git blob `873eae3fa2a84abc7ba6cd2cb2821958ae5b1ac2`.
- Source statement: `preprints/Blochs-Law-for-Finite-Range-Heisenberg-Ferromagnets-in-Three-Dimensions-October-5-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `aa8f7dac3b18ef0b200bc59d8349fafb03db0ca5`).
- Source statement: `preprints/Blochs-Law-for-Finite-Range-Heisenberg-Ferromagnets-in-Three-Dimensions-October-5-2026/build/sections/04-bootstrap.tex` (label `thm:sparse-pins`, blob `d40c16d007103d335c1317c0394af374f688c264`).
- Source statement: `preprints/Blochs-Law-for-Finite-Range-Heisenberg-Ferromagnets-in-Three-Dimensions-October-5-2026/build/sections/05-returns.tex` (label `cor:singleton-bound`, blob `609e65660baa3b087926e020cdacd6ed93823126`).
- Source statement: `preprints/The-first-lattice-correction-to-Blochs-law-October-5-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `61486069f8ff8ed104baae5946c9be8e00011987`).
- Source statement: `preprints/The-first-lattice-correction-to-Blochs-law-October-5-2026/build/sections/01-introduction.tex` (label `cor:expansion`, blob `61486069f8ff8ed104baae5946c9be8e00011987`).
- Source statement: `preprints/The-spherical-magnetization-law-for-the-three-dimensional-quantum-Heisenberg-ferromagnet-October-5-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `055b0544f8ba1df241b4fba62b3e55b19c9ba703`).
- Source statement: `preprints/The-spherical-magnetization-law-for-the-three-dimensional-quantum-Heisenberg-ferromagnet-October-5-2026/build/sections/03-sparse-pins.tex` (label `cor:positive-magnetization`, blob `d5a912c14c6f5fc3526c76a1dfb2324fc832a804`).
- Source statement: `preprints/Spontaneous-magnetization-in-the-quantum-Heisenberg-ferromagnet-September-24-2026/build/source/sections/00-introduction.tex` (label `thm:main`, blob `c10ca2f30d7257a1f82d10cd59c053d81756cf33`).
- Source statement: `preprints/Spontaneous-magnetization-in-the-quantum-Heisenberg-ferromagnet-September-24-2026/build/source/sections/06-leakage.tex` (label `thm:pin-bootstrap`, blob `70ce7b1e8f6ea392a81571ca73729b3b0d62c03d`).
- Scope: `lean/docs/271.md` blob `962cc2b8d52fa2cc986aa493ad03cab241fe7f68`.
- Selected `OAI.Heisenberg.spontaneous_magnetization`: config `lean/ComparatorChallenges/Heisenberg.json` blob `9415ce898936857c1bb55c48cbc08394b6f844cc`; configured solution `lean/OAI/MathematicalPhysics/Heisenberg/Main.lean` blob `0922ea6326813be49122e971abd3090e9f9814d1`; actual declaration `lean/OAI/MathematicalPhysics/Heisenberg/Main.lean` blob `0922ea6326813be49122e971abd3090e9f9814d1`. Direct imports inspected: 1.

```lean
theorem spontaneous_magnetization (d ℓ : ℕ) (hd : 3≤d) (hℓ : 1≤ℓ) :
    DynamicsConverges d ℓ ∧
      ∃ β₀ : ℝ,0<β₀ ∧ ∀ β : ℝ,β₀≤β →
        ∃ ω : State d ℓ,TranslationInvariant ω ∧ IsKMS β ω ∧
          (ω.functional (spinZ d ℓ 0)).im=0 ∧
          (ℓ:ℝ)/8≤(ω.functional (spinZ d ℓ 0)).re
```


## 274 — Parity is not in QAC0

FULL_SEMANTIC_MATCH_PROVED. Both Sep24 principal parity lower bounds. QuantumCircuit.Model Word N=Fin N→Fin2, parity sum in Fin2 exactly mod2, computational basis tensor indexed by words. Gate.local arbitrary 2×2 unitary on one wire via tensor identity elsewhere, Gate.toffoli target outside controls flips iff all control bits1, bijective involution on words and permutation matrix. Empty controls implement NOT. Disjoint supports in PhysicalLayer allow commuting product, reverse chronological list product applies first layer first. All gates unitary hence state squared amplitudes sum1. inputWord first n bits and zero ancillas, Born successProbability sums over all garbage words with designated output parity, exactly measurement with arbitrary discard. Every source allowed circuit relabels wires to Fin N, finite layer gate lists, and conversely; no extra fanout, measurements or adaptivity. ParityStatement all d≥0,c≥1 real, epsilon in (0,1/2], sufficiently large n, n≤N≤n^c, no uniform success≥1/2+epsilon; classical negation yields some x strictly below threshold. Other manuscript polynomial bound C(n+1)^k fixed positive integers: choose real c=k+1 and n sufficiently large that C(n+1)^k≤n^(k+1); same depth and epsilon transfer. Conversely power n^c bounded by C(n+1)^ceil(c); d=0 identity case directly fails for n≥2 (output=input bit or zero, choose opposite parity). Selected polynomial-size declaration only epsilon=1/6 but general ParityStatement covers all epsilon by preceding argument. For n=1 output input achieves parity, not asymptotic counterexample; unrestricted linear-depth CNOT accumulation computes parity but excluded by fixed depth. State-preparation and Quantum-LMN corollaries not separately selected. Statement bridge only, not proof validation.

- Pinned manuscript: `preprints/Product-projection-localization-and-the-QAC0-parity-lower-bound-September-24-2026/paper.pdf`, Git blob `884c54fe363f22a93486de02df25bebba95aee27`.
- Pinned manuscript: `preprints/Regular-trajectories-pruning-and-quantum-parity-September-24-2026/paper.pdf`, Git blob `2410cf92a3c617687294af15f2ac964b0f029fd7`.
- Source statement: `preprints/Product-projection-localization-and-the-QAC0-parity-lower-bound-September-24-2026/build/sections/introduction.tex` (label `thm:parity`, blob `41e23169369c3cb6a99fe28115f6c23229a0eb7c`).
- Source statement: `preprints/Product-projection-localization-and-the-QAC0-parity-lower-bound-September-24-2026/build/sections/consequences.tex` (label `cor:state-preparation`, blob `840c08f2a564075751110609dd2b96b41523173f`).
- Source statement: `preprints/Product-projection-localization-and-the-QAC0-parity-lower-bound-September-24-2026/build/sections/consequences.tex` (label `cor:quantum-lmn`, blob `840c08f2a564075751110609dd2b96b41523173f`).
- Source statement: `preprints/Regular-trajectories-pruning-and-quantum-parity-September-24-2026/build/sections/01-introduction.tex` (label `thm:parity`, blob `f9825dd36331a3c5dd35d0087e815df9710a11af`).
- Source statement: `preprints/Regular-trajectories-pruning-and-quantum-parity-September-24-2026/build/sections/06-pruning.tex` (label `cor:product-tail`, blob `d570225918c439ef2039d974075ecad91c67f8e4`).
- Source statement: `preprints/Regular-trajectories-pruning-and-quantum-parity-September-24-2026/build/sections/06-pruning.tex` (label `cor:overlap-tail`, blob `d570225918c439ef2039d974075ecad91c67f8e4`).
- Scope: `lean/docs/274.md` blob `ce7dfdfdd23adbf658a561b00bf5281fd1f8dd54`.
- Selected `OAI.QAC.parity_lower_bound`: config `lean/ComparatorChallenges/QACParity.json` blob `f9f591355023b027e9c9f1de62c202485854d01d`; configured solution `lean/OAI/InformationTheory/QuantumCircuit/Parity.lean` blob `b2a3acffd4e18de89321b89b6f58918c849531d7`; actual declaration `lean/OAI/InformationTheory/QuantumCircuit/Parity.lean` blob `b2a3acffd4e18de89321b89b6f58918c849531d7`. Direct imports inspected: 3.

```lean
theorem parity_lower_bound : ParityStatement
```

- Selected `OAI.QAC.parity_lower_bound_polynomial_size`: config `lean/ComparatorChallenges/RegularParity.json` blob `10d1700791431a1510c3690cb256ec1452f5d379`; configured solution `lean/OAI/InformationTheory/QuantumCircuit/Main.lean` blob `56c7d2410e355ff9f2791d30c0685c196ada7750`; actual declaration `lean/OAI/InformationTheory/QuantumCircuit/Main.lean` blob `56c7d2410e355ff9f2791d30c0685c196ada7750`. Direct imports inspected: 1.

```lean
theorem parity_lower_bound_polynomial_size (d k C : ℕ)
    (_hd : 0 < d) (_hk : 0 < k) (_hC : 0 < C) :
    ∃ n₀ : ℕ, ∀ n ≥ n₀, ∀ N : ℕ, n ≤ N → N ≤ C * (n + 1) ^ k →
      ∀ layers : List (PhysicalLayer N), layers.length ≤ d →
        ∀ out : Fin N, ∃ x : Word n,
          successProbability (physicalCircuitMatrix layers) out x < (2 : ℝ) / 3
```


## 290 — Relative bicentralizers and modular spectral recovery

ASSUMPTION_GAP. Two Sep23 papers. Bounded recovery paper principal all type III1 factors separable predual faithful normal state bicentralizer=C1; supporting bounded recovery under scalar state centralizer, fixed invariant mean, narrow spectral band unit vectors, positive limsup observation implies uniformly bounded algebra elements on subsequence, widened band 4delta and nonzero response. Actual bounded_recovery has CyclicSeparatingData, StateScalarCentralizer, free ultrafilter fixedMean, spectral support and same subsequence/eta/C conclusion. Need exact standard Hilbert modular operator log convention, fixed mean and spectral support correspondence. Does not assert trivial bicentralizer for all faithful normal states; scalar centralizer not automatically every state. Separate expected amenable subalgebra P⊂N of expected inclusion N⊂M with same relative core commutant P'∩c(M)=N'∩c(M), and expected masa consequence; no conditional expectation/amenability conclusion selected. Taking N=C1 makes trivial P=N possible; choosing scalars for arbitrary N would yield whole core commutant, generally larger. Supporting spectral lemma not full bicentralizer proof.

- Pinned manuscript: `preprints/Expected-amenable-subalgebras-preserving-core-commutants-September-23-2026/Expected-amenable-subalgebras-preserving-core-commutants-September-23-2026.pdf`, Git blob `76bbc9df095c0ee6c3cab3dbe68b5e2db25bd0df`.
- Pinned manuscript: `preprints/Bounded-recovery-for-modular-spectral-averages-September-23-2026/Bounded-recovery-for-modular-spectral-averages-September-23-2026.pdf`, Git blob `6c3b4b74e6495c23a0c363b504e65f5a7e7d2e75`.
- Source statement: `preprints/Expected-amenable-subalgebras-preserving-core-commutants-September-23-2026/build/paper.tex` (label `thm:main`, blob `4759e23449fdd7a897e6393813c532e6b0d9119a`).
- Source statement: `preprints/Expected-amenable-subalgebras-preserving-core-commutants-September-23-2026/build/paper.tex` (label `cor:masa`, blob `4759e23449fdd7a897e6393813c532e6b0d9119a`).
- Source statement: `preprints/Expected-amenable-subalgebras-preserving-core-commutants-September-23-2026/build/paper.tex` (label `thm:absolute`, blob `4759e23449fdd7a897e6393813c532e6b0d9119a`).
- Source statement: `preprints/Bounded-recovery-for-modular-spectral-averages-September-23-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `53dd240a283429879786ab7425b27e225f134a70`).
- Source statement: `preprints/Bounded-recovery-for-modular-spectral-averages-September-23-2026/build/sections/01-introduction.tex` (label `thm:rigidity`, blob `53dd240a283429879786ab7425b27e225f134a70`).
- Source statement: `preprints/Bounded-recovery-for-modular-spectral-averages-September-23-2026/build/sections/04-bounded-recovery.tex` (label `rec:bounded`, blob `858e94154a50b139e19ef5197606c34c7f4e0b2f`).
- Scope: `lean/docs/290.md` blob `3cccb68ec70fcd48b307dea633126cb0884ef96d`.
- Selected `OAI.BoundedRecovery.bounded_recovery`: config `lean/ComparatorChallenges/BoundedRecovery.json` blob `3095af7c71b9f02176e78014ed14229861d4083b`; configured solution `lean/OAI/Analysis/ModularRecovery/Main.lean` blob `3ef00f674f85ff98157711e925cc117f2517da66`; actual declaration `lean/OAI/Analysis/ModularRecovery/Main.lean` blob `3ef00f674f85ff98157711e925cc117f2517da66`. Direct imports inspected: 1.

```lean
theorem bounded_recovery (S : CyclicSeparatingData H) (hscalar : S.StateScalarCentralizer)
    (omega : Ultrafilter ℕ) (hfree : (omega : Filter ℕ) ≤ Filter.atTop)
    (T : H →L[ℂ] H) (s : ℝ) (delta : ℕ → ℝ) (hdelta : ∀ n, 0 < delta n)
    (hdelta0 : Tendsto delta atTop (𝓝 0)) (h : ℕ → H) (hunit : ∀ n, ‖h n‖=1)
    (hband : ∀ n, S.D.HasSpectralSupport (Icc (s-delta n) (s+delta n)) (h n))
    (hpositive : 0 < Filter.limsup
      (fun n => fixedMean omega (fun t => ‖T (S.D.unitary t (h n))‖ ^ 2)) atTop) :
    ∃ (nj : ℕ → ℕ) (_ : StrictMono nj) (v : ℕ → (H →L[ℂ] H)) (C eta : ℝ),
      0 < eta ∧ ∀ j : ℕ, v j ∈ S.M ∧ ‖v j‖ ≤ C ∧ eta ≤ ‖T (v j S.xi)‖ ∧
        S.D.HasSpectralSupport (Icc (s-4*delta (nj j)) (s+4*delta (nj j)))
          (v j S.xi)
```


## 344 — The metric Blaschke conjecture

UNFORMALIZED. Sep23 connected closed smooth positive-dimensional Riemannian M, injectivity radius=diameter implies isometry after scaling to round sphere, standard real/complex/quaternionic projective space or Cayley plane. Round sphere radius R has both radii pi R, standard projective model also Blaschke under appropriate normalization. Flat rectangular torus generally injectivity min half-side smaller than diameter half diagonal in dimension≥2; same topology alone not metric isometry. Sharp lower volume and equality comparison at same diameter do not alone give upper bound needed for classification. No numbered scope/direct source-path match; missing global Riemannian cut locus, metric models and exact isometry.

- Pinned manuscript: `preprints/The-metric-Blaschke-theorem-September-23-2026/paper.pdf`, Git blob `7837964c5eafcde3b9469ec3462d7dd718f6cfe2`.
- Source statement: `preprints/The-metric-Blaschke-theorem-September-23-2026/build/sections/00-introduction.tex` (label `thm:blaschke`, blob `28d7f418fba62d70ea5d11ffe1f656097af2d635`).
- Source statement: `preprints/The-metric-Blaschke-theorem-September-23-2026/build/sections/00-introduction.tex` (label `thm:comparison`, blob `28d7f418fba62d70ea5d11ffe1f656097af2d635`).
- Source statement: `preprints/The-metric-Blaschke-theorem-September-23-2026/build/sections/00-introduction.tex` (label `thm:volume-reduction`, blob `28d7f418fba62d70ea5d11ffe1f656097af2d635`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 348 — Nonnegative-curvature Einstein classification and an L2 topological gap

ASSUMPTION_GAP. Three editions. Sep23 connected closed Einstein four-manifold positive sectional curvature, no orientability assumption, after positive metric scaling isometric to round S4, CP2 Fubini–Study or RP4 round; actual classification has all three ScaledIsometricTo and orientedClassification only S4/CP2, need metric scaling convention and model distance bridge. Oct4 Ric=3g, nonnegative sectional curvature and at least one zero plane, universal Riemannian cover S²(1/sqrt3)×S²(1/sqrt3), parallel rank-two tangent splitting. Positive sectional premise excludes zero-plane case. Product of equal round spheres has mixed-plane curvature0 and Ric=3g at given radius, concrete separating regime. Oct5 conditional L² topological gap with Classification Assumption, simply connected nonnegative sectional curvature and integral squared trace-free Ricci<universal eps0 implies diffeomorphism to S4/CP2/S²×S². Exact Einstein classification not quantitative almost-Einstein statement; inequality is scale invariant in dimension4 (norm Ric trace-free squared scales inverse fourth length power, volume fourth). No conclusion of metric isometry for L² gap, no removal of source conditional assumption.

- Pinned manuscript: `preprints/Zero-Plane-Rigidity-for-Einstein-Four-Manifolds-October-4-2026/einstein-boundary.pdf`, Git blob `726d7602cc576a6c8ce40d1a44c7932cde276404`.
- Pinned manuscript: `preprints/An-L2-Einstein-Gap-for-Nonnegatively-Curved-Four-Manifolds-October-5-2026/einstein-gap.pdf`, Git blob `5c56a90eb31ef7d4bcd9fe6daaa372768d7e4b99`.
- Pinned manuscript: `preprints/Positively-curved-Einstein-four-manifolds-September-23-2026/paper.pdf`, Git blob `c7ba4bac362d33eda47c6adc74e35f78e5513d09`.
- Source statement: `preprints/Zero-Plane-Rigidity-for-Einstein-Four-Manifolds-October-4-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `f185eb4a4f626e0cba2e42361b8b40107f5325d2`).
- Source statement: `preprints/Zero-Plane-Rigidity-for-Einstein-Four-Manifolds-October-4-2026/build/sections/01-introduction.tex` (label `cor:nonnegative-classification`, blob `f185eb4a4f626e0cba2e42361b8b40107f5325d2`).
- Source statement: `preprints/An-L2-Einstein-Gap-for-Nonnegatively-Curved-Four-Manifolds-October-5-2026/build/source/main.tex` (label `thm:gap`, blob `cd6105f33aea5f42f658b2e13edaf6579c21eb63`).
- Source statement: `preprints/Positively-curved-Einstein-four-manifolds-September-23-2026/build/sections/01-introduction.tex` (label `thm:classification`, blob `f47ba33c207d730780fa3f3d5b449006ccdb1aad`).
- Source statement: `preprints/Positively-curved-Einstein-four-manifolds-September-23-2026/build/sections/08-classification.tex` (label `cor:oriented-classification`, blob `e41c7b11cbab0f87c9d8c508b2f606a64e5addf9`).
- Scope: `lean/docs/348.md` blob `0a0517abbc25c2fd102ee574c7b159858785e6a6`.
- Selected `OAI.PositiveEinsteinFour.orientedClassification`: config `lean/ComparatorChallenges/EinsteinFour.json` blob `f7bbf969070db3590f3348376ab5bd1e2cd4cf0d`; configured solution `lean/OAI/Geometry/EinsteinFour/Classification.lean` blob `130f11a01322641db42dec87487310eb80955489`; actual declaration `lean/OAI/Geometry/EinsteinFour/ActualModelIdentification.lean` blob `14ce13ca227d7e64d9e60e05be533b25eac0420d`. Direct imports inspected: 2.

```lean
theorem orientedClassification (X : ClosedOrientedMetricFour.{u})
    (hEinstein : IsEinstein X.metric) (hpositive : HasPositiveSectionalCurvature X.metric) :
    ∃ a : ℝ, 0 < a ∧ (ScaledIsometricTo X.metric a roundDistance ∨
      ScaledIsometricTo X.metric a fubiniStudyDistance)
```

- Selected `OAI.PositiveEinsteinFour.classificationOn`: config `lean/ComparatorChallenges/EinsteinFour.json` blob `f7bbf969070db3590f3348376ab5bd1e2cd4cf0d`; configured solution `lean/OAI/Geometry/EinsteinFour/Classification.lean` blob `130f11a01322641db42dec87487310eb80955489`; actual declaration `lean/OAI/Geometry/EinsteinFour/ActualModelIdentification.lean` blob `14ce13ca227d7e64d9e60e05be533b25eac0420d`. Direct imports inspected: 2.

```lean
theorem classificationOn : ClassificationOn M
```

- Selected `OAI.PositiveEinsteinFour.classification`: config `lean/ComparatorChallenges/EinsteinFour.json` blob `f7bbf969070db3590f3348376ab5bd1e2cd4cf0d`; configured solution `lean/OAI/Geometry/EinsteinFour/Classification.lean` blob `130f11a01322641db42dec87487310eb80955489`; actual declaration `lean/OAI/Geometry/EinsteinFour/Classification.lean` blob `130f11a01322641db42dec87487310eb80955489`. Direct imports inspected: 1.

```lean
theorem classification (M : Type*) [TopologicalSpace M] [ChartedSpace FourSpace M]
    [IsManifold I4 ∞ M] [T2Space M] [SecondCountableTopology M]
    [CompactSpace M] [ConnectedSpace M] (g : SmoothMetric M)
    (hEinstein : IsEinstein g) (hpositive : HasPositiveSectionalCurvature g) :
    ∃ a : ℝ, 0 < a ∧
      (ScaledIsometricTo g a roundDistance ∨
        ScaledIsometricTo g a fubiniStudyDistance ∨
        ScaledIsometricTo g a realProjectiveDistance)
```


## 360 — Weak MTW curvature gives convexity and regular optimal transport

PROPOSITION_LEVEL_ALIGNMENT. Both Sep25 principal statements. Actual WeakMTWGlobalSupport.current_main_convexity compact connected smooth Riemannian dim≥2, HasWeakMTW, MainConvexity all x convex open injectivity domain. Model exp chooses endpoint of complete locally distance-minimizing geodesic, I(x) extendible minimizing vector (exists a>1 with dist x exp(av)=a norm v), cost dist²/2, mtw −3/2 mixed fourth derivative along exp x(tξ), exp x(v+sη), orthogonal ξ,η. On compact smooth Riemannian manifold complete unique geodesic with given initial tangent and cut time characterization justify exp and I; smooth cost off cut locus gives iterated derivative bridge, check metric/chart compatibility and source curvature convention. Actual uniform_biHolder_transport uses same WeakMTW, calibrated Hausdorff metricVolume, admissible AE measurable integral1 densities bounded lambda,cap a.e., nonempty class, common alpha∈(0,1],C≥0, homeomorphism optimal among maps, all optimal maps equal source-a.e., global two-sided estimates same constants. Calibrated Hausdorff volume equals Riemannian volume under usual metric; Monge map uniqueness agrees with standard squared-distance optimal transport for absolutely continuous source by classical theorem. Need complete metric compatibility and exact MTW hypotheses across two models before full classification. Equal uniform source and target admits identity optimal cost0 and uniqueness a.e. by nonnegative cost; mere continuous bijection not quantitative Hölder. No stronger regularity or global support corollary inferred.

- Pinned manuscript: `preprints/Global-Support-and-Convex-Injectivity-Domains-under-Weak-MTW-September-25-2026/paper.pdf`, Git blob `80735686057bc6bad3522fb59f89a2a8d415ced1`.
- Pinned manuscript: `preprints/Uniform-Bi-Holder-Transport-from-Weak-MTW-September-25-2026/paper.pdf`, Git blob `f0af6161c2dfa708868a9f92282abc20e5373348`.
- Source statement: `preprints/Global-Support-and-Convex-Injectivity-Domains-under-Weak-MTW-September-25-2026/build/sections/introduction.tex` (label `thm:main`, blob `a17608323207e26c589bb4ed1f7b62f561d02dcd`).
- Source statement: `preprints/Global-Support-and-Convex-Injectivity-Domains-under-Weak-MTW-September-25-2026/build/sections/introduction.tex` (label `thm:foundation`, blob `a17608323207e26c589bb4ed1f7b62f561d02dcd`).
- Source statement: `preprints/Global-Support-and-Convex-Injectivity-Domains-under-Weak-MTW-September-25-2026/build/sections/conjugacy.tex` (label `geo:first-cut`, blob `df52f5b429f08109e934c6ae0ef632df49971eb1`).
- Source statement: `preprints/Uniform-Bi-Holder-Transport-from-Weak-MTW-September-25-2026/build/sections/introduction.tex` (label `thm:main`, blob `9ebc2e11c10436dfeae06025ebc5ecf9121f97aa`).
- Source statement: `preprints/Uniform-Bi-Holder-Transport-from-Weak-MTW-September-25-2026/build/sections/geometry.tex` (label `geo:support`, blob `3d63518a29e65237253176dfb03f02123540c5e2`).
- Source statement: `preprints/Uniform-Bi-Holder-Transport-from-Weak-MTW-September-25-2026/build/sections/geometry.tex` (label `geo:convexity`, blob `3d63518a29e65237253176dfb03f02123540c5e2`).
- Scope: `lean/docs/360.md` blob `df390e9b0413040cf5c95de9adb559e1d21f5a43`.
- Selected `OAI.WeakMTWGlobalSupport.current_main_convexity`: config `lean/ComparatorChallenges/WeakMTWGlobalSupport.json` blob `f0a8b93d8fe8975109bcf8626807998f7e488d5c`; configured solution `lean/OAI/Geometry/WeakMTW/Main.lean` blob `e3eb8d7133864520aef04513c74059579a98f683`; actual declaration `lean/OAI/Geometry/WeakMTW/Convexity.lean` blob `f121572eb54853e3402484d36761a84591e6ef60`. Direct imports inspected: 2.

```lean
theorem current_main_convexity
    {n : ℕ} (hn : 2 ≤ n) {M : Type*}
    [MetricSpace M] [ChartedSpace (WeakMTW.Model n) M]
    [IsManifold (WeakMTW.model n) ∞ M]
    [CompactSpace M] [ConnectedSpace M]
    [RiemannianBundle (fun x : M => TangentSpace (WeakMTW.model n) x)]
    [IsContMDiffRiemannianBundle (WeakMTW.model n) ∞ (WeakMTW.Model n)
      (fun x : M => TangentSpace (WeakMTW.model n) x)]
    [IsRiemannianManifold (WeakMTW.model n) M]
    (hmtw : WeakMTW.HasWeakMTW (n
```

- Selected `OAI.WeakMTWTransport.uniform_biHolder_transport`: config `lean/ComparatorChallenges/BiholderTransport.json` blob `4d4bbcf0c97812a0cb50dd71c577ae69e7ca4f66`; configured solution `lean/OAI/Analysis/BiholderTransport/Main.lean` blob `158c989788d426391320bf2ef17853ccafc4f787`; actual declaration `lean/OAI/Analysis/BiholderTransport/Main.lean` blob `158c989788d426391320bf2ef17853ccafc4f787`. Direct imports inspected: 15.

```lean
theorem uniform_biHolder_transport
    {n : ℕ} (hn : 2 ≤ n) {M : Type*}
    [MetricSpace M] [CompactSpace M] [ConnectedSpace M]
    [ChartedSpace (Model n) M] [IsManifold 𝓘(ℝ, Model n) ∞ M]
    [RiemannianBundle (fun x : M => TangentSpace 𝓘(ℝ, Model n) x)]
    [IsContMDiffRiemannianBundle 𝓘(ℝ, Model n) ∞ (Model n)
      (fun x : M => TangentSpace 𝓘(ℝ, Model n) x)]
    [IsRiemannianManifold 𝓘(ℝ, Model n) M]
    [MeasurableSpace M] [BorelSpace M]
    (hmtw : WeakMTW (n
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
- `sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md`: blob `fcf85323ab20c89b3a5cfb1051b01e5ab2e42308`, SHA256 `8b89437d8a7f59277fc48342a2f79b4d7c1eb0085ff6bad1300f900d3a065d35`.

## Historical WP01 exact-name joins

Only protected historical receipt evidence; no fresh comparator replay. Exit zero without explicit acceptance is not explicit acceptance.
- Index 11: OAI.BoundedRecovery.bounded_recovery; run 40911341294, artifact 12914003165, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_009_011_COMPARATOR_RECEIPT_LEDGER.json` blob `e3aca9a0034e7fd9cf28c86f1852769d32b7292a`, SHA256 `df43de761579569d1f9b2b4569699d4037d9917ab3fca579f1a6437becc7e1ef`.
- Index 18: OAI.CPTSeparation.main; run 40964986436, artifact 12937862854, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_018_019_COMPARATOR_RECEIPT_LEDGER.json` blob `383015fd4b9a82e75eeccd327bffa731268ae6f9`, SHA256 `768ee467a955e31461d02a385db38d881cf8130daf09ae9198afadf4459c06e7`.
- Index 127: OAI.QAC.parity_lower_bound; run 41527374899, artifact 13181400825, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_125_128_COMPARATOR_RECEIPT_LEDGER.json` blob `ede7d1182b437091fdf922c50785616fdb91fc99`, SHA256 `30d339a73d58fbe2479cd9a7a263cb8b925278b19433fc400673086ae8a05822`.
- Index 128: OAI.QAC.parity_lower_bound_polynomial_size; run 41528756706, artifact 13181292100, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_125_128_COMPARATOR_RECEIPT_LEDGER.json` blob `ede7d1182b437091fdf922c50785616fdb91fc99`, SHA256 `30d339a73d58fbe2479cd9a7a263cb8b925278b19433fc400673086ae8a05822`.
- Index 140: OAI.RyserCoveringCounterexample.exists_prime_eventually_counterexampleRank; run 41628507276, artifact 13227077916, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_137_143_146_COMPARATOR_RECEIPT_LEDGER.json` blob `0ed6f315f37d71a5ca7f78c13028344c13aa33f0`, SHA256 `fa99eea8a92fe98bb8717e02d1bb4b66fa2d24361708eb329216e5281e0a2625`.
- Index 141: OAI.RyserOdd.eventualOddFailures_and_infinite; run 41673019329, artifact 13248829392, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_137_143_146_COMPARATOR_RECEIPT_LEDGER.json` blob `0ed6f315f37d71a5ca7f78c13028344c13aa33f0`, SHA256 `fa99eea8a92fe98bb8717e02d1bb4b66fa2d24361708eb329216e5281e0a2625`.
- Index 185: OAI.UniversalCoverSplitting.main; run 42112027131, artifact 13453949747, hardened exit 0, explicit accepted False; protected ledger `evidence/oai26/wp01/comparator-indexed-185-187-20261105.json` blob `f54b1e72ef9a8baff549a641cc36739756c2f829`, SHA256 `50b7e38f41e95b3cd4192245e28b912279860f0f72a6fac1e9727ab653807aa4`.
- Index 189: OAI.WeakMTWGlobalSupport.current_main_convexity; run 42233751761, artifact 13511351418, hardened exit 0, explicit accepted False; protected ledger `evidence/oai26/wp01/comparator-indexed-188-190-20261106.json` blob `e43bd293e0a8a392fbefd456cc18c7f6dc8bd2ac`, SHA256 `28b7e16af7fb9908fce5fed7b8bac6a3e81c2842c236e22234fffba4e21182d4`.
- Index 190: OAI.WeakMTWTransport.uniform_biHolder_transport; run 42233756660, artifact 13514112732, hardened exit 0, explicit accepted False; protected ledger `evidence/oai26/wp01/comparator-indexed-188-190-20261106.json` blob `e43bd293e0a8a392fbefd456cc18c7f6dc8bd2ac`, SHA256 `28b7e16af7fb9908fce5fed7b8bac6a3e81c2842c236e22234fffba4e21182d4`.
- Index 198: OAI.randomized_quasipolynomial_mean_payoff; run 42292097591, artifact 13542085159, hardened exit 0, explicit accepted True; protected ledger `evidence/oai26/wp01/comparator-indexed-197-198-20261106.json` blob `1d8aff2dda5d683ef5db07c6d0b29de8184763cb`, SHA256 `d6c3e1630c5fa0bd6d89e24c1eb5e3b45f53dc83104df4ad8dd384ebc0d71d83`.

## Exact source packet manifest

Reproduce by git show REV:PATH; verify git rev-parse REV:PATH and SHA256 of raw bytes. This manifest includes numbered scope, comparator challenge/config, actual declarations and examined model/TeX files. Import dependencies outside retained set not independently audited.

| Path | Git blob | SHA256 |
|---|---|---|
| `lean/ComparatorChallenges/AtomicGaussian.json` | `48e8da7c902b866d6716f81386f2619d28f98dc3` | `d71d20b7017dc41a1c177550b066fa430c0a42c698e3c53254059c9935ff4723` |
| `lean/ComparatorChallenges/AtomicGaussian.lean` | `648c5a91452283eb94868bac124b0a46e16c41b0` | `6207d477e9c4c19689e5df96f485417ef4534a1ac8c5aed1cfdef8ec76ad303d` |
| `lean/ComparatorChallenges/BalancedRyser.json` | `5f4f500a43b5253b5e05221929b9c82f1f33f6fd` | `d62d108e667847e9b14dcf091270a2874098b18090aeb8b2958f406f4e2be6c7` |
| `lean/ComparatorChallenges/BalancedRyser.lean` | `9461a2049eb0dc02707e78b049d482211ecc8aa0` | `e7a164e1e36001b7ff280526d8b312734833bb7ada33f33b8978c9fdac2a8e66` |
| `lean/ComparatorChallenges/BiholderTransport.json` | `4d4bbcf0c97812a0cb50dd71c577ae69e7ca4f66` | `7c9eb6cfa8ef73414fd72772596c4289850e13af37fe0d2204e9823af97737f8` |
| `lean/ComparatorChallenges/BiholderTransport.lean` | `4f16cf778cb4550c5e0eba3d05c425b09248dcfc` | `0a01595c5b2289901b195b6a358e5c463146d6e1f3a106250139672bed2ff20e` |
| `lean/ComparatorChallenges/BoundedRecovery.json` | `3095af7c71b9f02176e78014ed14229861d4083b` | `bf415d887efe5963971791efc7b454bfd48c1fed5bad363b8d21b99c2a11f6f9` |
| `lean/ComparatorChallenges/BoundedRecovery.lean` | `dc79037dec593ee06aba18c07ecc774ef2802422` | `98f18329535c8721e16943c3edf930b6cbb4f7c4ee34e8be1d4e4a2b4cd0e6fc` |
| `lean/ComparatorChallenges/BufferedIsing.json` | `d13fd8c327fde144903dcb0c76e544495eb55f7a` | `2296f18939164018315c7f6c3372971293e6998e9b94633d388e7f2ce402ac3a` |
| `lean/ComparatorChallenges/BufferedIsing.lean` | `62e1e6dfbfc9de2646d4472857e64284a19fab97` | `896555f3cc44c278e06872fd16506d0be5d102753c64159c2f05666ab898a16e` |
| `lean/ComparatorChallenges/CKSBondiPenrose.json` | `b0d9ece889afcd5bdc136112396a78b0bbffe30a` | `3e7ee023cc5b46c7c17ca53e633ce692539c072d73e4ce1d1a51b3907b065e2d` |
| `lean/ComparatorChallenges/CKSBondiPenrose.lean` | `c6d896eef2d884e4da89b68a37afe7d67cb011b3` | `079b6e8e26bec3dc1c67cd4aacc0bbc2af008adef3615599e3b9de2bebde686d` |
| `lean/ComparatorChallenges/ChoicelessPolynomialTime.json` | `5bbf4246a23d110ce1783708e6cf32431db3ff94` | `6b7b0c476948208fa58011497df3ddcfb0d3ff08b7299141949da3240a21cf7a` |
| `lean/ComparatorChallenges/ChoicelessPolynomialTime.lean` | `bd3c72dce00153c675c2bd897bb1a7ed4cba9c15` | `bca543a0526a28dd9c3466e5fcb1278436580a63f45320ab315f3b2a410866df` |
| `lean/ComparatorChallenges/CylinderCovering.json` | `cf34af8012f871328f266767a207e62b6ccaa54c` | `cb64a312b6789a8b39ffb6879e344bebbc94808ec93d39fd57820f0caaadce23` |
| `lean/ComparatorChallenges/CylinderCovering.lean` | `21967ad0942869aef0115df93dc31793025e3692` | `b5322a9fcf803a0d62ebf05baf60bf38097f9fcdbcca7bf884d8d4eb940b3606` |
| `lean/ComparatorChallenges/EinsteinFour.json` | `f7bbf969070db3590f3348376ab5bd1e2cd4cf0d` | `acec5e9ae44fcd14df2fed34718730c7d83e99a8d246b048fef687259927ff21` |
| `lean/ComparatorChallenges/EinsteinFour.lean` | `acc8be93456ef1190b8e2f625eaa01b88c5e75e7` | `59fca68faef498fc234f83949e299f0d13b536e41d39273d134cf57df33f5673` |
| `lean/ComparatorChallenges/FKCRT.json` | `0a71a9a3b1dafb132b322be22be4c4982fd698cf` | `67a10e4cf12e99cc2b14bdb200c09a26de447d28882ea6c3e262ae30cb7846ad` |
| `lean/ComparatorChallenges/FKCRT.lean` | `6de8bdf8338daf8b10380195a55011dd7278e7e3` | `32becec9f280f36c7e0ba721fe9155802c08dcf459b5fadb8c88dee020c8604b` |
| `lean/ComparatorChallenges/FixedClauseThreshold.json` | `7897da92a1789760b0fb3759b095f61a9a95a686` | `a8c1f278e8fabc03ae3104ac329ec77fe32c98d67e7315cd615d9ad9ca8d5fad` |
| `lean/ComparatorChallenges/FixedClauseThreshold.lean` | `3d2f3438b04de4f842960a03718ffbd084b00bd7` | `1c7c2b8f17e74a725a859dcdd19f4ee4da35c38230dde825cb257e78ea18c39b` |
| `lean/ComparatorChallenges/HardSphere.json` | `86d10e93e2ed42548b91ac991775434084e02079` | `f6bf2751c5d19e070ca85fc664f35ff678c0112f54c65d56b576b0362214f0fe` |
| `lean/ComparatorChallenges/HardSphere.lean` | `8d6d8cdb24ca58dcdb60c6de7a02ae1e1d6bfd85` | `cd20c3a47cffa87359dade3ab4d69b625a5c15aa8d0c070932c968442e250b70` |
| `lean/ComparatorChallenges/Heisenberg.json` | `9415ce898936857c1bb55c48cbc08394b6f844cc` | `d0bb6369997304d6e50061cfdfa63acc8ff3d653d9cf21f148c8e3508b6ece95` |
| `lean/ComparatorChallenges/Heisenberg.lean` | `424dcf04cd29937e2846b951e7586dedb97ce2b5` | `e943ce9c82349d3555fc658b69cb65bdd9968f293b1f0a4e137cf3fb05ab2bce` |
| `lean/ComparatorChallenges/IsingFiniteness.json` | `e92b742c2f00e0287193aedd9f31457706ed6f8c` | `05055be2dfa31146c772ef39d632f01f5f0c2df5eec3eeb78b1dba0224121617` |
| `lean/ComparatorChallenges/IsingFiniteness.lean` | `0374f095bb59fa18877420d08d5696c2c9cb256a` | `dd2c0c85d60f2fcc732b9e15203a0db8c2d019bacde1dd1efbc2cebb79d908ca` |
| `lean/ComparatorChallenges/KahlerSplitting.json` | `60a69e89e1977b3a473525a79d876bba39f82532` | `2fc5188b55f267ee3b5ad418c58506cc180ee67dec646a6a6cb4693b483649e5` |
| `lean/ComparatorChallenges/KahlerSplitting.lean` | `b2a65c1ad6815602906d6c2ce11af6200942fba5` | `b162638c07040481a051d7e022965fba5f7181017d086f97735ed66477b9fc5b` |
| `lean/ComparatorChallenges/LogKodairaFiberNegative.json` | `ce98b6e80190efca2332a2bccb8c9f5383c43d99` | `8cb7ce0e8e694580cef7c45c3f1cf69e7bc2f494a236d7ac13eaac57616b11a8` |
| `lean/ComparatorChallenges/LogKodairaFiberNegative.lean` | `399a9de26676b0fcf9e7e89ae6b5e31474109111` | `b1a7cd8492a13f02998bd029cfea7952bf6a59344d3d67981e0d30059ef034aa` |
| `lean/ComparatorChallenges/ParityLifts.json` | `43b61fa49cb141ef49e5cd6172d5a03d8b77a9c7` | `fc98c2916c20bd6827c59c2b9272d1779c01fca4a7f538303acf2b9897a71697` |
| `lean/ComparatorChallenges/ParityLifts.lean` | `2ddf367a6965bf8e7bf4de999b50531ecf83545c` | `2989ada10696248af29b0300da5cae3272511c89e5b6956f161a9eb653d9f4ab` |
| `lean/ComparatorChallenges/PerceptronFreeEnergy.json` | `c25886ed2ea74a10813757dc99d38f03cc8a301d` | `f655696e1e162ca6207fa08575b34b911c4b2db5213f47f73e6ad78d5f5c27b9` |
| `lean/ComparatorChallenges/PerceptronFreeEnergy.lean` | `408c1b65ee5ce32896101e6892cfae34b0e50596` | `4760bb816d0b9c2e94c747dc3b4fe404f00a0a35671befe6bc11eecd1d72ca60` |
| `lean/ComparatorChallenges/PlanarPacking.json` | `f1575ad9294afa3c93c5507bbb0e3089c9f84d39` | `a6478817e442b8183a8d96b35b76d61a18505c1628bc8b64ac9032d5b37053f5` |
| `lean/ComparatorChallenges/PlanarPacking.lean` | `661041e8c9c991c54d19a54e1f9040efa7605371` | `6f2ffada083cfcceddcfbcfc01409e046d7fdb729994443d285cfd9552c1c202` |
| `lean/ComparatorChallenges/QACParity.json` | `f9f591355023b027e9c9f1de62c202485854d01d` | `249565edb570aeb09c2f923b9c6170427c531e02ce78f98bc98f464dffd51a5c` |
| `lean/ComparatorChallenges/QACParity.lean` | `8befca08a4e620cdc873f06efa0780f6955e1778` | `9fcf0b33c4236d5feed8a0f7c9b957fa2992cbe68759bf1cfac8e3e9e15d3828` |
| `lean/ComparatorChallenges/RandomizedMeanPayoff.json` | `293f8308c91f1423d36b711d7738262fdb95f89e` | `ff6f8b5b31fa7ee7fc125d6d652ceb947eff43a808b187dd6f8d3d5dc68f36b4` |
| `lean/ComparatorChallenges/RandomizedMeanPayoff.lean` | `cc70577163b98c4489466ec919a6985ee03397f1` | `0814324496e79fc843198a37954c4615543e7c6fdc09796f9f177c071a6439a5` |
| `lean/ComparatorChallenges/RegularParity.json` | `10d1700791431a1510c3690cb256ec1452f5d379` | `d1eaa46d6c9c8189b4d236bbbf0aee584991cac425b3ff63308944f059602d51` |
| `lean/ComparatorChallenges/RegularParity.lean` | `af6aa2abfaefc5766ad5676c02087278ecbc03e2` | `ad73876bec42c44fb5c28fb5f77c37d46d9344aa4eeaafd0bd7ea0f3d559226c` |
| `lean/ComparatorChallenges/RuledCovering.json` | `3a400c06f1989017a2ba24592301e84987e0456d` | `c32f7cf97d3d0233d1ea0aa1cf17e0332abd4ba14ee2364e26f273dbdb64ab62` |
| `lean/ComparatorChallenges/RuledCovering.lean` | `453e3cbc43dc28e8075c98cee588311da98cfde0` | `6ba3fc46efc5bdd9af99587c520db41a7831c21dd8ed852d222eaebcc51e3151` |
| `lean/ComparatorChallenges/RyserCovering.json` | `e35a0eb6789730d6cf32828f48c4cdf7371e9f76` | `496544b0aed472d462671c4902146331b0f0e4a4067ea1ba72a7a992f68d2864` |
| `lean/ComparatorChallenges/RyserCovering.lean` | `d57361e616da5348374a59ef77ac695a6a166fb4` | `ce109f1b71b5131eae54916ffb0aabd36a3b90eaf0780bf2a58afec1aaf4ebe4` |
| `lean/ComparatorChallenges/RyserOddExtensions.json` | `89d0069c0e2bd85ea4f4efdd6f5ac2f211054f0d` | `9333c823e95c9871e99e380ac379430f564dd6a030854ea62019057d4e8a2ce4` |
| `lean/ComparatorChallenges/RyserOddExtensions.lean` | `e41426a80f37da6ba537f7d9090a6ac467c99b97` | `99c41ea692d8c63e880c3119fa3a25eb4e04e96f775a2ccd632bb7fa9be37f9b` |
| `lean/ComparatorChallenges/SATComputability.json` | `4a92f97765737cd809d7c951fe3f6098ebcbbd7e` | `d1e92ee4f9784ea2e91c44397a217daba8b65bfb99ab51095e84e520e43b15c2` |
| `lean/ComparatorChallenges/SATComputability.lean` | `e53464102629dd92966153f26864fe82995a38aa` | `0d9757c58aec5ba367553bcb5e5ec542bfe564191bc9c9c9a3bf402735556643` |
| `lean/ComparatorChallenges/SATSharpness.json` | `af9e8972a1696b8180f0175384799cb40605d3dd` | `f30e2513645ba0cbd6c256b4ccfb339526e28684d4c36f5030c56515f1dea9f2` |
| `lean/ComparatorChallenges/SATSharpness.lean` | `31c865b89d5fee2f3b1e8efcbd4f4c95f8162304` | `ee5a15059201018a11142484b06e5475ff636df59b3f5a449fde9d60190f1593` |
| `lean/ComparatorChallenges/SATVariance.json` | `a59131c3efb38968d4e9c94c4bf34fc2ea974244` | `dddd3df175beeb43c836e900556a9b6669c1cd6821d66cb8b03202bedd58bb5e` |
| `lean/ComparatorChallenges/SATVariance.lean` | `5ecf51d98833741230b4421bf7e7ffa47ba45d44` | `8f93bd2b1d89a67b7c19ed9e52d713820344eaa8db1e7d811ed63437bc5b6f3a` |
| `lean/ComparatorChallenges/SphericalField.json` | `338e7b17f345c68ac6dedf9f31dc35d8da995b01` | `bb234cbc007683febd38776e1a1e9b5d75bccdc3458f02f22605d8ca430e199b` |
| `lean/ComparatorChallenges/SphericalField.lean` | `c9eb09392ed2f2362329c81f139aa4f13dfaaf9e` | `ef3f04dde24eabb911f96ca1ef9f5284c4065cdfe2d0dbb19e902df0657f64cc` |
| `lean/ComparatorChallenges/SplitTangentIntegrability.json` | `77167031e980a1afac9c3d6e3b3691e9141d2cbb` | `9b990944339e40468a967dd4e4bf49309286b4f8f2e6284d02fee9223c8de047` |
| `lean/ComparatorChallenges/SplitTangentIntegrability.lean` | `2814ba164e21d9eea00513eabd2a952c77cbb2cd` | `61d6bab5ef528a5835080f55cb8defc58697dff0877aa5650eec4a1ca333b788` |
| `lean/ComparatorChallenges/TriangularCovering.json` | `a6513114a7cc77398841a4b0ffe53593b1c03eb8` | `71f783b49d4fe18ad52b8b1a7f964eed690fd2717b8c8fc459502083c90f1b93` |
| `lean/ComparatorChallenges/TriangularCovering.lean` | `1d77c559a02feed7ab6917ca3669fea6100a3b95` | `4c9c1195d6f0a6981a8643e8fc9c864dd3e8384f86ddf512d3980ba32cd2c36f` |
| `lean/ComparatorChallenges/TriangularEnergy.json` | `ade9cd84320b2effaa4cb9fd109d45ea6a5f0c26` | `d906406365fb6c3f10692db01c9cda3b0215a011eab39d25ac9dd586bbead6d5` |
| `lean/ComparatorChallenges/TriangularEnergy.lean` | `7dd73651627729ecaf8917377b52daec63828170` | `af51979c7baecd3e9852637bbba29eff96cbb09cec84e15eff7d686f1a770616` |
| `lean/ComparatorChallenges/TriangularGaussian.json` | `6c88cf8f2127cc1606e9ac6063f4905809d55f69` | `31e7298b6f82aa5dcb36d19279c11160be0825dbf43de391f618a2037484dfe2` |
| `lean/ComparatorChallenges/TriangularGaussian.lean` | `43288229ab9dda9741e2984667aa851bd6b2b0ce` | `8654d0128126080c26a7e97bb8993fd934f9635d9373f6a0a69d3eb1fd857d4e` |
| `lean/ComparatorChallenges/TruffetCounterexample.json` | `e21e84c674b6ae3bd25a667caf8f13927eb2ec1a` | `5b6a0aaf8f27c927a9c0b6a07fb82f43b282c3265058616b0a58fed5eb212f3b` |
| `lean/ComparatorChallenges/TruffetCounterexample.lean` | `3eb883a84951d236945dd5aa4c66b4d641619c38` | `03fe8de8feab6eeb5144931898f079a0f900e695bf3f8c5d3de3dbc177e21169` |
| `lean/ComparatorChallenges/VariableWL.json` | `950e87ae11edcfbceb2d8cfcf4fa8e6c3e187b0b` | `b2c814639241677d868b80cc25cba1781729c98e37b84e96d9e708ab77d1a058` |
| `lean/ComparatorChallenges/VariableWL.lean` | `92252e2a6d9961ddc619833f9ab0be9f2d57d696` | `8cd7aeaafa699101ecda4c8e6370ed8880528af193474872fc6ffc854c9ffaf7` |
| `lean/ComparatorChallenges/WLIdentification.json` | `c0008253f706cede39936f53b21a992a98ab80d5` | `003541e316dd4046dc693600caed240103f02d8d504bcfcad9d7e18359280e44` |
| `lean/ComparatorChallenges/WLIdentification.lean` | `9e922ae71265a0cc363f3d24be42cc26fa8cd0aa` | `cc619aecacac21039f401499acb37521312e262bd092d5e0d465950cb8276892` |
| `lean/ComparatorChallenges/WeakMTWGlobalSupport.json` | `f0a8b93d8fe8975109bcf8626807998f7e488d5c` | `deb8a523598d086b146fe7908bfa641c4654f9f1c20e58b84036b1e4ee334385` |
| `lean/ComparatorChallenges/WeakMTWGlobalSupport.lean` | `74d786cf47e5ef9ab6d23491aa47ef9c3132420a` | `7cb7b3cb07bfd7a6ba8f2e289dcf95e7dc7b722a6b2f679a47ecec0da7e34f35` |
| `lean/ComparatorChallenges/WeisfeilerLeman.json` | `5e52feda9f499f0c3b3c462c845d4e8e1e897f7e` | `e90c30bd974d6bed64bb6d0d4ba63498d1a9e8d3ef761f9598424ba90ba005d2` |
| `lean/ComparatorChallenges/WeisfeilerLeman.lean` | `da205d7aff62b7573d0c34c4197b229af57ece6d` | `b541464a2729ed16e95cb44cbb15a4737a523c406b181d3e33f70dd53baadb69` |
| `lean/ComparatorChallenges/WitnessedChoice.json` | `1b08416ca1e343a3dad84e8415fe9225fd3ccd2f` | `756861e09ebbdc5cc3cf85c5314b605b6824b01e7cbdf66585e369d158b80728` |
| `lean/ComparatorChallenges/WitnessedChoice.lean` | `0f2828f516fb6d3e311b3742c6a013f01c69b45f` | `6297f602816521fd2736fffca11cbbc21c57f8ed7b887fa135bd553023726c26` |
| `lean/OAI/AlgebraicGeometry/LogKodaira/FiberNegative.lean` | `5ed8ceefd940ac5e068bfc0a87b5a5faf112a70b` | `1d664fa6c1e3d5cc70d2392b88d2415516a0f3e99333bf42390db2e12d7e3c9b` |
| `lean/OAI/Analysis/BiholderTransport/Main.lean` | `158c989788d426391320bf2ef17853ccafc4f787` | `9bf6adbcf58f16be43cd7838b0b990cde20aeb4be99962c510f1bf345bc2d1ca` |
| `lean/OAI/Analysis/BiholderTransport/Model.lean` | `c056d863d1adb401df60b5d113908909d0a9505e` | `982ad4575e8e32600877285fd2733fdc97d33c46a284ec0fa57059e269488ff5` |
| `lean/OAI/Analysis/BiholderTransport/Regularity/GraphInverse.lean` | `d5d87fe053e9a93a5f8cea3ca4799c26b6705190` | `0f50c7c0bc48ec129ff5ffb22653ecfa241563676fddf85aa75ef73606212906` |
| `lean/OAI/Analysis/BiholderTransport/Regularity/SampleCenterFamilies.lean` | `3199b41ce03f724b8a186374909b1c7b2631225e` | `3dd4cc6acc5ed403e39a9b6c93515e32842ff0f54b6f2ec976bc2e8fa90d65ad` |
| `lean/OAI/Analysis/HardSphere/Main.lean` | `3a2d1fc35dbfce61e520c824511b43a889f77319` | `82c5265ed1b834bbe800170c804379480e008071987a5037550efc8e2ad7f556` |
| `lean/OAI/Analysis/HardSphere/Thermodynamics/MixedCondensation.lean` | `06cd7e705083e2a2e350c32e496ee321353cab35` | `5a495a47d142afb4bcd9cfd9c028c0afb937055ee8aecaf32d40398e62fe1601` |
| `lean/OAI/Analysis/ModularRecovery/Main.lean` | `3ef00f674f85ff98157711e925cc117f2517da66` | `ce9071b7c18a05c055ff66a8ac24abf75745ccf3685cc2396c8aa55438ae2670` |
| `lean/OAI/Analysis/PlanarPacking/Main.lean` | `66f74b4b7791f6019b35f6791639c57330d42ba9` | `29543d3ab6317be9022f8b7dcf5c366167a90143a661a697eebba967425577c3` |
| `lean/OAI/Analysis/Triangular/Energy/Basic.lean` | `74d533d7830745af6e389a93d4b4f30360764b23` | `1b201a3f0062fc596b738fe2bfdc7b6dde60e9cdaade41e5821b3a8dd752f330` |
| `lean/OAI/Analysis/Triangular/Energy/Definitions.lean` | `e6b4375dca6e32afc774510101b863e3b1c7559e` | `c375b08fe541a386196bbeb291c56c2226455be68d1f7990a03c5d17aea0ff68` |
| `lean/OAI/Analysis/Triangular/Energy/Universal.lean` | `67105df7ccf22afc7930a13a56bb2128478982e7` | `35765ec2deda6020ae292681a4f56c6d73dfbcbdfbb7baa831e06e52dec82b1d` |
| `lean/OAI/Analysis/Triangular/GaussianMinorants.lean` | `4fc8755e2a961872e6656a0f55f19be7cf8ff706` | `37ffb2aae32f7eeb04831b60eb2f025d043e78a2e56218ca7c3950e573a81bb2` |
| `lean/OAI/Analysis/Triangular/Main.lean` | `7c673bde297afccf2f246051adc62a0b843eef2c` | `e15e37b9aea663262166041a1c739a7d7794e691fe849d621690a0bdae735189` |
| `lean/OAI/Combinatorics/BalancedRyser/Main.lean` | `39887116b60e29a001721da14dcc185b340bda1e` | `8a1cc753742638de861c6221b1c288961c13b165e34e341b2d6c4276cddcd3f6` |
| `lean/OAI/Combinatorics/BalancedRyser/Model.lean` | `55ce9c740658cbcb06c97d4c7efbde79025c0369` | `d0778f22435b92088383d3407d5216268b18fbe7c8a1f848a0b0923114f4e4df` |
| `lean/OAI/Combinatorics/BalancedRyser/Results.lean` | `0584f9f1db81b0a6601023569394a8ad23d34be1` | `d70cfd9554c15665bfc866a800a51fe0c42220246132e8393fc4aa2fd35791b1` |
| `lean/OAI/Combinatorics/ParityLifts/Main.lean` | `b199a12418a6f4dd4c658b8fefc06a403d9281dd` | `fccb4e68f4ab782985eb699dc98043ef0e1545dd90a95ed9962568ac605cbc9f` |
| `lean/OAI/Combinatorics/ParityLifts/Model.lean` | `22eaa32415141a80b4970f1644f87b5940eb82dc` | `686e211f4ffbc3dd1da6095871f7e44d903798bd463b747b8e2dcfba1446a7a4` |
| `lean/OAI/Combinatorics/Ryser/Construction/Main.lean` | `20f5b060cf3cec3ffcd2086395ded1abcc5303be` | `a9e07fc87c05c763788fd6db62a04c8a18c612dfee2d6eaf5498f03d017a783b` |
| `lean/OAI/Combinatorics/Ryser/Hypergraph/Infinitude.lean` | `fcfd1cb1a2341edc323f48c82f8a8eb72d7b7fee` | `a057e4e0226e1f045b0478a5338a91d4c7e95de18d51695413272724a6599769` |
| `lean/OAI/Combinatorics/Ryser/OddExtensions.lean` | `3ab8a3a9bc6270a76acd4c4edf9af8a98ef5d00d` | `4388f75221f7512901e2e7f2e652aa2072f09218653ba448546e86c2f8a4b49d` |
| `lean/OAI/Combinatorics/VariableWL/Completeness.lean` | `c9f78446e0227ee2f69a0c65489558439a12becf` | `72809ef9fd3cd9b529a4ed5beeea848620f69d4cc80a2e552ff5991900e7bd42` |
| `lean/OAI/Computability/MeanPayoff/Model.lean` | `fdde7d3b469f8a0f10b570d54a19438d1c03ad08` | `aa7f21cbc324771b2e92d4096c45c1465e0a17b1c8b013e7048830dbece76f24` |
| `lean/OAI/Computability/RandomMean/Main.lean` | `3a704090bf1117948a4afa153266b55f20b85e13` | `6305408e6a1aed02542ae3bbac9d46f4be8ee0ff6ace61485259a176e1ec8c04` |
| `lean/OAI/Computability/WLIdentification/Main.lean` | `d704f56aed13a99407cbb766f2e76bd0241010dd` | `c830b025b73c5233f92203ca6398261660206001841b986912b87dc6529d6e1b` |
| `lean/OAI/Computability/WLIdentification/Model.lean` | `3a3c72d6eb14b3e89a4df8d040da448914afb817` | `d729834ecdfc319f4d5ddaf60ae8eb85cf759c1d189b596365d13240cf8bf3b8` |
| `lean/OAI/Computability/WeisfeilerLeman/Main.lean` | `c34463d137ca2913e7af29d80d365c9c88936e1b` | `6acf33707434d0cc8a7bac037eef90f85f400b43ef7c81332c25bd69bc6e8492` |
| `lean/OAI/Computability/WeisfeilerLeman/Model.lean` | `54469074636ecf8c52d3e7125dd8c759d257f471` | `7201f18fdb292585cc93adac0f8554f972adaf10e97f46777d9e7a8bd94a7379` |
| `lean/OAI/Computability/WitnessedChoice/Main.lean` | `2134c38e29ed9adb78a4b51c8ded2ddba055e85c` | `0a2723be484cd4833694bc1f581841fa85cdc4ba39761ab32c672e9411c44128` |
| `lean/OAI/Computability/WitnessedChoice/Model.lean` | `1166b735b233b7880917861731b6653f55f109d6` | `17e5bcb526b0eaea9241fd6b69ee616db18da631dd5b681f33638d67f5a31aaa` |
| `lean/OAI/Geometry/CylinderCovering/Angular/ConstructionDefinitions.lean` | `952b424a4397f373451a7ecfcd57e89efd266d02` | `a682bc588668b12f66d876fa714ea62acf1eadbe1556fb0423227f56cf2c52e8` |
| `lean/OAI/Geometry/CylinderCovering/Convexity/GlobalDefinitions.lean` | `3bd09c131f4b3e961e0bcd67ae9fc67d406e20ca` | `d475c56513682f3b0856f7d2af589e1b52e00f7ce5b0f798b6bf3aff2c210b5b` |
| `lean/OAI/Geometry/CylinderCovering/Main.lean` | `5b31ad7fc33f060b002f855b45f08059aa34c026` | `9b8b3b2fc0bc2e15d0969a62534ee2c41a19883b2e6b62c0a1bcf17abce519a8` |
| `lean/OAI/Geometry/CylinderCovering/Radial/SweepDefinitions.lean` | `1388733493d674f2b30b5344df1f708881f01f18` | `0e257ee643fa053a0750ec6f0485e659b9bef1ad8fa63c437cdd130be28030b6` |
| `lean/OAI/Geometry/EinsteinFour/ActualModelIdentification.lean` | `14ce13ca227d7e64d9e60e05be533b25eac0420d` | `89795a05761df0e0af00eec8488e373b2dffe04fb5a9ad0fab4d44a9bb117d4c` |
| `lean/OAI/Geometry/EinsteinFour/Classification.lean` | `130f11a01322641db42dec87487310eb80955489` | `6f0af813f2f3fff9be5313d25786b9e7ace4474eb2bfac093cb931f5427af07d` |
| `lean/OAI/Geometry/KahlerSplitting/Main.lean` | `d849609f2c19f7d22f15ecf368c048782589422b` | `6f27fd9bca424e51f6ecde437a51472f437e192a7e8251a571f9910443dbf875` |
| `lean/OAI/Geometry/KahlerSplitting/Model.lean` | `becae705694606f11842fbe4e07e0e83a96eea35` | `afb08b74cafb92ba744eb337033bf9fd77ad7ee034c11b115f647f35eb9913dc` |
| `lean/OAI/Geometry/Relativity/CKS/ComparatorMain.lean` | `e8bdca73caeae0232f9fb1a099400f3b860baef7` | `cd675eecbd6ced8ac49a9a7656c8100a514b3c919c3d6c862cf4ad2f2fb8f43a` |
| `lean/OAI/Geometry/Relativity/CKS/SourceReplacement.lean` | `b619e9e0049821f4fe8faefe0821360cbe568bc8` | `9b6af06b26e50e9059da923ab41b963d867af181d939d183fddea6a379e9f3bf` |
| `lean/OAI/Geometry/RuledCovering/Main.lean` | `e47148fb07f1ac3a049bdf5c36a7645a1e5597a1` | `f5b62d31494101783afcb976cab975eabe8cfd16a0d764869db4d6caffb0cada` |
| `lean/OAI/Geometry/RuledCovering/Model.lean` | `8cc7ff2ecafb6c75673de55c571adbe9aac04e68` | `b353270569603d5d0c866249a98615c6cf6eb94257dada2b771620a41e05b91a` |
| `lean/OAI/Geometry/SplitTangent/RationalVariation.lean` | `3648fff52dfaed1a0cc5d8615a37b92703166bd2` | `58b76426cd29f29d4363a56266253772d4a6a64de71a34ba04951ff5c4f672d1` |
| `lean/OAI/Geometry/TriangularCovering/Basic.lean` | `21697e5a6fe4e63aea9b8d8af64bfd6da399782f` | `85de512b9afc6954278ff4d75b340a0725ceacbc1c4b5385ce4583ed04cac11d` |
| `lean/OAI/Geometry/TriangularCovering/Main.lean` | `f933958dbfc844c24e6d201d09081c98aa50837a` | `bc8abfd3663c15e7259abb72b7e40253ac58ffa4194c714e53157de0bf87955e` |
| `lean/OAI/Geometry/WeakMTW/Convexity.lean` | `f121572eb54853e3402484d36761a84591e6ef60` | `8e48dafc02f24b0eeca65e202be53cf0da0c8f04ee90811f455ba03b90368ab6` |
| `lean/OAI/Geometry/WeakMTW/Main.lean` | `e3eb8d7133864520aef04513c74059579a98f683` | `611a41083c6068d0897e25be171d11bf7a97a8daa70fefeab59de31961dde2c4` |
| `lean/OAI/Geometry/WeakMTW/Model.lean` | `b3fc4a68dad433873c55ab6c7862fba7ace9f274` | `7796975fe15f9ef94cb429465a12c09ed447ecc65546d5375e03a5921865be8d` |
| `lean/OAI/InformationTheory/QuantumCircuit/Main.lean` | `56c7d2410e355ff9f2791d30c0685c196ada7750` | `f931b61524d945833585d192a9fed47be69182b99c839a2fab2ce5798267b9ec` |
| `lean/OAI/InformationTheory/QuantumCircuit/Model.lean` | `2f705820e77dadbeabf471d91c9dcd33f875840e` | `8bf27366b2a5be833eafecb71bdbb121974e0847497da027519a6b429fa06e51` |
| `lean/OAI/InformationTheory/QuantumCircuit/Parity.lean` | `b2a3acffd4e18de89321b89b6f58918c849531d7` | `1f9da848f91ade74b27bee9a8c85ca0f94fc4505f6b7b731f41b91f78adb2ab8` |
| `lean/OAI/MathematicalPhysics/Heisenberg/Main.lean` | `0922ea6326813be49122e971abd3090e9f9814d1` | `7da9e12ca2a72bb7bf46938aac31dd0ec2c48ecba45eb3f903677cbdbccdc612` |
| `lean/OAI/ModelTheory/Choiceless/Separation.lean` | `f286a0e8c78aed6717e3f82df085cada632c6868` | `262fb1f518fd36107152e73ba19054a61d32bdcccde3fba7a008f4895aaa9a98` |
| `lean/OAI/Optimization/Tropical/TruffetCounterexample.lean` | `81050a8f502c5f87c1bdf0f50d2a76dedfbff204` | `664e7e15fb93e5ab788ac77fcbae1b9ab19e55ca0e9a9a5dee5f92d8d198cd1c` |
| `lean/OAI/Probability/FKMaps/Convergence.lean` | `310f82b6367b6366944f43920f461e71f7887a2f` | `eeaa6fbaa11549a0e5de2734a5ed52e9bcfb57baff19b2eab7673dcc723c3c85` |
| `lean/OAI/Probability/FKMaps/Model.lean` | `ff39b1bd36356a0ad111f9bfb551b7ef85379272` | `3dba1b6a51d26213799b6dae01d0c244af1ec4a5e4f7cdd61c9c630d032340ea` |
| `lean/OAI/Probability/Ising/Main.lean` | `f102005440ab4657a7e8d78a131e564f1df7e3fe` | `b356dcdc126de4d50b4763fc2d55952e07f4c3e0a57732e7a6a813c30b11d1f2` |
| `lean/OAI/Probability/IsingPerceptron/VariationalFiniteness.lean` | `1a9a8442c4214f42975a38a85f0901573395a6ec` | `adb8ddd40afcdf0f1d2cbefe19dcd189a63673badbba080865758cef832e06c9` |
| `lean/OAI/Probability/Perceptron/Main.lean` | `1d8114c59ca04ca78a686655d22babf0c94d14b2` | `c239a24ff58c600160ca8d6672031a105d3842db4e96448fd3a671ab1fe8b619` |
| `lean/OAI/Probability/RandomSAT/Main.lean` | `30540d9a10c1d86955b05f15e1fc2c2920b37176` | `51b6a1c6010768a19f54c2c1e5983cc8b59359259d7ecc6045b09575e1d56b8f` |
| `lean/OAI/Probability/RandomSAT/Model.lean` | `2bcac89162b8772cf4bbe68a9adad7d7f264638f` | `b40f7cbd50cf2d301fda3b19ecafe8a9c571667ae5a4c855766afc1217ae35f5` |
| `lean/OAI/Probability/SATComputability/Main.lean` | `12611645c42456aa9bddacc38b9cd017ff95e3d6` | `faf2c833fec08e8344a4a1b1f3004268b87181c6d15c9fe11cd14ae254b731c4` |
| `lean/OAI/Probability/SATVariance/Main.lean` | `7a4532a058a40fb9581ba64bb218e76d24c8e36b` | `8d0e9b1a8caa70d680a18ceaaeb2fb5edcb4f1e1ce2e1582f1297b6e000d3643` |
| `lean/OAI/Probability/SATVariance/Model.lean` | `f3f3bc4ce0e32c4aaa26dcc31de95999bb0d32a3` | `071b18dd85a659895b171b8f2881c567457f5412a123c63f2621483119880929` |
| `lean/OAI/Probability/SATVariance/Sharpness.lean` | `5781bfeb6607e57757bace59a569484775f4fb58` | `957a79e314523ab4d9599b574b23bd31abd48db18bf6d6ad6b391330ec222498` |
| `lean/OAI/Probability/SphericalField/Main.lean` | `fe2f41ed61aa3ef1f90d3a923169d22bbf87e1ea` | `ac7e99a7aea2ef933b2df130a9c8795ba96652f095c6449cdae787397a768df2` |
| `lean/OAI/Probability/SphericalField/Model.lean` | `e98b78b6e6f506a068d8d3bbaf0728e01d4d2dc7` | `c3a3d34f9993ae35858a8af94ad38c93e74cac2a26efb8775ea7d670c10c566f` |
| `lean/docs/033.md` | `f3524758d7b3ab1688df48551dc2bce8d817d5d0` | `ee8a912ca3648b62b35421d7f540e74dfaae0f9f6016ac0e6f4db2fecc67b330` |
| `lean/docs/052.md` | `510edec7a3f990c7f8ab25bd214c19f4f1030a0f` | `af28bd08cd595238706e7d9bb314b4b86cdb29f65eb60f5c71edda2b2f72ad1c` |
| `lean/docs/090.md` | `6ef2b6dbb33cd23f6a6a82a509003b3707427b71` | `d349dc455d0c4c6621153f61ca639dd4932f0bbcb8fc5508e2a1805b95f6de26` |
| `lean/docs/100.md` | `15ce0d568caa0538de2a8aab35bf3822260424d6` | `6a19f5f806b650953329afe5d6226323c6426c63f4ff13d4b8afd6576f03f39e` |
| `lean/docs/104.md` | `65cebab021a088b1f33434be79a1316be6a4b512` | `cf1767b94264352e1d103549f54b27bd9d734ca4f19447b5aea540928fad202d` |
| `lean/docs/133.md` | `bd1d08cc0f4623af1276fbe4588de00ddff81156` | `588164c3fc9150333108918c9644c521cb905d21f0bd641a0fd6cf4f1d83181e` |
| `lean/docs/162.md` | `598ccda6d875af9faf2e568589d074a00960b683` | `f9e326e1034087151388c22c6eb6047cddc576848042b1ccee926e1cba2f0e9d` |
| `lean/docs/211.md` | `b6a3cc8d15093310ffde4c611750d809d866e9cb` | `24ccc371a8f51e27614f5009dfaa1694c9a1529a1e1e10e651f1969010ddc31f` |
| `lean/docs/218.md` | `6feb544826f55a49569828ffe41cbbcc197b97f1` | `1e56cf817147166594130cac3a34c1f559754f8df664ab950d8967ad3ef04423` |
| `lean/docs/222.md` | `e5e3b913b789e243430257f54d9e9c5f6378e1b8` | `3edd641684ef6c65973f830ea2a31d9d33aae077c73a2c60d3e93a527449fc98` |
| `lean/docs/235.md` | `5974e018344467e649fc50dc4f46e06703b2c6b3` | `9358e46cd9f3104ceaf11000d5afe3eac26c48bebb7329f1a19fc5d3c55e987b` |
| `lean/docs/243.md` | `107bc77eda4fa98af2252539cd189a621188001b` | `6a3c435ae959a77a239d73802b178acae826a9577a4daf51de136aada4e93ed4` |
| `lean/docs/260.md` | `10b828bcc4a7bbfa89e30b209fd8d83fb8890dc8` | `4780482ca9c7f7c38ffc9fab39443e0fff155e31dbf29d6380d0b5f6b1b1f16f` |
| `lean/docs/267.md` | `c1cbf6be21bfb41bf18c72eb2174280879f3b38f` | `f837b2fa9bf1421d74b51e418518c3968e7bcdc78d8e90ae08b12fe69f0002f0` |
| `lean/docs/271.md` | `962cc2b8d52fa2cc986aa493ad03cab241fe7f68` | `a3f93c62adc355080af9fc64ced806c979f5abd41c7359749b1c55ef8dd5a883` |
| `lean/docs/274.md` | `ce7dfdfdd23adbf658a561b00bf5281fd1f8dd54` | `cc8ff09ace647040cacb042901d0796a1e1f0fb467f7737ef5d98e824b83148f` |
| `lean/docs/290.md` | `3cccb68ec70fcd48b307dea633126cb0884ef96d` | `5a2c09d9434539f1f131dd67bde02d5dae822e76d7a611b1c95429bb6d016f4b` |
| `lean/docs/348.md` | `0a0517abbc25c2fd102ee574c7b159858785e6a6` | `2e9f4a1202e52b6a96a20ec69a3ee3a9e4085af617f882ca6bd1441bf28f85e4` |
| `lean/docs/360.md` | `df390e9b0413040cf5c95de9adb559e1d21f5a43` | `36af7a15e7d017d426bf0b9b6468f43d18dc417ffa0715d39bd515472d8423c5` |
| `preprints/A-Charged-Reduction-of-the-Spacetime-Penrose-Inequality-in-Spatial-Dimensions-at-Least-Four-October-5-2026/build/sections/01-statements.tex` | `d10cafb1cfd94a9fe6601130542d0321f92e849d` | `0d9a031e301d3b9910fe6f1c7ca264756ab146c740abcbb796c6e8540aebb98e` |
| `preprints/A-Counterexample-to-Rysers-Covering-Conjecture-September-23-2026/build/incidence.tex` | `085724f311bcda6ddd4c110201fb61f2499b8b9b` | `13541b7f629311105e8ae9d8bd5a4cef7ee49bf4d6319fd31b5518165e738b23` |
| `preprints/A-Counterexample-to-Rysers-Covering-Conjecture-September-23-2026/build/paper.tex` | `141ed64572de469c899d6d12d21790ee066128fa` | `7a26a535b25a0189d97fa1ce61e85d821f82a7c2a511b0fe11ac356f04ec4b6a` |
| `preprints/A-Limiting-Satisfiability-Threshold-for-Every-Fixed-Clause-Size-September-25-2026/build/source/sections/convergence.tex` | `d174e828fd0d10f31896f27ef983ba8dd2ccdf16` | `12b4135beb50ab8ee9be8271abc1ce8d2ab6f560cb466592f0ebc242216d8228` |
| `preprints/A-Limiting-Satisfiability-Threshold-for-Every-Fixed-Clause-Size-September-25-2026/build/source/sections/introduction.tex` | `3242f011a4513e5e1dac217733af1279270a3228` | `d73291596da44658b40557d8623dab9af385a43cdc2ab8575651f505a03d50bb` |
| `preprints/A-Linear-Clock-for-Random-Walk-on-Tree-Weighted-Planar-Maps-October-5-2026/build/sections/01-introduction.tex` | `b1ed7b8350412af684ec023fb752a47716345c7a` | `f3037597fa46851ad0f91719599d16aabc0cccaab23df66a0244a4be7d491714` |
| `preprints/A-Linear-Clock-for-Random-Walk-on-Tree-Weighted-Planar-Maps-October-5-2026/build/sections/04-energy.tex` | `6e0031e25b6fea9ef17432b56cf7e5fee1994aa5` | `fab84718a386c5fc3f3ff1ec6f952d5652e3d9b8b625dc9eb400ddd3373ce2ee` |
| `preprints/A-Linear-Clock-for-Random-Walk-on-Tree-Weighted-Planar-Maps-October-5-2026/build/sections/05-sphere.tex` | `10840441ecd202474118c36eaaab25ce7d6a3899` | `1940a73545b5755ef92bbe92d6500884ef9073cb91776f7c3c5075bc372e5ee8` |
| `preprints/A-Low-Space-Algorithm-for-Worst-Case-Subset-Sum-September-26-2026/build/introduction.tex` | `b40bf9c43f7d8e6ee7596a54ef0d03e0bfc10e94` | `36be7da587a332a23246d5ca9c19a4ed9f855886481fba44c10780a5710450aa` |
| `preprints/A-Low-Space-Algorithm-for-Worst-Case-Subset-Sum-September-26-2026/build/separators.tex` | `cc311dd89785f7e5626893a958c7f630246be6a4` | `825ff2fca37dd3cd4a807a6774ed5b71e8af455b3207bc6333122a9e313a2e14` |
| `preprints/A-density-uniform-condensate-bound-for-dilute-Bose-gases-September-27-2026/build/sections/introduction.tex` | `f9bc72e44db5879ddf4a05179ae72fca4e46c8dc` | `58ba2c4e53756170040c8dfdfd66a7e89a17416861fda352dcf8ef5d2d6aa689` |
| `preprints/A-high-arity-counterexample-to-Pixton-completeness-in-Chow-September-24-2026/build/sections/01-introduction.tex` | `bfa29bfa7ea899b14b27360ac697e65c220890b4` | `c20517004f3a96ab331bb22428986f28851792319a601f842f66a8b9bee4d0e9` |
| `preprints/A-high-arity-counterexample-to-Pixton-completeness-in-Chow-September-24-2026/build/sections/05-quot.tex` | `02db5f6821a0b577a8871bc6407b03619c4f0eb0` | `f28582343689fdac296d2c8b80a6fd035a8f44286794973f5e1a955645c203c4` |
| `preprints/A-local-Penrose-inequality-for-conformal-perturbations-of-Schwarzschild-anti-de-Sitter-data-October-5-2026/build/sections/01-setting.tex` | `aa2dc7e1983ab5cd70b56d0323bc9c4c429a0a39` | `8ef1537125320e690dbea7d8b95e98c0b27e81e15905da6d9aa78ef7033dc62e` |
| `preprints/A-local-Penrose-inequality-for-conformal-perturbations-of-Schwarzschild-anti-de-Sitter-data-October-5-2026/build/sections/04-quadratic.tex` | `4ff0c59b7d5e8733b8ae94218236a69ec1ea3c97` | `375fda8fe2b3bf744639a9fbf0de69d3cb4ef4c6f0660816f351b314440af743` |
| `preprints/A-sharp-Fourier-certificate-for-planar-circle-packing-September-23-2026/build/sections/introduction.tex` | `9292ad7549152501aab97208b24a8be0a3f89391` | `dd16705680392b3c9113d18843a7615559f842dd35de3b9aacc02400aed2cfa9` |
| `preprints/A-sharp-Fourier-certificate-for-planar-circle-packing-September-23-2026/build/sections/normalization.tex` | `c559a6037b296055211ffc486eeb412b1c5f740f` | `b7d75f5c8462ac154c38d11e19b1f32b323104fcb627b45b727e2cacd68c7435` |
| `preprints/An-L2-Einstein-Gap-for-Nonnegatively-Curved-Four-Manifolds-October-5-2026/build/source/main.tex` | `cd6105f33aea5f42f658b2e13edaf6579c21eb63` | `12b4e8a446dc529b200a052db52570de27eb77e13e39ef6c28827ef8b3cb6087` |
| `preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/build/main.tex` | `dad316cc2ad861a7482d79b46b6f840ed83d2a5e` | `bfa619a454d49596b65f310f0bfdce3ae3f5ed6545bd9058d0c6316843ded2a6` |
| `preprints/Area-controlled-end-replacement-and-the-Bondi-Penrose-inequality-in-the-CKS-class-September-27-2026/build/sections/00-introduction.tex` | `22986df03bb81f4a4fcb8cd8c385f4f95d16a4d6` | `db6cc2c019c7f5134cb6c1b640174a398f70f7df1a6839c979deb4ee00cf62e4` |
| `preprints/Area-controlled-end-replacement-and-the-Bondi-Penrose-inequality-in-the-CKS-class-September-27-2026/build/sections/04-transfer.tex` | `081284afa39e3ff6366714f2c38c3ce255798875` | `ca5b96eef4b757ae07c4ecf05ef18824801e09d50d3ab256784cfa7c7cc1c253` |
| `preprints/B-semiampleness-for-compact-log-smooth-Kahler-fibrations-September-10-2026/build/sections/introduction.tex` | `627188fbb857aa6fbeb2394dc24363b1aad49f29` | `8641825c0fda86a385410392f9ab8b9f420eafbf229f363f158c3cb51aea4ad7` |
| `preprints/B-semiampleness-for-compact-log-smooth-Kahler-fibrations-September-10-2026/build/sections/orders.tex` | `0ebd258ad6401cc9371896512a984eac1fab0596` | `a168e8eb71580a1dd075b47ea723634af48594d6872e618274f790bc8827cfb6` |
| `preprints/Balanced-Counterexamples-to-Rysers-Conjecture-at-Prime-Orders-September-27-2026/build/deletion.tex` | `e1fbaba7646b1fb908c09f6d55fe3d73b2935e1c` | `f9da8a4fe3c1132335957065f51a7dc78badababe10d112986534e5d5b3599f5` |
| `preprints/Balanced-Counterexamples-to-Rysers-Conjecture-at-Prime-Orders-September-27-2026/build/paper.tex` | `93b277615495c01754b4575b045cba89a95f82a1` | `d81903d7e59cc37d6bf064cd56a889a39f17680230b0fc53a25587db9d62716b` |
| `preprints/Blochs-Law-for-Finite-Range-Heisenberg-Ferromagnets-in-Three-Dimensions-October-5-2026/build/sections/01-introduction.tex` | `aa8f7dac3b18ef0b200bc59d8349fafb03db0ca5` | `9c6a45a7a4d564f6cf007d0f742fb1c15c35bcdc74bac0e7ab16ae5b81c0aaaf` |
| `preprints/Blochs-Law-for-Finite-Range-Heisenberg-Ferromagnets-in-Three-Dimensions-October-5-2026/build/sections/04-bootstrap.tex` | `d40c16d007103d335c1317c0394af374f688c264` | `1601b263886366a0aabd02a13acfc0b704d142cf81d05fe8e06b6f59bdfdcded` |
| `preprints/Blochs-Law-for-Finite-Range-Heisenberg-Ferromagnets-in-Three-Dimensions-October-5-2026/build/sections/05-returns.tex` | `609e65660baa3b087926e020cdacd6ed93823126` | `d7f2b758dfb463aa85a9fe0e42a70060e38cee74c153f1add263d3e188976ebf` |
| `preprints/Bose-Einstein-condensation-at-positive-temperature-in-the-dilute-hard-sphere-gas-October-5-2026/build/sections/bridges.tex` | `f9b0a15053f995c064d71e21c3c2799c1bc6276a` | `0932838a57c755d9aad32750df91bcb22024117b1fafb6ef5c575e20ecc95222` |
| `preprints/Bose-Einstein-condensation-at-positive-temperature-in-the-dilute-hard-sphere-gas-October-5-2026/build/sections/introduction.tex` | `aa85a79a0b02bf5a725492283c879ee952ae7d88` | `2802487ab3475b58dda8610df0cda9ee9acb81e2774cbac5ae0d81c1cb16156f` |
| `preprints/Bose-Einstein-condensation-at-positive-temperature-in-the-dilute-hard-sphere-gas-October-5-2026/build/sections/setup.tex` | `3b5bdb47f6e2acee25cc88362ee1dd1aadb449c4` | `b8bbb3473904b4963ede1842eb03186d780d187867c5122e24b2a3094f561b68` |
| `preprints/Boundary-graph-deformations-for-the-spacetime-Penrose-inequality-September-27-2026/build/four-transfer.tex` | `182fb549267321a5400829d26549c4e354a76ef9` | `1968f3ac2208fa559c435dd2517c5adeb25de155eb9e1ba564a1c77ef89e39e2` |
| `preprints/Boundary-graph-deformations-for-the-spacetime-Penrose-inequality-September-27-2026/build/maximal/maximal-method.tex` | `4a01023ce1aa625d4b0c1816779cf585335d7340` | `c4174eceb16e910963aa7f795a07907c642a2f952a365c5c1412272f0d1a5a3e` |
| `preprints/Boundary-graph-deformations-for-the-spacetime-Penrose-inequality-September-27-2026/build/neutral/01-domains.tex` | `8f60bb6c58db24c8d3e0b240c15809f232004e87` | `564e228b47ea7e5021ae54c50d05a74eb9bdfe36a62617862733f795d03c9c25` |
| `preprints/Bounded-recovery-for-modular-spectral-averages-September-23-2026/build/sections/01-introduction.tex` | `53dd240a283429879786ab7425b27e225f134a70` | `9d5ef22fe14b8ed93ce06535863e9730bf81a9e0e47987d80d045a3def2df244` |
| `preprints/Bounded-recovery-for-modular-spectral-averages-September-23-2026/build/sections/04-bounded-recovery.tex` | `858e94154a50b139e19ef5197606c34c7f4e0b2f` | `5a1da03164d87cffec95d632315ae5f9e03d8b437e1ecd1ec508ef37b3df1457` |
| `preprints/Brownian-continuum-random-tree-limits-of-finite-Fortuin-Kasteleyn-maps-above-four-September-24-2026/build/main.tex` | `38abb881a5870eee148c38e4cf8271560b9d102d` | `ecbdc05a00e40dae832e8de4d301150ff9bf947c0db022d027694da284d0b838` |
| `preprints/Brownian-continuum-random-tree-limits-of-finite-Fortuin-Kasteleyn-maps-above-four-September-24-2026/build/sections/trees.tex` | `4c90d76c79f976ce95d83d396b4a19b17680b359` | `630e88b02a17e32be0cc403cd604428c869b87f096233009900c0cd7c651cdd8` |
| `preprints/Buffered-comparison-and-stopping-band-resolution-in-critical-Ising-September-23-2026/build/sections/descriptors.tex` | `48b04fa897c0367ffc6b6c727847b10fc5e3d764` | `218abaa47654f43249326b1e2906228263525749ef8d9e0dc8c49e1f8fe65c23` |
| `preprints/Buffered-comparison-and-stopping-band-resolution-in-critical-Ising-September-23-2026/build/sections/introduction.tex` | `b53b43103eb4d171d0b27caa632849b462ccf1ab` | `11706c3173806b011f2426250e1c97e85ff74affd91f8ba77ced2d486383a18a` |
| `preprints/Canonical-conformal-limits-of-subcritical-FK-planar-maps-September-24-2026/build/sections/01-introduction.tex` | `090a8c94794d59068a51ebe45e73bd106fc5d162` | `5349c5be1062f2c1dd83af05710b1bc59a8e0f1b7189f470992f2a1116223bef` |
| `preprints/Canonical-conformal-limits-of-subcritical-FK-planar-maps-September-24-2026/build/sections/03-encoding.tex` | `b41a638bac6d4d733c3703552a590e3780008be4` | `64467af4c54ba5ec44f73a1a7477bee6e21969ffb6299d89e71cee8f6ce36d8c` |
| `preprints/Choiceless-polynomial-time-with-counting-does-not-capture-polynomial-time-September-23-2026/build/sections/00-introduction.tex` | `dce1925dfa627c6eacd46c54b1f11d8d4de4f56b` | `78f94ddd2d558e23256a898d3e217bd38d5d270d7f1fc6e939418a686b2e112e` |
| `preprints/Choiceless-polynomial-time-with-counting-does-not-capture-polynomial-time-September-23-2026/build/sections/03-support.tex` | `b3d1b6f21122961d8df5873ca619bbca502639de` | `aa234745e62400aa4c59d3fb436efcc46e753059aba0f71f9577e6091b927abc` |
| `preprints/Computing-the-Random-3-SAT-Threshold-September-27-2026/build/sections/closure.tex` | `e9ae2c60c0cd0a6b63e5636b5813f15c84f2ca8f` | `db3f14e5aaebacd504503176ab43e0d1b730133ccd180600019d786bd417ad18` |
| `preprints/Computing-the-Random-3-SAT-Threshold-September-27-2026/build/sections/introduction.tex` | `12ca1e984e69c16200889acf8b0633b228e15a06` | `ce097bf0270147675456facc16237707e48a6cff8bd21fc1e5b51849600ae58c` |
| `preprints/Computing-the-Random-3-SAT-Threshold-September-27-2026/build/sections/probability.tex` | `146da76420f840c5945f35a037d6dffd0bb7366c` | `2995ca7a500a40072f4401e7b613990bba904e3bc85884fffccd8a33a9b5d37c` |
| `preprints/Conformal-flow-and-the-Riemannian-Penrose-inequality-with-minimizing-frontiers-September-27-2026/build/geometry/geometry.tex` | `5bdddf1f28542b9b9634acadc233c43432446114` | `9bbb410eb9681212fdb3f92e1e20476ccc817090fc86a7c49dbc78f8e86ecf7c` |
| `preprints/Conformal-flow-and-the-Riemannian-Penrose-inequality-with-minimizing-frontiers-September-27-2026/build/sections/introduction.tex` | `06b1c3d06ead60ffcca09b86f4ca66525bc6b0a6` | `62542fc2e1bf2d117f2bcf0061d11a10892863e05a62132719fa886cfe64701d` |
| `preprints/Conformal-flow-and-the-Riemannian-Penrose-inequality-with-minimizing-frontiers-September-27-2026/build/separation/regularity-separation.tex` | `a753c896631885056262838678d65091caa81b69` | `93a22b2d9f7b9e918e093a14316a689f3d330e311194dcc3bbbf282c13bcd585` |
| `preprints/Conformal-universality-of-bulk-Ising-correlations-under-weak-interactions-September-23-2026/build/sections/inputs.tex` | `ddff0a0e59652d18403f879f2ff0f473c5b566e2` | `1486cc75251edce74b15f586075ccd61a45f452260e0b55c8fc8caffac728bff` |
| `preprints/Conformal-universality-of-bulk-Ising-correlations-under-weak-interactions-September-23-2026/build/sections/model.tex` | `e950389cba08037e273aeaf41a5ac4474ea235d2` | `21b40af7da76b49a5a816e2b534fb3b68a826028ade2430653ad539b9f55d6f7` |
| `preprints/Deterministic-quasipolynomial-time-mean-payoff-games-September-25-2026/build/source/sections/01-introduction.tex` | `d96cccadb855aa53f59afef7d6925ed05f40bc6c` | `1b1a39341ec75549f58dc1a540c633fb88efdcd9772763ea16f2fea4cab18646` |
| `preprints/Deterministic-quasipolynomial-time-mean-payoff-games-September-25-2026/build/source/sections/02-boxes.tex` | `163c9c80c571650333054dda32db838460c72c81` | `99b1870ad8f1438f71cf7c90cf0d3df164ea7de0ae715a8d61ce676ded6c5e7c` |
| `preprints/Deterministic-quasipolynomial-time-mean-payoff-games-September-25-2026/build/source/sections/07-values-and-strategies.tex` | `1a3aa050cf742e8518c19f0a04207f50bff01e95` | `774b697e6149f9e601eb9a529995068c965ec75671381dbeafc5f6883ac7a5e7` |
| `preprints/Donovans-Conjecture-over-Algebraic-Closures-of-Prime-Fields-September-24-2026/build/sections/00_introduction.tex` | `bf06c98a70ac6367df589e6438691556b4ac0f7c` | `99037017a84b0d44cc108cea6c7bdb267e64250a4a626491b1f96a66b9351205` |
| `preprints/Donovans-Conjecture-over-Algebraic-Closures-of-Prime-Fields-September-24-2026/build/sections/02_geometry.tex` | `a00fbca6d6af0aa6b1eb5675ef9e12562341319f` | `6957611d53b25f7b431f404e7e34cdef22aac1a7289de9b78648d50b088cf777` |
| `preprints/Donovans-Conjecture-over-Algebraic-Closures-of-Prime-Fields-September-24-2026/build/sections/03_families.tex` | `5525761100c6c44baa2629d6af7fc209b565a192` | `f6a9cad34d8e6a04d0f24d839af51362cb87f207e91a2a2d70d02048d532cb59` |
| `preprints/Electromagnetic-tails-and-the-Kerr-Newman-Penrose-inequality-October-5-2026/build/sections/00-introduction.tex` | `294709230251354913793ce597ebf1b2a851a9ab` | `30a1253ee00f647822bd1359736ac7ee42b006c3c35eb202b077573a93b76a94` |
| `preprints/Equality-and-rigidity-in-the-spacetime-Penrose-inequality-September-27-2026/build/four/04-adjoint.tex` | `53e47cde6ecce5699c30fef62454f2f8240cfd1d` | `f08292cefc295c9712deff4d2f47eda069aaf1f8d97640ca077afa5f25144c33` |
| `preprints/Equality-and-rigidity-in-the-spacetime-Penrose-inequality-September-27-2026/build/four/setup.tex` | `4ac900ab539b3457d59133149806031e2b2af283` | `2f1582c973d8bc22732694e80ac57529a8e867f71f441f5e8edd1fc2d407a66f` |
| `preprints/Expected-amenable-subalgebras-preserving-core-commutants-September-23-2026/build/paper.tex` | `4759e23449fdd7a897e6393813c532e6b0d9119a` | `a2bae14978f4bdbf2f84122bee40b1f854a144c465db225cfcf8654960b3ef86` |
| `preprints/Finite-angular-cylinder-covers-below-the-half-area-bound-September-27-2026/build/sections/angular-extensions.tex` | `2e68bf3e20206f09b28981f9a39bfb01320b2228` | `e8354acc442c2da4e442830ed6d0e0d9027319c42d90de8569eb120879bde500` |
| `preprints/Finite-angular-cylinder-covers-below-the-half-area-bound-September-27-2026/build/sections/introduction.tex` | `1fbec22e026926799ddfa3efa75230557a0c9e11` | `19c5b71d779403be3fd80bca70cfa2414d4a10286a0743e51fcb894fa309841d` |
| `preprints/Finite-cylinder-approximation-of-ruled-sets-September-27-2026/build/sections/introduction.tex` | `d7545325807f4063bef02593a83fcc5fecb2c63f` | `11ba27f59d5a3293d7ca69fb36c008a915d854a5111f3f79c251b4164cea47f5` |
| `preprints/Finite-cylinder-approximation-of-ruled-sets-September-27-2026/build/sections/product-methods.tex` | `2230a5a92185673923a8fcaae92ddba34a899b6e` | `3ecf567c1c66c42b990195310ca08064600d10ffe6b773ac2b30f4eb494c1d2c` |
| `preprints/Finite-triangular-approximation-of-radial-sweeps-September-27-2026/build/introduction.tex` | `6431cb8c13433c65a5e21a2b6cc732e6cbc2294b` | `9bc38e6aed6d18c93a37195d56d8be517ed40f5625c50687c82a9cdbe2d83f54` |
| `preprints/Global-Support-and-Convex-Injectivity-Domains-under-Weak-MTW-September-25-2026/build/sections/conjugacy.tex` | `df52f5b429f08109e934c6ae0ef632df49971eb1` | `797ae73dcb9b15f2109cdd832fe811968d7cf2d1dbcdb7df12524221a50d58e5` |
| `preprints/Global-Support-and-Convex-Injectivity-Domains-under-Weak-MTW-September-25-2026/build/sections/introduction.tex` | `a17608323207e26c589bb4ed1f7b62f561d02dcd` | `1fa8b606b6c774c399a05dbe56f804fc08d193b771735e7b2f71a031137bd5b7` |
| `preprints/Ground-state-condensation-in-the-dilute-hard-sphere-gas-September-24-2026/build/sections/bridges.tex` | `3566279f57fd3f90bfbc5bfca138fb740151a54f` | `345b2147e293d6408bfd7a7651be39afdda6e2d4ac4b8741c10a7ea4ab2bff54` |
| `preprints/Ground-state-condensation-in-the-dilute-hard-sphere-gas-September-24-2026/build/sections/introduction.tex` | `626fea5dfbfb88ddded50ab5029e3d4e86e21a55` | `b7b00c4d60f4f04d7505afb5ec800ad3fb3d471e0dc8bed0afc6f1ceab15ae2c` |
| `preprints/Integrability-of-split-tangent-bundles-on-rationally-connected-manifolds-September-23-2026/build/sections/consequences.tex` | `fc5906684544bdea8e86f309b54257de1f6552e5` | `1be2824c5fbb47f20eb7ea3791959050b5499d0f6647095ade7eb6b4c7e4cf0e` |
| `preprints/Integrability-of-split-tangent-bundles-on-rationally-connected-manifolds-September-23-2026/build/sections/introduction.tex` | `cd46bddaabdabbbdd0579b52d2b654597aa3fad7` | `fe4255d5ca5680c76158664786fcc70b355036d60c42f54b924d92fae1b18971` |
| `preprints/Integral-Donovan-Finiteness-over-Witt-Vectors-September-25-2026/build/sections/01_introduction.tex` | `13f55e0a93fe77423fd861472f49ac17f7a6138f` | `d7ba9f177cdc9aa1333dc8eb12c4c1e169f6f11b1ef884b5e2e978135864647d` |
| `preprints/Integral-Donovan-Finiteness-over-Witt-Vectors-September-25-2026/build/sections/03_rigidity.tex` | `911d9fe196a3f639fa0a28be3f611c577163f353` | `0875798cff811a2840999387bc8142acd74504e85d61d486468f4b432e8d2d8c` |
| `preprints/Linear-Variance-of-the-Random-3-SAT-Hitting-Time-October-5-2026/build/source/main.tex` | `eb0b6e2a506d84638e02224c8e41414cdc020713` | `888db8d247151937a55c67a14f7b014bb9a6c812639680dd300ea5df94adfcf4` |
| `preprints/Logarithmic-Kodaira-dimension-and-whole-fiber-variation-September-26-2026/build/sections/01-introduction.tex` | `671d836ae17b7b4fc82ea55512ea6ecbfa887330` | `7df4ff580720dc446d865287de67420ff74bbc107379536cc0e018b9f68af8e2` |
| `preprints/Logarithmic-Kodaira-dimension-and-whole-fiber-variation-September-26-2026/build/sections/08-numerical-extension.tex` | `4d729ced205ade2dd2d984f7370550c2716dcbef` | `481d1a2c48d78e815b0bd37049fc43c72d19b7926afbd8a22b3c76bf15289d5e` |
| `preprints/Logarithmic-Relative-Fluctuations-in-the-Weakly-Disordered-Planar-Ising-Model-October-5-2026/build/sections/blocking.tex` | `ce2ae7be6cbe0b4400c488c846a7c37aa3dab841` | `14b078d58fbe0bfad1eeb293067917c57d46bc8bc6d477dc89a199db5b6acba5` |
| `preprints/Logarithmic-Relative-Fluctuations-in-the-Weakly-Disordered-Planar-Ising-Model-October-5-2026/build/sections/introduction.tex` | `520288942a19341893d09ae421450e1fb23a9c94` | `c94126d03b00135f042f5b2e62b5eeba9d1b209932a9597a393ec0d0fd239d02` |
| `preprints/Mean-payoff-parity-games-in-quasipolynomial-time-October-5-2026/build/sections/01-introduction.tex` | `5caefe70b7ab839d5d20ba32aa5084f8999b44c8` | `9b8e31f8615dd39c6f3982ebba6f272b4d2c6da12309eb0eef6e6968ec77d2fc` |
| `preprints/Mean-payoff-parity-games-in-quasipolynomial-time-October-5-2026/build/sections/03-strategies.tex` | `8c082c20e643093c8f8eed2269b9fd9e011c9a56` | `ffeaecae4d7eeec441ee6d97dad791068b15521a0b5e8343791deda4c0095ce3` |
| `preprints/Mean-payoff-parity-games-in-quasipolynomial-time-October-5-2026/build/sections/04-algorithm.tex` | `0f8a562c6da09969de0ab7957789e8ad72321cf9` | `a4b5043d9f75403d4b8ba0f985a1113fb2c2dfc2b4faedcb15be27ed03804a74` |
| `preprints/Metric-measure-limits-of-subcritical-FK-and-spanning-tree-planar-maps-September-24-2026/build/sections/01-introduction.tex` | `e05e8194c9623306356379b0135ab3ce3d1057ac` | `bc4826b62aa9fc383aca319c28db03dc4ba66f6d367500ae483afde684be84b4` |
| `preprints/Metric-measure-limits-of-subcritical-FK-and-spanning-tree-planar-maps-September-24-2026/build/sections/02-framework.tex` | `05630967a5ac5c34526c02d5d18de0d94d86529a` | `27a45e4e3372553ef1dd45eb581643112a7fb8117aacc3762c83777cd1abf812` |
| `preprints/Microscopic-jamming-in-the-negative-spherical-perceptron-September-24-2026/build/main.tex` | `16edd8d96c9f36d0d3de584418790ef8b3620f32` | `4d46d60a438d2c7e07c56c5e52ab9c592f58a6af46f8f78365984dc7cdee2be5` |
| `preprints/Orbifold-and-logarithmic-Iitaka-subadditivity-September-26-2026/build/sections/adjoint-addition.tex` | `eaacdfa11ae42481d37b26f057e6b08f41490734` | `b7eacb5025bcf93f86835ee65713625bfc237aadf521e2b8df28429669d4a21d` |
| `preprints/Orbifold-and-logarithmic-Iitaka-subadditivity-September-26-2026/build/sections/applications.tex` | `59dec4dd59104fae00a5a07af42f2e7bbede8e16` | `bceb3fef5d65e435eb06a8589101c564012d5ee8cb07136b4aa8dbcfcc422849` |
| `preprints/Orbifold-and-logarithmic-Iitaka-subadditivity-September-26-2026/build/sections/introduction.tex` | `89a7bd12f4411f963dfbc4ab00e2266b40e3d185` | `7de41ece077bda23971bcbffd118039b6b2f841f9a3d5a2db593aeec986d7afd` |
| `preprints/Parity-lifts-and-bounded-treewidth-witnesses-for-Weisfeiler-Leman-equivalence-September-25-2026/build/sections/01-introduction.tex` | `b528ab7a91dad33d6ff302c15b24626056829c5e` | `0b904d653233d72571732a6b402c028e895ce57a0186c3efca39b93f2f16467c` |
| `preprints/Positively-curved-Einstein-four-manifolds-September-23-2026/build/sections/01-introduction.tex` | `f47ba33c207d730780fa3f3d5b449006ccdb1aad` | `d5620194e8f419a106ee8d95411bd8538d33c87a75bcf9a3d9a0e0abf80d7e5a` |
| `preprints/Positively-curved-Einstein-four-manifolds-September-23-2026/build/sections/08-classification.tex` | `e41c7b11cbab0f87c9d8c508b2f606a64e5addf9` | `08269d853bbc54bb05233ae334d7b66677df76642a498630b61e3fb53cce8e06` |
| `preprints/Product-projection-localization-and-the-QAC0-parity-lower-bound-September-24-2026/build/sections/consequences.tex` | `840c08f2a564075751110609dd2b96b41523173f` | `edbd475e35636077c5a73db61c50190f93106a2c7d42836b7c59bbfade296aaf` |
| `preprints/Product-projection-localization-and-the-QAC0-parity-lower-bound-September-24-2026/build/sections/introduction.tex` | `41e23169369c3cb6a99fe28115f6c23229a0eb7c` | `c53845e1ea7e4b27ddc52677d08f71cb11af5414fe66924e41f2b309e7dd1263` |
| `preprints/Projective-Hodge-lines-and-ordinary-Iitaka-subadditivity-September-27-2026/build/sections/01-introduction.tex` | `e88eb57f829edc7377794f79466b111b50e1c978` | `794d753a172990c143c73716e3fc000b3c836ceade7c99493d53b8acb30ff417` |
| `preprints/Projective-Hodge-lines-and-ordinary-Iitaka-subadditivity-September-27-2026/build/sections/03-limits.tex` | `8455ec53dbd5e9c32474ad69d2ebd114fdc46066` | `44f8fcc343e90687176e0efb555195b5f522e3947db0d9790065fe4b9d4fdabe` |
| `preprints/Projective-Space-Bases-of-Lagrangian-Fibrations-September-23-2026/build/source/sections/01-introduction.tex` | `6ef3895ff42a1432074e6d4c3699504c4747e094` | `14e502cc36247864e4cd436fe1f8e384102bc6414a7fbfcceca5b41293a8438a` |
| `preprints/Projective-Space-Bases-of-Lagrangian-Fibrations-September-23-2026/build/source/sections/02-setup.tex` | `bbcaee32d01a7415c610df3810b2f9a0ea08681b` | `a1744f88144200619af927099411d0fdd15e251a65979f5ab6e9df233a07060b` |
| `preprints/Quantum-Depletion-and-Momentum-Distribution-in-the-Dilute-Hard-Sphere-Bose-Gas-October-5-2026/build/sections/introduction.tex` | `c96c3ba06209f57fdf6b9726dcfd4813f5468b95` | `e2e979204ca1da4a026ee934f26795649798c9bd26e5b1e18a9c34d8ee256518` |
| `preprints/Quantum-Depletion-and-Momentum-Distribution-in-the-Dilute-Hard-Sphere-Bose-Gas-October-5-2026/build/sections/local-paths.tex` | `3b43f5f8cf28153da505cf85fa0b2dfb7344ec9c` | `cb52ce8f8f870e55129f1a61e439aca25c1a7570b4302c3945c7bd02df2aa6ba` |
| `preprints/Quantum-Depletion-for-Fixed-Bounded-Repulsive-Potentials-October-5-2026/build/source/sections/introduction.tex` | `dee4d9f8cbda9fd4c4dcc836b91290d3290f46c6` | `2844c8d56113d2994b61643aec9be3dc08c641aaf46b9c734dd2c685100bcd9a` |
| `preprints/Quantum-Depletion-for-Fixed-Bounded-Repulsive-Potentials-October-5-2026/build/source/sections/paths.tex` | `d3044244b8897369ca86db7d246bd8fa20116124` | `947ee62e66cbd613f409c1fab0081e5f49496e640ed1fca437e668f142e84a04` |
| `preprints/Quenched-SLE3-Universality-for-the-Weak-Random-Bond-Ising-Model-October-5-2026/build/sections/criticality.tex` | `6696f28500bb5d687ad736d238884bb8d2740a35` | `2ce0c4ce608697b347b5391cbd5aa7f94739827f2fb77c8a393b70d3eb70b54d` |
| `preprints/Quenched-SLE3-Universality-for-the-Weak-Random-Bond-Ising-Model-October-5-2026/build/sections/crossings.tex` | `399c0caab2ca6adb520330f1fa9103de46e8e239` | `0825f226345c9048fe5751974e2ed14cb5ffb9eb1b11a1fe59bd5a91094cdf2c` |
| `preprints/Quenched-SLE3-Universality-for-the-Weak-Random-Bond-Ising-Model-October-5-2026/build/sections/introduction.tex` | `3ab00c94a82942dee9c7178f8d0b332b0d1a0a46` | `a401b9128fdba6bdb931501cbbd5aece4417b477483905474d9b7eedae2fb348` |
| `preprints/Quenched-SLE3-limits-for-general-weak-random-bond-Ising-models-October-5-2026/build/sections/crossings.tex` | `6424a112e992f50cd1f7a14275581f9d76fda8be` | `551202e55d98cba2cdd8b846eda2eb4cdf1ec99a99e385e5ab646f411499d155` |
| `preprints/Quenched-SLE3-limits-for-general-weak-random-bond-Ising-models-October-5-2026/build/sections/introduction.tex` | `291de6c90dca4f253df78744842947994d14b3e2` | `564b3e25296216879fa1d3232fc632f67651bd6f8cb66dc31b9daa8b56a105fd` |
| `preprints/Random-Walks-on-Critical-FK-Ising-Maps-and-Liouville-Brownian-Motion-October-5-2026/build/sections/introduction.tex` | `b5bd2938f4aa46b37e941bdc4617eb51b612b1c0` | `31a2e506225eff5b24f5d500d1501eee6105181d63b1ea7e9776630f74e16ab7` |
| `preprints/Randomized-quasipolynomial-time-mean-payoff-games-September-25-2026/build/source/sections/01-introduction.tex` | `c2f6fcbc353355f3d2723debf49972803c827738` | `9f080745b502e41e967201ba23531940994cceb272a293374f067d5458c0021a` |
| `preprints/Randomized-quasipolynomial-time-mean-payoff-games-September-25-2026/build/source/sections/06-solving.tex` | `f534c479bf839a79c8128bfb821fdbda66e15520` | `6a7d2e30b566ae4d52194cf61c3169ead2c14fab1869f01b9e6844db26d409a0` |
| `preprints/Regular-trajectories-pruning-and-quantum-parity-September-24-2026/build/sections/01-introduction.tex` | `f9825dd36331a3c5dd35d0087e815df9710a11af` | `88a160bbd49306e4ddb60377597237e416c6e5505c1342765a1d7bf126608e27` |
| `preprints/Regular-trajectories-pruning-and-quantum-parity-September-24-2026/build/sections/06-pruning.tex` | `d570225918c439ef2039d974075ecad91c67f8e4` | `2c391e1629621694fc08ca21e6492d91eabc46da8643ccf1f2fd1893741e5815` |
| `preprints/SLE3-universality-for-weak-finite-range-Ising-interactions-September-23-2026/build/sections/01-introduction.tex` | `be73ae84c52eca810e2451096ee435170b549e3e` | `7a73bc8dfd15b25f97cfde82d4f398d356d12f36d2e577b0d34ed8913220e35d` |
| `preprints/SLE3-universality-for-weak-finite-range-Ising-interactions-September-23-2026/build/sections/02-pure-inputs.tex` | `9257bac935b9c743f106c268b8eca254a8bfbca0` | `622c43156ede9f4ad95d70084133db5a01bceedb52ce72bf68c2ac01f172a212` |
| `preprints/Slope-field-perturbations-of-the-two-cylinder-covering-September-27-2026/build/sections/introduction.tex` | `151f23226892eaea865f0f4225d8a75aec1f1abe` | `4534810859cf27af57696eb6fa0a69ef043bd92c51641ae13e13fb895ed45382` |
| `preprints/Slope-field-perturbations-of-the-two-cylinder-covering-September-27-2026/build/sections/singular.tex` | `d8b3284c37a3429418e20f998a6a9bac3ae22718` | `4ae39d5e0ecfc49378fc91b079be6c2293c1402b621e7577a5e2d5fb4fd48b7f` |
| `preprints/Spacetime-Penrose-inequalities-enclosing-area-charge-and-rigidity-October-5-2026/build/sections/ads/sections/01-setting.tex` | `fcccb375d68a5ed3a10ed3e2b423ba160c14f525` | `11f6bc356d870d0d7a1ea8973bdfa94be5ed8046bf4e56e187aa14f8fa9f02f2` |
| `preprints/Spacetime-Penrose-inequalities-enclosing-area-charge-and-rigidity-October-5-2026/build/sections/charged/sections/02-preliminaries.tex` | `40191f5a42ba20d0dc2c4fda90646235d706f09b` | `85796041e85e3951d8dec23334062ce935c2bd4beb140eebe03e1c7f1070ec66` |
| `preprints/Spacetime-Penrose-inequalities-enclosing-area-charge-and-rigidity-October-5-2026/build/sections/four/setup.tex` | `aba8103cf4256bc89a7c5dd0f36c28ed1a2117dd` | `dc8733034311cdd65c1378aacd7b82796578b612493d1a98e530543d5f16c644` |
| `preprints/Spectral-convergence-for-critical-FK-Ising-planar-maps-October-5-2026/build/tex/01-introduction.tex` | `18aaa6bbdeeace13775900a36eb03e9bb900e90e` | `9a1f96234e37c1fe4ea0f6eca611f4881ffaf73b399b90c94dddefc032b004ec` |
| `preprints/Spectral-convergence-for-critical-FK-Ising-planar-maps-October-5-2026/build/tex/04-network.tex` | `6b69c80ec75b5dae690cc3cb5b61043ac1f945c7` | `7b3356caf0917bf21c1480f9f242ede0c18a5cbd08447c043305993032575bc4` |
| `preprints/Spectral-convergence-for-critical-FK-Ising-planar-maps-October-5-2026/build/tex/05-compactness.tex` | `e6f9b704bfdcf63ae05ebafeebfb0feb9bd0906e` | `92ba231329ee1eb470bcf309cffdfc43e446208a343d4ef8c3f76f228e7bc795` |
| `preprints/Spontaneous-magnetization-in-the-quantum-Heisenberg-ferromagnet-September-24-2026/build/source/sections/00-introduction.tex` | `c10ca2f30d7257a1f82d10cd59c053d81756cf33` | `bf59b3ae4f0fb26d6af16b612c68af35ce3d4c4823268ca5cb521562c64185ed` |
| `preprints/Spontaneous-magnetization-in-the-quantum-Heisenberg-ferromagnet-September-24-2026/build/source/sections/06-leakage.tex` | `70ce7b1e8f6ea392a81571ca73729b3b0d62c03d` | `b804d7293f8decddd151c756463a06361b502b3a096c7f8b061482aa3cd38cb9` |
| `preprints/Subset-Sum-in-Time-2-power-0-49n-October-4-2026/build/sections/aliases.tex` | `7926a962f4881c148daf2f86bc01c2ffffc147bb` | `828e8ef5b3173a4e0a9818679ad658e291ef7f2a3cbe56334a12a271f88b2e5f` |
| `preprints/Subset-Sum-in-Time-2-power-0-49n-October-4-2026/build/sections/checksum.tex` | `54d5006b574d2d42ab9584e78ed8d0001dbee418` | `3c0d8f4ae1810e420c4a1e2ee098e4878e9ad39c152c5395eb7ab273078d9818` |
| `preprints/Subset-Sum-in-Time-2-power-0-49n-October-4-2026/build/sections/introduction.tex` | `052634c7597641f4d0bba6d09413ffe3c7c99b8d` | `583a20059e520cff2aa5d99c5c7a457da6d6deae83a664813cc2b474a1920376` |
| `preprints/The-Kerr-Newman-Penrose-Inequality-for-Axisymmetric-Electrovacuum-Exteriors-October-5-2026/build/main.tex` | `4abd5904f5bb8f159822f65c7ee1fdfff4274d64` | `ce8db6b0dcf778e8fdb120b1bfd097d62aa65ad4a8e5de9e4bfcaf94c9de3f4f` |
| `preprints/The-Kerr-Newman-Penrose-Inequality-for-Axisymmetric-Electrovacuum-Exteriors-October-5-2026/build/sections/comparison.tex` | `587ce0df0076d0c3dd0c84454f0ffaa341ad9117` | `bbeea4642bc6d8d52697c63432338caf14bbce8e055cd63b9104a48ad35d2ead` |
| `preprints/The-Kerr-Newman-Penrose-Inequality-for-Axisymmetric-Electrovacuum-Exteriors-October-5-2026/build/sections/reduction.tex` | `34d9d52b11c6cac4ce977ace571942cfeca65e38` | `790c599f3e8d2a9daa250f0d79262df03e16a08d43ed04f057f4ebba6f888e88` |
| `preprints/The-Penrose-inequality-for-maximal-asymptotically-hyperbolic-initial-data-October-5-2026/build/sections/01-introduction.tex` | `0c99f977169f45df5574959b420f8ef38bea3c8a` | `06840f36f411636ab52a6e2a6994df37898e7b4f7a35942560c42704cf5424d3` |
| `preprints/The-Penrose-inequality-for-maximal-asymptotically-hyperbolic-initial-data-October-5-2026/build/sections/02-preliminaries.tex` | `2735192b573b14f3ea170913c06fadd603eb13f9` | `615f6bd99124ce9e596a7952c5b3f066025ca8fb6228266daeac6954d62f3df7` |
| `preprints/The-Strong-Hyperkahler-SYZ-Conjecture-September-23-2026/build/sections/introduction.tex` | `359f0184334d292de4b888b69f5969fd8d8ea824` | `678e9420454a7c28c310a0d25b2854774165bfa52b47f86e97b892e5ae637282` |
| `preprints/The-complexity-of-identifying-a-graph-by-Weisfeiler-Leman-refinement-September-25-2026/build/sections/01-introduction.tex` | `faec75528482c7e78ef18939d552da421dfa0f8d` | `b377210564ca5f6f09e5ea6ef7f35beb33f69c3160d1b38c3ded21e6de338ff4` |
| `preprints/The-complexity-of-identifying-a-graph-by-Weisfeiler-Leman-refinement-September-25-2026/build/sections/05-projection.tex` | `825c5ed2df30bfeab984c3d84b58a931acbf449d` | `86682dd4a3a4701fe710c5906778322d583e9f80e26332da5f64f21874dbbcca` |
| `preprints/The-complexity-of-identifying-a-graph-by-Weisfeiler-Leman-refinement-September-25-2026/build/sections/07-identification.tex` | `8d3d6da6ed59202d970ee9c13a93233beb22c382` | `768d352e68137660ed40d1c8e250e04691a4dc514626fbbfc9276f4347e6a84e` |
| `preprints/The-critical-Liouville-quantum-sphere-and-geometric-limits-of-FK-maps-at-q-equals-4-September-24-2026/build/sections/00-introduction.tex` | `e06762c99456ea6a6d9e24f2f983f1144366e348` | `3b11009a3415f83309b45d312d0c90b1d905809900c6d697998cf699119131c6` |
| `preprints/The-first-lattice-correction-to-Blochs-law-October-5-2026/build/sections/01-introduction.tex` | `61486069f8ff8ed104baae5946c9be8e00011987` | `7b071a40e16ac21f80ccea229603cb62092494ccc1eaf9c4d506902b387adb8f` |
| `preprints/The-free-energy-of-the-Ising-random-perceptron-September-24-2026/build/sections/arrays.tex` | `b393d9a7b5c9e7d7dc0639897cb974849a27693f` | `652a7008c48ae86eec858e722be0eee03c24782bc6f5f81b5995c8244d39c3a2` |
| `preprints/The-free-energy-of-the-Ising-random-perceptron-September-24-2026/build/sections/extensions.tex` | `728f48f7bb3c5ff0aec37d0f913dd686d3b66569` | `1665744409c8543a8d07c9f39155aaf81eed5cdff476ce7368f19a9fabcae7ca` |
| `preprints/The-free-energy-of-the-Ising-random-perceptron-September-24-2026/build/sections/model.tex` | `bcb7e9f8d704ea2003a4593e7aafb56e08303550` | `9426d7eb1fab1a92dfcb9345a05f1406144f3cf42ab14851d1ff81421a567fb1` |
| `preprints/The-free-energy-of-the-spherical-random-perceptron-September-24-2026/build/paper.tex` | `c11ae02520dc29940bc41028e1ff12f142b044af` | `468da5cd5b5c74d92611a7e776a559a13a70359e3c6dbc22f7637d6bc381db6c` |
| `preprints/The-metric-Blaschke-theorem-September-23-2026/build/sections/00-introduction.tex` | `28d7f418fba62d70ea5d11ffe1f656097af2d635` | `bfca0a8d6c4d10d365c745066a726515563fd2466ef6eb3eb48e0c1ff91b64bb` |
| `preprints/The-nonmaximal-anti-de-Sitter-Penrose-Inequality-and-original-data-rigidity-October-5-2026/build/sections/01-introduction.tex` | `3e2b7fef8603104e9e0cfc102ec87d372093bf9e` | `a76ead423addee5c7eb3f0a143f4aad22ad35b513405807faccab05e74eb5b1c` |
| `preprints/The-nonmaximal-anti-de-Sitter-Penrose-Inequality-and-original-data-rigidity-October-5-2026/build/sections/03-stress-bending.tex` | `e72fc6ce8fb85d99762cdae0c680de17737087a7` | `b15a8cf3825df49857dbf8ee4abe64f994c160a17df1103c53e693ecdeb015e8` |
| `preprints/The-reverse-logarithmic-Kodaira-inequality-and-additivity-September-26-2026/build/sections/introduction.tex` | `c944b5f536b3bacab98bc997f91d37e1d28a58c3` | `fe3c7a1441f3f21b12088fba18bca35935af1586f0f71b41a56b8b9794bee9c8` |
| `preprints/The-reverse-logarithmic-Kodaira-inequality-and-additivity-September-26-2026/build/sections/nonvanishing.tex` | `8ce08fb507362ac25d18a51c0fd67f961418bc21` | `b89b4d128bdc461898e21217a076b9ba7d9a23e9e7961e736b2186b873e7f60b` |
| `preprints/The-spacetime-Penrose-inequality-and-enclosing-area-September-27-2026/build/sections/introduction.tex` | `e2dbe32ef0351e9dc89a9cca79d7e102c3a417fa` | `ef771ad20adecb70a2b503955b3af864867bfd3deb8c1ff0e4a3242f4fe55b4a` |
| `preprints/The-spacetime-Penrose-inequality-with-charge-and-original-data-rigidity-October-5-2026/build/sections/cuts.tex` | `bdcde6efdbe243bbccfd553b8fbd519d53974b62` | `60c05a538e5b20f2ec825edbd29447c411dc4c9dd75525aac072e61e7f3a2885` |
| `preprints/The-spacetime-Penrose-inequality-with-charge-and-original-data-rigidity-October-5-2026/build/sections/elliptic_solver.tex` | `a06c1a5566d253ad2c220a1d44df3123dc873407` | `0c099d7bb025348cd775a699d178df19817798962fc06a8b0935a868bcda4605` |
| `preprints/The-spherical-magnetization-law-for-the-three-dimensional-quantum-Heisenberg-ferromagnet-October-5-2026/build/sections/01-introduction.tex` | `055b0544f8ba1df241b4fba62b3e55b19c9ba703` | `1df7a37b7ecc61d7f3360ddda6a12cc090ceb730564272439af4e98e4bbd0031` |
| `preprints/The-spherical-magnetization-law-for-the-three-dimensional-quantum-Heisenberg-ferromagnet-October-5-2026/build/sections/03-sparse-pins.tex` | `d5a912c14c6f5fc3526c76a1dfb2324fc832a804` | `6cf3d1174f41ca0bc2b342cc9393b02134a3e03c9ae7b1544bd82f2c2efcd586` |
| `preprints/The-spherical-perceptron-with-bi-orthogonally-invariant-disorder-September-24-2026/build/paper.tex` | `d3989008b169555d3fd8759be9765d1edbf3b672` | `9b427d0bdf0c94f076855b5a251ab21c21fc3ee6c4f09ea20541fd7efbd71da9` |
| `preprints/Triangular-minimality-for-planar-Coulomb-renormalized-energy-September-23-2026/build/sections/01-introduction.tex` | `4d3c59f8817b0d411a7568dc3b0441cfe3873275` | `6326c2926659a7d3bdf3946e843a0ba9d921259c9432a4132ba8da9b3d2f0496` |
| `preprints/Turn-Based-Stochastic-Mean-Payoff-Games-in-Deterministic-Quasipolynomial-Time-October-5-2026/build/build/sections/discount.tex` | `c43ee98ab61fff5cc9f39c22a87922865014e66a` | `ee6226b5c369099081a22bb4fc4c6de6e8ae11d0bffc7d4f6781e3f73ac58e58` |
| `preprints/Turn-Based-Stochastic-Mean-Payoff-Games-in-Deterministic-Quasipolynomial-Time-October-5-2026/build/build/sections/introduction.tex` | `6c06e4b06b3275b0e824756e53f585d46ad7d019` | `af26d1d41b3bf4c45956d3c63cc0bb7db4308a0f7852091485c6e7d936dd6c13` |
| `preprints/Turn-Based-Stochastic-Mean-Payoff-Games-in-Deterministic-Quasipolynomial-Time-October-5-2026/build/build/sections/labeling.tex` | `06859f3057e8bd55ade6900d309a79ee571e3f3c` | `53e427d8c6daea40d59a592618270636f1cf7346b678fc7e80fb430c5ca1cda0` |
| `preprints/Unconditional-time-lower-bounds-for-Weisfeiler-Leman-equivalence-September-25-2026/build/main.tex` | `6b0c8009dd0866de2b40eb61dbae47644ee90f2b` | `114316003f8ca7eec661644ba816078fa24cb63af665b00f870bb60beb60586d` |
| `preprints/Unconditional-time-lower-bounds-for-Weisfeiler-Leman-equivalence-September-25-2026/build/sections/02-compression.tex` | `bf83d3a17a656a7b98355cd26aa6eb95a1053110` | `029c1243cc7b7fd34e87668f6bff4c9d55c7e21f8008f5e7ff9c1f09a7cebbb8` |
| `preprints/Unconditional-time-lower-bounds-for-Weisfeiler-Leman-equivalence-September-25-2026/build/sections/03-circuits.tex` | `79b28e0dac8e89dcc73d6b8affe4eb4025fab825` | `5052604fed55d29f67253911cec184294f0aba86e237b2eaeb46f7a8105a0cfe` |
| `preprints/Uniform-Bi-Holder-Transport-from-Weak-MTW-September-25-2026/build/sections/geometry.tex` | `3d63518a29e65237253176dfb03f02123540c5e2` | `8f31363248313d3aa3612c30e5446d6d7bf94a5cff5787175f402691a16c1db2` |
| `preprints/Uniform-Bi-Holder-Transport-from-Weak-MTW-September-25-2026/build/sections/introduction.tex` | `9ebc2e11c10436dfeae06025ebc5ecf9121f97aa` | `08e697324bf067dcc76fc938bb123919080b245e591ab40142c9bc9a3b6681b6` |
| `preprints/Universal-cover-splitting-for-compact-Kahler-manifolds-September-23-2026/build/intro.tex` | `f37f965a73223e0a3999a8f7cb652748a8d72c2c` | `62655e3ca31e969c9d77ce97a055107ea8d71428c7b69123fb2b553540c9f593` |
| `preprints/Universal-optimality-of-the-triangular-lattice-September-23-2026/build/sections/01-uniform-gaussian-theorem.tex` | `76cc9856d3d16333848dc80ab60e06a73a372823` | `5f95e8c993801c661340c55dd3137c83750c028f0e2d734a5d8f5a4c38830869` |
| `preprints/Universal-optimality-of-the-triangular-lattice-September-23-2026/build/sections/02-cardinal-fourier.tex` | `ea43b26441ef4d8e8e3946f8a2fe9fd716b2012b` | `6c056e68cefadd5f5d5ef20ba4fd5c3397de52369a16ecd56b4b8446e720dc8c` |
| `preprints/Universal-optimality-of-the-triangular-lattice-September-23-2026/build/sections/08-renormalized-jellium.tex` | `92bea05abd8287af50d31bb53e9969c0331dffa1` | `2d146951f13ce9e9d67b7af6fbdf631a4738f482c682e6d52b5da41eb8e4dd29` |
| `preprints/Variable-dimension-Weisfeiler-Leman-equivalence-on-general-and-subcubic-graphs-September-25-2026/build/sections/01-introduction.tex` | `66ffd185d36a79e6102511c8931ff52f6d746b07` | `1027558d4fe2926e317078ad9c43535cdd6988ade4f5432f7a843c99b1b4a320` |
| `preprints/Variable-dimension-Weisfeiler-Leman-equivalence-on-general-and-subcubic-graphs-September-25-2026/build/sections/03-computation-images.tex` | `d01aa201c45838b444efa4af318ea088cc8d93f2` | `dd705344809e945f7857b418bc3f40cd8fd9bf12d7ba28d87659206d51b0f2ce` |
| `preprints/Variable-dimension-Weisfeiler-Leman-equivalence-on-general-and-subcubic-graphs-September-25-2026/build/sections/06-subcubic-realization.tex` | `83684aba8836214cd25082eb32f0984b8c8a9c4f` | `0ced6c2a9e62cf3c87cf2cb775d72179416f000ac430d1800286a9e98960f9ed` |
| `preprints/Variance-of-the-Random-k-SAT-Hitting-Time-September-27-2026/build/source/sections/appendix-c.tex` | `280745d00955cbb778f410fc9bb9514db45620ba` | `510bace0c8813026c8c024d4b95d0afdcb741315c4741507c258d07b2d798870` |
| `preprints/Variance-of-the-Random-k-SAT-Hitting-Time-September-27-2026/build/source/sections/introduction.tex` | `3ccd464692c9a815f254e0b59354443d2f472e4f` | `dc63bb28e88b320d713cbfe8bedc453b5aa783fd9516cc7cbae15cdcd717a248` |
| `preprints/Witnessed-symmetric-choice-is-strictly-stronger-than-choiceless-polynomial-time-with-counting-September-24-2026/build/sections/00-introduction.tex` | `1a9d54a1ec1cc1bdb4465cfd83159f6364598095` | `87031db05e30da0723dda7eab63b6e8256c371ce3449891faa0b02c37fed7a1c` |
| `preprints/Witnessed-symmetric-choice-is-strictly-stronger-than-choiceless-polynomial-time-with-counting-September-24-2026/build/sections/04-grid-behavior.tex` | `331c0f4e81b562e94fd01e4ac384e30602aa1d88` | `4cb23db07521ac6c75ab6b795f94091cbaab18147519b57e09fe5b4edf0cb635` |
| `preprints/Witnessed-symmetric-choice-is-strictly-stronger-than-choiceless-polynomial-time-with-counting-September-24-2026/build/sections/05-support.tex` | `85cc0959f7f278d1d7632dfecd3e366f14d4f85c` | `b187fe4b0308d905f312420e419ca8c955f9b08ec9bc5fd07ad29757f9be83c7` |
| `preprints/Zero-Plane-Rigidity-for-Einstein-Four-Manifolds-October-4-2026/build/sections/01-introduction.tex` | `f185eb4a4f626e0cba2e42361b8b40107f5325d2` | `a56db14e908f48c1df9c16032c4509c317f766e3a3a64a4ba11773b4dd61c473` |

## Disposition and cumulative coverage

{'ASSUMPTION_GAP': 13, 'UNFORMALIZED': 5, 'PROPOSITION_LEVEL_ALIGNMENT': 5, 'FULL_SEMANTIC_MATCH_PROVED': 1}. Cumulative after protected admission: 254/372 (59 full,74 aligned,60 gaps,61 no mapped); 118 remaining including separate legacy 342. No fresh compiler replay, proof certification, or campaign-wide theorem validation.
