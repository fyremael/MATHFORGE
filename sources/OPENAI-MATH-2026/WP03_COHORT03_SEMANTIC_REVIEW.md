# WP03 cohort 03: eight source-semantic family reviews

Owner [MATHFORGE #332](https://github.com/grandchallenge/MATHFORGE/issues/332). Source `openai/math@1581d4cbdd69a0faf34b2089614fe2a814316a6a`, tree `45074722c918576d65b4c8be9686c76f508ba696`; protected evidence baseline `0c567e1072cdb44fc1b2c32f65de7574b1c1f3c4`. Scope is statement/model correspondence, not independent proof reconstruction or certification.

Selection: exclude pilot 001–012, cohort02 013/017/091/233 and legacy 342. From WP02 high repaired risk, sort by current manuscript count then family ID and take first two: 341/232. Explicit high-impact nominations 021/028 (uniform sieve and Gaussian moat). Of remaining single-manuscript families with numbered scope doc but no manifest source join take lowest two IDs 023/024. From remaining single-manuscript families with scope doc and manifest source join (62 eligible), rank by SHA256 of `1581d4cbdd69a0faf34b2089614fe2a814316a6a:WP03-C03:<family_id>` and take first two 027/073. This stratified, conditional baseline is reproducible, not a random sample of the full corpus. Eight distinct families, ten current manuscript entries, four older repaired editions; six numbered docs, nine relevant Comparator configs and fourteen named target entries. Four joins to WP01 200-entry registry. Unindexed formalization is not absence of formalization. See exact source inventory below.

## 021 — Jacobsthal bound

`FULL_SEMANTIC_MATCH_PROVED` (principal strengthened theorem and weaker quadratic). Sep 25 intro thm:main defines j(n) as least positive interval length, h(k) supremum over positive n with at most k distinct prime factors; one C>0 for all k>=1 gives C k²/(log log(3k))². Actual OAI.Erdos970.Erdos970Final.erdos_970_iterated_log and erdos_970_quadratic via Main imports Conclusions.IteratedLogBound and QuadraticBound, using Model.IsJacobsthalBound and IteratedLogModel. Signed translation a, exists natural i<m, natAbs(a+i) coprime n; primeFactors.card<=k. Bridge: gcd of signed integer with positive n equals gcd of its absolute value. Interval [a,a+m) consists exactly of those offsets. For each n, j(n) exists (a full block of n integers includes a residue 1 mod n, including n=1). Interval survival property upward closed in m; hence IsJacobsthalBound iff all j(n)<=m. Under finite real upper bound on h(k), the nonempty set of positive integer j(n) is finite and attains its maximum, so take that integer as m; conversely existence of m gives supremum bound. log log(3k)>0 for k>=1, increasing, so strengthened bound implies quadratic with changed absolute C. No shift-by-one error. Witness n=2: j=2, interval starting at 0 of length 1 fails. Restricting n to first k primes would change scope. WP01 index47 accepts quadratic only; strengthened target not joined, and internal survivor proof not adjudicated here.

## 023 — Patterson cubic first moment

`FULL_SEMANTIC_MATCH_PROVED` for three selected principal asymptotic statements, not analytic proof. Sep25 paper.tex thm:main and sections/angular.tex thm:angular. Actual OAI.CubicFirstMoment.patterson_firstMoment, patterson_angularComparison, patterson_angularCancellation in CubicMoment/Theta/CubicThetaMains import CubicThetaPrimeComparison. Definitions are in CubicGram/Definitions.lean, not a similarly named CubicMoment file. Same omega=e^(2pi i/3), O=Z[omega], N=|z|², primary congruent 1 mod 3, prime element, normalized cubic residue Gauss sum, trace additive phase, c* and fixed integer angular mode. Bridge: omega²+omega+1=0 implies algebra adjoin has exactly elements a+b omega, and N=a²-ab+b² is natural. Multiplication by p is a rank-two integer matrix of determinant N(p), hence quotient cardinal N(p); prime p makes quotient a finite field. Primary p is coprime to 3, so omega mod p is a nontrivial cube root (if omega=1 then 3=0). The three roots are distinct, hence 3 divides N(p)-1, and Euler exponent selects the unique root for each unit. Nonunits give 0 as in paper. Changing representative v to v+p t changes trace by t+conj(t)=2a-b in Z, so additive phase unchanged and multiplicative character unchanged modulo p. Thus arbitrary chosen representative is harmless. Norm cutoff bounds both lattice coordinates, so finite support makes tsum the finite manuscript sum. Complex little-o of positive real X^(5/6)/log X is exactly the complex asymptotic error. theta uses integer power of unit complex phase; no uniformity in varying ell. Positive witness: primary rational prime -2 has norm 4, quotient F4, all three nonzero elements distinct cube roots; nontrivial character is not ordinary real sign. Removing inert primes or identifying conjugate split primes changes summation domain; cannot replace all prime elements by split rational primes counted once. No named WP01 registry binding for three declarations. No independent analytic verification.

## 024 — Totient asymptotic and least preimages

`PROPOSITION_LEVEL_ALIGNMENT` for complete main and weighted asymptotic; exact elementary zero-alternative model bridge. Sep25 build/source/statements.tex thm:main/companion. Actual Basic.lean, UnconditionalMain imports FordInputs and PPTFixedBandLimit; companion_zero_case in Companion.lean imported through Main. Same distinct-value count V, positive preimage minimizer ell, renewal sequence a_j, root rho, lambda/gamma, g recurrence, B, m, theta, G, finite tail data (unused coordinates set to 1), witness inequalities, positive cofactor, maxD, inclusion-exclusion and limitUnder; same fk and strict lower/weak upper count. Verify the actual main signature includes uniform convergence on [0,1), positive lower/finite upper A, ratio limit, fixed c>0 regular variation. For fixed k>=1 same weighted normalized error, positive alternative, and identically zero alternative; k=1,2 positive. Coefficient_nonnegative asserts all natural H, stronger than paper's sufficiently large H scope; not a missing hypothesis in main. Elementary bridge: positive integers v<=x exactly Icc 1 floor x for x>0, Nat.find the least positive preimage; v=1 counted once, v=0 never. For sufficiently large x truncated natural floor equals integer floor since psi(B) eventually positive. For H large P>=0 and P<H, Fin H padding is bijection with tail coordinates P..H-1. Given rho in (0,1), bounded alpha_s and witness bands bound finitely many primes and cofactor; outer d and inner subset support are finite so finsum is ordinary finite inclusion-exclusion, and h=H+n reindexes the infinite exponent series. Renewal root unique by strict increasing positive series, and convergence fixes limUnder. Need complete formalized root/scale positivity, uniform tail-series and coefficient interpretation bridges across all definitions before stronger full-main disposition. Exact zero branch: if ell(v)<=kv for every totient, v<=x implies ell(v)<=kx, contrary to strict lower threshold, so N=0; fk(ell(d)/d)=0 for all d, each finite witness term zero, hence A=0. Actual Companion proves this with same premises. Hostile witness phi(1)=phi(2)=1 so counting preimages is not counting values; no seed means exact zero, not a ratio to a zero coefficient. Fixed c regular variation does not imply phase function regularity. No joined WP01 target among these five names.

## 027 — Integral points on curve character varieties

`ASSUMPTION_GAP` (also conclusion/scope gap). Sep25 introduction thm:main: for each smooth connected complex algebraic curve, rank r>=1 and prescribed quasi-unipotent conjugacy classes with eigenvalues in number field K, one finite extension L/K supplies integral points Zariski dense in Y, including every irreducible component. Also prescribed characteristic polynomials and unrestricted variety; explicit field construction in stated cases. Diagrams.tex thm:diagram-density claims density of integral solutions for surface diagrams. Actual OAI.IntegralCharacterVarieties.SurfacePresentation.Diagram.producedMarkedValues_allSeams in Seams/ProducedSolution.lean imports AllSeams and ProducedEquations. Takes proper finite-vertex diagram, maximal adjacent facet rank, positive genus of cut parent, chosen seam and boundary occurrence, puncture data over commutative ring R, existing field-valued solution x over K with Algebra R K. ProducedMarkedSeamEquations unfolds to forall seams s, SameFramedFlag of left and right evaluated expressions in produced diagram. This is compatibility of constructed assignment; neither integral-valued lift, finite number-field extension, existence for arbitrary components, nor density appears. Positive witness: checking every seam is a necessary compatibility condition. Falsifying implication: a single rational point on A^1 satisfies every vacuous compatibility equation but is not Zariski dense; field solution existence alone does not force any integral point (2x=1 over Z). Logical scope counterexamples, not counterexamples to source theorem. WP01 index74 accepts supporting declaration only. Need global integral-density/extension/model bridge.

## 028 — Gaussian moat

`FULL_SEMANTIC_MATCH_PROVED` for principal uniform graph and walk theorem. Sep26 main.tex thm:main identifies Gaussian primes as irreducibles in Z[i], including associates and axes, edge between distinct vertices at Euclidean distance <=D; one B_D for all components. Actual GaussianMoat/Main.lean imports SieveSmoothing; fullMain proves MainEndpoint and UniformEndpoint via endpoints_of_finiteSieve finiteSieveEndpoint_proved. Model.lean defines identical subtype, graph, reachable component, finite cardinal bound and injective finite walks. Bridge: coordinate embedding a+bi into C preserves equality and Euclidean distance. Reachability is exactly same connected component; ncard with explicit Finite guard is actual cardinal, not infinite-set default. Injective finite walk lies in one component, hence number of terms <=B_D. Infinite injective walk would restrict to B_D+1 terms, impossible. Uniform component bound itself present in both. D<1 gives singleton components. Hostile witness: disjoint finite paths of all lengths have no infinite injective path but lack uniform component bound, so MainEndpoint alone would not suffice. Selected statement includes uniform bound, no effectivity. WP01 index60 accepted exact fullMain. No independent validation of sieve obstruction or entropy argument.

## 073 — Falconer distances

`FULL_SEMANTIC_MATCH_PROVED` for all-dimensional principal theorem and planar specialization. Sep23 introduction thm:main: for integer d>=2 and compact E subset R^d, dim_H E>d/2 implies positive one-dimensional Lebesgue measure of Euclidean distances. Actual OAI.Falconer.falconer_distance_conjecture in Campaign123PlanarFurstenbergProof.lean imports OriginalBlockIncidence, OriginalWeakCosts, OneInputMain; invokes mainTarget_of_planar_furstenberg publishedPlanarFurstenberg_proved. Actual PlanarFalconer.mainTarget_proved in Main.lean invokes manuscript_main, imported normalized-root and shell modules; Model defines plane and distance set. Coordinate isometry R^d -> EuclideanSpace R (Fin d) preserves compactness and Hausdorff dimension since ball-cover diameters preserved in both directions. Distance set continuous image of compact E×E, hence compact and measurable. ENNReal dimension d/2 equals real finite threshold; positive ENNReal volume iff ordinary positive length (bounded compact set has finite measure). For d=2 threshold exactly 1, planar theorem specialization, not proof of all dimensions. Witness closed unit cube has distance interval [0,sqrt d] and dimension d. Hostile witness singleton has measure-zero distance set; Hausdorff dimension 1 alone not equivalent to positive measure. Strict threshold and compactness retained; no endpoint claim or extra regularity. WP01 index113 accepts planar only; all-dimensional target not joined. No proof-body adjudication.

## 232 — Triangular-lattice Lipschitz height limits

`ASSUMPTION_GAP` (scope/partial formalization). Three October6 manuscripts, all three main statements literally unchanged from September25. Weighted integer model: fixed x in [1/sqrt2,1], sigma(x)>0 independent of domain/inside approximation, normalized field converges in distributions to Dirichlet GFF, with joint test vectors and mixed moments. Two-arc uniform odd-height model: smooth simply connected bounded D with marked boundary approximation, limiting harmonic mean plus sigma GFF, expectations converge, centered field and mixed moments. Real uniform height model: universal A,sigma,lambda, lambda<=1/2, sign-pinned real Lipschitz law, SLE4 interface and centered GFF marginal limits (no joint law asserted by display), sigma²=1/(v A), lambda²=pi/(8v A), v=2/sqrt3; limiting mean lambda times harmonic measure difference. Integer and real Lebesgue laws distinct.

Actual unindexed OAI.TriangularSurface.Lattice.triangular_finite_model_well_defined in Analysis/Lipschitz/TriangularLattice.lean imports Mathlib; finite vertices, graph anchoring to pin, lambda in (0,1/2]. Proves compactness, zero in interior in free coordinates, positive finite volume, probability law, almost-sure body membership and nonzero free heights. FiniteModel.restore/body/law exactly describe real model free-coordinate normalized Lebesgue restriction (fixed-fixed edges retained; zero free assignment strict on free edges; anchor path bounds height). No SLE/GFF convergence, scaling parameter, tangent-flux coefficient or harmonic-measure limit. Actual supporting declaration despite absent numbered scope doc and source join. Similar DiscreteLipschitzFree Comparator concerns Lipschitz-free Banach spaces, not probability law; exclude from nine configs and fourteen target counts. Positive witness: anchored path graph bounds height, zero free height hyperplanes have probability zero. Falsifying inference: compactly supported probability laws alternating between distinct point masses all have finite normalization but do not converge. Logical witness, not counterexample to lattice convergence.

Reconcile protected WP02 weighted annulus and two-arc dependency records: revised two-arc uses weighted annulus theorem at x=1, not weighted field convergence; new local double-circuit and loop estimate statements, previous main unchanged. Weighted annulus fixes x and ratio a>1, n>=3/(a-1), boundary B=- and W free with no boundary Y cells; not uniform over arbitrary conditioned cuts. Real model main remains unchanged despite repair flag. No corresponding main scaling declaration found by targeted search; not exhaustive absence. Exact remaining gap continuum law and interfaces, not normalization. No technical WP01 binding for unindexed finite model.

## 341 — Hypersymplectic deformation

`UNFORMALIZED` within inspected mapping scope; existence of equivalent unindexed theorem unresolved. Oct7 intro thm:main starts closed connected oriented smooth four-manifold, positive hypersymplectic triple with intersection matrix identity; smooth deformation through hypersymplectic structures fixes each de Rham class, endpoint omega_i wedge omega_j=2 delta_ij mu_1 for positive volume form, parallel/self-dual for hyperkahler metric. Separate corollaries individual Kahler realizations for each nonzero combination and smooth type K3 or T4. Integrating diagonal gives integral mu_1=1/2, consistent with normalization. Repaired main unchanged; WP02 prescribed-class record and current intro replace general cone-comparison citation by definite-pair b^+=3 class-separator criterion: H orthogonal to [A],[C], same positive component as known U and pairs positively with every irreducible closed J-curve. Explicit proof dependency restriction, not new main hypothesis. Individual Kahler realization does not give simultaneous triple transport or fixed-class smooth path: separately chosen compatible metrics need not agree. No numbered doc, mapped source entry or named hypersymplectic/hyperkahler target found in targeted searches. Do not equate F342 legacy evidence with this family. Named proof criterion remains to be validated separately.

## Evidence joins and reproduction

Four existing exact WP01 entries are explicitly accepted, exit zero: index47 quadratic Jacobsthal run41130386486 artifact13017048254 ledger blob9fbc810a08d9c6c0de398ead26364fbbc1c5a6b9; index60 Gaussian moat run41201413774 artifact13042498809 blobc5b7983e5b8ad599c726235b9e0afeaca87a23b4; index74 seam compatibility run41270864177 artifact13071021721 blob3beac78230640ba762afb617cebe9e26da3440ad; index113 planar Falconer run41490940862 artifact13165873873 blob3146bdb82a21fa7992787126517fedc77be33092. No other selected declaration is joined to this 200-entry registry. Technical success does not extend to unselected propositions. No fresh compilation.

Reproduce against immutable Git objects with `git show REV:PATH` and `git rev-parse REV:PATH`, exact revision above; selection uses protected SOURCE_CROSSWALK_LEDGER.json, MANUSCRIPT_INDEX.json, WP02_CANONICAL_3_14_13_RISK_REGISTER.json and numbered lean/docs directory. For repair comparison extract exact theorem environments labeled thm:main from old/current paths. F341 two corollary texts also identical. F232 finite-model declaration discovered by targeted `git ls-tree -r --name-only REV lean/OAI` path search, then direct read; named absence search `git grep -inE '^ *(theorem|lemma|def) .*(hypersymplectic|hyperkahler|hyperKahler|GFF.*[Ll]imit|[Ll]imit.*GFF|SLE4)' REV -- lean/OAI` is bounded, not exhaustive. WP02 repair files below identify exact changed dependencies. Same-system internal critic appropriate, not externally independent review. Claims are bounded to source statements, not correctness of long proofs. 4 full principal statement bridges, 1 proposition-level alignment, 2 partial/conclusion gaps, 1 negative mapped result. No MATHCERT certification or successor launch. CHAD evidence captures 31692d810ca547a5a5f1af9937dca60e, b2ba472a3e8441dbb1705d1a6af8c737, f29e189877e541d78ec2d5a88ff2a6ab, 26ff476499b149a7ba5f8d5f72c6616e, a20658ef70bb49dfbca71d4d82548515, 22ecd62eb8df4a37a3da3c308af71830, 7a0edbda2d8b46e29a2571f6b6bc4bdf, bb0ea95358ac4adb8c364f676912f91c, f2b09702bbf44ce596d1e7867f84ab58, 7d9fc75c424f45c59e930f22666c92ca. These OS-account-only captures are not independent identity attestations. Oversized write rejected and recovered by bounded staged writes.

Protected input file Git blobs:

- `9fbc810a08d9c6c0de398ead26364fbbc1c5a6b9` CORPUS_046_048_COMPARATOR_RECEIPT_LEDGER.json
- `c5b7983e5b8ad599c726235b9e0afeaca87a23b4` CORPUS_059_061_COMPARATOR_RECEIPT_LEDGER.json
- `3beac78230640ba762afb617cebe9e26da3440ad` CORPUS_074_076_077_COMPARATOR_RECEIPT_LEDGER.json
- `3146bdb82a21fa7992787126517fedc77be33092` CORPUS_113_114_115_COMPARATOR_RECEIPT_LEDGER.json
- `5fc50adc9430a91f22f1c3913bdfec62fe75acda` FORMALIZATION_CROSSWALK.json
- `7a0b00eb9bfdeb59b157a98ee6522fc685580152` MANUSCRIPT_INDEX.json
- `0a5d408bb9642968e4b7a4d70589c4f2011eac25` SOURCE_CROSSWALK_LEDGER.json
- `2766fa809aeb297c4f11dda8f90c4e5ebdc6050f` WP01_COMPARATOR_200_PROTECTED_RECEIPT_INDEX.json
- `2d43ab80ca9d6a4395566d38f0afd5a464e4395e` WP02_CANONICAL_3_14_13_RISK_REGISTER.json
- `c4fab7d29b89f8a1b265718ea2992518d89b2547` WP02_REPAIR_232_TWO_ARC_X1_WEIGHTED_ANNULUS_DEPENDENCY.json
- `9aebfef08f9fbc38e22d1630afe7cc1102dfa951` WP02_REPAIR_232_WEIGHTED_LIPSCHITZ_OCT6_ANNULUS_SOURCE_DELTA.json
- `b643192a358c0d050c21c81e16fe9cd254e036bc` WP02_REPAIR_341_HYPERSYMPLECTIC_OCT7_PRESCRIBED_CLASS_DELTA.json
- `0914ad02dff93f6b473da2f9d467bfa37cd896cd` WP03_COHORT02_SEMANTIC_REVIEW.md
- `ea81a65dfe5f1fdff205a7d94a110bc9a0d205b7` WP03_PILOT_ADJUDICATION.md

Exact upstream source inventory (including rejected neighboring mapping):

```text
c5b2017c0cdb46e77d2e6560898dbcdfbda90599 lean/ComparatorChallenges/CharacterVarietiesAllSeamsSupport.json
ad7008eda1679969dc541623524d89867461aa92 lean/ComparatorChallenges/CharacterVarietiesAllSeamsSupport.lean
c037204fe079389768f931ebd2542fe42adff452 lean/ComparatorChallenges/FalconerAllDimensions.json
fe48d9e54579aa17007a3c83e639cf63f386ebc7 lean/ComparatorChallenges/FalconerAllDimensions.lean
39c51f64c2203dde1e5277048c83eb9ba5d2b1f8 lean/ComparatorChallenges/GaussianMoat.json
758b2f13cb75832c8a42f850ecdca6a3534da835 lean/ComparatorChallenges/GaussianMoat.lean
54fe1a43894db11e59ee505c3a04361ac0e9a0f3 lean/ComparatorChallenges/Jacobsthal.json
f647dedd8b5c4b9ee24394ee5ebbe9acef1d98d9 lean/ComparatorChallenges/Jacobsthal.lean
b1a407541356714335e8c5c199cd28f6dffe8537 lean/ComparatorChallenges/JacobsthalImproved.json
19d9476651c3265d80c76d56051e957a1a5f2ad0 lean/ComparatorChallenges/JacobsthalImproved.lean
56b93df0b9fa46cea32eff3776124addbce4d87c lean/ComparatorChallenges/PattersonFirstMoment.json
4ff9710eda593d43ff80dce2ab69ec254d015832 lean/ComparatorChallenges/PattersonFirstMoment.lean
f4d121eb9ac0f5dea4afc9fc38825b3463bd80a9 lean/ComparatorChallenges/PlanarFalconer.json
56a7d65c687b851e93055b9776d6623a6e266aac lean/ComparatorChallenges/PlanarFalconer.lean
2322df92270f0bfa55eda8a1544bd765759681b6 lean/ComparatorChallenges/TotientAsymptotic.json
37ec86e3512c5b838ffa9d7c3e94991ac11fb1bb lean/ComparatorChallenges/TotientAsymptotic.lean
704bb1bb7f8f6b8ddc698670f6a8d522cf1c617b lean/ComparatorChallenges/TotientCompanionZero.json
65f3674353abf748b8b42e6f221083b05684037b lean/ComparatorChallenges/TotientCompanionZero.lean
958fd063dc912f19ad430ae5a6ee417696992d85 lean/OAI/AlgebraicGeometry/CharacterVarieties/Seams/ProducedEquations.lean
f2457411ba1ec389cb9762ff72fa1cdb093dc83e lean/OAI/AlgebraicGeometry/CharacterVarieties/Seams/ProducedSolution.lean
384bbdbe644bf7be2a2726f3e19fbb98226be82d lean/OAI/Analysis/Lipschitz/TriangularLattice.lean
348e9879f004b75f18e89b4150fb6ddae43eec1d lean/OAI/MeasureTheory/Falconer/Campaign123PlanarFurstenbergProof.lean
ca925146cb0649ebf03a970a0172004878b76133 lean/OAI/MeasureTheory/Falconer/Main.lean
1060fd3548bcc1efb8e496e4e0ea48da1fdbe713 lean/OAI/MeasureTheory/Falconer/Model.lean
3feca7980c02bcdd300a0ade20cfaa28e1e1b3de lean/OAI/NumberTheory/CubicGram/Definitions.lean
5a832057ecc375e0d58642fc663a8a08784c1b7f lean/OAI/NumberTheory/CubicMoment/Theta/CubicThetaMains.lean
73dd67edbe79d975971db5d996745e3905e15a5c lean/OAI/NumberTheory/GaussianMoat/Main.lean
2d6562d48218e51908c1aa1a155da51acc1caf45 lean/OAI/NumberTheory/GaussianMoat/Model.lean
d7b81c60e98754a66c81e0439bd18711ccb54277 lean/OAI/NumberTheory/Jacobsthal/Conclusions/IteratedLogBound.lean
a765db1627f575ab14d9030a5ed75413b334f120 lean/OAI/NumberTheory/Jacobsthal/Conclusions/IteratedLogModel.lean
2f6dd39a4c039e86b8bb8b0217f060c7b5ef326c lean/OAI/NumberTheory/Jacobsthal/Conclusions/QuadraticBound.lean
1170813dbc662ca0b53af19f0b0924f37f627420 lean/OAI/NumberTheory/Jacobsthal/Main.lean
f855ae990b92fa688d08e03e597df5268822a641 lean/OAI/NumberTheory/Jacobsthal/Model.lean
0f42126906bb0dcdf366dfe87d24272e189da6c2 lean/OAI/NumberTheory/TotientAsymptotic/Basic.lean
c03af5c100b80508e1b815ea0d1d9b9755cb7db4 lean/OAI/NumberTheory/TotientAsymptotic/Companion.lean
2f3f673b65f9bb058cccb8a4a24e50bb619d2696 lean/OAI/NumberTheory/TotientAsymptotic/Main.lean
60225f2c27398c81d0f330b12ff88393cdf63cc5 lean/OAI/NumberTheory/TotientAsymptotic/UnconditionalMain.lean
7d6cd6364d752006f3b7605780f892d9282c231a lean/docs/021.md
4a1fc7738b4915758da296feb987d9638018aa5b lean/docs/023.md
e313b808b590070606dfe934ccae8f1797a52f88 lean/docs/024.md
d5bda5f4da6a52b3727ce86e63ce5a36e40978c5 lean/docs/027.md
d127bda379395e1136f7fe276272b75ea210009c lean/docs/028.md
a359f023f2ab698358d8c0061b0405bdef41bc84 lean/docs/073.md
9fbc0cb6a34f8b13f6973fe5e281a9f3f55b2dae preprints/A-quadratic-bound-for-Jacobsthals-function-September-25-2026/build/sections/introduction.tex
0b62008517982920c024c5c450f17c4a541baca2 preprints/A-quadratic-bound-for-Jacobsthals-function-September-25-2026/build/sections/variance.tex
9f1892ac9368affe9b078a5129cb1ac22fed9b8c preprints/An-asymptotic-formula-for-the-number-of-totients-September-25-2026/build/source/limits.tex
a46fda3f3b09de0f7aa45bf915af9e0fc44b85f4 preprints/An-asymptotic-formula-for-the-number-of-totients-September-25-2026/build/source/statements.tex
54b423a44d1e0cd4e15b72e9bde0426219702cf4 preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/paper.tex
e93fbddf626ab532b7e8fbfac830f1b45370b0e3 preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/angular.tex
3d31d5791ef3cf55c9608066997f9dc6c6bb861a preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/build/sections/background-type1.tex
9deffea159476e7b2c6dfb115abd8d832f87569f preprints/Bounded-Step-Walks-on-Gaussian-Primes-September-26-2026/build/coverage-transfer.tex
f5fa57a3d86f12c58177fc1b712f4ae549038b5e preprints/Bounded-Step-Walks-on-Gaussian-Primes-September-26-2026/build/main.tex
9b592bdd0a1c2984660fe5c4d3af8c99169471cc preprints/Deforming-hypersymplectic-four-manifolds-to-hyperkahler-triples-October-7-2026/build/sections/01-introduction.tex
ee1e07477253f387888553fdf84cde814459af94 preprints/Deforming-hypersymplectic-four-manifolds-to-hyperkahler-triples-October-7-2026/build/sections/04-density-splitting.tex
ed193ab3860fe8d8aa02f70200192f5ac8d5eead preprints/Deforming-hypersymplectic-four-manifolds-to-hyperkahler-triples-September-23-2026/build/sections/01-introduction.tex
6e44bdc7ccd7aae811acceef6b9098705f871248 preprints/Gaussian-free-field-limits-of-weighted-integer-Lipschitz-heights-October-6-2026/build/sections/01-introduction.tex
2853b875624de551f0d674c78065ff9f8ffdbd75 preprints/Gaussian-free-field-limits-of-weighted-integer-Lipschitz-heights-October-6-2026/build/sections/02-discrete.tex
81451bc9f0334e5ddbae07a1f43961141aa44425 preprints/Gaussian-free-field-limits-of-weighted-integer-Lipschitz-heights-October-6-2026/build/sections/03-moments.tex
d22f0b41ee2d5702f5934e3b2d4b9e6aa2520a73 preprints/Gaussian-free-field-limits-of-weighted-integer-Lipschitz-heights-September-25-2026/build/sections/01-introduction.tex
84772f9210abaeea06c80c88c03a16ffeda8fc5a preprints/Integral-points-on-character-varieties-of-curves-September-25-2026/build/sections/diagrams.tex
dc45633185be06787f55cb903b0219af9d7ab156 preprints/Integral-points-on-character-varieties-of-curves-September-25-2026/build/sections/introduction.tex
2c0ee49eb59f308b461cb101ce680dd0b6f3e073 preprints/The-Falconer-distance-conjecture-in-all-dimensions-September-23-2026/build/sections/00_introduction.tex
72cb7e2c5dbe0e901cfc2a2c8e0be3b0da027bca preprints/The-Falconer-distance-conjecture-in-all-dimensions-September-23-2026/build/sections/03_angular_gain.tex
c6fe646464c6e032fe2b9cf632d00838f2c1ae0a preprints/The-Gaussian-free-field-limit-of-integer-Lipschitz-heights-with-two-arc-boundary-data-October-6-2026/build/sections/01-introduction.tex
dd9b6b11ff90d1fd47a1cd48cebe279ebb2bd9d0 preprints/The-Gaussian-free-field-limit-of-integer-Lipschitz-heights-with-two-arc-boundary-data-October-6-2026/build/sections/04-moments.tex
0d8d01bbd4f68e6a15b97eef934ffff3a77cde12 preprints/The-Gaussian-free-field-limit-of-integer-Lipschitz-heights-with-two-arc-boundary-data-October-6-2026/build/sections/05-spectral.tex
27d82057b8cc7b61f4c643f0fb2b5d230eaabd0f preprints/The-Gaussian-free-field-limit-of-integer-Lipschitz-heights-with-two-arc-boundary-data-September-25-2026/build/sections/01-introduction.tex
edf25cb4bcd5ed8f8faaa14f69499255e198048b preprints/Uniform-real-Lipschitz-surfaces-on-the-triangular-lattice-October-6-2026/build/paper.tex
cdf3c9b5cd18f54191bb1dd1a3874af0b909f74c preprints/Uniform-real-Lipschitz-surfaces-on-the-triangular-lattice-October-6-2026/build/sections/cell.tex
d13b98ceaf3762982b7b8b924c14f52ab37c2c4f preprints/Uniform-real-Lipschitz-surfaces-on-the-triangular-lattice-October-6-2026/build/sections/coupling.tex
2269a3a04fc5472a929faf6b23b8df95370393b5 preprints/Uniform-real-Lipschitz-surfaces-on-the-triangular-lattice-October-6-2026/build/sections/foundations.tex
a8f477110fa40d0dcd30c0facd54c9a669dd9971 preprints/Uniform-real-Lipschitz-surfaces-on-the-triangular-lattice-September-25-2026/build/paper.tex
00155cf4cc137e39f2222272a8c4e1f457bd3a75 lean/ComparatorChallenges/DiscreteLipschitzFree.json
72b4780a68158715ffeb4118d2dc132451cf9bc9 lean/ComparatorChallenges/DiscreteLipschitzFree.lean
```
