# RH-A26 final evidence dossier (candidate)

Scope: MATHFORGE #577 external source and semantic intake. Not certification, authorship, or protected RH-001 status change. Final material review remains pending.

## Identity

Companion evidence-manifest.json binds the original PDF, all 14 parts, assembled archive, both shorter editions at lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, exact toolchains, manifests, root files, comparator inputs, external logs, original scoped replay and six mathematical notes. Seven deterministic evidence checks pass. Original archive SHA256 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc; short archive SHA256 55b10ac94709eb3e00a3841b6c4e46c0ba6eefca9bda1f8f815f3b9630cfc3cd. All three Statements.lean files are byte-identical (79ef7ca776e42abe1f46caee13ea09bd19f1e2d0b1620d8d5d200258f33b47bf); headline names and types match. Not identical proof terms. Original privately retained, redistribution entitlement not established; shorter editions Apache-2.0 subject to NOTICE and attribution. Do not redistribute original bytes.

## Five theorem cards

1. riemannHypothesis : RiemannHypothesis. Nontrivial zeros of continued zeta have real part 1/2. Excludes negative even integers and the convention at the pole 1. Protected Solve interface blob da4a0b9b30be28c11bc9c25323aeb53b5f065aca gives definition equality with Mathlib RH by rfl; source-level match, not new cross-toolchain kernel replay.
2. riemannZeta_eq_zero_re : RiemannZetaZerosOnLine. Expanded same proposition, same exclusions; not stronger.
3. LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf. Every positive modulus and complex Dirichlet character, primitive or imprimitive, has continued L-function nonzero for Re(s)>1/2 except principal character at s=1. Not raw Dirichlet LSeries. Modulus enlargement multiplies by Euler factors; nonzero product implies original factor nonzero without division. At s=1 use classical Dirichlet nonvanishing.
4. LFunction_eq_zero_re : DirichletLZerosOnLine. All zeros in open critical strip have Re(s)=1/2 for all characters. Functional equation reflects to 1-s and inverse character; gamma factor nonzero in strip. Apply half-plane theorem twice.
5. LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine. Restricts card 4 to conductor equal to modulus. No general automorphic or Dedekind zeta GRH assertion.

Protected PR #587, audit blob d861022a6b47b250b6b37de71e49f5b413fbfb6d; original and rewrite root files inspected directly on 2026-12-11. Protected RH-001 WP00 excludes a separate Dirichlet GRH target.

## Trust boundary

MIT Andrew Sutherland reports updated 2026-11-27 17:27 UTC. Original build, sandbox reproducibility, kernel replays, nanoda, con-leche, con-ron, lean4lean and comparator succeeded. Both short editions pass paranoid comparator. Original environment contains 15 core axioms; each of five headlines in each edition depends only on propext, Classical.choice, Quot.sound (all 15 records checked). Existence of sorryAx or trustCompiler in environment does not imply target dependence. Challenge.lean in short editions deliberately uses five sorry placeholders as specification; Main does not import it. Root import inspection is not a transitive trust audit; external axiom and comparator records supply proof-relevant evidence. Readable second-machine lean4lean run stopped for memory, no verdict, not mathematical rejection. Compact passed twice. Local GCL original Lemma K compilation, joined theorem axiom audit and two target kernel module checks pass; reconciliation 14,667 both-matching, 13,242 warning-associated, one external manifest disagreement, zero unexplained. No complete local headline replay.

## Mathematical evidence matrix

- Core #7547121598: discriminant inequality, trace/greedy spreading, Gram determinant comparison, cancellation and one-sided criterion. Supplied formal parameter existence and twist-zero-density selection. Fixed-modulus PNT at remote cutoff is unconditional, not RH.
- Height #7570181524: exact Hecke ratio height cancellation and uniform root-of-unity avoidance. Seesaw, test-form construction and local arithmetic inputs supplied.
- Derivatives #7584308064: coefficient noncancellation, factorial rate, degree allocation and common multiplier. Correction: negative valuation of c_p in inert coupling branch holds only for p>2, as Couplings.lean explicitly requires. It is zero at p=2. In the actual admissible construction d is a prime congruent to 7 mod 8; QuadField.chiK_two in Lib/General/NumberTheory/ImaginaryQuadraticField.lean gives chiK d 2 = 1, so 2 is covered by the split branch of leastValLE_twelve in Cases.lean, not by the inert coupling. This corrects the earlier explanatory omission without changing the supplied proof. Formal group/geometric realization supplied.
- Denominators #7586039126: terminal Selmer factorization, Smith/Fitting bound, coefficient cancellation, simultaneous operator selection. Reciprocity, local defects, auxiliary-prime norm, gluing and representations supplied.
- Upper bound #7587373931: null-frame congruences, jets, colength/exceptional-prime sum, scale/period cancellation, normalization and index. Kernel, Hecke near-inverse/transfer, source basis supplied.
- Orbital #7615055488: lattice zeta/packing, multiplicities, weighted Fourier singularity, Schur assembly and filling. Frame moves/gauges, Bessel integrals, tail, normalization and near-isometry supplied.

Principal-theorem-input reconstruction, not every proof. Original RowsND/RowsDeg/RowsOne, selected-family pins and epsilon budget remain not independently reconstructed; separate readable route does not identify original and rewritten orbital families. No demonstrated defect in supplied proofs. Historical RH_A26_RELEVANT_ORBITAL_UNIFORM_MOMENTS_OPEN not silently promoted. Final Adversary/Referee review exact dossier and notes, correct material errors, distinguish unresolved vs supplied checked theorem inputs.

## Replay and cost

Compact is lowest-cost additional full comparator route, not an interchangeable proof for reconstruction. External compact remote runtime 2h11m on very large host, lean4lean 7 GB; readable lean4lean 332 GB, original export ~61.6 GB/paranoid peak 98.8 GiB. CHAD actual 31 GiB RAM, original Lean workspace mount 11 GiB free. Do not run heavy replay there. If required, existing Colab CPU/high-memory route, capacity/quota/budget/sandbox availability preflight and small toolchain smoke test. Proposed starting sizing for preflight 16 GiB RAM plus build headroom, 30 GiB free disk plus measured cache/build needs; not guaranteed sufficient. Pin commit, archive, Lean v4.35.0 and Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Commands: lake build Main; lake env lean scripts/PrintAxioms.lean; lake comparator --paranoid. Capture all five statement/axiom outcomes, kernels and exit; bind receipts to exact job/source. No fresh full replay. Original intake required a bounded replay plan; material semantic reviewer must dispose whether external checks plus scoped replay suffice. No redundant replay without material need.

## Candidate disposition

Source identities reconciled, semantic cards source-matched, external formal evidence positive, scoped local replay retained. Principal mechanisms reconstructed from theorem inputs. Final disposition pending protected manifest admission, exact material review and disposition of residual obligations, including original archive rights. No certification, promotion or RH-001 status change. Consolidate existing public guide/audit only after applicable review. Close #577 only after documentary ledger, protected admission, live readback and custody/queue reconciliation.
