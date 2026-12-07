# ANT26 — Anthropic mathematical release intake

Scope: immutable source acquisition of anthropics/formal-math, plus discovery references for companion releases. No proof replay, theorem-semantic equivalence, novelty, programme promotion, or certification is asserted.

Source: https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b (2 December 2026), Git tree 2855a2c756dd3a374c3056cd2355fe550c1045d7. SOURCE_LOCK.json and SOURCE_OBJECTS.jsonl bind the six project families, ten comparator configurations, 555 theorem/configuration pairs, 6,584 source files, 6,571 distinct Git blobs, and 81,230,184 bytes. All file Git blob SHA-1 and SHA-256 identities recomputed from the CHAD bare Git cache (execution captures cc53ba1c3a204990882e4f2392c16612 and subsequent inventory build); no new Lean execution. The root Apache-2.0 license and project NOTICE files are locked; no blanket adjudication of third-party rights. Public records contain metadata/configuration facts rather than copied paper/proof bodies.

## Candidate routes (provider-reported claims only)

| Project | Source scope | Candidate route / separating obligation |
|---|---|---|
| zeta23 | More than two-thirds simple critical-line zeros | RH: separate density, simplicity, cumulative and Dirichlet variants from full RH |
| 3sum-apsp | Word-RAM 3SUM and min-plus/APSP improvements | Complexity atlas: integer bit width, uniformity, machine model and item-by-item statement match |
| eth | Counting k-CNF subexponential bound and claimed ETH refutation | PNP-ABOVE: precise quantifiers, input encoding, constants and comparison with OAI26 ETH |
| vp-vnp | Hamiltonian cycle/permanent circuit and approximation lower bounds | PNP-ABOVE: field/characteristic, circuit model, closure, uniformity; compare OAI26 November family rather than infer priority |
| lattices | Four papers on lattice algorithms and cryptography | Arithmetic/quantum computation: exact hypotheses, quantum word-RAM semantics, separate supporting theorems; provider says manual-only, not submitted to Palomar |
| isp-hilbert-spaces | Claimed bounded operator on complex l2 without nontrivial closed invariant subspaces | Functional analysis: boundedness, complex Hilbert model, invariance and nonvacuity; isolate three comparator targets |

## Companion release references (not acquired or replayed by this intake)

- Fermat's Last Theorem: https://github.com/anthropics/fermats-last-theorem/tree/6e837e75355538c7f80bab5b956861e86c4eacc2 (24 Sep 2026 revision, tree 443edf11d3610bc14f267534862c19124f2cb7a4); separately released formalization of known mathematics. Source acquisition/replay is distinct from new mathematical results.
- RH/Dirichlet GRH: existing MATHFORGE #577, RH-A26-WP00. Shorter author-related rewriting at https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207 (25 Nov 2026, tree 5eb1240f03e791edd3fc7aa84a3a7d8dc3997b7f). Preserve original author archive and community rewrite distinctions; do not duplicate existing assignment or substitute editions.
- Mathematical physics: https://hexagonmath.org/2611.00175v1 (Hawking–Page transition at weak coupling), https://hexagonmath.org/2611.00174v1 (spinless modular bootstrap at large central charge); Anthropic announcement https://www.anthropic.com/research/claude-black-hole-physics (17 Nov 2026). Versioned manuscripts identified; accompanying formal evidence not acquired here.
- BootLoops: https://www.anthropic.com/research/claude-shaped-science and https://bootloops.ai; reported 36 manuscripts across 18 fields, not 36 independently verified mathematics results. Matthew Schwartz owns and maintains BootLoops; Anthropic-hosted research report is not an Anthropic-owned corpus. Methodological reference, no cohort launch or supersession of existing experimental hold.

## Next evidence action

Build a governed provider adapter and admission candidate under the existing external catalogue/import registry; preserve metadata-only rights posture until per-source rights reviewed. Do not automatically modify admitted provider authority, campaign status or Claim Ledger. Normalize exact challenge/solution statements, tool/dependency pins and target-level source bridges; collect upstream CI/Palomar evidence separately from GCL replay. Prioritize VP/VNP, ETH and ISP because of overlap or consequence, then the other projects. No full proof jobs or comparative experimental cohorts launched.

Reproduce source identity from the exact Git commit (not moving main). Use git ls-tree -r -l -z, git cat-file --batch, Git blob hash = SHA1(blob header + length + NUL + bytes), SHA256 of raw blob; compare every row and manifest counts. Inventory verification does not establish proof correctness.
