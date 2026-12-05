# WP03 cohort 15: twenty-four-family manuscript-semantic review

Owner: [MATHFORGE #332](https://github.com/grandchallenge/MATHFORGE/issues/332). Upstream openai/math@1581d4cbdd69a0faf34b2089614fe2a814316a6a, tree 45074722c918576d65b4c8be9686c76f508ba696. Protected base ac919caf5511ae1bfdf1b13967cc3b6153135bcf. Scope: selected proposition/model correspondence only; no proof-body adjudication, promotion, or certification.

## Selection and evidence boundary

254 already admitted IDs excluded, plus separate legacy 342. Prior set including 342: 001, 002, 003, 004, 005, 006, 007, 008, 009, 010, 011, 012, 013, 015, 017, 019, 020, 021, 023, 024, 025, 026, 027, 028, 029, 030, 032, 033, 034, 036, 038, 039, 041, 042, 047, 048, 050, 051, 052, 053, 054, 056, 059, 060, 063, 064, 065, 066, 071, 073, 075, 078, 081, 083, 084, 085, 087, 090, 091, 093, 094, 096, 098, 099, 100, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 114, 115, 116, 118, 120, 121, 122, 124, 126, 127, 128, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 141, 143, 144, 145, 146, 148, 149, 150, 151, 152, 155, 156, 158, 159, 160, 161, 162, 164, 167, 168, 169, 170, 171, 173, 176, 177, 178, 179, 180, 181, 182, 183, 185, 186, 187, 188, 189, 190, 191, 192, 193, 194, 195, 196, 197, 198, 201, 202, 203, 206, 208, 211, 214, 218, 219, 221, 222, 229, 230, 231, 232, 233, 234, 235, 236, 241, 242, 243, 244, 245, 246, 247, 248, 249, 252, 253, 255, 256, 257, 259, 260, 261, 266, 267, 269, 270, 271, 272, 273, 274, 275, 276, 277, 279, 280, 281, 282, 287, 288, 289, 290, 292, 294, 295, 296, 297, 298, 299, 301, 303, 304, 306, 307, 309, 312, 314, 317, 319, 321, 322, 323, 326, 327, 328, 329, 330, 333, 334, 335, 337, 338, 341, 342, 343, 344, 345, 348, 349, 352, 353, 354, 355, 356, 358, 360, 362, 363, 366, 367, 368, 369, 370, 371, 372, 373, 374, 375, 376. 117 nonlegacy families remained; 372 total including 342. No remaining indexed WP02 revision-risk family; three withdrawn source rows have no family IDs. Impact nominations: 074, 117, 265, 325. Ambiguous stratum: up to ten remaining numbered-doc families with no source-manifest match, excluding impact nominations, ordered by manuscript count then canonical family ID: none remaining. Baseline: all 79 remaining families with at most two manuscripts excluding impact and ambiguous strata, ranked by SHA256 of UTF-8 "1581d4cb:WP03-C15:"+ID, lexicographic digest ascending, ID tie break; first 20 055, 080, 147, 040, 357, 209, 037, 204, 225, 079, 077, 165, 089, 044, 359, 129, 313, 364, 217, 284. This is a reproducible conditional stratification, not uniform across 372.

24 distinct families, 40 pinned manuscript entries, 6 numbered docs, 14 configs, 20 unique selected declarations. 18 bounded no-mapping dispositions have neither numbered doc nor direct source-path match. 12 exact-name joins to historical WP01 200-entry receipt index (8 explicit acceptance, 4 without explicit acceptance), 11 distinct receipt ledgers byte-verified. These are historical technical evidence, not semantic equivalence. No fresh Lean build. Source TeX, not rendered PDF, is compared; PDF blob identifies edition. 153 retained source files byte-verified against exact local Git objects, Git blob and SHA256 identities below. Local execution is OS-account only, not independent authentication.

All full matches are model/statement correspondence, not theorem validity. Supporting corollaries outside the selected targets are explicitly distinguished. F089 exact finite L1 cut decomposition, F129 finite-run semantics and F165 ordinary point-count drawing bridges established. F117 integrality gap is not algorithmic hardness; F359 pinched-coordinate obstruction is not the holomorphic Liouville theorem.

## 037 — The ordinary-double-point volume gap

UNFORMALIZED. Both Sep24 sources: normal complex algebraic n-fold, singular closed point, Q-Cartier K, klt near point and zero boundary; normalized volume≤2(n−1)^n, equality iff analytic ordinary double point. n=4 yields 2*3^4=162, exactly companion dimension-four principal bound; no assumption isolated, quotient or smoothable. Smooth germ volume n^n is outside singular hypothesis (n=4 gives256>162), so dropping it changes statement. Global K-semistable Q-Fano corollary additional. Missing valuations/log discrepancies, local volume infimum and analytic germ equivalence model; neither numbered scope nor direct source-path join.

- Pinned manuscript: `preprints/The-ordinary-double-point-gap-in-every-dimension-September-24-2026/paper.pdf`, Git blob `7b0292d1c5e3242b95928b28c7c26c08d596de9f`.
- Pinned manuscript: `preprints/The-normalized-volume-gap-in-dimension-four-September-24-2026/paper.pdf`, Git blob `92389fa0177bd3a6201552c318e8c4b4dc86a504`.
- Source statement: `preprints/The-ordinary-double-point-gap-in-every-dimension-September-24-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `692227fa60ce543eb6615dd57dfb1d74080f1669`).
- Source statement: `preprints/The-ordinary-double-point-gap-in-every-dimension-September-24-2026/build/sections/01-introduction.tex` (label `cor:global`, blob `692227fa60ce543eb6615dd57dfb1d74080f1669`).
- Source statement: `preprints/The-ordinary-double-point-gap-in-every-dimension-September-24-2026/build/sections/02-cone-reduction.tex` (label `inp:fourfold`, blob `01cccd074fd1dc2e5799e595f70cf0b6f77cb991`).
- Source statement: `preprints/The-normalized-volume-gap-in-dimension-four-September-24-2026/build/paper.tex` (label `thm:main`, blob `1d40f81d931acdbac50d964fd0b9ce15dd44e693`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 040 — Bloch’s conjecture for complex surfaces

UNFORMALIZED. Sep24 smooth connected projective complex surface pg=q=0, degree map integral CH0→Z is isomorphism; pg=0 alone companion Albanese isomorphism on degree-zero group, rational motivic Tate consequence under q=0. Degree map surjective by any complex closed point, but injectivity requires all degree-zero zero-cycles rationally equivalent zero. P² provides elementary positive case by lines; an elliptic curve times P¹ has pg=0 but q=1 and degree-zero classes detected by Albanese, so cannot drop q=0 in degree statement. Missing integral cycles/rational equivalence, Hodge invariants and Albanese model. No numbered scope/direct path join.

- Pinned manuscript: `preprints/Blochs-Conjecture-for-Surfaces-with-pg-equals-q-equals-0-September-24-2026/paper.pdf`, Git blob `1d0ec7929de8830b03ed264ac44ea9c375d0a96b`.
- Source statement: `preprints/Blochs-Conjecture-for-Surfaces-with-pg-equals-q-equals-0-September-24-2026/build/sections/introduction.tex` (label `thm:bloch`, blob `b08bf60fa8b593a04a2ba5efb8b43ffecf30580e`).
- Source statement: `preprints/Blochs-Conjecture-for-Surfaces-with-pg-equals-q-equals-0-September-24-2026/build/sections/introduction.tex` (label `cor:bloch-pg-zero`, blob `b08bf60fa8b593a04a2ba5efb8b43ffecf30580e`).
- Source statement: `preprints/Blochs-Conjecture-for-Surfaces-with-pg-equals-q-equals-0-September-24-2026/build/sections/introduction.tex` (label `cor:tate-motives`, blob `b08bf60fa8b593a04a2ba5efb8b43ffecf30580e`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 044 — The equivariant cohomological Hikita conjecture

UNFORMALIZED. Sep24 arbitrary quiver gauge data, commuting flavor torus F and regular stability character ν, two specified coefficient maps surjective with same kernel, canonical graded R-algebra isomorphism equivariant cohomology of Higgs variety and coordinate ring of fixed scheme in BFN Coulomb branch. Equal kernel plus surjectivity yields common quotient R/I by first isomorphism theorem; equal dimensions alone not enough, e.g. C[x]/x² and C×C same dimension but different nilpotents. Empty case zero ring explicitly. Missing quiver varieties, fixed scheme (not just fixed point set), equivariant rings and coefficient maps. No numbered scope/direct path join.

- Pinned manuscript: `preprints/The-equivariant-cohomological-Hikita-conjecture-for-arbitrary-quivers-September-24-2026/main.pdf`, Git blob `1f80f19410e774e27cf4f48a462127723c1cbf0a`.
- Source statement: `preprints/The-equivariant-cohomological-Hikita-conjecture-for-arbitrary-quivers-September-24-2026/build/sections/introduction.tex` (label `thm:main`, blob `9217752912eb62c29136b080eee532ed96fbe0c2`).
- Source statement: `preprints/The-equivariant-cohomological-Hikita-conjecture-for-arbitrary-quivers-September-24-2026/build/sections/counting.tex` (label `cor:cut-generating-ratio`, blob `9cc41acbcd938685dd08e261391018ba9c908e6b`).
- Source statement: `preprints/The-equivariant-cohomological-Hikita-conjecture-for-arbitrary-quivers-September-24-2026/build/sections/counting.tex` (label `cor:loop-isomorphism`, blob `9cc41acbcd938685dd08e261391018ba9c908e6b`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 055 — Gepner symmetry and large-volume stability on threefolds

UNFORMALIZED. Sep24 smooth quintic numerical Bridgeland stability with full numerical support, Gepner autoequivalence charge multiplication by exp(2pi i/5), slicing shift2/5 and Z(O_x)=−1. Companion on smooth projective complex threefold with K_X trivial, neighborhoods of any real B and ample H and common T, exact geometric large-volume charge −integral exp(−B−itH)ch(E)sqrt(td), full support; also corrected tilt inequality and uniform large-a tail. Five charge rotations multiply to1 and five slicing shifts to2, consistent with shift[2], but charge identity alone does not construct slicing or support. Asymptotic charge agreement not exact equality for finite t. Missing derived category, numerical K group, stability and autoequivalence models; neither source mapped.

- Pinned manuscript: `preprints/A-Gepner-stability-condition-on-every-smooth-quintic-threefold-September-24-2026/paper.pdf`, Git blob `c527574b83d0616592c0f021037413dfa11af02e`.
- Pinned manuscript: `preprints/Prescribed-large-volume-charges-on-threefolds-with-trivial-canonical-bundle-September-24-2026/paper.pdf`, Git blob `87a231d20ffa261611c96f24734eb17a5700f76f`.
- Source statement: `preprints/A-Gepner-stability-condition-on-every-smooth-quintic-threefold-September-24-2026/build/sections/introduction.tex` (label `thm:main`, blob `e95e63cb7ef019c836e7ef743b918ca28d59b71d`).
- Source statement: `preprints/Prescribed-large-volume-charges-on-threefolds-with-trivial-canonical-bundle-September-24-2026/build/01-introduction.tex` (label `thm:geometric-sector`, blob `b23b3c7a8dc4cd4281e933a8a24c8c1c1cbeef2a`).
- Source statement: `preprints/Prescribed-large-volume-charges-on-threefolds-with-trivial-canonical-bundle-September-24-2026/build/01-introduction.tex` (label `thm:uniform-inequality`, blob `b23b3c7a8dc4cd4281e933a8a24c8c1c1cbeef2a`).
- Source statement: `preprints/Prescribed-large-volume-charges-on-threefolds-with-trivial-canonical-bundle-September-24-2026/build/01-introduction.tex` (label `cor:quadratic-tail`, blob `b23b3c7a8dc4cd4281e933a8a24c8c1c1cbeef2a`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 074 — Kakeya in three and four dimensions

UNFORMALIZED. Sep23 3D Kakeya maximal operator all 0<δ<1, ε>0, uniform Cε, L³(R³) to L³(S²) norm≤Cεδ^(-ε); Sep24 arbitrary K⊂R⁴ containing unit segment in every direction, dim_H K=4, no compactness/measurability. Unit ball diameter2 contains segments in all directions and full dimension, elementary positive case; a hyperplane cannot contain a segment normal to itself. Full Hausdorff dimension does not mean positive volume; set result not maximal estimate nor transfer to another ambient dimension. Missing tube average supremum, Lebesgue and sphere norms, Hausdorff dimension model. Neither numbered scope nor source-path join; not a proof failure verdict.

- Pinned manuscript: `preprints/The-Kakeya-maximal-conjecture-in-three-dimensions-September-23-2026/paper.pdf`, Git blob `fa215607c58ade54fc6d60dec81530b33f15ab0c`.
- Pinned manuscript: `preprints/Every-four-dimensional-Kakeya-set-has-full-Hausdorff-dimension-September-24-2026/paper.pdf`, Git blob `45ec20e423db2a9c70fd6303510bac361e6e9e8a`.
- Source statement: `preprints/The-Kakeya-maximal-conjecture-in-three-dimensions-September-23-2026/build/sections/introduction.tex` (label `thm:main`, blob `ee28923937a3162955a017544a87f5bae6556cb4`).
- Source statement: `preprints/The-Kakeya-maximal-conjecture-in-three-dimensions-September-23-2026/build/sections/05-inputs.tex` (label `thm:set-input`, blob `ed56986ab92f34a3e134d59cfef5269f26a21b45`).
- Source statement: `preprints/The-Kakeya-maximal-conjecture-in-three-dimensions-September-23-2026/build/sections/05-inputs.tex` (label `thm:furstenberg-input`, blob `ed56986ab92f34a3e134d59cfef5269f26a21b45`).
- Source statement: `preprints/Every-four-dimensional-Kakeya-set-has-full-Hausdorff-dimension-September-24-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `47261a37c5661198bf8114c47dc8fce6324c7a6c`).
- Source statement: `preprints/Every-four-dimensional-Kakeya-set-has-full-Hausdorff-dimension-September-24-2026/build/sections/02-framework.tex` (label `thm:model-reduction`, blob `2cb57ede9ff053e9b3deadab92bfa544c10beb2f`).
- Source statement: `preprints/Every-four-dimensional-Kakeya-set-has-full-Hausdorff-dimension-September-24-2026/build/sections/03-comparison.tex` (label `a02:local-graph-matching`, blob `8dceecf7e3c61662f9717fb7ce400c2d146bfac4`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 077 — Fourier restriction for positively curved surfaces

UNFORMALIZED. Sep24 sphere extension E maps L∞(S²) to L^p(R³) all p>3, constants only p; companion compact smooth positively curved surface possibly smooth boundary, diagonal L^p surface→L^p(R³) for 3<p<∞, constants depend surface,p. Diagonal implies bounded-input estimate on finite-area sphere by Hölder; reverse not supplied since arbitrary L^p need not bounded. For standard surface measure constant sphere input extension proportional sin(r)/r (frequency convention rescales r), radial L^p tail integrable exactly p>3, endpoint logarithmically divergent. Missing oscillatory integral, surface measure/curvature and norm model. Neither source directly mapped.

- Pinned manuscript: `preprints/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026.pdf`, Git blob `5b13ea550428fb8701da1f40c1fb7e5820838211`.
- Pinned manuscript: `preprints/Diagonal-Fourier-extension-for-positively-curved-surfaces-in-three-dimensions-September-24-2026/Diagonal-Fourier-extension-for-positively-curved-surfaces-in-three-dimensions-September-24-2026.pdf`, Git blob `fad1f757b5f86b3e2f4a3970f1749715bdb0aede`.
- Source statement: `preprints/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026/build/sections/00-introduction.tex` (label `thm:main`, blob `5b9348ecd24bc61b5840ef2d2622342ee2770e4c`).
- Source statement: `preprints/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026/build/sections/01-geometric.tex` (label `geo:main`, blob `0422a51bdb40775b22c6a7330445906895a668b3`).
- Source statement: `preprints/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026/build/sections/05-packets.tex` (label `pkt:main`, blob `462b8ec05666fc628e3235a8ec23f695551abf6f`).
- Source statement: `preprints/Diagonal-Fourier-extension-for-positively-curved-surfaces-in-three-dimensions-September-24-2026/build/sections/00-introduction.tex` (label `thm:main`, blob `92990142d1efbc28c148e4e2d23a64ba897a6e30`).
- Source statement: `preprints/Diagonal-Fourier-extension-for-positively-curved-surfaces-in-three-dimensions-September-24-2026/build/sections/00-introduction.tex` (label `cor:schrodinger-smoothing`, blob `92990142d1efbc28c148e4e2d23a64ba897a6e30`).
- Source statement: `preprints/Diagonal-Fourier-extension-for-positively-curved-surfaces-in-three-dimensions-September-24-2026/build/sections/02-packets.tex` (label `thm:packet`, blob `c9dcdab01f79f26b37955f4f4daec183cb1c1311`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 079 — Local smoothing in three dimensions

UNFORMALIZED. Sep24 critical wave local smoothing in R³×[1,2], all ε>0, Schwartz f, L³ spacetime bound by Cε||J^ε f||₃. Need precise half-wave U and inhomogeneous Bessel J convention, not Schrödinger propagator or fixed-time estimate. Time interval positive length and integration essential; estimate with derivative loss for every ε>0 does not assert ε=0. Zero input gives zero both sides; nonzero Schwartz with Fourier localized away from origin supplies finite test. Missing operator, Sobolev and spacetime norms. No numbered scope/direct path join.

- Pinned manuscript: `preprints/Critical-local-smoothing-for-the-three-dimensional-wave-equation-September-24-2026/paper.pdf`, Git blob `a9c2f9546989909fdd4440162a3b5499b60cd25e`.
- Source statement: `preprints/Critical-local-smoothing-for-the-three-dimensional-wave-equation-September-24-2026/build/sections/00-introduction.tex` (label `thm:main`, blob `804eaec4c195708cc6fce858d8618b661e38a5e1`).
- Source statement: `preprints/Critical-local-smoothing-for-the-three-dimensional-wave-equation-September-24-2026/build/sections/02-cylinder.tex` (label `thm:cylinder`, blob `33e57fb5176fa90021dcc0b8b6a0fd9799edb29a`).
- Source statement: `preprints/Critical-local-smoothing-for-the-three-dimensional-wave-equation-September-24-2026/build/sections/03-lower-dimensional.tex` (label `low:gwz`, blob `f59db02910a79315d8f5e2768a0d3dff2d9c7e17`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 080 — The exact Sobolev endpoint for Schrödinger convergence

UNFORMALIZED. Two Sep24 endpoint Schrödinger manuscripts, n=2 s=1/3 and n≥3 s=n/(2(n+1)); for every H^s datum a single full-measure set of Lebesgue points, Gaussian regularized U_a converges uniformly for all real t∈(0,1), continuous extension to0 equals f*. Schwartz f with integrable Fourier transform has uniform Gaussian convergence by dominated convergence independent t; endpoint general f not guaranteed L¹ Fourier. Convergence for each t on t-dependent null sets is weaker than one full-measure set for uncountably many times (diagonal exceptional sets illustrate). No extra logarithmic smoothness allowed. Missing Fourier/Sobolev regularization and common exceptional-set model; no numbered scope/direct path joins.

- Pinned manuscript: `preprints/Endpoint-convergence-for-the-planar-Schrodinger-equation-September-24-2026/paper.pdf`, Git blob `6b8bf2de533d0b7bc85d9533622c78d9c18caa53`.
- Pinned manuscript: `preprints/Endpoint-pointwise-convergence-for-the-Schrodinger-equation-in-higher-dimensions-September-24-2026/paper.pdf`, Git blob `31285c2056787e9067ebc850c5f3fa0968dbe55d`.
- Source statement: `preprints/Endpoint-convergence-for-the-planar-Schrodinger-equation-September-24-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `ab2181dc6b6b6f40459573525a2576591047b2ae`).
- Source statement: `preprints/Endpoint-convergence-for-the-planar-Schrodinger-equation-September-24-2026/build/sections/05-frame.tex` (label `thm:frame`, blob `18af67e69b060a3e127623015b386e63ceab435f`).
- Source statement: `preprints/Endpoint-convergence-for-the-planar-Schrodinger-equation-September-24-2026/build/sections/08-dyadic.tex` (label `thm:distribution`, blob `f18910c728d5f61957a559da10b30b8a331fcb3e`).
- Source statement: `preprints/Endpoint-pointwise-convergence-for-the-Schrodinger-equation-in-higher-dimensions-September-24-2026/build/sections/introduction.tex` (label `m:main`, blob `efb0b0568c54d91eb40a41459313c59a96ab6bb8`).
- Source statement: `preprints/Endpoint-pointwise-convergence-for-the-Schrodinger-equation-in-higher-dimensions-September-24-2026/build/sections/endpoint.tex` (label `e:maximal`, blob `b39bb63d8fc776c5d93014c3b878b4d590d7ae5e`).
- Source statement: `preprints/Endpoint-pointwise-convergence-for-the-Schrodinger-equation-in-higher-dimensions-September-24-2026/build/sections/fractal.tex` (label `d:dz-input`, blob `f19b7384acc7701ce60a3459ed508b4e40a0bbdd`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 089 — Bounded-distortion L1 embeddings of planar and bounded-treewidth graphs

FULL_SEMANTIC_MATCH_PROVED. Two Sep23 principal statements. PlanarL1.IsPlanar injective vertices, injective continuous arcs, interiors avoid vertices and distinct unoriented edges disjoint; choosing one orientation per edge and reversing paths gives equivalence with usual topological planarity. Finite connected graph relabels to Fin n; positive symmetric edge lengths extend arbitrarily off edges. graphDistance inf all finite walks equals min simple path lengths: remove every repeated-vertex cycle without increasing length, and finite simple paths nonempty by connectivity. Treewidth model uses same simple-path inf, finite tree and bags covering vertices/edges with connected occurrence subtree, bound k on bag cardinal not width k. Any finite graph decomposition can be restricted to finite subtree spanned by witnesses for vertices/edges, preserving connected occurrences. HasL1Embedding finite-dimensional real l1 suffices for general L1, converse exactly for finite image: choose representatives of finitely many integrable functions, sort their values pointwise, write absolute pair differences as sum of consecutive sorted gaps separating the pair. Integrate each nonnegative gap for each of finitely many cuts; coefficients finite because bounded by sum of finitely many integrable absolute values. Cut-indicator coordinates weighted by these coefficients give exactly same pair distances in finite l1. Thus no distortion change and uniform C_k preserved. Simple graphs suffice for parallel positive edges by retaining shortest parallel edge and deleting loops (distance and tree-decomposition unchanged; planarity preserved). A tree embeds isometrically by weighted edge-cut indicators; an edge length0 would destroy metric separation and is excluded. Corollaries for almost-embeddability and flow-cut not separately selected.

- Pinned manuscript: `preprints/Planar-Graph-Metrics-Embed-into-L1-with-Constant-Distortion-September-23-2026/paper.pdf`, Git blob `f8af4bde3d9659911cdd6c7ec57e190d8e65c97b`.
- Pinned manuscript: `preprints/L1-Embeddings-of-Graphs-of-Bounded-Treewidth-September-23-2026/paper.pdf`, Git blob `6e36434a15b19d4f5d0e0ca345446cdd54a6f3b1`.
- Source statement: `preprints/Planar-Graph-Metrics-Embed-into-L1-with-Constant-Distortion-September-23-2026/build/sections/introduction.tex` (label `thm:main`, blob `b4d28e92e4fdce849528f8fe18d71adf00137b2f`).
- Source statement: `preprints/Planar-Graph-Metrics-Embed-into-L1-with-Constant-Distortion-September-23-2026/build/sections/main-packing.tex` (label `main:pair-separation`, blob `5982ac56f0b20acf69a7b2950aa5ad5f32903249`).
- Source statement: `preprints/Planar-Graph-Metrics-Embed-into-L1-with-Constant-Distortion-September-23-2026/build/sections/consequences.tex` (label `cor:almost-embeddable`, blob `4ae337721fada5baa53473b160e0881d0ee48cfc`).
- Source statement: `preprints/L1-Embeddings-of-Graphs-of-Bounded-Treewidth-September-23-2026/build/01-introduction.tex` (label `thm:main`, blob `9dc4fda0b1686259acec33d1e67c2e8a0897a913`).
- Source statement: `preprints/L1-Embeddings-of-Graphs-of-Bounded-Treewidth-September-23-2026/build/02-cut-laws.tex` (label `thm:markov-flow`, blob `37305e19574ff62ea248fe2b255cb94d726bffba`).
- Source statement: `preprints/L1-Embeddings-of-Graphs-of-Bounded-Treewidth-September-23-2026/build/04-perturbations.tex` (label `thm:padded`, blob `707d10eb7773f6928ee4e64c03d26c925d11c398`).
- Scope: `lean/docs/089.md` blob `0b56be5126ed5904bbb288f4d020948648bf118d`.
- Selected `OAI.PlanarL1.planar_graph_metrics_embed_L1`: config `lean/ComparatorChallenges/PlanarL1.json` blob `7f18a29b2df2cc67bc14cbadae6a87940dbf9804`; configured solution `lean/OAI/Combinatorics/PlanarL1/Embedding.lean` blob `6a5cafc6b9160f9a407372b33300b047d0fe5330`; actual declaration `lean/OAI/Combinatorics/PlanarL1/Embedding.lean` blob `6a5cafc6b9160f9a407372b33300b047d0fe5330`. Direct imports inspected: 2.

```lean
theorem planar_graph_metrics_embed_L1 : MainStatement
```

- Selected `OAI.BoundedTreewidthL1.main_theorem`: config `lean/ComparatorChallenges/BoundedTreewidthL1.json` blob `34e22e18bac3028c36613dac41ed40edc8b70537`; configured solution `lean/OAI/Combinatorics/TreewidthL1/Main.lean` blob `bc8b92a4b0aa73a24be359b4ef8f85448f544b22`; actual declaration `lean/OAI/Combinatorics/TreewidthL1/Main.lean` blob `bc8b92a4b0aa73a24be359b4ef8f85448f544b22`. Direct imports inspected: 1.

```lean
theorem main_theorem : MainStatement
```


## 117 — Uniform sparsest cut: hardness and semidefinite gaps

ASSUMPTION_GAP. Sep24 near-square-root logarithmic integrality gaps: capacity symmetric nonnegative zero diagonal, all distinct unordered pairs demand1, OPT inf over nonempty proper subsets of cut capacity divided by |B|(n−|B|), GL feasible negative type squared Euclidean distances plus triangle and pairSum=1. Euclidean dimension n sufficient for n vectors by Gram rank. Actual mainGap ∃c>0 sequence n→∞, GL>0, eventual ratio≥c sqrt(log n)/(loglog n)^3, exact proposition. Companion hardness every fixed C>1 polytime 3CNF reduction with rational capacities, positive rational a, yes OPT≤a/no OPT>Ca; not expressed by gap. Large integrality gap means one relaxation underestimates optimum, not hardness for all algorithms. For n=2 capacity w>0 both OPT and GL equal w, ratio1. Need separate finite bit encoding, polynomial reduction and promise semantics. No NP-hardness derived from SDP gap.

- Pinned manuscript: `preprints/Constant-factor-hardness-of-uniform-sparsest-cut-September-24-2026/Constant-factor-hardness-of-uniform-sparsest-cut-September-24-2026.pdf`, Git blob `6f83b2554ffb42b5edd0ef90625a708798ee5715`.
- Pinned manuscript: `preprints/Near-square-root-logarithmic-integrality-gaps-for-uniform-sparsest-cut-September-24-2026/Near-square-root-logarithmic-integrality-gaps-for-uniform-sparsest-cut-September-24-2026.pdf`, Git blob `1bed3cf04a82eac5958f91c7eb11fd92782f77b3`.
- Source statement: `preprints/Constant-factor-hardness-of-uniform-sparsest-cut-September-24-2026/build/source/sections/00-introduction.tex` (label `thm:main`, blob `9cb2c240cd895a91a2838a3eeba4cecfa0364f89`).
- Source statement: `preprints/Constant-factor-hardness-of-uniform-sparsest-cut-September-24-2026/build/source/sections/02-bit-tests.tex` (label `thm:bit-test-system`, blob `cbbc7888e100230883464f189e5275cea8262d23`).
- Source statement: `preprints/Constant-factor-hardness-of-uniform-sparsest-cut-September-24-2026/build/source/sections/05-scores.tex` (label `thm:score-gap`, blob `fca7ca0cdee1f22baa2257328036c64d7dadd288`).
- Source statement: `preprints/Near-square-root-logarithmic-integrality-gaps-for-uniform-sparsest-cut-September-24-2026/build/source/main.tex` (label `thm:main`, blob `296a6b9101c3c7202909ace704ef70ca53b32b6c`).
- Scope: `lean/docs/117.md` blob `c0a5aa25ad26baf580e0e95920348166b460e7a3`.
- Selected `OAI.UniformSparsestCut.mainGap`: config `lean/ComparatorChallenges/UniformSparsestCut.json` blob `c84a168e2692c861687b5d83bc5f136a5c854b35`; configured solution `lean/OAI/Combinatorics/SparsestCut/Main.lean` blob `ad60be7a89d0c9442500beaa8eaa77127042fabd`; actual declaration `lean/OAI/Combinatorics/SparsestCut/Main.lean` blob `ad60be7a89d0c9442500beaa8eaa77127042fabd`. Direct imports inspected: 1.

```lean
theorem mainGap :
    ∃ c : ℝ, 0 < c ∧
      ∃ n : ℕ → ℕ, ∃ C : (j : ℕ) → Capacity (n j),
        (∀ j, 2 ≤ n j) ∧
        Tendsto n atTop atTop ∧
        (∀ j, 0 < glValue (C j)) ∧
        ∀ᶠ j in atTop,
          c * Real.sqrt (Real.log (n j : ℝ)) / (Real.log (Real.log (n j : ℝ))) ^ 3 ≤
            OPT (C j) / glValue (C j)
```


## 129 — Exponential state costs for two-way automata

FULL_SEMANTIC_MATCH_PROVED. Both Sep25 principals. TwoWayAutomata.Model tape Fin(length+2), two endmarkers, read-only transition relation Q×moves, start left, finite reflexive-transitive run reaches accepting state, head remains within tape. Relabel finite state set by Fin cardinal; illegal outward moves removed without affecting runs. Source language product all binary relations in path order, foldr composition identity empty word; membership equivalent to existence chain of successive edges by induction. Fin(n−2) has same alphabet as H of size n−2; explicit_family_main exactly n-state source plus all complement machines ≥(1/2)2^floor((n−4)/127)−1, and deterministic bound ≥(1/2)2^floor((n−4)/127) for n≥131 (natural subtraction nonnegative). OneWayLiveness.Model BRel product same existential chain, finite alphabet, NMachine and DMachine finite configuration, left/stay/right legal, FiniteRun positive flag transitive vs reflexive-transitive, both source acceptance conventions. main_theorem h≥2 gives h+3 no-left machine for both and 2^floor((h−2)/31)≤4(s+2)^2 or 4(s+1)^2. Empty word accepted by liveness because identity nonempty, any word containing empty relation rejected; nondeterministic all-path rejection not a complement construction. Alphabet size grows as 2^(h²); no fixed-alphabet exponential result asserted. Lower bound is states, not time.

- Pinned manuscript: `preprints/An-exponential-state-lower-bound-for-two-way-nondeterministic-complementation-September-25-2026/paper.pdf`, Git blob `c3e8eb27243c6ea785a6f66dbc23f6cd0f3a0cc5`.
- Pinned manuscript: `preprints/An-exponential-two-way-deterministic-state-lower-bound-for-one-way-liveness-September-25-2026/main.pdf`, Git blob `b2d29b289e89aed7560a9657075ec2c07c4c1779`.
- Source statement: `preprints/An-exponential-state-lower-bound-for-two-way-nondeterministic-complementation-September-25-2026/build/sections/introduction.tex` (label `main:theorem`, blob `aff1d003159d7925cd00dc4734242ba4f5f422ec`).
- Source statement: `preprints/An-exponential-state-lower-bound-for-two-way-nondeterministic-complementation-September-25-2026/build/sections/automata.tex` (label `auto:determinization`, blob `33dbd8a8d4c37bd62bfa16a01964f416cb0716a4`).
- Source statement: `preprints/An-exponential-state-lower-bound-for-two-way-nondeterministic-complementation-September-25-2026/build/sections/diagrams.tex` (label `amp:image`, blob `dafe8ecbf5525327f0f360d943c874f58275f516`).
- Source statement: `preprints/An-exponential-two-way-deterministic-state-lower-bound-for-one-way-liveness-September-25-2026/build/sections/introduction.tex` (label `thm:main`, blob `dfdb874773c1cbe0a5297416633424908c16c336`).
- Source statement: `preprints/An-exponential-two-way-deterministic-state-lower-bound-for-one-way-liveness-September-25-2026/build/sections/introduction.tex` (label `cor:no-polynomial`, blob `dfdb874773c1cbe0a5297416633424908c16c336`).
- Source statement: `preprints/An-exponential-two-way-deterministic-state-lower-bound-for-one-way-liveness-September-25-2026/build/sections/machines.tex` (label `thm:machine-diagrams`, blob `f4a51079fd327b79fc339842dbbc6ebcce573a9c`).
- Scope: `lean/docs/129.md` blob `dc34a9572574ac4fab4027a5a18a103e71e4021e`.
- Selected `OAI.TwoWayComplementation.complementation_lower_bound_finite`: config `lean/ComparatorChallenges/TwoWayComplementation.json` blob `0c7fe26768a254f5e5e7828a18ecefb1fd718e0f`; configured solution `lean/OAI/Combinatorics/TwoWayAutomata/Main.lean` blob `39e982dc1acba2a325614b46a90922a4d59c2643`; actual declaration `lean/OAI/Combinatorics/TwoWayAutomata/Main.lean` blob `39e982dc1acba2a325614b46a90922a4d59c2643`. Direct imports inspected: 2.

```lean
theorem complementation_lower_bound_finite (n : ℕ) (hn : 4 ≤ n) :
    ∃ A : TwoNFA (SetRel (Fin (n - 2)) (Fin (n - 2))) (Fin n),
      ∀ (Q : Type*) [Fintype Q], ∀ B : TwoNFA (SetRel (Fin (n - 2)) (Fin (n - 2))) Q,
        B.language = A.languageᶜ →
          (1 / 2 : ℝ) * 2 ^ ((n - 4) / 127) - 1 ≤ (Fintype.card Q : ℝ)
```

- Selected `OAI.TwoWayComplementation.explicit_family_main`: config `lean/ComparatorChallenges/TwoWayDeterminization.json` blob `d46cc55595f3c3a741ed4a568a22992dabff831a`; configured solution `lean/OAI/Combinatorics/TwoWayAutomata/ExplicitFamily.lean` blob `89d9abada59ed8333aac1e8132bc39db08afcd2c`; actual declaration `lean/OAI/Combinatorics/TwoWayAutomata/ExplicitFamily.lean` blob `89d9abada59ed8333aac1e8132bc39db08afcd2c`. Direct imports inspected: 1.

```lean
theorem explicit_family_main (n : ℕ) (hn : 4 ≤ n) :
    ∃ A : TwoNFA (SetRel (Fin (n - 2)) (Fin (n - 2))) (Fin n),
      A.language = sourceLanguage (Fin (n - 2)) ∧
      (∀ (Q : Type*) [Fintype Q],
        ∀ B : TwoNFA (SetRel (Fin (n - 2)) (Fin (n - 2))) Q,
        B.language = A.languageᶜ →
          (1 / 2 : ℝ) * 2 ^ ((n - 4) / 127) - 1 ≤ (Fintype.card Q : ℝ)) ∧
      (131 ≤ n → ∀ (Q : Type*) [Fintype Q],
        ∀ D : TwoNFA (SetRel (Fin (n - 2)) (Fin (n - 2))) Q,
        D.Deterministic → D.language = A.language →
          (1 / 2 : ℝ) * 2 ^ ((n - 4) / 127) ≤ (Fintype.card Q : ℝ))
```

- Selected `OAI.OneWayLiveness.main_theorem`: config `lean/ComparatorChallenges/OneWayLiveness.json` blob `e3fe278de13820ccc5e916115e9426aff2b8fb5d`; configured solution `lean/OAI/Combinatorics/Automata/Main.lean` blob `a039744c40e96e7e52f8ac71847c3aafd5cb96c8`; actual declaration `lean/OAI/Combinatorics/Automata/Main.lean` blob `a039744c40e96e7e52f8ac71847c3aafd5cb96c8`. Direct imports inspected: 2.

```lean
theorem main_theorem (h : ℕ) (hh : 2 ≤ h) :
    (∃ N : NMachine (Alphabet h) (h + 3), N.NoLeft ∧
      ∀ positive : Bool, N.Recognizes positive (OWL h)) ∧
    (∀ (positive : Bool) (s : ℕ) (D : DMachine (Alphabet h) s),
      D.Recognizes positive (OWL h) →
      2 ^ ((h - 2) / 31) ≤ 4 * (s + if positive then 2 else 1) ^ 2)
```


## 147 — The near-boundary Birkhoff conjecture

UNFORMALIZED. Both Sep24 billiard manuscripts bounded strictly convex smooth planar domain with positive curvature; physical continuous caustic collar implies ellipse, phase-space invariant open annulus containing near-boundary strip foliated by individually invariant essential simple closed curves via homeomorphism also implies ellipse and analytic physical collar. A circle supplies invariant concentric caustics (and invariant reflection-angle levels). A single invariant curve or Cantor collection is not continuous foliation of collar; analytic regularity is a conclusion, not premise. Missing billiard reflection map, phase vs physical collar and boundary geometry. Neither numbered scope nor direct source-path mapping.

- Pinned manuscript: `preprints/Continuous-Phase-Foliations-Create-Analytic-Caustic-Collars-September-24-2026/paper.pdf`, Git blob `fc5dbaf0e501edc752baefe01680d1b1a08de2d2`.
- Pinned manuscript: `preprints/Rigidity-of-Smooth-Billiards-with-a-Continuous-Caustic-Collar-September-24-2026/paper.pdf`, Git blob `01c557652f1f2fdfd2a91781a6fda2301eedbdee`.
- Source statement: `preprints/Continuous-Phase-Foliations-Create-Analytic-Caustic-Collars-September-24-2026/build/sections/introduction.tex` (label `thm:main`, blob `6df55b7cbefdcad5ca5ffbad7406047de56f3878`).
- Source statement: `preprints/Continuous-Phase-Foliations-Create-Analytic-Caustic-Collars-September-24-2026/build/sections/introduction.tex` (label `thm:nb-rigidity`, blob `6df55b7cbefdcad5ca5ffbad7406047de56f3878`).
- Source statement: `preprints/Continuous-Phase-Foliations-Create-Analytic-Caustic-Collars-September-24-2026/build/sections/introduction.tex` (label `thm:collar-regularity`, blob `6df55b7cbefdcad5ca5ffbad7406047de56f3878`).
- Source statement: `preprints/Rigidity-of-Smooth-Billiards-with-a-Continuous-Caustic-Collar-September-24-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `828a77b83fabf6f036f8f0f1c72ebadeb0174440`).
- Source statement: `preprints/Rigidity-of-Smooth-Billiards-with-a-Continuous-Caustic-Collar-September-24-2026/build/sections/02-analytic.tex` (label `thm:analytic`, blob `f601f0cc7a902f321e13d2624f6da2c4c02fbc4a`).
- Source statement: `preprints/Rigidity-of-Smooth-Billiards-with-a-Continuous-Caustic-Collar-September-24-2026/build/sections/02-analytic.tex` (label `ana:analytic-action-interface`, blob `f601f0cc7a902f321e13d2624f6da2c4c02fbc4a`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 165 — The Harary–Hill and Zarankiewicz crossing-number formulas

FULL_SEMANTIC_MATCH_PROVED. Both Sep23 ordinary unrestricted crossing point formulas. CompleteCrossing.Graph complete edges indexed ordered pairs i<j once per unordered edge, vertices Fin n; Crossing bipartite vertices Fin m⊕Fin n, edges pair. Both ContinuousDrawing structures exactly injective vertex locations and simple continuous paths whose interiors avoid all vertices; AdmissibleDrawing finite interior meeting points, local open partial homeomorphism to axes, no triple meetings. Local disk convention equivalent by restriction of any open chart to small disk around origin; inverse supplies converse. Counting finite set spatial points counts repeated meetings separately, not pair count or parity. Finite drawings with generic vertex positions and straight segments supply nonempty feasible class (avoid finitely many algebraic degeneracy conditions); natural infimum equals min. Actual hill product floor factors divided4; n≥3, one zero factor for n=3, for n≥4 for n=2r the four factors are r,r−1,r−1,r−2 and for n=2r+1 they are r,r,r−1,r−1. In the even case either r−1 is even or both r and r−2 are even; in the odd case one of r,r−1 is even and repeated. Hence product divisible4. axisPairs r=(r/2)*((r−1)/2) exactly d_r for r≥1; mainTarget existence and all-drawing lower bound equivalent min formula. K3/K4 planar zero, K5 formula1; K1,n star and K2,n planar zero, K3,3 formula1. No restriction to straight edges, pages or adjacent-crossing-free drawings. This is semantic correspondence, not proof of lower bounds.

- Pinned manuscript: `preprints/The-crossing-number-of-complete-graphs-September-23-2026/paper.pdf`, Git blob `4ea5cd8f0845ea07b76aea32d2d97fe48458a0dd`.
- Pinned manuscript: `preprints/The-crossing-number-of-complete-bipartite-graphs-September-23-2026/paper.pdf`, Git blob `e65c455a31996585dc539ae5a5662676dd906d59`.
- Source statement: `preprints/The-crossing-number-of-complete-graphs-September-23-2026/build/main.tex` (label `thm:main`, blob `826c79722317e701a7c77e9dcc0bb5e082f2bc39`).
- Source statement: `preprints/The-crossing-number-of-complete-graphs-September-23-2026/build/main.tex` (label `cor:lower`, blob `826c79722317e701a7c77e9dcc0bb5e082f2bc39`).
- Source statement: `preprints/The-crossing-number-of-complete-bipartite-graphs-September-23-2026/build/sections/introduction.tex` (label `thm:main`, blob `27c501ed2b5c4fa6dd424ef44905a239407376c2`).
- Source statement: `preprints/The-crossing-number-of-complete-bipartite-graphs-September-23-2026/build/sections/subspaces.tex` (label `cor:rank-sum`, blob `dcdce1c0b38ed69524f84d4b43c7eeb3953891bc`).
- Scope: `lean/docs/165.md` blob `d1c66893a3231ff441debc59f677bc027e6eea99`.
- Selected `OAI.Paper170.complete_graph_crossing_number`: config `lean/ComparatorChallenges/CompleteCrossing.json` blob `8e931afb1b13bd75b052f905bff8a63069008000`; configured solution `lean/OAI/Combinatorics/CompleteCrossing/Main.lean` blob `bbb76af01755a1712567b4d96e46c05b0c60fbb3`; actual declaration `lean/OAI/Combinatorics/CompleteCrossing/Main.lean` blob `bbb76af01755a1712567b4d96e46c05b0c60fbb3`. Direct imports inspected: 6.

```lean
theorem complete_graph_crossing_number (n : ℕ) (hn : 3 ≤ n) :
    ordinaryCrossingNumber (completeGraph n) = hill n
```

- Selected `OAI.Zarankiewicz.mainTarget_proof`: config `lean/ComparatorChallenges/BipartiteCrossing.json` blob `d943a307d1bffd61b2457303c63fffe8a1d5413e`; configured solution `lean/OAI/Combinatorics/Crossing/Main.lean` blob `778413f96c7ed0f659a9067dcedc4c1cd2806e31`; actual declaration `lean/OAI/Combinatorics/Crossing/Main.lean` blob `778413f96c7ed0f659a9067dcedc4c1cd2806e31`. Direct imports inspected: 1.

```lean
theorem mainTarget_proof : MainTarget
```


## 204 — Tensor saturation for even spin groups

UNFORMALIZED. Sep24 Spin(2n), n≥2, dominant integral weights λ,μ,ν with sum in D_n root lattice, for every positive integer N invariant tensor nonzero iff scaled invariant tensor nonzero. Trivial weights give trivial representation for all N; N=1 tautology; zero N excluded. Root lattice condition prevents central-character obstruction, and nonzero tensor invariant requires product central character trivial; does not reduce claim to weight addition alone. Missing highest-weight representation, root lattice and invariant multiplicity bridge. No numbered scope/direct path join.

- Pinned manuscript: `preprints/Tensor-Saturation-for-Even-Spin-Groups-September-24-2026/Tensor-Saturation-for-Even-Spin-Groups-September-24-2026.pdf`, Git blob `9ae5ae5fd3e30470da41a40f4f2dd09a8f798aed`.
- Source statement: `preprints/Tensor-Saturation-for-Even-Spin-Groups-September-24-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `40979e08f21c5ed6444793d4a9cda979f20dad19`).
- Source statement: `preprints/Tensor-Saturation-for-Even-Spin-Groups-September-24-2026/build/sections/02-real-schedules.tex` (label `real:blocker`, blob `69c68c454ba80d3a5f0db96e158f78984b89aa8f`).
- Source statement: `preprints/Tensor-Saturation-for-Even-Spin-Groups-September-24-2026/build/sections/03-lattice-continuation.tex` (label `thm:integral-schedule`, blob `d046db0787c06852685b9aa2748c54ef1ecd322d`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 209 — Integral counterexamples to Gersten’s conjecture

UNFORMALIZED. Sep25 V integers in degree8 unramified Q5 extension, A=localization V[x,y]/(5+x^4+y^4) at (5,x,y), regular local dimension2, nonzero integral K5 kernel to fraction field. Sep26 distinct degree3 regular local mixed(0,5) ring with uniformizer in m², class restricts zero to fraction field yet nonzero mod5 in G3(A[1/π];Z/5), implies class nonzero. Relation 5=−x^4−y^4 shows ramification in first example, unlike unramified regular local hypothesis. Zero class cannot witness noninjectivity; rationalized vanishing not enough for integral class. Need exact localization, regularity, K/G groups and restriction maps; no numbered scope/direct path join.

- Pinned manuscript: `preprints/An-Integral-Counterexample-to-Gerstens-Conjecture-September-25-2026/An-Integral-Counterexample-to-Gerstens-Conjecture-September-25-2026.pdf`, Git blob `19381cd254c4633375cbe4e5905bd13c5417571b`.
- Pinned manuscript: `preprints/An-Integral-Degree-Three-Gersten-Counterexample-September-26-2026/paper.pdf`, Git blob `7b38efeae4055c3eeda0a0f55086e02f038b7193`.
- Source statement: `preprints/An-Integral-Counterexample-to-Gerstens-Conjecture-September-25-2026/build/source/sections/introduction.tex` (label `thm:main`, blob `bfa484b7aac4c34654164ddf71e07f6f79752003`).
- Source statement: `preprints/An-Integral-Degree-Three-Gersten-Counterexample-September-26-2026/build/sections/introduction.tex` (label `thm:main`, blob `7e821ea004673a656fdad39c0b3ba47fa1ab685c`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 217 — The low-temperature Sherrington–Kirkpatrick fluctuation law

UNFORMALIZED. Both Sep24 SK low-temperature papers for each fixed β>1 independent Gaussian couplings. Fluctuation scale sd(F_n)=n^(1/6+o(1)), variance n^(1/3+o(1)) and two-sided typical absolute deviations; companion normalized centered log partition law converges all integers to nondegenerate mean0 variance1 distribution with exponential moment and unique specified moments, unnormalized n^(-1/6) fluctuation moments converge at polynomial rates and a2>0. Variance exponent alone neither gives limiting normalized law nor lower bound in probability (rare spikes can dominate variance). Gaussian and symmetric two-point variables both mean0 variance1 but different laws. Need exact partition normalization, disorder and limiting moment definitions. No numbered scope or direct path join.

- Pinned manuscript: `preprints/The-low-temperature-Sherrington-Kirkpatrick-free-energy-limiting-law-September-24-2026/The-low-temperature-Sherrington-Kirkpatrick-free-energy-limiting-law-September-24-2026.pdf`, Git blob `d03c1dcd860f88791173f53940e369cfdf80ac6a`.
- Pinned manuscript: `preprints/The-low-temperature-Sherrington-Kirkpatrick-fluctuation-scale-September-24-2026/The-low-temperature-Sherrington-Kirkpatrick-fluctuation-scale-September-24-2026.pdf`, Git blob `bc118998137360b38f0e72011795572b7677046f`.
- Source statement: `preprints/The-low-temperature-Sherrington-Kirkpatrick-free-energy-limiting-law-September-24-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `7b27a49e9fcc96d5ffe6cca6395d4bd062eb765a`).
- Source statement: `preprints/The-low-temperature-Sherrington-Kirkpatrick-free-energy-limiting-law-September-24-2026/build/sections/01-introduction.tex` (label `thm:moments`, blob `7b27a49e9fcc96d5ffe6cca6395d4bd062eb765a`).
- Source statement: `preprints/The-low-temperature-Sherrington-Kirkpatrick-free-energy-limiting-law-September-24-2026/build/sections/01-introduction.tex` (label `cor:skcw`, blob `7b27a49e9fcc96d5ffe6cca6395d4bd062eb765a`).
- Source statement: `preprints/The-low-temperature-Sherrington-Kirkpatrick-fluctuation-scale-September-24-2026/build/sections/introduction.tex` (label `thm:main`, blob `2f7b4fbadef54cde6a70c207228b57f365e361ea`).
- Source statement: `preprints/The-low-temperature-Sherrington-Kirkpatrick-fluctuation-scale-September-24-2026/build/sections/foundations.tex` (label `cor:found-source-bounds`, blob `765935aca07d7956d1d60f65720b3b3560cbbd6f`).
- Source statement: `preprints/The-low-temperature-Sherrington-Kirkpatrick-fluctuation-scale-September-24-2026/build/sections/profile.tex` (label `prof:direct-profile`, blob `7389931f80f4512f460120dd360452d701575779`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 225 — Gaussian free field limits throughout the balanced six-vertex regime

UNFORMALIZED. Sep23 balanced six-vertex regime c∈(0,2], prescribed iterated torus limit and arbitrary positive δ→0; zero-total-mass compact finite-energy signed test measures yield centered Gaussian joint law covariance σ(c)^2 E, σ²=2/arccos(1−c²/2)=1/arcsin(c/2), tightness and convergence in named negative-regularity restriction spaces modulo constants. Identity uses cos(2arcsin x)=1−2x² on x∈(0,1]; c=2 gives2/pi, c→0 divergence consistent with exclusion of zero. A constant height shift vanishes against zero-mass test; pointwise values of GFF not asserted. Finite-dimensional convergence alone not tightness in specified spaces. Missing balanced lattice law, field normalization, topology and covariance energy. No numbered scope/direct path join.

- Pinned manuscript: `preprints/The-Gaussian-free-field-limit-of-the-balanced-six-vertex-model-with-variance-multiplier-1-over-arcsin-c-over-2-September-23-2026/The-Gaussian-free-field-limit-of-the-balanced-six-vertex-model-with-variance-multiplier-1-over-arcsin-c-over-2-September-23-2026.pdf`, Git blob `52a0f91506dd497f5b3334420f6dc3d6b9cdb95d`.
- Source statement: `preprints/The-Gaussian-free-field-limit-of-the-balanced-six-vertex-model-with-variance-multiplier-1-over-arcsin-c-over-2-September-23-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `e09004eca55aedd1fea979ef91de722e2f2ab5fa`).
- Source statement: `preprints/The-Gaussian-free-field-limit-of-the-balanced-six-vertex-model-with-variance-multiplier-1-over-arcsin-c-over-2-September-23-2026/build/sections/02-finite-rows.tex` (label `cor:finite-word-expansion`, blob `3ee4066e4268b93683d13f93dc956754e20f051e`).
- Source statement: `preprints/The-Gaussian-free-field-limit-of-the-balanced-six-vertex-model-with-variance-multiplier-1-over-arcsin-c-over-2-September-23-2026/build/sections/07-probabilistic-endgame.tex` (label `cor:neutral-blocks`, blob `8a18e4e999025e674e69672570de7b90e21b544a`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 265 — Area laws and tensor networks for two-dimensional gapped systems

UNFORMALIZED. Two Sep24 principal results: finite induced square-lattice domains, local dimension q, finite range R and bound J, unique normalized ground state and H−E0 I≥Δ(I−|Ω><Ω|), uniform entropy bound C(q,R,J,Δ)|∂_Λ A| for every subset. Companion nearest-neighbor L×L grid, q≥2,J,Δ fixed, existence normalized PEPS approximation up to global phase within L^(-1), maximum bond dimension≤CL^c; not runtime construction. Product ground state of onsite projector Hamiltonian has uniform gap and zero entanglement, PEPS bond1. General PEPS of polynomial bond dimension only gives entropy upper bound O(boundary log L) for exact PEPS, not constant area coefficient; approximation adds continuity error. Global gap not a local term gap. Missing Hamiltonian/entropy and tensor network contraction/approximation model; neither manuscript mapped.

- Pinned manuscript: `preprints/A-two-dimensional-area-law-from-a-global-spectral-gap-September-24-2026/paper.pdf`, Git blob `cee680ce4a9f6c0fd3720d98c02df7851c484c86`.
- Pinned manuscript: `preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/paper.pdf`, Git blob `3bed201ddbfda11fc739132b7603692a4fb4c6df`.
- Source statement: `preprints/A-two-dimensional-area-law-from-a-global-spectral-gap-September-24-2026/build/sections/00-introduction.tex` (label `thm:area`, blob `7358b19bfe22251ce7156c86b46ea7e8adde373a`).
- Source statement: `preprints/A-two-dimensional-area-law-from-a-global-spectral-gap-September-24-2026/build/sections/00-introduction.tex` (label `cor:rectangles`, blob `7358b19bfe22251ce7156c86b46ea7e8adde373a`).
- Source statement: `preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/build/sections/00-introduction.tex` (label `thm:main`, blob `0f6f4dcdd46d9e764b4f1e52718bf330cdc4313a`).
- Source statement: `preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/build/sections/04-compression.tex` (label `thm:compression`, blob `a00953562b5176b746cf6efafc6061e93153f908`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 284 — The optimal quartic separation between randomized and quantum queries

UNFORMALIZED. Oct5 total Boolean functions, optimal power α_tot=4: uniform quartic upper bound R(f)=O((1+Q(f))^4); for each fixed k≥2 and all sufficiently large powers of4 m, total F_{k,m} with Q≤C_k sqrt(m)(log m)^b_k and R≥c_k m^(2−1/k)/(log m)^2. Any exponent a<4 with a≥0 choose k so 2−1/k>a/2, ratio R/(1+Q)^a grows as positive power divided by polylog; no assertion one fixed family attains exact quartic ratio. Constant function has zero queries; 1+Q handles it. Partial promise functions excluded; gate time not query complexity. Missing bounded-error randomized and quantum oracle model, no numbered scope/direct path join.

- Pinned manuscript: `preprints/A-Nearly-Quartic-Separation-Between-Randomized-and-Quantum-Query-Complexity-October-5-2026/quartic-query-separation.pdf`, Git blob `a8c41d95df0e13c54d4df81b7dc547860788034b`.
- Source statement: `preprints/A-Nearly-Quartic-Separation-Between-Randomized-and-Quantum-Query-Complexity-October-5-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `8a0b208fb30ff4a92d5c352e6caf5dfac02f9b0c`).
- Source statement: `preprints/A-Nearly-Quartic-Separation-Between-Randomized-and-Quantum-Query-Complexity-October-5-2026/build/sections/06-upper-bound.tex` (label `thm:quartic-upper`, blob `d25b3bb787f1a85fe9e4cbd2c0eef87b9d7aa4e3`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 313 — Finite generation for the $`K(n)`$-local sphere

UNFORMALIZED. Sep24 every prime p, height n≥1, integer degree t, π_t L_{K(n)} S_p^wedge finitely generated Z_p-module; equivalent all finite p-local spectra. Finite spectra built from finite cells and retracts; exact localization and long exact sequences plus Noetherian Z_p transfer finite generation under finite cofibers and retracts, reverse take sphere. Finitely generated not finite underlying set (Z_p itself), not uniform number of generators across t. Missing chromatic localization, completed sphere, module structure and homotopy groups. No numbered scope/direct path join.

- Pinned manuscript: `preprints/Finite-generation-for-the-Kn-local-sphere-September-24-2026/Finite-generation-for-the-Kn-local-sphere-September-24-2026.pdf`, Git blob `fd7fca7e9141acfbf7edef36acfbe8338630fac4`.
- Source statement: `preprints/Finite-generation-for-the-Kn-local-sphere-September-24-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `750821ae9fe638cb785b798492b451900c961a8e`).
- Source statement: `preprints/Finite-generation-for-the-Kn-local-sphere-September-24-2026/build/sections/04-completed-tower.tex` (label `thm:tower-comparison`, blob `c1cf1288c77bdbfde6dee607ffdb6c51399649a4`).
- Source statement: `preprints/Finite-generation-for-the-Kn-local-sphere-September-24-2026/build/sections/06-independent-tuples.tex` (label `thm:ind-comparison`, blob `e2a585ad3692f014490f83df2d3d302d416ed916`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 325 — The complete Crouzeix conjecture

PROPOSITION_LEVEL_ALIGNMENT. Two Sep26/Sep23 manuscripts. DirectCrouzeix and CompleteCrouzeix models both scoped L2Operator matrix norm, W(A) image of unit sphere under inner(u,Au), compact nonempty for n>0; polynomialValue sum z^k B_k, tensorEvaluation/polynomialAt sum A^k⊗B_k, rangeMaximum supremum of continuous norm on compact W(A), attained. UniversalBound2 and uniform_sharpness give exact finite complete inequality and optimal constant. Witness A=[[0,2],[0,0]], scalar P=z: numerical range closed unit disk by |2 conj(u1)u2|≤1 and all radii/phases attained, norm A=2. StructuralCrouzeix.FullEndpoint includes admissible domains, conformal coordinates, strict feasibility, minimizing H with κ≤2, S=sqrt H, D contraction and spectral radius<1, common positive normalized continuous boundary representation all m and analytic v. CrouzeixHilbert.hilbert includes compact convex numerical closure, spectrum inclusion, polynomial, holomorphic and rational evaluations and sharpness, separate zero space. Need exact admissible analytic Jordan domain and conformal coordinate definitions, functional calculus contour and operator Hilbert tensor norm model bridge across structural/Hilbert modules before full family classification. Scalar inequality alone does not establish uniform matrix levels or common positive representation; polynomial bound alone not attained minimizing metric. Do not conflate selected structural reference theorem with independent proof verification.

- Pinned manuscript: `preprints/A-direct-proof-of-the-complete-Crouzeix-inequality-September-26-2026/paper.pdf`, Git blob `4c31f3b1138c65a146c06f79f77328b6adc41d81`.
- Pinned manuscript: `preprints/The-complete-Crouzeix-theorem-September-23-2026/paper.pdf`, Git blob `db3dde4f910d9bd2f291dd427d3bfefb2a602388`.
- Source statement: `preprints/A-direct-proof-of-the-complete-Crouzeix-inequality-September-26-2026/build/main.tex` (label `thm:main`, blob `5976502d77febf477933f36f6205c6e1aa6370ae`).
- Source statement: `preprints/A-direct-proof-of-the-complete-Crouzeix-inequality-September-26-2026/build/main.tex` (label `thm:domain`, blob `5976502d77febf477933f36f6205c6e1aa6370ae`).
- Source statement: `preprints/A-direct-proof-of-the-complete-Crouzeix-inequality-September-26-2026/build/main.tex` (label `lem:faber`, blob `5976502d77febf477933f36f6205c6e1aa6370ae`).
- Source statement: `preprints/The-complete-Crouzeix-theorem-September-23-2026/build/main.tex` (label `thm:structural`, blob `2ace452c83a9ceb994a87ae9009441706d90a961`).
- Source statement: `preprints/The-complete-Crouzeix-theorem-September-23-2026/build/main.tex` (label `thm:representation`, blob `2ace452c83a9ceb994a87ae9009441706d90a961`).
- Source statement: `preprints/The-complete-Crouzeix-theorem-September-23-2026/build/main.tex` (label `cor:polynomial`, blob `2ace452c83a9ceb994a87ae9009441706d90a961`).
- Scope: `lean/docs/325.md` blob `cd4d083eceaf63a4ababffa7a7b43a993c21be54`.
- Selected `OAI.DirectCrouzeix.complete_crouzeix`: config `lean/ComparatorChallenges/DirectCrouzeix.json` blob `0bcbfcbef94caf448a99232ee99a40e63bf33311`; configured solution `lean/OAI/Analysis/DirectCrouzeix/Main.lean` blob `23098f404746a3bf96350d6622af5765bcd814ac`; actual declaration `lean/OAI/Analysis/DirectCrouzeix/CompleteBound.lean` blob `a504007c267984cb20e977b0e8c31c4198bad757`. Direct imports inspected: 1.

```lean
theorem complete_crouzeix : UniversalBound 2
```

- Selected `OAI.DirectCrouzeix.uniform_sharpness`: config `lean/ComparatorChallenges/DirectCrouzeix.json` blob `0bcbfcbef94caf448a99232ee99a40e63bf33311`; configured solution `lean/OAI/Analysis/DirectCrouzeix/Main.lean` blob `23098f404746a3bf96350d6622af5765bcd814ac`; actual declaration `lean/OAI/Analysis/DirectCrouzeix/Sharpness.lean` blob `ce4fdab0ae6bbffc28e00c45fa06975152b47d1f`. Direct imports inspected: 1.

```lean
theorem uniform_sharpness (c : ℝ) (hc : UniversalBound c) : 2 ≤ c
```

- Selected `OAI.CompleteCrouzeix.main`: config `lean/ComparatorChallenges/CompleteCrouzeix.json` blob `47699d55d822203bab4d0db311da402009bfd4c8`; configured solution `lean/OAI/Analysis/NumericalRange/Main.lean` blob `efa3c8b2063e4cb282059ec21521635deffcc150`; actual declaration `lean/OAI/Analysis/NumericalRange/Main.lean` blob `efa3c8b2063e4cb282059ec21521635deffcc150`. Direct imports inspected: 1.

```lean
theorem main : UniversalBound 2 ∧ ∀ C : ℝ, UniversalBound C → 2 ≤ C
```

- Selected `OAI.StructuralCrouzeixReference.challenge`: config `lean/ComparatorChallenges/StructuralCrouzeix.json` blob `40f6557d32d962f5fe44891a756eae44959dd320`; configured solution `lean/OAI/Analysis/StructuralCrouzeix/Endpoint.lean` blob `9da30a18756928338f04aeaede68daaeda142431`; actual declaration `lean/OAI/Analysis/StructuralCrouzeix/Endpoint.lean` blob `9da30a18756928338f04aeaede68daaeda142431`. Direct imports inspected: 2.

```lean
theorem challenge : StructuralCrouzeix.FullEndpoint ∧
    StructuralCrouzeix.IsAdmissible (Metric.ball (0 : ℂ) 1)
```

- Selected `OAI.CrouzeixHilbert.hilbert`: config `lean/ComparatorChallenges/CrouzeixHilbert.json` blob `1848f645b0e34840c0e11bfb15e6e0b1cd951a7b`; configured solution `lean/OAI/Analysis/Crouzeix/Main.lean` blob `5b8c7ebb301abe2ab64237d26ca6804f8d0bd3b7`; actual declaration `lean/OAI/Analysis/Crouzeix/HilbertInequality.lean` blob `3ec5023a5dbbe5014009393204da74d3fac90deb`. Direct imports inspected: 2.

```lean
theorem hilbert (H : Type u) [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    [CompleteSpace H] (A : Operator H) :
    (Nontrivial H → NonzeroConclusion A) ∧
    (Subsingleton H → ZeroConclusion A) ∧ SharpConstant
```

- Selected `OAI.HilbertCrouzeix.numericalClosure_geometry`: config `lean/ComparatorChallenges/HilbertCrouzeix.json` blob `ab1fd2ef34e9f2e1e1c9867b542c329302e71f93`; configured solution `lean/OAI/Analysis/HilbertCrouzeix/Main.lean` blob `6db2ed834212c3892105e2e639b8b0bb32d47ef8`; actual declaration `lean/OAI/Analysis/HilbertCrouzeix/Spectrum.lean` blob `0dd7efba365d8944dcf949f2c46706ece8e7a828`. Direct imports inspected: 1.

```lean
theorem numericalClosure_geometry (A : H →L[ℂ] H) :
    IsCompact (numericalClosure A) ∧ Convex ℝ (numericalClosure A) ∧
      spectrum ℂ A ⊆ numericalClosure A
```

- Selected `OAI.HilbertCrouzeix.exists_finite_compression`: config `lean/ComparatorChallenges/HilbertCrouzeix.json` blob `ab1fd2ef34e9f2e1e1c9867b542c329302e71f93`; configured solution `lean/OAI/Analysis/HilbertCrouzeix/Main.lean` blob `6db2ed834212c3892105e2e639b8b0bb32d47ef8`; actual declaration `lean/OAI/Analysis/HilbertCrouzeix/Compression.lean` blob `c450ec7d0ebddf83709ec1306772761c5f598bc4`. Direct imports inspected: 1.

```lean
theorem exists_finite_compression {m d : ℕ} (A : H →L[ℂ] H)
    (B : Fin (d + 1) → Coeff m) (ξ : H ⊗[ℂ] CoeffSpace m) :
    ∃ (E : Submodule ℂ H) (hE : FiniteDimensional ℂ E),
      letI : FiniteDimensional ℂ E
```

- Selected `OAI.HilbertCrouzeix.rational_denominator_isUnit`: config `lean/ComparatorChallenges/HilbertCrouzeix.json` blob `ab1fd2ef34e9f2e1e1c9867b542c329302e71f93`; configured solution `lean/OAI/Analysis/HilbertCrouzeix/Main.lean` blob `6db2ed834212c3892105e2e639b8b0bb32d47ef8`; actual declaration `lean/OAI/Analysis/HilbertCrouzeix/Calculus.lean` blob `c26a67f1337ad5eebd0a1caf4f4c4496e6f6bd07`. Direct imports inspected: 1.

```lean
theorem rational_denominator_isUnit [Nontrivial H] (A : H →L[ℂ] H)
    {m : ℕ} (R : RationalMatrix m) (hR : numericalClosure A ⊆ poleFreeSet R)
    (i j : Fin m) : IsUnit (Polynomial.aeval A (R i j).denom)
```

- Selected `OAI.HilbertCrouzeix.zeroConclusion`: config `lean/ComparatorChallenges/HilbertCrouzeix.json` blob `ab1fd2ef34e9f2e1e1c9867b542c329302e71f93`; configured solution `lean/OAI/Analysis/HilbertCrouzeix/Main.lean` blob `6db2ed834212c3892105e2e639b8b0bb32d47ef8`; actual declaration `lean/OAI/Analysis/HilbertCrouzeix/Calculus.lean` blob `c26a67f1337ad5eebd0a1caf4f4c4496e6f6bd07`. Direct imports inspected: 1.

```lean
theorem zeroConclusion [Subsingleton H] (A : H →L[ℂ] H) : ZeroConclusion A
```


## 357 — Bi-Lipschitz coordinates at every regular RCD point

UNFORMALIZED. Sep25 noncollapsed RCD(K,n) n≥2 measure Hausdorff n, p all pointed GH tangents Euclidean R^n, open neighborhood U homeomorphic onto open V⊂R^n with L_n-bi-Lipschitz bounds original restricted ambient distance, L_n independent K and space. Euclidean space identity L=1; a cone vertex with non-Euclidean tangent excluded. Almost-everywhere rectifiable charts on measurable subsets do not imply open neighborhood of every regular point; intrinsic path metric of U can differ from ambient restriction. Missing RCD/noncollapse, tangent and quantitative chart model. No numbered scope/direct path join.

- Pinned manuscript: `preprints/Bi-Lipschitz-Coordinates-at-Regular-Points-of-Noncollapsed-RCD-Spaces-September-25-2026/paper.pdf`, Git blob `6187f30c59ec29bce1cdcd53579a8a73ec350568`.
- Source statement: `preprints/Bi-Lipschitz-Coordinates-at-Regular-Points-of-Noncollapsed-RCD-Spaces-September-25-2026/build/source/introduction.tex` (label `thm:main`, blob `aa10f72e4b759557d2409a4465a2c753d319078a`).
- Source statement: `preprints/Bi-Lipschitz-Coordinates-at-Regular-Points-of-Noncollapsed-RCD-Spaces-September-25-2026/build/source/introduction.tex` (label `cor:full-measure-atlas`, blob `aa10f72e4b759557d2409a4465a2c753d319078a`).
- Numbered scope absent at pinned tree; direct source-path join absent. Bounded index result, not exhaustive transitive absence.

## 359 — Negative Kähler curvature without bounded holomorphic coordinates

ASSUMPTION_GAP. Two Sep25 claims. PinchedHartogs.MainTheorem exists nonempty open contractible M⊂C³, smooth Hermitian positive g with Kähler derivative symmetry, GeodesicallyComplete complex Christoffel ODE, sectional bounds on all real independent pairs, NoBoundedCoordinates (every bounded analytic map to target has some zero Jacobian) and no biholomorphic bounded domain. ControlledPotential and MetricTransfer support this construction. Need exact coordinate tensor/curvature convention, geodesic vs metric completeness by Hopf–Rinow and holomorphic maps extended arbitrarily off open M. Companion one-sided negative sectional curvature example T⊂C^m diffeomorphic R^(2m), complete Kähler, sec≤−1 unbounded below, H∞(T)=C; not selected. No bounded everywhere nonsingular coordinate map does not imply every bounded scalar holomorphic function constant; rank-deficient maps can be nonconstant. Moreover pinched lower curvature bound excludes unbounded-below curvature for same metric. A constant map has zero Jacobian, not a bounded coordinate system. No holomorphic Liouville conclusion inferred.

- Pinned manuscript: `preprints/A-negatively-pinched-Kahler-threefold-without-bounded-holomorphic-coordinates-September-25-2026/paper.pdf`, Git blob `601a4a461e36d1b75844fe7536080b10815711a4`.
- Pinned manuscript: `preprints/One-sided-negative-sectional-curvature-and-the-holomorphic-Liouville-property-September-25-2026/paper.pdf`, Git blob `3733a53283dc842a9d363c1521edd056f17b54f7`.
- Source statement: `preprints/A-negatively-pinched-Kahler-threefold-without-bounded-holomorphic-coordinates-September-25-2026/build/sections/01-introduction.tex` (label `main:theorem`, blob `934a63766aad7376931fdf62f63ee36169b56220`).
- Source statement: `preprints/A-negatively-pinched-Kahler-threefold-without-bounded-holomorphic-coordinates-September-25-2026/build/sections/04-densities-construction.tex` (label `density:main`, blob `ea5dede414689b31781839a80e8539d3f69ee71b`).
- Source statement: `preprints/One-sided-negative-sectional-curvature-and-the-holomorphic-Liouville-property-September-25-2026/build/01-introduction.tex` (label `thm:main`, blob `afd6d933a900be93d4c99b0c31bfc1f5e9581628`).
- Source statement: `preprints/One-sided-negative-sectional-curvature-and-the-holomorphic-Liouville-property-September-25-2026/build/02-tube.tex` (label `tube:negative-plane`, blob `5e2768bbc9c216503290db59f3d54aed3db760b3`).
- Scope: `lean/docs/359.md` blob `ebed924d774c4d64ccb369a701f1e9adf176947d`.
- Selected `OAI.PinchedHartogs.main_theorem`: config `lean/ComparatorChallenges/PinchedKahler.json` blob `c98598a0b814306ca34c3a2f1708f2603f681354`; configured solution `lean/OAI/Geometry/Kahler/Main.lean` blob `ff4c43c06ff1956d3d6073f8c15d14ace4cefb6f`; actual declaration `lean/OAI/Geometry/Kahler/Main.lean` blob `ff4c43c06ff1956d3d6073f8c15d14ace4cefb6f`. Direct imports inspected: 1.

```lean
theorem main_theorem : MainTheorem
```

- Selected `OAI.PinchedHartogs.controlled_potential`: config `lean/ComparatorChallenges/PinchedKahler.json` blob `c98598a0b814306ca34c3a2f1708f2603f681354`; configured solution `lean/OAI/Geometry/Kahler/Main.lean` blob `ff4c43c06ff1956d3d6073f8c15d14ace4cefb6f`; actual declaration `lean/OAI/Geometry/Kahler/Main.lean` blob `ff4c43c06ff1956d3d6073f8c15d14ace4cefb6f`. Direct imports inspected: 1.

```lean
theorem controlled_potential : ControlledPotential
```

- Selected `OAI.PinchedHartogs.metric_transfer`: config `lean/ComparatorChallenges/PinchedKahler.json` blob `c98598a0b814306ca34c3a2f1708f2603f681354`; configured solution `lean/OAI/Geometry/Kahler/Main.lean` blob `ff4c43c06ff1956d3d6073f8c15d14ace4cefb6f`; actual declaration `lean/OAI/Geometry/Kahler/HartogsTransfer.lean` blob `2255415784cce32c02ce1e8d99a9a00239447b00`. Direct imports inspected: 1.

```lean
theorem metric_transfer : MetricTransfer
```


## 364 — Kinetic limits and fluctuations over the Boltzmann lifespan

UNFORMALIZED. Two Sep23 sources. Stable radial potential Φ and nonnegative C¹ probability density with Bol Gaussian bounds on f0 and spatial gradient, any finite interval of classical probability solution with uniform Gaussian envelope; exact Newtonian grand canonical process scaled factorial densities converge uniformly in time in L¹ to f(t)^⊗s for fixed s. Separate hard-sphere fluctuation theorem on regular lifespan, centered Gaussian generalized field linearized kinetic drift and noise independent increments with explicit covariance, convergence of fixed finite lists of times and compact smooth tests; not full path-space convergence. At t=0 product chaos is law-of-large-numbers scale, centered empirical field fluctuations can remain nontrivial, so chaos alone not CLT. No extension beyond regular lifespan or arbitrary potentials inferred. Missing microscopic law/scaling, collision operator and factorial/cumulant covariance models; neither source mapped.

- Pinned manuscript: `preprints/The-Boltzmann-Grad-limit-for-stable-radial-potentials-on-regular-kinetic-intervals-September-23-2026/paper.pdf`, Git blob `9bc2ebd5fb4f06aa52267710a1e8ebeb880534b1`.
- Pinned manuscript: `preprints/Hard-sphere-fluctuations-on-the-regular-Boltzmann-lifespan-September-23-2026/paper.pdf`, Git blob `83d1f9d4626968af3f3c508feb328b9d3dc39bb7`.
- Source statement: `preprints/The-Boltzmann-Grad-limit-for-stable-radial-potentials-on-regular-kinetic-intervals-September-23-2026/build/sections/00-introduction.tex` (label `thm:main`, blob `9882d5e0c6ad6b04ad949b9a2bd95fb724a6ade3`).
- Source statement: `preprints/The-Boltzmann-Grad-limit-for-stable-radial-potentials-on-regular-kinetic-intervals-September-23-2026/build/sections/02-cell-expansion.tex` (label `cor:cell-factorial`, blob `fbd230b9f9297a176257114679d4c4bd4a434fd2`).
- Source statement: `preprints/The-Boltzmann-Grad-limit-for-stable-radial-potentials-on-regular-kinetic-intervals-September-23-2026/build/sections/03-centering.tex` (label `cent:pattern-collapse`, blob `4a76b54da77d4af8cee654c1b459ed2a53b20692`).
- Source statement: `preprints/Hard-sphere-fluctuations-on-the-regular-Boltzmann-lifespan-September-23-2026/build/sections/01-introduction.tex` (label `thm:main`, blob `18a097780185a88aa5b57470c4d38cf18ac8b948`).
- Source statement: `preprints/Hard-sphere-fluctuations-on-the-regular-Boltzmann-lifespan-September-23-2026/build/sections/03-dhm-inputs.tex` (label `thm:dhm-package`, blob `ffa665888b0880d2db70d38e5224930e8220825d`).
- Source statement: `preprints/Hard-sphere-fluctuations-on-the-regular-Boltzmann-lifespan-September-23-2026/build/sections/04-cluster-expansion.tex` (label `thm:marked-expansion`, blob `87d6cdc96897bf2ee2a3f26fdd16c9129a36acef`).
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
- `sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md`: blob `6ed89d52cc87c5e5002247e46f1c477daedca71f`, SHA256 `ea5ac49430f4d1a1325b9d5ad708556c9ef161933bcf38afeccb7ef58ce76b82`.
- `sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md`: blob `fcf85323ab20c89b3a5cfb1051b01e5ab2e42308`, SHA256 `8b89437d8a7f59277fc48342a2f79b4d7c1eb0085ff6bad1300f900d3a065d35`.
- `sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md`: blob `ad8dd8524f8ebaf4ebf45b3a08b89ef362252e3f`, SHA256 `3108be6fcc9078aaa6cf3546e9568bd7418bbfb212bce347bd066e044d1d98a4`.

## Historical WP01 exact-name joins

Only protected historical receipt evidence; no fresh comparator replay. Exit zero without explicit acceptance is not explicit acceptance.
- Index 13: OAI.BoundedTreewidthL1.main_theorem; run 40940268415, artifact 12928140548, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_012_014_COMPARATOR_RECEIPT_LEDGER.json` blob `15903b6724c1937927767498ce8ae39f36259c51`, SHA256 `7abca01e16a0add131aaeef3b7e6fdcc08544f03f5942a12265c98138d3c6a83`.
- Index 26: OAI.CompleteCrouzeix.main; run 40992569150, artifact 12949839156, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_026_028_COMPARATOR_RECEIPT_LEDGER.json` blob `43255ad6ff9a126deb6a7cdb9ad15dff41c1d7dc`, SHA256 `bb6b51d6897541b57e33631a010cd79394d30400253ea5c7da04b7d82aaa0da3`.
- Index 41: OAI.DirectCrouzeix.complete_crouzeix; run 41073200993, artifact 12987241026, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_041_COMPARATOR_RECEIPT_LEDGER.json` blob `3642f8d859860b053df3ddec1314ae33f900775f`, SHA256 `ba0b4d0e2b0bfae52b586bdd2dceedcca93ae7fa6051b734e810354dc760d8a2`.
- Index 101: OAI.OneWayLiveness.main_theorem; run 41367899069, artifact 13108670252, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_101_COMPARATOR_RECEIPT_LEDGER.json` blob `d2c4ae01c4efe4456515b3c8486c520e3a48fd85`, SHA256 `dfeea89d839cd75d90d7d531d9e90c2f67e5f80c09f77d952a03a2ecb26a2db6`.
- Index 104: OAI.Paper170.complete_graph_crossing_number; run 41405937190, artifact 13123409033, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_104_105_COMPARATOR_RECEIPT_LEDGER.json` blob `e7665652772a7ff0d2ddf71e5107e41770f11375`, SHA256 `ace8eea4ad933dbd47fba886102534173637d67ec931227ae1194d739f4cb452`.
- Index 111: OAI.PinchedHartogs.main_theorem; run 41478307579, artifact 13160425161, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_110_111_112_COMPARATOR_RECEIPT_LEDGER.json` blob `c829ca3d92e85f06042f7c93a7a70b1251ea55a1`, SHA256 `0dd73876c79023c39d6c1cd531514f4e9851deff81766b52a2c323f41414d8ee`.
- Index 114: OAI.PlanarL1.planar_graph_metrics_embed_L1; run 41491293177, artifact 13164343722, hardened exit 0, explicit accepted True; protected ledger `sources/OPENAI-MATH-2026/CORPUS_113_114_115_COMPARATOR_RECEIPT_LEDGER.json` blob `3146bdb82a21fa7992787126517fedc77be33092`, SHA256 `e3cf7c08ae14c00abffe81989fa3e0f59215ae750da8ddd6d0d567542617279a`.
- Index 158: OAI.StructuralCrouzeixReference.challenge; run 41792986168, artifact 13304597334, hardened exit 0, explicit accepted False; protected ledger `sources/OPENAI-MATH-2026/CORPUS_156_158_COMPARATOR_RECEIPT_LEDGER.json` blob `660ae4f6b3f0d562521cc16816ffecd0695da19e`, SHA256 `0cc1defc33f31e56a2974462217a240ccb47a2e3410ffa1026c2387465a36f5a`.
- Index 181: OAI.TwoWayComplementation.complementation_lower_bound_finite; run 42064765112, artifact 13433156970, hardened exit 0, explicit accepted False; protected ledger `evidence/oai26/wp01/comparator-indexed-179-181-20261105.json` blob `1d2259df5e649db6d4b2e65019c436ce47b6a51b`, SHA256 `25cfd4c04432dbacc1bc8e7043ab53d313d245d59108017803b62579ddb0b8f3`.
- Index 182: OAI.TwoWayComplementation.explicit_family_main; run 42095391695, artifact 13446733689, hardened exit 0, explicit accepted False; protected ledger `evidence/oai26/wp01/comparator-indexed-182-184-20261105.json` blob `b917eb2361d464e62c573d71b947dd5dc6fd3a56`, SHA256 `2831dbc014d589af6c194244810eda5d1ca70a4207c202a71426ec26ec00e37a`.
- Index 183: OAI.UniformSparsestCut.mainGap; run 42095396320, artifact 13448266789, hardened exit 0, explicit accepted False; protected ledger `evidence/oai26/wp01/comparator-indexed-182-184-20261105.json` blob `b917eb2361d464e62c573d71b947dd5dc6fd3a56`, SHA256 `2831dbc014d589af6c194244810eda5d1ca70a4207c202a71426ec26ec00e37a`.
- Index 195: OAI.Zarankiewicz.mainTarget_proof; run 42280351939, artifact 13534719753, hardened exit 0, explicit accepted True; protected ledger `evidence/oai26/wp01/comparator-indexed-194-196-20261106.json` blob `4358ddd91b60f8bfcb8925434cd556c3909a8bd4`, SHA256 `7349b5c81373cec62e697d40fa3fe7f27b5d10dddea75ce76c3f6b252792e5a5`.

## Exact source packet manifest

Reproduce by git show REV:PATH; verify git rev-parse REV:PATH and SHA256 of raw bytes. This manifest includes numbered scope, comparator challenge/config, actual declarations and examined model/TeX files. Import dependencies outside retained set not independently audited.

| Path | Git blob | SHA256 |
|---|---|---|
| `lean/ComparatorChallenges/BipartiteCrossing.json` | `d943a307d1bffd61b2457303c63fffe8a1d5413e` | `805fa1d52cc07581d9951ad6d927c123c933f5c75fc4a2a6b08f5096a555625c` |
| `lean/ComparatorChallenges/BipartiteCrossing.lean` | `68c3061f5aa9d7b8d067aa17a007ce67defaae28` | `37ea82a967ca9fa95fd504fa75a8fb063dd99d91651ae3f5b68bc150950e2032` |
| `lean/ComparatorChallenges/BoundedTreewidthL1.json` | `34e22e18bac3028c36613dac41ed40edc8b70537` | `ec313e68d93286dff543b0d46755de4b6ca3de772978bfe476a8cae08ca5256b` |
| `lean/ComparatorChallenges/BoundedTreewidthL1.lean` | `67e480b9219a4e49b455b3d34838f82b28296217` | `630b947fa99b012e1575ad23cf658b0d6e8660d31a95600f5b5894bb0fe5d48f` |
| `lean/ComparatorChallenges/CompleteCrossing.json` | `8e931afb1b13bd75b052f905bff8a63069008000` | `6b2a2b034a4d860278e99d6c36fcdc0b0fcf60a4baae508c0b45d4a7807cc570` |
| `lean/ComparatorChallenges/CompleteCrossing.lean` | `71d55871fcf64b6b7b64c0de5f799e5af5f8f96e` | `9cd41491187c4149827a3b4a5e5cad098652b0cfae22deacdcf72ea48330e8f0` |
| `lean/ComparatorChallenges/CompleteCrouzeix.json` | `47699d55d822203bab4d0db311da402009bfd4c8` | `458866285eca662c7e35786aef3332e44d4d46edee29a4c0c09a8a67a46fa22c` |
| `lean/ComparatorChallenges/CompleteCrouzeix.lean` | `36d438f5bd42fd295ec0f01069440406582e29dc` | `6b63c6180f5507b341b323af4668050a32226526f56359563286efc509e8afbc` |
| `lean/ComparatorChallenges/CrouzeixHilbert.json` | `1848f645b0e34840c0e11bfb15e6e0b1cd951a7b` | `5f2b9d63efc1937249d9ecb46d14682387c68b5aa7c69e981a5e4566fd992ba3` |
| `lean/ComparatorChallenges/CrouzeixHilbert.lean` | `5e0286b989fc1b0699fa9cfdf60fb667605cd9cb` | `56701325ea99919665ab9055db16de0c74486ec5b6da5cfb7b533c248426509a` |
| `lean/ComparatorChallenges/DirectCrouzeix.json` | `0bcbfcbef94caf448a99232ee99a40e63bf33311` | `26346f0920c9862517f30c4c3a016a5aea03913cca5c151dd1a26eee3e7a9f82` |
| `lean/ComparatorChallenges/DirectCrouzeix.lean` | `ff445cf2d835a67739ddbfa113a50c3f4e876ceb` | `6aff79e03dee428cf5a677dba39da0fe14fe3d9a989a7e6d4bc0f3bf2a148d22` |
| `lean/ComparatorChallenges/HilbertCrouzeix.json` | `ab1fd2ef34e9f2e1e1c9867b542c329302e71f93` | `30760ad20eaffa391bb49c130ff9204ebdff9f09be66489f6a5900e71cab3c54` |
| `lean/ComparatorChallenges/HilbertCrouzeix.lean` | `1ca3a09958ae50cde644182589149a90199e763a` | `23841ffc513082acb9bb26c50733c4efa852c41f94ec018d8271c0a74feae099` |
| `lean/ComparatorChallenges/OneWayLiveness.json` | `e3fe278de13820ccc5e916115e9426aff2b8fb5d` | `95a0d569553ffdf31bb09170b31bde4a91763743e228a8df80b05805b5ed9aee` |
| `lean/ComparatorChallenges/OneWayLiveness.lean` | `b1895c1f64b7284fe7f920d9967bd236bd49ea67` | `875eb3b5bd7f84214e571fd1bb1257260c81cd583fb28517b401c987faa44c3b` |
| `lean/ComparatorChallenges/PinchedKahler.json` | `c98598a0b814306ca34c3a2f1708f2603f681354` | `9d6298ec1b435c84e4f180e31510243a4ad012e7d4140f2a70025f72c6b12c8a` |
| `lean/ComparatorChallenges/PinchedKahler.lean` | `8f55474744633082b995669e1fa7669ea1e7d49e` | `439f02fda8b7d65c54301a320565c07c0ebe8d02d53ec1354d943bd8e9caae96` |
| `lean/ComparatorChallenges/PlanarL1.json` | `7f18a29b2df2cc67bc14cbadae6a87940dbf9804` | `0043ad85e76dc9e2472f49d8a3d6c189093effa9e83170ae60c6c28f677349ce` |
| `lean/ComparatorChallenges/PlanarL1.lean` | `0b93c85ebad6b2f9efbeb62cfe1dfc5f61cc8bd9` | `e902947b3b86e48e2eb3052f5832ee4a3ac5fb4e4ffd3ad0b8ad16f66344c3c3` |
| `lean/ComparatorChallenges/StructuralCrouzeix.json` | `40f6557d32d962f5fe44891a756eae44959dd320` | `bb8e7bf4a71d8064a57ea0099e299caa456fdea7d2fac8f73d74845bb163b4ba` |
| `lean/ComparatorChallenges/StructuralCrouzeix.lean` | `c78218e5b4965049ee2cc9e032ee9784a2340fc8` | `f7c09beafdb635221e63e9846043df4347994d7df7f8d7858ead113cf049f205` |
| `lean/ComparatorChallenges/TwoWayComplementation.json` | `0c7fe26768a254f5e5e7828a18ecefb1fd718e0f` | `7fdd20593d6cdd2cd8a7f8a2a0eba06671c587af4b5f4d26dadeb86a43d21bba` |
| `lean/ComparatorChallenges/TwoWayComplementation.lean` | `ebe79e3b2e67e516225f5d498f92d1fcb8e7a73c` | `4e47aa239705ac77757073930d4d88e4128e30fba8341284a42c8958a927a6bb` |
| `lean/ComparatorChallenges/TwoWayDeterminization.json` | `d46cc55595f3c3a741ed4a568a22992dabff831a` | `62f3ac9f098b29dfd67339d10f3191be28efa9dd5c1042c89c089b737861ca0c` |
| `lean/ComparatorChallenges/TwoWayDeterminization.lean` | `0c6f5f30cfa16122441e8a0ada4299aafddf972e` | `640df9524171535dca77e5ef7129b174886ed8a7bfe68de8d831f65931fc9de8` |
| `lean/ComparatorChallenges/UniformSparsestCut.json` | `c84a168e2692c861687b5d83bc5f136a5c854b35` | `5901cd9c1d96b4e4a42660db2dd4476f224b5e9cafa17e304cec6f58dc5618e3` |
| `lean/ComparatorChallenges/UniformSparsestCut.lean` | `b6d86522ae638ac47d23f0b25b98159de703fd02` | `27d55087cde8a7080de8d37e72843dd064103be505ef78e509af56bdffcd2eeb` |
| `lean/OAI/Analysis/Crouzeix/Definitions.lean` | `ed9757254cbb037770a03d165f647051a006b36e` | `b656fe82c4c28ae6faadd492f0f00aefa7b11e057882aa6ff6b8d295ca308c9b` |
| `lean/OAI/Analysis/Crouzeix/HilbertInequality.lean` | `3ec5023a5dbbe5014009393204da74d3fac90deb` | `618e9c6aa25b1f7130547e73e486b90e768e0f648fab7590cd7261569f1d85c7` |
| `lean/OAI/Analysis/Crouzeix/Main.lean` | `5b8c7ebb301abe2ab64237d26ca6804f8d0bd3b7` | `bf1ab9e285dad613622fcb1b3d89f094fdea92cd373c2d7460fb58ac5155cf6b` |
| `lean/OAI/Analysis/DirectCrouzeix/CompleteBound.lean` | `a504007c267984cb20e977b0e8c31c4198bad757` | `c8f0706d92662aaca2d1a26fe7647b3719035f72177d68fbf5b490028f12e891` |
| `lean/OAI/Analysis/DirectCrouzeix/Main.lean` | `23098f404746a3bf96350d6622af5765bcd814ac` | `0a259924198d24e07a91764943aa2623b0cde487747f7c74a863d15dd50d3e71` |
| `lean/OAI/Analysis/DirectCrouzeix/Model.lean` | `bb0abb06d42480e15073530da46cfac0f4a7c636` | `3be01360e343e41c9712883d81e8845122ef13b2418640fa32c5e2fd22cdba84` |
| `lean/OAI/Analysis/DirectCrouzeix/Sharpness.lean` | `ce4fdab0ae6bbffc28e00c45fa06975152b47d1f` | `5c771889ea3273fd2eae905ab99dd8cd206605afad102929d27d5559b6b6338a` |
| `lean/OAI/Analysis/HilbertCrouzeix/Calculus.lean` | `c26a67f1337ad5eebd0a1caf4f4c4496e6f6bd07` | `f86a549def0e07f973ed6041ba9757b381df9a063565af6d8993f37a271131e6` |
| `lean/OAI/Analysis/HilbertCrouzeix/Compression.lean` | `c450ec7d0ebddf83709ec1306772761c5f598bc4` | `9437d28346a837f71b56fe33b0956bfb308f63cfd8b31a5c81a30646ea41d253` |
| `lean/OAI/Analysis/HilbertCrouzeix/Main.lean` | `6db2ed834212c3892105e2e639b8b0bb32d47ef8` | `d8f8c2950e544cf16a8d1878972109ceac4613e747352f96f6990850d4e8f490` |
| `lean/OAI/Analysis/HilbertCrouzeix/Spectrum.lean` | `0dd7efba365d8944dcf949f2c46706ece8e7a828` | `da5e26653c3e85c6267395dd068f0a3be706421a637d2278e73d35bc8d2c7d52` |
| `lean/OAI/Analysis/NumericalRange/Main.lean` | `efa3c8b2063e4cb282059ec21521635deffcc150` | `fbbd1e3e5006b9a851b91899e9544793d6e426cf92ab8216a68e4136bf80a8b4` |
| `lean/OAI/Analysis/NumericalRange/Model.lean` | `c6ad839ef7ffeb70ca13be5b7556b465aa2686cf` | `dbfc2975e7a514e020902975fecf031fc7e55a7954fa74e10d5f10ae91b16bc5` |
| `lean/OAI/Analysis/StructuralCrouzeix/Endpoint.lean` | `9da30a18756928338f04aeaede68daaeda142431` | `9fcce1d3babe276a302041c177e25b5e09093e4051220bb59c8add28dc3a07c3` |
| `lean/OAI/Analysis/StructuralCrouzeix/Model.lean` | `5105b4f732ed2c4487fbaf9b253f7cba8e89f2ff` | `be56d78038ad45ed67aff1e48e1a2215072d4011373044bfd448f4b841daabb7` |
| `lean/OAI/Combinatorics/Automata/Main.lean` | `a039744c40e96e7e52f8ac71847c3aafd5cb96c8` | `65534cfd9ef0035e6dcde14f2ad35d190a0eb06472a43da219ae27cc186bf89b` |
| `lean/OAI/Combinatorics/Automata/Model.lean` | `a0f5c99d528ca3228f159263aa5307d2cff8f104` | `70e30b60de11cef10bd2fdff012b05deab1c030f13fc564722397c2450ea28f0` |
| `lean/OAI/Combinatorics/Automata/Normalization.lean` | `568fd6d39d47b4c84cd13377ace5ce29d3d20d75` | `41efc98ac8a55b04311d6b08aa72e1156fc8c40b2bb3447b3bdcccdb23318b9e` |
| `lean/OAI/Combinatorics/CompleteCrossing/Drawing.lean` | `9a417f54ef1927dc40bb8201f1a6bcd1ef153fa4` | `9a312f391d00ab5638a29d04f730fb2ede749264342c7c48beeeabbe9597f7d3` |
| `lean/OAI/Combinatorics/CompleteCrossing/Hill.lean` | `8fdf4c62d1f4e38d1c1284f06e53bee74b5bfd95` | `ff72f03434a21e38e7686495434a29f50608d9419e5a76c9779f30d938d2508b` |
| `lean/OAI/Combinatorics/CompleteCrossing/Main.lean` | `bbb76af01755a1712567b4d96e46c05b0c60fbb3` | `a1ca0570853ab6d2431a78c24f510775f0f24d7869735e58a719f2c9e01fa346` |
| `lean/OAI/Combinatorics/Crossing/DrawingDefinition.lean` | `ccd172e619000bd84626fe602c03482b9f47889a` | `fed7c28fa20f024ffa105cc486cc28d046ce9726a132622835a2a06cfdf1948b` |
| `lean/OAI/Combinatorics/Crossing/FloorArithmetic.lean` | `94ff7e8460cf45cf93496047ed49458f9ad3d3df` | `74e316045912ecf73cb0aa1cf2ff0b3ab5fe0e8e48ecca0e09853cab3b048b05` |
| `lean/OAI/Combinatorics/Crossing/Main.lean` | `778413f96c7ed0f659a9067dcedc4c1cd2806e31` | `7291182875afe4e1d5bb53c68eca65286191b44aca6e4efdb823cdc932b28057` |
| `lean/OAI/Combinatorics/PlanarL1/Embedding.lean` | `6a5cafc6b9160f9a407372b33300b047d0fe5330` | `a381374bfac8f35fca2f6f8e1ceba38507475c7c513c401cba1ea672b458b2ae` |
| `lean/OAI/Combinatorics/PlanarL1/Statement.lean` | `fd1310ddb16f0f0b55cf0dbd5fc072638ff9980d` | `b7964c47cdc7ae55383e5b0c34741ef571e2d1fbd97afafd9d8d11aafea15020` |
| `lean/OAI/Combinatorics/SparsestCut/Main.lean` | `ad60be7a89d0c9442500beaa8eaa77127042fabd` | `725340bf92db9ddd002511e22500a58913b529143c0ffab6149559056697fe07` |
| `lean/OAI/Combinatorics/SparsestCut/Model.lean` | `f62ebd6021060d9e261d596a6f67be487f9c6303` | `cc2b9ac20ee63ec39e5aef9bce2ebbce3e6b1065cff93ffb97161e05d9df7c71` |
| `lean/OAI/Combinatorics/TreewidthL1/Main.lean` | `bc8b92a4b0aa73a24be359b4ef8f85448f544b22` | `3f5b9460f90f6dd51604e6cfa9c8a6fe9807ee013b6b4e80839471d7f1cd2fc2` |
| `lean/OAI/Combinatorics/TreewidthL1/Model.lean` | `f8c4fb178c3be84a84c3895ba3d3c59df52f059c` | `6fc9da7224a00d7e0c4e956b4423fe57046ca43ebd9b29914954b786804f77e3` |
| `lean/OAI/Combinatorics/TwoWayAutomata/DeterministicCore.lean` | `bfbbdeabc3f9a9cc57e62e8c68700208493249c7` | `dfb9df1418e7814b033e8518a2defc219aeb256fbd7afd20fee2629a927f4002` |
| `lean/OAI/Combinatorics/TwoWayAutomata/ExplicitFamily.lean` | `89d9abada59ed8333aac1e8132bc39db08afcd2c` | `85014b0bd21a44b7a147af5ee117de6693fd98d766dc116362c067ded0602545` |
| `lean/OAI/Combinatorics/TwoWayAutomata/Main.lean` | `39e982dc1acba2a325614b46a90922a4d59c2643` | `731e464a61412452805add9ce1857c455d44d5183be0f01ca5656bd810b13fa1` |
| `lean/OAI/Combinatorics/TwoWayAutomata/Model.lean` | `e18f184b843e40c4840c4397f50adaa7ffbea5de` | `630bd5d088679a0b4c7b167454c7f3e324e760c2daf34d266d4ad5981bb1f9f9` |
| `lean/OAI/Combinatorics/TwoWayAutomata/Source.lean` | `4fb472915701c2e78aa3d20d2e8ab1271c2380da` | `438798f79357b1682645c137ab492849b4da056ca4cfdd0a3fc8fb943ebb426f` |
| `lean/OAI/Geometry/Kahler/Definitions.lean` | `3eb3ac605c9cae91dbe9f4da20e8cf071d76aca3` | `d28fc3699b29cb4c428f0fd917efc019c345ad727417ad26fe6d8c604c61dee6` |
| `lean/OAI/Geometry/Kahler/HartogsTransfer.lean` | `2255415784cce32c02ce1e8d99a9a00239447b00` | `bd26f6f7cde971b6ac4402ac5b1a7db56c061bbcb4a028fe8b7235b8b9444a52` |
| `lean/OAI/Geometry/Kahler/Main.lean` | `ff4c43c06ff1956d3d6073f8c15d14ace4cefb6f` | `2783eeef8c9fe7425c87fa9bb3b4cf9a1fc9a1cfa33acee287749fb1ec24f530` |
| `lean/docs/089.md` | `0b56be5126ed5904bbb288f4d020948648bf118d` | `d912e138ed89a21cbc0b38663001c5f0e540400b03878e12e601cfad97c49b09` |
| `lean/docs/117.md` | `c0a5aa25ad26baf580e0e95920348166b460e7a3` | `c06829a8727d9ea91579c3855dfbd26c0b6fe6d3a296514cdbe031896541a272` |
| `lean/docs/129.md` | `dc34a9572574ac4fab4027a5a18a103e71e4021e` | `b9bde7a3b1ef6192426292ad23087eb424c81c1f2e825743c3661fbfac89f336` |
| `lean/docs/165.md` | `d1c66893a3231ff441debc59f677bc027e6eea99` | `fd38e727e9e930ec2a98f66c111826cf2ced69a61e83473b881b0fc30ef37f49` |
| `lean/docs/325.md` | `cd4d083eceaf63a4ababffa7a7b43a993c21be54` | `e44548f4f54b1e408506529aac102b3a2bfcf930ddb5145afb4b193a97dee54b` |
| `lean/docs/359.md` | `ebed924d774c4d64ccb369a701f1e9adf176947d` | `1b465ed33fb7cf712b38b6c057f4af206be5e1ee9be5a0d346774148a7119635` |
| `preprints/A-Gepner-stability-condition-on-every-smooth-quintic-threefold-September-24-2026/build/sections/introduction.tex` | `e95e63cb7ef019c836e7ef743b918ca28d59b71d` | `c573e0a0727f323204d98e14cd3141996c8d8dfa8d48b585afcd55a8a10f8c40` |
| `preprints/A-Nearly-Quartic-Separation-Between-Randomized-and-Quantum-Query-Complexity-October-5-2026/build/sections/01-introduction.tex` | `8a0b208fb30ff4a92d5c352e6caf5dfac02f9b0c` | `4ba9142cad50abbf3c5fefa4cc3c80b11dd41535405188bd1dc7362e259e6ea9` |
| `preprints/A-Nearly-Quartic-Separation-Between-Randomized-and-Quantum-Query-Complexity-October-5-2026/build/sections/06-upper-bound.tex` | `d25b3bb787f1a85fe9e4cbd2c0eef87b9d7aa4e3` | `9953c9dd80d7fc40a3008e447cbe47af665af83df281f514a32d6a67e1529c7e` |
| `preprints/A-direct-proof-of-the-complete-Crouzeix-inequality-September-26-2026/build/main.tex` | `5976502d77febf477933f36f6205c6e1aa6370ae` | `54a429fe7129b4760b3015fabf2269d4de5fa38aba9539b18542c1df7e58333f` |
| `preprints/A-negatively-pinched-Kahler-threefold-without-bounded-holomorphic-coordinates-September-25-2026/build/sections/01-introduction.tex` | `934a63766aad7376931fdf62f63ee36169b56220` | `010d21cc8fb34821b3b681180a7b4b35f11c07c95666ed07a364f423187f7bf9` |
| `preprints/A-negatively-pinched-Kahler-threefold-without-bounded-holomorphic-coordinates-September-25-2026/build/sections/04-densities-construction.tex` | `ea5dede414689b31781839a80e8539d3f69ee71b` | `310532a1cf98bd3fa52c03c1e0231c599997e583de4c0309d106f22a860a3648` |
| `preprints/A-two-dimensional-area-law-from-a-global-spectral-gap-September-24-2026/build/sections/00-introduction.tex` | `7358b19bfe22251ce7156c86b46ea7e8adde373a` | `5c18de99132660a357399bd66690fc76cf77134b87beef6529f4c141651b7a52` |
| `preprints/An-Integral-Counterexample-to-Gerstens-Conjecture-September-25-2026/build/source/sections/introduction.tex` | `bfa484b7aac4c34654164ddf71e07f6f79752003` | `8e32d9eef86cc143f1b9d9fbdb89389172f8f5a6d191b729e08875e75361acad` |
| `preprints/An-Integral-Degree-Three-Gersten-Counterexample-September-26-2026/build/sections/introduction.tex` | `7e821ea004673a656fdad39c0b3ba47fa1ab685c` | `322a436f47f208364eec1c67a5ec75b506a9f08a06ff7a2689ef9236927ba6f3` |
| `preprints/An-exponential-state-lower-bound-for-two-way-nondeterministic-complementation-September-25-2026/build/sections/automata.tex` | `33dbd8a8d4c37bd62bfa16a01964f416cb0716a4` | `70818a2af431e07abb935f8a3faa25fa12c2d31fbeedfed7ac6da21b0c418765` |
| `preprints/An-exponential-state-lower-bound-for-two-way-nondeterministic-complementation-September-25-2026/build/sections/diagrams.tex` | `dafe8ecbf5525327f0f360d943c874f58275f516` | `91b84f1844ff1371b52327f7b3a6ddd730a94969022a0d22cdaff75231f46c8c` |
| `preprints/An-exponential-state-lower-bound-for-two-way-nondeterministic-complementation-September-25-2026/build/sections/introduction.tex` | `aff1d003159d7925cd00dc4734242ba4f5f422ec` | `7ab624cb40e7343bb6ba7e0fb6f1d25bd91225db486fb50357659060ca01b7c7` |
| `preprints/An-exponential-two-way-deterministic-state-lower-bound-for-one-way-liveness-September-25-2026/build/sections/introduction.tex` | `dfdb874773c1cbe0a5297416633424908c16c336` | `2e9fef0dd56197a5bd6c3f0a2a744b9fee6d5d17672e883e6e3ab34c77907271` |
| `preprints/An-exponential-two-way-deterministic-state-lower-bound-for-one-way-liveness-September-25-2026/build/sections/machines.tex` | `f4a51079fd327b79fc339842dbbc6ebcce573a9c` | `1bd484da75a974633246a35d5681bbafead91bb0697bba625894185329a960bf` |
| `preprints/Bi-Lipschitz-Coordinates-at-Regular-Points-of-Noncollapsed-RCD-Spaces-September-25-2026/build/source/introduction.tex` | `aa10f72e4b759557d2409a4465a2c753d319078a` | `f5dacc33a82ce2f1f5faa1be19595b5e135e0b415cf96246c3395644cf44a4ef` |
| `preprints/Blochs-Conjecture-for-Surfaces-with-pg-equals-q-equals-0-September-24-2026/build/sections/introduction.tex` | `b08bf60fa8b593a04a2ba5efb8b43ffecf30580e` | `3842eb72f115d09c40adc4dd121e5e63be3d27f1d062867314119a3170823425` |
| `preprints/Constant-factor-hardness-of-uniform-sparsest-cut-September-24-2026/build/source/sections/00-introduction.tex` | `9cb2c240cd895a91a2838a3eeba4cecfa0364f89` | `15b1538386ce82fcf12ba55012266880d1f5a90b63766615b1470ac3ed2543c0` |
| `preprints/Constant-factor-hardness-of-uniform-sparsest-cut-September-24-2026/build/source/sections/02-bit-tests.tex` | `cbbc7888e100230883464f189e5275cea8262d23` | `c6bc5bd188dc961da40c156cce56971db389efe1fa98415d1bfce9ee76f5fe3c` |
| `preprints/Constant-factor-hardness-of-uniform-sparsest-cut-September-24-2026/build/source/sections/05-scores.tex` | `fca7ca0cdee1f22baa2257328036c64d7dadd288` | `194e2df99368e88f04b5476605b040c85faf118e89682066c74e9c4ab6b304e2` |
| `preprints/Continuous-Phase-Foliations-Create-Analytic-Caustic-Collars-September-24-2026/build/sections/introduction.tex` | `6df55b7cbefdcad5ca5ffbad7406047de56f3878` | `b991f085e5636cd6a0e5e5f6ebd9627f5860c0961a364189965c6ea5f9f4abe0` |
| `preprints/Critical-local-smoothing-for-the-three-dimensional-wave-equation-September-24-2026/build/sections/00-introduction.tex` | `804eaec4c195708cc6fce858d8618b661e38a5e1` | `b5c2bee9ecd41185e44113201b763025fa566ec12747145922dc999509d88052` |
| `preprints/Critical-local-smoothing-for-the-three-dimensional-wave-equation-September-24-2026/build/sections/02-cylinder.tex` | `33e57fb5176fa90021dcc0b8b6a0fd9799edb29a` | `2aecad4fbbc704debe218882592f4397c98d1dd152b9e2f29cd27d8e8815c60c` |
| `preprints/Critical-local-smoothing-for-the-three-dimensional-wave-equation-September-24-2026/build/sections/03-lower-dimensional.tex` | `f59db02910a79315d8f5e2768a0d3dff2d9c7e17` | `0afa9a83b5461fd4e38456bb7c81b8df1022dea14356d36ba9b09a8ae36df754` |
| `preprints/Diagonal-Fourier-extension-for-positively-curved-surfaces-in-three-dimensions-September-24-2026/build/sections/00-introduction.tex` | `92990142d1efbc28c148e4e2d23a64ba897a6e30` | `04ccb0a2e782977c395aeb20910d34fb99d36ae12d6c23d0b3408ba3aff59d7a` |
| `preprints/Diagonal-Fourier-extension-for-positively-curved-surfaces-in-three-dimensions-September-24-2026/build/sections/02-packets.tex` | `c9dcdab01f79f26b37955f4f4daec183cb1c1311` | `098dabf4d019cc0c41087144bceaa7983a60bb9ef89df95510f6fc2c173747d7` |
| `preprints/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026/build/sections/00-introduction.tex` | `5b9348ecd24bc61b5840ef2d2622342ee2770e4c` | `247d54b038326e0b3f8d2923f6ae0ce341868efcee24b975ff98d155ee3e66e7` |
| `preprints/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026/build/sections/01-geometric.tex` | `0422a51bdb40775b22c6a7330445906895a668b3` | `1045d1bd30386f8ed95a419063d7d6fa22b35d14f6171db563f3941d9cc3256c` |
| `preprints/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026/build/sections/05-packets.tex` | `462b8ec05666fc628e3235a8ec23f695551abf6f` | `75976fc6089bd5ff60270226ee593cab729b46bfff48bf2457c80c50c0167875` |
| `preprints/Endpoint-convergence-for-the-planar-Schrodinger-equation-September-24-2026/build/sections/01-introduction.tex` | `ab2181dc6b6b6f40459573525a2576591047b2ae` | `3da561ce70579cf37d51bbb12aff0220f450f40bc46aec3353ecaf7c9862e705` |
| `preprints/Endpoint-convergence-for-the-planar-Schrodinger-equation-September-24-2026/build/sections/05-frame.tex` | `18af67e69b060a3e127623015b386e63ceab435f` | `4a86810642f10f72af15c5afafb9a20eed4f8851c0359e7e2b0ef7d37f5ccd4e` |
| `preprints/Endpoint-convergence-for-the-planar-Schrodinger-equation-September-24-2026/build/sections/08-dyadic.tex` | `f18910c728d5f61957a559da10b30b8a331fcb3e` | `0d8c746dacc6fbfe4668729ddf94acdd7894f8faffcdb44ea062c5f5cf61dbee` |
| `preprints/Endpoint-pointwise-convergence-for-the-Schrodinger-equation-in-higher-dimensions-September-24-2026/build/sections/endpoint.tex` | `b39bb63d8fc776c5d93014c3b878b4d590d7ae5e` | `f03cabde72dc78032d2673b54f80dcd6a5da5f0017fd887442601cad30cbea3d` |
| `preprints/Endpoint-pointwise-convergence-for-the-Schrodinger-equation-in-higher-dimensions-September-24-2026/build/sections/fractal.tex` | `f19b7384acc7701ce60a3459ed508b4e40a0bbdd` | `5289faef80d35edd272db011181a923fb0a7d89c24d58d1b09f5c105aeba83c9` |
| `preprints/Endpoint-pointwise-convergence-for-the-Schrodinger-equation-in-higher-dimensions-September-24-2026/build/sections/introduction.tex` | `efb0b0568c54d91eb40a41459313c59a96ab6bb8` | `f9af96086233c047797281f4fae6fb4de8023f14d0b552a12e4228e4ae3687cf` |
| `preprints/Every-four-dimensional-Kakeya-set-has-full-Hausdorff-dimension-September-24-2026/build/sections/01-introduction.tex` | `47261a37c5661198bf8114c47dc8fce6324c7a6c` | `0fd938e2ce50cf4f76ceee333bf4158805c77dc4dcae2972f2249dbc218b57bb` |
| `preprints/Every-four-dimensional-Kakeya-set-has-full-Hausdorff-dimension-September-24-2026/build/sections/02-framework.tex` | `2cb57ede9ff053e9b3deadab92bfa544c10beb2f` | `53e11aade386a455e99202bb8fad6421789ee40644b80c0971c9b4b1daf648cc` |
| `preprints/Every-four-dimensional-Kakeya-set-has-full-Hausdorff-dimension-September-24-2026/build/sections/03-comparison.tex` | `8dceecf7e3c61662f9717fb7ce400c2d146bfac4` | `e795427deccaf52ae2fd3d3ab979c470b8e7938c30dd9bb7f38554619e04b9c1` |
| `preprints/Finite-generation-for-the-Kn-local-sphere-September-24-2026/build/sections/01-introduction.tex` | `750821ae9fe638cb785b798492b451900c961a8e` | `ef9d7f2ee35cd104080f9629b7fd2125eee016985f7d0a95bf1e24c8839f3d32` |
| `preprints/Finite-generation-for-the-Kn-local-sphere-September-24-2026/build/sections/04-completed-tower.tex` | `c1cf1288c77bdbfde6dee607ffdb6c51399649a4` | `457216de1da1943128750a26b0c5ff66dc0a64c1a91292114ecad320adb020c9` |
| `preprints/Finite-generation-for-the-Kn-local-sphere-September-24-2026/build/sections/06-independent-tuples.tex` | `e2a585ad3692f014490f83df2d3d302d416ed916` | `8817de8d18ca95984a364eda09c03a9e40623de75b5a7a0faffe128302bde984` |
| `preprints/Hard-sphere-fluctuations-on-the-regular-Boltzmann-lifespan-September-23-2026/build/sections/01-introduction.tex` | `18a097780185a88aa5b57470c4d38cf18ac8b948` | `f64b52941054e73c5a9e80ed7698c6a2d0a5d7f6894decd8c9dbb8fcd9d4c2a8` |
| `preprints/Hard-sphere-fluctuations-on-the-regular-Boltzmann-lifespan-September-23-2026/build/sections/03-dhm-inputs.tex` | `ffa665888b0880d2db70d38e5224930e8220825d` | `a2506a516767704d4d3630e65395ed7b9481fbcbddff912ad38ba2441e5c1cbf` |
| `preprints/Hard-sphere-fluctuations-on-the-regular-Boltzmann-lifespan-September-23-2026/build/sections/04-cluster-expansion.tex` | `87d6cdc96897bf2ee2a3f26fdd16c9129a36acef` | `5f824af314132999e830425354a43a273d2e17e14bf46d02a4d254917c8f8d47` |
| `preprints/L1-Embeddings-of-Graphs-of-Bounded-Treewidth-September-23-2026/build/01-introduction.tex` | `9dc4fda0b1686259acec33d1e67c2e8a0897a913` | `fb7423a7e0bb09830db501e04c7483625ab2c886a62f377790463d73dde40118` |
| `preprints/L1-Embeddings-of-Graphs-of-Bounded-Treewidth-September-23-2026/build/02-cut-laws.tex` | `37305e19574ff62ea248fe2b255cb94d726bffba` | `3aa42408ff84bfe6711dc44a1a6c958ed56a514bd81fa292cebe041fe7562cb2` |
| `preprints/L1-Embeddings-of-Graphs-of-Bounded-Treewidth-September-23-2026/build/04-perturbations.tex` | `707d10eb7773f6928ee4e64c03d26c925d11c398` | `b9fdd1848711b251cf03c8993aa6052083aaf23ea4d80a4cb57e53b31de95a2d` |
| `preprints/Near-square-root-logarithmic-integrality-gaps-for-uniform-sparsest-cut-September-24-2026/build/source/main.tex` | `296a6b9101c3c7202909ace704ef70ca53b32b6c` | `b74a80ea940c05a14aeff059d00fbd1b9013121482085de85a5e538d59228a93` |
| `preprints/One-sided-negative-sectional-curvature-and-the-holomorphic-Liouville-property-September-25-2026/build/01-introduction.tex` | `afd6d933a900be93d4c99b0c31bfc1f5e9581628` | `962a2f8821866f38e5a26a92df2e3a1479226df55b20e5ab4f51cd11038cdedd` |
| `preprints/One-sided-negative-sectional-curvature-and-the-holomorphic-Liouville-property-September-25-2026/build/02-tube.tex` | `5e2768bbc9c216503290db59f3d54aed3db760b3` | `aa6f49d2931fdc24269cc59f3fb7925fb32bfb7084255d4e2d49f01bb9bd533f` |
| `preprints/Planar-Graph-Metrics-Embed-into-L1-with-Constant-Distortion-September-23-2026/build/sections/consequences.tex` | `4ae337721fada5baa53473b160e0881d0ee48cfc` | `da98426d53c59547f6d6bbeb2cd42ca747ae25581ab69db8222e364abf3ca169` |
| `preprints/Planar-Graph-Metrics-Embed-into-L1-with-Constant-Distortion-September-23-2026/build/sections/introduction.tex` | `b4d28e92e4fdce849528f8fe18d71adf00137b2f` | `b5708dcb680dc251e950b8e6ba0b9095a540905e6ca453f45634ee48c6e36660` |
| `preprints/Planar-Graph-Metrics-Embed-into-L1-with-Constant-Distortion-September-23-2026/build/sections/main-packing.tex` | `5982ac56f0b20acf69a7b2950aa5ad5f32903249` | `c6a5484fe0eefd88ac2b2279c5d6ed607dd59d5cbc143fe4f187228759b15cd5` |
| `preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/build/sections/00-introduction.tex` | `0f6f4dcdd46d9e764b4f1e52718bf330cdc4313a` | `e9b9bf141d988f8b5ae76425301788eb05827eb0a4fc77ea646a5c56de3ee49d` |
| `preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/build/sections/04-compression.tex` | `a00953562b5176b746cf6efafc6061e93153f908` | `14772114a2b7b528f0c4b6c4fbbd47cae9d15c4392e6a6b8d5d30310ae8e9616` |
| `preprints/Prescribed-large-volume-charges-on-threefolds-with-trivial-canonical-bundle-September-24-2026/build/01-introduction.tex` | `b23b3c7a8dc4cd4281e933a8a24c8c1c1cbeef2a` | `7f32d9b4f0010f59bf91071b90a0e8ef4cec538bf3e2b44e5c56f3e0ba6a9841` |
| `preprints/Rigidity-of-Smooth-Billiards-with-a-Continuous-Caustic-Collar-September-24-2026/build/sections/01-introduction.tex` | `828a77b83fabf6f036f8f0f1c72ebadeb0174440` | `86088d1aa44fba799ad0816d050f4561edf8661f7eefe90eb252d3f91c5fb8e4` |
| `preprints/Rigidity-of-Smooth-Billiards-with-a-Continuous-Caustic-Collar-September-24-2026/build/sections/02-analytic.tex` | `f601f0cc7a902f321e13d2624f6da2c4c02fbc4a` | `dfc426c206a0aa488d5c38a959601f3a5456fa843ceb95f951abb05a6a61f23e` |
| `preprints/Tensor-Saturation-for-Even-Spin-Groups-September-24-2026/build/sections/01-introduction.tex` | `40979e08f21c5ed6444793d4a9cda979f20dad19` | `7f07ba369578304c87844a17c3fcf468c6439f3590f1f4f541a03845e01fbe89` |
| `preprints/Tensor-Saturation-for-Even-Spin-Groups-September-24-2026/build/sections/02-real-schedules.tex` | `69c68c454ba80d3a5f0db96e158f78984b89aa8f` | `18655dfbee0544d226efab52a148ad8a499ff1f2a788b311f728c70de63cb90b` |
| `preprints/Tensor-Saturation-for-Even-Spin-Groups-September-24-2026/build/sections/03-lattice-continuation.tex` | `d046db0787c06852685b9aa2748c54ef1ecd322d` | `4f66b6ebe0fd0e1808f627dded2e3eebbf622ebbf2ce938d171a58c20b3d3cfe` |
| `preprints/The-Boltzmann-Grad-limit-for-stable-radial-potentials-on-regular-kinetic-intervals-September-23-2026/build/sections/00-introduction.tex` | `9882d5e0c6ad6b04ad949b9a2bd95fb724a6ade3` | `962bdab244d290e3d2d909415832eb15467131845abd2f0c6ad5f069c411c84f` |
| `preprints/The-Boltzmann-Grad-limit-for-stable-radial-potentials-on-regular-kinetic-intervals-September-23-2026/build/sections/02-cell-expansion.tex` | `fbd230b9f9297a176257114679d4c4bd4a434fd2` | `fd459c6793db06bd414d73f6b031a2478fa78b954ffd4ef2225eba4ef6f9b329` |
| `preprints/The-Boltzmann-Grad-limit-for-stable-radial-potentials-on-regular-kinetic-intervals-September-23-2026/build/sections/03-centering.tex` | `4a76b54da77d4af8cee654c1b459ed2a53b20692` | `47401ddf197e34c4a98f8563a30c64cc72e76ff30e17b014534b5fca4b34af02` |
| `preprints/The-Gaussian-free-field-limit-of-the-balanced-six-vertex-model-with-variance-multiplier-1-over-arcsin-c-over-2-September-23-2026/build/sections/01-introduction.tex` | `e09004eca55aedd1fea979ef91de722e2f2ab5fa` | `141242b050b8526ad85a065dfdf9007286c3bf75ef710d8dfce7063421f2ad7d` |
| `preprints/The-Gaussian-free-field-limit-of-the-balanced-six-vertex-model-with-variance-multiplier-1-over-arcsin-c-over-2-September-23-2026/build/sections/02-finite-rows.tex` | `3ee4066e4268b93683d13f93dc956754e20f051e` | `2718665664280d1acbfd3af5c377213f0cabef9ca2006552fbf6edf9657bcff3` |
| `preprints/The-Gaussian-free-field-limit-of-the-balanced-six-vertex-model-with-variance-multiplier-1-over-arcsin-c-over-2-September-23-2026/build/sections/07-probabilistic-endgame.tex` | `8a18e4e999025e674e69672570de7b90e21b544a` | `eda26425308f33af6dac3e5d08e885d34872c5efefebd35e47c6dbaa828fbc3b` |
| `preprints/The-Kakeya-maximal-conjecture-in-three-dimensions-September-23-2026/build/sections/05-inputs.tex` | `ed56986ab92f34a3e134d59cfef5269f26a21b45` | `3bcae95aad328d2d021aa57b667302c1b338657d57499fe480980b0c3554399f` |
| `preprints/The-Kakeya-maximal-conjecture-in-three-dimensions-September-23-2026/build/sections/introduction.tex` | `ee28923937a3162955a017544a87f5bae6556cb4` | `1f51166fb0e23467ffac556f0e2c434c16d53067a7ee378b509bbd02d9810fc5` |
| `preprints/The-complete-Crouzeix-theorem-September-23-2026/build/main.tex` | `2ace452c83a9ceb994a87ae9009441706d90a961` | `8a5de532bd3bd4c0b84cc8114c22175968813a6e984ced0d1bf48011270e621c` |
| `preprints/The-crossing-number-of-complete-bipartite-graphs-September-23-2026/build/sections/introduction.tex` | `27c501ed2b5c4fa6dd424ef44905a239407376c2` | `dc78139c31a33f51d4a07a6dd79943434af1cbc2bab0af73662ffcdab7b3be73` |
| `preprints/The-crossing-number-of-complete-bipartite-graphs-September-23-2026/build/sections/subspaces.tex` | `dcdce1c0b38ed69524f84d4b43c7eeb3953891bc` | `e76cf72bfac2fd79fb97aa7392a568c6427ed90fa174bc593e012b3c4a2234ed` |
| `preprints/The-crossing-number-of-complete-graphs-September-23-2026/build/main.tex` | `826c79722317e701a7c77e9dcc0bb5e082f2bc39` | `5ae2c60704054f1b45290463c038c32335cc1554c5cc7dcee53518a045472301` |
| `preprints/The-equivariant-cohomological-Hikita-conjecture-for-arbitrary-quivers-September-24-2026/build/sections/counting.tex` | `9cc41acbcd938685dd08e261391018ba9c908e6b` | `10859f6ab290811c40bef1992379cda73aff7e7618b0d711dc8e5dfe50bdc8a9` |
| `preprints/The-equivariant-cohomological-Hikita-conjecture-for-arbitrary-quivers-September-24-2026/build/sections/introduction.tex` | `9217752912eb62c29136b080eee532ed96fbe0c2` | `e33c1de4f8e5388ddffa044b094467ceb9c46d49be7937d834fe76f883cbb7ca` |
| `preprints/The-low-temperature-Sherrington-Kirkpatrick-fluctuation-scale-September-24-2026/build/sections/foundations.tex` | `765935aca07d7956d1d60f65720b3b3560cbbd6f` | `b1a84904f5d023a3e58f576ab4fccaead4b97b75e9ebaa286939884bc5b3f2ab` |
| `preprints/The-low-temperature-Sherrington-Kirkpatrick-fluctuation-scale-September-24-2026/build/sections/introduction.tex` | `2f7b4fbadef54cde6a70c207228b57f365e361ea` | `571b41d477119572a704593b6342331cef3b1d9d11967a377935c0ad0108f502` |
| `preprints/The-low-temperature-Sherrington-Kirkpatrick-fluctuation-scale-September-24-2026/build/sections/profile.tex` | `7389931f80f4512f460120dd360452d701575779` | `91bd1fa32a9164bf1764deb222d165dcca5bb95a63fbd16e6368ada60d53ba4f` |
| `preprints/The-low-temperature-Sherrington-Kirkpatrick-free-energy-limiting-law-September-24-2026/build/sections/01-introduction.tex` | `7b27a49e9fcc96d5ffe6cca6395d4bd062eb765a` | `c931435d1f3b63a2ae2a8ab64bea231d895f396c8657f611a0e46fb04cca823e` |
| `preprints/The-normalized-volume-gap-in-dimension-four-September-24-2026/build/paper.tex` | `1d40f81d931acdbac50d964fd0b9ce15dd44e693` | `2e1eb5a05a308182d34d75eb428474fbe11cce86445cb01bc4e654e9a5e25390` |
| `preprints/The-ordinary-double-point-gap-in-every-dimension-September-24-2026/build/sections/01-introduction.tex` | `692227fa60ce543eb6615dd57dfb1d74080f1669` | `508d1b624f4cff3ea2317ee0822aa4f6e8650c9c1741650c21940850e171a31a` |
| `preprints/The-ordinary-double-point-gap-in-every-dimension-September-24-2026/build/sections/02-cone-reduction.tex` | `01cccd074fd1dc2e5799e595f70cf0b6f77cb991` | `ae291fa3bae1940acb43296a0e5c110f1334106eb5d5738d36ae3bbbd1df644b` |

## Disposition and cumulative coverage

{'UNFORMALIZED': 18, 'FULL_SEMANTIC_MATCH_PROVED': 3, 'ASSUMPTION_GAP': 2, 'PROPOSITION_LEVEL_ALIGNMENT': 1}. Cumulative after protected admission: 278/372 (62 full,75 aligned,62 gaps,79 no mapped); 94 remaining including separate legacy 342. No fresh compiler replay, proof certification, or campaign-wide theorem validation.
