# RH-A26 original global duality replay closeout

Authority: external-source audit MATHFORGE #577; extends protected #641–643. No certification or campaign promotion. Original archive SHA256 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc. Lean v4.33.1 compiler 819816b2e0a3bf405af45ae5c7af2491d8f5bee6; Mathlib 0df444a360eaa60ab8c11dca51a86af692955474; original package manifest fee57ee9ed399d0a638ca955e5ad40a37a36eeb9b6dfd9f5964114fa7bbe4774. Official pinned dependency cache, not independent rebuild of dependencies. Original source digests verified, no source changes. Local OS-only execution, not independently authenticated.

## Actual replay

Global build windows 1 and 2 exited 124 (time budget), window 3 exited 0, 1:15:28 elapsed, 8163376 KiB max RSS; 1917/1917 global modules, 1927/1927 combined unique modules. Both original declaration audits and separate target leanchecker exited 0 (dcf7bce0a33046d8a3e40a0df2595f25). PositivityTheory.Lit1.PTN.poitouTateNormalised_holds : GlobalTheory.Published.PoitouTateNormalised and GlobalTheory.PoitouTateConj.poitouTateDuality_of_normalised each depend exclusively on propext, Classical.choice, Quot.sound.

The supplementary joined audit initially failed because theorem syntax lacked an explicit type; its misleading subsequent axiom output is rejected. Retained failed log; corrected only the audit harness with explicit GlobalTheory.Published.PoitouTateDuality type, replay exit 0 (f7a6b11a40bd493088e8aa99d839480f). The composed theorem gcl_original_poitou_tate_join has exactly the required type and same three axioms. Original source unmodified. Earlier local top_locfin and top_tate independently checked in #643. All three foundational inputs now have direct GCL original-source compilation, target-module kernel replay and exact declaration-level axiom evidence.

## Reconciliation

Receipt 0592f6b57eab461ba8b575b8c5df8c74: all 1927 source hashes match locks; all corresponding external compiled hashes agree across MIT's two manifests. Local 1390 byte-identical, 537 differing, all 537 warning-associated, 0 nonmatches without warning; not an exhaustive bytewise causal explanation. Global subset 1381 identical, 536 warning-associated differing. GcohTop and PoitouTateNormalisedHolds exact external matches. PoitouTateDualityOfNormalised warning-bearing local hash 0bc0a117d31d4d899a1926a1b9250f275becf93905503355cbb30bfd2992205c vs external 00e1f643ee57cb8bf00a7eb9158d8303719aa8f64dea07ff039127614f0f0486; target kernel replay passed. Not exhaustive local leanchecker of all 1927 modules.

Retained SHA256:
- combined reconciliation TSV fd498e132e7c32b530afdcfc2c4985a2ba38bdc87adc3fa284d8b43f97af1a33
- global-axioms.log a5b2d722fa74cf75d6a9a0dd5cb63dd18a5ad5fe6eee23250341f5aaea4c65e9
- global-target-checker.log 23eeec7391dfb359d0e428ae3ff32ec575382d2af105dc72d85ae7e63f48ec94
- global-joined-axioms.log c37e724e178dd8034bb6b2b3c1e541038ba80afd5c8b2ee3a50b355bff87875d
- global-build-3.log c4418b97a100ac16f11042bb93d30881abbb3fac801e8b21897f9c5986060691
- corrected audit harness bd348328c658fb5895c693814a4ed9f476bb2e304d7e99e06c7aa991dac94ede

Boundary: RH_A26_ORIGINAL_FOUNDATIONAL_DUALITY_TARGET_REPLAY_PASS__BODD_DOWNSTREAM_RECONSTRUCTION_OPEN. Next substantive mathematical obligation: readable BOdd and downstream RH/GRH proof-spine reconstruction, distinct from already reconciled external full-proof kernel/statement checks. No GCL certification.
