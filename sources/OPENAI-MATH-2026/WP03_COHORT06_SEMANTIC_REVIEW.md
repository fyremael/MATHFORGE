# WP03 cohort 06: twenty-four-family source-semantic audit

Owner [MATHFORGE #332](https://github.com/grandchallenge/MATHFORGE/issues/332). Source `openai/math@1581d4cbdd69a0faf34b2089614fe2a814316a6a`, tree `45074722c918576d65b4c8be9686c76f508ba696`; protected baseline `6f1d4265608e41e0df59b1f694486e230086e728`. Scope: principal and explicitly selected associated propositions, not proof-body verification, certification, promotion or blanket family correctness.

Selection excludes the 38 already-admitted IDs (001–013, 017, 020, 021, 023–029, 032, 036, 056, 073, 083, 091, 096, 103, 108, 118, 137, 160, 232, 233, 341) and separate legacy 342. Remaining WP02 high repaired-risk rows: 034 (14 manuscripts), 376 (9); take fewest indexed manuscripts then ID, 376, leveraging existing protected detailed reviews. Explicit high-impact nominations 047/050/075 (cancellation, positivity, Fourier convergence). Five remaining single-manuscript numbered-doc families lacking manifest-source join by ascending ID: 111/121/124/126/131. Rank remaining single-manuscript numbered-doc families with manifest source join by SHA256 of `1581d4cbdd69a0faf34b2089614fe2a814316a6a:WP03-C06:<family_id>`; 50 eligible, first 15: 128/127/179/085/328/155/148/173/198/132/244/277/176/112/098. 24 distinct IDs, 32 indexed manuscripts, 37 distinct Comparator configurations, 41 unique selected declaration names, 20 exact-name WP01 joins. This stratified conditional baseline is reproducible, not an unbiased sample of all 372 families. 034 remains outside this cohort. Every entry below is tied to exact dated manuscript and actual imported target, with pinned blob inventory appended. No fresh compiler execution; no inference from challenge placeholders.

## 047 — Complex affine cancellation

`FULL_SEMANTIC_MATCH_PROVED` for thm:main (Sep23). OAI.ComplexCancellation.main imports Dimension and EquivariantLift; actual Model.lean defines P=complex polynomials on Fin 5, x=s²+u³+p²F, H=x²F−(1+2sx)J−p²J²−pu, A=P/(H), exactly the introduction's expression. Assign indices 0..4 to p,s,u,F,J. The universal property of multivariate polynomials makes this an algebra isomorphism, carrying H to H, hence the quotients and their polynomial extensions are isomorphic; domain, Krull dimension and algebra-isomorphism existence invariant. One variable over A is Polynomial A, not Laurent polynomials. Finite type follows also from quotient of five-generator algebra. Positive witness: for ordinary A=C[x1,..,x4], adjoining w yields five-variable algebra; negative scope witness: that A has stabilization but fails nonisomorphism, showing stabilization alone cannot prove cancellation failure. The actual target includes nonisomorphism and dimension four. Stable-coordinate and smooth nontrivial affine fibrations are separate conclusions, not selected. WP01 #27 exact target.

## 050 — Griffiths positivity

`PROPOSITION_LEVEL_ALIGNMENT`. Sep24 thm:main and actual OAI.QuadricCounterexample.main_theorem import Ampleness. Model.lean defines rank-two algebraic data on finite principal charts of the quadric, transition matrices, power pullback via coordinate power substitution, twist via polarizationTransition, ample via symmetric-section closed projective embedding, compatible smooth dual Hermitian matrices, strict positivity via mixed Hessian minus derivative-conjugate/inverse/derivative matrix positive definiteness for nonzero tangent. Both quantify G and all m>0, eventual m0, no strictly positive metric for E_m. Need a complete gluing/equivalence proof between chart objects, usual O(1,1) pullback-twist, projectivization convention and curvature sign of dual metric; in particular all genuine smooth Hermitian metrics must be represented, not a restricted ansatz. Positive witness scalar local metric exp(|z|²) has positive Hessian-minus-square (=exp(|z|²)) in unit tangent, illustrating the selected dual-matrix sign convention. Negative witness constant identity metric has zero curvature, not strict positivity. These are local examples, not the global theorem. Separate very-ampleness claim excluded; WP01 #129 does not close geometric interpretation.

## 075 — L log L Fourier convergence

`FULL_SEMANTIC_MATCH_PROVED` for thm:main (Sep23). Actual OAI.FourierLLogL.paperMain imports Main, explicitly uses almost_everywhere_fourier_convergence with circleMeasure/symmetricPartialSum. Quotient R/(2πZ) is AddCircle at positive period; normalized Haar measure is Lebesgue dx/(2π) since translation invariance and total mass one characterize it. Fourier k is the character exp(ikx) and coefficient integral against conjugate; endpoints Icc −N N give exactly ordinary symmetric sums. Integrability of |f|log(2+|f|) implies L1 since log(2+t)≥log2; on finite measure this Orlicz condition agrees with scaled Luxemburg membership (for fixed b>0, log(2+bt)≤log(max(1,b))+log(2+t), and reverse with 1/b). Complex measurable functions admit a.e. strongly measurable representatives; null changes do not change coefficients, and union the original exceptional null set with representative disagreement. Thus pointwise outside one measurable null set and full natural sequence equivalent. Constant f has all nonzero-frequency coefficients zero; convergence on a subsequence alone insufficient (sequence 0,1,0,1,...). Separate truncated/weak maximal estimates not selected. WP01 #58.

## 085 — Centered disk maximal endpoint

`PROPOSITION_LEVEL_ALIGNMENT`. Sep26 main for real f in global W^{1,1}(R²), M uses absolute-value averages over disks, locally W^{1,1}, global gradient bound. DiskMaximal actual main_endpoint imports AbsoluteContinuity and maps plane to complex; signature requires integrable f,g and HasWeakGradient, a.e. finite maximal ENNReal, locally integrable real version, InW11Loc and globally integrable weak gradient G. SignedDisk actual main_signed_finite_band imports CommonPrices4; smooth compact support, positive radius a, dyadic band up to 2^m a, uniform bound on gradient of signed-band operator. Do not identify signed averages with averages of |f|. Positive witness f=0 gives zero gradient; negative witness smooth negative bump has negative signed average where support interior, but positive absolute-value maximal. Need explicit verification of weak-gradient integration-by-parts convention and full supremum over all disk radii in imported definitions; finite bands alone cannot imply endpoint without a limiting argument. BV and perimeter corollary not selected. WP01 #149 binds signed-band target, not endpoint.

## 098 — Doubling Hilbert and compact Banach obstructions

`FULL_SEMANTIC_MATCH_PROVED` for thm:main and cor:banach (Sep25). Actual DoublingHilbert.main imports Crossings/Doubling, CompactBanach.main imports CompactModel, FiniteWitness, Auerbach, placement/cover and FiniteTargets. RealL2 is real lp over Nat exponent 2; summability of squares and distance are standard ℓ2. The manuscript (line 422, build/main.tex) explicitly says its closed-ball estimates also work for open balls; the selected actual Model/CompactModel use the open-ball formulation with centers in S/K, so the bridge concerns that expressly included formulation, not an unproved equivalence of arbitrary open/closed-ball covering constants; finite set centers of card≤bound equals cover by at most that many balls, repeated centers irrelevant. Bilipschitz inequality a d≤d'≤D a d with a>0,D≥1 is exactly finite distortion (rescale by 1/a). Euclidean Fin k identifies ordinary R^k isometrically, finite-dimensional real normed targets can be given coordinates with equivalent norms. Universal Λ before every infinite-dimensional complete real normed space, compact K before every target, matches. A singleton is doubling but embeds everywhere, showing doubling alone insufficient. A bounded infinite orthonormal sequence in ℓ2 has no convergent subsequence, so boundedness cannot replace compactness. Lp isometric realization corollary not selected. WP01 #23,45.

## 111 — One-sample matroid prophet and secretary

`PROPOSITION_LEVEL_ALIGNMENT`. Sep23 thm:main: finite labeled matroid, independent S_e,V_e with matching laws, nonnegative, finite optimum expectation, one distribution-independent online rule, independent seed, measurable omniscient arrival permutation including seed, factor 2^-310. Actual MatroidProphet.one_sample imports WeightedPayoff, CompletePayoff, Reduction; MatroidSecretary/Main imports PrecommittedKernel, TableLaw, finite seed, label and relabeling modules, exports Assigned.one_sample/hidden_vector/secretary. Fin n enumerates labels and matroid.E=univ; iIndepFun pairedCoordinates, equality of pushforward laws, seed independence and optimum integrability match. Seed and rule chosen before measures and adversarial permutation; actual bound quantifies every measurable permutation on sample space, including full-seed observers. Secretary fixed w, independent uniform prefix permutation, arbitrary suffix with SamePrefix, factor 2^-293. Finite seed is a permissible source specialization. Need online-history/decision measurability, payoff and labeled matroid transport verification. Witness single-element matroid accept it gives optimum; accepting both positive weights in rank-one matroid violates feasibility. No exact WP01 join. No general prophet guarantee with correlated samples or infinite optimum.

## 112 — Depth-three Boolean circuit lower bounds

`PROPOSITION_LEVEL_ALIGNMENT`. Sep23 thm:main and actual DepthThreeLowerBound.exists_polynomial_time_language_depth_three_lower_bound imports MachineLanguage/LanguageLowerBound. One fixed Boolean list language, finite multitape machine and C,a>0 before all A>0; for all n beyond N(A), every computing circuit has gateCount>2^{A√n}. Bottom OR lists of literals/constants, middle AND subsets of bottom gates, one output OR, gate sharing and unrestricted fan-in. Such circuits can be indexed in this form; duplicates in conjunction do not change evaluation. Min feasible sizes exists (DNF padded with singleton bottom OR gates suffices), universal lower bound equivalent to bound on least size; log2/√n→∞ equivalent to all A eventual bound for n≥1. Remaining multitape input/halting/cost model correspondence requires verification. Witness f(x)=x_0 admits three gates; square-root exponent with multiplier log log n exceeds every constant multiplier without implying fixed power 1/2+ε. No unrestricted-depth or NP conclusion. WP01 #39.

## 121 — Almost-linear edit approximation

`PROPOSITION_LEVEL_ALIGNMENT`. Sep24 thm:main claims one uniform randomized algorithm for all rational ε∈(0,1), success ≥2/3, one-sided multiplicative estimate, equal strings zero deterministically, fixed ε worst-case expected N^{1+o(1)} including all processing and numerical operations on logarithmic-word RAM. Actual EditApproximation.almostLinearEditDistanceRawBand imports RawBandPipelineFootprintBridges and Definitions; quantifies BinaryFraction ε, integer symbol lists of total length≤N, computedFullLaw, integerBinaryAnswerRawBand and expected integerBinaryWorkRawBand ≤(N+2)^{1+η} eventually for each η>0 and polynomially bounded symbol magnitudes; also per-outcome footprint. Correctness and equal-string clauses match; injective integer labels preserve edit operations. Need cost-preserving source alphabet encoding, rational precision encoding coverage, and executable bit-work/allocation model to uniform RAM bridge, including sampling. Witness edit([a],[b])=1 for distinct labels and zero when equal; additive error fails multiplicative guarantee at zero. Large Comparator source retained in exact inventory; proof bodies not evaluated. No WP01 join.

## 124 — Three-machine scheduling

`PROPOSITION_LEVEL_ALIGNMENT`. Sep24 paper.tex thm:main; actual ThreeMachine.main_theorem imports MachineBridge; ReleaseTheorem quantifies one machine k,q,g and C>0, finite DAG n≥1 and optional deadline 1≤T≤n, CorrectOutput and Produces within C(encoded bit length+2)^150020. Unit jobs on three identical machines reduce to integer start slots strictly increasing across precedence edges, at most three per slot. Feasible continuous schedule can be left-shifted along acyclic union of machine orders and precedence to integer starts without increasing makespan; converse immediate. Witness chain of four needs makespan four, four independent jobs need two. Need actual machine, encoder and CorrectOutput equivalence to explicitly listed DAG and cost model. Deadline decision alone is not feasible schedule construction. Separate <500-leaf hierarchy not selected. No WP01 join.

## 126 — Matching PSD complexity

`ASSUMPTION_GAP` (conclusion and matrix scope). Oct5 thm:main claims one c>0 for each fixed 0<ρ<1 and eventually every even n, rank_psd A_n(ρ)≥2^{cn}, odd-cut-only rows |M∩δ(U)|−1+ρ. Corollary includes A_n(0), T_n(0) with additional edge rows and exact lifts, all exponential. Actual PerfectMatchingPSD.main imports NumericalBounds; Model.lean slack rows Sum edge and odd cut, ρ=0; MainClaim every fixed C>0 eventually n^C<psdRank(n). Actual affine_lift_lower_bound imports AffineFactorization/Main and similarly gives every fixed positive power lower bound. Real PSD trace factorization and exact affine image correspond to unshifted full slack, not shifted-only matrix. exp(√n) eventually exceeds all n^C yet is below 2^{cn} for every c>0; rate mismatch cannot be absorbed in constants. Adding rows cannot decrease rank; full matrix lower bound does not force odd-cut submatrix bound. Positive witness ρ=1 diagonal edge-index factorization size binomial(n,2). No matching exponential theorem among selected declarations; no proof failure implied. No WP01 join.

## 127 — Average sensitivity of polynomial threshold functions

`FULL_SEMANTIC_MATCH_PROVED` for Sep25 thm:main. Actual GotsmanLinialStatement via Statement, Model, BlockCoupling, Commutator, CubeOperators, EdgeRecovery, GradingShift, BlockVanishing. Coordinate bijection Bool→{-1,1} sends false to −1, true to 1 and Boolean complement to sign reversal. Supported exponent ≤1 equivalent to multilinearity; evaluation and total degree preserved. thresholdSign is 1 at zero, −1 strictly below zero. Uniform probability of sensitivity at coordinate i is cardinal of changed vertices /2^n; finite sum over i is expected number of sensitive coordinates, exactly manuscript average I. All n≥1,1≤d≤n and p of degree≤d retained. Witness p=x1 gives sensitivity 1; p=0 yields constant +1, not 0-valued output. Maximum sensitivity not average: AND on n bits has max n and average n/2^{n-1}. Noise-sensitivity and agnostic-learning corollaries not selected. WP01 #81.

## 128 — Shortest common superstring

`PROPOSITION_LEVEL_ALIGNMENT`. Sep24 thm:main; actual Superstring.main imports WalkOutput, returns one f with HasPolynomialImplementation, all input lists common superstring and length≤2*opt. Contiguous substring, not subsequence. Duplicate strings impose identical constraints, removing duplicates leaves feasible strings and optimum unchanged; concatenation feasible and natural lengths have least value. Witness ab and bc share superstring abc; ac is subsequence of abc but not substring. Empty input and words need same handling; optimum counts symbols, encoded cost counts bits. Need full implementation/encoding theorem bridge, not merely existence of function. WP01 index161 exists but explicit_accepted=false, exit 0 only; no accepted binding claimed. No independent complexity proof.

## 131 — Switch-chain mixing

`PROPOSITION_LEVEL_ALIGNMENT`. Sep25 thm:main; actual Problem315.switch_chain_main, switch_chain_tv_bound, switch_connectivity in SwitchChain/Main. All graphical labeled degree vectors n≥4 with d≤n−1 (automatic for simple graph), t_mix≤2 n^8, singleton zero, non-singleton gap ≥1/[24n² choose(n,4)]. Actual TV exponential bound and connectivity explicitly selected. Need exact transition probabilities for holding, four chosen vertices and allowed switches, uniform stationary measure, worst-start mixing and spectral-gap definitions. Witness empty graph degree vector unique state and zero mixing; four vertices degree 1 has three perfect matchings. Connectedness alone cannot guarantee polynomial mixing (arbitrarily small bottleneck probability). Exact uniform sampling corollary and expected bit runtime not selected; finite mixing error 1/4 is not exact sampling. No WP01 join.

## 132 — Superquadratic sensitivity separation

`FULL_SEMANTIC_MATCH_PROVED` for Sep25 quantitative separation and unbounded-ratio principal result. Actual Paper320.quantitative_separation imports SeedAmplification; Model.lean defines flip at finite block, sensitivityAt by singleton filter, global sensitivity by maximum, blockSensitivityAt by maximum cardinal of pairwise disjoint nonempty sensitive blocks, invalid block collections scored 0. Empty collection valid and scores zero; all collections finite, so invalid candidates cannot alter maximum. Bool cube bijective with {0,1}^n, all flips preserved; nonconstant f has sensitive edge since cube connected, hence s>0 and ratio valid. Extra f(0)=false loses no generality: complement output if necessary, preserving every change and both sensitivities. Bound 2^d/[4(d+2)^2] diverges, gives every C>0 strict separation, as actual unbounded_quadratic_separation does. Actual fixed_power_separation also present but not selected. Witness AND on two bits has sensitivity 2 and block sensitivity 2; constant f has s=0 and ratio undefined mathematically, excluded. WP01 #106.

## 148 — Self-similar measure dimension

`PROPOSITION_LEVEL_ALIGNMENT`. Sep24 thm:main and actual EntropyRateDimension.entropy_rate_dimension, imports listed in source inventory, use signed nonzero contracting ratios, positive weights summing one, probability invariant under weighted pushforward, lower Hausdorff dimension infimum over positive-measure Borel sets. Comparator wordAffine composes affine coefficient pairs; by induction (r,t)∘(a,b)=(ra,rb+t), equality of maps iff both coefficients equal. Product weights give random word law, summing on fibers gives map law, not word entropy. H(G_{n+m})≤H(G_n)+H(G_m) since composition is deterministic function of independent maps; Fekete gives inf positive n; log base cancels in h/χ. Need inspect full actual entropy and dimension-model bridge, uniqueness of measure and corollary assumptions; selected homogeneous_dimension_direct covers common positive ratio only, unlike general no-overlap measure corollary. Actual cor_set uses injectivity of nonempty words, root s≥0 and compact attractor. Witness identical two contractions have map entropy zero, unlike positive symbol entropy, and one common fixed point gives dimension zero. Thus exact overlaps cannot be ignored; lower dimension not absolute continuity. WP01 #46 binds main only.

## 155 — Periodic tiling in dimension three

`FULL_SEMANTIC_MATCH_PROVED` for Sep23 principal lattice and Euclidean assertions. Actual PeriodicTilingThree.periodic_tiling_counterexample_and_minimality uses Model.lean Lattice d=Fin d→Z, Space d=Fin d→R. Coordinate identification preserves addition and subgroup index, finite tile and translation sets; addition bijective iff unique sum representation. Period membership equivalence exactly invariance. Thickening is union of translated closed unit cubes. Lebesgue measure under ordered coordinates agrees with volume (null sets invariant under constant normalization). AETiles is unique translate membership for almost every x, exactly tiling up to null sets: any such translation set is countable since each translate has nonempty interior and interiors disjoint (an open overlap has positive measure), each contains a rational point; for countably many translates, pairwise overlaps null and full cover modulo null equivalent to a.e. unique membership. Full-rank lattice is integer span of real basis, precisely EuclideanFullyPeriodic. Actual statement includes least lattice dimension three, not minimal Euclidean dimension separately. Witness singleton tile {0} gives full lattice periodic complement; interval/cube boundary overlaps null and do not violate a.e. tiling, unlike exact unique pointwise membership. WP01 #109; no verification of construction or lower-dimensional proof.

## 173 — Seymour second neighborhood

`FULL_SEMANTIC_MATCH_PROVED` for Sep23 thm:main. Actual SeymourSecondNeighborhood.exists_goodVertex imports Reduction, Pruning and ExtremalContradiction; Model.lean IsOriented is loopless and asymmetric, finite nonempty type represents vertices. First neighbors are r v w; second neighbors are w≠v, not r v w and exists u with r v u and r u w. This is exactly directed distance two (length-two path, no shorter path). Finset card equals finite set cardinal, so GoodVertex equivalent. Any finite oriented graph can be labeled by Fin n and relation transported along bijection, preserving both cardinalities. Positive witness sink gives both counts zero; directed triangle gives both one. Falsifying witness transitive triangle v→u→w and v→w: w belongs to length-two reachability but not second neighborhood. Weighted and directed-cycle consequences not selected. WP01 #146.

## 176 — Second Kahn–Kalai conjecture

`PROPOSITION_LEVEL_ALIGNMENT`. Sep24 thm:main and actual SecondKahnKalai.secondKahnKalaiBounds in GraphThreshold/Main, Model.lean uses expectedCopies, containmentProbability, criticalThreshold and expectationThreshold. All n≥2, finite graph at most n vertices, h≥1, both constants 2048 exp(50)(1+log₂h) and 6144 exp(50) log₂ n. Each p∈[0,1] defines independent Bernoulli edge law; expectation constraint for every H.Subgraph, count ordinary noninduced unlabelled copies. Infima nonempty at p=1 and continuous finite polynomial constraints, so no empty-infimum issue. Need verify actual copyCount quotient/automorphism accounting and preservation of isolated vertices in subgraphs, not merely graph-isomorphism injective embedding counts. Witness H=single edge gives pE=1/(2 choose(n,2)); induced and ordinary counts differ for path length two inside triangle. Also labeled embeddings of one edge count twice unlabelled copies. These are potential model separators, not found defects. WP01 #82; tree-covering theorem not selected.

## 179 — Circulant Hadamard and Barker

`FULL_SEMANTIC_MATCH_PROVED` for principal Sep23 thm:main and even-length necessary condition; odd Barker classification not included. Actual CirculantHadamard.exists_iff_order_one_or_four imports Witnesses, OrderReduction, BinaryContradiction; Model.lean matrix Fin n×Fin n, signs ±1, H H^T=n I, entries h(j−i) on cyclic Fin n. Bijection between 0-based rows/cols and conventional indexing preserves cyclic shift, orthogonality and signs; reversed shift convention is absorbed by h(j)→h(−j). Actual Barker.even_length_eq_two_or_four in Barker/Main and Model uses integer signs and aperiodic sum j=0..n−k−1, k positive less than n; integer and real sign sums same. Witness order1 [1] and order4 first row (−1,1,1,1): cyclic shifts dot zero and norm²4. Sequences (1,1) and (1,1,1,−1) satisfy Barker correlations; odd (1,1,−1) has correlations 0,−1, so even theorem cannot be read as classifying all lengths. Distinguish periodic correlations from aperiodic. WP01 #20 binds principal only.

## 198 — Little finitistic dimension and asymmetry

`PROPOSITION_LEVEL_ALIGNMENT`. Sep23 thm:main and cor:left-right-asymmetry. Actual LittleFinitistic.Main.exists_counterexample in Finitistic/Main asserts finite-dimensional complex ring/algebra, littleFinitisticDimension=top and for every m>0 finite ModuleCat module N with projectiveDimension between 2m−2 and top exclusive. For finite-dimensional complex algebra, finitely generated modules are finite-dimensional over C (quotient of finite copies of A); converse choose C basis, scalar action gives finite A generators. Therefore finite-module guard equivalent. Actual extreme_left_right_asymmetry in FinitisticAsymmetry/Main asserts little and big dimension top for Λ, both zero for opposite, InjectivesGenerate failure/success. Need exact projective-dimension convention (zero module, WithBot N∞), supremum and derived category generation predicates including unbounded/all modules; do not infer right result from left alone. Witness A=C all modules vector spaces projective, finite dims zero; infinite projective dimension of a single module does not enter finitistic supremum. WP01 #84,85; tensor realization proof not audited.

## 244 — Partition Principle and Choice

`ASSUMPTION_GAP` for stronger transitive-model theorem; separate relative-consistency target at proposition alignment. Sep24 thm:main-consistency Con(ZF)→Con(ZF+PP+ACwo+¬AC), and thm:main-transitive assumes countable transitive ZFC ground V, asserts set forcing extension W⊆V[G] with same ordinals, ordinal Choice, no new countable ground sequences, PP and failure AC. Actual PartitionConsistency.main_consistency has targetTheory=ZF∪{PP,ACwo,AC.neg}; need full first-order encoding/schema and syntactic Consistent bridge. Actual PartitionPilot.Forcing.TransitiveGround.exists_model_partitionPrinciple_without_choice imports its pinned forcing modules; requires explicit pairing, unions, powers, separation, collection, infinity, choice, external countability AND K∈M with GroundStandardInaccessible M K. Conclusion transitive N containing M, ZFRealization, PP, ¬AC; does not express generic extension, same ordinals, no new countable sequences or ACwo. An internal inaccessible is an extra premise not supplied by arbitrary countable transitive ZFC model; cannot substitute stronger ground hypothesis. Positive witness AC implies PP by selecting one preimage per surjection fiber; logical counter to conflation: consistency of a theory does not construct a transitive model over a specified ground, and inclusion alone does not assert no new ordinals. WP01 #107 binds only restricted transitive construction. No claim of inconsistency or proof correctness.

## 277 — Entangled threshold repetition

`ASSUMPTION_GAP` (rate in conclusion). Sep25 thm:main claims universal κ>0, finite two-player one-round Boolean game, v<1, 0<δ<1−v, k≥1, all finite-dimensional joint strategies and supremum, win threshold ceil((v+δ)k), exp(−κ δ^5 k/(1+log d)), d=|A||B|. Actual ThresholdParallelRepetition.threshold_parallel_repetition in EntangledGames/Main imports StrategyBridge; actual formula δ^13, denominator (a+1)(b+1) with Fin(a+1),Fin(b+1), common κ=2^-101. Quantifiers and finite-dimensional supremum scope align; no attainment assumption. Since δ∈(0,1), δ^13<δ^5, weaker decay. No positive universal κ' converts κδ^13≥κ'δ^5 because ratio κδ^8 tends to zero. Positive witness for fixed δ=1/2 both are exponential in k, so selected theorem does prove exponential repetition with weaker parameter dependence; not uniform claimed strength. The support-dependent δ^3 bound is also outside selected signature. WP01 index173 is exact-name joined but explicit_accepted=false, exit 0 only; no accepted binding claimed, and this target cannot support δ^5. No claim about alternate unselected proof.

## 328 — Nonexpansive fixed points

`FULL_SEMANTIC_MATCH_PROVED` for Sep24 thm:main. Actual ReflexiveFixedPoints.exists_fixedPoint_of_canonicallyReflexive in Analysis/Nonexpansive/Main imports OriginalNorm, Reduction, NormalizedContradiction; Model.lean defines CanonicallyReflexive as surjectivity of canonical continuous bidual embedding. This is exactly reflexivity of real Banach space; CompleteSpace gives Banach property, metric norm-closed and Bornology.IsBounded are ordinary norm closed/bounded, Convex ℝ usual convex combinations. A self-map F:C→C as subtype is precisely ordinary self-map, distances measured in ambient original norm, equality of subtype elements equivalent to equality of ambient values. Actual LipschitzWith 1 formulation also present. Witness F=identity fixes all points of nonempty C. If closedness omitted, C=(0,1), F(x)=x/2 is nonexpansive self-map with no fixed point. If boundedness omitted, F(x)=x+1 on R no fixed point. Commuting-family and nonexpansive retract corollary not selected; no independent proof-body audit. WP01 #136.

## 376 — Forced Navier–Stokes computation

`ASSUMPTION_GAP` (aggregate version/model/conclusion scope), retaining narrower proposition alignments. All nine indexed manuscript entries inspected at their pinned source: Sept27 Finite Instructions (initialized solenoidal shears and reciprocal maps); Fixed Particle Test (fixed label, globally bounded and square-integrable derivatives); Eventually Stationary (force steady after t=1, plus periodic alternative); Geometric Programs (periodic initialized flow, sheet maps); Prefix Instructions (slow general force, periodic compact full-box and delimiter processors); Rapidly Vanishing (all-power decay, torus and Euclidean alternating-memory); Velocity Field Detection (torus pointwise vertical detector and cylinder integral detector); Scalar Potentials and Slow Clocks (specific slow profiles, Eulerian and Lagrangian detectors); Oct6 Incompressible Box Transport (balanced three-stack and distinct stationary/slow profiles, universal projection). Exact numbered scope doc 376 mentions older Sept27 Box Transport edition, whereas current indexed entry is Oct6. Six Comparator configurations but five unique targets: sheet_theorem (SheetFlows/SheetProgram), alternating (AlternatingFlow/Development), main_result (NavierStokes/VelocityDetection/Main), balanced_box_routing (Analysis/BoxTransport/Routing), balanced_three_stack_realization (NavierStokes/BalancedTransport/MainResult) selected by TWO configs. Thus no six independent proofs. Positive literal alignment for sheet, alternating-memory, velocity-detection, determinant-one solid-box and balanced three-stack statements; distinguish specific comparison class, spatial domain and force/velocity conditions for each. No generic formal proof of all nine articles.

Reused exact protected WP02_F376_BALANCED_THREE_STACK_CLAUSE_CROSSWALK, BOUNDED_LEAN_SCOPE_INSPECTION, OCT6_LITERAL_PROJECTION_PROPOSITION_DELTA, OCT6_POISSON_FOURIER_CONSTANTS_AND_LEAN_SIGNATURE_GAP, EXACT_PREDICATE_BRIDGE and F376_379_FRESH_COMPILER_SEVEN_ROW_CORRESPONDENCE. The unchanged balanced main matches every enumerated literal clause: machine/input, f=f0+ν f1, zero data/pressure, common compact support, bounded derivatives, periodic after one, repeated field depends only on machine, fixed label (4,0,0) entering (-1,2)^3 iff halts, CH²∩C¹L² comparison and uniqueness, effective evaluation. The actual result is on R³, existential machine-indexed fields. Oct6 general projection is universal over arbitrary smooth spatially mean-zero torus forces with arbitrary L>0, Poisson φ, Pg=g−∇φ, pressure p−φ, explicit H^{r+2}→C^r constants and effective quadrature; not entailed by that existential result. Separate input-offset torus slow profile requires all-order (1+t)^(-1-h) rates, not BoundedMixed or PeriodicAfterOne. A nonzero one-periodic function cannot tend to zero (evaluate at t0+n), so periodic field cannot stand in for slow field. Positive witness smooth mean-zero gradient g=∇φ has P g=0 with normalized mean-zero potential; pressure adjustment matters even where projected force is zero. Actual seven-row compiler evidence bridges a machine-level construction only, not full planar flow equivalence. A fixed Lagrangian trajectory event and Eulerian velocity maximum/integral event are distinct observations. Required further bridges: torus quotient/period lattice and Fourier multipliers, exact quantitative Poisson bounds, mapped slow-profile identity and effective evaluation; do not claim absence in entire import closure. No WP01 registry join for these unique selected names; prior protected F376-specific evidence remains as scoped. No new simulation or proof campaign.

## Technical evidence and reproducibility

Reproduce exact source reads with `git show REV:PATH` and `git rev-parse REV:PATH`; verify every source blob from the inventory below. Selection uses the protected crosswalk, risk register, numbered scope docs and exclusions above. The extracted manuscript principal theorem and associated statements are bound to their dated paths. The following WP01 joins refer only to the exact named targets; all 20 ledger blobs matched and report hardened exit zero, but only 18 have explicit_accepted=true. In particular 161 and 173 are NOT affirmative acceptance receipts. No fresh Lean compilation.

| WP01 index | Declaration | Run | Artifact | Explicit acceptance |
|---|---|---|---|---|
| 20 | `OAI.CirculantHadamard.exists_iff_order_one_or_four` | 40966566273 | 12938082755 | true |
| 23 | `OAI.CompactBanach.main` | 40986202822 | 12947263034 | true |
| 27 | `OAI.ComplexCancellation.main` | 40993386465 | 12950671621 | true |
| 39 | `OAI.DepthThreeLowerBound.exists_polynomial_time_language_depth_three_lower_bound` | 41067442956 | 12984351453 | true |
| 45 | `OAI.DoublingHilbert.main` | 41116827939 | 13007090773 | true |
| 46 | `OAI.EntropyRateDimension.entropy_rate_dimension` | 41130076584 | 13012364525 | true |
| 58 | `OAI.FourierLLogL.paperMain` | 41188903440 | 13037674039 | true |
| 81 | `OAI.LeanBlast.GotsmanLinial.gotsmanLinialStatement` | 41292743430 | 13078410359 | true |
| 82 | `OAI.LeanBlast.SecondKahnKalai.secondKahnKalaiBounds` | 41298687411 | 13080606889 | true |
| 84 | `OAI.LittleFinitistic.Main.exists_counterexample` | 41299111876 | 13081805826 | true |
| 85 | `OAI.LittleFinitistic.extreme_left_right_asymmetry` | 41299388287 | 13081916223 | true |
| 106 | `OAI.Paper320.quantitative_separation` | 41459900464 | 13149200992 | true |
| 107 | `OAI.PartitionPilot.Forcing.TransitiveGround.exists_model_partitionPrinciple_without_choice` | 41460274104 | 13162910212 | true |
| 109 | `OAI.PeriodicTilingThree.periodic_tiling_counterexample_and_minimality` | 41467470642 | 13154016898 | true |
| 129 | `OAI.QuadricCounterexample.main_theorem` | 41559563772 | 13195784600 | true |
| 136 | `OAI.ReflexiveFixedPoints.exists_fixedPoint_of_canonicallyReflexive` | 41578123011 | 13204907834 | true |
| 146 | `OAI.SeymourSecondNeighborhood.exists_goodVertex` | 41688407946 | 13256267221 | true |
| 149 | `OAI.SignedDisk.CenteredDiskEndpoint.main_signed_finite_band` | 41723186879 | 13276005123 | true |
| 161 | `OAI.Superstring.main` | 41859360043 | 13339149225 | false |
| 173 | `OAI.ThresholdParallelRepetition.threshold_parallel_repetition` | 41967454389 | 13388049131 | false |

Protected evidence paths and Git blob identities:

- `788d8d60bfd204f08ea30bb89d7c48f63dee1ff6` `evidence/oai26/wp01/comparator-indexed-171-173-20261105.json`
- `ea5c5b93ed942dc3bbd3e82d68050081dbd57e1a` `sources/OPENAI-MATH-2026/CORPUS_020_022_COMPARATOR_RECEIPT_LEDGER.json`
- `41f48bb22814ac4081f349e3e74d8747024e3d8f` `sources/OPENAI-MATH-2026/CORPUS_023_025_COMPARATOR_RECEIPT_LEDGER.json`
- `43255ad6ff9a126deb6a7cdb9ad15dff41c1d7dc` `sources/OPENAI-MATH-2026/CORPUS_026_028_COMPARATOR_RECEIPT_LEDGER.json`
- `bd98127b6ac1470a66eb9e74c2232f504cfd131d` `sources/OPENAI-MATH-2026/CORPUS_039_040_COMPARATOR_RECEIPT_LEDGER.json`
- `b1e87e93d705242af686c72d3823f68d517ec1d1` `sources/OPENAI-MATH-2026/CORPUS_045_COMPARATOR_RECEIPT_LEDGER.json`
- `9fbc810a08d9c6c0de398ead26364fbbc1c5a6b9` `sources/OPENAI-MATH-2026/CORPUS_046_048_COMPARATOR_RECEIPT_LEDGER.json`
- `02b8f18e32ff5c0b94072987ea6f7ebcf8322355` `sources/OPENAI-MATH-2026/CORPUS_056_058_COMPARATOR_RECEIPT_LEDGER.json`
- `e8690a26be2346ee272ba2080c6d9d6789e73b2f` `sources/OPENAI-MATH-2026/CORPUS_081_COMPARATOR_RECEIPT_LEDGER.json`
- `4476f2ebda137e2655b24208cfd76c3c8e128061` `sources/OPENAI-MATH-2026/CORPUS_082_COMPARATOR_RECEIPT_LEDGER.json`
- `c6de299241733075391df5189811bfec9bbe6fd7` `sources/OPENAI-MATH-2026/CORPUS_083_084_COMPARATOR_RECEIPT_LEDGER.json`
- `fccf26fc3dc5e7990bff9326fec6285896d4ac7d` `sources/OPENAI-MATH-2026/CORPUS_085_COMPARATOR_RECEIPT_LEDGER.json`
- `b98e83c31838964d8edb2dd971feeb55845156b6` `sources/OPENAI-MATH-2026/CORPUS_106_108_109_COMPARATOR_RECEIPT_LEDGER.json`
- `7f5673f038976e56d408a50fc076d00bbba64eff` `sources/OPENAI-MATH-2026/CORPUS_107_COMPARATOR_RECEIPT_LEDGER.json`
- `016c5b92bafd245bfdf0fad636b254e4abcf293f` `sources/OPENAI-MATH-2026/CORPUS_129_136_COMPARATOR_RECEIPT_LEDGER.json`
- `0ed6f315f37d71a5ca7f78c13028344c13aa33f0` `sources/OPENAI-MATH-2026/CORPUS_137_143_146_COMPARATOR_RECEIPT_LEDGER.json`
- `dc18426ab36af5d75db9fb4e59a006bae6cbe164` `sources/OPENAI-MATH-2026/CORPUS_144_145_147_149_COMPARATOR_RECEIPT_LEDGER.json`
- `f23aef7ced3d8edea73b954db3b3c748bf484b4e` `sources/OPENAI-MATH-2026/CORPUS_159_161_COMPARATOR_RECEIPT_LEDGER.json`
- `0a5d408bb9642968e4b7a4d70589c4f2011eac25` `sources/OPENAI-MATH-2026/SOURCE_CROSSWALK_LEDGER.json`
- `2766fa809aeb297c4f11dda8f90c4e5ebdc6050f` `sources/OPENAI-MATH-2026/WP01_COMPARATOR_200_PROTECTED_RECEIPT_INDEX.json`
- `2d43ab80ca9d6a4395566d38f0afd5a464e4395e` `sources/OPENAI-MATH-2026/WP02_CANONICAL_3_14_13_RISK_REGISTER.json`
- `323667a777b0e727261edfaf9077cde294e3107a` `sources/OPENAI-MATH-2026/WP02_F376_379_FRESH_COMPILER_SEVEN_ROW_CORRESPONDENCE.json`
- `4a0d179d582f6e0ac055dab2d799deb7f64c2855` `sources/OPENAI-MATH-2026/WP02_F376_BALANCED_THREE_STACK_CLAUSE_CROSSWALK.json`
- `4513b49faf5b5d9e0535a64bae440c76403c697d` `sources/OPENAI-MATH-2026/WP02_F376_BOUNDED_LEAN_SCOPE_INSPECTION.json`
- `e961106550a8af191349b0d562697067961a1f4b` `sources/OPENAI-MATH-2026/WP02_F376_EXACT_PREDICATE_BRIDGE.json`
- `656327c244d73bd64d7d9077864c7dd41a6a5d42` `sources/OPENAI-MATH-2026/WP02_F376_OCT6_LITERAL_PROJECTION_PROPOSITION_DELTA.json`
- `9177efbfb7b00a384498ef5885fca3be6de7bd71` `sources/OPENAI-MATH-2026/WP02_F376_OCT6_POISSON_FOURIER_CONSTANTS_AND_LEAN_SIGNATURE_GAP.json`
- `8d58271394b68935e519b31f9ebf8a072a7abd47` `sources/OPENAI-MATH-2026/WP03_COHORT05_SEMANTIC_REVIEW.md`

## Actual solution and direct imports

- `BalancedBoxRouting`: OAI.BoxTransport.Routing.balanced_box_routing; `lean/OAI/Analysis/BoxTransport/Routing.lean`; imports: Mathlib, OAI.Analysis.BoxTransport.Motion, OAI.Analysis.BoxTransport.Expressions.
- `BalancedThreeStack`: OAI.BalancedTransport.balanced_three_stack_realization; `lean/OAI/MathematicalPhysics/NavierStokes/BalancedTransport/MainResult.lean`; imports: OAI.MathematicalPhysics.NavierStokes.BalancedTransport.UniversalMachine, OAI.MathematicalPhysics.NavierStokes.BalancedTransport.Realization, OAI.MathematicalPhysics.NavierStokes.BalancedTransport.ElementaryTemplate, OAI.MathematicalPhysics.NavierStokes.BalancedTransport.EffectiveConstruction.
- `CirculantHadamard`: OAI.CirculantHadamard.exists_iff_order_one_or_four; `lean/OAI/LinearAlgebra/CirculantHadamard/Main.lean`; imports: OAI.LinearAlgebra.CirculantHadamard.Witnesses, OAI.LinearAlgebra.CirculantHadamard.OrderReduction, OAI.LinearAlgebra.CirculantHadamard.BinaryContradiction, Lean.Elab.Tactic.Omega.
- `CompactBanach`: OAI.CompactBanach.main; `lean/OAI/Geometry/DoublingHilbert/CompactBanach.lean`; imports: Mathlib, OAI.Geometry.DoublingHilbert.CompactModel, OAI.Geometry.DoublingHilbert.FiniteWitness, OAI.Geometry.DoublingHilbert.Auerbach, OAI.Geometry.DoublingHilbert.ClusterPlacement, OAI.Geometry.DoublingHilbert.ClusterCover, OAI.Geometry.DoublingHilbert.FiniteTargets, OAI.Geometry.DoublingHilbert.Main.
- `ComplexCancellation`: OAI.ComplexCancellation.main; `lean/OAI/Algebra/AffineCancellation/Main.lean`; imports: OAI.Algebra.AffineCancellation.Dimension, OAI.Algebra.AffineCancellation.EquivariantLift.
- `DepthThree`: OAI.DepthThreeLowerBound.exists_polynomial_time_language_depth_three_lower_bound; `lean/OAI/Computability/DepthThree/Main.lean`; imports: OAI.Computability.DepthThree.MachineLanguage, OAI.Computability.DepthThree.LanguageLowerBound.
- `DiskMaximal`: OAI.CenteredDiskEndpoint.main_endpoint; `lean/OAI/Analysis/DiskMaximal/Main.lean`; imports: OAI.Analysis.DiskMaximal.AbsoluteContinuity.
- `DoublingHilbert`: OAI.DoublingHilbert.main; `lean/OAI/Geometry/DoublingHilbert/Main.lean`; imports: OAI.Geometry.DoublingHilbert.Crossings, OAI.Geometry.DoublingHilbert.Doubling.
- `EditApproximation`: OAI.EditApproximation.almostLinearEditDistanceRawBand; `lean/OAI/Combinatorics/EditApproximation/Specification/RawBandMain.lean`; imports: OAI.Combinatorics.EditApproximation.Specification.RawBandPipelineFootprintBridges, OAI.Combinatorics.EditApproximation.Definitions.
- `EntangledGames`: OAI.ThresholdParallelRepetition.threshold_parallel_repetition; `lean/OAI/Probability/EntangledGames/Main.lean`; imports: OAI.Probability.EntangledGames.StrategyBridge.
- `EvenBarker`: OAI.CirculantHadamard.Barker.even_length_eq_two_or_four; `lean/OAI/LinearAlgebra/Barker/Main.lean`; imports: OAI.LinearAlgebra.Barker.Parity, OAI.LinearAlgebra.Barker.Wraparound, OAI.LinearAlgebra.Barker.PeriodicModFour, OAI.LinearAlgebra.CirculantHadamard.Main.
- `FinitisticAsymmetry`: OAI.LittleFinitistic.extreme_left_right_asymmetry; `lean/OAI/Algebra/FinitisticAsymmetry/Main.lean`; imports: Mathlib, OAI.Algebra.Finitistic.Main, OAI.Algebra.FinitisticAsymmetry.Transport.DiagramMaps, OAI.Algebra.FinitisticAsymmetry.Asymmetry, OAI.Algebra.FinitisticAsymmetry.Augmentation.Directed, OAI.Algebra.FinitisticAsymmetry.Augmentation.SplitBasic.
- `ForcedNavierStokesComputation`: OAI.BalancedTransport.balanced_three_stack_realization; `lean/OAI/MathematicalPhysics/NavierStokes/BalancedTransport/MainResult.lean`; imports: OAI.MathematicalPhysics.NavierStokes.BalancedTransport.UniversalMachine, OAI.MathematicalPhysics.NavierStokes.BalancedTransport.Realization, OAI.MathematicalPhysics.NavierStokes.BalancedTransport.ElementaryTemplate, OAI.MathematicalPhysics.NavierStokes.BalancedTransport.EffectiveConstruction.
- `FourierLLogL`: OAI.FourierLLogL.paperMain; `lean/OAI/Analysis/FourierLLogL/PaperMain.lean`; imports: OAI.Analysis.FourierLLogL.Main.
- `GotsmanLinial`: OAI.LeanBlast.GotsmanLinial.gotsmanLinialStatement; `lean/OAI/Combinatorics/GotsmanLinial/Main.lean`; imports: OAI.Combinatorics.GotsmanLinial.Statement, OAI.Combinatorics.GotsmanLinial.BlockCoupling, OAI.Combinatorics.GotsmanLinial.Commutator, OAI.Combinatorics.GotsmanLinial.CubeOperators, OAI.Combinatorics.GotsmanLinial.EdgeRecovery, OAI.Combinatorics.GotsmanLinial.GradingShift, OAI.Combinatorics.GotsmanLinial.BlockVanishing, Mathlib.Tactic.Ring.
- `LittleFinitistic`: OAI.LittleFinitistic.Main.exists_counterexample; `lean/OAI/Algebra/Finitistic/Main.lean`; imports: OAI.Algebra.Finitistic.Selected.SelectedOrdinaryOrbit, OAI.Algebra.Finitistic.Selected.SelectedPDConclusion, OAI.Algebra.Finitistic.Basic.
- `MatchingAffineLift`: OAI.PerfectMatchingPSD.affine_lift_lower_bound; `lean/OAI/Combinatorics/MatchingPSD/AffineLift.lean`; imports: Mathlib, OAI.Combinatorics.MatchingPSD.AffineFactorization, OAI.Combinatorics.MatchingPSD.Main.
- `MatchingPSD`: OAI.PerfectMatchingPSD.main; `lean/OAI/Combinatorics/MatchingPSD/Main.lean`; imports: OAI.Combinatorics.MatchingPSD.NumericalBounds.
- `MatroidProphet`: OAI.MatroidProphet.one_sample; `lean/OAI/Probability/MatroidProphet/Main.lean`; imports: OAI.Probability.MatroidProphet.Algorithm.WeightedPayoff, OAI.Probability.MatroidProphet.CompletePayoff, OAI.Probability.MatroidProphet.Reduction.
- `MatroidSecretary`: OAI.MatroidProphet.Assigned.one_sample, OAI.MatroidProphet.Assigned.hidden_vector, OAI.MatroidProphet.Assigned.secretary; `lean/OAI/Probability/MatroidSecretary/Main.lean`; imports: OAI.Probability.MatroidSecretary.Sampling.PrecommittedKernel, OAI.Probability.MatroidSecretary.Secretary.TableLaw, OAI.Probability.MatroidSecretary.Sampling.FiniteSeedTheorems, OAI.Probability.MatroidSecretary.Weights.OptimumIntegrability, OAI.Probability.MatroidSecretary.Secretary.DegenerateCases, OAI.Probability.MatroidSecretary.Secretary.ReplayFacts, OAI.Probability.MatroidSecretary.FixedOutsideThinning, OAI.Probability.MatroidSecretary.Accounting.Independent, OAI.Probability.MatroidSecretary.Secretary.MaskLawAbe, OAI.Probability.MatroidSecretary.Labels.LabeledHiddenVector, OAI.Probability.MatroidSecretary.Labels.LabeledOneSample, OAI.Probability.MatroidSecretary.Labels.FiniteLabelAgreement, OAI.Probability.MatroidSecretary.Labels.RelabelingCompatibility, OAI.Probability.MatroidSecretary.Contracts, OAI.Probability.MatroidSecretary.Secretary.Relabeling, OAI.Probability.MatroidSecretary.Density.Comparison.
- `NavierStokesAlternating`: OAI.AlternatingNS.alternating; `lean/OAI/MathematicalPhysics/AlternatingFlow/Development.lean`; imports: OAI.MathematicalPhysics.AlternatingFlow.Main.
- `NavierStokesVelocity`: OAI.VelocityDetection.main_result; `lean/OAI/MathematicalPhysics/NavierStokes/VelocityDetection/Main.lean`; imports: OAI.MathematicalPhysics.NavierStokes.VelocityDetection.ObservationMeasurableUpperHalfPlane, OAI.MathematicalPhysics.NavierStokes.VelocityDetection.ParabolicTails, OAI.MathematicalPhysics.NavierStokes.VelocityDetection.TailCompleteness, OAI.MathematicalPhysics.NavierStokes.VelocityDetection.ExpandingArrayDriftData, OAI.MathematicalPhysics.NavierStokes.VelocityDetection.PeriodicLifts, OAI.MathematicalPhysics.NavierStokes.VelocityDetection.PeriodicMildTimeDerivative, OAI.MathematicalPhysics.NavierStokes.VelocityDetection.MainResult.
- `PartitionConsistency`: OAI.PartitionConsistency.main_consistency; `lean/OAI/SetTheory/PartitionConsistency/Main.lean`; imports: Mathlib, OAI.SetTheory.PartitionConsistency.Logic.Proofs, OAI.SetTheory.PartitionConsistency.Logic.SetLanguage, OAI.SetTheory.PartitionConsistency.Forcing.ForcingQuotient, OAI.SetTheory.PartitionConsistency.Logic.CountableModels, OAI.SetTheory.PartitionConsistency.Logic.Completeness, OAI.SetTheory.PartitionConsistency.Algebra.DiagramOrder, OAI.SetTheory.PartitionConsistency.Algebra.Placements, OAI.SetTheory.PartitionConsistency.Forcing.Diagrams, OAI.SetTheory.PartitionConsistency.Forcing.CohenForcing, OAI.SetTheory.PartitionConsistency.Forcing.SupportFilter, OAI.SetTheory.PartitionConsistency.Forcing.ProductForcing, OAI.SetTheory.PartitionConsistency.Algebra.PlacementExtensions, OAI.SetTheory.PartitionConsistency.Algebra.MergerWords, OAI.SetTheory.PartitionConsistency.Algebra.MergerCones, OAI.SetTheory.PartitionConsistency.Algebra.ProbeWords, OAI.SetTheory.PartitionConsistency.Algebra.ProbeGates, OAI.SetTheory.PartitionConsistency.Algebra.ProbeMargins, OAI.SetTheory.PartitionConsistency.Algebra.ConservativeExtensions, OAI.SetTheory.PartitionConsistency.Algebra.ProbePresentations, OAI.SetTheory.PartitionConsistency.Algebra.PersistentProfiles, OAI.SetTheory.PartitionConsistency.Algebra.DirectLimits, OAI.SetTheory.PartitionConsistency.Algebra.GateTowers, OAI.SetTheory.PartitionConsistency.Logic.GroundModels, OAI.SetTheory.PartitionConsistency.Forcing.ForcingNames, OAI.SetTheory.PartitionConsistency.Forcing.NameActions, OAI.SetTheory.PartitionConsistency.Forcing.AtomicForcing, OAI.SetTheory.PartitionConsistency.Forcing.ForcingTruth, OAI.SetTheory.PartitionConsistency.Forcing.SymmetricNames, OAI.SetTheory.PartitionConsistency.Forcing.SymmetricSets, OAI.SetTheory.PartitionConsistency.Forcing.SymmetricChoice, OAI.SetTheory.PartitionConsistency.Forcing.EquivariantMixing, OAI.SetTheory.PartitionConsistency.Forcing.ProductNames, OAI.SetTheory.PartitionConsistency.Forcing.ChoiceFailure, OAI.SetTheory.PartitionConsistency.Construction.MonoidBase, OAI.SetTheory.PartitionConsistency.Construction.MonoidTowers, OAI.SetTheory.PartitionConsistency.Construction.MonoidRounds, OAI.SetTheory.PartitionConsistency.Construction.CompleteRounds, OAI.SetTheory.PartitionConsistency.Construction.SaturatedMonoids, OAI.SetTheory.PartitionConsistency.Construction.DiagramPlacements, OAI.SetTheory.PartitionConsistency.Models.OrbitNames, OAI.SetTheory.PartitionConsistency.Models.LocalQuotients, OAI.SetTheory.PartitionConsistency.Models.LocalRecords, OAI.SetTheory.PartitionConsistency.Models.AvailableRecords, OAI.SetTheory.PartitionConsistency.Models.ComponentGluing, OAI.SetTheory.PartitionConsistency.Models.ConcreteSystem, OAI.SetTheory.PartitionConsistency.Models.QuotientTransport, OAI.SetTheory.PartitionConsistency.Models.TailGraphs, OAI.SetTheory.PartitionConsistency.Models.GraphFusion, OAI.SetTheory.PartitionConsistency.Models.PersistentCodes, OAI.SetTheory.PartitionConsistency.Models.OrdinalCodes, OAI.SetTheory.PartitionConsistency.Models.CodeLinks, OAI.SetTheory.PartitionConsistency.Models.UniformNames, OAI.SetTheory.PartitionConsistency.Models.OrdinalPresentation, OAI.SetTheory.PartitionConsistency.Models.ClassFibers, OAI.SetTheory.PartitionConsistency.Models.OrdinalChoice, OAI.SetTheory.PartitionConsistency.Models.QuotientActions, OAI.SetTheory.PartitionConsistency.Models.GermSelectors, OAI.SetTheory.PartitionConsistency.Models.StableSelectors, OAI.SetTheory.PartitionConsistency.Models.OrbitAssignments, OAI.SetTheory.PartitionConsistency.Models.AssignedGraphs, OAI.SetTheory.PartitionConsistency.Models.CodeCardinals, OAI.SetTheory.PartitionConsistency.Construction.MergerPushouts, OAI.SetTheory.PartitionConsistency.Construction.ConservativeHulls, OAI.SetTheory.PartitionConsistency.Construction.ConservativeCells, OAI.SetTheory.PartitionConsistency.Construction.CellTowers, OAI.SetTheory.PartitionConsistency.Construction.CellCuts, OAI.SetTheory.PartitionConsistency.Construction.CellReorder, OAI.SetTheory.PartitionConsistency.Construction.BlockTowers, OAI.SetTheory.PartitionConsistency.Models.ConcreteQuotients, OAI.SetTheory.PartitionConsistency.Forcing.RelationCalculus, OAI.SetTheory.PartitionConsistency.Models.UniformImages, OAI.SetTheory.PartitionConsistency.Models.OrderedSections, OAI.SetTheory.PartitionConsistency.Models.SliceGeometry, OAI.SetTheory.PartitionConsistency.Models.SliceAssembly.
- `PartitionPrinciple`: OAI.PartitionPilot.Forcing.TransitiveGround.exists_model_partitionPrinciple_without_choice; `lean/OAI/SetTheory/PartitionPrinciple/Main.lean`; imports: OAI.SetTheory.PartitionPrinciple.Definability.CodedLayerSourceCongruence, OAI.SetTheory.PartitionPrinciple.Definability.FinalRankRealization, OAI.SetTheory.PartitionPrinciple.Definability.GroundRowGraphDescent, OAI.SetTheory.PartitionPrinciple.Definability.GroundSemanticStructuralRequestActions, OAI.SetTheory.PartitionPrinciple.Definability.GroundSemanticStructuralSupportIncidence, OAI.SetTheory.PartitionPrinciple.Definability.GroundStandardInaccessibleFormulas, OAI.SetTheory.PartitionPrinciple.Forcing.GroundMainFinalRowNiceNames, OAI.SetTheory.PartitionPrinciple.Forcing.GroundMainFinalSameFilterPreparationBatch, OAI.SetTheory.PartitionPrinciple.Forcing.GroundMainFinalSymmetricRefinementOutputs, OAI.SetTheory.PartitionPrinciple.Forcing.GroundRefinementDiagonalConditions, OAI.SetTheory.PartitionPrinciple.Forcing.GroundRestrictedActions, OAI.SetTheory.PartitionPrinciple.Forcing.GroundStageOneGenericProjection, OAI.SetTheory.PartitionPrinciple.Geometry.DepthLayerHeights, OAI.SetTheory.PartitionPrinciple.Geometry.ExternalColumnOrders, OAI.SetTheory.PartitionPrinciple.Geometry.GroundCompletedCompressionCertificateRecognition, OAI.SetTheory.PartitionPrinciple.Geometry.GroundExternalCompressionFieldRecognition, OAI.SetTheory.PartitionPrinciple.Geometry.GroundExternalRequestFieldRecognition, OAI.SetTheory.PartitionPrinciple.Geometry.GroundForcedSequenceReadings, OAI.SetTheory.PartitionPrinciple.Geometry.GroundInitialCompressionIterates, OAI.SetTheory.PartitionPrinciple.Geometry.GroundInitialLiftEmbeddings, OAI.SetTheory.PartitionPrinciple.Geometry.GroundMainFinalRowModelDescent, OAI.SetTheory.PartitionPrinciple.Geometry.GroundRawCandidateDensity, OAI.SetTheory.PartitionPrinciple.Geometry.GroundRequestedRectangleHeights, OAI.SetTheory.PartitionPrinciple.Geometry.PresentedRowAssignmentDecoding, OAI.SetTheory.PartitionPrinciple.Models.GroundFiniteWordInjections, OAI.SetTheory.PartitionPrinciple.Models.GroundMainFinalAssignmentLabelInjections, OAI.SetTheory.PartitionPrinciple.Models.GroundNameSupportEnumerationChoices, OAI.SetTheory.PartitionPrinciple.Models.Separation, OAI.SetTheory.PartitionPrinciple.Transfinite.GroundChronologicalExternalCoinitiality, OAI.SetTheory.PartitionPrinciple.Transfinite.GroundCountableRowExactUnions, OAI.SetTheory.PartitionPrinciple.Transfinite.GroundInitialRecursiveSuccessor, OAI.SetTheory.PartitionPrinciple.Transfinite.GroundMainFinalPersistentSuccessorLabels, OAI.SetTheory.PartitionPrinciple.Transfinite.GroundMainFinalStageThreeHistory, OAI.SetTheory.PartitionPrinciple.Transfinite.GroundMainPrefixConeValues, OAI.SetTheory.PartitionPrinciple.Transfinite.GroundMainPrefixCoveredLimitAppend, OAI.SetTheory.PartitionPrinciple.Transfinite.GroundMainPrefixExtensionRelations, OAI.SetTheory.PartitionPrinciple.Transfinite.GroundMainPrefixOmegaOneAppend, OAI.SetTheory.PartitionPrinciple.Transfinite.GroundMainPrefixSuccessor, OAI.SetTheory.PartitionPrinciple.Transfinite.GroundRawFinitePowerStageSystems, OAI.SetTheory.PartitionPrinciple.Transfinite.GroundRefinementHistorySpliceSteps, OAI.SetTheory.PartitionPrinciple.Transfinite.GroundSelectedMainLimitCoverage, OAI.SetTheory.PartitionPrinciple.Transfinite.GroundSerializedChronologyRestrictions, OAI.SetTheory.PartitionPrinciple.Transfinite.GroundStructuralFullIndexWeakSize, OAI.SetTheory.PartitionPrinciple.Transfinite.NaturalRecursionTraceValues.
- `PeriodicTilingThree`: OAI.PeriodicTilingThree.periodic_tiling_counterexample_and_minimality; `lean/OAI/Geometry/PeriodicTiling/Main.lean`; imports: OAI.Geometry.PeriodicTiling.Counterexample.
- `QuadricBundles`: OAI.QuadricCounterexample.main_theorem; `lean/OAI/Geometry/QuadricBundles/Main.lean`; imports: OAI.Geometry.QuadricBundles.Ampleness.
- `ReflexiveFixedPoints`: OAI.ReflexiveFixedPoints.exists_fixedPoint_of_canonicallyReflexive; `lean/OAI/Analysis/Nonexpansive/Main.lean`; imports: OAI.Analysis.Nonexpansive.OriginalNorm, OAI.Analysis.Nonexpansive.Reduction, OAI.Analysis.Nonexpansive.NormalizedContradiction.
- `SecondKahnKalai`: OAI.LeanBlast.SecondKahnKalai.secondKahnKalaiBounds; `lean/OAI/Combinatorics/GraphThreshold/Main.lean`; imports: OAI.Combinatorics.GraphThreshold.ThresholdBounds, OAI.Combinatorics.GraphThreshold.GraphCopies, OAI.Combinatorics.GraphThreshold.GraphHierarchy, OAI.Combinatorics.GraphThreshold.BernoulliMonotonicity, OAI.Combinatorics.GraphThreshold.TreeCovering.
- `SelfSimilar`: OAI.EntropyRateDimension.entropy_rate_dimension; `lean/OAI/MeasureTheory/SelfSimilar/Main.lean`; imports: OAI.MeasureTheory.SelfSimilar.EntropyGap.
- `SelfSimilarCorollaries`: OAI.EntropyRateDimension.Extensions.homogeneous_dimension_direct, OAI.CorSetReference.cor_set; `lean/OAI/MeasureTheory/SelfSimilar/DimensionCorollaries.lean`; imports: OAI.MeasureTheory.SelfSimilar.HomogeneousDimension, OAI.MeasureTheory.SelfSimilar.AttractorFormula.
- `SensitivitySeparation`: OAI.Paper320.quantitative_separation; `lean/OAI/Combinatorics/Sensitivity/Separation.lean`; imports: OAI.Combinatorics.Sensitivity.SeedAmplification.
- `SeymourSecondNeighborhood`: OAI.SeymourSecondNeighborhood.exists_goodVertex; `lean/OAI/Combinatorics/SecondNeighborhood/Main.lean`; imports: OAI.Combinatorics.SecondNeighborhood.Reduction, OAI.Combinatorics.SecondNeighborhood.Pruning, OAI.Combinatorics.SecondNeighborhood.ExtremalContradiction.
- `SignedFiniteBand`: OAI.SignedDisk.CenteredDiskEndpoint.main_signed_finite_band; `lean/OAI/Analysis/SignedDisk/Main.lean`; imports: OAI.Analysis.SignedDisk.CommonPrices4.
- `SolenoidalSheetPrograms`: OAI.Solenoidal.sheet_theorem; `lean/OAI/MathematicalPhysics/SheetFlows/SheetProgram.lean`; imports: Mathlib, OAI.MathematicalPhysics.SheetFlows.Uniqueness, OAI.MathematicalPhysics.SheetFlows.EffectiveForcing.
- `Superstring`: OAI.Superstring.main; `lean/OAI/Computability/Superstring/Main.lean`; imports: OAI.Computability.Superstring.WalkOutput.
- `SwitchChain`: OAI.Problem315.switch_chain_main, OAI.Problem315.switch_chain_tv_bound, OAI.Problem315.switch_connectivity; `lean/OAI/Probability/SwitchChain/Main.lean`; imports: OAI.Probability.SwitchChain.Definitions, OAI.Probability.SwitchChain.HavelConnectivity, OAI.Probability.SwitchChain.MainFromGap, OAI.Probability.SwitchChain.ActualTripleSquare, OAI.Probability.SwitchChain.LocalGapEndgame, OAI.Probability.SwitchChain.PairDisjointAssembly, OAI.Probability.SwitchChain.PairActualAffine, OAI.Probability.SwitchChain.PairEqualityBudgetUnordered.
- `ThreeMachine`: OAI.ThreeMachine.main_theorem; `lean/OAI/Computability/Scheduling/Main.lean`; imports: OAI.Computability.Scheduling.MachineBridge.

## Boundary and internal review

Nine full principal-statement model bridges, eleven proposition-level alignments, four scope/conclusion/assumption gaps. The mathematical statements, not their full proofs, are adjudicated. Source-repair records are used as existing scoped evidence, not proof of full import closure. Retain limitations at each family. CHAD source captures 5080d6ffe7c3448688b058a5f5fcb4db, 26396ea006634350a13a26f0743f9715, 97deed1eba7e472b9847704b984d4530, 4d460a54f42e4d33b55dc7e4f0aa4889, f2dd116794194bbfb5539e2ee31e83ad, 837a988a05d24b699379ff9dea34d4ea, 7e0d9922ae0d47a099e215871cac8526, 7b83da9cd4d4401e91a4328dbe14acba, 60138d788f054953b5d7f4875ad48de9. OS-account-only evidence; no independent identity attestation. Oversized write recovered by staging smaller writes; explicit acceptance assertion corrected after ledger inspection. No MATHCERT certification.

Exact upstream source inventory:

```text
fca9cc298b362354df47d8558d8b2d2c0367f131 lean/ComparatorChallenges/BalancedBoxRouting.json
879b8a007271b04bdff18b4a16a73d2cf016b99a lean/ComparatorChallenges/BalancedBoxRouting.lean
ac323e554a1bf0e1084f1f479efa0e34123e8975 lean/ComparatorChallenges/BalancedThreeStack.json
9fb177acd0d4c5b6efc7cd6f460ca6289a950195 lean/ComparatorChallenges/BalancedThreeStack.lean
00832afd698a153120fe7800689602e00477ed66 lean/ComparatorChallenges/CirculantHadamard.json
a5a1a9aca17a7ad9e667be88bd60008f05a6a192 lean/ComparatorChallenges/CirculantHadamard.lean
c7541a5721a183de7f95f719363d17d2798c7ca9 lean/ComparatorChallenges/CompactBanach.json
e97151f96fd0db36523025143ce7ae4f54b9908d lean/ComparatorChallenges/CompactBanach.lean
76b958b25b47f8ce7a9e70e6f609c8cb3fa38337 lean/ComparatorChallenges/ComplexCancellation.json
4066ae67e0506a60911ca9763bb2cc4e56eeb1da lean/ComparatorChallenges/ComplexCancellation.lean
004af1188c299d9197ac032273fd6c6c913dfa97 lean/ComparatorChallenges/DepthThree.json
64c86b980b111624f1a56e4bc8d61dfc8f02c621 lean/ComparatorChallenges/DepthThree.lean
ef06ce599f0421fe512d137ad33779bd9e94672c lean/ComparatorChallenges/DiskMaximal.json
f6892648a438d58462010bce38713a04d0705a49 lean/ComparatorChallenges/DiskMaximal.lean
e3df504122f88d0af3340c8657462987a40f8294 lean/ComparatorChallenges/DoublingHilbert.json
a581b828ee7894328c069e907b24fe8547e264d7 lean/ComparatorChallenges/DoublingHilbert.lean
4905df580639ff311917acb97d8330e9e05b9c63 lean/ComparatorChallenges/EditApproximation.json
31c0e5b3484e9a91d5f1eeea7bb2d69a1dcb8105 lean/ComparatorChallenges/EditApproximation.lean
407463e1ac7ec77f1b7038f08fec42d4a67c31eb lean/ComparatorChallenges/EntangledGames.json
efc82ea59c1e011b618542c625432c56ae765c25 lean/ComparatorChallenges/EntangledGames.lean
c0b27ea4caa993ffc7661bb8dc9b0099612e3e8d lean/ComparatorChallenges/EvenBarker.json
5d8e430bfdd67e6b14800193c65830fc3a18bf43 lean/ComparatorChallenges/EvenBarker.lean
0631e74d2c344b7566e75508ff157ff0a90c5135 lean/ComparatorChallenges/FinitisticAsymmetry.json
4870c0c503c37dd908b25a348245b95dbc13ddab lean/ComparatorChallenges/FinitisticAsymmetry.lean
f55d322aef19ab1e444c83cf9d9cdbf887455807 lean/ComparatorChallenges/ForcedNavierStokesComputation.json
e45e84a8afc62fa9bd7752250ec9b74ffb1f7904 lean/ComparatorChallenges/ForcedNavierStokesComputation.lean
4137151aeb28abf095f93e532b5ffcb7f79a6f6d lean/ComparatorChallenges/FourierLLogL.json
94ca36e2c38133f03eab25dc52646e4dedf2b114 lean/ComparatorChallenges/FourierLLogL.lean
9caa69252d0179207072d37866053bdde078787b lean/ComparatorChallenges/GotsmanLinial.json
98080b0b24e286e5802b8aef4f155ae11ceeb802 lean/ComparatorChallenges/GotsmanLinial.lean
8c6846e6c9c469b242fb5d30e645206435907903 lean/ComparatorChallenges/LittleFinitistic.json
1d9cff5c1fd669aa3e691750554e7427e0e2da46 lean/ComparatorChallenges/LittleFinitistic.lean
4f0f9c95d56f339ea60b0093adf1ce9df00fc2c9 lean/ComparatorChallenges/MatchingAffineLift.json
0b79e0344201a5c668b1046424c5fcad5ee6ac5b lean/ComparatorChallenges/MatchingAffineLift.lean
aa54a75ea5d7ddec813e1d8d941142015605ca41 lean/ComparatorChallenges/MatchingPSD.json
ee2c4baa6d65e22c04da68186f6afb2e59953baa lean/ComparatorChallenges/MatchingPSD.lean
d27382576042c61c2964d5c2e0003e3325394abd lean/ComparatorChallenges/MatroidProphet.json
412ad5b86840403f95d28ee4643fb2556aaa4deb lean/ComparatorChallenges/MatroidProphet.lean
98368c520f56958fe2807b3f6c47f240910ff71a lean/ComparatorChallenges/MatroidSecretary.json
eeab143368162042ac9405e437cca64f18b24a89 lean/ComparatorChallenges/MatroidSecretary.lean
0e72bc176e287e454e0d9b50ab529348c0bd95b0 lean/ComparatorChallenges/NavierStokesAlternating.json
0260ba9ba848f8a8b9869a46cf99242b4e9f7232 lean/ComparatorChallenges/NavierStokesAlternating.lean
cf70e7845fceba83b2c74bee7821eb0f382da8b4 lean/ComparatorChallenges/NavierStokesVelocity.json
72e7fd1e6d366ce7c4bc36014127cafc184c3a9b lean/ComparatorChallenges/NavierStokesVelocity.lean
bc91a9b945b93ae26c17b37f614cabf4115ed516 lean/ComparatorChallenges/PartitionConsistency.json
b0164000be29492237dbac6486670f7f33d09f21 lean/ComparatorChallenges/PartitionConsistency.lean
c280139691ba247c85ac7f2f9d027e6187c974be lean/ComparatorChallenges/PartitionPrinciple.json
e551315f882d35ba66f9f24bd67f27ce30cfd2f5 lean/ComparatorChallenges/PartitionPrinciple.lean
493068b9b0425bd3a2852ce3e0ce2c0c98acc189 lean/ComparatorChallenges/PeriodicTilingThree.json
9eb75b99b57afe0f7a9e24035095d9c9015acb52 lean/ComparatorChallenges/PeriodicTilingThree.lean
60fda5b8c043d927c7a90b3d23be58aa0083bba0 lean/ComparatorChallenges/QuadricBundles.json
0e56aea69f438c79cb66100f8d02deb4508e95f8 lean/ComparatorChallenges/QuadricBundles.lean
509dbadd66ed99e390c6bae370a8a48a2af44597 lean/ComparatorChallenges/ReflexiveFixedPoints.json
1c99bec5eeebf53ed44a6a91e627a5b6c98d06a6 lean/ComparatorChallenges/ReflexiveFixedPoints.lean
523e4418f2d0bb19a88e1c6f71e8959540902857 lean/ComparatorChallenges/SecondKahnKalai.json
a9cf65511e3bf58877869ac3d16f3a47b88c70ad lean/ComparatorChallenges/SecondKahnKalai.lean
0588dba1e6de59a9f7f92a1f2801b4c4f3ef46f8 lean/ComparatorChallenges/SelfSimilar.json
36631fae29445952b191f98801e772aab83dcc64 lean/ComparatorChallenges/SelfSimilar.lean
adf6e0cf69a99c6d91992518c9678d0103cbf41b lean/ComparatorChallenges/SelfSimilarCorollaries.json
d2430524a79e106ad056e71402c31a616dff26a2 lean/ComparatorChallenges/SelfSimilarCorollaries.lean
4a045e5a5b2d3879ea54f5d6a790869a70d36da1 lean/ComparatorChallenges/SensitivitySeparation.json
b2cf871bc3bb38194fc1b742666210f11498918b lean/ComparatorChallenges/SensitivitySeparation.lean
30d626fa6821128e87fcfa95827c062bfddd65df lean/ComparatorChallenges/SeymourSecondNeighborhood.json
70d287c3f831d0698352b144d39cdf29cac6c24b lean/ComparatorChallenges/SeymourSecondNeighborhood.lean
7b3fb739221a83830b560a6918a1e38a2f32794d lean/ComparatorChallenges/SignedFiniteBand.json
f481bcf3dbf2549670eede7ef02d423dc84147a3 lean/ComparatorChallenges/SignedFiniteBand.lean
b6b2ddef8554146a0d29ad6edf10f917b27932ad lean/ComparatorChallenges/SolenoidalSheetPrograms.json
d066e7b2b954137731f96abb9e66efd24fe47b5e lean/ComparatorChallenges/SolenoidalSheetPrograms.lean
dcc1c93d8fdf75eba9175ffb8167c52760320ddf lean/ComparatorChallenges/Superstring.json
48130dac7cd12c22ba5c1382390ecb5eb6783e48 lean/ComparatorChallenges/Superstring.lean
67753efda0a4d807a0aa2c0caf9fbcfa7e869055 lean/ComparatorChallenges/SwitchChain.json
3a275cf5c0cccff2921b091799299cd7795c1d2f lean/ComparatorChallenges/SwitchChain.lean
f43edce328e71ef23b19fedfbf92a0a17755f1c7 lean/ComparatorChallenges/ThreeMachine.json
82e56b4d0dd587adb74a804e2a11249e9e680f0e lean/ComparatorChallenges/ThreeMachine.lean
67e12506920cec027e64ff7118c513e3ac8455e0 lean/OAI/Algebra/AffineCancellation/Main.lean
2c633efa58fa934eeca8097d12f57b6f9c9fee11 lean/OAI/Algebra/AffineCancellation/Model.lean
c240b665334da6dc7eca86d52224ae38ed233872 lean/OAI/Algebra/Finitistic/Main.lean
80f71b7aaf2147e953e01e13b5119990296f9f5f lean/OAI/Algebra/FinitisticAsymmetry/Main.lean
1fd4cef0ef19aa5fd394d1f1367666baa98de0a1 lean/OAI/Analysis/BoxTransport/Routing.lean
f4d88e76418655d765acc511326e95b2ae1050c8 lean/OAI/Analysis/DiskMaximal/Main.lean
bedb72c179d611d1278f8357d77346762e4d3352 lean/OAI/Analysis/FourierLLogL/PaperMain.lean
d73feb22ad2901005b4a1259b24a6104af33dc70 lean/OAI/Analysis/Nonexpansive/Main.lean
fbcb0229d2e0c4f8c2ea68ba278a74737d97a358 lean/OAI/Analysis/Nonexpansive/Model.lean
3b89e0501c576d3b38493168a244bb36c7b5a181 lean/OAI/Analysis/SignedDisk/Main.lean
54e5974a3d635ca2ec0ee4785d560859fd1e8649 lean/OAI/Combinatorics/EditApproximation/Specification/RawBandMain.lean
5ab67c81020533ebca1b16d94a863c8d176e31ba lean/OAI/Combinatorics/GotsmanLinial/Main.lean
fe42ea84d4bf21bee7da1491674254a125f46c5b lean/OAI/Combinatorics/GotsmanLinial/Model.lean
26bf6dd13ddb7dc4a51df75d547d027c11cffefb lean/OAI/Combinatorics/GraphThreshold/Main.lean
45af91bda56e423d36a0940356c870f6895cd970 lean/OAI/Combinatorics/GraphThreshold/Model.lean
b7d2bde728912655ba2dde4eda5c576d3eb4ac01 lean/OAI/Combinatorics/MatchingPSD/AffineLift.lean
8b876ebcb629b1aa3b67879c512f086446382336 lean/OAI/Combinatorics/MatchingPSD/Main.lean
0f774147fff4c88ba5ca52c33c9cbd79385fda88 lean/OAI/Combinatorics/MatchingPSD/Model.lean
97116f86ece4eb7e64bc818f9781456c74d3cccd lean/OAI/Combinatorics/SecondNeighborhood/Main.lean
b8fde77e3625a4c68562423444365e9fb05c22a0 lean/OAI/Combinatorics/SecondNeighborhood/Model.lean
b8d9d22c45c2b9ca98a95fd61545325e5a37d0b2 lean/OAI/Combinatorics/Sensitivity/Model.lean
d72f424a9e90900da6e5f35ba4f486287eadf342 lean/OAI/Combinatorics/Sensitivity/Separation.lean
6878be2842d3013ef26cac2936143972782aa6dc lean/OAI/Computability/DepthThree/Main.lean
e1bde8078ff07f7508b9677830b1d8d52e0acb51 lean/OAI/Computability/Scheduling/Main.lean
5bf7362ec44e24c2608bbbc1e89299f6e8bf8e09 lean/OAI/Computability/Superstring/Main.lean
f06cb1890690039985e97fa2642adabd13fc347a lean/OAI/Geometry/DoublingHilbert/CompactBanach.lean
9f2195debe2f9fb5a1fed453d6c4a3908858e4c4 lean/OAI/Geometry/DoublingHilbert/CompactModel.lean
721c8cbd169640047318faf7d1e6e95eb2d46b1c lean/OAI/Geometry/DoublingHilbert/Main.lean
2207a6f785a3a15916e243a1b13ce27ee6f5c9c3 lean/OAI/Geometry/DoublingHilbert/Model.lean
df1299355309afd1ba5d7f1e93402483584a2e9e lean/OAI/Geometry/PeriodicTiling/Main.lean
f191d50f2e570c9fcf5de5c5e3e6a2d35b65b820 lean/OAI/Geometry/PeriodicTiling/Model.lean
c8ca05a3ad6304a026ea95e1c75639489c3f3ced lean/OAI/Geometry/QuadricBundles/Main.lean
6864755523f9bf0c1e3f531e2bc2ab462772c7be lean/OAI/Geometry/QuadricBundles/Model.lean
b1dc0c7bd1505fafaf890909bc606b5cdd8d233b lean/OAI/LinearAlgebra/Barker/Main.lean
dcb6a2ff0d2db9a160307f02f1b92a5242e7c01b lean/OAI/LinearAlgebra/Barker/Model.lean
48df5c378fbae1c48a17d82a9303a70009526fbf lean/OAI/LinearAlgebra/CirculantHadamard/Main.lean
1d561c3847d262300b05a17f0553fec990178b5f lean/OAI/LinearAlgebra/CirculantHadamard/Model.lean
1f061a84cb09d7044d5ccc4c4fb406b680c33dbb lean/OAI/MathematicalPhysics/AlternatingFlow/Development.lean
b468c1096cc36ba561a51c76c90417cd4b45ff97 lean/OAI/MathematicalPhysics/NavierStokes/BalancedTransport/MainResult.lean
d6005e31c1d5c1cceaf7b1373cc836225f923dc5 lean/OAI/MathematicalPhysics/NavierStokes/VelocityDetection/Main.lean
13eb4b457cddbf1fe47ee0fd20bf0ad33aa3a55c lean/OAI/MathematicalPhysics/SheetFlows/SheetProgram.lean
38f6ca3c8d72b701b1bfcfa00b1d2bedc7861b39 lean/OAI/MeasureTheory/SelfSimilar/Basic.lean
c3eb67411c5adc25180a6f3917b0a82ddcdf861a lean/OAI/MeasureTheory/SelfSimilar/DimensionCorollaries.lean
abb3289fa660f4aa687c8ae436a2484c881e3d79 lean/OAI/MeasureTheory/SelfSimilar/Main.lean
74477774624f178ccad6632df4b832870cce0ee5 lean/OAI/Probability/EntangledGames/Main.lean
f0e563f29b8e8000a7514262cdf572041bef76da lean/OAI/Probability/EntangledGames/Model.lean
cfd8c1eb2df52f9085b7dbeb8d3f3f49726e66e1 lean/OAI/Probability/MatroidProphet/Main.lean
f85acb149edc224d4afe976527fc0fbd3f307e86 lean/OAI/Probability/MatroidSecretary/Main.lean
f57bfdeb78b3af3dec46c90aeaa145b85d044140 lean/OAI/Probability/SwitchChain/Main.lean
442f52d2bc22381400867876b6e8467a3cf8b55f lean/OAI/SetTheory/PartitionConsistency/Main.lean
f2b5e5ccf7f7aaac11316ef4af089132c9934d3f lean/OAI/SetTheory/PartitionPrinciple/Main.lean
24ea9a2140a18a7611605ae5b5f046fbb63c49c9 lean/docs/047.md
63672c73023df96c9b9b40b968b390e7e6c00723 lean/docs/050.md
16dbe0ad7160e176b740b753caf394b6d9697b8b lean/docs/075.md
35bcafd8efebe1e753fc05b01f14865ba32eba2f lean/docs/085.md
64b6902640aa3552c46b77e2a2d9d75c6e66b3e9 lean/docs/098.md
3234d56da1715866f94b352d84f3a55cf0d5bd19 lean/docs/111.md
eb90f86e8ac4797c1e15fc5df0346106779f9888 lean/docs/112.md
586807cfc4ed6b35cb580c651ca4ce81369e6b73 lean/docs/121.md
2ce83844d1d36d6d87e5d85c9a9d1e82633bafe3 lean/docs/124.md
e64c42eb6358254a54f8c3e869f3b2a1995db75c lean/docs/126.md
7ed32b1d857ef786dde308593b470c9d53b78427 lean/docs/127.md
ed5a4adce48a5ce86caac0b9858d784fae132b35 lean/docs/128.md
c8f733a08e4536d0184873086ee4fbaa9e077690 lean/docs/131.md
45471071153edd829e9fb4755e640ee6bf9b5943 lean/docs/132.md
f40e1f2a9ee44fda0b9e2725c5f57703d81471e0 lean/docs/148.md
be4d349f4ed5041e1834b3be875160e53fb9e80a lean/docs/155.md
38e8d827cd569edeb886d9676ff1233fbf0954b7 lean/docs/173.md
34826829a666fbf5a4bfb42b37a62f99b0d9879b lean/docs/176.md
cad4e960f7f27bbe5296d34ced66b8e4d38fdf00 lean/docs/179.md
1541ec451e506dccf14e7f1514fa8cbecdc50408 lean/docs/198.md
5756099ffd08f45da45dc7d97d2f6b95b61e1988 lean/docs/244.md
52633f47e9a6ee9357751b19a548d4fb0c850af6 lean/docs/277.md
c29144b3feb6e9fe48844568236d5bf4dd3a186d lean/docs/328.md
b43f10df2d8fb85337f2b74abe299de009d0ad38 lean/docs/376.md
ffb68879ddde5f73cb0d76661c53eebc237c9f7f preprints/A-Fixed-Particle-Test-for-Computation-in-a-Forced-Viscous-Flow-September-27-2026/build/main.tex
7a4213277cbf99325dcb722c928819c352212bc3 preprints/A-Polynomial-Time-2-Approximation-for-Shortest-Common-Superstring-September-24-2026/build/sections/01-introduction.tex
18026bdf02ee279f719dc6691a6c0427497ec9cd preprints/A-Polynomial-Time-2-Approximation-for-Shortest-Common-Superstring-September-24-2026/build/sections/06-cycles.tex
4c45439184128f24b1bde5cbcf3dc56d8f95afe3 preprints/A-doubling-Hilbert-subset-with-no-finite-dimensional-bi-Lipschitz-embedding-September-25-2026/build/main.tex
00a3e5fed881652cd68cc6a522602f6a66e5a3ab preprints/A-polynomial-time-algorithm-for-three-machine-unit-job-scheduling-September-24-2026/build/paper.tex
9e5e87235f2d987ccd1f4aa2df78109e6b66e3cb preprints/A-polynomial-time-algorithm-for-three-machine-unit-job-scheduling-September-24-2026/build/separators.tex
0008f50507fc4267a639bd77db56b4fe05a5f048 preprints/A-proof-of-Seymours-second-neighborhood-conjecture-September-23-2026/build/source/00-introduction.tex
82870248391de0112d0df454bbe8b8b6d9c69c53 preprints/A-proof-of-Seymours-second-neighborhood-conjecture-September-23-2026/build/source/04-weighted-consequences.tex
9ee0c1b766f81a904bb24db980a62a9c49691447 preprints/A-proof-of-Seymours-second-neighborhood-conjecture-September-23-2026/build/source/05-directed-cycle-consequences.tex
c0130588575857a7a68e3ff2dcc016dac5026bf4 preprints/A-superquadratic-separation-between-sensitivity-and-block-sensitivity-September-25-2026/build/sections/00-introduction.tex
89127d0c4254479ecc14f0186fc7f7b8ed940767 preprints/A-superquadratic-separation-between-sensitivity-and-block-sensitivity-September-25-2026/build/sections/03-separation.tex
fb07c6e76cc28db9a35b523a08502e44d97e2e9b preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/build/paper.tex
16c924411398e90a98dfae7d5d66d236b56a3bc5 preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/build/sections/05-common-solution.tex
f3d57d950997466dc1ab6899242f46b08b2c64c7 preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/build/sections/06-stacking.tex
15cd10cc9759131ca68e15d5f0808163768ad26f preprints/Almost-everywhere-Fourier-convergence-in-L-log-L-September-23-2026/build/sections/01-introduction.tex
0045e1c47fedad9c536bd2950b6336d125e63a98 preprints/Almost-everywhere-Fourier-convergence-in-L-log-L-September-23-2026/build/sections/11-fourier.tex
d293387edb4dcc754c0bd5250bf2904f5fd68c69 preprints/An-Almost-Linear-Approximation-Scheme-for-Edit-Distance-September-24-2026/build/sections/01-introduction.tex
4fdd0bc87c482c0baaec360d581e2c05b0434bfc preprints/An-Almost-Linear-Approximation-Scheme-for-Edit-Distance-September-24-2026/build/sections/03-seed.tex
cca453674ba3620abbb365c3129df5e1df791791 preprints/An-Almost-Linear-Approximation-Scheme-for-Edit-Distance-September-24-2026/build/sections/04-cones.tex
5b6af5154f5184dbe1cebed794bc3de1c86db29a preprints/An-Endpoint-Gradient-Bound-for-the-Centered-Disk-Maximal-Operator-September-26-2026/build/sections/extension.tex
1fa1625568f3d4c063756341e9407656c03ac2b2 preprints/An-Endpoint-Gradient-Bound-for-the-Centered-Disk-Maximal-Operator-September-26-2026/build/sections/introduction.tex
44c15183c85f0449aaf22086d49cf445bdd0893c preprints/An-algebra-of-infinite-little-finitistic-dimension-September-23-2026/build/sections/01-introduction.tex
185e58ff67383db0818b3c00c62b266043858e84 preprints/An-algebra-of-infinite-little-finitistic-dimension-September-23-2026/build/sections/04-tensor-realization.tex
24aa86555e317b8c7e1e60893475e95ae3b65473 preprints/An-explicit-failure-of-complex-affine-space-cancellation-September-23-2026/build/sections/01-introduction.tex
02149338b12fcd6cd94044f4f7e8a8ac99e31232 preprints/An-explicit-failure-of-complex-affine-space-cancellation-September-23-2026/build/sections/07-affine-fibrations.tex
16ade5e4d1fe086adc8f7ebb012b759601471af1 preprints/Average-Sensitivity-of-Polynomial-Threshold-Functions-September-25-2026/build/sections/01-introduction.tex
f22dd2b44ec62067f8573d59640377a3b8946223 preprints/Average-Sensitivity-of-Polynomial-Threshold-Functions-September-25-2026/build/sections/06-consequences.tex
ad6b87a588d05306ce7d86afd026b99a6c557af6 preprints/Beyond-the-Square-Root-Exponent-for-Depth-Three-Boolean-Circuits-September-23-2026/build/latex/sections/00_introduction.tex
493acfc7f33f9cb6cd15065be395b2151b4e7886 preprints/Computation-under-Rapidly-Vanishing-Navier-Stokes-Forcing-September-27-2026/build/addressed.tex
11ab7ede8b2eb0f5bd203e1b24f74a328cbbe805 preprints/Computation-under-Rapidly-Vanishing-Navier-Stokes-Forcing-September-27-2026/build/alternating.tex
67b1b95a7aef4ecfd0b5b3b37892d5e178f9eae3 preprints/Exponential-PSD-rank-of-positively-shifted-matching-matrices-October-5-2026/build/source/sections/fourier-smoothing.tex
fec5073a33fa19ef8045378ca681c8f80352883d preprints/Exponential-PSD-rank-of-positively-shifted-matching-matrices-October-5-2026/build/source/sections/introduction.tex
440dd4cc51469a91adad63a23ab0869d4520cb4a preprints/Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026/build/main.tex
08008387eb04c2dc33b18946cde41cd09ea94792 preprints/Fixed-Points-of-Nonexpansive-Maps-in-Reflexive-Banach-Spaces-September-24-2026/build/sections/00-introduction.tex
6047a14443ec493096de032833626683c742a72d preprints/Geometric-Programs-for-Solenoidal-Forcing-September-27-2026/build/introduction.tex
a7642b6f80d3a96f3b38bbbf1023e152b3d96f8f preprints/Incompressible-Box-Transport-and-Finite-Computation-October-6-2026/build/balanced.tex
1aa909f39fc3b9417de71af92a75e89262535518 preprints/Incompressible-Box-Transport-and-Finite-Computation-October-6-2026/build/clocks.tex
a8c900d68ff8d0c87be12b942f2b0e6737acaf72 preprints/Incompressible-Box-Transport-and-Finite-Computation-October-6-2026/build/compact-processors.tex
5b9bbee2ef46f1dff9277b1055d48b55c79af6f7 preprints/One-Sample-Suffices-for-Matroid-Prophet-Inequalities-against-an-Almighty-Adversary-September-23-2026/build/sections/introduction.tex
81eee1d5d59215def5d4827d56dd7b59dfe7dfcb preprints/One-Sample-Suffices-for-Matroid-Prophet-Inequalities-against-an-Almighty-Adversary-September-23-2026/build/sections/secretary.tex
0c0a8931f8b8873373a76be6bf1f07b26278b260 preprints/Polynomial-Mixing-of-the-Switch-Chain-for-Every-Graphical-Degree-Sequence-September-25-2026/build/sections/introduction.tex
6efd9de2f26245732513346bb0954052a5309ce5 preprints/Polynomial-Mixing-of-the-Switch-Chain-for-Every-Graphical-Degree-Sequence-September-25-2026/build/sections/mixing.tex
0c217e9f36071e7b89efb377411afbed8681808a preprints/Prefix-Instructions-and-Incompressible-Flows-September-27-2026/build/autonomous.tex
4666c6bd828b6557a6c70955f818b53f66a114eb preprints/Prefix-Instructions-and-Incompressible-Flows-September-27-2026/build/full-boxes.tex
f205bf2bd0ce9ebe06e7923212e6693f53cf9bcd preprints/Prefix-Instructions-and-Incompressible-Flows-September-27-2026/build/planes-and-histories.tex
5b731382ca28e7ea9a0550f0d48a44ca9419dbc5 preprints/Scalar-Potentials-and-Slow-Clocks-for-Forced-Fluid-Computation-September-27-2026/build/bcs-expanded.tex
cbc8e03a3eded5d43c61f1383021a5a19e8a0600 preprints/Scalar-Potentials-and-Slow-Clocks-for-Forced-Fluid-Computation-September-27-2026/build/bcs-prefix.tex
a1a8304552835682aff7faa1360adc9dcd21838d preprints/Scalar-Potentials-and-Slow-Clocks-for-Forced-Fluid-Computation-September-27-2026/build/main-result.tex
1013299ad0f5702c6b423ef657161450ee1654e8 preprints/The-Partition-Principle-does-not-imply-Choice-September-24-2026/build/sections/conclusion.tex
918f420e1f106888a71f805bc18ba4885ad24b09 preprints/The-Partition-Principle-does-not-imply-Choice-September-24-2026/build/sections/introduction.tex
729f6ae4d776eb0f980583de0cd12d95611e2973 preprints/The-circulant-Hadamard-conjecture-September-23-2026/build/sections/introduction.tex
655fad82ad4a50e622443dd0c86aaa1bda26da67 preprints/The-entropy-rate-dimension-formula-for-self-similar-measures-on-the-line-September-24-2026/build/sections/corollaries.tex
392257edeafda857eefdd7bafc2cffcbefcf511b preprints/The-entropy-rate-dimension-formula-for-self-similar-measures-on-the-line-September-24-2026/build/sections/introduction.tex
72cde9ec995af99f8eaa8951c49453752c03bd84 preprints/The-second-Kahn-Kalai-conjecture-September-24-2026/build/source/sections/introduction.tex
e40998db9d62a7414a1bf40caf6d863140b4cd68 preprints/The-second-Kahn-Kalai-conjecture-September-24-2026/build/source/sections/trees.tex
39a7c18acbf8606b1ffe13672376bb5192a60799 preprints/Threshold-parallel-repetition-for-finite-dimensional-entangled-games-September-25-2026/build/sections/00-introduction.tex
8e4ad30dcb04b50397c661a0b8e1b70a52b8c862 preprints/Threshold-parallel-repetition-for-finite-dimensional-entangled-games-September-25-2026/build/sections/05-root-support.tex
86f2a215f49b3bb37026135aa188bf150fa1e391 preprints/Threshold-parallel-repetition-for-finite-dimensional-entangled-games-September-25-2026/build/sections/06-consequences.tex
cfb8c3d315b164d3cf00231720ff1e076981ac65 preprints/Universal-Computation-with-Eventually-Stationary-Navier-Stokes-Forcing-September-27-2026/build/main.tex
c3fd67ac8714c8be0de6d2e77b86ed1890ca27e7 preprints/Velocity-Field-Detection-of-Computation-in-Forced-Navier-Stokes-Flows-September-27-2026/build/compact.tex
6e1912a302774df668805339031cf85b23f57beb preprints/Velocity-Field-Detection-of-Computation-in-Forced-Navier-Stokes-Flows-September-27-2026/build/main.tex
486a25bd84c4400e92ae37d8702d865d4f932712 preprints/ample-rank-two-bundles-on-the-quadric-surface-without-griffiths-positive-metrics-September-24-2026/build/sections/01-introduction.tex
```
