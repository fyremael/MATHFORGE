# WP03 cohort 10: twenty-four-family manuscript-semantic review

Owner: [MATHFORGE #332](https://github.com/grandchallenge/MATHFORGE/issues/332). Upstream openai/math@1581d4cbdd69a0faf34b2089614fe2a814316a6a, tree 45074722c918576d65b4c8be9686c76f508ba696. Protected base be5fc4f75e571939588779ba50ebd4ce9ae35adb. Scope: selected proposition/model correspondence only; no proof-body adjudication, promotion, or certification.

## Selection and evidence boundary

134 already admitted IDs excluded, plus separate legacy 342. Prior set including 342: 001, 002, 003, 004, 005, 006, 007, 008, 009, 010, 011, 012, 013, 017, 019, 020, 021, 023, 024, 025, 026, 027, 028, 029, 032, 034, 036, 047, 050, 054, 056, 063, 073, 075, 081, 083, 085, 091, 093, 094, 096, 098, 103, 105, 106, 108, 111, 112, 118, 121, 124, 126, 127, 128, 131, 132, 135, 137, 139, 141, 144, 145, 146, 148, 151, 152, 155, 156, 158, 159, 160, 161, 168, 169, 173, 176, 177, 179, 180, 181, 183, 185, 187, 188, 189, 190, 191, 192, 194, 195, 196, 198, 214, 221, 231, 232, 233, 234, 236, 241, 242, 244, 245, 246, 248, 252, 253, 255, 257, 276, 277, 287, 288, 294, 296, 299, 301, 303, 306, 312, 314, 322, 323, 326, 327, 328, 329, 334, 341, 342, 358, 362, 369, 370, 376. 237 nonlegacy families remained; 372 total including 342. No remaining indexed WP02 revision-risk family; three withdrawn source rows have no family IDs. Impact nominations: 272, 292, 295, 367. Ambiguous stratum: first ten remaining single-manuscript numbered-doc families with no source-manifest match, excluding impact nominations, ordered by canonical family ID: 249, 273, 279, 280, 297, 298, 317, 330, 333, 343. Baseline: all 71 remaining single-manuscript families excluding impact and ambiguous strata, ranked by SHA256 of UTF-8 "1581d4cb:WP03-C10:"+ID, lexicographic digest ascending, ID tie break; first ten 309, 375, 171, 164, 048, 120, 354, 064, 355, 321. This is a reproducible conditional stratification, not uniform across 372.

24 distinct families, 24 pinned manuscript entries, 15 numbered docs, 18 configs, 26 unique selected declarations. 9 bounded no-mapping dispositions have neither numbered doc nor direct source-path match. 0 exact-name joins to historical WP01 200-entry receipt index; this is not failure or proof of lack of technical evidence outside the index. No fresh Lean build. Source TeX, not rendered PDF, is compared; PDF blob identifies edition. 156 retained source files byte-verified against exact local Git objects, Git blob and SHA256 identities below. Local execution is OS-account only, not independent authentication.

All full matches are model/statement correspondence, not theorem validity. Supporting corollaries outside the selected targets are explicitly distinguished. F297 definition-location diagnostic resolved by direct pinned Basic.lean reads; F309 similarly named Kervaire comparator is a different problem. F272, F280 and F367 retain missing principal clauses.

## 048 — A characteristic-zero counterexample to Lipman–Zariski

UNFORMALIZED. No numbered scope or direct source-path match in protected crosswalk. Sep23 main: finitely generated normal integral complex algebra A of Krull dimension two, free rank-two C-derivation module, and maximal ideal where local ring not regular. Polynomial algebra C[x,y] has free rank-two derivations but is regular everywhere; singular normal surface alone does not force free tangent sheaf. Missing derivation module, normality, local regularity and explicit counterexample declaration. Log Kodaira and blowup corollaries separate.

- Pinned manuscript: `preprints/A-singular-normal-affine-surface-with-free-tangent-sheaf-September-23-2026/paper.pdf`, Git blob `e1db88bf2d7360f9fc121e0d87c919c1e761519d`.
- Source statement: `preprints/A-singular-normal-affine-surface-with-free-tangent-sheaf-September-23-2026/build/01-introduction.tex` (label `thm:main`, blob `7d24136cea7cecc8aa98cdc2b57bac7c0395b036`).
- Source statement: `preprints/A-singular-normal-affine-surface-with-free-tangent-sheaf-September-23-2026/build/06-algebraization.tex` (label `algebra:log-kodaira`, blob `0bfcb72392f1bc6747816bd5fb8e0263d05d4527`).
- Source statement: `preprints/A-singular-normal-affine-surface-with-free-tangent-sheaf-September-23-2026/build/06-algebraization.tex` (label `algebra:derivation-blowups`, blob `0bfcb72392f1bc6747816bd5fb8e0263d05d4527`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 064 — Topological triviality of μ-constant surface singularities

UNFORMALIZED. No mapped declaration in inspected crosswalk. Sep24 holomorphic family of function germs on C³, every central-section point isolated critical point and constant Milnor number. After shrinking, jointly continuous ambient fiber-preserving homeomorphism and inverse, phi_0=id, f_t∘phi_t=f_0, not merely homeomorphic zero fibers. Constant family admits identity; changing x²+y²+z² to x³+y²+z² changes Milnor number from 1 to 2, outside hypothesis. Missing analytic germ, Milnor algebra and joint ambient right-equivalence model.

- Pinned manuscript: `preprints/Topological-triviality-of-mu-constant-families-of-surface-singularities-September-24-2026/main.pdf`, Git blob `26e057ea412d8dcf3d2948525399731a15d4be88`.
- Source statement: `preprints/Topological-triviality-of-mu-constant-families-of-surface-singularities-September-24-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `430afefe4c34f814344a10beb74450ca17e15c8f`).
- Source statement: `preprints/Topological-triviality-of-mu-constant-families-of-surface-singularities-September-24-2026/build/sections/11-numerical-assembly.tex` (label `thm:beta-constant`, blob `2a0a79922eab394da2fef27172dfcdd0729fdbde`).
- Source statement: `preprints/Topological-triviality-of-mu-constant-families-of-surface-singularities-September-24-2026/build/sections/13-lifting.tex` (label `cor:whitney-right`, blob `b397bc90620b80b8ca72a885ae328ccc9320f59b`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 120 — Almost-linear-time exact matching and prescribed-degree factors in general graphs

UNFORMALIZED. No mapped declaration in inspected crosswalk; similarly named matching PSD/counting and edit-distance targets not identified as this exact algorithm. Sep24 main requires one uniform randomized word-RAM algorithm, all-path runtime C(n+m)^(1+eta(n+m)), eta nonincreasing→0, explicit maximum cardinality matching with probability≥2/3. Fixed accuracy approximation or expected runtime not equivalent. Three-vertex path has maximum matching size 1; returning cardinality alone not explicit witness. Prescribed-degree extension distinct from cardinality theorem. Missing graph encoding, machine cost and correctness probability bridge.

- Pinned manuscript: `preprints/Almost-Linear-Time-Maximum-Cardinality-Matching-in-Sparse-General-Graphs-September-24-2026/main.pdf`, Git blob `d7accd1fd76e31579432e8fe03db87f8a970b19b`.
- Source statement: `preprints/Almost-Linear-Time-Maximum-Cardinality-Matching-in-Sparse-General-Graphs-September-24-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `53a327b7e989e918e3a3d0faafc4d24c8b37a14f`).
- Source statement: `preprints/Almost-Linear-Time-Maximum-Cardinality-Matching-in-Sparse-General-Graphs-September-24-2026/build/sections/04-projection-analysis.tex` (label `thm:subcubic`, blob `c4676e3a6d8751c8e413955ba5bd4fd4008db8c9`).
- Source statement: `preprints/Almost-Linear-Time-Maximum-Cardinality-Matching-in-Sparse-General-Graphs-September-24-2026/build/sections/07-backend-quality.tex` (label `back:quality-induction`, blob `bfa1df9282f73b44bf998ade61fbe94e4f5e3bf5`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 164 — Hindman’s finite sums and products conjecture

UNFORMALIZED. Sep23 every finite r-coloring and finite m, real R≥2,D≥1, distinct increasing positives a_i with all nonempty subset sums AND products same color and separation a_1>R, a_d>R(sum previous+product previous)^D. For one color choose integers recursively above threshold; m=1 trivial as sum=product. A set with monochromatic sums but products different color is not witness (color 2,3,5 red and 6 blue). No uniform infinite set claim. No numbered scope/direct source path match; missing coloring and common-color separation theorem.

- Pinned manuscript: `preprints/Monochromatic-finite-sums-and-products-in-the-positive-integers-September-23-2026/paper.pdf`, Git blob `93d9a67853e460ae2a72eff8b75c8f89f859e310`.
- Source statement: `preprints/Monochromatic-finite-sums-and-products-in-the-positive-integers-September-23-2026/build/sections/01_introduction.tex` (label `thm:main`, blob `fbab5cc6baf5652f5b568387ebcfc398e4574afc`).
- Source statement: `preprints/Monochromatic-finite-sums-and-products-in-the-positive-integers-September-23-2026/build/sections/01_introduction.tex` (label `cor:distinct-expressions`, blob `fbab5cc6baf5652f5b568387ebcfc398e4574afc`).
- Source statement: `preprints/Monochromatic-finite-sums-and-products-in-the-positive-integers-September-23-2026/build/sections/02_framework.tex` (label `cor:finite-interval`, blob `baabc38afb62145402641b42ae822ca7634b587a`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 171 — The hypercube Ramsey conjecture

UNFORMALIZED. Sep23 absolute C>0, all n≥0, diagonal two-color Ramsey number of n-dimensional cube ≤C2^n. Cube vertices bitstrings; edges differ in one bit; ordinary noninduced monochromatic subgraph. Q_0 single vertex; Q_1 edge, Ramsey number 2. Lower bound 2^n from cardinality; a bound C_n2^n depending arbitrarily on n is not linear order. No numbered scope/direct crosswalk match; missing exact Ramsey declaration and uniform constant.

- Pinned manuscript: `preprints/The-hypercube-Ramsey-number-has-linear-order-September-23-2026/paper.pdf`, Git blob `aac972f536c67fe69a9e33a50eeea12e366497b7`.
- Source statement: `preprints/The-hypercube-Ramsey-number-has-linear-order-September-23-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `e16a38b324b1a91223817eb9561933c33dc9d96c`).
- Source statement: `preprints/The-hypercube-Ramsey-number-has-linear-order-September-23-2026/build/sections/11-jump-to-large-bias-only-at-linear-budget.tex` (label `cor:remaining-deep-regime`, blob `79815940b2f51017ed71a5acd56222298161b8f6`).
- Source statement: `preprints/The-hypercube-Ramsey-number-has-linear-order-September-23-2026/build/sections/07-a-small-power-key-grid.tex` (label `cor:initial-discrepancy`, blob `23a598c8b4b05eed01bd459be46e338caa6049f5`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 249 — A finitely generated Eilenberg–Ganea counterexample

PROPOSITION_LEVEL_ALIGNMENT. Actual source_main in EilenbergGanea/Main.lean: finitely generated residually finite SourceGroup, cohomologicalDimension=2, HasClassifyingSpace at 3, no at 2. Model.lean SourceGroup=(height seedGraph).ker, Seed.lean seedGraph face-comparability graph. cohomological dimension is projective dimension of trivial ZG module; K(G,1) predicate Hausdorff CW, no cells above n, path connected, specified fundamental group and surjective covering by contractible space. Need exact seed presentation triangulation, height-map and flag-complex correspondence, all-universe coverage and classical CW classifying-space model. For Z² torus is K(Z²,1), cd=gd=2, so cd2 alone does not give claimed gap. No finite-cell restriction in displayed predicate.

- Pinned manuscript: `preprints/A-finitely-generated-counterexample-to-the-Eilenberg-Ganea-conjecture-September-23-2026/paper.pdf`, Git blob `5047fce84f1ae0619c2f0bdad5d4cc873662926b`.
- Source statement: `preprints/A-finitely-generated-counterexample-to-the-Eilenberg-Ganea-conjecture-September-23-2026/build/sections/introduction.tex` (label `thm:main`, blob `87ad72bcbf1b1a04b84fe59de6f4dc88d1358957`).
- Source statement: `preprints/A-finitely-generated-counterexample-to-the-Eilenberg-Ganea-conjecture-September-23-2026/build/sections/presentation.tex` (label `thm:presentation`, blob `6dec2bf7e5b48166caf369777c3bc96fed15ca4c`).
- Scope: `lean/docs/249.md` blob `dff8a4c12de8dee1a3e9ded98a1fd820f4262493`.
- Selected `OAI.EilenbergGanea.source_main`: config `lean/ComparatorChallenges/EilenbergGanea.json` blob `4d2114b673cda08c2df3669fd956632aa4720f5d`; configured solution `lean/OAI/Topology/EilenbergGanea/Main.lean` blob `86f93d30dd4091b19dc26ba8a2cf266480ddbad7`; actual declaration `lean/OAI/Topology/EilenbergGanea/Main.lean` blob `86f93d30dd4091b19dc26ba8a2cf266480ddbad7`. Direct imports inspected: 3.

```lean
theorem source_main :
    Group.FG SourceGroup ∧ Group.ResiduallyFinite SourceGroup ∧
    cohomologicalDimension SourceGroup = 2 ∧
    HasClassifyingSpace.{0} SourceGroup 3 ∧
    ¬ HasClassifyingSpace.{u} SourceGroup 2
```


## 272 — Entanglement without distillable secret key

ASSUMPTION_GAP. Sep27 source three main theorems. Actual DimensionTen.main_pair explicitly specified Phi1,Phi2 on 10×10 matrices, PPT, nonzero Choi composition, range contains no nonzero product vector (Z*w=u⊗v implies u=0 or v=0), not entanglement breaking; actual exists_channel_fin21 trace-preserving PPT 21×21 channel, square not EB. For finite vectors u⊗v nonzero iff both nonzero, so range clause matches. However thm:main-state additionally requires normalized density rho with entanglement, no product vector in range AND K_D=0; all n and every admitted completed bit-output protocol, trace norm gap≥1/5 against ideal private shared bit (trace distance≥1/10). Neither selected theorem contains protocol or secrecy conclusion. Nonzero positive Choi matrix needs trace normalization; range obstruction entails entanglement since each positive rank-one product summand of separable state has range contained in sum range (kernel intersection), but does not imply zero key rate. Bell pair entangled with product-free one-dimensional range and distillable key separates entanglement/range alone, not PPT. A measure-and-prepare channel is EB. Need exact Choi/PPT and LOCC/completed transcript/secrecy bridge; no proof of absence of alternative key theorem.

- Pinned manuscript: `preprints/Entanglement-with-zero-distillable-secret-key-in-local-dimension-ten-September-27-2026/paper.pdf`, Git blob `481f3b28b051f7aecee8d7641ac2635a9e7e85a1`.
- Source statement: `preprints/Entanglement-with-zero-distillable-secret-key-in-local-dimension-ten-September-27-2026/build/source/sections/introduction.tex` (label `thm:main-state`, blob `b88f716d0569c3ec36b8a6e3bfec1514ffdd4224`).
- Source statement: `preprints/Entanglement-with-zero-distillable-secret-key-in-local-dimension-ten-September-27-2026/build/source/sections/introduction.tex` (label `thm:main-pair`, blob `b88f716d0569c3ec36b8a6e3bfec1514ffdd4224`).
- Source statement: `preprints/Entanglement-with-zero-distillable-secret-key-in-local-dimension-ten-September-27-2026/build/source/sections/introduction.tex` (label `thm:main-channel`, blob `b88f716d0569c3ec36b8a6e3bfec1514ffdd4224`).
- Scope: `lean/docs/272.md` blob `959f2b1015727cd054c8786a340c3abaa284c78c`.
- Selected `OAI.DimensionTen.exists_channel_fin21`: config `lean/ComparatorChallenges/DimensionTenChannel.json` blob `5a25c27fc67fa49ccca958f5dc10d7306a35c255`; configured solution `lean/OAI/Analysis/Quantum/DimensionTen/Channel.lean` blob `078473ffdf4fe43b215a17bd18616c9d44b90530`; actual declaration `lean/OAI/Analysis/Quantum/DimensionTen/Channel.lean` blob `078473ffdf4fe43b215a17bd18616c9d44b90530`. Direct imports inspected: 2.

```lean
theorem exists_channel_fin21 :
    ∃ Θ : ChannelCompletion.Map (Fin 21) (Fin 21),
      ChannelCompletion.PPT Θ ∧ ChannelCompletion.TracePreserving Θ ∧
        ¬ ChannelCompletion.EntanglementBreaking (Θ.comp Θ)
```

- Selected `OAI.DimensionTen.main_pair`: config `lean/ComparatorChallenges/DimensionTenPair.json` blob `139e5dc7923b43097872e7bb672cd32b316378da`; configured solution `lean/OAI/Analysis/Quantum/DimensionTen/Main.lean` blob `5ad9a167579a79361592218cc549c2623d718d8a`; actual declaration `lean/OAI/Analysis/Quantum/DimensionTen/Main.lean` blob `5ad9a167579a79361592218cc549c2623d718d8a`. Direct imports inspected: 3.

```lean
theorem main_pair :
    ∃ Φ₁ Φ₂ : Mat 10 → Mat 10,
      Φ₁ = phiOne ∧ Φ₂ = phiTwo ∧ PPT Φ₁ ∧ PPT Φ₂ ∧
      (let Z
```


## 273 — The entropy photon-number inequality

PROPOSITION_LEVEL_ALIGNMENT. Basic.lean State n positive bounded operator on Fock n, diagonal trace sum one; FiniteEnergy summability total-number weighted diagonal; entropy diagonal trace of continuous functional calculus -t log t; g(t)=(t+1)log(t+1)-t log t, gInv inf nonnegative t with s≤g(t). On nonnegative t, g continuous strictly increasing (g'=log(1+1/t)>0 for t>0), unbounded (g≥log(t+1)), g(0)=0, hence inverse exact on finite nonnegative entropy. Actual theorem all n≥1, eta∈[0,1], two finite energy states and IsBeamSplitterOutput entrywise HasSum of outputBlock, same divided entropy inequality. Need Fock basis/beam-splitter coefficient and partial trace model for arbitrary mode correlations, entropy summability and cfc convention. Vacuum pair has entropy zero and stays vacuum; eta=1 identity on A. Product across modes not required; thermal attenuator exact minimum separate.

- Pinned manuscript: `preprints/The-entropy-photon-number-inequality-September-24-2026/paper.pdf`, Git blob `1eef458bcd5ec2f502d308540722999683096a14`.
- Source statement: `preprints/The-entropy-photon-number-inequality-September-24-2026/build/sections/00-introduction.tex` (label `thm:epni`, blob `f5225e23f43d43602b1dff966884448f3a8ed875`).
- Source statement: `preprints/The-entropy-photon-number-inequality-September-24-2026/build/sections/00-introduction.tex` (label `cor:thermal-attenuator`, blob `f5225e23f43d43602b1dff966884448f3a8ed875`).
- Source statement: `preprints/The-entropy-photon-number-inequality-September-24-2026/build/sections/02-interpolation.tex` (label `thm:interpolation`, blob `27b3151d94457615bf65e8be2ffe9f102656f900`).
- Scope: `lean/docs/273.md` blob `d46c3d65b74c8831e63194b5c174e4f4b863f0fd`.
- Selected `OAI.EntropyPhotonNumber.entropy_photon_number_inequality`: config `lean/ComparatorChallenges/EntropyPhotonNumber.json` blob `0662705794ee3ad413033e27ee2b4bc198855e39`; configured solution `lean/OAI/InformationTheory/PhotonNumber/Inequality.lean` blob `03d92853f7c8985d2c89f51cbc22ab6a5fe69ef4`; actual declaration `lean/OAI/InformationTheory/PhotonNumber/Inequality.lean` blob `03d92853f7c8985d2c89f51cbc22ab6a5fe69ef4`. Direct imports inspected: 1.

```lean
theorem entropy_photon_number_inequality
    (n : ℕ) (hn : 1 ≤ n) (ρA ρB ρC : State n)
    (hA : FiniteEnergy ρA) (hB : FiniteEnergy ρB)
    (η : ℝ) (hη : η ∈ Set.Icc 0 1)
    (hC : IsBeamSplitterOutput η ρA ρB ρC) :
    η * gInv (entropy ρA / n) + (1 - η) * gInv (entropy ρB / n) ≤
      gInv (entropy ρC / n)
```


## 279 — Exact quantum factoring over a fixed finite gate set

FULL_SEMANTIC_MATCH_PROVED. Basic.lean fixed Primitive NOT,CNOT,Toffoli,H,phase diag(1,i), two Boolean flags inverse and added control giving twenty gate names; inverse conjugate transpose and control block diagonal I,U. Each gate unitary by direct multiplication (H²=I, permutations, phases), so fold of distinct-wire placements unitary. InputBasis uses first ell low-endian bits and zero ancillas; bijection Fin q→Bool with computational basis, instruction matrix leaves untouched wires unchanged, multiply vectors in instruction order. Thus output-state amplitudes exact, squared moduli sum over correct outcomes is Born probability without postselection. CorrectEncoding sorted prime list product N, padding zeros in fixed n×n binary slots; multiplicities and completeness equivalent to prime factorization by uniqueness, at most ell factors each at most N and n=max(128,ell). Fixed polynomial qubit/gate bound, finite-alphabet TM2 generator input unary length and explicitly encoded wires; ordinary deterministic machines simulate finite multi-stack machines with polynomial overhead and vice versa, unary wire indices polynomial overhead in polynomial width. No N-dependent generator or oracle. N=12 output 2,2,3 padded valid, 3,4 invalid even though product 12. Probability one, not asymptotic success. No proof-body claim.

- Pinned manuscript: `preprints/Exact-quantum-factoring-over-a-fixed-finite-gate-set-September-25-2026/main.pdf`, Git blob `f8baea5be59913635b20b901b169103db9fb43c0`.
- Source statement: `preprints/Exact-quantum-factoring-over-a-fixed-finite-gate-set-September-25-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `7e52b19b68edc10d53cedf0c7eca6acc0ca47c22`).
- Scope: `lean/docs/279.md` blob `2217dfc3bb1e3cd8455177e3c0fbdf1e9446a20f`.
- Selected `OAI.ExactQuantumFactoring.exact_quantum_factoring`: config `lean/ComparatorChallenges/ExactQuantumFactoring.json` blob `6bd87d1506dbeec72589c9bd7e4ee7b2e792b4a6`; configured solution `lean/OAI/Computability/QuantumFactoring/Main.lean` blob `005c5715bf5beb80baab3ee20bc4ffbb4bce6d4c`; actual declaration `lean/OAI/Computability/QuantumFactoring/Main.lean` blob `005c5715bf5beb80baab3ee20bc4ffbb4bce6d4c`. Direct imports inspected: 3.

```lean
theorem exact_quantum_factoring : MainTheorem
```


## 280 — Unitary vertex operator algebras and conformal nets

ASSUMPTION_GAP. Sep25 principal theorem five numbered clauses. Actual OAI.MinimalVertex.main in MinimalComparator.lean imports MainClauseOne, assumes CFTTypeVOA, unitary structure, simple, strongly rational; conclusion polynomial energy bounds, CKLWStrongLocal, nonempty IrreducibleConformalNetStructure for intervalAlgebra. Only clause one. Does not assert complete unitarity of all simple grading-restricted modules and invariant fusion forms, strong integrability/closed-field equality, complete rationality of net, or braided unitary tensor equivalence via CWX and Connes fusion/DHR braiding. Vacuum representation is one sector; existence of a net does not by definition supply full module-category equivalence or positivity of every fusion form. A category functor mapping one object correctly need not be essentially surjective or fully faithful. Need exact VOA/energy/locality model and separate four conclusions.

- Pinned manuscript: `preprints/Strongly-rational-unitary-vertex-operator-algebras-and-conformal-nets-September-25-2026/paper.pdf`, Git blob `b636cf43e5ccc8f7981599b45fd2ba1e365d9eb8`.
- Source statement: `preprints/Strongly-rational-unitary-vertex-operator-algebras-and-conformal-nets-September-25-2026/build/main.tex` (label `thm:main`, blob `203b871026eee708dd930dab0b0255b94bc3f423`).
- Source statement: `preprints/Strongly-rational-unitary-vertex-operator-algebras-and-conformal-nets-September-25-2026/build/02-energy.tex` (label `thm:energy`, blob `c71755e9fcf41d537ac8e2560433531700bb5160`).
- Source statement: `preprints/Strongly-rational-unitary-vertex-operator-algebras-and-conformal-nets-September-25-2026/build/02-energy.tex` (label `cor:locality`, blob `c71755e9fcf41d537ac8e2560433531700bb5160`).
- Scope: `lean/docs/280.md` blob `8d018ccad0b0dc0505b15112d49b8d84d19d2bec`.
- Selected `OAI.MinimalVertex.main`: config `lean/ComparatorChallenges/VertexAlgebraNet.json` blob `8bc28ea62ec8aaa0c3dd3c50b8db4a1425d56cdc`; configured solution `lean/OAI/RepresentationTheory/VertexAlgebra/MinimalComparator.lean` blob `264f01a9ad4f2e003e8b5144f6b05dd0fc757871`; actual declaration `lean/OAI/RepresentationTheory/VertexAlgebra/MinimalComparator.lean` blob `264f01a9ad4f2e003e8b5144f6b05dd0fc757871`. Direct imports inspected: 1.

```lean
theorem main {V : Type u} [NormedAddCommGroup V] [InnerProductSpace ℂ V]
    {A : CFTTypeVOA V} (U : A.UnitaryStructure)
    (hSimple : A.toVertexAlgebra.IsSimple) (hSR : A.IsStronglyRational.{u,v}) :
    A.PolynomialEnergyBounds ∧ CKLWStrongLocal U hSR.2.2 ∧
      Nonempty (IrreducibleConformalNetStructure (intervalAlgebra U hSR.2.2))
```


## 292 — Kirchberg's $`\mathcal O_2`$ norm-ultrapower embedding problem

PROPOSITION_LEVEL_ALIGNMENT. Sep23 explicit A=C*(G) for G=Z[1/2]^3 semidirect (SL3(Z)×Z), action 2^k M, nonzero nuclear unital B, every free ultrafilter, no unital embedding in norm ultrapower. Actual MainStatementWithCuntzCorollary existential A and unitary group hom with dense span and unique unital *-map for every unitary representation, separable, injective unital *-maps excluded for every nuclear B and free omega, explicit universal two Cuntz isometries and same exclusion. Model.lean ultraRel norm convergence of differences to zero along omega, bounded continuous functions on discrete Nat, ring congruence quotient. Need exact dyadic localization/action, universal C*-completion and norm quotient identification, tensor nuclearity convention and universe scope (target explicitly universe 0). Nuclearity is not exactness. B=C unital nuclear, ultrapower of scalars reduces to scalars by compactness; A noncommutative cannot inject there, illustrating special case, not general obstruction. Separability doesn't impose finite dimension. Further existential closure/crossed product consequences not selected.

- Pinned manuscript: `preprints/An-explicit-obstruction-to-nuclear-norm-ultrapower-embeddings-September-23-2026/paper.pdf`, Git blob `a7287598bd38bb29183d18c294b6d35dd2e07338`.
- Source statement: `preprints/An-explicit-obstruction-to-nuclear-norm-ultrapower-embeddings-September-23-2026/build/introduction.tex` (label `thm:main`, blob `2623a77300731b0d5078d7c7d8e87805a3254a5f`).
- Source statement: `preprints/An-explicit-obstruction-to-nuclear-norm-ultrapower-embeddings-September-23-2026/build/consequences.tex` (label `cor:kep-consequences`, blob `1d4bb1d209c2c2ea25eb6ca2c30e8260a0a44593`).
- Scope: `lean/docs/292.md` blob `a6f876b86751a164d581b0841c5be2078260f99c`.
- Selected `OAI.NuclearUltrapower.main_no_embedding`: config `lean/ComparatorChallenges/NuclearUltrapower.json` blob `372362a34f307138b94aec8abf0d621028e80c74`; configured solution `lean/OAI/Analysis/NuclearUltrapower/Main.lean` blob `f9c5f62c3da04f210171192b65165a027f7f9536`; actual declaration `lean/OAI/Analysis/NuclearUltrapower/Main.lean` blob `f9c5f62c3da04f210171192b65165a027f7f9536`. Direct imports inspected: 2.

```lean
theorem main_no_embedding : MainStatementWithCuntzCorollary.{0}
```


## 295 — The Kadison–Ringrose cohomology conjecture

FULL_SEMANTIC_MATCH_PROVED. MainResult.lean n≥0 translates k=n+2, all complex C*-algebras with WStarAlgebra and star order, ordinary bounded Hochschild cochains Cochain=continuous complex multilinear maps on Fin k tuple. Coordinate relabel gives ordinary bounded k-linear maps since finite arity continuous multilinear iff bounded by constant product of norms. Cochains.lean differentialValue explicitly x0 f(tail)+sum over j=0..k-1 of (-1)^(j+1) f(mergeInputs at j)+(-1)^(k+1) f(head) xk. This is ordinary Hochschild differential with M-bimodule M, no normality condition on cochains. Pointwise zero iff differential map zero; pointwise primitive identity iff f=dg. Every k≥2 exactly one n, and cohomology ker/im=0 iff every cocycle coboundary. WStarAlgebra predual characterization as usual abstract von Neumann algebra (Sakai); concrete normal representation doesn't change bounded multilinear maps under isometric algebra equivalence. Zero cochain has zero primitive; for identity 1-cochain on unital M, d(id)(a,b)=ab, nonzero, so not a cocycle, illustrating necessity. No assertion of degree-one vanishing or arbitrary bimodule.

- Pinned manuscript: `preprints/Vanishing-of-higher-bounded-Hochschild-cohomology-September-23-2026/paper.pdf`, Git blob `ff9647d24ad5c6384997c4483cfe67d0e1e15150`.
- Source statement: `preprints/Vanishing-of-higher-bounded-Hochschild-cohomology-September-23-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `96536e3ebdc3d10677b29695f4e29f334c3c6831`).
- Source statement: `preprints/Vanishing-of-higher-bounded-Hochschild-cohomology-September-23-2026/build/sections/02-walk.tex` (label `thm:walk`, blob `f0a42364a061cd6d6319d540e3dd7e1e389457c7`).
- Source statement: `preprints/Vanishing-of-higher-bounded-Hochschild-cohomology-September-23-2026/build/sections/03-liouville.tex` (label `thm:liouville`, blob `0d0baff4fc565f6154b1e1b6ab25bb7d4d4bf91d`).
- Scope: `lean/docs/295.md` blob `d16c3ee0110ecbf28cf66f4f55d2a2aee898c747`.
- Selected `OAI.BoundedHochschild.KadisonRingrose.main_result`: config `lean/ComparatorChallenges/KadisonRingrose.json` blob `9f495b39e6b0167217495661f2cb1cb5944cece2`; configured solution `lean/OAI/Analysis/BoundedHochschild/MainResult.lean` blob `cd7dd9075c4cf8d61b9c77a25b1f71ff53ff6ab4`; actual declaration `lean/OAI/Analysis/BoundedHochschild/MainResult.lean` blob `cd7dd9075c4cf8d61b9c77a25b1f71ff53ff6ab4`. Direct imports inspected: 1.

```lean
theorem main_result
    {M : Type u} [CStarAlgebra M] [PartialOrder M] [StarOrderedRing M] [WStarAlgebra M]
    (n : ℕ) (f : Cochain M (n + 2))
    (hf : ∀ x : Fin (n + 3) → M, differentialValue f x = 0) :
    ∃ g : Cochain M (n + 1), ∀ x : Fin (n + 2) → M,
      differentialValue g x = f x
```


## 297 — A ZFC counterexample to Naimark's problem

FULL_SEMANTIC_MATCH_PROVED. Actual Tracial.main existential unital CStarAlgebra A, IsSimpleCStar, not finite dimensional, faithful tracial state, pairwise unitary equivalence all nonzero irreducible reps, no isomorphism to compacts for any H within modeled universe. Basic.lean contains all seven selected definition declarations (including previously unresolved IsSimpleCStar and UnitarilyEquivalent). Closed two-sided ideals with only bot/top and Nontrivial exactly simplicity. IsState norm one positive complex-linear bounded map; on unital positive functional norm=f(1), hence normalization. IsFaithfulTracialState cyclic identity and f(a*a)>0 for nonzero a. Nonzero irreducible *-hom with invariant closed subspaces only 0,H automatically unital: range of pi(1) closed invariant, nonzero forces full. Complex linear isometric equivalence of Hilbert spaces is unitary, intertwiner pointwise exact. IsIsomorphicToCompacts injective *-map onto compact operators is isometric and a *-isomorphism onto K(H), conversely. Compacts on finite H finite dimensional, on infinite H lack identity, so unital infinite-dimensional A cannot be compacts. C has unique irreducible class and faithful trace but finite dimensional, illustrating necessity. Universe parameters retained, no certification of transfinite construction.

- Pinned manuscript: `preprints/A-counterexample-to-Naimarks-problem-in-ZFC-September-24-2026/naimark-counterexample-zfc.pdf`, Git blob `99997ebecae86319e513af68792ea47bb52e7518`.
- Source statement: `preprints/A-counterexample-to-Naimarks-problem-in-ZFC-September-24-2026/build/sections/introduction.tex` (label `na:main`, blob `2e39ab37502985409779071bd4ed17daffa88c0b`).
- Source statement: `preprints/A-counterexample-to-Naimarks-problem-in-ZFC-September-24-2026/build/sections/bridge.tex` (label `na:bridge`, blob `7cee04dcde1ae1e81561a9925ac78b6a1903d574`).
- Source statement: `preprints/A-counterexample-to-Naimarks-problem-in-ZFC-September-24-2026/build/sections/construction.tex` (label `na:homogeneity`, blob `efb3c6cd5adc3fbe645a82f1003dcff979eda56e`).
- Scope: `lean/docs/297.md` blob `c7330efc3100050dd191c1cfe24d6807aafab8b4`.
- Selected `OAI.NaimarkZFC.main`: config `lean/ComparatorChallenges/Naimark.json` blob `eece821a90af81f467ffe5d6f9c53d709fb20696`; configured solution `lean/OAI/Analysis/Naimark/Tracial.lean` blob `50c4d65fac9e1b56db5616fbd8640006e226947b`; actual declaration `lean/OAI/Analysis/Naimark/Tracial.lean` blob `50c4d65fac9e1b56db5616fbd8640006e226947b`. Direct imports inspected: 2.

```lean
theorem main :
    ∃ (A : Type u) (_ : CStarAlgebra A),
      IsSimpleCStar A ∧ ¬ FiniteDimensional ℂ A ∧
      (∃ τ : A →L[ℂ] ℂ, IsFaithfulTracialState τ) ∧
      HasUniqueIrreducibleRepresentation.{u, v, w} A ∧
      ∀ (H : Type v) [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H],
        ¬ IsIsomorphicToCompacts A H
```

- Selected `OAI.NaimarkZFC.IsSimpleCStar`: config `lean/ComparatorChallenges/Naimark.json` blob `eece821a90af81f467ffe5d6f9c53d709fb20696`; configured solution `lean/OAI/Analysis/Naimark/Tracial.lean` blob `50c4d65fac9e1b56db5616fbd8640006e226947b`; actual declaration `lean/OAI/Analysis/Naimark/Basic.lean` blob `305804e9a232149fcccbc35233c8bdf7c1f1541f`. Direct imports inspected: 1.

```lean
def IsSimpleCStar (A : Type u) [CStarAlgebra A] : Prop
```

- Selected `OAI.NaimarkZFC.IsState`: config `lean/ComparatorChallenges/Naimark.json` blob `eece821a90af81f467ffe5d6f9c53d709fb20696`; configured solution `lean/OAI/Analysis/Naimark/Tracial.lean` blob `50c4d65fac9e1b56db5616fbd8640006e226947b`; actual declaration `lean/OAI/Analysis/Naimark/Basic.lean` blob `305804e9a232149fcccbc35233c8bdf7c1f1541f`. Direct imports inspected: 1.

```lean
def IsState {A : Type u} [CStarAlgebra A] (f : A →L[ℂ] ℂ) : Prop
```

- Selected `OAI.NaimarkZFC.IsFaithfulTracialState`: config `lean/ComparatorChallenges/Naimark.json` blob `eece821a90af81f467ffe5d6f9c53d709fb20696`; configured solution `lean/OAI/Analysis/Naimark/Tracial.lean` blob `50c4d65fac9e1b56db5616fbd8640006e226947b`; actual declaration `lean/OAI/Analysis/Naimark/Basic.lean` blob `305804e9a232149fcccbc35233c8bdf7c1f1541f`. Direct imports inspected: 1.

```lean
def IsFaithfulTracialState {A : Type u} [CStarAlgebra A] (f : A →L[ℂ] ℂ) : Prop
```

- Selected `OAI.NaimarkZFC.IsIrreducible`: config `lean/ComparatorChallenges/Naimark.json` blob `eece821a90af81f467ffe5d6f9c53d709fb20696`; configured solution `lean/OAI/Analysis/Naimark/Tracial.lean` blob `50c4d65fac9e1b56db5616fbd8640006e226947b`; actual declaration `lean/OAI/Analysis/Naimark/Basic.lean` blob `305804e9a232149fcccbc35233c8bdf7c1f1541f`. Direct imports inspected: 1.

```lean
def IsIrreducible {A : Type u} [CStarAlgebra A]
    {H : Type v} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (π : A →⋆ₙₐ[ℂ] (H →L[ℂ] H)) : Prop
```

- Selected `OAI.NaimarkZFC.UnitarilyEquivalent`: config `lean/ComparatorChallenges/Naimark.json` blob `eece821a90af81f467ffe5d6f9c53d709fb20696`; configured solution `lean/OAI/Analysis/Naimark/Tracial.lean` blob `50c4d65fac9e1b56db5616fbd8640006e226947b`; actual declaration `lean/OAI/Analysis/Naimark/Basic.lean` blob `305804e9a232149fcccbc35233c8bdf7c1f1541f`. Direct imports inspected: 1.

```lean
def UnitarilyEquivalent {A : Type u} [CStarAlgebra A]
    {H : Type v} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    {K : Type w} [NormedAddCommGroup K] [InnerProductSpace ℂ K] [CompleteSpace K]
    (π : A →⋆ₙₐ[ℂ] (H →L[ℂ] H)) (ρ : A →⋆ₙₐ[ℂ] (K →L[ℂ] K)) : Prop
```

- Selected `OAI.NaimarkZFC.HasUniqueIrreducibleRepresentation`: config `lean/ComparatorChallenges/Naimark.json` blob `eece821a90af81f467ffe5d6f9c53d709fb20696`; configured solution `lean/OAI/Analysis/Naimark/Tracial.lean` blob `50c4d65fac9e1b56db5616fbd8640006e226947b`; actual declaration `lean/OAI/Analysis/Naimark/Basic.lean` blob `305804e9a232149fcccbc35233c8bdf7c1f1541f`. Direct imports inspected: 1.

```lean
def HasUniqueIrreducibleRepresentation (A : Type u) [CStarAlgebra A] : Prop
```

- Selected `OAI.NaimarkZFC.IsIsomorphicToCompacts`: config `lean/ComparatorChallenges/Naimark.json` blob `eece821a90af81f467ffe5d6f9c53d709fb20696`; configured solution `lean/OAI/Analysis/Naimark/Tracial.lean` blob `50c4d65fac9e1b56db5616fbd8640006e226947b`; actual declaration `lean/OAI/Analysis/Naimark/Basic.lean` blob `305804e9a232149fcccbc35233c8bdf7c1f1541f`. Direct imports inspected: 1.

```lean
def IsIsomorphicToCompacts (A : Type u) [CStarAlgebra A]
    (H : Type v) [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H] : Prop
```


## 298 — Two notions of free entropy differ even when both are finite

PROPOSITION_LEVEL_ALIGNMENT. Sep25 main existential n≥2 bounded selfadjoint tuple in von Neumann algebra with faithful normal trace, -infty<chi(X)≤chi*(X)-1/2<infty. Actual TracialVector has norm-one separating vector and cyclic trace identity, vector state normal and faithful; bounded operators selfadjoint in M. FreeStandardNoise moments Catalan even and zero odd plus free subalgebras; actual chiCutoff inf m and epsilon then limsup d+1 of normalized log volume plus n/2 log(d+1); chi sup positive cutoff, original limsup convention. chiStar integral split positive/negative deviations of free Fisher information along free heat tuple, same formal gap. Need exact microstate trace/matrix Lebesgue normalization, cutoff operator norm, freeness/conjugate-variable and extended-real integral convention. Finite chi and chiStar not just infinite inequality: -infty≤-infty does not witness gap. One-variable semicircular case (usual matching normalization) equal entropies, not claimed separation. No claim for every tuple.

- Pinned manuscript: `preprints/A-finite-entropy-separation-of-microstates-and-nonmicrostates-free-entropy-September-25-2026/paper.pdf`, Git blob `b5c6a35d8fb835a411fbf135789eef708d5905bc`.
- Source statement: `preprints/A-finite-entropy-separation-of-microstates-and-nonmicrostates-free-entropy-September-25-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `1065ae87c547c26cebdc839e366d1e2e3e340ad3`).
- Scope: `lean/docs/298.md` blob `aebc04d1615efaa41f701aa58e625e0616e14c8d`.
- Selected `OAI.FiniteEntropySeparation.main`: config `lean/ComparatorChallenges/FiniteEntropySeparation.json` blob `5812becf13f0d72d80feedd6fbb0558b63c73ad8`; configured solution `lean/OAI/Analysis/FreeEntropy/Main.lean` blob `fd4ff97c6a8fece850c9fd2dc2ad065a74f38585`; actual declaration `lean/OAI/Analysis/FreeEntropy/Main.lean` blob `fd4ff97c6a8fece850c9fd2dc2ad065a74f38585`. Direct imports inspected: 1.

```lean
theorem main :
    ∃ (H : Type) (_ : NormedAddCommGroup H) (_ : InnerProductSpace ℂ H)
      (_ : CompleteSpace H) (M : VonNeumannAlgebra H) (τ : TracialVector M)
      (n : ℕ) (X S : Fin n → H →L[ℂ] H),
      2 ≤ n ∧
      (∀ i, X i ∈ M ∧ IsSelfAdjoint (X i)) ∧
      (∀ i, S i ∈ M ∧ IsSelfAdjoint (S i)) ∧
      FreeStandardNoise τ X S ∧
      (⊥ : EReal) < chi τ X ∧
      chi τ X ≤ chiStar τ X S - (1 / 2 : EReal) ∧
      chiStar τ X S - (1 / 2 : EReal) < (⊤ : EReal)
```


## 309 — The Kervaire invariant problem at the prime three

UNFORMALIZED. Sep24 prime-three Kervaire invariant classification K_3={0,2,3}, surviving Adams classes stems 10,106,322 with order-three representatives, b1 and b_j j≥4 excluded; unstable consequences separate. No numbered scope/direct source-path match. Nearby Comparator Kervaire.json selects OAI.Kervaire.coefficient_injective, actual GroupTheory/Kervaire/Main.lean is unimodular group relator embedding (unrelated Kervaire conjecture), not stable homotopy at prime three. Stem 4·3^(j+1)-2 gives 10,106,322 for j=0,2,3 and 34 for excluded j=1; survival does not follow from nonzero E2 Ext class. Missing Adams spectral sequence, survival and representative order model. Bounded no mapping, not absence proof.

- Pinned manuscript: `preprints/The-Kervaire-Invariant-Problem-at-the-Prime-Three-September-24-2026/paper.pdf`, Git blob `45e234ea4d9f56ddd983abe4983b030d76b4dc7e`.
- Source statement: `preprints/The-Kervaire-Invariant-Problem-at-the-Prime-Three-September-24-2026/build/sections/introduction.tex` (label `thm:classification`, blob `d1536b1869dc21e42a5cc9b3aeb6d36c6e4fe1f7`).
- Source statement: `preprints/The-Kervaire-Invariant-Problem-at-the-Prime-Three-September-24-2026/build/sections/introduction.tex` (label `intro:unstable-consequences`, blob `d1536b1869dc21e42a5cc9b3aeb6d36c6e4fe1f7`).
- Source statement: `preprints/The-Kervaire-Invariant-Problem-at-the-Prime-Three-September-24-2026/build/sections/ascent.tex` (label `g:tail-exclusion`, blob `f6d6fc608bce79f291b1f82ba62fccef0a2e6655`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 317 — Thomason model structures in all strict higher dimensions

PROPOSITION_LEVEL_ALIGNMENT. Definitions.lean FullMain gives KanQuillenModel and ExactModelEndpoint for infinite and all finite n≥1 strict categories. Endpoint explicitly weak/fib inverse images, cof left lifting against trivial fib, boundary/horn images right lifting classes, two weak factorization systems, limits/colimits, locally presentable, left/right proper, left Quillen, Quillen equivalence adjoint hom criterion for all K and fibrant Y. Actual nerveDetection_allDimensions separate equality of weak classes detected by Street nerve. Need exact strict nCat/infinite globular structures, Street nerve, subdivision Ex², left adjunction and weak equivalence models, identification of prescribed generating sets and Kan–Quillen convention; displayed endpoint covers clauses at proposition level. n=1 ordinary Cat included; n=0 not in main range. Inverse-image weak equivalences alone do not imply both factorizations and properness. A Quillen adjunction need not be Quillen equivalence.

- Pinned manuscript: `preprints/Thomason-Model-Structures-in-Every-Strict-Higher-Dimension-September-25-2026/paper.pdf`, Git blob `e45cc2b3358917a51f2c4c0cd884456c9ca98849`.
- Source statement: `preprints/Thomason-Model-Structures-in-Every-Strict-Higher-Dimension-September-25-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `df01a212b04c629ea4b6efeafaf295a39cc6a5bc`).
- Source statement: `preprints/Thomason-Model-Structures-in-Every-Strict-Higher-Dimension-September-25-2026/build/sections/04-labelled-pieces.tex` (label `cor:attachment-covers`, blob `c562bcaefea1e6f38a5c97e096d1ff8f4d1761a5`).
- Source statement: `preprints/Thomason-Model-Structures-in-Every-Strict-Higher-Dimension-September-25-2026/build/sections/05-couniversality.tex` (label `thm:couniversal`, blob `ebfb78e47ea34c87385fb934230e27e1ba071b5b`).
- Scope: `lean/docs/317.md` blob `4b60778639253c6f9e0e02712dffc489db4698cc`.
- Selected `OAI.Thomason.main`: config `lean/ComparatorChallenges/ThomasonModelStructures.json` blob `0e8d03b29c37ff03d7dbd8c48c3fd682e1c3f563`; configured solution `lean/OAI/CategoryTheory/Thomason/RankedFaithfulness.lean` blob `92c8818cf41e1aea4d8773d76a1153b5f4dde402`; actual declaration `lean/OAI/CategoryTheory/Thomason/RankedFaithfulness.lean` blob `92c8818cf41e1aea4d8773d76a1153b5f4dde402`. Direct imports inspected: 3.

```lean
theorem main : FullMain.{u}
```

- Selected `OAI.Thomason.nerveDetection_allDimensions`: config `lean/ComparatorChallenges/ThomasonModelStructures.json` blob `0e8d03b29c37ff03d7dbd8c48c3fd682e1c3f563`; configured solution `lean/OAI/CategoryTheory/Thomason/RankedFaithfulness.lean` blob `92c8818cf41e1aea4d8773d76a1153b5f4dde402`; actual declaration `lean/OAI/CategoryTheory/Thomason/DimensionOne.lean` blob `102b7ae19a207885e9baba0d3e662a9178ccb220`. Direct imports inspected: 2.

```lean
theorem nerveDetection_allDimensions :
    thomasonWeakEquivalences.{u} =
      simplicialWeakEquivalences.inverseImage streetNerveFunctor ∧
    ∀ n : ℕ, thomasonWeakEquivalencesFinite.{u} n =
      simplicialWeakEquivalences.inverseImage (streetNerveFinite n)
```


## 321 — A counterexample to Wall's finite D(2) problem

UNFORMALIZED. Oct6 finite connected 3-dimensional CW X, homology universal cover zero above degree2 and H³(X;M)=0 for every Z[pi1]-module, yet no homotopy equivalence to any finite CW dimension≤2. No numbered scope/direct source path match; Eilenberg–Ganea different target (classifying space, not general D(2) complex). Contractible finite 3-ball CW has vanishing required homology/cohomology but homotopy point, not witness. Vanishing H³ with trivial coefficients alone insufficient for all local systems. Need CW chain model with group-ring local coefficients, finite homotopy equivalence and exact obstruction.

- Pinned manuscript: `preprints/A-Counterexample-to-Walls-D2-Problem-October-6-2026/wall-d2-counterexample.pdf`, Git blob `67226abb5205e4ccf4df811a07e0f01c8d2d798a`.
- Source statement: `preprints/A-Counterexample-to-Walls-D2-Problem-October-6-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `20c92dbe8f1351df20755959d18b7bc0b20aa784`).
- Source statement: `preprints/A-Counterexample-to-Walls-D2-Problem-October-6-2026/build/sections/02-tower.tex` (label `thm:tower`, blob `11de0d557c37a0e6c5c261f925550181eb098f5c`).
- Source statement: `preprints/A-Counterexample-to-Walls-D2-Problem-October-6-2026/build/sections/02-tower.tex` (label `cor:torsion`, blob `11de0d557c37a0e6c5c261f925550181eb098f5c`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 330 — A uniformly discrete counterexample to bounded approximation in Lipschitz-free spaces

FULL_SEMANTIC_MATCH_PROVED. Model.lean Lip0 real Lipschitz functions vanishing at o, slope embedding into lp∞ gives norm sup difference quotients (diagonal zero convention), evaluation delta and FreeSpace closed span in continuous dual. Thus exactly real Lipschitz-free space isometrically. AP/BAP quantify every compact C and eps>0, continuous linear finite-dimensional range maps with uniform error bound eta<eps; equivalent to sup error<eps (compactness gives maximum). BAP adds norm≤Lambda. MainStatement countable unbounded nonproper 1-separated M, AP, no BAP any Lambda≥1. BlockStatement same diameter bound 300p²+150p+5, finite A with base and obstruction for every finite-rank norm≤p map. Exists a with error≥1/2 exactly max bound. Block does not explicitly say infinite, but finite M implies finite-dimensional span of finitely many evaluations closed, identity finite rank norm≤1≤p and zero error, contradiction. Thus countably infinite. RenormingModel same norm-equivalence constants, scalar homogeneity and Banach structure on real l1, BAP at 2B_p but not p, p=1 failure MAP. Equivalent norms ensure completeness, positivity lower bound. Finite metric M has MAP by identity and cannot witness block; unbounded discrete spaces can be proper, e.g. integers, so nonproper not automatic. No unsupported complex variant.

- Pinned manuscript: `preprints/Failure-of-Bounded-Approximation-in-a-Lipschitz-Free-Space-over-a-Uniformly-Discrete-Metric-Space-September-26-2026/main.pdf`, Git blob `42a4a4af5f83b4ef2b7438112cd1f30c81603302`.
- Source statement: `preprints/Failure-of-Bounded-Approximation-in-a-Lipschitz-Free-Space-over-a-Uniformly-Discrete-Metric-Space-September-26-2026/build/sections/introduction.tex` (label `thm:main`, blob `679d7f8df6424d23b28cefc43c2268f086656d3a`).
- Source statement: `preprints/Failure-of-Bounded-Approximation-in-a-Lipschitz-Free-Space-over-a-Uniformly-Discrete-Metric-Space-September-26-2026/build/sections/introduction.tex` (label `thm:blocks`, blob `679d7f8df6424d23b28cefc43c2268f086656d3a`).
- Source statement: `preprints/Failure-of-Bounded-Approximation-in-a-Lipschitz-Free-Space-over-a-Uniformly-Discrete-Metric-Space-September-26-2026/build/sections/introduction.tex` (label `cor:renorming`, blob `679d7f8df6424d23b28cefc43c2268f086656d3a`).
- Scope: `lean/docs/330.md` blob `0793e4e8a54582407e42022924db916f5149db98`.
- Selected `OAI.DiscreteFree.real_l1_quantitative_renorming`: config `lean/ComparatorChallenges/RealL1Renorming.json` blob `bfc08e9958e9e36b9ee9426ec42e6f236b644a5c`; configured solution `lean/OAI/Analysis/LipschitzFree/Renorming.lean` blob `20e311d5f8d9f43632ed4d5a07ca2c68d25ae16a`; actual declaration `lean/OAI/Analysis/LipschitzFree/Renorming.lean` blob `20e311d5f8d9f43632ed4d5a07ca2c68d25ae16a`. Direct imports inspected: 4.

```lean
theorem real_l1_quantitative_renorming : RealL1RenormingStatement
```

- Selected `OAI.DiscreteFree.source_endpoints`: config `lean/ComparatorChallenges/DiscreteLipschitzFree.json` blob `00155cf4cc137e39f2222272a8c4e1f457bd3a75`; configured solution `lean/OAI/Analysis/LipschitzFree/Main.lean` blob `3edcb6e37588509d79ac1f3d355f4a1245688538`; actual declaration `lean/OAI/Analysis/LipschitzFree/Main.lean` blob `3edcb6e37588509d79ac1f3d355f4a1245688538`. Direct imports inspected: 2.

```lean
theorem source_endpoints : BlockStatement ∧ MainStatement
```


## 333 — Smooth isometric immersions of surfaces into ℝ4

FULL_SEMANTIC_MATCH_PROVED. Main.lean quantifies compact Hausdorff second-countable smooth manifold charted on Euclidean R² without boundary, no orientability/connectedness premise, arbitrary SmoothMetric. MetricModel.lean uses smooth Riemannian bundle metric and target EuclideanSpace R Fin4 with canonical inner product. IsSmoothIsometricImmersion requires smooth F and pullback equality for all tangent v,w. Under standard tangent charts, mfderiv is differential; inner-product identity precisely pullback tensor equality. If dF(v)=0 then g(v,v)=0 so v=0; positive definite metric implies immersion. Conversely isometric immersion has equality. Coordinate isometry Fin4 indexing maps to ordinary R⁴. Closed smooth surfaces precisely compact boundaryless manifolds in this convention. Unit round sphere embedded in R³ then R⁴ positive example; constant F on nonzero-dimensional surface fails pullback. Not claim injective embedding, no orientation restriction.

- Pinned manuscript: `preprints/Smooth-isometric-immersions-of-closed-surfaces-into-Euclidean-four-space-September-23-2026/paper.pdf`, Git blob `d62415736986acde3b6543dabd501a743b626525`.
- Source statement: `preprints/Smooth-isometric-immersions-of-closed-surfaces-into-Euclidean-four-space-September-23-2026/build/introduction.tex` (label `thm:main`, blob `354a134780fb57012339e6357a0b7047983ff2b4`).
- Scope: `lean/docs/333.md` blob `5f2c3e53837b4695d4753e8fb097450e2c9b50ab`.
- Selected `OAI.ClosedSurfaceR4.FiniteOrderSmoothing.smooth_isometric_immersion`: config `lean/ComparatorChallenges/SurfaceImmersion.json` blob `978a4861affb2453dbf30ca444ca88771ab282ef`; configured solution `lean/OAI/Geometry/SurfaceImmersion/Main.lean` blob `1f315484a9631020214bac559541345090311d44`; actual declaration `lean/OAI/Geometry/SurfaceImmersion/Main.lean` blob `1f315484a9631020214bac559541345090311d44`. Direct imports inspected: 2.

```lean
theorem smooth_isometric_immersion (g : SmoothMetric M) :
    ∃ F : M → Space, IsSmoothIsometricImmersion M g F
```


## 343 — Symplectic ball packing in higher dimensions

FULL_SEMANTIC_MATCH_PROVED. Rigidity/CompatibleStructures.lean Phase n=Fin n→C, capacity pi sum |z_j|², closed/open sublevel sets, exactly manuscript capacity R (not Euclidean radius; radius sqrt(R/pi)). StandardForm sum real-imag determinant equals standard symplectic form via real coordinates. SymplecticOn open U, smooth restriction, topological embedding and derivative preserving form; nondegenerate form implies injective derivative, hence smooth symplectic embedding. A smooth map on a neighborhood of compact closed ball extends to global smooth map using smooth bump equal one near ball with support in U (outside U set zero); restrict neighborhood to where bump one. Thus global ambient f not extra restriction. Fin k family disjoint compact images inside open target; source closed balls explicitly defined this way. Exact inequalities sum capacities^n<R^n and pairwise distinct i,j with r_i+r_j<R, symmetric equivalent i<j. Actual main_theorem iff; packing_necessity separate. k=1 identity inclusion when r<R; r=R violates strict capacity bound and image-inside-open condition for identity. Open balls with touching boundaries not same problem. No n=2 claim.

- Pinned manuscript: `preprints/Symplectic-Ball-Packings-in-Higher-Dimensions-September-23-2026/paper.pdf`, Git blob `32b3a9146924326c2e5ba81bfd2392aba861fe38`.
- Source statement: `preprints/Symplectic-Ball-Packings-in-Higher-Dimensions-September-23-2026/build/sections/introduction.tex` (label `intro:main`, blob `7a79bb10a8ad93c134849c29fc20e9b7c1196b51`).
- Scope: `lean/docs/343.md` blob `738242c0bdf28e2d5e00163585d58290f4cf1653`.
- Selected `OAI.HigherDimensionalBallPacking.main_theorem`: config `lean/ComparatorChallenges/BallPacking.json` blob `cc3a321dab17ea0f951c598d5e016e7343ebee0d`; configured solution `lean/OAI/Geometry/BallPacking/Main.lean` blob `6263360a8b58a6d8d0dfa2158fa76a84531dc4eb`; actual declaration `lean/OAI/Geometry/BallPacking/Main.lean` blob `6263360a8b58a6d8d0dfa2158fa76a84531dc4eb`. Direct imports inspected: 3.

```lean
theorem main_theorem (n k : ℕ) (hn : 3 ≤ n) (hk : 1 ≤ k)
    (R : ℝ) (r : Fin k → ℝ) (hR : 0 < R) (hr : ∀ i, 0 < r i) :
    HasPacking n k R r ↔ PackingInequalities n k R r
```

- Selected `OAI.HigherDimensionalBallPacking.packing_necessity`: config `lean/ComparatorChallenges/BallPackingNecessity.json` blob `14dea2c98f98d5acac00fd3491a0d13d0b7abbd5`; configured solution `lean/OAI/Geometry/BallPacking/Necessity/Main.lean` blob `212468fada1f5d20f2760d0603429ad99433fb49`; actual declaration `lean/OAI/Geometry/BallPacking/Necessity/PackingNecessity.lean` blob `b04c81de26138640c8bb7083c2d43ff7e4c76d8f`. Direct imports inspected: 2.

```lean
theorem packing_necessity (n k : ℕ) (hn : 3≤n) (hk : 1≤k)
    (R : ℝ) (r : Fin k → ℝ) (hR : 0<R) (hr : ∀ i,0<r i)
    (hp : HasPacking n k R r) : PackingInequalities n k R r
```


## 354 — The isoperimetric profile of the cubic three-torus

FULL_SEMANTIC_MATCH_PROVED. Model.lean Torus=PiLp2 of three AddCircle(1), quotientMap coordinate residue; distance square root sum squared minimal coordinate differences, exactly flat quotient distance. Pushforward Lebesgue restricted half-open unit cube gives unit-volume Haar/Riemannian volume (boundary null). Smooth vector fields correspond bijectively to periodic smooth cover fields under parallel frame, norm bound and Euclidean divergence preserved; integral over fundamental cube yields exact De Giorgi perimeter supremum (positive-part ENNReal doesn't change sup since zero field included). NullMeasurable sets include completed measurable representatives; null modifications leave perimeter/volume unchanged. IsMinimizerAt quantifies all finite perimeter sets volume V. candidateProfile exactly min sphere,tube,slab with v=min(V,1−V); canonical ball radius (3V/4pi)^(1/3), tube distance in orthogonal circle coordinates radius sqrt(V/pi), slab centered width V. Shortest closed geodesics of cubic lattice are ±coordinate unit directions, carried by isometries; congruence AE matches. Branch closed thresholds include both adjacent types at ties. Complement transport V>1/2 exact. Compute equality sphere/tube at v=4pi/81 and tube/slab at v=1/pi; slab width V gives perimeter2 at interior volume. Ball radius<1/2 on its branch, otherwise Euclidean ball formula may fail in quotient. Endpoint volumes 0,1 trivial AE not selected.

- Pinned manuscript: `preprints/The-Isoperimetric-Conjecture-for-the-Cubic-Flat-Three-Torus-September-24-2026/article.pdf`, Git blob `3ccd2fbcab0b30c458ab2ff154460c7b0f7e1423`.
- Source statement: `preprints/The-Isoperimetric-Conjecture-for-the-Cubic-Flat-Three-Torus-September-24-2026/build/paper.tex` (label `intro:main`, blob `41d607570e34465c2a5ca4b96cf1b186c03b1808`).
- Source statement: `preprints/The-Isoperimetric-Conjecture-for-the-Cubic-Flat-Three-Torus-September-24-2026/build/sections/preliminaries.tex` (label `pre:structure`, blob `2e6e1387ed274cb254e85a7bbe7ffb6223688fe5`).
- Scope: `lean/docs/354.md` blob `2d94146d57e85e9ec8c0cb3ffe261ec12b7c47f1`.
- Selected `OAI.CubicTorus.unit_cubic_isoperimetric`: config `lean/ComparatorChallenges/CubicTorus.json` blob `1d5d9733d7d9f119a6cada6abf6dccb9241b9166`; configured solution `lean/OAI/Geometry/CubicTorus/Main.lean` blob `1c5eb9578de817e66d36086b6a686dcc1608da65`; actual declaration `lean/OAI/Geometry/CubicTorus/Main.lean` blob `1c5eb9578de817e66d36086b6a686dcc1608da65`. Direct imports inspected: 2.

```lean
theorem unit_cubic_isoperimetric (V : ℝ) (hV : V ∈ Ioo 0 1) :
    (∃ E : Set Torus, IsMinimizerAt V E) ∧
    (∀ E : Set Torus, IsMinimizerAt V E →
      perimeter E = ENNReal.ofReal (candidateProfile V)) ∧
    (∀ E : Set Torus, IsMinimizerAt V E ↔ StandardRegionAt V E)
```


## 355 — Unique tangent flows at the first surface singularity

UNFORMALIZED. Sep24 compact connected smooth embedded boundaryless surface M0⊂R³, maximal smooth MCF, at each first singular point unique smooth properly embedded self-shrinker, full scaling family locally smooth multiplicity one for all negative-time compact intervals in original ambient coordinates, every backward integral Brakke tangent same. No numbered scope/direct source path match. Shrinking round sphere radius sqrt(4(T−t)) has unique multiplicity-one rescaled sphere; convergence of subsequence alone does not prove uniqueness or all-scale convergence, rotating/translated recentering not same fixed coordinates. Missing MCF/Brakke/rescaling topology and uniqueness declaration.

- Pinned manuscript: `preprints/Tangent-flow-uniqueness-2026-09-24/paper.pdf`, Git blob `df4e713b42c079553231482e7b70558427e6a1b4`.
- Source statement: `preprints/Tangent-flow-uniqueness-2026-09-24/build/sections/introduction.tex` (label `thm:main`, blob `6cd6058c650e76c074d46562984e4402f6abfa79`).
- Source statement: `preprints/Tangent-flow-uniqueness-2026-09-24/build/sections/linear.tex` (label `lin:shifted-gaussian`, blob `aa1ad28922f4c984fc9404044c981f70da5d71e7`).
- Source statement: `preprints/Tangent-flow-uniqueness-2026-09-24/build/sections/phase.tex` (label `phase:no-arc`, blob `11a08d8ae40ca3c140cb742696ebd369de116715`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 367 — The critical dimension for the one-phase Bernoulli problem

ASSUMPTION_GAP. Sep24 main every nonzero one-homogeneous global minimizer in R^d, 1≤d≤6, flat; existence nonflat in R^7; critical dimension exactly7. Actual Bernoulli.nonflat_in_seven imports GlobalMinimizer, only existence in dimension7. Model.lean LocalMinimizer nonnegative H1loc with weak gradient, ball comparisons against nonnegative H1 competitors whose difference H10, energy inequality; OneHomogeneous and Flat a.e., need representative/variational comparison convention bridge. Existence gives d_*≤7, not lower bound d_*≥7; for example abstract admissible set {5,7} contains 7 but has minimum5. Flat half-space u=max(x·e,0) unit e is model flat example; zero excluded. Lower-dimensional exclusions and singular-set consequences not selected, no assertion of proof failure.

- Pinned manuscript: `preprints/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026.pdf`, Git blob `c4cb38dafa34f917b60f3d2b8c5a45793cd46e0c`.
- Source statement: `preprints/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026/build/paper.tex` (label `thm:main`, blob `6605ef6b5c74652734b5538d60606f8d36d2c8db`).
- Source statement: `preprints/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026/build/paper.tex` (label `cor:singular-set`, blob `6605ef6b5c74652734b5538d60606f8d36d2c8db`).
- Source statement: `preprints/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026/build/sections/cutoffs.tex` (label `cut:exclusion`, blob `5af6395ad700ac6569c361e9bd8f459e7a31f550`).
- Scope: `lean/docs/367.md` blob `2649fd75b650bbfae7dfdcd1737231c40dfa42d3`.
- Selected `OAI.Bernoulli.nonflat_in_seven`: config `lean/ComparatorChallenges/BernoulliNonflatInSeven.json` blob `4892dc910d9bc224a600482a5f1b0fdab8789be9`; configured solution `lean/OAI/Analysis/BernoulliCone/Main.lean` blob `6993d81ff702a817096f6bad8040bd57359ed020`; actual declaration `lean/OAI/Analysis/BernoulliCone/Main.lean` blob `6993d81ff702a817096f6bad8040bd57359ed020`. Direct imports inspected: 1.

```lean
theorem nonflat_in_seven : ∃ u : Space 7 → ℝ,
    GlobalMinimizer u ∧ Nonzero u ∧ OneHomogeneous u ∧ ¬ Flat u
```


## 375 — De Giorgi's conjecture in dimension eight

UNFORMALIZED. Sep26 main monotone rigidity R⁸: C² values in (-1,1), Δu=u³−u and ∂8u>0, then tanh((e·x−c)/sqrt2), e unit e8>0. Separate stable rigidity R⁷ for values [-1,1], constants ±1 or tanh, no energy growth premise; finite-density variant separate. Direct differentiation g''=g³−g, g'=(1−g²)/sqrt2>0 verifies plane profile with e8>0; constant u=0 solves PDE but fails strict monotonicity and stability (large support test gives negative quadratic form). No numbered scope/direct match in crosswalk. Missing exact elliptic PDE, stability and all-dimensional rigidity declaration.

- Pinned manuscript: `preprints/De-Giorgis-conjecture-in-dimension-eight-September-26-2026/article.pdf`, Git blob `d50c5dd5c03a1e0c9ec29618a0495c1cc7b06f69`.
- Source statement: `preprints/De-Giorgis-conjecture-in-dimension-eight-September-26-2026/build/sections/00-introduction.tex` (label `thm:monotone`, blob `9b6c75f3a5c9a610b1ea6c8542b8f9975fb399a1`).
- Source statement: `preprints/De-Giorgis-conjecture-in-dimension-eight-September-26-2026/build/sections/00-introduction.tex` (label `thm:stable`, blob `9b6c75f3a5c9a610b1ea6c8542b8f9975fb399a1`).
- Source statement: `preprints/De-Giorgis-conjecture-in-dimension-eight-September-26-2026/build/sections/00-introduction.tex` (label `thm:finite`, blob `9b6c75f3a5c9a610b1ea6c8542b8f9975fb399a1`).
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

## Exact source packet manifest

Reproduce by git show REV:PATH; verify git rev-parse REV:PATH and SHA256 of raw bytes. This manifest includes numbered scope, comparator challenge/config, actual declarations and examined model/TeX files. Import dependencies outside retained set not independently audited.

| Path | Git blob | SHA256 |
|---|---|---|
| `lean/ComparatorChallenges/BallPacking.json` | `cc3a321dab17ea0f951c598d5e016e7343ebee0d` | `db38b1d65cbe33115c0afab6c419e503f32df996ba492a76b0f701fccf205f9d` |
| `lean/ComparatorChallenges/BallPacking.lean` | `c4c5da5898545c1d98b50ffa8449b95f19d6b7ce` | `d41c4adfa2551c169f61eccb913cfa48a4dacfbc4dbd43c3ba1ee2de96940f71` |
| `lean/ComparatorChallenges/BallPackingNecessity.json` | `14dea2c98f98d5acac00fd3491a0d13d0b7abbd5` | `545ca1c9450f8b5e3f3abe81bdab0da72c5026e9a54bb979d5de408a04c8a995` |
| `lean/ComparatorChallenges/BallPackingNecessity.lean` | `6925cc7c92af8b479faf5c89425e5da8998f4370` | `c314a3954d5a6f13baec9fe907ac2d560435275766f959d78acbe14e472bb412` |
| `lean/ComparatorChallenges/BernoulliNonflatInSeven.json` | `4892dc910d9bc224a600482a5f1b0fdab8789be9` | `173beaa7f2f19c5d7d58c3a292f02659a254027c14d68c682218524c9eb31ae4` |
| `lean/ComparatorChallenges/BernoulliNonflatInSeven.lean` | `f1783f6743bddb9f2020e7de3c008d353a7d765e` | `47d90c7719ce7b54acbc5262a488f8f5c610691206f978ef84a9fad2c0803447` |
| `lean/ComparatorChallenges/CubicTorus.json` | `1d5d9733d7d9f119a6cada6abf6dccb9241b9166` | `fff1e3cf52e536dbc8d07a79e9643f62a8a532d72bb267dd39fed4adfeeb7c35` |
| `lean/ComparatorChallenges/CubicTorus.lean` | `29ee08365530ee2899a0038137bd0a0eeac0cb84` | `afa546a51aa6cd5b5016b3728a6a09128db21f60fff3e4d8f141c57ffbde0b2c` |
| `lean/ComparatorChallenges/DimensionTenChannel.json` | `5a25c27fc67fa49ccca958f5dc10d7306a35c255` | `48ac2ec3870a516bfb6c87dad322f996eb9772d98f03655857bd810143c12707` |
| `lean/ComparatorChallenges/DimensionTenChannel.lean` | `229466188e477a520b3a2250fc5981da4d447d67` | `5e2dadf13ad8a56778c07f0ac79d1c59b533814e94657e5dbe5ce290becda3ff` |
| `lean/ComparatorChallenges/DimensionTenPair.json` | `139e5dc7923b43097872e7bb672cd32b316378da` | `863e75ecab1349374e4d2879fae64d1f20366fd683907715f720e31e91a4cbe8` |
| `lean/ComparatorChallenges/DimensionTenPair.lean` | `9b64053b2a7231c5b0152449bb7ccd60cde6cdd8` | `0b18f44a8ed5a3f80b005b35c36257f415a3741d8027616a026c1125c3daf269` |
| `lean/ComparatorChallenges/DiscreteLipschitzFree.json` | `00155cf4cc137e39f2222272a8c4e1f457bd3a75` | `6d40763c28d0e8fe5e2a2d2c7da635fbddf4c7085af3bd41d58b20517def9bae` |
| `lean/ComparatorChallenges/DiscreteLipschitzFree.lean` | `72b4780a68158715ffeb4118d2dc132451cf9bc9` | `af1c691c7cff4a059a7fee5b6993892c0331de0ba4f0c5ab3915b7beee435e70` |
| `lean/ComparatorChallenges/EilenbergGanea.json` | `4d2114b673cda08c2df3669fd956632aa4720f5d` | `6cb3960bd51d389413da08dfa0f2df48ffd50e5ef3adf455ff0cd25d496cd870` |
| `lean/ComparatorChallenges/EilenbergGanea.lean` | `677151ca9a12208e29f94e5cad9b9735854439d5` | `2cac9f3dccc0517a9a162bee18f3b2a470d728cad57714f7492f1ee95233bf1a` |
| `lean/ComparatorChallenges/EntropyPhotonNumber.json` | `0662705794ee3ad413033e27ee2b4bc198855e39` | `6454e08f0605d1c55ceeb6cf76a19d2066d9b3c0a4c3e02f23bacf497062d72d` |
| `lean/ComparatorChallenges/EntropyPhotonNumber.lean` | `9c628526b1d068d78177afe8f37e3fd9b638d371` | `852aaa9ae3c137dcbe311da89c8467f09bb25b592c2ebb79a3d9cd079b2dd016` |
| `lean/ComparatorChallenges/ExactQuantumFactoring.json` | `6bd87d1506dbeec72589c9bd7e4ee7b2e792b4a6` | `411e9b10be6b479ccc80a30ca382e4764492e22e51717a863066e20b61db969c` |
| `lean/ComparatorChallenges/ExactQuantumFactoring.lean` | `2072f20cb47134ae2fd8eb213a9c2146e1c02ae4` | `dd2a83b9d8b644d5e18337ffd450cce1b5032188270c3bde3dc7f49e3993bb63` |
| `lean/ComparatorChallenges/FiniteEntropySeparation.json` | `5812becf13f0d72d80feedd6fbb0558b63c73ad8` | `5d030f348f4a3c30428eb96c74afc3a9c22dfc949c3157ae97cab6f1e7bf4296` |
| `lean/ComparatorChallenges/FiniteEntropySeparation.lean` | `3c538a4c995d6bc60df8fd8079933c485cdb09f0` | `2f275332f0842bb846b3e557369f8bdd150d015617a5d14bddef6e7b9362767b` |
| `lean/ComparatorChallenges/KadisonRingrose.json` | `9f495b39e6b0167217495661f2cb1cb5944cece2` | `0c1628535d774c38ef8ccb520aac0eb6f67520e4bb960a6eb70dc5dc3ab6bfb9` |
| `lean/ComparatorChallenges/KadisonRingrose.lean` | `d962126578d6a04bd6220fa45a4c1a6aac35e3f2` | `cf483338b48e3a6cf964d8e37926c171e9c483fa7d11285e6f2f15d7d6fac8fe` |
| `lean/ComparatorChallenges/Kervaire.json` | `26c9bb1351e63e805cc7c67cbd71f451b530218e` | `2a6ecc10a5f668e73b13274c2e13f3e9e7595b3e915252250cc63014c17fab74` |
| `lean/ComparatorChallenges/Naimark.json` | `eece821a90af81f467ffe5d6f9c53d709fb20696` | `a657509ed81bd3769754cb2a5c3fa0f6bf7504935c46660b3a6fe8400bbbde5d` |
| `lean/ComparatorChallenges/Naimark.lean` | `702192c1f36cc75b8ca889b3d93c4a3b26a30f86` | `68b364f0998bd30cd0ebf8c87c591267df29b97f183204e93396bda7befe86e0` |
| `lean/ComparatorChallenges/NuclearUltrapower.json` | `372362a34f307138b94aec8abf0d621028e80c74` | `327f9998ad4ccbce48b8d0fc4eabdc46cdffaaebaf6202717f0e15af4cce6274` |
| `lean/ComparatorChallenges/NuclearUltrapower.lean` | `2bf8cc14aef3be796a94f1bfa6861b6cafa17c6c` | `8b9f2669322ca4de1a9977e701fc42fc0248511ad0a2998540da0c971d6d2107` |
| `lean/ComparatorChallenges/RealL1Renorming.json` | `bfc08e9958e9e36b9ee9426ec42e6f236b644a5c` | `e9dd68ecd2c4c431bda00e65cd789f2aac34f3fe2f0a1925a73ae1c7fa168370` |
| `lean/ComparatorChallenges/RealL1Renorming.lean` | `ec37135e0c8c463a944115a1e167a17ce9860dc8` | `63fc558d5283a7cf98f7605854227904d40612bc80afdbe7800d7064f5549c13` |
| `lean/ComparatorChallenges/SurfaceImmersion.json` | `978a4861affb2453dbf30ca444ca88771ab282ef` | `a738dcfbd27933754d5927a02538cf39858d4cb438ec021464d4f6a88789df8d` |
| `lean/ComparatorChallenges/SurfaceImmersion.lean` | `23d433d80697f1031dd1236e63c38e2436b50acb` | `668f6d90af60e4b3d0a61b37d0d6ecd0709e22ddb17bb185677c26fe19c92d37` |
| `lean/ComparatorChallenges/ThomasonModelStructures.json` | `0e8d03b29c37ff03d7dbd8c48c3fd682e1c3f563` | `28eafb4f133fa8f5b5f965315e9f67153d4c5d47cb2098d05734caadb9399416` |
| `lean/ComparatorChallenges/ThomasonModelStructures.lean` | `7a89b56b5d5a4084951baec9e6af544463bb032a` | `aa3ffee573610e67b982792280731b8071a69294fef61e28835b6b19e913ac60` |
| `lean/ComparatorChallenges/VertexAlgebraNet.json` | `8bc28ea62ec8aaa0c3dd3c50b8db4a1425d56cdc` | `0ac4d5543f762c58b54f29d7afd25ac59e793602d48a31b3c49de61806b1b7f3` |
| `lean/ComparatorChallenges/VertexAlgebraNet.lean` | `06094cb4fd32fcf163a69989e6e93594347ee118` | `1cbcd552d19be323e96af9cd141b4b5fcb9eb77145fe53f2acfe14c4525371e0` |
| `lean/OAI/Analysis/BernoulliCone/GlobalMinimizer.lean` | `e0ed6819068ab8e4e1da8079d317e85c432f1f0c` | `d1a294050a326d3a59a66f3c245c22ebdd6e9c28c77003e2739b3a11a7871c17` |
| `lean/OAI/Analysis/BernoulliCone/LowerSupport.lean` | `4ee2d0427e4948ddf2bab036e7bc7d9bb8a0baa3` | `962ef7f06b797366ec59faaf67b62b61d5a15a5d28882e37f25b4a4c7f40d82d` |
| `lean/OAI/Analysis/BernoulliCone/Main.lean` | `6993d81ff702a817096f6bad8040bd57359ed020` | `d1721708a5b12bebf67c5f77201be4b3fe9b0181eceb314d0f09d8906d314a65` |
| `lean/OAI/Analysis/BernoulliCone/Model.lean` | `88b7c8966ca6313ae6e68296d3154a238585be01` | `9003d879b6be5701a0a79c47beea1f804d9639dc507d33a6234009e5227a09d4` |
| `lean/OAI/Analysis/BoundedHochschild/Cochains.lean` | `3c83de6ff4f6849a2d840ba0eb5f437282d81997` | `4db4ea41b9776365b4eb7119e628b0e6a1110af20fc1e9256228667a2641392a` |
| `lean/OAI/Analysis/BoundedHochschild/MainResult.lean` | `cd7dd9075c4cf8d61b9c77a25b1f71ff53ff6ab4` | `aded34dc78d6d8c7cf78bdeded8ec41acf99c1138ae4ac12aa7e217c04c6f7b8` |
| `lean/OAI/Analysis/FreeEntropy/Main.lean` | `fd4ff97c6a8fece850c9fd2dc2ad065a74f38585` | `51808fcad96c3a142247485bb8f5a35528330d2fbbb7b35680366dd986e5d5b4` |
| `lean/OAI/Analysis/FreeEntropy/Model.lean` | `40541e1824927f072cd7bb529a8e64e65b5541cc` | `6cd85ba6f14be631cdb3d21d577c0a5952b717db3ab0bea5aa1c7a33b92ea01b` |
| `lean/OAI/Analysis/LipschitzFree/Main.lean` | `3edcb6e37588509d79ac1f3d355f4a1245688538` | `e5353b7be3da8daf6c137417b1f24539c274d8e28d24871604deff7bb21bb955` |
| `lean/OAI/Analysis/LipschitzFree/Model.lean` | `4f94dc04b5cb8eb5bba20e4626c61426ffb8014d` | `4da2178cd386777f0836295fbff5d1d131a7a2706a0d3c0992304139925dc682` |
| `lean/OAI/Analysis/LipschitzFree/Renorming.lean` | `20e311d5f8d9f43632ed4d5a07ca2c68d25ae16a` | `f4f2f5d51771ca61fe8c04ee10cf1e1d8302ebc7ad0f4bb6305ed73bd5abbebe` |
| `lean/OAI/Analysis/LipschitzFree/RenormingModel.lean` | `964a234335c6b4e922d1e9e999a76e5742af336f` | `2eaf98e55ba2b68d0453bccdc78dfca297c8b032bc29064aa034671c04f2f437` |
| `lean/OAI/Analysis/Naimark/Basic.lean` | `305804e9a232149fcccbc35233c8bdf7c1f1541f` | `4b7fffb6c31cde6f4c53f18588a56c419508e4fdecd7d55a6b5d01b6dc35c0a6` |
| `lean/OAI/Analysis/Naimark/Tracial.lean` | `50c4d65fac9e1b56db5616fbd8640006e226947b` | `9d717f2af3fec6df38f967a063b18820c2e787286ab860494ad9f65ccfb73975` |
| `lean/OAI/Analysis/NuclearUltrapower/Main.lean` | `f9c5f62c3da04f210171192b65165a027f7f9536` | `e17c4f760c507c1f82a7ac60cfab16c26c710335a74ee4fb774d2fe62eb32fb4` |
| `lean/OAI/Analysis/NuclearUltrapower/Model.lean` | `7dbccf6d32410593d1c3b1351b8a1c9e1f2775f3` | `7c771bbe86ec635fd0b843fa5f3129766b873ed3466a96f78dd0c326779cfd07` |
| `lean/OAI/Analysis/NuclearUltrapower/Obstruction.lean` | `6f6b99f729152e24de6fb92b2abb237c7be80474` | `923b27d0aca641cd3c8d1342316c52f0fd8337c04e515c85981e37fcca12ab2d` |
| `lean/OAI/Analysis/Quantum/DimensionTen/Channel.lean` | `078473ffdf4fe43b215a17bd18616c9d44b90530` | `e5abfdf7cee6db3d7675c2d4d83d13c2d4a9383caa05aa4c748d5d47d4d5c0bf` |
| `lean/OAI/Analysis/Quantum/DimensionTen/Main.lean` | `5ad9a167579a79361592218cc549c2623d718d8a` | `9d022a7c7e71d9f28bd2563ded2473795246191a231136fa034b1318b4773932` |
| `lean/OAI/CategoryTheory/Thomason/Definitions.lean` | `7637ef6fadbb1e82b0682c911487f548cb7bdf74` | `b98c53dda6519d4b06cd94dc1c60a360332350e6040777fcff13b44d3f568508` |
| `lean/OAI/CategoryTheory/Thomason/DimensionOne.lean` | `102b7ae19a207885e9baba0d3e662a9178ccb220` | `2b97a85ecb830f10d70bf3809ceac49f65ea004ebddbc39484a57ff33a34be18` |
| `lean/OAI/CategoryTheory/Thomason/RankedFaithfulness.lean` | `92c8818cf41e1aea4d8773d76a1153b5f4dde402` | `c32ec14d6ab95361a80153bda7dfd5091e98c708d3340e795f977470382f81b0` |
| `lean/OAI/Computability/QuantumFactoring/Basic.lean` | `ef0e98a236705b9d8e6d63b417c8978270c15225` | `382878cb91866dffe60fdcb8bd73d86ea27c3a7b807b7fa231c01363ece9d1d2` |
| `lean/OAI/Computability/QuantumFactoring/CircuitSemantics.lean` | `48b5af9417b3dd90fdc7703e0eb97f4d94ca897e` | `d75ec530639c209ffb407846976e28bfd4a73e8e31b11bdbafb1052860fe230d` |
| `lean/OAI/Computability/QuantumFactoring/GateSemantics.lean` | `774074f372418c785aacbaecc3c9ff051eca7afc` | `6667c39c272f4db0704ab1a4cff15275eba1d0b07a47291e632fac9e41b33394` |
| `lean/OAI/Computability/QuantumFactoring/Main.lean` | `005c5715bf5beb80baab3ee20bc4ffbb4bce6d4c` | `82ec05e35fc83a4d57a49b606a59a835e91e682139729e6fcaaf7dc3a535be78` |
| `lean/OAI/Geometry/BallPacking/Main.lean` | `6263360a8b58a6d8d0dfa2158fa76a84531dc4eb` | `2c34ea5f15bc7eceaf100c6a461586c93ac138e8773caf858af0793510e3b954` |
| `lean/OAI/Geometry/BallPacking/Models/BallVolume.lean` | `8fe4f8c08e5010b4c4c86beb86e63435c7a40bbb` | `fc984f1a47cc28225ab848b20174e7ac6f876eb7e6bda28bab8baa6b9cc3ff22` |
| `lean/OAI/Geometry/BallPacking/Necessity/Main.lean` | `212468fada1f5d20f2760d0603429ad99433fb49` | `56875984a8ac2e7a411005340ba0ba99b7bbe21a3be4aba6ba8a78b26693131a` |
| `lean/OAI/Geometry/BallPacking/Necessity/PackingNecessity.lean` | `b04c81de26138640c8bb7083c2d43ff7e4c76d8f` | `a29413a92ded96fa604744c48af908bc7aeb6260d091749a77911b6428f5102a` |
| `lean/OAI/Geometry/BallPacking/Rigidity/CompatibleStructures.lean` | `6c98d1f34c3149afe24cb7ecd263cd83a868fb67` | `901b28e8508e289d7b6128c00110582b50ccda804f665376e0731b88870c087a` |
| `lean/OAI/Geometry/CubicTorus/Curvature/TorusC2CMCAt.lean` | `67327704096b6c98938d462de9b15be157c85816` | `d7485e31014c808ceee039d50e84cbc90f1ca93287793b4e7982aefe756671c9` |
| `lean/OAI/Geometry/CubicTorus/Main.lean` | `1c5eb9578de817e66d36086b6a686dcc1608da65` | `b88a39c7e6d16372e7aaf4380930b44496e904fcfa59cc45013fa22c49ea9d0b` |
| `lean/OAI/Geometry/CubicTorus/Model.lean` | `6616e6486bd599ea5e406c22e9d548cf3d9445b0` | `9781a1081b6323135ad1b336012d9fe08eaab3617db9eefcc5f40c6463e285e5` |
| `lean/OAI/Geometry/CubicTorus/Regularity/TorusC1Boundary.lean` | `e0e4552b94935795638baf212653f8860e05b8a3` | `9bb7aa6e0e4301a7838f0ddb6e1aed42e7c384b3d007ce437dbebbcf00768bc3` |
| `lean/OAI/Geometry/Immersion/ClosedSurface/MetricModel.lean` | `5b9fe4aed084c3678707ca389cdcec7318e6cc10` | `e3b19c59f0feac463584383636ea5d1bf94a6256fe65f6a94fb6714a2e383a71` |
| `lean/OAI/Geometry/SurfaceImmersion/Atlas/AtlasMetricLimit.lean` | `0ec5b63e50cdbaefbedfcbe858a7ec4c0dcf4def` | `dc4e82196ea1a7becd3da391bf22d360b7d8f124c20fe6dc177b65143655b13b` |
| `lean/OAI/Geometry/SurfaceImmersion/Atlas/CoordinateIsometryMetric.lean` | `f9358f9f76905e255a4a77ad49bff97b3e020415` | `5b885aeff7f2581208a858efc6d66beb16e1695a4a1e98519ed267dc80c04055` |
| `lean/OAI/Geometry/SurfaceImmersion/Atlas/CrossAtlasExactGeometry.lean` | `c453d99ba8d251f88194d34fe4845f2695ad4a9e` | `9014319a74c1ae24f5296179f001262080e11c0312d75f3e647444ccd836a137` |
| `lean/OAI/Geometry/SurfaceImmersion/Atlas/IndependentExactPhase.lean` | `bc6fa4b5613d1f7fc4788c0e2c23a9c9dfef80a3` | `a119ccd766abf565aa554883e72f339a7efc3be656cb64f12ca2355ae9ce0430` |
| `lean/OAI/Geometry/SurfaceImmersion/Atlas/OuterPhaseConvexity.lean` | `3087660061db10fc1804b6a71a04c743f4990a78` | `be32460653aca36274770725267ab808760a0b12613dbdce09b18f74d73a17c9` |
| `lean/OAI/Geometry/SurfaceImmersion/Atlas/OuterPhaseGeometry.lean` | `f532c939217f7ca42c17aac14efbcbb2714c59b8` | `60f21d0faf64949a8127036137f329ffd3815725a0f79450da4d5bd4d98c4edb` |
| `lean/OAI/Geometry/SurfaceImmersion/Atlas/PhaseBoundaryCurve.lean` | `dd66e9964fac958569a09904aa477d16128f3d85` | `0e91bc460b405cb2832daaf34b040783e0021d0cf1f3dd2e2b9d6144e053ce15` |
| `lean/OAI/Geometry/SurfaceImmersion/Atlas/PhaseChartTransition.lean` | `29eca86f88ac3124615105f34e0097e8b48a0481` | `8fabd0a0f86e57db3d7a82e215f0ab134dedf9d085cbc41d417a19947877e282` |
| `lean/OAI/Geometry/SurfaceImmersion/Atlas/PhaseCurvePairGeometry.lean` | `2a5067157191894358237af71c19facbb8ed34b1` | `f16ccc07c5212f347c2f72cbd4a5c040445d3a31079d4e3cccf29c42a20f86a7` |
| `lean/OAI/Geometry/SurfaceImmersion/Atlas/PhaseExteriorDomain.lean` | `7abf6138fefeb62acd397c4953a6d948560accbe` | `1f3064dba6a30ab8f5982fa5ec268a7552a2df7104f125e49fc4b979848b9a86` |
| `lean/OAI/Geometry/SurfaceImmersion/Atlas/PhaseGaussBound.lean` | `06bd3c897d748758e9f97fd58c3da02b6b63a9ab` | `c4051077500b7521daedabfcbb024d2e40f03cfd94424b5ade8d7a76a8cc9888` |
| `lean/OAI/Geometry/SurfaceImmersion/Atlas/PhaseGaussRepresentative.lean` | `5dd93d99be2612492a293d73281e89607415a4db` | `55753ca976afb1ae514240fffb5fa3b5387bce29b5e3aac3caab76ee9abf0059` |
| `lean/OAI/Geometry/SurfaceImmersion/Main.lean` | `1f315484a9631020214bac559541345090311d44` | `4d159a8cd8605b4c86e45cb069c217a3193a5239728748dc333b4a3fe862d85b` |
| `lean/OAI/GroupTheory/Kervaire/Main.lean` | `4e49368257d060a0339236acb8e04a5d338c8a6f` | `458eafdcecf2ed10a80be80ce9c3d5d191fb853cee9a3542ea41fe7de47683bb` |
| `lean/OAI/InformationTheory/PhotonNumber/Basic.lean` | `7c8619d6b039b9b37d5dbd1893c3604b1f935f90` | `cf1235bc80ca5f00ffb4934101e1aa54c1ae326514d36108c3d88f5e0cdb96e8` |
| `lean/OAI/InformationTheory/PhotonNumber/Inequality.lean` | `03d92853f7c8985d2c89f51cbc22ab6a5fe69ef4` | `ea6ae6420e0f1fd4f51348ad12a9524701a2d0153281a5cd60462635ef75f245` |
| `lean/OAI/RepresentationTheory/VertexAlgebra/MinimalComparator.lean` | `264f01a9ad4f2e003e8b5144f6b05dd0fc757871` | `7f89202fb23a6d709e2d7d306516897e66b64581511f7c3be9ef4c9afebba78c` |
| `lean/OAI/Topology/EilenbergGanea/Main.lean` | `86f93d30dd4091b19dc26ba8a2cf266480ddbad7` | `6abaec7af0c25bfb8eb99ca0b7160ef796fe700565b82d95a4edd9063dcd31b3` |
| `lean/OAI/Topology/EilenbergGanea/Model.lean` | `f0ba9b49c69e396c719d2176f309b1d586bc4d24` | `1a64c9f2d4013a0b4031b7d8f4272bca2778aa9cc1a72331109d0f88f57884b4` |
| `lean/OAI/Topology/EilenbergGanea/Seed.lean` | `324c50b1d9d66adf87b9ac91fba8eabef4b84014` | `ffb45895719fb119624ca1a68b5e8c89366f3b8b521660819d581542853b250e` |
| `lean/docs/249.md` | `dff8a4c12de8dee1a3e9ded98a1fd820f4262493` | `d415c1e48a740b7df71d58dbaaee6b6b6b6032f3d19a90d14ecb68d6ab6e575d` |
| `lean/docs/272.md` | `959f2b1015727cd054c8786a340c3abaa284c78c` | `9408c19dfdf984220c4a16f0ec7c7088bbaf77ff5f7c03d858159091c5d64c06` |
| `lean/docs/273.md` | `d46c3d65b74c8831e63194b5c174e4f4b863f0fd` | `78e1bacfac6f4ffe223e3607912563c718c0840d2775304db9ad192ad9ff1259` |
| `lean/docs/279.md` | `2217dfc3bb1e3cd8455177e3c0fbdf1e9446a20f` | `70edc97191b737cec8ade36d26bd53cd0c75f9c0e33c8afa53e7ce32ee67a88d` |
| `lean/docs/280.md` | `8d018ccad0b0dc0505b15112d49b8d84d19d2bec` | `0958014bafcb7baa254378b37d31b5a54360b3de237cbc5e4f6be14afa8789b0` |
| `lean/docs/292.md` | `a6f876b86751a164d581b0841c5be2078260f99c` | `0c2e1f10e2cd722ad79305b9061aaf85ffdfb013887ce0a60898e04eab8b4674` |
| `lean/docs/295.md` | `d16c3ee0110ecbf28cf66f4f55d2a2aee898c747` | `e9d070126e226f55f07cdbaee5ce5ced8c660c7cda31ca0c7868c722f874f629` |
| `lean/docs/297.md` | `c7330efc3100050dd191c1cfe24d6807aafab8b4` | `5d0717736953a9833486896e53d80a456b63d4ce530a2b7888a8ad374e452fe4` |
| `lean/docs/298.md` | `aebc04d1615efaa41f701aa58e625e0616e14c8d` | `59af2fab17f45319cd14542b9ca45bf7baf7decbd6c73f07e4d5b207582e594d` |
| `lean/docs/317.md` | `4b60778639253c6f9e0e02712dffc489db4698cc` | `3cd6360f128b3873567572fc77537e308a203bb91f7c4ae250fee90336bff114` |
| `lean/docs/330.md` | `0793e4e8a54582407e42022924db916f5149db98` | `fad8486a7daeef55a8280172ea655b34a705cd8985a7491445f2015b31449b7f` |
| `lean/docs/333.md` | `5f2c3e53837b4695d4753e8fb097450e2c9b50ab` | `411de27774e13e69432f2f0f4a3ada67bc2f06c34975f7aa178b7c7ba88368ef` |
| `lean/docs/343.md` | `738242c0bdf28e2d5e00163585d58290f4cf1653` | `4991f75c4b7983e95b11c206269f94c30d4efd60a8f4d3742f3a4e928b946f64` |
| `lean/docs/354.md` | `2d94146d57e85e9ec8c0cb3ffe261ec12b7c47f1` | `b7913858f28af7bde03cbbb2e7276e26512aa4e9805cd3ee8ad78c94fef0a784` |
| `lean/docs/367.md` | `2649fd75b650bbfae7dfdcd1737231c40dfa42d3` | `ad770d8f4449129cb95ad6c1b0b248e033f85e97cbcdcc20c25842a14e40d4fb` |
| `preprints/A-Counterexample-to-Walls-D2-Problem-October-6-2026/build/sections/01-introduction.tex` | `20c92dbe8f1351df20755959d18b7bc0b20aa784` | `cad63192ea3fc144b03804d01ca11a7d77485ea17838e3a67fad0285b10b8606` |
| `preprints/A-Counterexample-to-Walls-D2-Problem-October-6-2026/build/sections/02-tower.tex` | `11de0d557c37a0e6c5c261f925550181eb098f5c` | `adf831b6c2186518aebab337e8a49105fa3be8189f9dcd8d50ac99384f71ce56` |
| `preprints/A-counterexample-to-Naimarks-problem-in-ZFC-September-24-2026/build/sections/bridge.tex` | `7cee04dcde1ae1e81561a9925ac78b6a1903d574` | `ef183de8d18650d8daac912c830054611d0ced637de015b3e0871b5f3c893d7e` |
| `preprints/A-counterexample-to-Naimarks-problem-in-ZFC-September-24-2026/build/sections/construction.tex` | `efb3c6cd5adc3fbe645a82f1003dcff979eda56e` | `1711b85f3845b93488da71b68c54551d9a99b48f7810be50cea11de1a203d349` |
| `preprints/A-counterexample-to-Naimarks-problem-in-ZFC-September-24-2026/build/sections/introduction.tex` | `2e39ab37502985409779071bd4ed17daffa88c0b` | `1d6dd0bc157a40b3a57c4dbc57f1ecfb146cd5c691e41a484df26dbe580e3cf6` |
| `preprints/A-finite-entropy-separation-of-microstates-and-nonmicrostates-free-entropy-September-25-2026/build/sections/01-introduction.tex` | `1065ae87c547c26cebdc839e366d1e2e3e340ad3` | `c8f994ac66ba075f250f7b5c98a3e09480c1ad5f132fcc4dbdf533e948af3534` |
| `preprints/A-finitely-generated-counterexample-to-the-Eilenberg-Ganea-conjecture-September-23-2026/build/sections/introduction.tex` | `87ad72bcbf1b1a04b84fe59de6f4dc88d1358957` | `b10a8438aea0b9c2bfe0edfb91f788faaf2ae855e03e2b59b628cc2cef302eba` |
| `preprints/A-finitely-generated-counterexample-to-the-Eilenberg-Ganea-conjecture-September-23-2026/build/sections/presentation.tex` | `6dec2bf7e5b48166caf369777c3bc96fed15ca4c` | `9929a7cc140224b9a88ce20eb4b84471d97e4c704955b2a4f6503d2a3f1af570` |
| `preprints/A-singular-normal-affine-surface-with-free-tangent-sheaf-September-23-2026/build/01-introduction.tex` | `7d24136cea7cecc8aa98cdc2b57bac7c0395b036` | `fc2c500e5504e17e625fb4cc7ed29f9ab4af86232c383e358cb1dbb8f47c87d8` |
| `preprints/A-singular-normal-affine-surface-with-free-tangent-sheaf-September-23-2026/build/06-algebraization.tex` | `0bfcb72392f1bc6747816bd5fb8e0263d05d4527` | `e83c26b8f4f03db40d762e45bdc49faa6a972bbd542bc8cb2f9f4ae4ebd96f6a` |
| `preprints/Almost-Linear-Time-Maximum-Cardinality-Matching-in-Sparse-General-Graphs-September-24-2026/build/sections/01-introduction.tex` | `53a327b7e989e918e3a3d0faafc4d24c8b37a14f` | `26eceebaac6b2ad869c9aa7451c9d57c98e835703130edbefc45a1a637503c22` |
| `preprints/Almost-Linear-Time-Maximum-Cardinality-Matching-in-Sparse-General-Graphs-September-24-2026/build/sections/04-projection-analysis.tex` | `c4676e3a6d8751c8e413955ba5bd4fd4008db8c9` | `06958b3d53b336f4dc0bb929d60ce729b03f9a230022b75e7ca3425540cd41a1` |
| `preprints/Almost-Linear-Time-Maximum-Cardinality-Matching-in-Sparse-General-Graphs-September-24-2026/build/sections/07-backend-quality.tex` | `bfa1df9282f73b44bf998ade61fbe94e4f5e3bf5` | `01699a433457bc787331cc2e76f8e99aa7697206be49ab7a639d43653d379401` |
| `preprints/An-explicit-obstruction-to-nuclear-norm-ultrapower-embeddings-September-23-2026/build/consequences.tex` | `1d4bb1d209c2c2ea25eb6ca2c30e8260a0a44593` | `9f88771d8e5a47b4ba22336b2dfff27efd07e95aee68f3e651b70059eaed1d74` |
| `preprints/An-explicit-obstruction-to-nuclear-norm-ultrapower-embeddings-September-23-2026/build/introduction.tex` | `2623a77300731b0d5078d7c7d8e87805a3254a5f` | `585e863dab7d4a75694d1308d9ae0bd1dd83c1ccc4578cbab44a6a1baff48221` |
| `preprints/De-Giorgis-conjecture-in-dimension-eight-September-26-2026/build/sections/00-introduction.tex` | `9b6c75f3a5c9a610b1ea6c8542b8f9975fb399a1` | `d642c4b16d4d709f2023759fa51a07cadcf39b7026b2ec901c7b70c876c0545c` |
| `preprints/Entanglement-with-zero-distillable-secret-key-in-local-dimension-ten-September-27-2026/build/source/sections/introduction.tex` | `b88f716d0569c3ec36b8a6e3bfec1514ffdd4224` | `a2eda7fe4b6cc97df88acdcc56c8a5392b64cc994ff456cd298e0ae6a3f35d1d` |
| `preprints/Exact-quantum-factoring-over-a-fixed-finite-gate-set-September-25-2026/build/sections/01-introduction.tex` | `7e52b19b68edc10d53cedf0c7eca6acc0ca47c22` | `6d001bb685b08498db9cf76aa31acb99c28928606025ca746ffa114eeb5be7cc` |
| `preprints/Failure-of-Bounded-Approximation-in-a-Lipschitz-Free-Space-over-a-Uniformly-Discrete-Metric-Space-September-26-2026/build/sections/introduction.tex` | `679d7f8df6424d23b28cefc43c2268f086656d3a` | `05790d3fab9282be737d54f53b4bf1c5c223a4932c1e1ab3a06110dfa1161347` |
| `preprints/Monochromatic-finite-sums-and-products-in-the-positive-integers-September-23-2026/build/sections/01_introduction.tex` | `fbab5cc6baf5652f5b568387ebcfc398e4574afc` | `4598c20bd1300e28661319cc656e3f4937a3a0f44aebd50f1f3786887d0adb54` |
| `preprints/Monochromatic-finite-sums-and-products-in-the-positive-integers-September-23-2026/build/sections/02_framework.tex` | `baabc38afb62145402641b42ae822ca7634b587a` | `62d170d52d3e1197c09270100c1a97e215d123b7187e54a0a20c4a86f03273dc` |
| `preprints/Smooth-isometric-immersions-of-closed-surfaces-into-Euclidean-four-space-September-23-2026/build/introduction.tex` | `354a134780fb57012339e6357a0b7047983ff2b4` | `2ded4c842d51747a4d652e82a9141cd5ba00ca1f277e826fb7cd8033c69fd3ff` |
| `preprints/Strongly-rational-unitary-vertex-operator-algebras-and-conformal-nets-September-25-2026/build/02-energy.tex` | `c71755e9fcf41d537ac8e2560433531700bb5160` | `b416fc1ba95d17577cdb2af60dbb8b8a526024290b0b0c650436af7f6dc25c5a` |
| `preprints/Strongly-rational-unitary-vertex-operator-algebras-and-conformal-nets-September-25-2026/build/main.tex` | `203b871026eee708dd930dab0b0255b94bc3f423` | `6e45cc68696929204a6e7b64394a0430fa6c0f33b2f5d1d696be1cc2a189ca68` |
| `preprints/Symplectic-Ball-Packings-in-Higher-Dimensions-September-23-2026/build/sections/introduction.tex` | `7a79bb10a8ad93c134849c29fc20e9b7c1196b51` | `7f58906e236202bf6b03a20af119532e507fa4db9c1a24ea70eb34dba622fe65` |
| `preprints/Tangent-flow-uniqueness-2026-09-24/build/sections/introduction.tex` | `6cd6058c650e76c074d46562984e4402f6abfa79` | `31a9efb2bf5f99bcb3e1696538d3b5a0aa65cc195f1792ae9cd00f30a6fd46bc` |
| `preprints/Tangent-flow-uniqueness-2026-09-24/build/sections/linear.tex` | `aa1ad28922f4c984fc9404044c981f70da5d71e7` | `dde64dbf1dc4af3b9be3b26034a8300dda0aedb216dbc1fc81df83852080b573` |
| `preprints/Tangent-flow-uniqueness-2026-09-24/build/sections/phase.tex` | `11a08d8ae40ca3c140cb742696ebd369de116715` | `dee4d112ca365ee287fc958429513d2ab9107950bff9d01148669204ea3f8830` |
| `preprints/The-Isoperimetric-Conjecture-for-the-Cubic-Flat-Three-Torus-September-24-2026/build/paper.tex` | `41d607570e34465c2a5ca4b96cf1b186c03b1808` | `ab75095f542adf4073a41a26a3c3ae97be7b55fa19674ec4fb4c288f7145a813` |
| `preprints/The-Isoperimetric-Conjecture-for-the-Cubic-Flat-Three-Torus-September-24-2026/build/sections/preliminaries.tex` | `2e6e1387ed274cb254e85a7bbe7ffb6223688fe5` | `65f89a86d3ab83fa6fc8d29ba84e04c3b3aeaaf0e78cfeea422dd1d6c2befc42` |
| `preprints/The-Kervaire-Invariant-Problem-at-the-Prime-Three-September-24-2026/build/sections/ascent.tex` | `f6d6fc608bce79f291b1f82ba62fccef0a2e6655` | `7b29b09d4404a5960e1debcd65137e9ae578c72ca71c0764f675f014fff6e411` |
| `preprints/The-Kervaire-Invariant-Problem-at-the-Prime-Three-September-24-2026/build/sections/introduction.tex` | `d1536b1869dc21e42a5cc9b3aeb6d36c6e4fe1f7` | `e7a1e4308ded4c600ac735b24fbc79c3e94bfda0cbe768aa9dcc7cb3ef46f809` |
| `preprints/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026/build/paper.tex` | `6605ef6b5c74652734b5538d60606f8d36d2c8db` | `13195acd1719a8a56dc56c5684a9a60e12ab88034696cd6011711f6e42151b81` |
| `preprints/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026/build/sections/cutoffs.tex` | `5af6395ad700ac6569c361e9bd8f459e7a31f550` | `5aaba742c655ec244124d796669812563ce179e2f55f488512139fd8d1ec9d2e` |
| `preprints/The-entropy-photon-number-inequality-September-24-2026/build/sections/00-introduction.tex` | `f5225e23f43d43602b1dff966884448f3a8ed875` | `e9aacce4cf725d58cd99276a76c989adaee998706a3ffab2a2c0676b506ffb04` |
| `preprints/The-entropy-photon-number-inequality-September-24-2026/build/sections/02-interpolation.tex` | `27b3151d94457615bf65e8be2ffe9f102656f900` | `fa0efd354ad4de0c006c259d638bb443e8d2a67b66aef372881379521ddf04ee` |
| `preprints/The-hypercube-Ramsey-number-has-linear-order-September-23-2026/build/sections/01-introduction.tex` | `e16a38b324b1a91223817eb9561933c33dc9d96c` | `d97a6b6fefbbcc87335699c12e1802ac8ba59b13d8940fd6b5361d7db5d9196c` |
| `preprints/The-hypercube-Ramsey-number-has-linear-order-September-23-2026/build/sections/07-a-small-power-key-grid.tex` | `23a598c8b4b05eed01bd459be46e338caa6049f5` | `4010a2f088fd2ccdae3405cc3ea2b286a07259b70ab2b75693972dd3bc6d5696` |
| `preprints/The-hypercube-Ramsey-number-has-linear-order-September-23-2026/build/sections/11-jump-to-large-bias-only-at-linear-budget.tex` | `79815940b2f51017ed71a5acd56222298161b8f6` | `fccef4479b2305dff7417e5d2fc8bcc361d27461a6a62d9d0c9a167e180c2434` |
| `preprints/Thomason-Model-Structures-in-Every-Strict-Higher-Dimension-September-25-2026/build/sections/01-introduction.tex` | `df01a212b04c629ea4b6efeafaf295a39cc6a5bc` | `fb8ad87400e64fa582bf54cd1bf501861be6b3e7d49d837c6dc538282dfc76e2` |
| `preprints/Thomason-Model-Structures-in-Every-Strict-Higher-Dimension-September-25-2026/build/sections/04-labelled-pieces.tex` | `c562bcaefea1e6f38a5c97e096d1ff8f4d1761a5` | `879d685b1878e453642f394cf9cbe646fec809e64f4539bfec7e4df9a1a3dfaa` |
| `preprints/Thomason-Model-Structures-in-Every-Strict-Higher-Dimension-September-25-2026/build/sections/05-couniversality.tex` | `ebfb78e47ea34c87385fb934230e27e1ba071b5b` | `5fa75d15ee7b2493911a0e67c1dff006f08c73cd781a0c6ca724600a3ca0d493` |
| `preprints/Topological-triviality-of-mu-constant-families-of-surface-singularities-September-24-2026/build/sections/01-introduction.tex` | `430afefe4c34f814344a10beb74450ca17e15c8f` | `7d76ec1c417d7dfffa1a01b212d685ee71034ddf74f98c4c4e91c29a3a4ca509` |
| `preprints/Topological-triviality-of-mu-constant-families-of-surface-singularities-September-24-2026/build/sections/11-numerical-assembly.tex` | `2a0a79922eab394da2fef27172dfcdd0729fdbde` | `c91f68cf008828ad3a93963a2c90b8088b599974220a6b96a3a0b765a01369aa` |
| `preprints/Topological-triviality-of-mu-constant-families-of-surface-singularities-September-24-2026/build/sections/13-lifting.tex` | `b397bc90620b80b8ca72a885ae328ccc9320f59b` | `2270ad75553e2b8c631b6ed532df56d2ae280b74510718c58f90d28a88b17ee0` |
| `preprints/Vanishing-of-higher-bounded-Hochschild-cohomology-September-23-2026/build/sections/01-introduction.tex` | `96536e3ebdc3d10677b29695f4e29f334c3c6831` | `ddec01dc15fa257e3f1e85004b54225dd43df633bbdfa957de98353c069ce4b2` |
| `preprints/Vanishing-of-higher-bounded-Hochschild-cohomology-September-23-2026/build/sections/02-walk.tex` | `f0a42364a061cd6d6319d540e3dd7e1e389457c7` | `3d1015a1c20d2cfc8a4c8991652d93eed756763cd982cbc28a53fd625b7b3314` |
| `preprints/Vanishing-of-higher-bounded-Hochschild-cohomology-September-23-2026/build/sections/03-liouville.tex` | `0d0baff4fc565f6154b1e1b6ab25bb7d4d4bf91d` | `7782c390e534a15d35d7aee470ff425fcb6823c4073b29886f3dbffbc8d31622` |

## Disposition and cumulative coverage

{'UNFORMALIZED': 9, 'PROPOSITION_LEVEL_ALIGNMENT': 5, 'ASSUMPTION_GAP': 3, 'FULL_SEMANTIC_MATCH_PROVED': 7}. Cumulative after protected admission: 158/372 (52 full,59 aligned,19 gaps,28 no mapped); 214 remaining including separate legacy 342. No fresh compiler replay, proof certification, or campaign-wide theorem validation.
