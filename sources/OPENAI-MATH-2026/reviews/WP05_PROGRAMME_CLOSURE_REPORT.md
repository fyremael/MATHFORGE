# OAI26 bounded programme closure

Source pin: OpenAI/math 1581d4cbdd69a0faf34b2089614fe2a814316a6a, tree 45074722c918576d65b4c8be9686c76f508ba696. Programme: [MATH-PROGRAMME #2850](https://github.com/grandchallenge/MATH-PROGRAMME/issues/2850). This is closure of the authorized evidence and triage deliverables, not closure of 372 mathematical problems.

## WP00: exact counting discrepancy

The new exact-source inventory reproduces the 372 families, 719 active manuscripts, 173 formalization source-paper entries, 200 indexed declarations and 189 indexed configurations. The full pinned tree contains 416 comparator configurations, 537 distinct theorem-target/configuration pairs (536 distinct theorem names), and 65 definition-target pairs. All 416 configurations are linked from exactly one of 242 numbered scope documents. Every indexed declaration now has an explicit source-scope attribution to one of 136 families; these agree with the preceding WP05 scoped references/candidates. These edges establish source attribution, not theorem equivalence. The 242 scope documents contain 341 PDF links; two are historical editions outside the current catalogue (342 and 376), not missing source files. F337's exact document links the sharp integral fillings manuscript and two comparator configs; it does not establish coverage of the other family manuscript.

The published 300/719 top-line count is not reproducible from the supplied catalogue counting rule. The YAML explicitly says Partial progress. The 227 additional configurations, 337 additional theorem/config pairs (336 additional names) and 65 definition pairs must not be treated as 100 missing proofs. Supporting results, multiple results per configuration, and repeated targets make those counts different units. WP00 terminal: EXACT_COUNTING_DISCREPANCY.

## WP01: historical replay register and noncoverage

All 200 indexed Lean build/axiom pass records and all 200 hardened exit-zero comparator records are retained; the 220 Lean receipt rows are deduplicated by declaration for the 200 coverage count. Recovered 24 missing first-batch Lean artifact IDs and ZIP digests using original upload logs; recovered 195 missing Lean receipt job IDs across 58 distinct runs. Two rerun shards require the first attempt, not the latest failed attempt: the original artifact IDs match the first-attempt upload logs. Recovered all 14 missing comparator ZIP digests, the successful attempt-2 job for index 153, and exact source-pin/sorted-crosswalk dispatch bindings for all 17 former index-only rows. 51 comparator job logs and their execution-step readbacks bind the recovered identities; the logged command and successful isolated execution are not a substitute for the redirected comparator output.

Original archives for 176–178 were still available and are retained as byte-verified encoded ZIPs in WP01_FINAL_RECOVERY_INPUTS.json. All 33 receipt-listed members, three source hash triples, exact run/head/target, unchanged Lake manifest, hardened exit and explicit Lean/Nanoda acceptance markers were checked. No fresh proof run was needed. The other 38 absent explicit-acceptance records returned HTTP 404 from the artifact provider (indices 153–175, 179–193). They are individually marked exact noncoverage of direct acceptance text/field, not failed proofs; do not claim that the original bytes have been reverified. Historic protected receipts retain their recorded evidence strength. The first-25 recovered upload identities likewise do not imply fresh archive retrieval. WP01 terminal: CORPUS_REPLAY_REGISTER_WITH_EXACT_NONCOVERAGE; 162 direct acceptance records, 38 qualified historical hardened exit-zero records; no missing run/job/artifact/archive-digest identity in the consolidated register.

## WP05: closure overlay

WP05_PROGRAMME_CLOSURE.json overlays the new source inventory and technical receipt register on the immutable WP05_FINAL_RECONCILED_372_FAMILY_VERDICTS.json. The prior snapshot's 159/41 counts are historical, not current. All family classifications stay unchanged: 70 full statement-model bridges, 87 proposition alignments, 87 gaps, 128 bounded no-map; 19 WP04 cases; 371 unresolved family verdicts and F008's one prior scoped acceptance. Zero new family proof verdicts and zero certifications. F342's superseded cone claim remains quarantined at claim level; three withdrawn manuscripts remain quarantined. No source upgrade, new theorem proof campaign, or MATHCERT action authorized or claimed. Additional formalization targets outside the original 200-indexed scope require separately bounded work.

The terminal discrepancy and exact noncoverage are explicitly permitted by the WP00/WP01 assignments. Their deliverables and the WP05 overlay are suitable for protected admission with those residuals. Closing the bounded tracker does not attest collection-wide correctness. Remaining mathematical, publisher-accounting, and artifact-retention limitations remain explicit.

## Reproduce

From repository root:
```sh
python sources/OPENAI-MATH-2026/audit_crosswalk.py --check
python sources/OPENAI-MATH-2026/reviews/build_wp00_final_counting.py --upstream-repo /path/to/pinned/openai/math --check
python sources/OPENAI-MATH-2026/reviews/build_wp01_final_replay.py --check
python sources/OPENAI-MATH-2026/reviews/build_wp05_programme_closure.py --check
python -m unittest discover -s tests -p test_openai_math_programme_closure.py -v
```
Without an upstream Git checkout, the first new builder validates the committed inventory and crosswalk relationships locally. It does not claim a fresh upstream source read. No new expensive workflow dispatch is necessary for this bounded reconciliation.
