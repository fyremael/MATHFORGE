# WP03 cohort 09: twenty-four-family manuscript-semantic review

Owner: [MATHFORGE #332](https://github.com/grandchallenge/MATHFORGE/issues/332). Upstream openai/math@1581d4cbdd69a0faf34b2089614fe2a814316a6a, tree 45074722c918576d65b4c8be9686c76f508ba696. Protected base 96c6e822fdfbe9429a96afc0e954f726e7496207. Scope: selected proposition/model correspondence only; no proof-body adjudication, promotion, or certification.

## Selection and evidence boundary

110 already admitted IDs excluded, plus separate legacy 342. Prior set including 342: 001, 002, 003, 004, 005, 006, 007, 008, 009, 010, 011, 012, 013, 017, 019, 020, 021, 023, 024, 025, 026, 027, 028, 029, 032, 034, 036, 047, 050, 056, 073, 075, 081, 083, 085, 091, 094, 096, 098, 103, 105, 106, 108, 111, 112, 118, 121, 124, 126, 127, 128, 131, 132, 135, 137, 139, 144, 145, 146, 148, 151, 152, 155, 156, 158, 159, 160, 161, 168, 169, 173, 176, 177, 179, 180, 181, 183, 185, 190, 195, 196, 198, 232, 233, 236, 241, 242, 244, 248, 252, 253, 257, 276, 277, 294, 296, 299, 301, 312, 322, 326, 327, 328, 329, 334, 341, 342, 358, 362, 370, 376. 261 nonlegacy families remained; 372 total including 342. No remaining indexed WP02 revision-risk family; three withdrawn source rows have no family IDs. Impact nominations: 245, 246, 287, 288. Ambiguous stratum: first ten remaining single-manuscript numbered-doc families with no source-manifest match, excluding impact nominations, ordered by canonical family ID: 187, 188, 189, 191, 192, 194, 214, 221, 231, 234. Baseline: all 95 remaining single-manuscript families excluding impact and ambiguous strata, ranked by SHA256 of UTF-8 "1581d4cb:WP03-C09:"+ID, lexicographic digest ascending, ID tie break; first ten 093, 314, 063, 369, 255, 323, 054, 303, 141, 306. This is a reproducible conditional stratification, not uniform across 372.

24 distinct families, 24 pinned manuscript entries, 18 numbered docs, 24 configs, 47 unique selected declarations. 6 bounded no-mapping dispositions have neither numbered doc nor direct source-path match. 0 exact-name joins to historical WP01 200-entry receipt index; this is not failure or proof of lack of technical evidence outside the index. No fresh Lean build. Source TeX, not rendered PDF, is compared; PDF blob identifies edition. 175 retained source files byte-verified against exact local Git objects, Git blob and SHA256 identities below. Local execution is OS-account only, not independent authentication.

All full matches are model/statement correspondence, not theorem validity. Supporting corollaries outside the selected targets are explicitly distinguished. F191 gives a newly reconstructed mathematical bridge from actual uniform-construction lemmas, not a new Lean declaration.

## 054 — Irrational cubic fourfolds with Hodge-theoretic and categorical K3 associations

UNFORMALIZED. No numbered scope or direct source-path match in protected 173-paper/200-declaration crosswalk. Main claim: above a fixed threshold for every admissible discriminant d, very general cubic fourfold in Hassett divisor C_d is irrational and its Kuznetsov component is exactly C-linear equivalent to derived coherent sheaves of a smooth projective K3. Admissibility d>6, d=0 or 2 mod 6, no factors 4,9 or odd primes 2 mod 3. d=14 meets arithmetic criteria (not necessarily threshold); d=8 fails 4-divisibility. Hodge isometry and Hilbert-square corollaries not substitutes for irrationality. Missing source-declaration bridge to very general, rationality, admissibility, and derived equivalence.

- Pinned manuscript: `preprints/Irrational-cubic-fourfolds-with-geometric-K3-categories-September-24-2026/Irrational-cubic-fourfolds-with-geometric-K3-categories-September-24-2026.pdf`, Git blob `a63fc6dbec70390dd6ce4a8150a964e68c9c4283`.
- Source statement: `preprints/Irrational-cubic-fourfolds-with-geometric-K3-categories-September-24-2026/build/sections/introduction.tex` (label `thm:main`, blob `39cdf5fea30e3e7322827dda9a4a681ec62d1b1b`).
- Source statement: `preprints/Irrational-cubic-fourfolds-with-geometric-K3-categories-September-24-2026/build/sections/introduction.tex` (label `cor:associated-k3`, blob `39cdf5fea30e3e7322827dda9a4a681ec62d1b1b`).
- Source statement: `preprints/Irrational-cubic-fourfolds-with-geometric-K3-categories-September-24-2026/build/sections/introduction.tex` (label `cor:hilbert-square`, blob `39cdf5fea30e3e7322827dda9a4a681ec62d1b1b`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 063 — The generalized Mukai conjecture

UNFORMALIZED. No mapped declaration in bounded crosswalk. Smooth connected complex projective Fano dimension n>0, Picard number rho, pseudoindex iota (minimum anticanonical degree of rational curves); rho(iota−1)≤n, equality iff product of rho projective spaces of dimension iota−1. P^n has rho=1 and iota=n+1, equality; P^1×P^2 has n=3,rho=2,iota=2, strict. Picard rank alone cannot determine equality. Missing precise Fano/rational-curve model and rigidity target.

- Pinned manuscript: `preprints/The-Generalized-Mukai-Conjecture-September-24-2026/article.pdf`, Git blob `157a5db1f41244d49b3fa4547aceb29734e51e29`.
- Source statement: `preprints/The-Generalized-Mukai-Conjecture-September-24-2026/build/sections/introduction.tex` (label `thm:main`, blob `a9727ab6a87c611059a1d2b4c200cee3c372d2e1`).
- Source statement: `preprints/The-Generalized-Mukai-Conjecture-September-24-2026/build/sections/equality.tex` (label `thm:ordered-chain-bound`, blob `e32c5b51fc8a1d56a25a7c04346d1f89235d5211`).
- Source statement: `preprints/The-Generalized-Mukai-Conjecture-September-24-2026/build/sections/equality.tex` (label `thm:occhetta-product`, blob `e32c5b51fc8a1d56a25a7c04346d1f89235d5211`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 093 — Dimension-free logarithmic Sobolev inequality for subgaussian log-concave measures

UNFORMALIZED. No mapped declaration in bounded crosswalk. Centered log-concave probability with density on R^n and sup over unit theta E exp(<X,theta>²/a²)≤2; absolute C, Ent_mu(f²)≤C a² integral |Df|² dmu for every compactly supported smooth f, independent of dimension; transport corollary separate. Standard Gaussian satisfies hypothesis for a²≥8/3 by Gaussian integral; centered Laplace density log-concave but squared exponential moment infinite, showing log-concavity alone is insufficient. Missing normalized entropy, gradient, linear subgaussian and dimension-uniform comparison.

- Pinned manuscript: `preprints/A-dimension-free-logarithmic-Sobolev-inequality-for-subgaussian-log-concave-measures-September-23-2026/paper.pdf`, Git blob `2f23cab747ac4e5dcf054dadd2c2a0ad2e6e23a1`.
- Source statement: `preprints/A-dimension-free-logarithmic-Sobolev-inequality-for-subgaussian-log-concave-measures-September-23-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `17e26d7f6710d986241c1d65d4daae1b6caff506`).
- Source statement: `preprints/A-dimension-free-logarithmic-Sobolev-inequality-for-subgaussian-log-concave-measures-September-23-2026/build/sections/01-introduction.tex` (label `cor:intro-transport`, blob `17e26d7f6710d986241c1d65d4daae1b6caff506`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 141 — Existential–universal real sentences in the counting hierarchy

UNFORMALIZED. No numbered scope/direct crosswalk source match. Oct4 manuscript asserts fixed j in counting hierarchy C_j for discrete language of true ∃x∈R^r ∀y∈R^s Phi(x,y), explicitly listed variables, AND/OR/NOT of polynomial equalities and strict inequalities, acyclic +,−,× circuits with signed binary constants, malformed inputs rejected. C_0=P, C_{j+1}=union over A∈C_j PP^A, fixed uniform machine and oracle; not merely decidability or PSPACE. ∃x∀y (y−x)²≥0 true; ∃x∀y y=x false. Missing formal bit encoding, truth relation, oracle machine and uniform complexity proof; no inference of P=NP.

- Pinned manuscript: `preprints/Existential-universal-real-sentences-in-the-counting-hierarchy-October-4-2026/etr-counting-hierarchy.pdf`, Git blob `eadc1aa72bb08b181d93870d87f22eff0ce2abe4`.
- Source statement: `preprints/Existential-universal-real-sentences-in-the-counting-hierarchy-October-4-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `edee85cad2a3be7dbc568a34363aea9b72bd855a`).
- Source statement: `preprints/Existential-universal-real-sentences-in-the-counting-hierarchy-October-4-2026/build/sections/02-counting.tex` (label `cor:controlled-sign`, blob `e07f77d923a0182cadc07b26bca94b0472575525`).
- Source statement: `preprints/Existential-universal-real-sentences-in-the-counting-hierarchy-October-4-2026/build/sections/05-existential.tex` (label `thm:controlled-existential`, blob `5725d77ce150671a1d29751608ff7b3c58e70162`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 187 — Snaky in 21 Maker moves

FULL_SEMANTIC_MATCH_PROVED. Principal infinite-board theorem. Source target six coordinates exactly match Model.lean snaky: (0,0),(1,0),(2,0),(3,0),(3,1),(4,1). Eight orient branches exhaust signed permutation matrices; translations and set containment give precisely allowed copies. Policy r,M,B→cell fresh outside both finite sets; time remaining r=N−k carries move index. Induction on k: playState inserts one fresh Maker claim then legal Breaker reply; LegalRepliesBeforeFinal quantifies k+1<N, exactly first 20 replies for N=21, with Breaker excluded from updated Maker set and its prior set. Final Maker component independent of beta[20]; earlier win persists because sets only grow; extra legal moves exist on infinite board. Conversely a state policy as in manuscript has these transitions and may be extended off reachable states by any fresh cell. Thus same ∃policy∀legal replies, target by 21. Actual SnakyConditional imported OriginalResult proves 35-move theorem; certificate verifies 1837 placements and outputs, not alone strategy. Positive translated target contained in Maker set; any five cells cannot contain six distinct cells. Finite 251-cell/17×17 corollary not inferred from infinite board.

- Pinned manuscript: `preprints/Snaky-in-21-Maker-moves-September-25-2026/article.pdf`, Git blob `cb20d9986a5ba69f00d69eda885418875ac6b1c9`.
- Source statement: `preprints/Snaky-in-21-Maker-moves-September-25-2026/build/introduction.tex` (label `thm:main`, blob `fcc3c444e15c00c347024e254c188157d3951ea3`).
- Source statement: `preprints/Snaky-in-21-Maker-moves-September-25-2026/build/route35.tex` (label `r35:theorem`, blob `2bdf5a15a99e207dbf0b5ecbb2bb459690006447`).
- Source statement: `preprints/Snaky-in-21-Maker-moves-September-25-2026/build/strategy.tex` (label `cor:finite-board`, blob `eff596ebb123294ceebf84a718931053923ff170`).
- Scope: `lean/docs/187.md` blob `b377da7e6be6705d5a7c8863b42d389f1eeecc58`.
- Selected `OAI.SnakyCertificate.certificate_correct`: config `lean/ComparatorChallenges/SnakyCertificate.json` blob `b63d9ff957f79af75b628cabd6b30835aa4c6b7f`; configured solution `lean/OAI/Combinatorics/SnakyCertificate/Main.lean` blob `474da7d1b312a0d71a97131281f4cddec2b21fbc`; actual declaration `lean/OAI/Combinatorics/SnakyCertificate/Main.lean` blob `474da7d1b312a0d71a97131281f4cddec2b21fbc`. Direct imports inspected: 5.

```lean
theorem certificate_correct :
    TableValid ∧ placementCount = 1837 ∧
    Output 557 (-1, 0) 118 19 {p | p.1 ≤ -3 ∧ p.2 ≤ -2} ∧
    Output 595 (-1, 0) 222 27 {p | p.1 = -2 ∧ p.2 ≤ -2} ∧
    Output 603 (-1, 0) 275 27 {p | p.1 ≤ -3 ∧ p.2 = 0} ∧
    Output 615 (1, 0) 686 34 {(1, -1)} ∧
    AllRows
```

- Selected `OAI.SnakyConditional.snaky_winning_strategy_with_legal_states`: config `lean/ComparatorChallenges/SnakyConditional.json` blob `f9b55ac90fe1322293863f6ffecc694513a5b962`; configured solution `lean/OAI/GameTheory/SnakyConditional/Main.lean` blob `66cb02225cc6530d70e7855aa509591c0e7d75a6`; actual declaration `lean/OAI/GameTheory/SnakyConditional/OriginalResult.lean` blob `38a303081cfc9523e245d78be72b4d6c7877d815`. Direct imports inspected: 2.

```lean
theorem snaky_winning_strategy_with_legal_states :
    ∃ σ : Policy Cell,
      (∀ r M B, σ r M B ∉ M ∧ σ r M B ∉ B) ∧
      ∀ β : ℕ → Cell, LegalRepliesBeforeFinal σ 35 β ∅ ∅ →
        HasSnaky (playState σ 35 β ∅ ∅ 35).1 ∧
        (playState σ 35 β ∅ ∅ 35).1.card = 35 ∧
        Disjoint (playState σ 35 β ∅ ∅ 35).1 (playState σ 35 β ∅ ∅ 34).2 ∧
        ∀ k, k < 35 →
          Disjoint (playState σ 35 β ∅ ∅ k).1 (playState σ 35 β ∅ ∅ k).2 ∧
          (playState σ 35 β ∅ ∅ k).2.card = k
```

- Selected `OAI.SnakyPrototype.snaky_winning_strategy_21_with_legal_states`: config `lean/ComparatorChallenges/SnakyTwentyOne.json` blob `5f481d82221109fae8538e6ed23bea2a15d14331`; configured solution `lean/OAI/GameTheory/SnakyTwentyOne/Main.lean` blob `88f3c5abed104c22507f89ac827d88bbdc15f051`; actual declaration `lean/OAI/GameTheory/SnakyTwentyOne/Main.lean` blob `88f3c5abed104c22507f89ac827d88bbdc15f051`. Direct imports inspected: 7.

```lean
theorem snaky_winning_strategy_21_with_legal_states :
    ∃ σ : Policy Cell,
      (∀ r M B, σ r M B ∉ M ∧ σ r M B ∉ B) ∧
      ∀ β : ℕ → Cell, LegalRepliesBeforeFinal σ 21 β ∅ ∅ →
        HasSnaky (playState σ 21 β ∅ ∅ 21).1 ∧
        (playState σ 21 β ∅ ∅ 21).1.card = 21 ∧
        Disjoint (playState σ 21 β ∅ ∅ 21).1 (playState σ 21 β ∅ ∅ 20).2 ∧
        ∀ k, k < 21 →
          Disjoint (playState σ 21 β ∅ ∅ k).1 (playState σ 21 β ∅ ∅ k).2 ∧
          (playState σ 21 β ∅ ∅ k).2.card = k
```


## 188 — The sharp terminal leave in random triangle removal

FULL_SEMANTIC_MATCH_PROVED. TriangleRemoval/Model.lean: Graph n finite set of finite subsets of Fin n; initial completeGraph all 2-subsets. Induction confines reachable edge sets to 2-subsets. triangles filters all 3-subsets with all 2-subsets in G; step uniform over these triples removes exactly three distinct edges, else absorbing pure G. PMF evolve binds each step; at most floor(choose(n,2)/3) deletion steps, so choose(n,2) iterations gives terminal law exactly. Relabel any n-vertex complete graph by Fin n; uniformity and deletion commute with relabeling. expectation sums terminal probabilities times values, probability indicator; normalization n^(3/2), sharpConstant 1/(2sqrt2). Actual selected L², probability and normalized expectation conclusions coincide. n=3 one triangle deleted, leave 0; n=2 no triangle, leave one edge. Uniform edge deletion would be a different process. n=0 convention irrelevant at infinity.

- Pinned manuscript: `preprints/The-Sharp-Terminal-Leave-in-Random-Triangle-Removal-September-25-2026/The-Sharp-Terminal-Leave-in-Random-Triangle-Removal-September-25-2026.pdf`, Git blob `07f099d4181fae59611073ff6d6ae0a252ca470e`.
- Source statement: `preprints/The-Sharp-Terminal-Leave-in-Random-Triangle-Removal-September-25-2026/build/introduction.tex` (label `thm:main`, blob `65f728f7599aeb6ed061d6618e06ccfd4dec85d8`).
- Scope: `lean/docs/188.md` blob `6248f894d584d7acb2c07fd8e6856fef5663fa33`.
- Selected `OAI.SharpTerminalLeave.sharp_terminal_leave`: config `lean/ComparatorChallenges/TriangleRemoval.json` blob `26c01db916dda8d1a2374e57b342d76d1ac253ad`; configured solution `lean/OAI/Combinatorics/TriangleRemoval/Main.lean` blob `50f00a4be348e0d01a72cd55d57b09f2e8ddd12a`; actual declaration `lean/OAI/Combinatorics/TriangleRemoval/Main.lean` blob `50f00a4be348e0d01a72cd55d57b09f2e8ddd12a`. Direct imports inspected: 25.

```lean
theorem sharp_terminal_leave :
    Tendsto (fun n => expectation n (fun G =>
      (normalizedLeave n G - sharpConstant) ^ 2)) atTop (𝓝 0) ∧
    (∀ ε : ℝ, 0 < ε →
      Tendsto (fun n => probability n (fun G =>
        ε < |normalizedLeave n G - sharpConstant|)) atTop (𝓝 0)) ∧
    Tendsto (fun n => expectation n (fun G => (G.card : ℝ)) / normalization n)
      atTop (𝓝 sharpConstant)
```


## 189 — Cycle–clique Ramsey numbers

PROPOSITION_LEVEL_ALIGNMENT. MainTheorem.lean thm_main gives integer m≥n≥3 except (3,3), exact (m−1)(n−1)+1 and exceptional 6; natural cast loss excluded by positivity. Basic.lean defines RamseyProperty via cycleGraph m contained in G or top graph on n in complement; sInf admissible N. Standard relabel Fin N and non-induced graph containment required; exact Mathlib containment/least-admissible equivalence not fully reconstructed. Lower-bound witness n−1 disjoint cliques K_{m−1}: no C_m, independence ≤n−1. For (3,3) C5 and its complement both triangle-free so 5 insufficient; at six vertices pigeonhole three incident same-color edges forces monochromatic triangle. Distinguish induced cycles from subgraphs; extra chords not forbidden.

- Pinned manuscript: `preprints/Cycle-clique-Ramsey-numbers-September-25-2026/Cycle-clique-Ramsey-numbers-September-25-2026.pdf`, Git blob `a17d31158e920c2266722728e778b37c986601bb`.
- Source statement: `preprints/Cycle-clique-Ramsey-numbers-September-25-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `1ef9b8a5a4505556842a5e21a05f4779e2fbd924`).
- Source statement: `preprints/Cycle-clique-Ramsey-numbers-September-25-2026/build/sections/03-clique-layers.tex` (label `clq:bound`, blob `988e93891e00b5d9098b779c53a2b6abdf88e6d3`).
- Source statement: `preprints/Cycle-clique-Ramsey-numbers-September-25-2026/build/sections/06-paths.tex` (label `path:singleton`, blob `0c2a1951f7265e66dfb2d29e55c0bc735c598baa`).
- Scope: `lean/docs/189.md` blob `5207b2ad41a9539b6725aff03cb19cf454fa3c31`.
- Selected `OAI.CycleClique.thm_main`: config `lean/ComparatorChallenges/CycleCliqueRamsey.json` blob `4cac85ef35469add1ab2a02803ddd1f37dff6df4`; configured solution `lean/OAI/Combinatorics/Ramsey/CycleClique/Main.lean` blob `4ca7db6cbb7948977107211580c0e1190c9b9048`; actual declaration `lean/OAI/Combinatorics/Ramsey/CycleClique/MainTheorem.lean` blob `d88afce3904260ef999b3928fbc43fd77286bdb4`. Direct imports inspected: 16.

```lean
theorem thm_main :
    (∀ m n : ℤ, n ≤ m → 3 ≤ n → (m, n) ≠ (3, 3) →
      (cycleCliqueRamsey m.toNat n.toNat : ℤ) = (m - 1) * (n - 1) + 1) ∧
    cycleCliqueRamsey 3 3 = 6
```


## 191 — A power improvement in the Heilbronn triangle lower bound

ASSUMPTION_GAP. Selected declaration is only sequence n(j)→∞ and area ≥n(j)^(−2+eta), plus refutation of eventual upper bound with eta/2. Manuscript every n≥n0, positive constant. Bare subsequence bound cannot yield the same exponent for arbitrarily sparse sizes: monotone lower envelope between good sizes may decay according to next size, not current. However actual imported construction permits a substantive source-level bridge. ParameterSampling.configuration_of_law produces P of card D.sampleCard with area ≥tau/(16N³) given nonnegative Cp,Ct and explicit r threshold and point-law estimates. Main.lean discharges the uniform point-law hypotheses for every sufficiently large odd prime r and every D with Cp=8,Ct=(128/7)*countConstant via ActualPointLaw; ParameterSequence.exists_primeParameterData supplies D. For fixed k=heilbronnK≥2, D has B between fixed positive multiples of r^30, q between B^(100k) and 2B^(100k); h=B^k, M=hq, N=M^10, tau=floor(B^(k−1)/2). Hence N is comparable to B^(1010k), tau to B^(k−1), x=r sqrt(N³/tau) comparable to r^a with a=1+15(3029k+1)=45435k+16. m=floor(x) also lies between c r^a and C r^a for fixed c,C>0, large r. Area=tau/(16N³)=r²/(16x²)≥r²/(64m²) for m≥1, and m≤Cr^a implies area≥(C^(−2/a)/64)m^(−2+2/a). For arbitrary large target n, choose integer R=ceil((n/c)^(1/a)), Bertrand gives prime r between R and 2R, yielding n≤m≤C' n with C' fixed. Take any n-element subset; every triangle retains its bound, hence Δ(n)≥c1 n^(−2+2/a) with c1>0, all large n. This is an independently written mathematical transport from imported uniform construction (assuming its proved source lemmas), NOT a fresh Lean replay or a selected all-n declaration. Gap remains at selected-interface level, but explicit proof bridge is available; no claim source proof false. Three noncollinear corners give area 1/2, whereas collinear triples do not satisfy positive lower bound. Source scope issue can be remediated by a theorem exposing this interpolation.

- Pinned manuscript: `preprints/A-power-improvement-in-the-Heilbronn-triangle-lower-bound-September-25-2026/main.pdf`, Git blob `41ed93344ef3bfbcf430d0889dce8211f434f7e8`.
- Source statement: `preprints/A-power-improvement-in-the-Heilbronn-triangle-lower-bound-September-25-2026/build/sections/01-introduction.tex` (label `intro:main`, blob `38bf195a8b87615c4fe85818ddf5cbc62bed4bcc`).
- Source statement: `preprints/A-power-improvement-in-the-Heilbronn-triangle-lower-bound-September-25-2026/build/sections/06-sampling.tex` (label `sam:bad-triple`, blob `6542ada7630b4fdfaef1430b3c8c5ed6c70e5610`).
- Scope: `lean/docs/191.md` blob `a5283c33fc583d652323a427f75c7b6594de0076`.
- Selected `OAI.Problem355.heilbronn_power_lower_bound`: config `lean/ComparatorChallenges/HeilbronnTriangle.json` blob `6cf91e2751da08bbc325a0bf3d36a21c83db5224`; configured solution `lean/OAI/Geometry/HeilbronnTriangle/Main.lean` blob `d56063c384c25ce9c96adf803140bedf83b7c120`; actual declaration `lean/OAI/Geometry/HeilbronnTriangle/Main.lean` blob `d56063c384c25ce9c96adf803140bedf83b7c120`. Direct imports inspected: 3.

```lean
theorem heilbronn_power_lower_bound :
    0 < heilbronnExponent ∧ ∃ n : ℕ → ℕ, ∃ P : ℕ → Finset Point, Filter.Tendsto n Filter.atTop Filter.atTop ∧ ∀ j : ℕ, 3 ≤ n j ∧ (P j).card = n j ∧ pointsInUnitSquare (P j) ∧ triangleAreasAtLeast (P j) (Real.rpow (n j : ℝ) (-2 + heilbronnExponent))
```

- Selected `OAI.Problem355.almost_n_minus_two_refuted`: config `lean/ComparatorChallenges/HeilbronnTriangle.json` blob `6cf91e2751da08bbc325a0bf3d36a21c83db5224`; configured solution `lean/OAI/Geometry/HeilbronnTriangle/Main.lean` blob `d56063c384c25ce9c96adf803140bedf83b7c120`; actual declaration `lean/OAI/Geometry/HeilbronnTriangle/Main.lean` blob `d56063c384c25ce9c96adf803140bedf83b7c120`. Direct imports inspected: 3.

```lean
theorem almost_n_minus_two_refuted :
    0 < heilbronnExponent / 2 ∧ ¬ eventualAlmostUpperBound (heilbronnExponent / 2)
```


## 192 — Boolean functions violate the square-root degree bound by arbitrary factors

FULL_SEMANTIC_MATCH_PROVED. Walsh.lean Bool↔sign with false=+1,true=−1 is coordinatewise bijection to sign cube; uniform average card^-1 sum equals 2^-n sum; character product over subset equals multilinear monomial. Distinct characters orthogonal by pairing inputs differing in a coordinate of symmetric difference; 2^n characters span functions on cube, so unique multilinear expansion and maximal nonzero support cardinal equals real degree. IsBoolean values ±1 and Nonconstant exact; signed sum over singleton coefficients and absolute ratio set exact. ¬BddAbove equivalent to unbounded supremum in extended reals. Nonconstant ensures positive degree by basis; signed inequality implies absolute unboundedness. Dictator f(x)=x1 degree1,sum1, ratio1; negative dictator signed −1 but absolute1, showing signed and absolute claims distinct. F2 degree/threshold degree not used.

- Pinned manuscript: `preprints/Unbounded-Violations-of-the-Square-Root-Degree-Bound-September-26-2026/Unbounded-Violations-of-the-Square-Root-Degree-Bound-September-26-2026.pdf`, Git blob `8ef619896ceb132cde29150937e41e4a45794d17`.
- Source statement: `preprints/Unbounded-Violations-of-the-Square-Root-Degree-Bound-September-26-2026/build/sections/00-introduction.tex` (label `thm:main`, blob `feeeb98c5b4259df67dc48a3d69837452f0ca5ee`).
- Source statement: `preprints/Unbounded-Violations-of-the-Square-Root-Degree-Bound-September-26-2026/build/sections/04-mean-cost.tex` (label `thm:mean-cost`, blob `f70bbc4e83670d2f4ce3fb8b71cff3fec4453db0`).
- Scope: `lean/docs/192.md` blob `718b9748bb6f6e69b7e6d1690d890ad681a238c2`.
- Selected `OAI.SquareRootDegree.main`: config `lean/ComparatorChallenges/SquareRootDegree.json` blob `c3bb73311108ff37b3c2eb155f17ec7712f955a7`; configured solution `lean/OAI/Combinatorics/BooleanFunctions/Main.lean` blob `d84d3a69c248573fbb19fdd42789918e77ac8424`; actual declaration `lean/OAI/Combinatorics/BooleanFunctions/Main.lean` blob `d84d3a69c248573fbb19fdd42789918e77ac8424`. Direct imports inspected: 2.

```lean
theorem main : SignedViolations ∧ ¬ BddAbove AbsoluteRatios
```


## 194 — Lech’s multiplicity conjecture

ASSUMPTION_GAP. Lech manuscript main arbitrary flat local map R→S of nonzero Noetherian local rings e(R)≤e(S), no dimension/residue/characteristic restriction. DuttaDomainClaim in DuttaData.lean quantifies complete Noetherian local domains, prime characteristic p, short cochain complex, finite length Frobenius homology, convergence of Dutta sequence and e(D)≤Dutta multiplicity. Selected imported DuttaDomain.dutta_domain only this supporting result, not flat-local theorem even for arbitrary positive-characteristic local rings. Identity flat map gives equality, regular k[[x]] multiplicity1; mixed-characteristic Z_p lies outside CharP p, and local non-domain k[epsilon]/epsilon² outside IsDomain. Missing reduction to general flat maps, mixed characteristic and multiplicity transport; no proof-body verdict.

- Pinned manuscript: `preprints/Lechs-multiplicity-conjecture-September-23-2026/paper.pdf`, Git blob `8704cd516377f74b19f2ef594634abedd0307a57`.
- Source statement: `preprints/Lechs-multiplicity-conjecture-September-23-2026/build/main.tex` (label `thm:main`, blob `a40c47113da99d5837254d9fc863eda3a0a79b9a`).
- Source statement: `preprints/Lechs-multiplicity-conjecture-September-23-2026/build/sections/charp.tex` (label `cor:dutta-domain`, blob `80632e458e4d477a38fa3377c33e2e055ad890b4`).
- Source statement: `preprints/Lechs-multiplicity-conjecture-September-23-2026/build/sections/charp.tex` (label `thm:positive-characteristic`, blob `80632e458e4d477a38fa3377c33e2e055ad890b4`).
- Scope: `lean/docs/194.md` blob `f5bf94172539d9dee7d9534e8d256ad8d65383b6`.
- Selected `OAI.Lech.dutta_domain`: config `lean/ComparatorChallenges/DuttaDomain.json` blob `d9437c356ad186be3ed033fe6aeba8a6678ec126`; configured solution `lean/OAI/RingTheory/Multiplicity/Main.lean` blob `acefb1a43530ae675a2c2e7b2956dc6479329dd4`; actual declaration `lean/OAI/RingTheory/Multiplicity/DuttaDomain.lean` blob `14c3bad9cc37562bdfd7abb149365d58bae89a1e`. Direct imports inspected: 2.

```lean
theorem dutta_domain : DuttaDomainClaim.{u}
```


## 214 — The Benjamini–Schramm nonuniqueness conjecture

PROPOSITION_LEVEL_ALIGNMENT. Principal nonuniqueness theorem for infinite connected locally finite quasi-transitive graph with positive vertex isoperimetric constant, counting-measure ℓ² threshold. MainConclusion in imported UnimodularPercolation/Graph/Basic.lean explicitly states sup below pc equals norm at pc<∞, pc<ptwo≤pu and common almost-sure coupled interval strictly inside (pc,1) of infinitely many infinite clusters; labelLaw is infinite product uniform unit interval labels, edge opens when label≤p. Actual critical_laws includes finite triangle diagram, susceptibility, percolation probability, tail laws and exponential decay; cayley_main and arbitrary_cayley handle finite symmetric generating sets of nonamenable groups. Remaining definition bridge: BondGraph vertex/edge multiplicity conventions, hV and threshold/operator definitions, norm equivalence and precise graph infinite hypotheses and probabilities; common event stronger than fixed-p almost sure. Infinite regular tree degree d≥3 positive hV; Z line is amenable and for p<1 has no infinite cluster, separating expansion requirement.

- Pinned manuscript: `preprints/Nonuniqueness-of-percolation-on-nonamenable-quasi-transitive-graphs-September-24-2026/paper.pdf`, Git blob `6a813621a0c03ec30bd0dda458a68b48a905f186`.
- Source statement: `preprints/Nonuniqueness-of-percolation-on-nonamenable-quasi-transitive-graphs-September-24-2026/build/sections/introduction.tex` (label `thm:main`, blob `2cccdfdf4c1a734298b13d8f7aa30a9bfe583626`).
- Source statement: `preprints/Nonuniqueness-of-percolation-on-nonamenable-quasi-transitive-graphs-September-24-2026/build/sections/introduction.tex` (label `cor:cayley`, blob `2cccdfdf4c1a734298b13d8f7aa30a9bfe583626`).
- Source statement: `preprints/Nonuniqueness-of-percolation-on-nonamenable-quasi-transitive-graphs-September-24-2026/build/sections/introduction.tex` (label `cor:critical-laws`, blob `2cccdfdf4c1a734298b13d8f7aa30a9bfe583626`).
- Scope: `lean/docs/214.md` blob `e854fc6ca5cac140a538cae03a3a632ceb5717c3`.
- Selected `OAI.Percolation.BenjaminiSchramm.full_main`: config `lean/ComparatorChallenges/BenjaminiSchramm.json` blob `e19d049fdf9ca59df106ae622414a4fa5690ff41`; configured solution `lean/OAI/Probability/BenjaminiSchramm/Main.lean` blob `757d37a3c3ac4958abd38adb2a643faf6189c708`; actual declaration `lean/OAI/Probability/BenjaminiSchramm/Main.lean` blob `757d37a3c3ac4958abd38adb2a643faf6189c708`. Direct imports inspected: 1.

```lean
theorem full_main
    (G : BondGraph V E) (hc : Connected G) (hl : LocallyFinite G)
    (hq : QuasiTransitive G) (hh : 0 < hV G) : MainConclusion G
```

- Selected `OAI.Percolation.BenjaminiSchramm.cayley_main`: config `lean/ComparatorChallenges/BenjaminiSchramm.json` blob `e19d049fdf9ca59df106ae622414a4fa5690ff41`; configured solution `lean/OAI/Probability/BenjaminiSchramm/Main.lean` blob `757d37a3c3ac4958abd38adb2a643faf6189c708`; actual declaration `lean/OAI/Probability/BenjaminiSchramm/CayleyTheorem.lean` blob `aeb9a21baec9aa0c59610c15c120eb35e5a6bde1`. Direct imports inspected: 3.

```lean
theorem cayley_main
    (S : Finset Λ) (hsym : ∀ s ∈ S, s⁻¹ ∈ S) (_hone : 1 ∉ S)
    (hgen : Subgroup.closure (S : Set Λ) = ⊤) (hna : ¬ FolnerAmenable Λ) :
    OperatorBounded (cayleyBond S) (pc (cayleyBond S)) ∧
      MainConclusion (cayleyBond S) ∧
      ∀ p : unitInterval, pc (cayleyBond S) < p → p < pu (cayleyBond S) →
        ∀ᵐ ω ∂law p, (infiniteClusters (cayleyBond S) ω).Infinite
```

- Selected `OAI.Percolation.BenjaminiSchramm.critical_laws`: config `lean/ComparatorChallenges/BenjaminiSchramm.json` blob `e19d049fdf9ca59df106ae622414a4fa5690ff41`; configured solution `lean/OAI/Probability/BenjaminiSchramm/Main.lean` blob `757d37a3c3ac4958abd38adb2a643faf6189c708`; actual declaration `lean/OAI/Probability/BenjaminiSchramm/Main.lean` blob `757d37a3c3ac4958abd38adb2a643faf6189c708`. Direct imports inspected: 1.

```lean
theorem critical_laws
    (G : BondGraph V E) (hc : Connected G) (hl : LocallyFinite G)
    (hq : QuasiTransitive G) (hh : 0 < hV G) : CriticalLawsConclusion G
```

- Selected `OAI.Percolation.arbitrary_cayley`: config `lean/ComparatorChallenges/CayleyPercolation.json` blob `32f598acbe50e79f63d88df2f47abac3fb9c8c98`; configured solution `lean/OAI/Probability/UnimodularPercolation/CayleyMain.lean` blob `34cfe7ea4cb1088aee1a90c9b89f5bcb20663512`; actual declaration `lean/OAI/Probability/UnimodularPercolation/Cayley/Nonuniqueness.lean` blob `99c371f779011b7cb479618654a59faa23703416`. Direct imports inspected: 4.

```lean
theorem arbitrary_cayley {Λ : Type u} [Group Λ] [Group.FG Λ]
    (hna : ¬ AmenableGroup Λ) (S : Finset Λ)
    (hsym : ∀ s ∈ S, s⁻¹ ∈ S) (hgen : Subgroup.closure (S : Set Λ) = ⊤)
    (h1 : 1 ∉ S) :
    OperatorBounded (cayleyGraph S) (pc (cayleyGraph S)) ∧
    pc (cayleyGraph S) < ptwo (cayleyGraph S) ∧
    ptwo (cayleyGraph S) ≤ pu (cayleyGraph S) ∧
    (∃ p₁ p₂ : unitInterval, pc (cayleyGraph S) < p₁ ∧ p₁ < p₂ ∧ p₂ < 1 ∧
      ∀ᵐ labels ∂(labelLaw : Measure (CayleyEdge S → unitInterval)),
        ∀ p ∈ Set.Icc p₁ p₂, (infiniteClusters (cayleyGraph S) (openEdges labels p)).Infinite) ∧
    (∀ p : unitInterval, pc (cayleyGraph S) < p → p < pu (cayleyGraph S) →
      ∀ᵐ ω ∂law p, (infiniteClusters (cayleyGraph S) ω).Infinite)
```


## 221 — The Mézard–Parisi formula for diluted spin glasses

PROPOSITION_LEVEL_ALIGNMENT. Principal pressure limit under even arity p≥2 and alpha>0, integrability, independent identically distributed factor functions independent of b, factorization exp(theta)=a(1+b product f), positivity of moments E(−b)^n. Model.lean Admissible encodes these with a>0 and |b product f|<1 almost everywhere, integrability of b moments; pressure averages Poisson number of interactions and all site indices, independent fields/disorder, divides by N; variationalValue=inf_r phi M r. Actual theorem converges to this value. Exact hierarchical trial-law functional and equivalence of integrability hypotheses remain; no unrestricted interaction class claim. Zero coupling b=0, zero fields satisfies admissibility and gives uniform partition pressure (log2 with unnormalized spin sum); odd arity outside statement, so arbitrary mixed models not automatic.

- Pinned manuscript: `preprints/The-Mezard-Parisi-formula-for-diluted-spin-glasses-September-23-2026/paper.pdf`, Git blob `8b8e332f54f2bf99e4ce60239854dd032f66cda1`.
- Source statement: `preprints/The-Mezard-Parisi-formula-for-diluted-spin-glasses-September-23-2026/build/sections/model.tex` (label `main:theorem`, blob `a0d5325a387006b0aa5932904550c626b168593b`).
- Source statement: `preprints/The-Mezard-Parisi-formula-for-diluted-spin-glasses-September-23-2026/build/sections/comparison.tex` (label ``, blob `da7008a09ea4367bb1d83d83e1700b55cea2200f`).
- Source statement: `preprints/The-Mezard-Parisi-formula-for-diluted-spin-glasses-September-23-2026/build/sections/consequences.tex` (label ``, blob `98cc180ab890f35a60fb197bb23c14d73d776b61`).
- Scope: `lean/docs/221.md` blob `860fb28fe29f84d0f802c55fc979d9c92732c8a1`.
- Selected `OAI.DilutedSpinGlass.mezard_parisi`: config `lean/ComparatorChallenges/DilutedSpin.json` blob `dc683f0caa3960ec34ab13c4b5543061583321af`; configured solution `lean/OAI/Probability/DilutedSpin/Main.lean` blob `2a0ab1aa2e4a6c05d0a6b627978d50592edfcf9c`; actual declaration `lean/OAI/Probability/DilutedSpin/Main.lean` blob `2a0ab1aa2e4a6c05d0a6b627978d50592edfcf9c`. Direct imports inspected: 2.

```lean
theorem mezard_parisi {p : ℕ} (M : Model p) (hM : Admissible M) :
    Tendsto (pressure M) atTop (𝓝 (variationalValue M))
```


## 231 — The free uniform spanning forest is a factor of IID

PROPOSITION_LEVEL_ALIGNMENT. Selected universal FUSF rule exists, RuleBorel=Measurable on GraphCode×labels×edge, RuleEquivariant for every permutation of Nat, WorksOnGraph conditional connected and locally finite; GraphCode is simple symmetric irreflexive adjacency on Nat, hence infinite countable. Any infinite connected locally finite graph countable by finite balls; transfer by enumeration and rule equivariance removes root dependence. Need precise FUSF finite exhaustion/edge-law definition and measurable coding, vertex IID uniform labels equivalence. Separate actual StronglyRayleighDPP targets finite response, countable equivariant factor, finite positive-contraction kernels strongly Rayleigh, countable existence/uniqueness and invariant/translation invariant IID factors; no trace-class premise. For infinite path the FUSF is all edges; a cycle finite graph has random deleted edge, outside graph-code class. Merely individual edge marginals do not characterize joint forest law.

- Pinned manuscript: `preprints/The-free-uniform-spanning-forest-is-a-factor-of-IID-September-25-2026/The-free-uniform-spanning-forest-is-a-factor-of-IID-September-25-2026.pdf`, Git blob `ce32fb902d2a5709794cd2f11040d115ca08eae5`.
- Source statement: `preprints/The-free-uniform-spanning-forest-is-a-factor-of-IID-September-25-2026/build/sections/introduction.tex` (label `thm:main`, blob `0f60f590e1f85fdec5bb66a40b615295e48a3073`).
- Source statement: `preprints/The-free-uniform-spanning-forest-is-a-factor-of-IID-September-25-2026/build/sections/introduction.tex` (label `cor:unimodular`, blob `0f60f590e1f85fdec5bb66a40b615295e48a3073`).
- Source statement: `preprints/The-free-uniform-spanning-forest-is-a-factor-of-IID-September-25-2026/build/sections/introduction.tex` (label `thm:sr-group`, blob `0f60f590e1f85fdec5bb66a40b615295e48a3073`).
- Scope: `lean/docs/231.md` blob `5b54db53d629492e0735e554240053be59a50380`.
- Selected `OAI.Problem336AdditiveD139.finite_strongly_rayleigh_response`: config `lean/ComparatorChallenges/StronglyRayleighDPP.json` blob `bd232cc35081872254e2c3de7914a70393e9b6e7`; configured solution `lean/OAI/Probability/StrongRayleigh/Main.lean` blob `d73577f99c8bd47866f36b30f048e2ee0e3a08ab`; actual declaration `lean/OAI/Probability/StrongRayleigh/Main.lean` blob `d73577f99c8bd47866f36b30f048e2ee0e3a08ab`. Direct imports inspected: 8.

```lean
theorem finite_strongly_rayleigh_response :
    ∀ (F : Type u_1) [Fintype F] [Nonempty F] (μ : ProbabilityMeasure (F → Bool)),
      StronglyRayleighFinite μ →
        (∀ (i j : F) (h : F → ℝ),
          HasDerivAt (fun r : ℝ => tiltMean μ (coordinatePerturb h j r) i)
            (tiltCovariance μ h i j) 0) ∧
        (∀ (i : F) (h : F → ℝ),
          (∑ j : F, |tiltCovariance μ h i j|) ≤
              2 * tiltMean μ h i * (1 - tiltMean μ h i) ∧
            2 * tiltMean μ h i * (1 - tiltMean μ h i) ≤ (1 : ℝ) / 2) ∧
        (∀ (i : F) (h h' : F → ℝ) (D : ℝ),
          0 ≤ D → (∀ j : F, |h j - h' j| ≤ D) →
            |tiltMean μ h i - tiltMean μ h' i| ≤ D / 2)
```

- Selected `OAI.Problem336AdditiveD139.strongly_rayleigh_group_factor`: config `lean/ComparatorChallenges/StronglyRayleighDPP.json` blob `bd232cc35081872254e2c3de7914a70393e9b6e7`; configured solution `lean/OAI/Probability/StrongRayleigh/Main.lean` blob `d73577f99c8bd47866f36b30f048e2ee0e3a08ab`; actual declaration `lean/OAI/Probability/StrongRayleigh/Main.lean` blob `d73577f99c8bd47866f36b30f048e2ee0e3a08ab`. Direct imports inspected: 8.

```lean
theorem strongly_rayleigh_group_factor :
    ∀ (Γ : Type u_2) [Group Γ] [Countable Γ] [MeasurableSpace Γ],
      ∀ μ : ProbabilityMeasure (Γ → Bool),
        StronglyRayleighCountable μ → InvariantBinaryLaw μ → HasEquivariantIIDFactor μ
```

- Selected `OAI.Problem336AdditiveD139.finite_positive_contraction_dpp_is_strongly_rayleigh`: config `lean/ComparatorChallenges/StronglyRayleighDPP.json` blob `bd232cc35081872254e2c3de7914a70393e9b6e7`; configured solution `lean/OAI/Probability/StrongRayleigh/Main.lean` blob `d73577f99c8bd47866f36b30f048e2ee0e3a08ab`; actual declaration `lean/OAI/Probability/StrongRayleigh/Main.lean` blob `d73577f99c8bd47866f36b30f048e2ee0e3a08ab`. Direct imports inspected: 8.

```lean
theorem finite_positive_contraction_dpp_is_strongly_rayleigh :
    ∀ (F : Type u_3) [Fintype F] [Nonempty F] (K : F → F → ℂ),
      PositiveContractionFinite K →
        (∃ μ : ProbabilityMeasure (F → Bool), IsFiniteDeterminantalLaw μ K) ∧
          ∀ μ : ProbabilityMeasure (F → Bool), IsFiniteDeterminantalLaw μ K →
            StronglyRayleighFinite μ
```

- Selected `OAI.Problem336AdditiveD139.countable_positive_contraction_dpp_exists_unique`: config `lean/ComparatorChallenges/StronglyRayleighDPP.json` blob `bd232cc35081872254e2c3de7914a70393e9b6e7`; configured solution `lean/OAI/Probability/StrongRayleigh/Main.lean` blob `d73577f99c8bd47866f36b30f048e2ee0e3a08ab`; actual declaration `lean/OAI/Probability/StrongRayleigh/Main.lean` blob `d73577f99c8bd47866f36b30f048e2ee0e3a08ab`. Direct imports inspected: 8.

```lean
theorem countable_positive_contraction_dpp_exists_unique :
    ∀ (I : Type u_4) [Countable I] (K : I → I → ℂ),
      PositiveContractionKernel K →
        ∃! μ : ProbabilityMeasure (I → Bool), IsDeterminantalLaw μ K
```

- Selected `OAI.Problem336AdditiveD139.invariant_positive_contraction_dpp_factor`: config `lean/ComparatorChallenges/StronglyRayleighDPP.json` blob `bd232cc35081872254e2c3de7914a70393e9b6e7`; configured solution `lean/OAI/Probability/StrongRayleigh/Main.lean` blob `d73577f99c8bd47866f36b30f048e2ee0e3a08ab`; actual declaration `lean/OAI/Probability/StrongRayleigh/Main.lean` blob `d73577f99c8bd47866f36b30f048e2ee0e3a08ab`. Direct imports inspected: 8.

```lean
theorem invariant_positive_contraction_dpp_factor :
    ∀ (Γ : Type u_5) [Group Γ] [Countable Γ] [MeasurableSpace Γ]
      (K : Γ → Γ → ℂ) (μ : ProbabilityMeasure (Γ → Bool)),
      PositiveContractionKernel K → IsDeterminantalLaw μ K →
        InvariantBinaryLaw μ → HasEquivariantIIDFactor μ
```

- Selected `OAI.Problem336AdditiveD139.translation_invariant_kernel_dpp_factor`: config `lean/ComparatorChallenges/StronglyRayleighDPP.json` blob `bd232cc35081872254e2c3de7914a70393e9b6e7`; configured solution `lean/OAI/Probability/StrongRayleigh/Main.lean` blob `d73577f99c8bd47866f36b30f048e2ee0e3a08ab`; actual declaration `lean/OAI/Probability/StrongRayleigh/Main.lean` blob `d73577f99c8bd47866f36b30f048e2ee0e3a08ab`. Direct imports inspected: 8.

```lean
theorem translation_invariant_kernel_dpp_factor :
    ∀ (Γ : Type u_6) [Group Γ] [Countable Γ] [MeasurableSpace Γ] (K : Γ → Γ → ℂ),
      PositiveContractionKernel K → TranslationInvariantKernel K →
        ∃ μ : ProbabilityMeasure (Γ → Bool),
          IsDeterminantalLaw μ K ∧ InvariantBinaryLaw μ ∧ HasEquivariantIIDFactor μ
```

- Selected `OAI.Problem336.fusf_is_factor_iid`: config `lean/ComparatorChallenges/FreeUniformSpanningForest.json` blob `015f336785db84710a16452fbf09c0b5e94ffd30`; configured solution `lean/OAI/Probability/SpanningForest/Factor.lean` blob `cb6232c347c97b08845509a8178154c5c43f75f0`; actual declaration `lean/OAI/Probability/SpanningForest/Factor.lean` blob `cb6232c347c97b08845509a8178154c5c43f75f0`. Direct imports inspected: 2.

```lean
theorem fusf_is_factor_iid :
    ∃ Phi : FactorRule, RuleBorel Phi ∧ RuleEquivariant Phi ∧ ∀ G : GraphCode, WorksOnGraph Phi G
```


## 234 — All-temperature pressure of orthogonally invariant Ising spin glasses

PROPOSITION_LEVEL_ALIGNMENT. Main source deterministic diagonal matrices empirical spectral measures weakly→compact law with extrema to support edges, Haar orthogonal rotations, uniform spin measure, expectation and a.s. pressure→inf of spectral functional; no cross-N independence. Actual limiting_pressure_of_extreme_limits_unconditional has these hypotheses (right-invariant probability on orthogonal group, compact support with both endpoints), pressure using inverse rotation and zero field, limits variationalFunctional(measureR ν b). Additional selected Wasserstein-field, temperature, ground state, random conditional orbit and Gaussian pattern statements inspected by exact names; need convention checks for spectral R-transform, path entropy/cavity functional, uniform spin normalization, extreme eigenvalue/no-outlier assumptions and field joint law. Example all eigenvalues zero gives pressure0 with normalized spin law, unlike counting partition log2. One eigenvalue spike may disappear from empirical law yet violates no-outlier assumption and may affect energy; weak convergence alone not enough. No universal pressure validity beyond specified classes.

- Pinned manuscript: `preprints/All-temperature-pressure-for-orthogonally-invariant-Ising-spin-glasses-September-25-2026/paper.pdf`, Git blob `632b25a8e03c395054938bf0bbe0e398e1c89978`.
- Source statement: `preprints/All-temperature-pressure-for-orthogonally-invariant-Ising-spin-glasses-September-25-2026/build/invariant-sk.tex` (label `thm:main`, blob `66b1ef977d9a2fb0fb065d5cd1a721a80b19cf51`).
- Source statement: `preprints/All-temperature-pressure-for-orthogonally-invariant-Ising-spin-glasses-September-25-2026/build/20-field.tex` (label `fld:concavity`, blob `d514a1bd7172b8c0691585d04a1dbe604941e22d`).
- Source statement: `preprints/All-temperature-pressure-for-orthogonally-invariant-Ising-spin-glasses-September-25-2026/build/60-general.tex` (label `gen:ground-state`, blob `ae77fc09f3f9ff6185d7d2cc606ba3480687c71a`).
- Scope: `lean/docs/234.md` blob `2c80bbb0991833ad4235580f9adb56676ad7a05d`.
- Selected `OAI.InvariantIsing.limiting_pressure_of_extreme_limits_unconditional`: config `lean/ComparatorChallenges/InvariantIsing.json` blob `7a87ea1487a8594ab60a7b025503b89446d80fc2`; configured solution `lean/OAI/Probability/InvariantIsing/Unconditional.lean` blob `622c6a6e32bbce7cf44f6851fe8fb63db56fb9b6`; actual declaration `lean/OAI/Probability/InvariantIsing/Unconditional.lean` blob `622c6a6e32bbce7cf44f6851fe8fb63db56fb9b6`. Direct imports inspected: 16.

```lean
theorem limiting_pressure_of_extreme_limits_unconditional :
  ∀ {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (U : (N : ℕ) → Ω → Orthogonal N) (_hU : ∀ N, Measurable (U N))
    (_hHaar : ∀ N, (P.map (U N)).IsMulRightInvariant)
    (eig : (N : ℕ) → Fin N → ℝ) (ν : ProbabilityMeasure ℝ) (a b : ℝ)
    (_hcompact : IsCompact (ν : Measure ℝ).support)
    (_hbound : (ν : Measure ℝ).support ⊆ Icc a b)
    (_ha : a∈(ν : Measure ℝ).support) (_hb : b∈(ν : Measure ℝ).support)
    (_hmin : Tendsto (fun k => spectralMinimum (eig (k+1))) atTop (𝓝 a))
    (_hmax : Tendsto (fun k => spectralMaximum (eig (k+1))) atTop (𝓝 b))
    (_hweak : Tendsto (fun k => empiricalSpectralLaw (Nat.succ_pos k) (eig (k+1)))
      atTop (𝓝 ν)),
    Tendsto (fun N => ∫ ω, rotatedPressure (eig N) (matrixRotation (U N ω)⁻¹) (fun _ => 0) ∂P)
      atTop (𝓝 (variationalFunctional (measureR (ν : Measure ℝ) b)).toReal) ∧
    ∀ᵐ ω ∂P, Tendsto (fun N => rotatedPressure (eig N) (matrixRotation (U N ω)⁻¹) (fun _ => 0))
      atTop (𝓝 (variationalFunctional (measureR (ν : Measure ℝ) b)).toReal)
```

- Selected `OAI.InvariantIsing.limiting_wasserstein_field_pressure_of_extreme_limits_unconditional`: config `lean/ComparatorChallenges/InvariantIsing.json` blob `7a87ea1487a8594ab60a7b025503b89446d80fc2`; configured solution `lean/OAI/Probability/InvariantIsing/Unconditional.lean` blob `622c6a6e32bbce7cf44f6851fe8fb63db56fb9b6`; actual declaration `lean/OAI/Probability/InvariantIsing/Unconditional.lean` blob `622c6a6e32bbce7cf44f6851fe8fb63db56fb9b6`. Direct imports inspected: 16.

```lean
theorem limiting_wasserstein_field_pressure_of_extreme_limits_unconditional :
  ∀ {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (U : (N : ℕ) → Ω → Orthogonal N) (_hU : ∀ N, Measurable (U N))
    (_hHaar : ∀ N, (P.map (U N)).IsMulRightInvariant)
    (eig : (N : ℕ) → Fin N → ℝ) (ν : ProbabilityMeasure ℝ) (a b : ℝ)
    (_hcompact : IsCompact (ν : Measure ℝ).support)
    (_hbound : (ν : Measure ℝ).support ⊆ Icc a b)
    (_ha : a∈(ν : Measure ℝ).support) (_hb : b∈(ν : Measure ℝ).support)
    (_hmin : Tendsto (fun k => spectralMinimum (eig (k+1))) atTop (𝓝 a))
    (_hmax : Tendsto (fun k => spectralMaximum (eig (k+1))) atTop (𝓝 b))
    (_hweak : Tendsto (fun k => empiricalSpectralLaw (Nat.succ_pos k) (eig (k+1)))
      atTop (𝓝 ν))
    (field : (N : ℕ) → Fin N → ℝ) (ξ : ProbabilityMeasure ℝ)
    (_hξ : Integrable (fun x : ℝ => x) (ξ : Measure ℝ))
    (_hw : Tendsto (fun k => fieldWassersteinOne (empiricalSpectralLaw (Nat.succ_pos k) (field (k+1))) ξ)
      atTop (𝓝 0)),
    Tendsto (fun N => ∫ ω, rotatedPressure (eig N) (matrixRotation (U N ω)⁻¹) (field N) ∂P)
      atTop (𝓝 (magneticFieldFunctional (ν : Measure ℝ) b ξ)) ∧
    ∀ᵐ ω ∂P, Tendsto (fun N => rotatedPressure (eig N) (matrixRotation (U N ω)⁻¹) (field N))
      atTop (𝓝 (magneticFieldFunctional (ν : Measure ℝ) b ξ))
```

- Selected `OAI.InvariantIsing.positive_temperature_pressure_unconditional`: config `lean/ComparatorChallenges/InvariantIsing.json` blob `7a87ea1487a8594ab60a7b025503b89446d80fc2`; configured solution `lean/OAI/Probability/InvariantIsing/Unconditional.lean` blob `622c6a6e32bbce7cf44f6851fe8fb63db56fb9b6`; actual declaration `lean/OAI/Probability/InvariantIsing/Unconditional.lean` blob `622c6a6e32bbce7cf44f6851fe8fb63db56fb9b6`. Direct imports inspected: 16.

```lean
theorem positive_temperature_pressure_unconditional :
  ∀ {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (U : (N : ℕ) → Ω → Orthogonal N) (_hU : ∀ N, Measurable (U N))
    (_hHaar : ∀ N, (P.map (U N)).IsMulRightInvariant)
    (eig : (N : ℕ) → Fin N → ℝ) (ν : ProbabilityMeasure ℝ) (a b : ℝ)
    (_hbound : (ν : Measure ℝ).support ⊆ Icc a b)
    (_ha : a∈(ν : Measure ℝ).support) (_hb : b∈(ν : Measure ℝ).support)
    (_hno : ∀ ε : ℝ, 0 < ε → ∀ᶠ N in atTop, ∀ i, a-ε ≤ eig N i ∧ eig N i ≤ b+ε)
    (β : ℝ) (_hβ : 0 < β)
    (_hweak : Tendsto (fun k => empiricalSpectralLaw (Nat.succ_pos k) (eig (k+1)))
      atTop (𝓝 ν)),
    Tendsto (fun N => ∫ ω, rotatedPressure (fun i => β*eig N i) (matrixRotation (U N ω)⁻¹) (fun _ => 0) ∂P)
      atTop (𝓝 (variationalFunctional (measureR (scaledSpectralLaw ν β : Measure ℝ) (β*b))).toReal) ∧
    ∀ᵐ ω ∂P, Tendsto (fun N => rotatedPressure (fun i => β*eig N i) (matrixRotation (U N ω)⁻¹) (fun _ => 0))
      atTop (𝓝 (variationalFunctional (measureR (scaledSpectralLaw ν β : Measure ℝ) (β*b))).toReal)
```

- Selected `OAI.InvariantIsing.ground_state_limit_unconditional`: config `lean/ComparatorChallenges/InvariantIsing.json` blob `7a87ea1487a8594ab60a7b025503b89446d80fc2`; configured solution `lean/OAI/Probability/InvariantIsing/Unconditional.lean` blob `622c6a6e32bbce7cf44f6851fe8fb63db56fb9b6`; actual declaration `lean/OAI/Probability/InvariantIsing/Unconditional.lean` blob `622c6a6e32bbce7cf44f6851fe8fb63db56fb9b6`. Direct imports inspected: 16.

```lean
theorem ground_state_limit_unconditional :
  ∀ {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (U : (N : ℕ) → Ω → Orthogonal N) (_hU : ∀ N, Measurable (U N))
    (_hHaar : ∀ N, (P.map (U N)).IsMulRightInvariant)
    (eig : (N : ℕ) → Fin N → ℝ) (ν : ProbabilityMeasure ℝ) (a b : ℝ)
    (_hbound : (ν : Measure ℝ).support ⊆ Icc a b)
    (_ha : a∈(ν : Measure ℝ).support) (_hb : b∈(ν : Measure ℝ).support)
    (_hno : ∀ ε : ℝ, 0 < ε → ∀ᶠ N in atTop, ∀ i, a-ε ≤ eig N i ∧ eig N i ≤ b+ε)
    (_hweak : Tendsto (fun k => empiricalSpectralLaw (Nat.succ_pos k) (eig (k+1)))
      atTop (𝓝 ν)),
    ∃ M : ℝ,
      Tendsto (fun N => ∫ ω, groundStateEnergy (eig N) (matrixRotation (U N ω)⁻¹) ∂P)
        atTop (𝓝 M) ∧
      (∀ᵐ ω ∂P, Tendsto (fun N => groundStateEnergy (eig N) (matrixRotation (U N ω)⁻¹))
        atTop (𝓝 M)) ∧
      Tendsto (thermalVariationalValue ν b) atTop (𝓝 M)
```

- Selected `OAI.InvariantIsing.random_pressure_tendsto_in_measure_unconditional`: config `lean/ComparatorChallenges/InvariantIsing.json` blob `7a87ea1487a8594ab60a7b025503b89446d80fc2`; configured solution `lean/OAI/Probability/InvariantIsing/Unconditional.lean` blob `622c6a6e32bbce7cf44f6851fe8fb63db56fb9b6`; actual declaration `lean/OAI/Probability/InvariantIsing/Unconditional.lean` blob `622c6a6e32bbce7cf44f6851fe8fb63db56fb9b6`. Direct imports inspected: 16.

```lean
theorem random_pressure_tendsto_in_measure_unconditional
    {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (eig : (N : ℕ) → Ω → Fin N → ℝ) (Y : ℕ → Ω → ℝ)
    (heig : ∀ N, Measurable (eig N)) (hY : ∀ N, Measurable (Y N))
    (H : (N : ℕ) → Measure (Orthogonal N)) [∀ N, IsProbabilityMeasure (H N)]
    [∀ N, (H N).IsMulRightInvariant]
    (hlaw : ∀ N, ConditionalFieldOrbitLaw P (fun ω => (eig N ω,fun _ => 0)) (Y N) (H N))
    (ν : ProbabilityMeasure ℝ) (a b : ℝ)
    (hcompact : IsCompact (ν : Measure ℝ).support)
    (hbound : (ν : Measure ℝ).support ⊆ Icc a b)
    (ha : a∈(ν : Measure ℝ).support) (hb : b∈(ν : Measure ℝ).support)
    (hweak : TendstoInMeasure P (fun k ω => LevyProkhorov.ofMeasure
      (empiricalSpectralLaw (Nat.succ_pos k) (eig (k+1) ω))) atTop
      (fun _ => LevyProkhorov.ofMeasure ν))
    (hexcess : TendstoInMeasure P (fun k ω => spectralExcess (eig (k+1) ω) a b)
      atTop (fun _ => 0)) :
    TendstoInMeasure P (fun k => Y (k+1)) atTop
      (fun _ => (variationalFunctional (measureR (ν : Measure ℝ) b)).toReal)
```

- Selected `OAI.InvariantIsing.random_pressure_limit_unconditional`: config `lean/ComparatorChallenges/InvariantIsing.json` blob `7a87ea1487a8594ab60a7b025503b89446d80fc2`; configured solution `lean/OAI/Probability/InvariantIsing/Unconditional.lean` blob `622c6a6e32bbce7cf44f6851fe8fb63db56fb9b6`; actual declaration `lean/OAI/Probability/InvariantIsing/Unconditional.lean` blob `622c6a6e32bbce7cf44f6851fe8fb63db56fb9b6`. Direct imports inspected: 16.

```lean
theorem random_pressure_limit_unconditional :
  ∀ {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (eig : (N : ℕ) → Ω → Fin N → ℝ) (Y : ℕ → Ω → ℝ)
    (_heig : ∀ N, Measurable (eig N)) (_hY : ∀ N, Measurable (Y N))
    (H : (N : ℕ) → Measure (Orthogonal N)) [∀ N, IsProbabilityMeasure (H N)]
    [∀ N, (H N).IsMulRightInvariant]
    (_hlaw : ∀ N, ConditionalFieldOrbitLaw P (fun ω => (eig N ω,fun _ => 0)) (Y N) (H N))
    (ν : ProbabilityMeasure ℝ) (a b : ℝ)
    (_hcompact : IsCompact (ν : Measure ℝ).support)
    (_hbound : (ν : Measure ℝ).support ⊆ Icc a b)
    (_ha : a∈(ν : Measure ℝ).support) (_hb : b∈(ν : Measure ℝ).support)
    (_hweak : TendstoInMeasure P (fun k ω => LevyProkhorov.ofMeasure
      (empiricalSpectralLaw (Nat.succ_pos k) (eig (k+1) ω))) atTop
      (fun _ => LevyProkhorov.ofMeasure ν))
    (_hexcess : TendstoInMeasure P (fun k ω => spectralExcess (eig (k+1) ω) a b)
      atTop (fun _ => 0))
    (_hUI : UniformIntegrable (fun k => Y (k+1)) 1 P),
    TendstoInMeasure P (fun k => Y (k+1)) atTop
      (fun _ => (variationalFunctional (measureR (ν : Measure ℝ) b)).toReal) ∧
    Tendsto (fun k => eLpNorm (fun ω => Y (k+1) ω-
      (variationalFunctional (measureR (ν : Measure ℝ) b)).toReal) 1 P) atTop (𝓝 0) ∧
    Tendsto (fun k => ∫ ω, Y (k+1) ω ∂P) atTop
      (𝓝 (variationalFunctional (measureR (ν : Measure ℝ) b)).toReal)
```

- Selected `OAI.InvariantIsing.random_pressure_tendsto_ae_unconditional`: config `lean/ComparatorChallenges/InvariantIsing.json` blob `7a87ea1487a8594ab60a7b025503b89446d80fc2`; configured solution `lean/OAI/Probability/InvariantIsing/Unconditional.lean` blob `622c6a6e32bbce7cf44f6851fe8fb63db56fb9b6`; actual declaration `lean/OAI/Probability/InvariantIsing/Unconditional.lean` blob `622c6a6e32bbce7cf44f6851fe8fb63db56fb9b6`. Direct imports inspected: 16.

```lean
theorem random_pressure_tendsto_ae_unconditional :
  ∀ {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (eig : (N : ℕ) → Ω → Fin N → ℝ) (Y : ℕ → Ω → ℝ)
    (_heig : ∀ N, Measurable (eig N)) (_hY : ∀ N, Measurable (Y N))
    (H : (N : ℕ) → Measure (Orthogonal N)) [∀ N, IsProbabilityMeasure (H N)]
    [∀ N, (H N).IsMulRightInvariant]
    (_hlaw : ∀ N, ConditionalFieldOrbitLaw P (fun ω => (eig N ω,fun _ => 0)) (Y N) (H N))
    (ν : ProbabilityMeasure ℝ) (a b : ℝ)
    (_hcompact : IsCompact (ν : Measure ℝ).support)
    (_hbound : (ν : Measure ℝ).support ⊆ Icc a b)
    (_ha : a∈(ν : Measure ℝ).support) (_hb : b∈(ν : Measure ℝ).support)
    (_hno : ∀ᵐ ω ∂P, ∀ ε : ℝ, 0 < ε → ∀ᶠ N in atTop,
      ∀ i, a-ε ≤ eig N ω i ∧ eig N ω i ≤ b+ε)
    (_hweak : ∀ᵐ ω ∂P, Tendsto (fun k =>
      empiricalSpectralLaw (Nat.succ_pos k) (eig (k+1) ω)) atTop (𝓝 ν)),
    ∀ᵐ ω ∂P, Tendsto (fun N => Y N ω) atTop
      (𝓝 (variationalFunctional (measureR (ν : Measure ℝ) b)).toReal)
```

- Selected `OAI.InvariantIsing.random_field_pressure_tendsto_ae_unconditional`: config `lean/ComparatorChallenges/InvariantIsing.json` blob `7a87ea1487a8594ab60a7b025503b89446d80fc2`; configured solution `lean/OAI/Probability/InvariantIsing/Unconditional.lean` blob `622c6a6e32bbce7cf44f6851fe8fb63db56fb9b6`; actual declaration `lean/OAI/Probability/InvariantIsing/Unconditional.lean` blob `622c6a6e32bbce7cf44f6851fe8fb63db56fb9b6`. Direct imports inspected: 16.

```lean
theorem random_field_pressure_tendsto_ae_unconditional :
  ∀ {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (d : (N : ℕ) → Ω → FieldSpectralData N) (Y : ℕ → Ω → ℝ)
    (_hd : ∀ N, Measurable (d N)) (_hY : ∀ N, Measurable (Y N))
    (H : (N : ℕ) → Measure (Orthogonal N)) [∀ N, IsProbabilityMeasure (H N)]
    [∀ N, (H N).IsMulRightInvariant]
    (_hlaw : ∀ N, ConditionalFieldOrbitLaw P (d N) (Y N) (H N))
    (ν : ProbabilityMeasure ℝ) (a b : ℝ)
    (_hcompact : IsCompact (ν : Measure ℝ).support)
    (_hbound : (ν : Measure ℝ).support ⊆ Icc a b)
    (_ha : a∈(ν : Measure ℝ).support) (_hb : b∈(ν : Measure ℝ).support)
    (_hno : ∀ᵐ ω ∂P, ∀ ε : ℝ, 0 < ε → ∀ᶠ N in atTop,
      ∀ i, a-ε ≤ (d N ω).1 i ∧ (d N ω).1 i ≤ b+ε)
    (_hweak : ∀ᵐ ω ∂P, Tendsto (fun k =>
      empiricalSpectralLaw (Nat.succ_pos k) (d (k+1) ω).1) atTop (𝓝 ν))
    (ξ : ProbabilityMeasure ℝ) (_hξ : Integrable (fun x : ℝ => x) (ξ : Measure ℝ))
    (_hw : ∀ᵐ ω ∂P, Tendsto (fun k => fieldWassersteinOne
      (empiricalSpectralLaw (Nat.succ_pos k) (d (k+1) ω).2) ξ) atTop (𝓝 0)),
    ∀ᵐ ω ∂P, Tendsto (fun N => Y N ω) atTop
      (𝓝 (magneticFieldFunctional (ν : Measure ℝ) b ξ))
```

- Selected `OAI.InvariantIsing.gaussianPattern_pressure_limit_unconditional`: config `lean/ComparatorChallenges/InvariantIsing.json` blob `7a87ea1487a8594ab60a7b025503b89446d80fc2`; configured solution `lean/OAI/Probability/InvariantIsing/Unconditional.lean` blob `622c6a6e32bbce7cf44f6851fe8fb63db56fb9b6`; actual declaration `lean/OAI/Probability/InvariantIsing/Unconditional.lean` blob `622c6a6e32bbce7cf44f6851fe8fb63db56fb9b6`. Direct imports inspected: 16.

```lean
theorem gaussianPattern_pressure_limit_unconditional :
  ∀ (α : ℝ) (_hα : 0 < α)
    {Ω : Type u} [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (Z : (N : ℕ) → Ω → EuclideanSpace ℝ (Fin N × Fin (gaussianPatternCount α N)))
    (_hZ : ∀ N, Measurable (Z N)) (_hlaw : ∀ N, HasLaw (Z N) (stdGaussian _) P)
    (c : ℝ),
    TendstoInMeasure P (fun k ω => gaussianPatternPressure (N
```

- Selected `OAI.InvariantIsing.gaussianPattern_ground_limit_unconditional`: config `lean/ComparatorChallenges/InvariantIsing.json` blob `7a87ea1487a8594ab60a7b025503b89446d80fc2`; configured solution `lean/OAI/Probability/InvariantIsing/Unconditional.lean` blob `622c6a6e32bbce7cf44f6851fe8fb63db56fb9b6`; actual declaration `lean/OAI/Probability/InvariantIsing/Unconditional.lean` blob `622c6a6e32bbce7cf44f6851fe8fb63db56fb9b6`. Direct imports inspected: 16.

```lean
theorem gaussianPattern_ground_limit_unconditional :
  ∀ (α : ℝ) (_hα : 0 < α)
    {Ω : Type u} [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (Z : (N : ℕ) → Ω → EuclideanSpace ℝ (Fin N × Fin (gaussianPatternCount α N)))
    (_hZ : ∀ N, Measurable (Z N)) (_hlaw : ∀ N, HasLaw (Z N) (stdGaussian _) P)
    (ε : ℝ),
    ∃ e : ℝ,
      TendstoInMeasure P (fun k ω => gaussianPatternGroundEnergy ε (Z (k+1) ω)) atTop (fun _ => e) ∧
      Tendsto (fun k => eLpNorm (fun ω => gaussianPatternGroundEnergy ε (Z (k+1) ω)-e) 1 P)
        atTop (𝓝 0) ∧
      Tendsto (fun k => ∫ ω, gaussianPatternGroundEnergy ε (Z (k+1) ω) ∂P) atTop (𝓝 e) ∧
      Tendsto (fun β => gaussianPatternLimit α (ε*β)/β) atTop (𝓝 e)
```

- Selected `OAI.InvariantIsing.gaussianPattern_norm_limits_unconditional`: config `lean/ComparatorChallenges/InvariantIsing.json` blob `7a87ea1487a8594ab60a7b025503b89446d80fc2`; configured solution `lean/OAI/Probability/InvariantIsing/Unconditional.lean` blob `622c6a6e32bbce7cf44f6851fe8fb63db56fb9b6`; actual declaration `lean/OAI/Probability/InvariantIsing/Unconditional.lean` blob `622c6a6e32bbce7cf44f6851fe8fb63db56fb9b6`. Direct imports inspected: 16.

```lean
theorem gaussianPattern_norm_limits_unconditional :
  ∀ (α : ℝ) (_hα : 0 < α)
    {Ω : Type u} [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
    (Z : (N : ℕ) → Ω → EuclideanSpace ℝ (Fin N × Fin (gaussianPatternCount α N)))
    (_hZ : ∀ N, Measurable (Z N)) (_hlaw : ∀ N, HasLaw (Z N) (stdGaussian _) P),
    ∃ eplus eminus : ℝ, 0 ≤ eplus ∧ eminus ≤ 0 ∧
      Tendsto (fun β => gaussianPatternLimit α β/β) atTop (𝓝 eplus) ∧
      Tendsto (fun β => gaussianPatternLimit α (-β)/β) atTop (𝓝 eminus) ∧
      (TendstoInMeasure P (fun k ω => ‖gaussianPatternOperator (Z (k+1) ω)‖/(k+1)) atTop
        (fun _ => Real.sqrt (2*eplus)) ∧
       Tendsto (fun k => eLpNorm (fun ω => ‖gaussianPatternOperator (Z (k+1) ω)‖/(k+1)-
        Real.sqrt (2*eplus)) 1 P) atTop (𝓝 0)) ∧
      (TendstoInMeasure P (fun k ω =>
        (Finset.univ.inf' Finset.univ_nonempty (fun σ : Spin (k+1) => ‖gaussianPatternSum (Z (k+1) ω) σ‖))/(k+1))
        atTop (fun _ => Real.sqrt (-2*eminus)) ∧
       Tendsto (fun k => eLpNorm (fun ω =>
        (Finset.univ.inf' Finset.univ_nonempty (fun σ : Spin (k+1) => ‖gaussianPatternSum (Z (k+1) ω) σ‖))/(k+1)-
          Real.sqrt (-2*eminus)) 1 P) atTop (𝓝 0))
```


## 245 — Weak normalization implies strong normalization in pure type systems

PROPOSITION_LEVEL_ALIGNMENT. Beta-BGK conjecture is global system-wide implication, not WN(M)⇒SN(M) for a single expression. Basic.lean Specification arbitrary sorts, relational axioms and triple rule (no functionality), de Bruijn Expr var/sort/app/lam/pi; Beta contracts head via instantiate, closes under app, lam annotation/body and pi domain/body. HasType ax,var,weaken,product,abstraction,application,conversion; ValidContext and Legal as either side of derivable typing judgment, matching manuscript. WN existence of finite ReflTransGen to normal; SN accessibility of inverse reduction. Need capture-free substitution and named syntax modulo alpha-equivalence correspondence, typing derivation transport and accessibility iff absence of infinite beta chains under classical choice. Empty rule/axiom specification yields vacuous system implication; untyped (λx.y)Ω has a normalizing head step and an infinite internal Ω reduction, so pointwise implication is false and not the theorem. No stronger single-term assertion.

- Pinned manuscript: `preprints/Weak-and-strong-normalization-in-pure-type-systems-September-25-2026/paper.pdf`, Git blob `67a758762b22ca12b8eaec890f0254e98c35c1cf`.
- Source statement: `preprints/Weak-and-strong-normalization-in-pure-type-systems-September-25-2026/build/sections/introduction.tex` (label `thm:main`, blob `fc79739feccc956131ff449baa53e0274ef49559`).
- Scope: `lean/docs/245.md` blob `aa178b65d140bba1898a8c462b18bbe0ce1e4fa4`.
- Selected `OAI.PureTypeSystem.weak_implies_strong`: config `lean/ComparatorChallenges/TypeSystemNormalization.json` blob `bf5560e0bac8bd34607aca29328e0e4db45d92bd`; configured solution `lean/OAI/Computability/TypeSystem/Normalization.lean` blob `3b0e9ad70c867a2ec84c0c2cb41bdcf20d007b8c`; actual declaration `lean/OAI/Computability/TypeSystem/Normalization.lean` blob `3b0e9ad70c867a2ec84c0c2cb41bdcf20d007b8c`. Direct imports inspected: 6.

```lean
theorem weak_implies_strong {S : Type u} (P : Specification S)
    (h : SystemWeaklyNormalizing P) : SystemStronglyNormalizing P
```


## 246 — Cannon's conjecture

PROPOSITION_LEVEL_ALIGNMENT. Cannon source hyperbolic group with boundary homeomorphic to S² admits homomorphism to Isom(H³) with proper cocompact action finite kernel. Actual cannon G discrete group and CayleyData finite symmetric generating graph connected, uniform thin shortest-walk triangles, quotient of based integer geodesic rays by bounded synchronous distance, sphere unit in Euclidean3. Model upper-half-space x_2>0, distance arcosh(1+|x−y|²/(2x_2y_2)), full distance-preserving homeomorphisms, compact intersection finiteness and compact covering by translates. Need precise Gromov boundary topology identification with quotient topology and hyperbolic metric/topological equivalence. A free group of rank≥2 has Cantor boundary, not sphere; no conclusion from hyperbolicity alone. Cocompact alone does not imply proper. Torsion-free and virtual structure corollaries not separately selected.

- Pinned manuscript: `preprints/A-Modulus-Proof-of-Cannons-Conjecture-September-23-2026/paper.pdf`, Git blob `8630688f5afc4f94f8c131fd5139d1212b3571d5`.
- Source statement: `preprints/A-Modulus-Proof-of-Cannons-Conjecture-September-23-2026/build/main.tex` (label `thm:main`, blob `58bb81a34624fe3e386aa907e3852ba8cf471928`).
- Source statement: `preprints/A-Modulus-Proof-of-Cannons-Conjecture-September-23-2026/build/main.tex` (label `cor:torsion-free`, blob `58bb81a34624fe3e386aa907e3852ba8cf471928`).
- Source statement: `preprints/A-Modulus-Proof-of-Cannons-Conjecture-September-23-2026/build/main.tex` (label `cor:virtual-structure`, blob `58bb81a34624fe3e386aa907e3852ba8cf471928`).
- Scope: `lean/docs/246.md` blob `bef79858e71e71da41bed7429271edd013567224`.
- Selected `OAI.CannonRelease.cannon`: config `lean/ComparatorChallenges/CannonGeometricAction.json` blob `a2e4ff2a76853252e4bf003238603f73b3ea6c62`; configured solution `lean/OAI/Geometry/Cannon/Main.lean` blob `431f0b1c1f4a5277ef7bf1d9944b72063664aa1c`; actual declaration `lean/OAI/Geometry/Cannon/Main.lean` blob `431f0b1c1f4a5277ef7bf1d9944b72063664aa1c`. Direct imports inspected: 12.

```lean
theorem cannon (G : Type u) [Group G] [TopologicalSpace G] [DiscreteTopology G]
    (D : CayleyData G) (hthin : D.ThinTriangles)
    (hsphere : Nonempty (Boundary D ≃ₜ SphereTwo)) :
    ∃ ρ : G →* H3Isom, ProperAction ρ ∧ CocompactAction ρ ∧
      (ρ.ker : Set G).Finite
```


## 255 — Quasi-isometric recognition of virtually polycyclic groups

PROPOSITION_LEVEL_ALIGNMENT. Principal recognition: both finitely generated, quasi-isometric to virtually polycyclic implies virtually polycyclic; plus finite-index uniform solvable Lie lattice recognition and uniform bounded height. Recognition.lean uses GroupCoarseEquivalence, with bornologous maps both directions and finite sets of inverse-composite errors. For finitely generated word metrics finite differences equivalent to bounded distances. Bornologous gives Lipschitz bound on generator steps; concatenate shortest word for global bound, coarse inverse errors give lower quasi-isometry bound and coarsely onto. Conversely quasi-isometry admits coarse inverse, each maps finite difference sets into bounded word balls (finite), composites have bounded error. Virtually polycyclic exactly finite-index polycyclic subgroup. Remaining bridge: SimplyConnectedSolvableLieModel, lattice finite covolume vs uniform conventions, real triangulability, exponential height and proper chain metric vs given left invariant Riemannian metric. Finite extensions of Z^d virtually polycyclic, F2 exponential growth not quasi-isometric to Z^d; not an assertion of group isomorphism (Z and infinite dihedral group are quasi-isometric). Height finite symmetry constant independent of F but depends on model,K,C.

- Pinned manuscript: `preprints/quasi-isometric-recognition-of-virtually-polycyclic-groups-September-24-2026/paper.pdf`, Git blob `3e989c2ff429f11128f480e37e28e32799e383b4`.
- Source statement: `preprints/quasi-isometric-recognition-of-virtually-polycyclic-groups-September-24-2026/build/introduction.tex` (label `thm:recognition`, blob `44e4ca125a5a05f42c97bc3232d532464af5ebcc`).
- Source statement: `preprints/quasi-isometric-recognition-of-virtually-polycyclic-groups-September-24-2026/build/introduction.tex` (label `cor:lattice-recognition`, blob `44e4ca125a5a05f42c97bc3232d532464af5ebcc`).
- Source statement: `preprints/quasi-isometric-recognition-of-virtually-polycyclic-groups-September-24-2026/build/introduction.tex` (label `thm:bounded-height`, blob `44e4ca125a5a05f42c97bc3232d532464af5ebcc`).
- Scope: `lean/docs/255.md` blob `0805f2aa9a0cf941ee415229a36bf6a0746a9fdb`.
- Selected `OAI.PolycyclicRecognition.group_recognition`: config `lean/ComparatorChallenges/PolycyclicRecognition.json` blob `186f1d6f1a9e5d370f337e0b96054bcdc8c9d5f4`; configured solution `lean/OAI/GroupTheory/PolycyclicRecognition/Recognition.lean` blob `c7b29a85e013a365f29c1e441fec94b5a6c40137`; actual declaration `lean/OAI/GroupTheory/PolycyclicRecognition/Recognition.lean` blob `c7b29a85e013a365f29c1e441fec94b5a6c40137`. Direct imports inspected: 5.

```lean
theorem group_recognition
    {P J : Type} [Group P] [Group J] [Group.FG P] [Group.FG J]
    (e : GroupCoarseEquivalence P J) (hP : IsVirtuallyPolycyclic P) :
    IsVirtuallyPolycyclic J ∧
      ∃ Γ : Subgroup J, Γ.FiniteIndex ∧
        ∃ (S : SimplyConnectedSolvableLieModel) (Λ : Subgroup S.carrier),
          IsUniformLattice Λ ∧ Nonempty (Γ ≃* Λ)
```

- Selected `OAI.PolycyclicRecognition.main_uniform_bounded_height`: config `lean/ComparatorChallenges/PolycyclicRecognition.json` blob `186f1d6f1a9e5d370f337e0b96054bcdc8c9d5f4`; configured solution `lean/OAI/GroupTheory/PolycyclicRecognition/Recognition.lean` blob `c7b29a85e013a365f29c1e441fec94b5a6c40137`; actual declaration `lean/OAI/GroupTheory/PolycyclicRecognition/Recognition.lean` blob `c7b29a85e013a365f29c1e441fec94b5a6c40137`. Direct imports inspected: 5.

```lean
theorem main_uniform_bounded_height
    (R : SimplyConnectedSolvableLieModel) (d : ProperChainMetric R.carrier)
    {a : ℕ} (T : TriangularAdjoint (GroupLieAlgebra (𝓘(ℝ, R.modelSpace)) R.carrier) a)
    (huni : ModelIsUnimodular R)
    {W : Type} [NormedAddCommGroup W] [NormedSpace ℝ W] [FiniteDimensional ℝ W]
    (q : HeightSpace T.character ≃ₗ[ℝ] W)
    (Exp : GroupLieAlgebra (𝓘(ℝ, R.modelSpace)) R.carrier → R.carrier)
    (hExp : IsGroupExponential Exp) (π : R.carrier →* Multiplicative W)
    (hπExp : ∀ x, (π (Exp x)).toAdd = q (heightProjection T.character x)) :
    letI
```

- Selected `OAI.PolycyclicRecognition.lattice_recognition`: config `lean/ComparatorChallenges/PolycyclicRecognition.json` blob `186f1d6f1a9e5d370f337e0b96054bcdc8c9d5f4`; configured solution `lean/OAI/GroupTheory/PolycyclicRecognition/Recognition.lean` blob `c7b29a85e013a365f29c1e441fec94b5a6c40137`; actual declaration `lean/OAI/GroupTheory/PolycyclicRecognition/Recognition.lean` blob `c7b29a85e013a365f29c1e441fec94b5a6c40137`. Direct imports inspected: 5.

```lean
theorem lattice_recognition
    (S : SimplyConnectedSolvableLieModel) (Λ : Subgroup S.carrier)
    (hΛ : IsFiniteCovolumeLattice Λ)
    {J : Type} [Group J] [Group.FG J] (e : GroupCoarseEquivalence Λ J) :
    ∃ Γ : Subgroup J, Γ.FiniteIndex ∧
      ∃ (R : SimplyConnectedSolvableLieModel) (Δ : Subgroup R.carrier),
        IsUniformLattice Δ ∧ Nonempty (Γ ≃* Δ)
```


## 287 — Isomorphism of the free group factors

PROPOSITION_LEVEL_ALIGNMENT. Manuscript principal normal unital trace-preserving *-isomorphism L(F2)→L(F3); consecutive ranks and interpolated r,s>1 including infinity in corollary, all positive fundamental group. Selected allInterpolatedIsomorphic quantifies ENNReal r,s>1, NormalTracialEquiv of interpolated traces/topologies. Actual Interpolation.lean interpolatedFactor_nat identifies integer parameters with groupVonNeumann(FreeGroupRank n), interpolatedFactor_infinity with FreeGroup Nat; Model.toRankTwo handles integer/continuous/infinite and selectedProjection trace of interpolationScale. The same file contains allInterpolatedAmplifications and allInterpolatedFundamentalGroups but they are not selected. Need full group von Neumann regular representation, canonical trace, ultraweak normality, and interpolated corner/amplification model equivalence to manuscript; no conclusion merely from abstract algebraic equivalence. Substituting r=2,s=3 is a concrete principal specialization; finite parameter 1 excluded, abelian L(Z) not II1 factor. Trace-preserving isomorphism stronger than arbitrary vector-space bijection.

- Pinned manuscript: `preprints/An-isomorphism-of-the-free-group-factors-September-23-2026/An-isomorphism-of-the-free-group-factors-September-23-2026.pdf`, Git blob `e393673c9818ed039fda5a970c9422a8537fe07e`.
- Source statement: `preprints/An-isomorphism-of-the-free-group-factors-September-23-2026/build/main.tex` (label `thm:main`, blob `ba36d73d27a98999b95c9331c6d97b3cfa9b464c`).
- Source statement: `preprints/An-isomorphism-of-the-free-group-factors-September-23-2026/build/main.tex` (label `thm:rank-step`, blob `ba36d73d27a98999b95c9331c6d97b3cfa9b464c`).
- Source statement: `preprints/An-isomorphism-of-the-free-group-factors-September-23-2026/build/sections/amplification.tex` (label `cor:all-interpolated`, blob `06d4b16b4dfd4087aad651bb484f3d13bd34e68a`).
- Scope: `lean/docs/287.md` blob `f88043225c5eafde7df79a32c5272f5cb14c44dc`.
- Selected `OAI.FreeGroupFactorMain.Interpolation.allInterpolatedIsomorphic`: config `lean/ComparatorChallenges/InterpolatedFactors.json` blob `56a3a52aaac9a701caed2d22797140d298238d2a`; configured solution `lean/OAI/Analysis/InterpolatedFactors/Interpolation.lean` blob `02ed2bdb906deef0e7a164c41759f27d4d3b78ea`; actual declaration `lean/OAI/Analysis/InterpolatedFactors/Interpolation.lean` blob `02ed2bdb906deef0e7a164c41759f27d4d3b78ea`. Direct imports inspected: 1.

```lean
theorem allInterpolatedIsomorphic (r s : ℝ≥0∞) (hr : 1<r) (hs : 1<s) :
    Nonempty (NormalTracialEquiv (interpolatedTrace r) (interpolatedTrace s)
      (interpolatedTopology r) (interpolatedTopology s))
```


## 288 — Kadison's similarity conjecture

PROPOSITION_LEVEL_ALIGNMENT. Principal Kadison statement all bounded complex-linear unital algebra homomorphisms from unital C*-algebra into B(H), arbitrary Hilbert space, similarity by bounded invertible S to *-hom. Representation/Amplification.lean SimilarityTheorem quantifies all CStarAlgebra A, complete complex inner product K, BoundedUnitalHom A K, SimilarToStar. UniversalCommutatorTheorem ∃ C≥0 uniform estimate, UniversalHyperreflexivity metric infDist≤2C offDiagonalSeminorm; separate actual uniform_commutator quantifies all matrix sizes h≥1 and X entries in von Neumann P. Need bounded hom and similarity definitions, matrix amplification operator norm and g_P(Y), off-diagonal seminorm over commutant projections, universe and nonseparable representations. Any *-representation satisfies conclusion with S=1; conjugating a *-representation by a nonunitary invertible S generally destroys adjoint preservation but remains similar. Fixed h=1 bound not uniform h; no optimal C claimed.

- Pinned manuscript: `preprints/Kadisons-similarity-theorem-through-uniform-derivation-estimates-September-23-2026/paper.pdf`, Git blob `d5dfcb3bf3052ac027992a15bcc719634a6e1c6f`.
- Source statement: `preprints/Kadisons-similarity-theorem-through-uniform-derivation-estimates-September-23-2026/build/sections/introduction.tex` (label `thm:similarity`, blob `43e7f0173b04308ecb1c03a8acf436bf5d565c5b`).
- Source statement: `preprints/Kadisons-similarity-theorem-through-uniform-derivation-estimates-September-23-2026/build/sections/introduction.tex` (label `thm:universal`, blob `43e7f0173b04308ecb1c03a8acf436bf5d565c5b`).
- Source statement: `preprints/Kadisons-similarity-theorem-through-uniform-derivation-estimates-September-23-2026/build/sections/introduction.tex` (label `cor:hyperreflexivity`, blob `43e7f0173b04308ecb1c03a8acf436bf5d565c5b`).
- Scope: `lean/docs/288.md` blob `4f53f8d88aee49fb6220f300b09a9754df5f5045`.
- Selected `OAI.KadisonSimilarity.universalCommutatorTheorem`: config `lean/ComparatorChallenges/KadisonSimilarity.json` blob `df4775ee0d608b0920e5f7aed31a22f81b90571f`; configured solution `lean/OAI/Analysis/KadisonSimilarity/UnconditionalSimilarity.lean` blob `d2b60c176124574fef2bf654a05afd41bdfebc67`; actual declaration `lean/OAI/Analysis/KadisonSimilarity/UnconditionalMain.lean` blob `07a23f938955d7c4c52ff5b307b64a1060bd8149`. Direct imports inspected: 1.

```lean
theorem universalCommutatorTheorem : UniversalCommutatorTheorem.{u}
```

- Selected `OAI.KadisonSimilarity.universalHyperreflexivity`: config `lean/ComparatorChallenges/KadisonSimilarity.json` blob `df4775ee0d608b0920e5f7aed31a22f81b90571f`; configured solution `lean/OAI/Analysis/KadisonSimilarity/UnconditionalSimilarity.lean` blob `d2b60c176124574fef2bf654a05afd41bdfebc67`; actual declaration `lean/OAI/Analysis/KadisonSimilarity/UnconditionalMain.lean` blob `07a23f938955d7c4c52ff5b307b64a1060bd8149`. Direct imports inspected: 1.

```lean
theorem universalHyperreflexivity : UniversalHyperreflexivity.{u} universalConstant
```

- Selected `OAI.KadisonSimilarity.similarityTheorem`: config `lean/ComparatorChallenges/KadisonSimilarity.json` blob `df4775ee0d608b0920e5f7aed31a22f81b90571f`; configured solution `lean/OAI/Analysis/KadisonSimilarity/UnconditionalSimilarity.lean` blob `d2b60c176124574fef2bf654a05afd41bdfebc67`; actual declaration `lean/OAI/Analysis/KadisonSimilarity/UnconditionalSimilarity.lean` blob `d2b60c176124574fef2bf654a05afd41bdfebc67`. Direct imports inspected: 2.

```lean
theorem similarityTheorem : SimilarityTheorem.{u,v}
```

- Selected `OAI.Kadison.uniform_commutator`: config `lean/ComparatorChallenges/UniformCommutator.json` blob `529a975903d43e2c277da537047d08d840ecd81a`; configured solution `lean/OAI/Analysis/Commutator/Main.lean` blob `1ce4a0f81764d7f37ca9a19ef40d28560757d30f`; actual declaration `lean/OAI/Analysis/Commutator/UniversalMain.lean` blob `bbcf4768296a8e159f81e1c2ff3ecf44cedb6e3a`. Direct imports inspected: 2.

```lean
theorem uniform_commutator :
    ∃ C : ℝ, 0 ≤ C ∧ ∀ (K : Type u) [NormedAddCommGroup K] [InnerProductSpace ℂ K]
      [CompleteSpace K] (P : VonNeumannAlgebra K) (Y : K →L[ℂ] K)
      (h : ℕ), 1 ≤ h → ∀ (X : Matrix (Fin h) (Fin h) (K →L[ℂ] K)),
      (∀ i j, X i j ∈ P) →
      ‖diagonalAmplification h Y * matrixOperator h X -
        matrixOperator h X * diagonalAmplification h Y‖ ≤
        C * commutatorSeminorm P Y * ‖matrixOperator h X‖
```


## 303 — Weak pure infiniteness and Cuntz-algebra absorption

PROPOSITION_LEVEL_ALIGNMENT. Two main statements: PropertyP all positive h properly infinite implies full diagonalization with all a,b≥0, arbitrary c and ε>0 and strong pure infiniteness; exact C*-algebra, one fixed n≥1 for all h with h^⊕n properly infinite implies each h properly infinite and strong pure infiniteness. Actual individual_to_strong_main signature explicit same three norm bounds; PropertyP defined in Comparison and Manuscript namespace; WeaklyPurelyInfinite in CuntzComparison chooses one n uniformly over nonzero positives, zero trivial after definition bridge. Exact defined in TensorFoundations via minimal tensor quotient kernel. Need prove exactness and Cuntz comparison model, equivalence of nonzero/zero, diagonalCopies 1 and ordinary positive element, strong pure infiniteness normalization. Zero algebra vacuously satisfies positive property under usual zero≼zero, scalar C with positive unit not properly infinite (finite rank). Separate O_infty absorption corollary requires separable nuclear hypotheses and tensor model, not selected.

- Pinned manuscript: `preprints/Weak-pure-infiniteness-and-O-infinity-absorption-September-25-2026/paper.pdf`, Git blob `c4c24017ee8b92bca3de303e19eeb5c1df75031e`.
- Source statement: `preprints/Weak-pure-infiniteness-and-O-infinity-absorption-September-25-2026/build/introduction.tex` (label `thm:individual-to-strong`, blob `ca1ba2384c7a5424e15f36521914844db33bb2cc`).
- Source statement: `preprints/Weak-pure-infiniteness-and-O-infinity-absorption-September-25-2026/build/introduction.tex` (label `thm:exact-infiniteness`, blob `ca1ba2384c7a5424e15f36521914844db33bb2cc`).
- Source statement: `preprints/Weak-pure-infiniteness-and-O-infinity-absorption-September-25-2026/build/introduction.tex` (label `cor:absorption`, blob `ca1ba2384c7a5424e15f36521914844db33bb2cc`).
- Scope: `lean/docs/303.md` blob `7049784005b725f96532c0c0c471a270ec519b06`.
- Selected `OAI.WeakPureInfiniteness.exact_weaklyPurelyInfinite_individuallyProperlyInfinite_any`: config `lean/ComparatorChallenges/ExactInfiniteness.json` blob `600ca0d65259a3dcafda40964aa7d75393331d9f`; configured solution `lean/OAI/Analysis/WeakInfiniteness/Main.lean` blob `6e9e00d5572cb014f5082ff3ed0bb19adea7c0d0`; actual declaration `lean/OAI/Analysis/WeakInfiniteness/UniverseIndividualInfiniteness.lean` blob `663d010a1528411903ec391d1d879a678bdb7c4c`. Direct imports inspected: 3.

```lean
theorem exact_weaklyPurelyInfinite_individuallyProperlyInfinite_any
    (hA : Exact A) (hW : WeaklyPurelyInfinite A) {a : A} (ha : 0 ≤ a) :
    ProperlyInfinite (diagonalCopies 1 a)
```

- Selected `OAI.WeakPureInfiniteness.exact_weaklyPurelyInfinite_stronglyPurelyInfinite`: config `lean/ComparatorChallenges/ExactInfiniteness.json` blob `600ca0d65259a3dcafda40964aa7d75393331d9f`; configured solution `lean/OAI/Analysis/WeakInfiniteness/Main.lean` blob `6e9e00d5572cb014f5082ff3ed0bb19adea7c0d0`; actual declaration `lean/OAI/Analysis/WeakInfiniteness/ExactInfiniteness.lean` blob `da42f6564f5bbf6c210117f0d902a3dc2a5946e3`. Direct imports inspected: 2.

```lean
theorem exact_weaklyPurelyInfinite_stronglyPurelyInfinite
    (A : Type u) [NonUnitalCStarAlgebra A] [PartialOrder A] [StarOrderedRing A]
    (hExact : Exact A) (hWeak : WeaklyPurelyInfinite A) : StronglyPurelyInfinite A
```

- Selected `OAI.MainGap.Manuscript.individual_to_strong_main`: config `lean/ComparatorChallenges/IndividualStrongInfiniteness.json` blob `41584618da48d94522e5d60bf07998fd802e979f`; configured solution `lean/OAI/Analysis/CStarAlgebra/PureInfiniteness/Main.lean` blob `861b2dd58768f10dd857a205ab047763cbc4e9fa`; actual declaration `lean/OAI/Analysis/CStarAlgebra/PureInfiniteness/Main.lean` blob `861b2dd58768f10dd857a205ab047763cbc4e9fa`. Direct imports inspected: 2.

```lean
theorem individual_to_strong_main (hP : PropertyP A) :
    (∀ a b : A, 0 ≤ a → 0 ≤ b → ∀ c : A, ∀ ε : ℝ, 0 < ε →
      ∃ s t : A,
        ‖star s * a * s - a‖ < ε ∧
        ‖star t * b * t - b‖ < ε ∧
        ‖star s * c * t‖ < ε) ∧
    MainGap.StronglyPurelyInfinite A
```


## 306 — The purely cosmetic surgery conjecture

UNFORMALIZED. No numbered scope or direct mapped declaration. Smooth nontrivial knot K⊂S³, all slopes r,s in Q∪{∞}, orientation-preserving homeomorphism of Dehn surgeries implies r=s. Equal slopes give identity; unknot ±1 surgeries both S³ (orientation-preserving homeomorphic), explaining nontrivial-knot exclusion. Orientation reversal not included. Missing knot/slope surgery and oriented homeomorphism model; ordinary instanton bridge in source is not by itself principal claim.

- Pinned manuscript: `preprints/Purely-Cosmetic-Surgery-on-Knots-in-the-Three-Sphere-September-23-2026/paper.pdf`, Git blob `767329b227c90b3af396d02e6085adb798d36010`.
- Source statement: `preprints/Purely-Cosmetic-Surgery-on-Knots-in-the-Three-Sphere-September-23-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `1532762a8ea19a6373361a5095f6e2b70a288356`).
- Source statement: `preprints/Purely-Cosmetic-Surgery-on-Knots-in-the-Three-Sphere-September-23-2026/build/sections/02-ordinary.tex` (label `thm:ordinary:units`, blob `4df522ed157a2a99e34acef95cba12863e3c93ec`).
- Source statement: `preprints/Purely-Cosmetic-Surgery-on-Knots-in-the-Three-Sphere-September-23-2026/build/sections/02-ordinary.tex` (label `cor:ordinary:bridge`, blob `4df522ed157a2a99e34acef95cba12863e3c93ec`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 314 — Cyclic length and chromatic fixed-point loss

UNFORMALIZED. No numbered scope/direct source-path match. For every prime p, finite p-group G, H≤G, n≥0, least nonnegative loss r_n forcing K(n+r)_*(geometric H-fixed X)=0⇒K(n)_*(geometric G-fixed X)=0 for every finite p-local genuine G-spectrum equals least length ell of subnormal chain from H to G with cyclic successive quotients, K(0)=HQ. H=G both 0. In C_{p²}×C_p, H1=pC_{p²}×0 and H2=0×C_p both C_p but quotient C_p² vs C_{p²}, ell=2 vs1; cyclic order p² counts once, not twice. Thus subgroup embedding matters, not order alone. Missing genuine spectra, geometric fixed-point functor, Morava homology and optimal loss bridge.

- Pinned manuscript: `preprints/Cyclic-Length-and-Chromatic-Fixed-Point-Loss-September-24-2026/Cyclic-Length-and-Chromatic-Fixed-Point-Loss-September-24-2026.pdf`, Git blob `4eb82138827533db963dd9ec6b0a7eec6f1c60ae`.
- Source statement: `preprints/Cyclic-Length-and-Chromatic-Fixed-Point-Loss-September-24-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `cb2ae4e2f83da44f5cf0cc4310e460d3240c2a6d`).
- Source statement: `preprints/Cyclic-Length-and-Chromatic-Fixed-Point-Loss-September-24-2026/build/sections/03-characters.tex` (label `thm:pro-characters`, blob `28171b74c5d4016c6fc0f117695ce02dda806aa8`).
- Source statement: `preprints/Cyclic-Length-and-Chromatic-Fixed-Point-Loss-September-24-2026/build/sections/04-congruences.tex` (label `thm:subgroup-congruence`, blob `26e3a3e53a0f76e0206bf1aafc609b1ea5b2e95e`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 323 — Independence of the separable quotient problem

ASSUMPTION_GAP. Manuscript both implications in ZFC for real and complex: real-valued measurable continuum⇒SQ, CH⇒¬SQ, hence relative independence under stated measurable-cardinal consistency, plus density-aleph1 result. Actual negative_main (hCH:CH): ¬SQ ℝ ∧ ¬SQ ℂ. Model CH=cardinal R=aleph1, SQ all infinite-dimensional complete normed spaces over field have separable infinite-dimensional complete target and bounded linear surjection. By quotient map theorem surjection equivalently Banach quotient modulo closed kernel; model is universe-parametric. Separable infinite-dimensional Hilbert space maps onto itself; finite-dimensional space cannot surject onto infinite-dimensional space and excluded. Negative direction alone cannot establish consistency of positive direction, and CH is additional hypothesis, not unconditionally false SQ. Missing real-valued-measurable positive direction and relative metatheory, no claim selected counterexample invalid.

- Pinned manuscript: `preprints/Relative-independence-of-the-separable-quotient-problem-September-23-2026/paper.pdf`, Git blob `76721996b4c3baebc9b0fc4d9781aa495ea5e288`.
- Source statement: `preprints/Relative-independence-of-the-separable-quotient-problem-September-23-2026/build/sections/introduction.tex` (label `intro:main`, blob `2e6504cbbdc06113a63b022d01a08e1b1bd61238`).
- Source statement: `preprints/Relative-independence-of-the-separable-quotient-problem-September-23-2026/build/sections/introduction.tex` (label `intro:small-density`, blob `2e6504cbbdc06113a63b022d01a08e1b1bd61238`).
- Source statement: `preprints/Relative-independence-of-the-separable-quotient-problem-September-23-2026/build/sections/branches.tex` (label `branch:separation`, blob `77e67d2f07c73fda3a585cb77d79d612e529e2e4`).
- Scope: `lean/docs/323.md` blob `06f548683b6ca3b1865b4618e3abbb517c25d007`.
- Selected `OAI.SeparableQuotient.negative_main`: config `lean/ComparatorChallenges/SeparableQuotientNegative.json` blob `4d2965dcb6ecfb2524e255354c5554e4dd89f1f1`; configured solution `lean/OAI/Analysis/SeparableQuotients/Main.lean` blob `d0974be874e6306356f5c52e9def9cbb741b4d87`; actual declaration `lean/OAI/Analysis/SeparableQuotients/Main.lean` blob `d0974be874e6306356f5c52e9def9cbb741b4d87`. Direct imports inspected: 1.

```lean
theorem negative_main (hCH : CH) : ¬ SQ.{u} ℝ ∧ ¬ SQ.{u} ℂ
```


## 369 — The hot spots conjecture for simply connected planar domains

PROPOSITION_LEVEL_ALIGNMENT. Main source smooth bounded simply connected planar domain, every nonzero element of first positive Neumann eigenspace, gradient nonzero in interior and strict min/max boundary inequalities, not merely existence of a selected eigenfunction. Basic.lean AdmissibleDomain nonempty open bounded simply connected smooth boundary; InFirstNeumannEigenspace smooth on closure, H1 gradient, zero integral, weak eigenfunction equation for all H1 tests; MainConclusion exact gradient and sInf/sSup frontier inequalities. Need smooth-boundary/Neumann variational spectral identification, extension to global Plane functions, compact boundary extrema and firstPositiveNeumannValue model. Constants excluded by mean zero/nonzero (constant gradient zero); rectangle u=cos(pi x/L) on longest side illustrates interior gradient nonzero but corners not smooth, not a proof for stated domains. Multiple first eigenvalues not excluded; a theorem for one choice of eigenfunction weaker.

- Pinned manuscript: `preprints/Strict-hot-spots-and-absence-of-interior-critical-points-on-smooth-simply-connected-planar-domains-September-24-2026/main.pdf`, Git blob `dad9a1c32dbe9e9013b321b5ceb03b93d6825712`.
- Source statement: `preprints/Strict-hot-spots-and-absence-of-interior-critical-points-on-smooth-simply-connected-planar-domains-September-24-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `ca7f7f292379a95899f04a1de411eb610d1fe9ab`).
- Source statement: `preprints/Strict-hot-spots-and-absence-of-interior-critical-points-on-smooth-simply-connected-planar-domains-September-24-2026/build/sections/05-reciprocal-kernels.tex` (label `thm:negative-kernel`, blob `bcb125482dbfe6874ffe4582625c01ea66571ca9`).
- Scope: `lean/docs/369.md` blob `303e026dc76b6d793b2b441e8bbc2ad3d88f0af7`.
- Selected `OAI.StrictHotSpots.main_theorem`: config `lean/ComparatorChallenges/HotSpots.json` blob `014f1b7feef742e7c23526f9a95a6ff30992b4a8`; configured solution `lean/OAI/Analysis/HotSpots/Main.lean` blob `3a4d4d6f29c7a9de7065b17f01d741df3904a1d6`; actual declaration `lean/OAI/Analysis/HotSpots/Main.lean` blob `3a4d4d6f29c7a9de7065b17f01d741df3904a1d6`. Direct imports inspected: 1.

```lean
theorem main_theorem (Ω : Set Plane) (hΩ : AdmissibleDomain Ω)
    (u : Plane → ℝ) (hu : InFirstNeumannEigenspace Ω u)
    (hne : ∃ x ∈ Ω, u x ≠ 0) : MainConclusion Ω u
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

## Exact source packet manifest

Reproduce by git show REV:PATH; verify git rev-parse REV:PATH and SHA256 of raw bytes. This manifest includes numbered scope, comparator challenge/config, actual declarations and examined model/TeX files. Import dependencies outside retained set not independently audited.

| Path | Git blob | SHA256 |
|---|---|---|
| `lean/ComparatorChallenges/BenjaminiSchramm.json` | `e19d049fdf9ca59df106ae622414a4fa5690ff41` | `e28c13cfa56ba14b02e883fc5195201b8b349332e7ba80066594eda566ee1bbc` |
| `lean/ComparatorChallenges/BenjaminiSchramm.lean` | `d9902dce1400889ebe46ffa3c1f881beab3a9cd8` | `1751e2795328a58a27f29568bf993f63c29cfeb82d87a80d87038e2428a67a47` |
| `lean/ComparatorChallenges/CannonGeometricAction.json` | `a2e4ff2a76853252e4bf003238603f73b3ea6c62` | `008654ea2832ef47b6a8a3ed74e69605862761f29aa489e5af904d1113494f40` |
| `lean/ComparatorChallenges/CannonGeometricAction.lean` | `4ede8c0a47dadbee68a946392420d572e4b04a21` | `210b5bfe96ace15ecacccd7285095d2e2a5679c35f182257c02a9ce276190b54` |
| `lean/ComparatorChallenges/CayleyPercolation.json` | `32f598acbe50e79f63d88df2f47abac3fb9c8c98` | `3373222b32ed6e2e9b4c31ea91abafc8d703ede87a11750b598355b15ba8adc2` |
| `lean/ComparatorChallenges/CayleyPercolation.lean` | `2479acd198ab4564b2ee3f587af93b7a36898b2d` | `5463089f0bf586fb4725d712bdd0bf68a0b823ccb028f11216c4b6445e8311f2` |
| `lean/ComparatorChallenges/CycleCliqueRamsey.json` | `4cac85ef35469add1ab2a02803ddd1f37dff6df4` | `fc8a7ad236a29ef1a98354f31df987b9b343ce212ee6903bd7b283ee952a8c18` |
| `lean/ComparatorChallenges/CycleCliqueRamsey.lean` | `8034e31e2debbd32689ec8a84e43c829990589d1` | `8d02ae7cb616ad7160ca20eea880ef879857e398e8316299a07a5c985001dabd` |
| `lean/ComparatorChallenges/DilutedSpin.json` | `dc683f0caa3960ec34ab13c4b5543061583321af` | `9e5e391833d235b09e34d4d097126710f1d135bed388b68f550bc211cb75967b` |
| `lean/ComparatorChallenges/DilutedSpin.lean` | `d6df4eb9c837e9083c15159cd0a74947f47f759e` | `457945ece56d8e51a5995d6cf6d44af979f0c5339adf7ea09abdbdf01473f6cf` |
| `lean/ComparatorChallenges/DuttaDomain.json` | `d9437c356ad186be3ed033fe6aeba8a6678ec126` | `e0534742f729ba0786b89b18a40e597c9494490277f651571fa0e74b967f9b35` |
| `lean/ComparatorChallenges/DuttaDomain.lean` | `c8782275912b6b8be30b58b40bedefc5bc603b05` | `66c3e3c1254e9e71ac0c3a48c0aab3fe64a3c06e79cfdcf197bfd1e05fc8abb7` |
| `lean/ComparatorChallenges/ExactInfiniteness.json` | `600ca0d65259a3dcafda40964aa7d75393331d9f` | `6cf788db031e52631a85dce939d7a43d7667d675e63cfb28b96a9c537c7d83d9` |
| `lean/ComparatorChallenges/ExactInfiniteness.lean` | `120a81f42019fbc086d9f87745be55952c81fe69` | `f2faec1c49b77624bbe2aa3d5f34a4e6791f626d104ba675401e167ec37bfe06` |
| `lean/ComparatorChallenges/FreeUniformSpanningForest.json` | `015f336785db84710a16452fbf09c0b5e94ffd30` | `8de9824bd745146b43507600d6073c5c86dab5c516da89e4f060e8464f177694` |
| `lean/ComparatorChallenges/FreeUniformSpanningForest.lean` | `b453c8048e79875ea822e1fd651f39158d27720a` | `65256a3edbf550d34d54125b8fbdb4859845daee77601ea41c97e78aacb3fb39` |
| `lean/ComparatorChallenges/HeilbronnTriangle.json` | `6cf91e2751da08bbc325a0bf3d36a21c83db5224` | `92eda4dadad1f161e53de6b74b3cd22e4bd7eb5036bdacbbc4754d00c06f8006` |
| `lean/ComparatorChallenges/HeilbronnTriangle.lean` | `4be52210e8909c3b2c80fd3ffb472aaab09be4d2` | `9e12bbd748dff7adf89cabd85e9e1c5321415d6827ce125755d13b4e17dcafa3` |
| `lean/ComparatorChallenges/HotSpots.json` | `014f1b7feef742e7c23526f9a95a6ff30992b4a8` | `6227a74dcc4ea3d1afa0e92166110441f3b58424b44c4afc68aae157a600758c` |
| `lean/ComparatorChallenges/HotSpots.lean` | `9e8c905519d515e23be329f1e4a544618a9d2397` | `ef8a14d3717c0acf63c01656f93cc51a7e669aa58aa0a3ad3fd54465e49b1bde` |
| `lean/ComparatorChallenges/IndividualStrongInfiniteness.json` | `41584618da48d94522e5d60bf07998fd802e979f` | `cd2383dadf6aa007f826219fbfc7ab03af449703a7ac788a00e616cacfad385f` |
| `lean/ComparatorChallenges/IndividualStrongInfiniteness.lean` | `25c47f6ec748564ecb84b2b0676a727bd9fc5147` | `97859df2fae2fe3e6791150fae10a38fcafced9ee5674ae829a4bd6c9268bb75` |
| `lean/ComparatorChallenges/InterpolatedFactors.json` | `56a3a52aaac9a701caed2d22797140d298238d2a` | `47248c547be2f9ca8fbc03fd1c1c9f3d1c7b7bc0e11f3f226d9c2a07a461a5c3` |
| `lean/ComparatorChallenges/InterpolatedFactors.lean` | `0075fd568149594df4dc90ff7228d86b12b97381` | `95135846cd09796d3caa45d4e22d3a273ca831050b1c14ef1007c078987d6b31` |
| `lean/ComparatorChallenges/InvariantIsing.json` | `7a87ea1487a8594ab60a7b025503b89446d80fc2` | `bd82b06633013a3877e68a6269ffd494d237f09d9a620db8e5e8a1733f7f27de` |
| `lean/ComparatorChallenges/InvariantIsing.lean` | `b30d9c732262737140d5f60082b36898d3ef5921` | `263b69bab61b46e895a209086945257493ad311c313c07e8ea11340db392bfc7` |
| `lean/ComparatorChallenges/KadisonSimilarity.json` | `df4775ee0d608b0920e5f7aed31a22f81b90571f` | `0c1567e536796a6cf53e0a127593915bfd1b37440ca3e3a4b6ed9cb43e86a6da` |
| `lean/ComparatorChallenges/KadisonSimilarity.lean` | `62538591f6e231a1babb1bc8bdda23720135e367` | `6f8497039c46225fa8181d0f9955a116fec217d855291bfdb475a5ab326cf944` |
| `lean/ComparatorChallenges/PolycyclicRecognition.json` | `186f1d6f1a9e5d370f337e0b96054bcdc8c9d5f4` | `966c87a959b0f64872c6acfa33ac6306293e5252ee6ef679e536d6d252767fc8` |
| `lean/ComparatorChallenges/PolycyclicRecognition.lean` | `7010023a67931b9c31128e4938defcba27481da9` | `c3088158fa7dc55ad4c265ae58a75c2ef61dd04741e18bd0ba2045494e4fa965` |
| `lean/ComparatorChallenges/SeparableQuotientNegative.json` | `4d2965dcb6ecfb2524e255354c5554e4dd89f1f1` | `10cce1b4f202b5f2b3a529034eef617137b272a796aa11d6da06db1c1b7c67f0` |
| `lean/ComparatorChallenges/SeparableQuotientNegative.lean` | `b489a0ad4b757ae0ed725db356d8a5c80c66f59a` | `c79e5b43efcb76f5adc69e5ff6eb4b771db9f7cfe274c0e50bee65b4ff03d522` |
| `lean/ComparatorChallenges/SnakyCertificate.json` | `b63d9ff957f79af75b628cabd6b30835aa4c6b7f` | `594eb123d7433a128fc55af281b7ad097a41d8adf188f230bc369d0064632f7e` |
| `lean/ComparatorChallenges/SnakyCertificate.lean` | `1c979b013826d1a33e903d326e266e5d3342d840` | `591087a6b083d2b610bd863e0b5e7424f83d8ca8c3587cf77785570d06e8bedf` |
| `lean/ComparatorChallenges/SnakyConditional.json` | `f9b55ac90fe1322293863f6ffecc694513a5b962` | `2e6949771d8f090de4dc7811d9fe2fe78ee983052c27144b562841b7f8c6c20d` |
| `lean/ComparatorChallenges/SnakyConditional.lean` | `2a96224d351fbb48555ae55bd8f92589f8d2dc3e` | `3ab27d66779b557d0efcc3cfcf8317c40511e3cc655da29e61e95ba3f34d45ea` |
| `lean/ComparatorChallenges/SnakyTwentyOne.json` | `5f481d82221109fae8538e6ed23bea2a15d14331` | `ec747732de2646f1d1381dacde26824b11a34a0220401c6a77141620599316b7` |
| `lean/ComparatorChallenges/SnakyTwentyOne.lean` | `0fe6ab5c77ba9e4a7819c75c4be0b45d1f50d194` | `6b26e6b265ec08aaf044c3564cb346d6a989cfbf92f0e102af741c6962c988f5` |
| `lean/ComparatorChallenges/SquareRootDegree.json` | `c3bb73311108ff37b3c2eb155f17ec7712f955a7` | `d4e3e15f79b609ea5224bf8511d12e08344e9a5e684c392a2a2123601bcc35c9` |
| `lean/ComparatorChallenges/SquareRootDegree.lean` | `ff65933e4d424357a4c233ad4a215049a80f0757` | `72f48e513f3159bf80d25c7ed5afee9f3224f5c09c672777ead3f1ec7309ac4f` |
| `lean/ComparatorChallenges/StronglyRayleighDPP.json` | `bd232cc35081872254e2c3de7914a70393e9b6e7` | `cbdd5d6185b5a5af1fb02250a934c798b1588bda294e5b83f1a9b04648f477b3` |
| `lean/ComparatorChallenges/StronglyRayleighDPP.lean` | `a5cab657dc116acf07acffa602fa1f1ac1f3f67e` | `2058dbda79146234fc04b8d1d1168dc48814d8af2e2295be6ecbbe47f2dfca60` |
| `lean/ComparatorChallenges/TriangleRemoval.json` | `26c01db916dda8d1a2374e57b342d76d1ac253ad` | `17b763128bbd400419f9aa3ffedcc0d48d7e98135d2d16b9d674670129091404` |
| `lean/ComparatorChallenges/TriangleRemoval.lean` | `44f756332a829369d6b6547be9a5931629431aab` | `efdc9b6b4fa7a40590e1f3dd0952d18d9337e70a703c074d8f87f396ca63d22a` |
| `lean/ComparatorChallenges/TypeSystemNormalization.json` | `bf5560e0bac8bd34607aca29328e0e4db45d92bd` | `a0c2f4178f0638fe1ccc16336c851e8e8310d6555a5d1aded59b2b839f69b0cc` |
| `lean/ComparatorChallenges/TypeSystemNormalization.lean` | `6a4260f96d16d6fb9821424b0d125de562d7e2b5` | `9e17d5b15e6437488e6337fff8556d9cba5c07108fb551b90d1423603e85ac5d` |
| `lean/ComparatorChallenges/UniformCommutator.json` | `529a975903d43e2c277da537047d08d840ecd81a` | `7e219ab6770de4e10a53eeddbb4575ae12dcac4d0f7ed0c570628859aab0093f` |
| `lean/ComparatorChallenges/UniformCommutator.lean` | `f94d114e9d34bcd0def15bff6af942d8a40a0643` | `152688a0c92f3a06a9b9309d6741959dfcbbd53e2d66859d21dd214131288e10` |
| `lean/OAI/Analysis/CStarAlgebra/PureInfiniteness/Comparison.lean` | `b8b39538ba6a57bf9c7b9dd544771631d57832ba` | `b2bc8a9a7cc3d38a6d09ca5ea3f65c346ba3799bfe87d701cb5adf5237601e8c` |
| `lean/OAI/Analysis/CStarAlgebra/PureInfiniteness/Main.lean` | `861b2dd58768f10dd857a205ab047763cbc4e9fa` | `959742efa2d84e0681c46436be9a8073452743d9677668535ec3c4c1b6a52880` |
| `lean/OAI/Analysis/Commutator/Main.lean` | `1ce4a0f81764d7f37ca9a19ef40d28560757d30f` | `6e96060302a2e2a5e6a770a2b5d5317f6601f5f3c7ab6aa73953faf141c1772a` |
| `lean/OAI/Analysis/Commutator/UniversalMain.lean` | `bbcf4768296a8e159f81e1c2ff3ecf44cedb6e3a` | `39b891f4676d11d4569169ec9f43df584d965d3969acd6d00ae50422ef225dc3` |
| `lean/OAI/Analysis/HotSpots/Basic.lean` | `aba8d410e83c056e59feb0f2c91dc3a33732a983` | `598a575447fdd0b8bf182a02af699072c246fed16e40c9fb609984ce4a0bfa3a` |
| `lean/OAI/Analysis/HotSpots/Main.lean` | `3a4d4d6f29c7a9de7065b17f01d741df3904a1d6` | `fff29d2f61b4bf6d8a02d5afe8fc22e1861507a3a0cc79b911fa9d736ac7bafe` |
| `lean/OAI/Analysis/InterpolatedFactors/Interpolation.lean` | `02ed2bdb906deef0e7a164c41759f27d4d3b78ea` | `41bd2aaf493094d61425255506344a4b5f5c28230d70decd433d454a07f5554e` |
| `lean/OAI/Analysis/KadisonSimilarity/Representation/Amplification.lean` | `7b677e28489f88c169126bd92c4e2af6d0d76513` | `17d4dfea0c69f5d2214c0ebc7fb45eaee5baf5e93dd194e95759097e28aa039d` |
| `lean/OAI/Analysis/KadisonSimilarity/UnconditionalMain.lean` | `07a23f938955d7c4c52ff5b307b64a1060bd8149` | `172246aaa83618c14d09316698c1072cd69ffca9a467a90e6409de3f8dd30963` |
| `lean/OAI/Analysis/KadisonSimilarity/UnconditionalSimilarity.lean` | `d2b60c176124574fef2bf654a05afd41bdfebc67` | `d4ee4c506ea80b16fd9d72a46477481c6bc8fb61ef3565be06fd075e7b831aa6` |
| `lean/OAI/Analysis/SeparableQuotients/Main.lean` | `d0974be874e6306356f5c52e9def9cbb741b4d87` | `f8eab44f3469b3d36c011c77331adc67c1dd801b8878ed3c05402c5f71f149b5` |
| `lean/OAI/Analysis/SeparableQuotients/Model.lean` | `a91c78545f0c16068b0c6b82a9742d4273302957` | `663127ac52dc470e3c4a072404350ab91c2fa40e6c8dcbc7f4ae9705b5c41cba` |
| `lean/OAI/Analysis/WeakInfiniteness/CuntzComparison.lean` | `e6c37c4ef08f405f3edff92968b805118cef08ab` | `7f837e755584a39a732766a44a1d1347a32c8a20f80ee21f311148173c57adc2` |
| `lean/OAI/Analysis/WeakInfiniteness/ExactInfiniteness.lean` | `da42f6564f5bbf6c210117f0d902a3dc2a5946e3` | `88e124e39c2234b9ea7e655b612bcae6532ac6b547409d5507ca140c5dc76f0b` |
| `lean/OAI/Analysis/WeakInfiniteness/Main.lean` | `6e9e00d5572cb014f5082ff3ed0bb19adea7c0d0` | `eb15e1a83657e6ed0eba1db5f11a1e91d40b1c49b908fa4f65e81e44be1043f1` |
| `lean/OAI/Analysis/WeakInfiniteness/TensorFoundations.lean` | `de172124b1101c397e79f2891e842205810bf6d4` | `0724952f005cfad4c364c997d4c17d4109c07c86c001c73a514149dca80699fb` |
| `lean/OAI/Analysis/WeakInfiniteness/UniverseIndividualInfiniteness.lean` | `663d010a1528411903ec391d1d879a678bdb7c4c` | `2d5ce34e8048cda2c7152e3d495c2286dc02b71fb3b32bf390e9881161c319ee` |
| `lean/OAI/Combinatorics/BooleanFunctions/Main.lean` | `d84d3a69c248573fbb19fdd42789918e77ac8424` | `781dcacf0b1b16671bb6b1413ff34ac358c8954a975702df5dc345ee9328420b` |
| `lean/OAI/Combinatorics/BooleanFunctions/Walsh.lean` | `ab975ed7f937d84c75d2a0ca17f4fc55d0db0eba` | `15ac6720f21fc57a9e3af04cbff5c5ad65e3365df0cd9bcce008a5416e193ff2` |
| `lean/OAI/Combinatorics/Ramsey/CycleClique/Basic.lean` | `51967831f1a3949f51daf24f2c0090dfbd7fb67d` | `d64a47bffb94e5bda47f0dda9a6e86f34d0c39db4b55757b1c64589bbbdec8ee` |
| `lean/OAI/Combinatorics/Ramsey/CycleClique/Construction/Definitions.lean` | `2d8cf2602da071198b310d44a33091e4b6388b23` | `1bde8fbbbc2a80ec188c63a314d278a5bfd30ae96955fa160bb0968a12a3044b` |
| `lean/OAI/Combinatorics/Ramsey/CycleClique/Main.lean` | `4ca7db6cbb7948977107211580c0e1190c9b9048` | `bd9f3bb4ba3f781a9bb735d789d0b7bc19237b8e5f3ab80e753e108728847ab7` |
| `lean/OAI/Combinatorics/Ramsey/CycleClique/MainTheorem.lean` | `d88afce3904260ef999b3928fbc43fd77286bdb4` | `a69036c404f950b0dccda56caf05394311e2132d6ff28a59c4fb75fdb5f424f6` |
| `lean/OAI/Combinatorics/SnakyCertificate/Main.lean` | `474da7d1b312a0d71a97131281f4cddec2b21fbc` | `442f12e8503532c614d66fec414e1746e27881554b3e700f44cb815138729bdf` |
| `lean/OAI/Combinatorics/TriangleRemoval/Main.lean` | `50f00a4be348e0d01a72cd55d57b09f2e8ddd12a` | `9d2e5f7830c90d2f131d3a955c587e7003b4725c0ee32ad3e875ece01753cb93` |
| `lean/OAI/Combinatorics/TriangleRemoval/Model.lean` | `a98449e69fed6a929088f3fbda47db24839b1e31` | `bc8f2dfcbfb6c06ff7690f4ced74fadaabbf7c2db7343038308c9a5662406169` |
| `lean/OAI/Computability/TypeSystem/Basic.lean` | `b48d955286a10608da4e76c614825c5bd07ce9ff` | `82095beadd3c8160488fa37c67914cc3a05bd1ddb6bc72ad35757525977604ef` |
| `lean/OAI/Computability/TypeSystem/Normalization.lean` | `3b0e9ad70c867a2ec84c0c2cb41bdcf20d007b8c` | `d8e6ad681ebe26ba16541a5eabb030ccf652301789cfbc92a9114b8360fda81b` |
| `lean/OAI/GameTheory/SnakyConditional/Main.lean` | `66cb02225cc6530d70e7855aa509591c0e7d75a6` | `1bcc7b4b7ccad8fdf37ef5a5b1496c3b181f7258ea7cc974ae816aae37c2176e` |
| `lean/OAI/GameTheory/SnakyConditional/OriginalResult.lean` | `38a303081cfc9523e245d78be72b4d6c7877d815` | `48bd5495513b043af31e2561ec48e22781ae9ac9b48fa2ea9672ae23b2641678` |
| `lean/OAI/GameTheory/SnakyTwentyOne/Main.lean` | `88f3c5abed104c22507f89ac827d88bbdc15f051` | `a62fa55a65fd74a1bb9a06509a668feba17a0ce589586e72ffee0c6d83134e28` |
| `lean/OAI/GameTheory/SnakyTwentyOne/Model.lean` | `bba3eae2213b2aaafdd7e5a2700f922f4d5f407e` | `e2b6365603299d20d407519c365561f330d03af3e579c0042f19cdc2657df8b0` |
| `lean/OAI/Geometry/Cannon/Actions/Height.lean` | `ca24cd6998d1adc386eb5000d1ab2dd0a24ad288` | `35ef4650505569649e118541f64840d413db5f3ea55b9e605e5110e90f70a5e2` |
| `lean/OAI/Geometry/Cannon/Boundary/Thin.lean` | `65a76c4d227e9b11a72b83b05a976540a45f45a5` | `558da8861b411162e8b8d8877850f58af867d5252c0bdf563ee8d1198a0f92f6` |
| `lean/OAI/Geometry/Cannon/Main.lean` | `431f0b1c1f4a5277ef7bf1d9944b72063664aa1c` | `67b509ec7c960e2e5738141146552e4d7a12dcb75c8945db8258b7fe2e20e3cc` |
| `lean/OAI/Geometry/Cannon/Model.lean` | `b0cb112a3e611824c95fd777a2e2fa09cc06eab0` | `d267248dc144d1324148c6e3d11cd332cc5c9995099e0c286a1969f38dff02c6` |
| `lean/OAI/Geometry/HeilbronnTriangle/Definitions.lean` | `6dd76ecff9b1300987f9412b5f434257f261d39d` | `e0d75ecc36327321392b4d3c8f08cc7ecfcf678cdc47ccfde314fb8dd9c9196d` |
| `lean/OAI/Geometry/HeilbronnTriangle/Main.lean` | `d56063c384c25ce9c96adf803140bedf83b7c120` | `19c4c5eb28c81636eb1e9aacd19a9475fe7a8eb5a0ead110944f66a9f366265e` |
| `lean/OAI/Geometry/HeilbronnTriangle/ParameterConclusion.lean` | `7ccb4b024ece709f1803655831e5816e5c8e6146` | `dd6e3583abbec9ab9097a8443cab752c59a9d5d6717555d5a9617238f452d53c` |
| `lean/OAI/Geometry/HeilbronnTriangle/ParameterSampling.lean` | `e129f4fdc43d0000070a402d8880e8cc61e8f049` | `cb08df7cd05bafdaed4451b2111641b5cca736291233af88735a4753c2397f5f` |
| `lean/OAI/Geometry/HeilbronnTriangle/ParameterSequence.lean` | `d38f0cd5df4b518648ea87d2792dd8f5e0cbc0c8` | `fb10a229bd4513c83e7226b13b3967404686874f89fee85f2d50418af3515426` |
| `lean/OAI/Geometry/HeilbronnTriangle/Parameters.lean` | `40a370d0edcdda4a6cee7e070d90dc056a5b806c` | `2634c50be2ecadbe9d2de3309d39abe668c762866300b377a8cf10a26a31f5f8` |
| `lean/OAI/GroupTheory/PolycyclicRecognition/Algebra/Polycyclic.lean` | `fe481cb1f3cd6b5782759efe141124136ff06ef0` | `3d3382e19d28cee612054fa49a8b6a8eb2b8918a92adae57b6cbce109f0a0e0c` |
| `lean/OAI/GroupTheory/PolycyclicRecognition/Analysis/CoarseEquivalence.lean` | `df08d4fbfb347f803aee071983358c6e386d25f5` | `54b10b0baedb3fddbb5f3f8a111ff06b84fcc80c887725479d62e5ead68d6a61` |
| `lean/OAI/GroupTheory/PolycyclicRecognition/Analysis/CoarseEquivalenceMetric.lean` | `dac96a30f04bdc05583ce9ba33c949a93bf7078a` | `ee6edfcfadcc945b53728771bffc5bb24b82c036d7c9ef6e95fd40254e268490` |
| `lean/OAI/GroupTheory/PolycyclicRecognition/Finiteness/CoarseGroupRingCohomology.lean` | `1696e51517af5ba3f5dde6da073f0b0ae4e20e6a` | `67bd52002718fc710c32f02be6c3ea0fe9c8d0b6a48914a8bbb1d094fd517e09` |
| `lean/OAI/GroupTheory/PolycyclicRecognition/Lattices/UniformLatticeMetric.lean` | `652eb24af686a143e8b3190680dde76035972a0d` | `5f5bdcfa4971e084edd53ee2a160de0f2f774738d32b311baf6ee6f020b4f13a` |
| `lean/OAI/GroupTheory/PolycyclicRecognition/Recognition.lean` | `c7b29a85e013a365f29c1e441fec94b5a6c40137` | `f6830cc7c7fa2c26e7c070d6865f0b059a4d0a77b93498092eb7b856647c69c1` |
| `lean/OAI/Probability/BenjaminiSchramm/CayleyTheorem.lean` | `aeb9a21baec9aa0c59610c15c120eb35e5a6bde1` | `226d5ad329019705979c59dee34250636ae62b6e8f5195648f11772a04f7ebbd` |
| `lean/OAI/Probability/BenjaminiSchramm/Consequences.lean` | `3ba9c4b6373954db3ea16dc93ad1c30f545a4ff3` | `4cb7eae7735e80f0ef74175a12ee2d5535409a126db7d0617e8ab90c13aa1870` |
| `lean/OAI/Probability/BenjaminiSchramm/Main.lean` | `757d37a3c3ac4958abd38adb2a643faf6189c708` | `cd39e891b28350cc45563d8c3a7c7917413b03fc50fe2385455ef766cd42862d` |
| `lean/OAI/Probability/DilutedSpin/CountableReservoir.lean` | `7edead6afcc1d7405ef3d9a5b4c026ea3ac0e0a5` | `7de8306cd2665cee6374ba7ac70fc26850112cf0a5532b696766f790f6bd2c36` |
| `lean/OAI/Probability/DilutedSpin/Main.lean` | `2a0ab1aa2e4a6c05d0a6b627978d50592edfcf9c` | `c824042cdfdfc19d6091e048343f4cefa87604c0bbfa2d6e9f7652d3d06c5e94` |
| `lean/OAI/Probability/DilutedSpin/Model.lean` | `8b117a82b00b1a4a1dcc472abbfb0bbe3a7494f0` | `a4033c0171127121913c8509f298229ed30ea7dd7873a64666dbf2255ca49032` |
| `lean/OAI/Probability/DilutedSpin/ScheduledTopology.lean` | `1886833e223171fd65804b2d269f79033085231a` | `defa111ea7182eb9d074c301779f05d79ceec5ed1c9bde575c21a959449358b0` |
| `lean/OAI/Probability/InvariantIsing/Unconditional.lean` | `622c6a6e32bbce7cf44f6851fe8fb63db56fb9b6` | `a4681569592c28aef415ec99036798cc9daf936f2eb9e80eb6fc6293a6791935` |
| `lean/OAI/Probability/SpanningForest/Definitions.lean` | `19094d6bd8774445ca9b5628254c63081121bce7` | `ebffdf1b9151cb6dddcdd14061f775d55f0e15a76f837732e8932d5193f214a9` |
| `lean/OAI/Probability/SpanningForest/Factor.lean` | `cb6232c347c97b08845509a8178154c5c43f75f0` | `63304e8b198792334b23644dfd41fc16b89ea3ad9f832a1a7e24227545ed0ba6` |
| `lean/OAI/Probability/StrongRayleigh/Main.lean` | `d73577f99c8bd47866f36b30f048e2ee0e3a08ab` | `8476097aa9792736d7d49a403d1d5cdd676d4bdf896927cd8b466fa5d7c397d0` |
| `lean/OAI/Probability/UnimodularPercolation/Cayley/Nonuniqueness.lean` | `99c371f779011b7cb479618654a59faa23703416` | `a76059d5d833c1604faefe5d4f4993cbe2b7a1be95fa9e78feffa3b57e3c00b7` |
| `lean/OAI/Probability/UnimodularPercolation/CayleyMain.lean` | `34cfe7ea4cb1088aee1a90c9b89f5bcb20663512` | `d0bd720d688687357d685b21ed9d9d01b73b5c7bba891387601f9a490fa3814e` |
| `lean/OAI/Probability/UnimodularPercolation/Graph/Basic.lean` | `179886547fde03a342c523531703285ccd697f5b` | `607cabd1497aab5a84c45d23dd25ee103ee8c954874a7036a56abe2477395850` |
| `lean/OAI/RingTheory/Multiplicity/DuttaData.lean` | `9f20265f345b490bbcdc7c75939dec10f78a7c74` | `7e59b5287765fb03beb4f66772f764583c91a2394e5dea80daf9dbc139dee0f0` |
| `lean/OAI/RingTheory/Multiplicity/DuttaDomain.lean` | `14c3bad9cc37562bdfd7abb149365d58bae89a1e` | `e355b16d488cd984519445170d4dd574fc98ca2f28dcab52a746c4764ed4753f` |
| `lean/OAI/RingTheory/Multiplicity/Main.lean` | `acefb1a43530ae675a2c2e7b2956dc6479329dd4` | `3c10ffed9e8b2bfdcf8b4d841c5aa7434961521bee6abf5325d7848421da3ec3` |
| `lean/docs/187.md` | `b377da7e6be6705d5a7c8863b42d389f1eeecc58` | `4faf4c5d8fb5957cbe0b2c0b4728d99acefee79b05180e61354298fe9c8a3782` |
| `lean/docs/188.md` | `6248f894d584d7acb2c07fd8e6856fef5663fa33` | `358522408d1f04e0df83dad8d575a7d5a013f44716aec109a6744302fd02892d` |
| `lean/docs/189.md` | `5207b2ad41a9539b6725aff03cb19cf454fa3c31` | `89e8630c852f0408b0e0ad7be597e284d9a8936b1f4d3b398082fcfc3d9d219d` |
| `lean/docs/191.md` | `a5283c33fc583d652323a427f75c7b6594de0076` | `e2250c3010963320569247febbc795f9412f06a90d1fc6a408abb2ba93dcf721` |
| `lean/docs/192.md` | `718b9748bb6f6e69b7e6d1690d890ad681a238c2` | `2541e439837779913e446e3584cdf4c2454b4734d3e83dccf775497efccf26cf` |
| `lean/docs/194.md` | `f5bf94172539d9dee7d9534e8d256ad8d65383b6` | `9d92190a28df7e9d9daf0a822cdea6cf4d7aa74f7d0f5991d5bc6213ff58fcbe` |
| `lean/docs/214.md` | `e854fc6ca5cac140a538cae03a3a632ceb5717c3` | `da93a0ed83eb2815e89c0993091833c7769f05f18dd60486a2ea306d8b8bca87` |
| `lean/docs/221.md` | `860fb28fe29f84d0f802c55fc979d9c92732c8a1` | `e814a7bb867d610dde4e7d6061365e4c302be5d4e06ff63d00a9a39c6954c5f9` |
| `lean/docs/231.md` | `5b54db53d629492e0735e554240053be59a50380` | `845749e5c67607039ce5a266a849a1d5c239ca34f063f37aad0787c6eec360c1` |
| `lean/docs/234.md` | `2c80bbb0991833ad4235580f9adb56676ad7a05d` | `1e483bc7d54fd2d118f1c072974ba97a4c16eb3c51d609f6b65dfb9fd8d53ae5` |
| `lean/docs/245.md` | `aa178b65d140bba1898a8c462b18bbe0ce1e4fa4` | `d05302b4c350e522680f61473d849ae2eae567d20a73da624948f533fee813f6` |
| `lean/docs/246.md` | `bef79858e71e71da41bed7429271edd013567224` | `db0e0226d99cd432d833eaccb72bd40b418c49aa6204468ae68edd98e0d81d6a` |
| `lean/docs/255.md` | `0805f2aa9a0cf941ee415229a36bf6a0746a9fdb` | `5fcbeb4b25ddfd1836672dd44a55275ad0e03418a18fae4ea5b662f52c7c6049` |
| `lean/docs/287.md` | `f88043225c5eafde7df79a32c5272f5cb14c44dc` | `ca07a1fdca2d809111fd375ed2207bfdbd52976a12b26b167b3ba766b2f11221` |
| `lean/docs/288.md` | `4f53f8d88aee49fb6220f300b09a9754df5f5045` | `4090a2ae062ffc80424155a77db140dfda599e439c6ff7031d7360c3c9bf432c` |
| `lean/docs/303.md` | `7049784005b725f96532c0c0c471a270ec519b06` | `b1a634832543c8a542429a4765e4a2a9f39b40de96e04e1dd922b9547b58b3ae` |
| `lean/docs/323.md` | `06f548683b6ca3b1865b4618e3abbb517c25d007` | `25cc6d32d52d42acd9c8e1aa6e4817abfedfee737f839695d682a2c1778eb4e9` |
| `lean/docs/369.md` | `303e026dc76b6d793b2b441e8bbc2ad3d88f0af7` | `3a79656f6ff91a6f687969cc79e40171531596880e16b2c6f4ac0b889e5ed3aa` |
| `preprints/A-Modulus-Proof-of-Cannons-Conjecture-September-23-2026/build/main.tex` | `58bb81a34624fe3e386aa907e3852ba8cf471928` | `4f0168d2709b36f01c838d9275d761d3410e66baa4effaa59f5415661dafafbd` |
| `preprints/A-dimension-free-logarithmic-Sobolev-inequality-for-subgaussian-log-concave-measures-September-23-2026/build/sections/01-introduction.tex` | `17e26d7f6710d986241c1d65d4daae1b6caff506` | `6b737533c3be85eed78ccee2cc3503eb812ac746cac2a55147cb5d4f0b4324f4` |
| `preprints/A-power-improvement-in-the-Heilbronn-triangle-lower-bound-September-25-2026/build/sections/01-introduction.tex` | `38bf195a8b87615c4fe85818ddf5cbc62bed4bcc` | `d1441934fee324ecb09e9ddfaecbdf8d28c082976b4a6b8cf9dec33ad70115fe` |
| `preprints/A-power-improvement-in-the-Heilbronn-triangle-lower-bound-September-25-2026/build/sections/06-sampling.tex` | `6542ada7630b4fdfaef1430b3c8c5ed6c70e5610` | `b8e37c2974f2d25c91208c5a45d6e6e85473bdc4176c430448a7b6c8aa715fe7` |
| `preprints/All-temperature-pressure-for-orthogonally-invariant-Ising-spin-glasses-September-25-2026/build/20-field.tex` | `d514a1bd7172b8c0691585d04a1dbe604941e22d` | `99986e8632baee259f03da57f7c4f96b72814a9e5a7bbefd1a1aeb8630126c31` |
| `preprints/All-temperature-pressure-for-orthogonally-invariant-Ising-spin-glasses-September-25-2026/build/60-general.tex` | `ae77fc09f3f9ff6185d7d2cc606ba3480687c71a` | `bfe25afe1fd4b27b8a34d2f5ddbc6f54b8bb8d794a14d16fbe3c2506a84957b6` |
| `preprints/All-temperature-pressure-for-orthogonally-invariant-Ising-spin-glasses-September-25-2026/build/invariant-sk.tex` | `66b1ef977d9a2fb0fb065d5cd1a721a80b19cf51` | `c5d4dc62abc23768531a259d284a1ced44bf717ca85900ac6a9bd492718bef3e` |
| `preprints/An-isomorphism-of-the-free-group-factors-September-23-2026/build/main.tex` | `ba36d73d27a98999b95c9331c6d97b3cfa9b464c` | `5671be265cb2b1b1acbd0e36c10fde90660a812a15efc3d00fa5bd743927027b` |
| `preprints/An-isomorphism-of-the-free-group-factors-September-23-2026/build/sections/amplification.tex` | `06d4b16b4dfd4087aad651bb484f3d13bd34e68a` | `9f7e3874bfcc39603995879b7b38cd3a894108b66f98e25803214b0ddf38cb40` |
| `preprints/Cycle-clique-Ramsey-numbers-September-25-2026/build/sections/01-introduction.tex` | `1ef9b8a5a4505556842a5e21a05f4779e2fbd924` | `388a0ab5c80170203e839fbf27f40fb7198f55a15e3325262ce3d9115bfa3bff` |
| `preprints/Cycle-clique-Ramsey-numbers-September-25-2026/build/sections/03-clique-layers.tex` | `988e93891e00b5d9098b779c53a2b6abdf88e6d3` | `40eb4cef97dd798ea9e5227b2a9e62381e9c8f8d64f568795e169d3fe50f5ae6` |
| `preprints/Cycle-clique-Ramsey-numbers-September-25-2026/build/sections/06-paths.tex` | `0c2a1951f7265e66dfb2d29e55c0bc735c598baa` | `0140c6be4378c2630a4efe7c6746ef9f2c001e59186e35c528ba39993403a011` |
| `preprints/Cyclic-Length-and-Chromatic-Fixed-Point-Loss-September-24-2026/build/sections/01-introduction.tex` | `cb2ae4e2f83da44f5cf0cc4310e460d3240c2a6d` | `8894c87e5a4f5ff766f3335a026104a3ecf6f8504d9c7fc0626a6188ceb6da82` |
| `preprints/Cyclic-Length-and-Chromatic-Fixed-Point-Loss-September-24-2026/build/sections/03-characters.tex` | `28171b74c5d4016c6fc0f117695ce02dda806aa8` | `1f208f61d16154165aedd992f38783194a10d1534745a54815eebbe99f1246dc` |
| `preprints/Cyclic-Length-and-Chromatic-Fixed-Point-Loss-September-24-2026/build/sections/04-congruences.tex` | `26e3a3e53a0f76e0206bf1aafc609b1ea5b2e95e` | `8974d5ad885c2cc655774754e7216c8510a1fb83e704417b2cc2e03f5d7b23cd` |
| `preprints/Existential-universal-real-sentences-in-the-counting-hierarchy-October-4-2026/build/sections/01-introduction.tex` | `edee85cad2a3be7dbc568a34363aea9b72bd855a` | `a9b82e41ba040e7d6caad05b48c1387b756f6c83089c60d83e645ce937ceab24` |
| `preprints/Existential-universal-real-sentences-in-the-counting-hierarchy-October-4-2026/build/sections/02-counting.tex` | `e07f77d923a0182cadc07b26bca94b0472575525` | `ff6d15c26433a1f5682d3dbb917e4357458e81bc465dfc76977cfdadf9b96919` |
| `preprints/Existential-universal-real-sentences-in-the-counting-hierarchy-October-4-2026/build/sections/05-existential.tex` | `5725d77ce150671a1d29751608ff7b3c58e70162` | `2c24a81c06982f281ccd259347077c214d0db706481ed3f808e97a1f7a54b524` |
| `preprints/Irrational-cubic-fourfolds-with-geometric-K3-categories-September-24-2026/build/sections/introduction.tex` | `39cdf5fea30e3e7322827dda9a4a681ec62d1b1b` | `1557a8153ef1392d6496c432f4d7258bf3c2ed1b39181b84111928eabfa52078` |
| `preprints/Kadisons-similarity-theorem-through-uniform-derivation-estimates-September-23-2026/build/sections/introduction.tex` | `43e7f0173b04308ecb1c03a8acf436bf5d565c5b` | `9d4ab6acd8c51f6dd0562ba68b9085d64d6581a26a907395d59e910e518c8287` |
| `preprints/Lechs-multiplicity-conjecture-September-23-2026/build/main.tex` | `a40c47113da99d5837254d9fc863eda3a0a79b9a` | `f882962460b162e23d3a00dd6485dfe602c09a593256b2e761256aecd8c05487` |
| `preprints/Lechs-multiplicity-conjecture-September-23-2026/build/sections/charp.tex` | `80632e458e4d477a38fa3377c33e2e055ad890b4` | `78b5c0e8eddef5f8360c80ba957dfd4d9c5ce858fe844cb20f5cef4e78accdbd` |
| `preprints/Nonuniqueness-of-percolation-on-nonamenable-quasi-transitive-graphs-September-24-2026/build/sections/introduction.tex` | `2cccdfdf4c1a734298b13d8f7aa30a9bfe583626` | `b18975526174ba8a3a483897a7a04e8fd2ad25c3beddb86f4fbdbff07375f325` |
| `preprints/Purely-Cosmetic-Surgery-on-Knots-in-the-Three-Sphere-September-23-2026/build/sections/01-introduction.tex` | `1532762a8ea19a6373361a5095f6e2b70a288356` | `eb6af63a312a4e5af0a332157dad6059abb21ed766d9fab079b65f5112c8a598` |
| `preprints/Purely-Cosmetic-Surgery-on-Knots-in-the-Three-Sphere-September-23-2026/build/sections/02-ordinary.tex` | `4df522ed157a2a99e34acef95cba12863e3c93ec` | `ca8a96f58827a5ec9663e34f646835287d2126cc24c59b0b146cf1b2a87dc957` |
| `preprints/Relative-independence-of-the-separable-quotient-problem-September-23-2026/build/sections/branches.tex` | `77e67d2f07c73fda3a585cb77d79d612e529e2e4` | `56080b798de7b46a40aea97736b66ccff14d7451535af5e932c3e8e447ead176` |
| `preprints/Relative-independence-of-the-separable-quotient-problem-September-23-2026/build/sections/introduction.tex` | `2e6504cbbdc06113a63b022d01a08e1b1bd61238` | `743da2df4441eedf37c05a5f59873c654573860b4b549a5730d3b2be26e61825` |
| `preprints/Snaky-in-21-Maker-moves-September-25-2026/build/introduction.tex` | `fcc3c444e15c00c347024e254c188157d3951ea3` | `56e35be69cac7fd8905f9bef385f770f20c90394676bfb7c960fad28525d6403` |
| `preprints/Snaky-in-21-Maker-moves-September-25-2026/build/route35.tex` | `2bdf5a15a99e207dbf0b5ecbb2bb459690006447` | `43c66f69d1a35b519878543d0551b9930a0ba7ff613b4de598913e8456baf5b3` |
| `preprints/Snaky-in-21-Maker-moves-September-25-2026/build/strategy.tex` | `eff596ebb123294ceebf84a718931053923ff170` | `6499d0bc16bddacf0f778a232aaf1bd8d9a54533375b9d95f384ff511b4864bc` |
| `preprints/Strict-hot-spots-and-absence-of-interior-critical-points-on-smooth-simply-connected-planar-domains-September-24-2026/build/sections/01-introduction.tex` | `ca7f7f292379a95899f04a1de411eb610d1fe9ab` | `15461d58f1bc1b0e6cc0367542a42e712e9dec6779132a291dfa69c8183afc91` |
| `preprints/Strict-hot-spots-and-absence-of-interior-critical-points-on-smooth-simply-connected-planar-domains-September-24-2026/build/sections/05-reciprocal-kernels.tex` | `bcb125482dbfe6874ffe4582625c01ea66571ca9` | `3bd38fa245f3a112d2107d9de5475045ed6834ee209f0bbf58fb30ebe9fde716` |
| `preprints/The-Generalized-Mukai-Conjecture-September-24-2026/build/sections/equality.tex` | `e32c5b51fc8a1d56a25a7c04346d1f89235d5211` | `56da3318a69b696159b7ec0a6b72ffed8542763e55ed9d9b9fc24f228bddde1d` |
| `preprints/The-Generalized-Mukai-Conjecture-September-24-2026/build/sections/introduction.tex` | `a9727ab6a87c611059a1d2b4c200cee3c372d2e1` | `320c14720eeab455241d6a297b137355aa2914dcacb511d8260a8e71ece2c0bd` |
| `preprints/The-Mezard-Parisi-formula-for-diluted-spin-glasses-September-23-2026/build/sections/comparison.tex` | `da7008a09ea4367bb1d83d83e1700b55cea2200f` | `fbcead06e0ef4b321235b7dd564d2b0f0875a789d509fc6323b0a7760f62dadc` |
| `preprints/The-Mezard-Parisi-formula-for-diluted-spin-glasses-September-23-2026/build/sections/consequences.tex` | `98cc180ab890f35a60fb197bb23c14d73d776b61` | `5d748c946825267ff2b909d7e049ed2d2bf89a5794de1937ba81ea163937cc62` |
| `preprints/The-Mezard-Parisi-formula-for-diluted-spin-glasses-September-23-2026/build/sections/model.tex` | `a0d5325a387006b0aa5932904550c626b168593b` | `8794914e5e7dbe802de6ee006c5e398bdae2790be27898054e5ac4c20ec18487` |
| `preprints/The-Sharp-Terminal-Leave-in-Random-Triangle-Removal-September-25-2026/build/introduction.tex` | `65f728f7599aeb6ed061d6618e06ccfd4dec85d8` | `20c38225ddad95148117481b1992b3df583ea517709e23584b7860b0afcc0351` |
| `preprints/The-free-uniform-spanning-forest-is-a-factor-of-IID-September-25-2026/build/sections/introduction.tex` | `0f60f590e1f85fdec5bb66a40b615295e48a3073` | `dad6116c16a38c646f88a315e46faf5ee0c2df84d84830af9b7c3c7a5bf88e3a` |
| `preprints/Unbounded-Violations-of-the-Square-Root-Degree-Bound-September-26-2026/build/sections/00-introduction.tex` | `feeeb98c5b4259df67dc48a3d69837452f0ca5ee` | `c1af2a21b1c43449234a2e525cfd77c6580681a7a7386356f9cf0e7036b703c3` |
| `preprints/Unbounded-Violations-of-the-Square-Root-Degree-Bound-September-26-2026/build/sections/04-mean-cost.tex` | `f70bbc4e83670d2f4ce3fb8b71cff3fec4453db0` | `0476277015aef0f1d74b4e79de49b452888f142d8ffc072df8ee1467b4700fbe` |
| `preprints/Weak-and-strong-normalization-in-pure-type-systems-September-25-2026/build/sections/introduction.tex` | `fc79739feccc956131ff449baa53e0274ef49559` | `702b7d25ed32919dc78425670e6321d4fd2c322f82ea31a4c8078bc5c87fcfaa` |
| `preprints/Weak-pure-infiniteness-and-O-infinity-absorption-September-25-2026/build/introduction.tex` | `ca1ba2384c7a5424e15f36521914844db33bb2cc` | `a18ea7dd99223acc7b145c2198cd98a344fbcde27b0efbf7f513d5665dc54b6e` |
| `preprints/quasi-isometric-recognition-of-virtually-polycyclic-groups-September-24-2026/build/introduction.tex` | `44e4ca125a5a05f42c97bc3232d532464af5ebcc` | `d3cd4362600f938642049fc493975021fb95f6d4f8a1eca480fe7161c470dfc8` |

## Disposition and cumulative coverage

{'UNFORMALIZED': 6, 'FULL_SEMANTIC_MATCH_PROVED': 3, 'PROPOSITION_LEVEL_ALIGNMENT': 12, 'ASSUMPTION_GAP': 3}. Cumulative after protected admission: 134/372 (45 full,54 aligned,16 gaps,19 no mapped); 238 remaining including separate legacy 342. No fresh compiler replay, proof certification, or campaign-wide theorem validation.
