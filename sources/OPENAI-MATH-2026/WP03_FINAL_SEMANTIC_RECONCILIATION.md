# WP03 closure: legacy F342 and complete 372-family semantic disposition register

Assignment: MATHFORGE #332, within MATH-PROGRAMME #2850. Bounded source-semantic review closure, not WP00/WP04/WP05 or parent programme closure. Provider remains metadata-only SOURCE_LOCKED. No independent proof certification, priority adjudication, promotion or MATHCERT.

## Legacy F342: Donaldson's tamed-to-compatible conjecture

**Family disposition: ASSUMPTION_GAP (claim coverage), with VERSION_MISMATCH flag.** Main existence proposition has an ordinary mathematical model bridge; current edition's additional cone claims have no selected comparator. This bounded review disposition is NOT full manuscript semantic admission under dedicated SEM342 gates.

### Exact editions and target

September 23 and October 6 introductions have identical main theorem blocks: on a closed connected smooth real four-manifold, fixed smooth almost complex J tamed by a symplectic form implies existence of some compatible symplectic form. No prescribed class, no integrability. Current catalogue names October PDF; scope doc 342 and formalization.yaml name September. Both PDF bytes, introductions and revised cone section identified below. TeX compared, not rendered PDFs. Comparator selects only OAI.TamingCompatibility.taming_implies_compatibility; challenge definitions and theorem signature match actual Model.lean and Main.lean after isolating blocks. Main imports 16 analytic/geometric modules, not extra displayed premises; no transitive proof-body audit. Challenge sorry is a test hole, not proof evidence.

### Model bridge (ordinary mathematics, distinct from kernel status)

Space = EuclideanSpace R (Fin 4), standard full-space model without boundary. Coordinate identification with R^4 gives usual Euclidean smooth atlas. ChartedSpace and IsManifold infinity express smooth transition maps; T2, second countability, compactness, connectedness give conventional closed connected smooth four-manifolds. Conversely such a manifold supplies these structures via smooth atlas. J induces orientation, no orientation premise. Smooth fiberwise linear tangent map squaring to -I is exactly a smooth almost complex structure: evaluate on local constant basis sections to obtain smooth matrix columns; conversely smooth matrix field defines smooth bundle map. TwoForm is raw continuous alternating bilinear datum, not automatically smooth.

Forward smoothness and closedness: inverse chart is a total Lean function smooth on its open target; substitute as test f with U the target, exactly the simplified #328 proofs. Global bump extension sufficient but unnecessary. Conversely if local inverse-chart coefficients A are smooth and closed, each point of any open smooth test (f,U) has neighborhood on which f lands in a chart. Write h=chart composed with f there. Chain rule identifies pullback with A(h(y))(Dh(y)u,Dh(y)v). Each coefficient is finite sum of smooth coefficient functions times two first derivatives, hence smooth. Exterior derivative is h* dA by chain rule and cancellation of symmetric second derivatives under alternation, hence zero. Locality on open domains yields universal tests. extDerivWithin uses ordinary derivative at interior points, and alternating derivative is coordinate exterior derivative. Chart changes give same identities. Ordinary mathematical proof, not new compiled Lean converse theorem. Prior atlas E/S/C argument consistent after removing unnecessary forward extension.

Taming positive on (v,Jv) implies nondegenerate: radical vector has zero evaluation. Invariance alpha(Ju,Jv)=alpha(u,v). For g(u,v)=alpha(u,Jv), alternation and J²=-I yield symmetry iff invariance: g(v,u)=alpha(v,Ju)=alpha(Jv,-u)=alpha(u,Jv) under invariance; symmetry gives alpha(Ju,Jv)=g(Ju,v)=g(v,Ju)=-alpha(v,u)=alpha(u,v). Taming gives positive definiteness; smoothness follows local coefficient products. Thus ordinary main-statement equivalence, not main proof validity. Native algebra and forward chart implications have historical kernel evidence; reverse Lean equivalence and dedicated manuscript gate remain open.

### Corrected cone scope and separating witness

September unconditional Kt=Kc+Hminus is superseded. October sets V=(Hminus)^perp, C=Kt intersect V, Kt=C+Hminus, Kc={a in C: a.y>0 for all nonzero y in closure C}; only if hminus=b2plus-1 is Kt=Kc+Hminus asserted. b2plus=1 gives equality. None of these cohomology claims is selected existence theorem.

On flat T4 take U=dx1∧dx2+dx3∧dx4, V0=dx1∧dx3-dx2∧dx4, W=dx1∧dx4+dx2∧dx3. f=sin(2pi x1)/4, k=sin(2pi x2)/4, r=sqrt(1+f²+k²). F=(U+fV0+kW)/r defines orthogonal J (self-dual norm sqrt2, matrix square -I). eta=U+2f dx1∧dx3+2k dx2∧dx3 closed, invariant, Hermitian eigenvalues r±sqrt(f²+k²)>0; sine terms exact via periodic cosine primitives, [eta]=[U]. Positive witness of coexistence. Closed anti-invariant forms self-dual, harmonic, constant by flat torus Fourier series. Constant aU+bV0+cW orthogonal to F forces a+bf+ck=0 everywhere, hence all coefficients zero, Hminus=0. Closed tau±=U±V0 tame J since invariant projections (1±f)F/r positive. Intersection zero since U²=V0². Compatible representative of either class would wedge strictly positively with other tamer (positive invariant parts wedge positively in J-unitary frame, anti-invariant part wedges zero), contradicting zero cohomology pairing by Stokes. Thus Kc nonempty but Kc=Kc+Hminus strictly contained in Kt. T4 b2plus=3, hminus=0 violates revised equality hypothesis. Refutes old unconditional equality, not main existence or revised duality theorem. Nine exact algebra/matrix tests passed fresh unittest discovery; harmonic/cohomological arguments ordinary math, not Lean checks. Initial script invocation ran only six tests because unittest.main precedes second class; discovery recovered nine without protected code change.

### Historical receipts and downstream consequences

FAMILY342_COMPARATOR_ADJUDICATION.json records explicit hardened acceptance of the exact declaration at run 40041645086, job 120713859317, artifact 12541759822, head 470398de928083cf7f890edc99d459aa43b1c38d; Lean job 120713859486 permitted axioms propext, Classical.choice, Quot.sound. Separately WP01 index 168 run 41915224953 artifact 13368649017 has exit zero without explicit acceptance. Distinct receipts; no retroactive upgrade to index row, no fresh artifact read. Historical artifact expiry noted. SEM-002 four-declaration and SEM-003 nine-declaration receipts (40089468868,40094136070) accept scoped lemmas. #328 protected merge 85c26cab0527045dd0305a878c8c563c87993375 replay 40156655680 success, both direct forward files retained. No reverse Lean equivalence inferred. Current WP04 wave16 and WP05 canonical portfolio already quarantine superseded claim and distinguish main theorem; first-wave WP05 row historical unresolved, canonical row unresolved. Do not overwrite those separate verdicts or generalize technical corpus results. Closure provides scoped evidence for later WP04/WP05 ingestion, not authority to close them. No fresh long proof or artifact replay needed to classify explicit gap.

## Campaign reconciliation and claim boundaries

All 19 ordinary reports (pilot plus cohorts 02–19) re-read at protected base and checked byte identity against individual merged revisions; exact RESULT/1 receipt selected by anchored PROTECTED_MERGE field, not incidental predecessor references. Extract one primary disposition per heading/row, not secondary corollary qualifiers. 371 distinct IDs exactly active catalogue minus 342; add F342 above, 372 distinct IDs, zero missing or extra. Counts: 70 FULL_SEMANTIC_MATCH_PROVED (scoped ordinary statement/model bridge, NOT proof validity); 87 PROPOSITION_LEVEL_ALIGNMENT; 87 ASSUMPTION_GAP (including 342 scope gap); 128 UNFORMALIZED (bounded no mapped declaration, NOT proved absence or failed proof). F003 retains pilot qualified alignment, F008 pilot class, F011 scoped gap; later dedicated proofs/receipts may refine claims but are not silently promoted in rollup. Secondary qualifiers remain in reviews. Exhaustive family review register, not 372 full proofs or 719 individually certified manuscripts.

Denominators: 372 numbered families (not consecutive integers), 719 distinct active PDF paths, 173 source-paper metadata records (172 active paths touching 135 families, one historical F342 path), 200 distinct comparator/declaration entries (189 config paths,192 solution paths), zero explicit declaration-family edges in original manifest, publisher reported 300 formalized top-line results. 237 source-unmatched families differs from 128 bounded no-map reviews. 200 WP01 receipt rows, 200 hardened exit zero, 159 explicit accepted, 41 without explicit acceptance in index; F342 separately recorded acceptance as above. Reported 300/719 not reconciled to 200 entries; do not infer 100 absent proofs. WP02 30 risk rows = 3 withdrawals (not active families),14 repaired editions,13 dependent citation editions; F342 high-risk revised edition. No inference all changed proofs or citations verified. WP00 source inventory reconciled within explicit scope; missing publisher mapping and exact declaration-family joins downstream obligations, not reasons to invent edges. WP03 closure complete when admitted/read back; WP04 hostile review, WP05 portfolio updates and overall programme separate.

Exact upstream 1581d4cbdd69a0faf34b2089614fe2a814316a6a; tree 45074722c918576d65b4c8be9686c76f508ba696; protected input base 4f57b6067b55fc66582bcb27aa8282809fb5387c.

## Admission provenance

| Cohort | PR | Exact protected merge | Completion receipt | Report blob |
|---|---|---|---|---|
| 01 | [#663](https://github.com/grandchallenge/MATHFORGE/pull/663) | `eca665fc070058874696dfd71af5fa77c7b82a60` | [7327632104](https://github.com/grandchallenge/MATHFORGE/issues/332#issuecomment-7327632104) | `ea81a65dfe5f1fdff205a7d94a110bc9a0d205b7` |
| 02 | [#666](https://github.com/grandchallenge/MATHFORGE/pull/666) | `1f3831e3c0f103636cb33728e692bbc54a5b7a00` | [7345815489](https://github.com/grandchallenge/MATHFORGE/issues/332#issuecomment-7345815489) | `0914ad02dff93f6b473da2f9d467bfa37cd896cd` |
| 03 | [#669](https://github.com/grandchallenge/MATHFORGE/pull/669) | `2f42bfea98867b41a1e9197ff33db464c54e3f39` | [7346999147](https://github.com/grandchallenge/MATHFORGE/issues/332#issuecomment-7346999147) | `dc1573336477bd19fa170ab71a25af40ae22c97a` |
| 04 | [#671](https://github.com/grandchallenge/MATHFORGE/pull/671) | `7e9b69b83e5e5808f0e4727bf022b1a7a975bb01` | [7347508592](https://github.com/grandchallenge/MATHFORGE/issues/332#issuecomment-7347508592) | `298fb07eacb098366d8dec60f1d9836e4ae70df3` |
| 05 | [#673](https://github.com/grandchallenge/MATHFORGE/pull/673) | `6f1d4265608e41e0df59b1f694486e230086e728` | [7364401512](https://github.com/grandchallenge/MATHFORGE/issues/332#issuecomment-7364401512) | `8d58271394b68935e519b31f9ebf8a072a7abd47` |
| 06 | [#675](https://github.com/grandchallenge/MATHFORGE/pull/675) | `a9f532d1000e66cf963a6df5da1757c92618616d` | [7365780294](https://github.com/grandchallenge/MATHFORGE/issues/332#issuecomment-7365780294) | `faa546f8b78df96d71b32ca52743d66f16db3743` |
| 07 | [#676](https://github.com/grandchallenge/MATHFORGE/pull/676) | `218d0ddca8f29cb984d21f35a0a38e4ec1e88796` | [7367020738](https://github.com/grandchallenge/MATHFORGE/issues/332#issuecomment-7367020738) | `2378b33faf73152cbe0c639b3f9c03a91555d9cd` |
| 08 | [#678](https://github.com/grandchallenge/MATHFORGE/pull/678) | `96c6e822fdfbe9429a96afc0e954f726e7496207` | [7368143961](https://github.com/grandchallenge/MATHFORGE/issues/332#issuecomment-7368143961) | `2f3bb9970cc0902c80a422e5a5fb6f8766fec0a9` |
| 09 | [#679](https://github.com/grandchallenge/MATHFORGE/pull/679) | `be5fc4f75e571939588779ba50ebd4ce9ae35adb` | [7372481318](https://github.com/grandchallenge/MATHFORGE/issues/332#issuecomment-7372481318) | `db2b4eca129e049145969cb61fc390f0aaa07249` |
| 10 | [#681](https://github.com/grandchallenge/MATHFORGE/pull/681) | `f60e85c30b7536f1f91986a5790dec749e021034` | [7379098565](https://github.com/grandchallenge/MATHFORGE/issues/332#issuecomment-7379098565) | `b69cfab5bd19d2c60cff5bf0fe3f77d6338e8475` |
| 11 | [#684](https://github.com/grandchallenge/MATHFORGE/pull/684) | `0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de` | [7380783614](https://github.com/grandchallenge/MATHFORGE/issues/332#issuecomment-7380783614) | `2d2e7d734ea26a96f2090d57d614b3e38365c320` |
| 12 | [#685](https://github.com/grandchallenge/MATHFORGE/pull/685) | `1013feb8989c1ffdf7e0bfe0d59faec49f814991` | [7405669718](https://github.com/grandchallenge/MATHFORGE/issues/332#issuecomment-7405669718) | `6ed89d52cc87c5e5002247e46f1c477daedca71f` |
| 13 | [#687](https://github.com/grandchallenge/MATHFORGE/pull/687) | `ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f` | [7411778406](https://github.com/grandchallenge/MATHFORGE/issues/332#issuecomment-7411778406) | `fcf85323ab20c89b3a5cfb1051b01e5ab2e42308` |
| 14 | [#689](https://github.com/grandchallenge/MATHFORGE/pull/689) | `ac919caf5511ae1bfdf1b13967cc3b6153135bcf` | [7413939173](https://github.com/grandchallenge/MATHFORGE/issues/332#issuecomment-7413939173) | `ad8dd8524f8ebaf4ebf45b3a08b89ef362252e3f` |
| 15 | [#690](https://github.com/grandchallenge/MATHFORGE/pull/690) | `3b8d97e7c4012865529ec461c56fbc6a27668cbf` | [7428833242](https://github.com/grandchallenge/MATHFORGE/issues/332#issuecomment-7428833242) | `003ce001ccc4ab93ad994cd575ad77a4f87708b5` |
| 16 | [#693](https://github.com/grandchallenge/MATHFORGE/pull/693) | `1aaca0a8d9db313362eeb1e2e405ca1b3160de39` | [7435530926](https://github.com/grandchallenge/MATHFORGE/issues/332#issuecomment-7435530926) | `9e6d823d18907c4d9e6a56bfa52cd1d479b287f9` |
| 17 | [#694](https://github.com/grandchallenge/MATHFORGE/pull/694) | `89f20a73315a85ac5cb920b8016891bdd552cb69` | [7437622074](https://github.com/grandchallenge/MATHFORGE/issues/332#issuecomment-7437622074) | `7e734c9926a734bc90d1fa8dfcfc5468e4d5ad37` |
| 18 | [#697](https://github.com/grandchallenge/MATHFORGE/pull/697) | `5dfba80d835cab31ef4c4b7f6ba9bb3ec24d20af` | [7439340634](https://github.com/grandchallenge/MATHFORGE/issues/332#issuecomment-7439340634) | `8571628178e5ed0e79086dd4a80c2698a186b93e` |
| 19 | [#699](https://github.com/grandchallenge/MATHFORGE/pull/699) | `37b5efd0b95535f82d9ee3c880cb7f99881f252f` | [7453581073](https://github.com/grandchallenge/MATHFORGE/issues/332#issuecomment-7453581073) | `f40ed54e650cc74cc9de1ab3d6cd9547b0e15404` |

## Complete family register

| Family | Primary WP03 class | Admitted review | Active PDF paths |
|---|---|---|---:|
| 001 | UNFORMALIZED | [C01](https://github.com/grandchallenge/MATHFORGE/blob/eca665fc070058874696dfd71af5fa77c7b82a60/sources/OPENAI-MATH-2026/WP03_PILOT_ADJUDICATION.md) | 1 |
| 002 | UNFORMALIZED | [C01](https://github.com/grandchallenge/MATHFORGE/blob/eca665fc070058874696dfd71af5fa77c7b82a60/sources/OPENAI-MATH-2026/WP03_PILOT_ADJUDICATION.md) | 3 |
| 003 | PROPOSITION_LEVEL_ALIGNMENT | [C01](https://github.com/grandchallenge/MATHFORGE/blob/eca665fc070058874696dfd71af5fa77c7b82a60/sources/OPENAI-MATH-2026/WP03_PILOT_ADJUDICATION.md) | 3 |
| 004 | UNFORMALIZED | [C01](https://github.com/grandchallenge/MATHFORGE/blob/eca665fc070058874696dfd71af5fa77c7b82a60/sources/OPENAI-MATH-2026/WP03_PILOT_ADJUDICATION.md) | 2 |
| 005 | PROPOSITION_LEVEL_ALIGNMENT | [C01](https://github.com/grandchallenge/MATHFORGE/blob/eca665fc070058874696dfd71af5fa77c7b82a60/sources/OPENAI-MATH-2026/WP03_PILOT_ADJUDICATION.md) | 1 |
| 006 | UNFORMALIZED | [C01](https://github.com/grandchallenge/MATHFORGE/blob/eca665fc070058874696dfd71af5fa77c7b82a60/sources/OPENAI-MATH-2026/WP03_PILOT_ADJUDICATION.md) | 2 |
| 007 | PROPOSITION_LEVEL_ALIGNMENT | [C01](https://github.com/grandchallenge/MATHFORGE/blob/eca665fc070058874696dfd71af5fa77c7b82a60/sources/OPENAI-MATH-2026/WP03_PILOT_ADJUDICATION.md) | 1 |
| 008 | PROPOSITION_LEVEL_ALIGNMENT | [C01](https://github.com/grandchallenge/MATHFORGE/blob/eca665fc070058874696dfd71af5fa77c7b82a60/sources/OPENAI-MATH-2026/WP03_PILOT_ADJUDICATION.md) | 1 |
| 009 | ASSUMPTION_GAP | [C01](https://github.com/grandchallenge/MATHFORGE/blob/eca665fc070058874696dfd71af5fa77c7b82a60/sources/OPENAI-MATH-2026/WP03_PILOT_ADJUDICATION.md) | 3 |
| 010 | UNFORMALIZED | [C01](https://github.com/grandchallenge/MATHFORGE/blob/eca665fc070058874696dfd71af5fa77c7b82a60/sources/OPENAI-MATH-2026/WP03_PILOT_ADJUDICATION.md) | 3 |
| 011 | ASSUMPTION_GAP | [C01](https://github.com/grandchallenge/MATHFORGE/blob/eca665fc070058874696dfd71af5fa77c7b82a60/sources/OPENAI-MATH-2026/WP03_PILOT_ADJUDICATION.md) | 3 |
| 012 | PROPOSITION_LEVEL_ALIGNMENT | [C01](https://github.com/grandchallenge/MATHFORGE/blob/eca665fc070058874696dfd71af5fa77c7b82a60/sources/OPENAI-MATH-2026/WP03_PILOT_ADJUDICATION.md) | 1 |
| 013 | FULL_SEMANTIC_MATCH_PROVED | [C02](https://github.com/grandchallenge/MATHFORGE/blob/1f3831e3c0f103636cb33728e692bbc54a5b7a00/sources/OPENAI-MATH-2026/WP03_COHORT02_SEMANTIC_REVIEW.md) | 1 |
| 014 | UNFORMALIZED | [C16](https://github.com/grandchallenge/MATHFORGE/blob/1aaca0a8d9db313362eeb1e2e405ca1b3160de39/sources/OPENAI-MATH-2026/WP03_COHORT16_SEMANTIC_REVIEW.md) | 8 |
| 015 | ASSUMPTION_GAP | [C13](https://github.com/grandchallenge/MATHFORGE/blob/ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f/sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md) | 3 |
| 016 | UNFORMALIZED | [C18](https://github.com/grandchallenge/MATHFORGE/blob/5dfba80d835cab31ef4c4b7f6ba9bb3ec24d20af/sources/OPENAI-MATH-2026/WP03_COHORT18_SEMANTIC_REVIEW.md) | 4 |
| 017 | FULL_SEMANTIC_MATCH_PROVED | [C02](https://github.com/grandchallenge/MATHFORGE/blob/1f3831e3c0f103636cb33728e692bbc54a5b7a00/sources/OPENAI-MATH-2026/WP03_COHORT02_SEMANTIC_REVIEW.md) | 1 |
| 018 | UNFORMALIZED | [C19](https://github.com/grandchallenge/MATHFORGE/blob/37b5efd0b95535f82d9ee3c880cb7f99881f252f/sources/OPENAI-MATH-2026/WP03_COHORT19_SEMANTIC_REVIEW.md) | 2 |
| 019 | UNFORMALIZED | [C08](https://github.com/grandchallenge/MATHFORGE/blob/96c6e822fdfbe9429a96afc0e954f726e7496207/sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md) | 2 |
| 020 | FULL_SEMANTIC_MATCH_PROVED | [C05](https://github.com/grandchallenge/MATHFORGE/blob/6f1d4265608e41e0df59b1f694486e230086e728/sources/OPENAI-MATH-2026/WP03_COHORT05_SEMANTIC_REVIEW.md) | 1 |
| 021 | FULL_SEMANTIC_MATCH_PROVED | [C03](https://github.com/grandchallenge/MATHFORGE/blob/2f42bfea98867b41a1e9197ff33db464c54e3f39/sources/OPENAI-MATH-2026/WP03_COHORT03_SEMANTIC_REVIEW.md) | 1 |
| 022 | UNFORMALIZED | [C16](https://github.com/grandchallenge/MATHFORGE/blob/1aaca0a8d9db313362eeb1e2e405ca1b3160de39/sources/OPENAI-MATH-2026/WP03_COHORT16_SEMANTIC_REVIEW.md) | 1 |
| 023 | FULL_SEMANTIC_MATCH_PROVED | [C03](https://github.com/grandchallenge/MATHFORGE/blob/2f42bfea98867b41a1e9197ff33db464c54e3f39/sources/OPENAI-MATH-2026/WP03_COHORT03_SEMANTIC_REVIEW.md) | 1 |
| 024 | PROPOSITION_LEVEL_ALIGNMENT | [C03](https://github.com/grandchallenge/MATHFORGE/blob/2f42bfea98867b41a1e9197ff33db464c54e3f39/sources/OPENAI-MATH-2026/WP03_COHORT03_SEMANTIC_REVIEW.md) | 1 |
| 025 | FULL_SEMANTIC_MATCH_PROVED | [C05](https://github.com/grandchallenge/MATHFORGE/blob/6f1d4265608e41e0df59b1f694486e230086e728/sources/OPENAI-MATH-2026/WP03_COHORT05_SEMANTIC_REVIEW.md) | 1 |
| 026 | FULL_SEMANTIC_MATCH_PROVED | [C04](https://github.com/grandchallenge/MATHFORGE/blob/7e9b69b83e5e5808f0e4727bf022b1a7a975bb01/sources/OPENAI-MATH-2026/WP03_COHORT04_SEMANTIC_REVIEW.md) | 1 |
| 027 | ASSUMPTION_GAP | [C03](https://github.com/grandchallenge/MATHFORGE/blob/2f42bfea98867b41a1e9197ff33db464c54e3f39/sources/OPENAI-MATH-2026/WP03_COHORT03_SEMANTIC_REVIEW.md) | 1 |
| 028 | FULL_SEMANTIC_MATCH_PROVED | [C03](https://github.com/grandchallenge/MATHFORGE/blob/2f42bfea98867b41a1e9197ff33db464c54e3f39/sources/OPENAI-MATH-2026/WP03_COHORT03_SEMANTIC_REVIEW.md) | 1 |
| 029 | UNFORMALIZED | [C04](https://github.com/grandchallenge/MATHFORGE/blob/7e9b69b83e5e5808f0e4727bf022b1a7a975bb01/sources/OPENAI-MATH-2026/WP03_COHORT04_SEMANTIC_REVIEW.md) | 2 |
| 030 | UNFORMALIZED | [C11](https://github.com/grandchallenge/MATHFORGE/blob/0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de/sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md) | 1 |
| 031 | UNFORMALIZED | [C19](https://github.com/grandchallenge/MATHFORGE/blob/37b5efd0b95535f82d9ee3c880cb7f99881f252f/sources/OPENAI-MATH-2026/WP03_COHORT19_SEMANTIC_REVIEW.md) | 1 |
| 032 | UNFORMALIZED | [C04](https://github.com/grandchallenge/MATHFORGE/blob/7e9b69b83e5e5808f0e4727bf022b1a7a975bb01/sources/OPENAI-MATH-2026/WP03_COHORT04_SEMANTIC_REVIEW.md) | 5 |
| 033 | ASSUMPTION_GAP | [C14](https://github.com/grandchallenge/MATHFORGE/blob/ac919caf5511ae1bfdf1b13967cc3b6153135bcf/sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md) | 5 |
| 034 | UNFORMALIZED | [C07](https://github.com/grandchallenge/MATHFORGE/blob/218d0ddca8f29cb984d21f35a0a38e4ec1e88796/sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md) | 14 |
| 035 | UNFORMALIZED | [C16](https://github.com/grandchallenge/MATHFORGE/blob/1aaca0a8d9db313362eeb1e2e405ca1b3160de39/sources/OPENAI-MATH-2026/WP03_COHORT16_SEMANTIC_REVIEW.md) | 2 |
| 036 | UNFORMALIZED | [C04](https://github.com/grandchallenge/MATHFORGE/blob/7e9b69b83e5e5808f0e4727bf022b1a7a975bb01/sources/OPENAI-MATH-2026/WP03_COHORT04_SEMANTIC_REVIEW.md) | 4 |
| 037 | UNFORMALIZED | [C15](https://github.com/grandchallenge/MATHFORGE/blob/3b8d97e7c4012865529ec461c56fbc6a27668cbf/sources/OPENAI-MATH-2026/WP03_COHORT15_SEMANTIC_REVIEW.md) | 2 |
| 038 | UNFORMALIZED | [C12](https://github.com/grandchallenge/MATHFORGE/blob/1013feb8989c1ffdf7e0bfe0d59faec49f814991/sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md) | 1 |
| 039 | ASSUMPTION_GAP | [C13](https://github.com/grandchallenge/MATHFORGE/blob/ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f/sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md) | 4 |
| 040 | UNFORMALIZED | [C15](https://github.com/grandchallenge/MATHFORGE/blob/3b8d97e7c4012865529ec461c56fbc6a27668cbf/sources/OPENAI-MATH-2026/WP03_COHORT15_SEMANTIC_REVIEW.md) | 1 |
| 041 | UNFORMALIZED | [C14](https://github.com/grandchallenge/MATHFORGE/blob/ac919caf5511ae1bfdf1b13967cc3b6153135bcf/sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md) | 2 |
| 042 | UNFORMALIZED | [C12](https://github.com/grandchallenge/MATHFORGE/blob/1013feb8989c1ffdf7e0bfe0d59faec49f814991/sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md) | 1 |
| 043 | UNFORMALIZED | [C16](https://github.com/grandchallenge/MATHFORGE/blob/1aaca0a8d9db313362eeb1e2e405ca1b3160de39/sources/OPENAI-MATH-2026/WP03_COHORT16_SEMANTIC_REVIEW.md) | 1 |
| 044 | UNFORMALIZED | [C15](https://github.com/grandchallenge/MATHFORGE/blob/3b8d97e7c4012865529ec461c56fbc6a27668cbf/sources/OPENAI-MATH-2026/WP03_COHORT15_SEMANTIC_REVIEW.md) | 1 |
| 046 | UNFORMALIZED | [C16](https://github.com/grandchallenge/MATHFORGE/blob/1aaca0a8d9db313362eeb1e2e405ca1b3160de39/sources/OPENAI-MATH-2026/WP03_COHORT16_SEMANTIC_REVIEW.md) | 2 |
| 047 | FULL_SEMANTIC_MATCH_PROVED | [C06](https://github.com/grandchallenge/MATHFORGE/blob/a9f532d1000e66cf963a6df5da1757c92618616d/sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md) | 1 |
| 048 | UNFORMALIZED | [C10](https://github.com/grandchallenge/MATHFORGE/blob/f60e85c30b7536f1f91986a5790dec749e021034/sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md) | 1 |
| 049 | FULL_SEMANTIC_MATCH_PROVED | [C16](https://github.com/grandchallenge/MATHFORGE/blob/1aaca0a8d9db313362eeb1e2e405ca1b3160de39/sources/OPENAI-MATH-2026/WP03_COHORT16_SEMANTIC_REVIEW.md) | 2 |
| 050 | PROPOSITION_LEVEL_ALIGNMENT | [C06](https://github.com/grandchallenge/MATHFORGE/blob/a9f532d1000e66cf963a6df5da1757c92618616d/sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md) | 1 |
| 051 | UNFORMALIZED | [C13](https://github.com/grandchallenge/MATHFORGE/blob/ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f/sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md) | 1 |
| 052 | PROPOSITION_LEVEL_ALIGNMENT | [C14](https://github.com/grandchallenge/MATHFORGE/blob/ac919caf5511ae1bfdf1b13967cc3b6153135bcf/sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md) | 2 |
| 053 | UNFORMALIZED | [C14](https://github.com/grandchallenge/MATHFORGE/blob/ac919caf5511ae1bfdf1b13967cc3b6153135bcf/sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md) | 1 |
| 054 | UNFORMALIZED | [C09](https://github.com/grandchallenge/MATHFORGE/blob/be5fc4f75e571939588779ba50ebd4ce9ae35adb/sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md) | 1 |
| 055 | UNFORMALIZED | [C15](https://github.com/grandchallenge/MATHFORGE/blob/3b8d97e7c4012865529ec461c56fbc6a27668cbf/sources/OPENAI-MATH-2026/WP03_COHORT15_SEMANTIC_REVIEW.md) | 2 |
| 056 | UNFORMALIZED | [C05](https://github.com/grandchallenge/MATHFORGE/blob/6f1d4265608e41e0df59b1f694486e230086e728/sources/OPENAI-MATH-2026/WP03_COHORT05_SEMANTIC_REVIEW.md) | 5 |
| 057 | UNFORMALIZED | [C18](https://github.com/grandchallenge/MATHFORGE/blob/5dfba80d835cab31ef4c4b7f6ba9bb3ec24d20af/sources/OPENAI-MATH-2026/WP03_COHORT18_SEMANTIC_REVIEW.md) | 3 |
| 058 | ASSUMPTION_GAP | [C18](https://github.com/grandchallenge/MATHFORGE/blob/5dfba80d835cab31ef4c4b7f6ba9bb3ec24d20af/sources/OPENAI-MATH-2026/WP03_COHORT18_SEMANTIC_REVIEW.md) | 2 |
| 059 | UNFORMALIZED | [C11](https://github.com/grandchallenge/MATHFORGE/blob/0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de/sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md) | 2 |
| 060 | UNFORMALIZED | [C13](https://github.com/grandchallenge/MATHFORGE/blob/ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f/sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md) | 1 |
| 062 | UNFORMALIZED | [C18](https://github.com/grandchallenge/MATHFORGE/blob/5dfba80d835cab31ef4c4b7f6ba9bb3ec24d20af/sources/OPENAI-MATH-2026/WP03_COHORT18_SEMANTIC_REVIEW.md) | 1 |
| 063 | UNFORMALIZED | [C09](https://github.com/grandchallenge/MATHFORGE/blob/be5fc4f75e571939588779ba50ebd4ce9ae35adb/sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md) | 1 |
| 064 | UNFORMALIZED | [C10](https://github.com/grandchallenge/MATHFORGE/blob/f60e85c30b7536f1f91986a5790dec749e021034/sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md) | 1 |
| 065 | UNFORMALIZED | [C12](https://github.com/grandchallenge/MATHFORGE/blob/1013feb8989c1ffdf7e0bfe0d59faec49f814991/sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md) | 2 |
| 066 | ASSUMPTION_GAP | [C13](https://github.com/grandchallenge/MATHFORGE/blob/ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f/sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md) | 2 |
| 067 | UNFORMALIZED | [C16](https://github.com/grandchallenge/MATHFORGE/blob/1aaca0a8d9db313362eeb1e2e405ca1b3160de39/sources/OPENAI-MATH-2026/WP03_COHORT16_SEMANTIC_REVIEW.md) | 1 |
| 068 | UNFORMALIZED | [C17](https://github.com/grandchallenge/MATHFORGE/blob/89f20a73315a85ac5cb920b8016891bdd552cb69/sources/OPENAI-MATH-2026/WP03_COHORT17_SEMANTIC_REVIEW.md) | 7 |
| 069 | UNFORMALIZED | [C19](https://github.com/grandchallenge/MATHFORGE/blob/37b5efd0b95535f82d9ee3c880cb7f99881f252f/sources/OPENAI-MATH-2026/WP03_COHORT19_SEMANTIC_REVIEW.md) | 1 |
| 071 | PROPOSITION_LEVEL_ALIGNMENT | [C11](https://github.com/grandchallenge/MATHFORGE/blob/0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de/sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md) | 2 |
| 072 | PROPOSITION_LEVEL_ALIGNMENT | [C17](https://github.com/grandchallenge/MATHFORGE/blob/89f20a73315a85ac5cb920b8016891bdd552cb69/sources/OPENAI-MATH-2026/WP03_COHORT17_SEMANTIC_REVIEW.md) | 2 |
| 073 | FULL_SEMANTIC_MATCH_PROVED | [C03](https://github.com/grandchallenge/MATHFORGE/blob/2f42bfea98867b41a1e9197ff33db464c54e3f39/sources/OPENAI-MATH-2026/WP03_COHORT03_SEMANTIC_REVIEW.md) | 1 |
| 074 | UNFORMALIZED | [C15](https://github.com/grandchallenge/MATHFORGE/blob/3b8d97e7c4012865529ec461c56fbc6a27668cbf/sources/OPENAI-MATH-2026/WP03_COHORT15_SEMANTIC_REVIEW.md) | 2 |
| 075 | FULL_SEMANTIC_MATCH_PROVED | [C06](https://github.com/grandchallenge/MATHFORGE/blob/a9f532d1000e66cf963a6df5da1757c92618616d/sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md) | 1 |
| 076 | ASSUMPTION_GAP | [C18](https://github.com/grandchallenge/MATHFORGE/blob/5dfba80d835cab31ef4c4b7f6ba9bb3ec24d20af/sources/OPENAI-MATH-2026/WP03_COHORT18_SEMANTIC_REVIEW.md) | 3 |
| 077 | UNFORMALIZED | [C15](https://github.com/grandchallenge/MATHFORGE/blob/3b8d97e7c4012865529ec461c56fbc6a27668cbf/sources/OPENAI-MATH-2026/WP03_COHORT15_SEMANTIC_REVIEW.md) | 2 |
| 078 | UNFORMALIZED | [C11](https://github.com/grandchallenge/MATHFORGE/blob/0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de/sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md) | 1 |
| 079 | UNFORMALIZED | [C15](https://github.com/grandchallenge/MATHFORGE/blob/3b8d97e7c4012865529ec461c56fbc6a27668cbf/sources/OPENAI-MATH-2026/WP03_COHORT15_SEMANTIC_REVIEW.md) | 1 |
| 080 | UNFORMALIZED | [C15](https://github.com/grandchallenge/MATHFORGE/blob/3b8d97e7c4012865529ec461c56fbc6a27668cbf/sources/OPENAI-MATH-2026/WP03_COHORT15_SEMANTIC_REVIEW.md) | 2 |
| 081 | PROPOSITION_LEVEL_ALIGNMENT | [C07](https://github.com/grandchallenge/MATHFORGE/blob/218d0ddca8f29cb984d21f35a0a38e4ec1e88796/sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md) | 1 |
| 082 | ASSUMPTION_GAP | [C18](https://github.com/grandchallenge/MATHFORGE/blob/5dfba80d835cab31ef4c4b7f6ba9bb3ec24d20af/sources/OPENAI-MATH-2026/WP03_COHORT18_SEMANTIC_REVIEW.md) | 3 |
| 083 | FULL_SEMANTIC_MATCH_PROVED | [C04](https://github.com/grandchallenge/MATHFORGE/blob/7e9b69b83e5e5808f0e4727bf022b1a7a975bb01/sources/OPENAI-MATH-2026/WP03_COHORT04_SEMANTIC_REVIEW.md) | 1 |
| 084 | ASSUMPTION_GAP | [C11](https://github.com/grandchallenge/MATHFORGE/blob/0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de/sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md) | 2 |
| 085 | PROPOSITION_LEVEL_ALIGNMENT | [C06](https://github.com/grandchallenge/MATHFORGE/blob/a9f532d1000e66cf963a6df5da1757c92618616d/sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md) | 1 |
| 086 | UNFORMALIZED | [C16](https://github.com/grandchallenge/MATHFORGE/blob/1aaca0a8d9db313362eeb1e2e405ca1b3160de39/sources/OPENAI-MATH-2026/WP03_COHORT16_SEMANTIC_REVIEW.md) | 1 |
| 087 | FULL_SEMANTIC_MATCH_PROVED | [C13](https://github.com/grandchallenge/MATHFORGE/blob/ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f/sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md) | 3 |
| 088 | PROPOSITION_LEVEL_ALIGNMENT | [C17](https://github.com/grandchallenge/MATHFORGE/blob/89f20a73315a85ac5cb920b8016891bdd552cb69/sources/OPENAI-MATH-2026/WP03_COHORT17_SEMANTIC_REVIEW.md) | 2 |
| 089 | FULL_SEMANTIC_MATCH_PROVED | [C15](https://github.com/grandchallenge/MATHFORGE/blob/3b8d97e7c4012865529ec461c56fbc6a27668cbf/sources/OPENAI-MATH-2026/WP03_COHORT15_SEMANTIC_REVIEW.md) | 2 |
| 090 | ASSUMPTION_GAP | [C14](https://github.com/grandchallenge/MATHFORGE/blob/ac919caf5511ae1bfdf1b13967cc3b6153135bcf/sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md) | 4 |
| 091 | FULL_SEMANTIC_MATCH_PROVED | [C02](https://github.com/grandchallenge/MATHFORGE/blob/1f3831e3c0f103636cb33728e692bbc54a5b7a00/sources/OPENAI-MATH-2026/WP03_COHORT02_SEMANTIC_REVIEW.md) | 1 |
| 092 | FULL_SEMANTIC_MATCH_PROVED | [C17](https://github.com/grandchallenge/MATHFORGE/blob/89f20a73315a85ac5cb920b8016891bdd552cb69/sources/OPENAI-MATH-2026/WP03_COHORT17_SEMANTIC_REVIEW.md) | 2 |
| 093 | UNFORMALIZED | [C09](https://github.com/grandchallenge/MATHFORGE/blob/be5fc4f75e571939588779ba50ebd4ce9ae35adb/sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md) | 1 |
| 094 | FULL_SEMANTIC_MATCH_PROVED | [C08](https://github.com/grandchallenge/MATHFORGE/blob/96c6e822fdfbe9429a96afc0e954f726e7496207/sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md) | 1 |
| 095 | ASSUMPTION_GAP | [C16](https://github.com/grandchallenge/MATHFORGE/blob/1aaca0a8d9db313362eeb1e2e405ca1b3160de39/sources/OPENAI-MATH-2026/WP03_COHORT16_SEMANTIC_REVIEW.md) | 3 |
| 096 | FULL_SEMANTIC_MATCH_PROVED | [C04](https://github.com/grandchallenge/MATHFORGE/blob/7e9b69b83e5e5808f0e4727bf022b1a7a975bb01/sources/OPENAI-MATH-2026/WP03_COHORT04_SEMANTIC_REVIEW.md) | 1 |
| 097 | FULL_SEMANTIC_MATCH_PROVED | [C17](https://github.com/grandchallenge/MATHFORGE/blob/89f20a73315a85ac5cb920b8016891bdd552cb69/sources/OPENAI-MATH-2026/WP03_COHORT17_SEMANTIC_REVIEW.md) | 1 |
| 098 | FULL_SEMANTIC_MATCH_PROVED | [C06](https://github.com/grandchallenge/MATHFORGE/blob/a9f532d1000e66cf963a6df5da1757c92618616d/sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md) | 1 |
| 099 | PROPOSITION_LEVEL_ALIGNMENT | [C13](https://github.com/grandchallenge/MATHFORGE/blob/ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f/sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md) | 3 |
| 100 | ASSUMPTION_GAP | [C14](https://github.com/grandchallenge/MATHFORGE/blob/ac919caf5511ae1bfdf1b13967cc3b6153135bcf/sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md) | 4 |
| 101 | UNFORMALIZED | [C16](https://github.com/grandchallenge/MATHFORGE/blob/1aaca0a8d9db313362eeb1e2e405ca1b3160de39/sources/OPENAI-MATH-2026/WP03_COHORT16_SEMANTIC_REVIEW.md) | 1 |
| 102 | PROPOSITION_LEVEL_ALIGNMENT | [C12](https://github.com/grandchallenge/MATHFORGE/blob/1013feb8989c1ffdf7e0bfe0d59faec49f814991/sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md) | 5 |
| 103 | FULL_SEMANTIC_MATCH_PROVED | [C05](https://github.com/grandchallenge/MATHFORGE/blob/6f1d4265608e41e0df59b1f694486e230086e728/sources/OPENAI-MATH-2026/WP03_COHORT05_SEMANTIC_REVIEW.md) | 1 |
| 104 | ASSUMPTION_GAP | [C14](https://github.com/grandchallenge/MATHFORGE/blob/ac919caf5511ae1bfdf1b13967cc3b6153135bcf/sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md) | 4 |
| 105 | PROPOSITION_LEVEL_ALIGNMENT | [C07](https://github.com/grandchallenge/MATHFORGE/blob/218d0ddca8f29cb984d21f35a0a38e4ec1e88796/sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md) | 1 |
| 106 | PROPOSITION_LEVEL_ALIGNMENT | [C07](https://github.com/grandchallenge/MATHFORGE/blob/218d0ddca8f29cb984d21f35a0a38e4ec1e88796/sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md) | 1 |
| 107 | PROPOSITION_LEVEL_ALIGNMENT | [C12](https://github.com/grandchallenge/MATHFORGE/blob/1013feb8989c1ffdf7e0bfe0d59faec49f814991/sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md) | 3 |
| 108 | FULL_SEMANTIC_MATCH_PROVED | [C05](https://github.com/grandchallenge/MATHFORGE/blob/6f1d4265608e41e0df59b1f694486e230086e728/sources/OPENAI-MATH-2026/WP03_COHORT05_SEMANTIC_REVIEW.md) | 1 |
| 109 | UNFORMALIZED | [C11](https://github.com/grandchallenge/MATHFORGE/blob/0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de/sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md) | 1 |
| 110 | PROPOSITION_LEVEL_ALIGNMENT | [C11](https://github.com/grandchallenge/MATHFORGE/blob/0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de/sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md) | 2 |
| 111 | PROPOSITION_LEVEL_ALIGNMENT | [C06](https://github.com/grandchallenge/MATHFORGE/blob/a9f532d1000e66cf963a6df5da1757c92618616d/sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md) | 1 |
| 112 | PROPOSITION_LEVEL_ALIGNMENT | [C06](https://github.com/grandchallenge/MATHFORGE/blob/a9f532d1000e66cf963a6df5da1757c92618616d/sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md) | 1 |
| 113 | PROPOSITION_LEVEL_ALIGNMENT | [C17](https://github.com/grandchallenge/MATHFORGE/blob/89f20a73315a85ac5cb920b8016891bdd552cb69/sources/OPENAI-MATH-2026/WP03_COHORT17_SEMANTIC_REVIEW.md) | 2 |
| 114 | ASSUMPTION_GAP | [C12](https://github.com/grandchallenge/MATHFORGE/blob/1013feb8989c1ffdf7e0bfe0d59faec49f814991/sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md) | 2 |
| 115 | PROPOSITION_LEVEL_ALIGNMENT | [C11](https://github.com/grandchallenge/MATHFORGE/blob/0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de/sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md) | 2 |
| 116 | ASSUMPTION_GAP | [C13](https://github.com/grandchallenge/MATHFORGE/blob/ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f/sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md) | 3 |
| 117 | ASSUMPTION_GAP | [C15](https://github.com/grandchallenge/MATHFORGE/blob/3b8d97e7c4012865529ec461c56fbc6a27668cbf/sources/OPENAI-MATH-2026/WP03_COHORT15_SEMANTIC_REVIEW.md) | 2 |
| 118 | PROPOSITION_LEVEL_ALIGNMENT | [C04](https://github.com/grandchallenge/MATHFORGE/blob/7e9b69b83e5e5808f0e4727bf022b1a7a975bb01/sources/OPENAI-MATH-2026/WP03_COHORT04_SEMANTIC_REVIEW.md) | 1 |
| 119 | ASSUMPTION_GAP | [C17](https://github.com/grandchallenge/MATHFORGE/blob/89f20a73315a85ac5cb920b8016891bdd552cb69/sources/OPENAI-MATH-2026/WP03_COHORT17_SEMANTIC_REVIEW.md) | 2 |
| 120 | UNFORMALIZED | [C10](https://github.com/grandchallenge/MATHFORGE/blob/f60e85c30b7536f1f91986a5790dec749e021034/sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md) | 1 |
| 121 | PROPOSITION_LEVEL_ALIGNMENT | [C06](https://github.com/grandchallenge/MATHFORGE/blob/a9f532d1000e66cf963a6df5da1757c92618616d/sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md) | 1 |
| 122 | ASSUMPTION_GAP | [C13](https://github.com/grandchallenge/MATHFORGE/blob/ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f/sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md) | 3 |
| 124 | PROPOSITION_LEVEL_ALIGNMENT | [C06](https://github.com/grandchallenge/MATHFORGE/blob/a9f532d1000e66cf963a6df5da1757c92618616d/sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md) | 1 |
| 125 | PROPOSITION_LEVEL_ALIGNMENT | [C17](https://github.com/grandchallenge/MATHFORGE/blob/89f20a73315a85ac5cb920b8016891bdd552cb69/sources/OPENAI-MATH-2026/WP03_COHORT17_SEMANTIC_REVIEW.md) | 2 |
| 126 | ASSUMPTION_GAP | [C06](https://github.com/grandchallenge/MATHFORGE/blob/a9f532d1000e66cf963a6df5da1757c92618616d/sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md) | 1 |
| 127 | FULL_SEMANTIC_MATCH_PROVED | [C06](https://github.com/grandchallenge/MATHFORGE/blob/a9f532d1000e66cf963a6df5da1757c92618616d/sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md) | 1 |
| 128 | PROPOSITION_LEVEL_ALIGNMENT | [C06](https://github.com/grandchallenge/MATHFORGE/blob/a9f532d1000e66cf963a6df5da1757c92618616d/sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md) | 1 |
| 129 | FULL_SEMANTIC_MATCH_PROVED | [C15](https://github.com/grandchallenge/MATHFORGE/blob/3b8d97e7c4012865529ec461c56fbc6a27668cbf/sources/OPENAI-MATH-2026/WP03_COHORT15_SEMANTIC_REVIEW.md) | 2 |
| 130 | PROPOSITION_LEVEL_ALIGNMENT | [C12](https://github.com/grandchallenge/MATHFORGE/blob/1013feb8989c1ffdf7e0bfe0d59faec49f814991/sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md) | 2 |
| 131 | PROPOSITION_LEVEL_ALIGNMENT | [C06](https://github.com/grandchallenge/MATHFORGE/blob/a9f532d1000e66cf963a6df5da1757c92618616d/sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md) | 1 |
| 132 | FULL_SEMANTIC_MATCH_PROVED | [C06](https://github.com/grandchallenge/MATHFORGE/blob/a9f532d1000e66cf963a6df5da1757c92618616d/sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md) | 1 |
| 133 | PROPOSITION_LEVEL_ALIGNMENT | [C14](https://github.com/grandchallenge/MATHFORGE/blob/ac919caf5511ae1bfdf1b13967cc3b6153135bcf/sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md) | 4 |
| 134 | FULL_SEMANTIC_MATCH_PROVED | [C13](https://github.com/grandchallenge/MATHFORGE/blob/ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f/sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md) | 3 |
| 135 | PROPOSITION_LEVEL_ALIGNMENT | [C07](https://github.com/grandchallenge/MATHFORGE/blob/218d0ddca8f29cb984d21f35a0a38e4ec1e88796/sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md) | 1 |
| 136 | UNFORMALIZED | [C11](https://github.com/grandchallenge/MATHFORGE/blob/0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de/sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md) | 1 |
| 137 | FULL_SEMANTIC_MATCH_PROVED | [C05](https://github.com/grandchallenge/MATHFORGE/blob/6f1d4265608e41e0df59b1f694486e230086e728/sources/OPENAI-MATH-2026/WP03_COHORT05_SEMANTIC_REVIEW.md) | 1 |
| 138 | UNFORMALIZED | [C14](https://github.com/grandchallenge/MATHFORGE/blob/ac919caf5511ae1bfdf1b13967cc3b6153135bcf/sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md) | 2 |
| 139 | PROPOSITION_LEVEL_ALIGNMENT | [C07](https://github.com/grandchallenge/MATHFORGE/blob/218d0ddca8f29cb984d21f35a0a38e4ec1e88796/sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md) | 1 |
| 140 | PROPOSITION_LEVEL_ALIGNMENT | [C17](https://github.com/grandchallenge/MATHFORGE/blob/89f20a73315a85ac5cb920b8016891bdd552cb69/sources/OPENAI-MATH-2026/WP03_COHORT17_SEMANTIC_REVIEW.md) | 6 |
| 141 | UNFORMALIZED | [C09](https://github.com/grandchallenge/MATHFORGE/blob/be5fc4f75e571939588779ba50ebd4ce9ae35adb/sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md) | 1 |
| 142 | UNFORMALIZED | [C17](https://github.com/grandchallenge/MATHFORGE/blob/89f20a73315a85ac5cb920b8016891bdd552cb69/sources/OPENAI-MATH-2026/WP03_COHORT17_SEMANTIC_REVIEW.md) | 1 |
| 143 | ASSUMPTION_GAP | [C12](https://github.com/grandchallenge/MATHFORGE/blob/1013feb8989c1ffdf7e0bfe0d59faec49f814991/sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md) | 2 |
| 144 | PROPOSITION_LEVEL_ALIGNMENT | [C07](https://github.com/grandchallenge/MATHFORGE/blob/218d0ddca8f29cb984d21f35a0a38e4ec1e88796/sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md) | 1 |
| 145 | FULL_SEMANTIC_MATCH_PROVED | [C07](https://github.com/grandchallenge/MATHFORGE/blob/218d0ddca8f29cb984d21f35a0a38e4ec1e88796/sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md) | 1 |
| 146 | PROPOSITION_LEVEL_ALIGNMENT | [C07](https://github.com/grandchallenge/MATHFORGE/blob/218d0ddca8f29cb984d21f35a0a38e4ec1e88796/sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md) | 1 |
| 147 | UNFORMALIZED | [C15](https://github.com/grandchallenge/MATHFORGE/blob/3b8d97e7c4012865529ec461c56fbc6a27668cbf/sources/OPENAI-MATH-2026/WP03_COHORT15_SEMANTIC_REVIEW.md) | 2 |
| 148 | PROPOSITION_LEVEL_ALIGNMENT | [C06](https://github.com/grandchallenge/MATHFORGE/blob/a9f532d1000e66cf963a6df5da1757c92618616d/sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md) | 1 |
| 149 | ASSUMPTION_GAP | [C11](https://github.com/grandchallenge/MATHFORGE/blob/0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de/sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md) | 2 |
| 150 | ASSUMPTION_GAP | [C11](https://github.com/grandchallenge/MATHFORGE/blob/0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de/sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md) | 2 |
| 151 | PROPOSITION_LEVEL_ALIGNMENT | [C07](https://github.com/grandchallenge/MATHFORGE/blob/218d0ddca8f29cb984d21f35a0a38e4ec1e88796/sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md) | 1 |
| 152 | ASSUMPTION_GAP | [C08](https://github.com/grandchallenge/MATHFORGE/blob/96c6e822fdfbe9429a96afc0e954f726e7496207/sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md) | 1 |
| 153 | UNFORMALIZED | [C17](https://github.com/grandchallenge/MATHFORGE/blob/89f20a73315a85ac5cb920b8016891bdd552cb69/sources/OPENAI-MATH-2026/WP03_COHORT17_SEMANTIC_REVIEW.md) | 1 |
| 154 | UNFORMALIZED | [C19](https://github.com/grandchallenge/MATHFORGE/blob/37b5efd0b95535f82d9ee3c880cb7f99881f252f/sources/OPENAI-MATH-2026/WP03_COHORT19_SEMANTIC_REVIEW.md) | 4 |
| 155 | FULL_SEMANTIC_MATCH_PROVED | [C06](https://github.com/grandchallenge/MATHFORGE/blob/a9f532d1000e66cf963a6df5da1757c92618616d/sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md) | 1 |
| 156 | FULL_SEMANTIC_MATCH_PROVED | [C07](https://github.com/grandchallenge/MATHFORGE/blob/218d0ddca8f29cb984d21f35a0a38e4ec1e88796/sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md) | 1 |
| 157 | ASSUMPTION_GAP | [C19](https://github.com/grandchallenge/MATHFORGE/blob/37b5efd0b95535f82d9ee3c880cb7f99881f252f/sources/OPENAI-MATH-2026/WP03_COHORT19_SEMANTIC_REVIEW.md) | 3 |
| 158 | FULL_SEMANTIC_MATCH_PROVED | [C07](https://github.com/grandchallenge/MATHFORGE/blob/218d0ddca8f29cb984d21f35a0a38e4ec1e88796/sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md) | 1 |
| 159 | ASSUMPTION_GAP | [C08](https://github.com/grandchallenge/MATHFORGE/blob/96c6e822fdfbe9429a96afc0e954f726e7496207/sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md) | 1 |
| 160 | FULL_SEMANTIC_MATCH_PROVED | [C04](https://github.com/grandchallenge/MATHFORGE/blob/7e9b69b83e5e5808f0e4727bf022b1a7a975bb01/sources/OPENAI-MATH-2026/WP03_COHORT04_SEMANTIC_REVIEW.md) | 1 |
| 161 | FULL_SEMANTIC_MATCH_PROVED | [C08](https://github.com/grandchallenge/MATHFORGE/blob/96c6e822fdfbe9429a96afc0e954f726e7496207/sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md) | 1 |
| 162 | PROPOSITION_LEVEL_ALIGNMENT | [C14](https://github.com/grandchallenge/MATHFORGE/blob/ac919caf5511ae1bfdf1b13967cc3b6153135bcf/sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md) | 2 |
| 164 | UNFORMALIZED | [C10](https://github.com/grandchallenge/MATHFORGE/blob/f60e85c30b7536f1f91986a5790dec749e021034/sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md) | 1 |
| 165 | FULL_SEMANTIC_MATCH_PROVED | [C15](https://github.com/grandchallenge/MATHFORGE/blob/3b8d97e7c4012865529ec461c56fbc6a27668cbf/sources/OPENAI-MATH-2026/WP03_COHORT15_SEMANTIC_REVIEW.md) | 2 |
| 166 | UNFORMALIZED | [C19](https://github.com/grandchallenge/MATHFORGE/blob/37b5efd0b95535f82d9ee3c880cb7f99881f252f/sources/OPENAI-MATH-2026/WP03_COHORT19_SEMANTIC_REVIEW.md) | 1 |
| 167 | FULL_SEMANTIC_MATCH_PROVED | [C12](https://github.com/grandchallenge/MATHFORGE/blob/1013feb8989c1ffdf7e0bfe0d59faec49f814991/sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md) | 2 |
| 168 | PROPOSITION_LEVEL_ALIGNMENT | [C08](https://github.com/grandchallenge/MATHFORGE/blob/96c6e822fdfbe9429a96afc0e954f726e7496207/sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md) | 1 |
| 169 | FULL_SEMANTIC_MATCH_PROVED | [C08](https://github.com/grandchallenge/MATHFORGE/blob/96c6e822fdfbe9429a96afc0e954f726e7496207/sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md) | 1 |
| 170 | FULL_SEMANTIC_MATCH_PROVED | [C12](https://github.com/grandchallenge/MATHFORGE/blob/1013feb8989c1ffdf7e0bfe0d59faec49f814991/sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md) | 2 |
| 171 | UNFORMALIZED | [C10](https://github.com/grandchallenge/MATHFORGE/blob/f60e85c30b7536f1f91986a5790dec749e021034/sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md) | 1 |
| 172 | FULL_SEMANTIC_MATCH_PROVED | [C16](https://github.com/grandchallenge/MATHFORGE/blob/1aaca0a8d9db313362eeb1e2e405ca1b3160de39/sources/OPENAI-MATH-2026/WP03_COHORT16_SEMANTIC_REVIEW.md) | 1 |
| 173 | FULL_SEMANTIC_MATCH_PROVED | [C06](https://github.com/grandchallenge/MATHFORGE/blob/a9f532d1000e66cf963a6df5da1757c92618616d/sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md) | 1 |
| 174 | PROPOSITION_LEVEL_ALIGNMENT | [C19](https://github.com/grandchallenge/MATHFORGE/blob/37b5efd0b95535f82d9ee3c880cb7f99881f252f/sources/OPENAI-MATH-2026/WP03_COHORT19_SEMANTIC_REVIEW.md) | 2 |
| 175 | ASSUMPTION_GAP | [C18](https://github.com/grandchallenge/MATHFORGE/blob/5dfba80d835cab31ef4c4b7f6ba9bb3ec24d20af/sources/OPENAI-MATH-2026/WP03_COHORT18_SEMANTIC_REVIEW.md) | 3 |
| 176 | PROPOSITION_LEVEL_ALIGNMENT | [C06](https://github.com/grandchallenge/MATHFORGE/blob/a9f532d1000e66cf963a6df5da1757c92618616d/sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md) | 1 |
| 177 | PROPOSITION_LEVEL_ALIGNMENT | [C08](https://github.com/grandchallenge/MATHFORGE/blob/96c6e822fdfbe9429a96afc0e954f726e7496207/sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md) | 1 |
| 178 | UNFORMALIZED | [C13](https://github.com/grandchallenge/MATHFORGE/blob/ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f/sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md) | 1 |
| 179 | FULL_SEMANTIC_MATCH_PROVED | [C06](https://github.com/grandchallenge/MATHFORGE/blob/a9f532d1000e66cf963a6df5da1757c92618616d/sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md) | 1 |
| 180 | PROPOSITION_LEVEL_ALIGNMENT | [C08](https://github.com/grandchallenge/MATHFORGE/blob/96c6e822fdfbe9429a96afc0e954f726e7496207/sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md) | 1 |
| 181 | PROPOSITION_LEVEL_ALIGNMENT | [C08](https://github.com/grandchallenge/MATHFORGE/blob/96c6e822fdfbe9429a96afc0e954f726e7496207/sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md) | 1 |
| 182 | ASSUMPTION_GAP | [C13](https://github.com/grandchallenge/MATHFORGE/blob/ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f/sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md) | 3 |
| 183 | FULL_SEMANTIC_MATCH_PROVED | [C08](https://github.com/grandchallenge/MATHFORGE/blob/96c6e822fdfbe9429a96afc0e954f726e7496207/sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md) | 1 |
| 184 | ASSUMPTION_GAP | [C18](https://github.com/grandchallenge/MATHFORGE/blob/5dfba80d835cab31ef4c4b7f6ba9bb3ec24d20af/sources/OPENAI-MATH-2026/WP03_COHORT18_SEMANTIC_REVIEW.md) | 2 |
| 185 | PROPOSITION_LEVEL_ALIGNMENT | [C08](https://github.com/grandchallenge/MATHFORGE/blob/96c6e822fdfbe9429a96afc0e954f726e7496207/sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md) | 1 |
| 186 | ASSUMPTION_GAP | [C12](https://github.com/grandchallenge/MATHFORGE/blob/1013feb8989c1ffdf7e0bfe0d59faec49f814991/sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md) | 2 |
| 187 | FULL_SEMANTIC_MATCH_PROVED | [C09](https://github.com/grandchallenge/MATHFORGE/blob/be5fc4f75e571939588779ba50ebd4ce9ae35adb/sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md) | 1 |
| 188 | FULL_SEMANTIC_MATCH_PROVED | [C09](https://github.com/grandchallenge/MATHFORGE/blob/be5fc4f75e571939588779ba50ebd4ce9ae35adb/sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md) | 1 |
| 189 | PROPOSITION_LEVEL_ALIGNMENT | [C09](https://github.com/grandchallenge/MATHFORGE/blob/be5fc4f75e571939588779ba50ebd4ce9ae35adb/sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md) | 1 |
| 190 | FULL_SEMANTIC_MATCH_PROVED | [C07](https://github.com/grandchallenge/MATHFORGE/blob/218d0ddca8f29cb984d21f35a0a38e4ec1e88796/sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md) | 1 |
| 191 | ASSUMPTION_GAP | [C09](https://github.com/grandchallenge/MATHFORGE/blob/be5fc4f75e571939588779ba50ebd4ce9ae35adb/sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md) | 1 |
| 192 | FULL_SEMANTIC_MATCH_PROVED | [C09](https://github.com/grandchallenge/MATHFORGE/blob/be5fc4f75e571939588779ba50ebd4ce9ae35adb/sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md) | 1 |
| 193 | UNFORMALIZED | [C11](https://github.com/grandchallenge/MATHFORGE/blob/0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de/sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md) | 1 |
| 194 | ASSUMPTION_GAP | [C09](https://github.com/grandchallenge/MATHFORGE/blob/be5fc4f75e571939588779ba50ebd4ce9ae35adb/sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md) | 1 |
| 195 | ASSUMPTION_GAP | [C08](https://github.com/grandchallenge/MATHFORGE/blob/96c6e822fdfbe9429a96afc0e954f726e7496207/sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md) | 1 |
| 196 | PROPOSITION_LEVEL_ALIGNMENT | [C07](https://github.com/grandchallenge/MATHFORGE/blob/218d0ddca8f29cb984d21f35a0a38e4ec1e88796/sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md) | 1 |
| 197 | ASSUMPTION_GAP | [C12](https://github.com/grandchallenge/MATHFORGE/blob/1013feb8989c1ffdf7e0bfe0d59faec49f814991/sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md) | 4 |
| 198 | PROPOSITION_LEVEL_ALIGNMENT | [C06](https://github.com/grandchallenge/MATHFORGE/blob/a9f532d1000e66cf963a6df5da1757c92618616d/sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md) | 1 |
| 199 | FULL_SEMANTIC_MATCH_PROVED | [C17](https://github.com/grandchallenge/MATHFORGE/blob/89f20a73315a85ac5cb920b8016891bdd552cb69/sources/OPENAI-MATH-2026/WP03_COHORT17_SEMANTIC_REVIEW.md) | 2 |
| 200 | UNFORMALIZED | [C18](https://github.com/grandchallenge/MATHFORGE/blob/5dfba80d835cab31ef4c4b7f6ba9bb3ec24d20af/sources/OPENAI-MATH-2026/WP03_COHORT18_SEMANTIC_REVIEW.md) | 2 |
| 201 | UNFORMALIZED | [C13](https://github.com/grandchallenge/MATHFORGE/blob/ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f/sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md) | 1 |
| 202 | UNFORMALIZED | [C11](https://github.com/grandchallenge/MATHFORGE/blob/0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de/sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md) | 1 |
| 203 | UNFORMALIZED | [C14](https://github.com/grandchallenge/MATHFORGE/blob/ac919caf5511ae1bfdf1b13967cc3b6153135bcf/sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md) | 2 |
| 204 | UNFORMALIZED | [C15](https://github.com/grandchallenge/MATHFORGE/blob/3b8d97e7c4012865529ec461c56fbc6a27668cbf/sources/OPENAI-MATH-2026/WP03_COHORT15_SEMANTIC_REVIEW.md) | 1 |
| 205 | FULL_SEMANTIC_MATCH_PROVED | [C18](https://github.com/grandchallenge/MATHFORGE/blob/5dfba80d835cab31ef4c4b7f6ba9bb3ec24d20af/sources/OPENAI-MATH-2026/WP03_COHORT18_SEMANTIC_REVIEW.md) | 2 |
| 206 | ASSUMPTION_GAP | [C12](https://github.com/grandchallenge/MATHFORGE/blob/1013feb8989c1ffdf7e0bfe0d59faec49f814991/sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md) | 2 |
| 207 | ASSUMPTION_GAP | [C17](https://github.com/grandchallenge/MATHFORGE/blob/89f20a73315a85ac5cb920b8016891bdd552cb69/sources/OPENAI-MATH-2026/WP03_COHORT17_SEMANTIC_REVIEW.md) | 2 |
| 208 | UNFORMALIZED | [C13](https://github.com/grandchallenge/MATHFORGE/blob/ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f/sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md) | 1 |
| 209 | UNFORMALIZED | [C15](https://github.com/grandchallenge/MATHFORGE/blob/3b8d97e7c4012865529ec461c56fbc6a27668cbf/sources/OPENAI-MATH-2026/WP03_COHORT15_SEMANTIC_REVIEW.md) | 2 |
| 210 | ASSUMPTION_GAP | [C19](https://github.com/grandchallenge/MATHFORGE/blob/37b5efd0b95535f82d9ee3c880cb7f99881f252f/sources/OPENAI-MATH-2026/WP03_COHORT19_SEMANTIC_REVIEW.md) | 2 |
| 211 | ASSUMPTION_GAP | [C14](https://github.com/grandchallenge/MATHFORGE/blob/ac919caf5511ae1bfdf1b13967cc3b6153135bcf/sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md) | 7 |
| 212 | ASSUMPTION_GAP | [C17](https://github.com/grandchallenge/MATHFORGE/blob/89f20a73315a85ac5cb920b8016891bdd552cb69/sources/OPENAI-MATH-2026/WP03_COHORT17_SEMANTIC_REVIEW.md) | 2 |
| 213 | PROPOSITION_LEVEL_ALIGNMENT | [C17](https://github.com/grandchallenge/MATHFORGE/blob/89f20a73315a85ac5cb920b8016891bdd552cb69/sources/OPENAI-MATH-2026/WP03_COHORT17_SEMANTIC_REVIEW.md) | 2 |
| 214 | PROPOSITION_LEVEL_ALIGNMENT | [C09](https://github.com/grandchallenge/MATHFORGE/blob/be5fc4f75e571939588779ba50ebd4ce9ae35adb/sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md) | 1 |
| 215 | ASSUMPTION_GAP | [C18](https://github.com/grandchallenge/MATHFORGE/blob/5dfba80d835cab31ef4c4b7f6ba9bb3ec24d20af/sources/OPENAI-MATH-2026/WP03_COHORT18_SEMANTIC_REVIEW.md) | 5 |
| 216 | UNFORMALIZED | [C19](https://github.com/grandchallenge/MATHFORGE/blob/37b5efd0b95535f82d9ee3c880cb7f99881f252f/sources/OPENAI-MATH-2026/WP03_COHORT19_SEMANTIC_REVIEW.md) | 6 |
| 217 | UNFORMALIZED | [C15](https://github.com/grandchallenge/MATHFORGE/blob/3b8d97e7c4012865529ec461c56fbc6a27668cbf/sources/OPENAI-MATH-2026/WP03_COHORT15_SEMANTIC_REVIEW.md) | 2 |
| 218 | ASSUMPTION_GAP | [C14](https://github.com/grandchallenge/MATHFORGE/blob/ac919caf5511ae1bfdf1b13967cc3b6153135bcf/sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md) | 6 |
| 219 | UNFORMALIZED | [C13](https://github.com/grandchallenge/MATHFORGE/blob/ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f/sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md) | 2 |
| 220 | ASSUMPTION_GAP | [C18](https://github.com/grandchallenge/MATHFORGE/blob/5dfba80d835cab31ef4c4b7f6ba9bb3ec24d20af/sources/OPENAI-MATH-2026/WP03_COHORT18_SEMANTIC_REVIEW.md) | 3 |
| 221 | PROPOSITION_LEVEL_ALIGNMENT | [C09](https://github.com/grandchallenge/MATHFORGE/blob/be5fc4f75e571939588779ba50ebd4ce9ae35adb/sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md) | 1 |
| 222 | ASSUMPTION_GAP | [C14](https://github.com/grandchallenge/MATHFORGE/blob/ac919caf5511ae1bfdf1b13967cc3b6153135bcf/sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md) | 4 |
| 223 | UNFORMALIZED | [C19](https://github.com/grandchallenge/MATHFORGE/blob/37b5efd0b95535f82d9ee3c880cb7f99881f252f/sources/OPENAI-MATH-2026/WP03_COHORT19_SEMANTIC_REVIEW.md) | 6 |
| 224 | UNFORMALIZED | [C19](https://github.com/grandchallenge/MATHFORGE/blob/37b5efd0b95535f82d9ee3c880cb7f99881f252f/sources/OPENAI-MATH-2026/WP03_COHORT19_SEMANTIC_REVIEW.md) | 3 |
| 225 | UNFORMALIZED | [C15](https://github.com/grandchallenge/MATHFORGE/blob/3b8d97e7c4012865529ec461c56fbc6a27668cbf/sources/OPENAI-MATH-2026/WP03_COHORT15_SEMANTIC_REVIEW.md) | 1 |
| 226 | UNFORMALIZED | [C16](https://github.com/grandchallenge/MATHFORGE/blob/1aaca0a8d9db313362eeb1e2e405ca1b3160de39/sources/OPENAI-MATH-2026/WP03_COHORT16_SEMANTIC_REVIEW.md) | 1 |
| 227 | ASSUMPTION_GAP | [C17](https://github.com/grandchallenge/MATHFORGE/blob/89f20a73315a85ac5cb920b8016891bdd552cb69/sources/OPENAI-MATH-2026/WP03_COHORT17_SEMANTIC_REVIEW.md) | 8 |
| 228 | PROPOSITION_LEVEL_ALIGNMENT | [C17](https://github.com/grandchallenge/MATHFORGE/blob/89f20a73315a85ac5cb920b8016891bdd552cb69/sources/OPENAI-MATH-2026/WP03_COHORT17_SEMANTIC_REVIEW.md) | 2 |
| 229 | ASSUMPTION_GAP | [C13](https://github.com/grandchallenge/MATHFORGE/blob/ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f/sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md) | 3 |
| 230 | ASSUMPTION_GAP | [C12](https://github.com/grandchallenge/MATHFORGE/blob/1013feb8989c1ffdf7e0bfe0d59faec49f814991/sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md) | 2 |
| 231 | PROPOSITION_LEVEL_ALIGNMENT | [C09](https://github.com/grandchallenge/MATHFORGE/blob/be5fc4f75e571939588779ba50ebd4ce9ae35adb/sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md) | 1 |
| 232 | ASSUMPTION_GAP | [C03](https://github.com/grandchallenge/MATHFORGE/blob/2f42bfea98867b41a1e9197ff33db464c54e3f39/sources/OPENAI-MATH-2026/WP03_COHORT03_SEMANTIC_REVIEW.md) | 3 |
| 233 | UNFORMALIZED | [C02](https://github.com/grandchallenge/MATHFORGE/blob/1f3831e3c0f103636cb33728e692bbc54a5b7a00/sources/OPENAI-MATH-2026/WP03_COHORT02_SEMANTIC_REVIEW.md) | 1 |
| 234 | PROPOSITION_LEVEL_ALIGNMENT | [C09](https://github.com/grandchallenge/MATHFORGE/blob/be5fc4f75e571939588779ba50ebd4ce9ae35adb/sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md) | 1 |
| 235 | ASSUMPTION_GAP | [C14](https://github.com/grandchallenge/MATHFORGE/blob/ac919caf5511ae1bfdf1b13967cc3b6153135bcf/sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md) | 4 |
| 236 | PROPOSITION_LEVEL_ALIGNMENT | [C07](https://github.com/grandchallenge/MATHFORGE/blob/218d0ddca8f29cb984d21f35a0a38e4ec1e88796/sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md) | 1 |
| 237 | ASSUMPTION_GAP | [C16](https://github.com/grandchallenge/MATHFORGE/blob/1aaca0a8d9db313362eeb1e2e405ca1b3160de39/sources/OPENAI-MATH-2026/WP03_COHORT16_SEMANTIC_REVIEW.md) | 13 |
| 238 | PROPOSITION_LEVEL_ALIGNMENT | [C17](https://github.com/grandchallenge/MATHFORGE/blob/89f20a73315a85ac5cb920b8016891bdd552cb69/sources/OPENAI-MATH-2026/WP03_COHORT17_SEMANTIC_REVIEW.md) | 12 |
| 239 | UNFORMALIZED | [C16](https://github.com/grandchallenge/MATHFORGE/blob/1aaca0a8d9db313362eeb1e2e405ca1b3160de39/sources/OPENAI-MATH-2026/WP03_COHORT16_SEMANTIC_REVIEW.md) | 2 |
| 240 | ASSUMPTION_GAP | [C17](https://github.com/grandchallenge/MATHFORGE/blob/89f20a73315a85ac5cb920b8016891bdd552cb69/sources/OPENAI-MATH-2026/WP03_COHORT17_SEMANTIC_REVIEW.md) | 2 |
| 241 | FULL_SEMANTIC_MATCH_PROVED | [C07](https://github.com/grandchallenge/MATHFORGE/blob/218d0ddca8f29cb984d21f35a0a38e4ec1e88796/sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md) | 1 |
| 242 | FULL_SEMANTIC_MATCH_PROVED | [C07](https://github.com/grandchallenge/MATHFORGE/blob/218d0ddca8f29cb984d21f35a0a38e4ec1e88796/sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md) | 1 |
| 243 | PROPOSITION_LEVEL_ALIGNMENT | [C14](https://github.com/grandchallenge/MATHFORGE/blob/ac919caf5511ae1bfdf1b13967cc3b6153135bcf/sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md) | 2 |
| 244 | ASSUMPTION_GAP | [C06](https://github.com/grandchallenge/MATHFORGE/blob/a9f532d1000e66cf963a6df5da1757c92618616d/sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md) | 1 |
| 245 | PROPOSITION_LEVEL_ALIGNMENT | [C09](https://github.com/grandchallenge/MATHFORGE/blob/be5fc4f75e571939588779ba50ebd4ce9ae35adb/sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md) | 1 |
| 246 | PROPOSITION_LEVEL_ALIGNMENT | [C09](https://github.com/grandchallenge/MATHFORGE/blob/be5fc4f75e571939588779ba50ebd4ce9ae35adb/sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md) | 1 |
| 247 | ASSUMPTION_GAP | [C12](https://github.com/grandchallenge/MATHFORGE/blob/1013feb8989c1ffdf7e0bfe0d59faec49f814991/sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md) | 2 |
| 248 | FULL_SEMANTIC_MATCH_PROVED | [C08](https://github.com/grandchallenge/MATHFORGE/blob/96c6e822fdfbe9429a96afc0e954f726e7496207/sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md) | 1 |
| 249 | PROPOSITION_LEVEL_ALIGNMENT | [C10](https://github.com/grandchallenge/MATHFORGE/blob/f60e85c30b7536f1f91986a5790dec749e021034/sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md) | 1 |
| 250 | FULL_SEMANTIC_MATCH_PROVED | [C19](https://github.com/grandchallenge/MATHFORGE/blob/37b5efd0b95535f82d9ee3c880cb7f99881f252f/sources/OPENAI-MATH-2026/WP03_COHORT19_SEMANTIC_REVIEW.md) | 3 |
| 251 | ASSUMPTION_GAP | [C16](https://github.com/grandchallenge/MATHFORGE/blob/1aaca0a8d9db313362eeb1e2e405ca1b3160de39/sources/OPENAI-MATH-2026/WP03_COHORT16_SEMANTIC_REVIEW.md) | 2 |
| 252 | PROPOSITION_LEVEL_ALIGNMENT | [C07](https://github.com/grandchallenge/MATHFORGE/blob/218d0ddca8f29cb984d21f35a0a38e4ec1e88796/sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md) | 1 |
| 253 | FULL_SEMANTIC_MATCH_PROVED | [C08](https://github.com/grandchallenge/MATHFORGE/blob/96c6e822fdfbe9429a96afc0e954f726e7496207/sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md) | 1 |
| 254 | PROPOSITION_LEVEL_ALIGNMENT | [C19](https://github.com/grandchallenge/MATHFORGE/blob/37b5efd0b95535f82d9ee3c880cb7f99881f252f/sources/OPENAI-MATH-2026/WP03_COHORT19_SEMANTIC_REVIEW.md) | 3 |
| 255 | PROPOSITION_LEVEL_ALIGNMENT | [C09](https://github.com/grandchallenge/MATHFORGE/blob/be5fc4f75e571939588779ba50ebd4ce9ae35adb/sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md) | 1 |
| 256 | ASSUMPTION_GAP | [C12](https://github.com/grandchallenge/MATHFORGE/blob/1013feb8989c1ffdf7e0bfe0d59faec49f814991/sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md) | 2 |
| 257 | ASSUMPTION_GAP | [C08](https://github.com/grandchallenge/MATHFORGE/blob/96c6e822fdfbe9429a96afc0e954f726e7496207/sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md) | 1 |
| 258 | UNFORMALIZED | [C17](https://github.com/grandchallenge/MATHFORGE/blob/89f20a73315a85ac5cb920b8016891bdd552cb69/sources/OPENAI-MATH-2026/WP03_COHORT17_SEMANTIC_REVIEW.md) | 2 |
| 259 | UNFORMALIZED | [C11](https://github.com/grandchallenge/MATHFORGE/blob/0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de/sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md) | 1 |
| 260 | ASSUMPTION_GAP | [C14](https://github.com/grandchallenge/MATHFORGE/blob/ac919caf5511ae1bfdf1b13967cc3b6153135bcf/sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md) | 13 |
| 261 | ASSUMPTION_GAP | [C12](https://github.com/grandchallenge/MATHFORGE/blob/1013feb8989c1ffdf7e0bfe0d59faec49f814991/sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md) | 2 |
| 262 | ASSUMPTION_GAP | [C19](https://github.com/grandchallenge/MATHFORGE/blob/37b5efd0b95535f82d9ee3c880cb7f99881f252f/sources/OPENAI-MATH-2026/WP03_COHORT19_SEMANTIC_REVIEW.md) | 3 |
| 263 | ASSUMPTION_GAP | [C18](https://github.com/grandchallenge/MATHFORGE/blob/5dfba80d835cab31ef4c4b7f6ba9bb3ec24d20af/sources/OPENAI-MATH-2026/WP03_COHORT18_SEMANTIC_REVIEW.md) | 3 |
| 264 | UNFORMALIZED | [C19](https://github.com/grandchallenge/MATHFORGE/blob/37b5efd0b95535f82d9ee3c880cb7f99881f252f/sources/OPENAI-MATH-2026/WP03_COHORT19_SEMANTIC_REVIEW.md) | 3 |
| 265 | UNFORMALIZED | [C15](https://github.com/grandchallenge/MATHFORGE/blob/3b8d97e7c4012865529ec461c56fbc6a27668cbf/sources/OPENAI-MATH-2026/WP03_COHORT15_SEMANTIC_REVIEW.md) | 2 |
| 266 | ASSUMPTION_GAP | [C12](https://github.com/grandchallenge/MATHFORGE/blob/1013feb8989c1ffdf7e0bfe0d59faec49f814991/sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md) | 2 |
| 267 | ASSUMPTION_GAP | [C14](https://github.com/grandchallenge/MATHFORGE/blob/ac919caf5511ae1bfdf1b13967cc3b6153135bcf/sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md) | 5 |
| 268 | UNFORMALIZED | [C16](https://github.com/grandchallenge/MATHFORGE/blob/1aaca0a8d9db313362eeb1e2e405ca1b3160de39/sources/OPENAI-MATH-2026/WP03_COHORT16_SEMANTIC_REVIEW.md) | 2 |
| 269 | ASSUMPTION_GAP | [C13](https://github.com/grandchallenge/MATHFORGE/blob/ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f/sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md) | 2 |
| 270 | UNFORMALIZED | [C12](https://github.com/grandchallenge/MATHFORGE/blob/1013feb8989c1ffdf7e0bfe0d59faec49f814991/sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md) | 2 |
| 271 | ASSUMPTION_GAP | [C14](https://github.com/grandchallenge/MATHFORGE/blob/ac919caf5511ae1bfdf1b13967cc3b6153135bcf/sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md) | 4 |
| 272 | ASSUMPTION_GAP | [C10](https://github.com/grandchallenge/MATHFORGE/blob/f60e85c30b7536f1f91986a5790dec749e021034/sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md) | 1 |
| 273 | PROPOSITION_LEVEL_ALIGNMENT | [C10](https://github.com/grandchallenge/MATHFORGE/blob/f60e85c30b7536f1f91986a5790dec749e021034/sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md) | 1 |
| 274 | FULL_SEMANTIC_MATCH_PROVED | [C14](https://github.com/grandchallenge/MATHFORGE/blob/ac919caf5511ae1bfdf1b13967cc3b6153135bcf/sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md) | 2 |
| 275 | PROPOSITION_LEVEL_ALIGNMENT | [C12](https://github.com/grandchallenge/MATHFORGE/blob/1013feb8989c1ffdf7e0bfe0d59faec49f814991/sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md) | 2 |
| 276 | PROPOSITION_LEVEL_ALIGNMENT | [C08](https://github.com/grandchallenge/MATHFORGE/blob/96c6e822fdfbe9429a96afc0e954f726e7496207/sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md) | 1 |
| 277 | ASSUMPTION_GAP | [C06](https://github.com/grandchallenge/MATHFORGE/blob/a9f532d1000e66cf963a6df5da1757c92618616d/sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md) | 1 |
| 278 | UNFORMALIZED | [C18](https://github.com/grandchallenge/MATHFORGE/blob/5dfba80d835cab31ef4c4b7f6ba9bb3ec24d20af/sources/OPENAI-MATH-2026/WP03_COHORT18_SEMANTIC_REVIEW.md) | 1 |
| 279 | FULL_SEMANTIC_MATCH_PROVED | [C10](https://github.com/grandchallenge/MATHFORGE/blob/f60e85c30b7536f1f91986a5790dec749e021034/sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md) | 1 |
| 280 | ASSUMPTION_GAP | [C10](https://github.com/grandchallenge/MATHFORGE/blob/f60e85c30b7536f1f91986a5790dec749e021034/sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md) | 1 |
| 281 | ASSUMPTION_GAP | [C11](https://github.com/grandchallenge/MATHFORGE/blob/0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de/sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md) | 2 |
| 282 | UNFORMALIZED | [C12](https://github.com/grandchallenge/MATHFORGE/blob/1013feb8989c1ffdf7e0bfe0d59faec49f814991/sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md) | 1 |
| 283 | UNFORMALIZED | [C17](https://github.com/grandchallenge/MATHFORGE/blob/89f20a73315a85ac5cb920b8016891bdd552cb69/sources/OPENAI-MATH-2026/WP03_COHORT17_SEMANTIC_REVIEW.md) | 1 |
| 284 | UNFORMALIZED | [C15](https://github.com/grandchallenge/MATHFORGE/blob/3b8d97e7c4012865529ec461c56fbc6a27668cbf/sources/OPENAI-MATH-2026/WP03_COHORT15_SEMANTIC_REVIEW.md) | 1 |
| 285 | UNFORMALIZED | [C19](https://github.com/grandchallenge/MATHFORGE/blob/37b5efd0b95535f82d9ee3c880cb7f99881f252f/sources/OPENAI-MATH-2026/WP03_COHORT19_SEMANTIC_REVIEW.md) | 3 |
| 286 | UNFORMALIZED | [C19](https://github.com/grandchallenge/MATHFORGE/blob/37b5efd0b95535f82d9ee3c880cb7f99881f252f/sources/OPENAI-MATH-2026/WP03_COHORT19_SEMANTIC_REVIEW.md) | 2 |
| 287 | PROPOSITION_LEVEL_ALIGNMENT | [C09](https://github.com/grandchallenge/MATHFORGE/blob/be5fc4f75e571939588779ba50ebd4ce9ae35adb/sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md) | 1 |
| 288 | PROPOSITION_LEVEL_ALIGNMENT | [C09](https://github.com/grandchallenge/MATHFORGE/blob/be5fc4f75e571939588779ba50ebd4ce9ae35adb/sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md) | 1 |
| 289 | ASSUMPTION_GAP | [C13](https://github.com/grandchallenge/MATHFORGE/blob/ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f/sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md) | 3 |
| 290 | ASSUMPTION_GAP | [C14](https://github.com/grandchallenge/MATHFORGE/blob/ac919caf5511ae1bfdf1b13967cc3b6153135bcf/sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md) | 2 |
| 291 | ASSUMPTION_GAP | [C19](https://github.com/grandchallenge/MATHFORGE/blob/37b5efd0b95535f82d9ee3c880cb7f99881f252f/sources/OPENAI-MATH-2026/WP03_COHORT19_SEMANTIC_REVIEW.md) | 4 |
| 292 | PROPOSITION_LEVEL_ALIGNMENT | [C10](https://github.com/grandchallenge/MATHFORGE/blob/f60e85c30b7536f1f91986a5790dec749e021034/sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md) | 1 |
| 293 | PROPOSITION_LEVEL_ALIGNMENT | [C17](https://github.com/grandchallenge/MATHFORGE/blob/89f20a73315a85ac5cb920b8016891bdd552cb69/sources/OPENAI-MATH-2026/WP03_COHORT17_SEMANTIC_REVIEW.md) | 2 |
| 294 | PROPOSITION_LEVEL_ALIGNMENT | [C07](https://github.com/grandchallenge/MATHFORGE/blob/218d0ddca8f29cb984d21f35a0a38e4ec1e88796/sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md) | 1 |
| 295 | FULL_SEMANTIC_MATCH_PROVED | [C10](https://github.com/grandchallenge/MATHFORGE/blob/f60e85c30b7536f1f91986a5790dec749e021034/sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md) | 1 |
| 296 | PROPOSITION_LEVEL_ALIGNMENT | [C08](https://github.com/grandchallenge/MATHFORGE/blob/96c6e822fdfbe9429a96afc0e954f726e7496207/sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md) | 1 |
| 297 | FULL_SEMANTIC_MATCH_PROVED | [C10](https://github.com/grandchallenge/MATHFORGE/blob/f60e85c30b7536f1f91986a5790dec749e021034/sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md) | 1 |
| 298 | PROPOSITION_LEVEL_ALIGNMENT | [C10](https://github.com/grandchallenge/MATHFORGE/blob/f60e85c30b7536f1f91986a5790dec749e021034/sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md) | 1 |
| 299 | PROPOSITION_LEVEL_ALIGNMENT | [C07](https://github.com/grandchallenge/MATHFORGE/blob/218d0ddca8f29cb984d21f35a0a38e4ec1e88796/sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md) | 1 |
| 300 | UNFORMALIZED | [C16](https://github.com/grandchallenge/MATHFORGE/blob/1aaca0a8d9db313362eeb1e2e405ca1b3160de39/sources/OPENAI-MATH-2026/WP03_COHORT16_SEMANTIC_REVIEW.md) | 2 |
| 301 | ASSUMPTION_GAP | [C08](https://github.com/grandchallenge/MATHFORGE/blob/96c6e822fdfbe9429a96afc0e954f726e7496207/sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md) | 1 |
| 302 | UNFORMALIZED | [C16](https://github.com/grandchallenge/MATHFORGE/blob/1aaca0a8d9db313362eeb1e2e405ca1b3160de39/sources/OPENAI-MATH-2026/WP03_COHORT16_SEMANTIC_REVIEW.md) | 2 |
| 303 | PROPOSITION_LEVEL_ALIGNMENT | [C09](https://github.com/grandchallenge/MATHFORGE/blob/be5fc4f75e571939588779ba50ebd4ce9ae35adb/sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md) | 1 |
| 304 | UNFORMALIZED | [C11](https://github.com/grandchallenge/MATHFORGE/blob/0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de/sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md) | 1 |
| 305 | UNFORMALIZED | [C18](https://github.com/grandchallenge/MATHFORGE/blob/5dfba80d835cab31ef4c4b7f6ba9bb3ec24d20af/sources/OPENAI-MATH-2026/WP03_COHORT18_SEMANTIC_REVIEW.md) | 3 |
| 306 | UNFORMALIZED | [C09](https://github.com/grandchallenge/MATHFORGE/blob/be5fc4f75e571939588779ba50ebd4ce9ae35adb/sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md) | 1 |
| 307 | ASSUMPTION_GAP | [C12](https://github.com/grandchallenge/MATHFORGE/blob/1013feb8989c1ffdf7e0bfe0d59faec49f814991/sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md) | 2 |
| 308 | UNFORMALIZED | [C19](https://github.com/grandchallenge/MATHFORGE/blob/37b5efd0b95535f82d9ee3c880cb7f99881f252f/sources/OPENAI-MATH-2026/WP03_COHORT19_SEMANTIC_REVIEW.md) | 2 |
| 309 | UNFORMALIZED | [C10](https://github.com/grandchallenge/MATHFORGE/blob/f60e85c30b7536f1f91986a5790dec749e021034/sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md) | 1 |
| 310 | UNFORMALIZED | [C16](https://github.com/grandchallenge/MATHFORGE/blob/1aaca0a8d9db313362eeb1e2e405ca1b3160de39/sources/OPENAI-MATH-2026/WP03_COHORT16_SEMANTIC_REVIEW.md) | 1 |
| 311 | UNFORMALIZED | [C18](https://github.com/grandchallenge/MATHFORGE/blob/5dfba80d835cab31ef4c4b7f6ba9bb3ec24d20af/sources/OPENAI-MATH-2026/WP03_COHORT18_SEMANTIC_REVIEW.md) | 1 |
| 312 | PROPOSITION_LEVEL_ALIGNMENT | [C08](https://github.com/grandchallenge/MATHFORGE/blob/96c6e822fdfbe9429a96afc0e954f726e7496207/sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md) | 1 |
| 313 | UNFORMALIZED | [C15](https://github.com/grandchallenge/MATHFORGE/blob/3b8d97e7c4012865529ec461c56fbc6a27668cbf/sources/OPENAI-MATH-2026/WP03_COHORT15_SEMANTIC_REVIEW.md) | 1 |
| 314 | UNFORMALIZED | [C09](https://github.com/grandchallenge/MATHFORGE/blob/be5fc4f75e571939588779ba50ebd4ce9ae35adb/sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md) | 1 |
| 315 | UNFORMALIZED | [C16](https://github.com/grandchallenge/MATHFORGE/blob/1aaca0a8d9db313362eeb1e2e405ca1b3160de39/sources/OPENAI-MATH-2026/WP03_COHORT16_SEMANTIC_REVIEW.md) | 1 |
| 316 | UNFORMALIZED | [C16](https://github.com/grandchallenge/MATHFORGE/blob/1aaca0a8d9db313362eeb1e2e405ca1b3160de39/sources/OPENAI-MATH-2026/WP03_COHORT16_SEMANTIC_REVIEW.md) | 1 |
| 317 | PROPOSITION_LEVEL_ALIGNMENT | [C10](https://github.com/grandchallenge/MATHFORGE/blob/f60e85c30b7536f1f91986a5790dec749e021034/sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md) | 1 |
| 318 | UNFORMALIZED | [C18](https://github.com/grandchallenge/MATHFORGE/blob/5dfba80d835cab31ef4c4b7f6ba9bb3ec24d20af/sources/OPENAI-MATH-2026/WP03_COHORT18_SEMANTIC_REVIEW.md) | 5 |
| 319 | UNFORMALIZED | [C13](https://github.com/grandchallenge/MATHFORGE/blob/ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f/sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md) | 1 |
| 320 | UNFORMALIZED | [C16](https://github.com/grandchallenge/MATHFORGE/blob/1aaca0a8d9db313362eeb1e2e405ca1b3160de39/sources/OPENAI-MATH-2026/WP03_COHORT16_SEMANTIC_REVIEW.md) | 1 |
| 321 | UNFORMALIZED | [C10](https://github.com/grandchallenge/MATHFORGE/blob/f60e85c30b7536f1f91986a5790dec749e021034/sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md) | 1 |
| 322 | FULL_SEMANTIC_MATCH_PROVED | [C08](https://github.com/grandchallenge/MATHFORGE/blob/96c6e822fdfbe9429a96afc0e954f726e7496207/sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md) | 1 |
| 323 | ASSUMPTION_GAP | [C09](https://github.com/grandchallenge/MATHFORGE/blob/be5fc4f75e571939588779ba50ebd4ce9ae35adb/sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md) | 1 |
| 324 | FULL_SEMANTIC_MATCH_PROVED | [C16](https://github.com/grandchallenge/MATHFORGE/blob/1aaca0a8d9db313362eeb1e2e405ca1b3160de39/sources/OPENAI-MATH-2026/WP03_COHORT16_SEMANTIC_REVIEW.md) | 2 |
| 325 | PROPOSITION_LEVEL_ALIGNMENT | [C15](https://github.com/grandchallenge/MATHFORGE/blob/3b8d97e7c4012865529ec461c56fbc6a27668cbf/sources/OPENAI-MATH-2026/WP03_COHORT15_SEMANTIC_REVIEW.md) | 2 |
| 326 | FULL_SEMANTIC_MATCH_PROVED | [C08](https://github.com/grandchallenge/MATHFORGE/blob/96c6e822fdfbe9429a96afc0e954f726e7496207/sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md) | 1 |
| 327 | FULL_SEMANTIC_MATCH_PROVED | [C07](https://github.com/grandchallenge/MATHFORGE/blob/218d0ddca8f29cb984d21f35a0a38e4ec1e88796/sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md) | 1 |
| 328 | FULL_SEMANTIC_MATCH_PROVED | [C06](https://github.com/grandchallenge/MATHFORGE/blob/a9f532d1000e66cf963a6df5da1757c92618616d/sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md) | 1 |
| 329 | PROPOSITION_LEVEL_ALIGNMENT | [C08](https://github.com/grandchallenge/MATHFORGE/blob/96c6e822fdfbe9429a96afc0e954f726e7496207/sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md) | 1 |
| 330 | FULL_SEMANTIC_MATCH_PROVED | [C10](https://github.com/grandchallenge/MATHFORGE/blob/f60e85c30b7536f1f91986a5790dec749e021034/sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md) | 1 |
| 331 | PROPOSITION_LEVEL_ALIGNMENT | [C18](https://github.com/grandchallenge/MATHFORGE/blob/5dfba80d835cab31ef4c4b7f6ba9bb3ec24d20af/sources/OPENAI-MATH-2026/WP03_COHORT18_SEMANTIC_REVIEW.md) | 7 |
| 332 | UNFORMALIZED | [C18](https://github.com/grandchallenge/MATHFORGE/blob/5dfba80d835cab31ef4c4b7f6ba9bb3ec24d20af/sources/OPENAI-MATH-2026/WP03_COHORT18_SEMANTIC_REVIEW.md) | 1 |
| 333 | FULL_SEMANTIC_MATCH_PROVED | [C10](https://github.com/grandchallenge/MATHFORGE/blob/f60e85c30b7536f1f91986a5790dec749e021034/sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md) | 1 |
| 334 | FULL_SEMANTIC_MATCH_PROVED | [C07](https://github.com/grandchallenge/MATHFORGE/blob/218d0ddca8f29cb984d21f35a0a38e4ec1e88796/sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md) | 1 |
| 335 | UNFORMALIZED | [C11](https://github.com/grandchallenge/MATHFORGE/blob/0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de/sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md) | 2 |
| 336 | UNFORMALIZED | [C19](https://github.com/grandchallenge/MATHFORGE/blob/37b5efd0b95535f82d9ee3c880cb7f99881f252f/sources/OPENAI-MATH-2026/WP03_COHORT19_SEMANTIC_REVIEW.md) | 3 |
| 337 | ASSUMPTION_GAP | [C13](https://github.com/grandchallenge/MATHFORGE/blob/ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f/sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md) | 2 |
| 338 | UNFORMALIZED | [C11](https://github.com/grandchallenge/MATHFORGE/blob/0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de/sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md) | 1 |
| 339 | UNFORMALIZED | [C18](https://github.com/grandchallenge/MATHFORGE/blob/5dfba80d835cab31ef4c4b7f6ba9bb3ec24d20af/sources/OPENAI-MATH-2026/WP03_COHORT18_SEMANTIC_REVIEW.md) | 1 |
| 340 | UNFORMALIZED | [C17](https://github.com/grandchallenge/MATHFORGE/blob/89f20a73315a85ac5cb920b8016891bdd552cb69/sources/OPENAI-MATH-2026/WP03_COHORT17_SEMANTIC_REVIEW.md) | 1 |
| 341 | UNFORMALIZED | [C03](https://github.com/grandchallenge/MATHFORGE/blob/2f42bfea98867b41a1e9197ff33db464c54e3f39/sources/OPENAI-MATH-2026/WP03_COHORT03_SEMANTIC_REVIEW.md) | 1 |
| 342 | ASSUMPTION_GAP | Legacy F342 above | 1 |
| 343 | FULL_SEMANTIC_MATCH_PROVED | [C10](https://github.com/grandchallenge/MATHFORGE/blob/f60e85c30b7536f1f91986a5790dec749e021034/sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md) | 1 |
| 344 | UNFORMALIZED | [C14](https://github.com/grandchallenge/MATHFORGE/blob/ac919caf5511ae1bfdf1b13967cc3b6153135bcf/sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md) | 1 |
| 345 | UNFORMALIZED | [C12](https://github.com/grandchallenge/MATHFORGE/blob/1013feb8989c1ffdf7e0bfe0d59faec49f814991/sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md) | 1 |
| 346 | UNFORMALIZED | [C17](https://github.com/grandchallenge/MATHFORGE/blob/89f20a73315a85ac5cb920b8016891bdd552cb69/sources/OPENAI-MATH-2026/WP03_COHORT17_SEMANTIC_REVIEW.md) | 2 |
| 347 | ASSUMPTION_GAP | [C18](https://github.com/grandchallenge/MATHFORGE/blob/5dfba80d835cab31ef4c4b7f6ba9bb3ec24d20af/sources/OPENAI-MATH-2026/WP03_COHORT18_SEMANTIC_REVIEW.md) | 5 |
| 348 | ASSUMPTION_GAP | [C14](https://github.com/grandchallenge/MATHFORGE/blob/ac919caf5511ae1bfdf1b13967cc3b6153135bcf/sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md) | 3 |
| 349 | UNFORMALIZED | [C13](https://github.com/grandchallenge/MATHFORGE/blob/ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f/sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md) | 1 |
| 350 | ASSUMPTION_GAP | [C16](https://github.com/grandchallenge/MATHFORGE/blob/1aaca0a8d9db313362eeb1e2e405ca1b3160de39/sources/OPENAI-MATH-2026/WP03_COHORT16_SEMANTIC_REVIEW.md) | 3 |
| 351 | UNFORMALIZED | [C18](https://github.com/grandchallenge/MATHFORGE/blob/5dfba80d835cab31ef4c4b7f6ba9bb3ec24d20af/sources/OPENAI-MATH-2026/WP03_COHORT18_SEMANTIC_REVIEW.md) | 3 |
| 352 | UNFORMALIZED | [C11](https://github.com/grandchallenge/MATHFORGE/blob/0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de/sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md) | 1 |
| 353 | ASSUMPTION_GAP | [C13](https://github.com/grandchallenge/MATHFORGE/blob/ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f/sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md) | 2 |
| 354 | FULL_SEMANTIC_MATCH_PROVED | [C10](https://github.com/grandchallenge/MATHFORGE/blob/f60e85c30b7536f1f91986a5790dec749e021034/sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md) | 1 |
| 355 | UNFORMALIZED | [C10](https://github.com/grandchallenge/MATHFORGE/blob/f60e85c30b7536f1f91986a5790dec749e021034/sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md) | 1 |
| 356 | ASSUMPTION_GAP | [C13](https://github.com/grandchallenge/MATHFORGE/blob/ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f/sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md) | 2 |
| 357 | UNFORMALIZED | [C15](https://github.com/grandchallenge/MATHFORGE/blob/3b8d97e7c4012865529ec461c56fbc6a27668cbf/sources/OPENAI-MATH-2026/WP03_COHORT15_SEMANTIC_REVIEW.md) | 1 |
| 358 | PROPOSITION_LEVEL_ALIGNMENT | [C07](https://github.com/grandchallenge/MATHFORGE/blob/218d0ddca8f29cb984d21f35a0a38e4ec1e88796/sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md) | 1 |
| 359 | ASSUMPTION_GAP | [C15](https://github.com/grandchallenge/MATHFORGE/blob/3b8d97e7c4012865529ec461c56fbc6a27668cbf/sources/OPENAI-MATH-2026/WP03_COHORT15_SEMANTIC_REVIEW.md) | 2 |
| 360 | PROPOSITION_LEVEL_ALIGNMENT | [C14](https://github.com/grandchallenge/MATHFORGE/blob/ac919caf5511ae1bfdf1b13967cc3b6153135bcf/sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md) | 2 |
| 361 | ASSUMPTION_GAP | [C19](https://github.com/grandchallenge/MATHFORGE/blob/37b5efd0b95535f82d9ee3c880cb7f99881f252f/sources/OPENAI-MATH-2026/WP03_COHORT19_SEMANTIC_REVIEW.md) | 2 |
| 362 | PROPOSITION_LEVEL_ALIGNMENT | [C07](https://github.com/grandchallenge/MATHFORGE/blob/218d0ddca8f29cb984d21f35a0a38e4ec1e88796/sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md) | 1 |
| 363 | ASSUMPTION_GAP | [C13](https://github.com/grandchallenge/MATHFORGE/blob/ee54208ff6ccdfa1a7631bdc7d3047b254b9e67f/sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md) | 2 |
| 364 | UNFORMALIZED | [C15](https://github.com/grandchallenge/MATHFORGE/blob/3b8d97e7c4012865529ec461c56fbc6a27668cbf/sources/OPENAI-MATH-2026/WP03_COHORT15_SEMANTIC_REVIEW.md) | 2 |
| 365 | ASSUMPTION_GAP | [C18](https://github.com/grandchallenge/MATHFORGE/blob/5dfba80d835cab31ef4c4b7f6ba9bb3ec24d20af/sources/OPENAI-MATH-2026/WP03_COHORT18_SEMANTIC_REVIEW.md) | 3 |
| 366 | UNFORMALIZED | [C12](https://github.com/grandchallenge/MATHFORGE/blob/1013feb8989c1ffdf7e0bfe0d59faec49f814991/sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md) | 1 |
| 367 | ASSUMPTION_GAP | [C10](https://github.com/grandchallenge/MATHFORGE/blob/f60e85c30b7536f1f91986a5790dec749e021034/sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md) | 1 |
| 368 | UNFORMALIZED | [C11](https://github.com/grandchallenge/MATHFORGE/blob/0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de/sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md) | 2 |
| 369 | PROPOSITION_LEVEL_ALIGNMENT | [C09](https://github.com/grandchallenge/MATHFORGE/blob/be5fc4f75e571939588779ba50ebd4ce9ae35adb/sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md) | 1 |
| 370 | FULL_SEMANTIC_MATCH_PROVED | [C08](https://github.com/grandchallenge/MATHFORGE/blob/96c6e822fdfbe9429a96afc0e954f726e7496207/sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md) | 1 |
| 371 | PROPOSITION_LEVEL_ALIGNMENT | [C11](https://github.com/grandchallenge/MATHFORGE/blob/0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de/sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md) | 1 |
| 372 | PROPOSITION_LEVEL_ALIGNMENT | [C11](https://github.com/grandchallenge/MATHFORGE/blob/0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de/sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md) | 1 |
| 373 | FULL_SEMANTIC_MATCH_PROVED | [C11](https://github.com/grandchallenge/MATHFORGE/blob/0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de/sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md) | 1 |
| 374 | FULL_SEMANTIC_MATCH_PROVED | [C11](https://github.com/grandchallenge/MATHFORGE/blob/0b1dd985f7ce0ddb4933de78682c97f3a2e2e5de/sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md) | 1 |
| 375 | UNFORMALIZED | [C10](https://github.com/grandchallenge/MATHFORGE/blob/f60e85c30b7536f1f91986a5790dec749e021034/sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md) | 1 |
| 376 | ASSUMPTION_GAP | [C06](https://github.com/grandchallenge/MATHFORGE/blob/a9f532d1000e66cf963a6df5da1757c92618616d/sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md) | 9 |
| 377 | UNFORMALIZED | [C18](https://github.com/grandchallenge/MATHFORGE/blob/5dfba80d835cab31ef4c4b7f6ba9bb3ec24d20af/sources/OPENAI-MATH-2026/WP03_COHORT18_SEMANTIC_REVIEW.md) | 1 |

## Reproduction and exact input identities

At each pinned revision use git show REV:PATH or authenticated GitHub raw contents. Recompute SHA256 of raw bytes and Git blob SHA1 of blob header + length + NUL + bytes. Parse pilot table rows beginning with numeric three-digit ID and one allowed class. Parse each cohort heading matching `^## F?(\d{3})\s+`, take first allowed classification in its section, compare set to catalogue IDs minus 342, then append legacy disposition and count. Bind each report to its merged PR and the unique RESULT/1 whose PROTECTED_MERGE field equals merge commit. Replay the protected torus tests with python -m unittest discover -s tests -p test_openai_math_342_torus.py -v. Earlier report classifications retained, not newly certified.

Protected inputs (57), verified at exact base:

| Path | Git blob | SHA256 |
|---|---|---|
| `AGENTS.md` | `8675e69b7d833dbe62ae74ed88be9c1f4497885d` | `83b3e82a8cf7cece27916b4f669db3fc8097e1c9737fe0fb949e6a0780fd5ec8` |
| `catalog/providers/OAI-MATH-1581D4CB.json` | `6a20892ff496c9c0775cdc93414288396abc1493` | `1f4fd97ff08e617425c534c0f7e9892ce448d490137ec7790a908601c9c0225e` |
| `evidence/oai26/wp01/comparator-indexed-168-170-20261105.json` | `fa00b80e26f122be5a85f3e4e28c69cc3859cd22` | `5ac049d19a7370c7a0de8b7ccb697f77413c35a64b45b4e8095e045ddd752eb9` |
| `sources/OPENAI-MATH-2026/CROSSWALK_TRIAGE_WP00.md` | `f30afe821122844d6d18c0aa16b3f166dbe81d5a` | `5806e3ca17a0f439cf13aa2793877f4b54d9b2d600f83c77229c0bcc00e9ce7e` |
| `sources/OPENAI-MATH-2026/FAMILY342_ATLAS_EQUIVALENCE_MATH_PROOF.md` | `43204cafde4feaf9424e23c3db1febe546073034` | `1cfabe634205013e4f80afecc846020c335e03234ef4357705a5b113d3ac0966` |
| `sources/OPENAI-MATH-2026/FAMILY342_CHART_CLOSED_FORWARD.md` | `c4af92dda02bc5d6238710863f8199e8d9397a5b` | `a21bb77ef1a57fa0c2be60b248107a9a67ce06aa9d0fede08c26a7b60eebb768` |
| `sources/OPENAI-MATH-2026/FAMILY342_CHART_EXTENSION_AND_NATIVE_METRIC.md` | `53c2131a51cb4935d49563e4f7f17064b06a3067` | `c377fb3f16dc026d0fba5d3a790f8d69ac1ccd83738e935a2c0efa7dbcea1ed5` |
| `sources/OPENAI-MATH-2026/FAMILY342_CHART_INVERSE_EXTENSION.md` | `f5ceb64f5f3d6551f60b3ea4e8893991bceaeed6` | `ca89c886822c20afa13a5171acdf2eb794536ca1d6cc05b7938deb5d7b2784d0` |
| `sources/OPENAI-MATH-2026/FAMILY342_CHART_SMOOTH_FORWARD.md` | `da365b7f4cf28530f9f4a0f1897c5afac222d111` | `18e5c111686143813e0df18643a76ee44beede7423b6a632977fa32df2243f2a` |
| `sources/OPENAI-MATH-2026/FAMILY342_COMPARATOR_ADJUDICATION.json` | `bc954c3ab5b1760568e6bae018f98e1f58a0b6c4` | `9664dd66f20745738f94c1f6d0b070b109a66e55afc5a1cf390b2dadc174dde7` |
| `sources/OPENAI-MATH-2026/FAMILY342_CUTOFF_CHART_LEAN_CORE.md` | `15421e6343ed4de1520c302758d64f0e7cc8fde7` | `466751381566263e53c2b0ab6c70d93756db2795c416e3ba16613ebd6cee24bf` |
| `sources/OPENAI-MATH-2026/FAMILY342_DIRECT_CHART_TESTS.md` | `076532c78f8ba2eea3e0c4ef8d95105449267361` | `e51e3dab3f567e32225411da9c63b055b1a6257821b4ca99991c903b3cd7141c` |
| `sources/OPENAI-MATH-2026/FAMILY342_GEOMETRIC_SEMANTICS_AUDIT.md` | `717622a44f92b99932b36f87f3a2713378ef1ed4` | `1239d100710e73c84fac8d2b4a2d2b8b1d81ccdffeb875721fe71957669514e7` |
| `sources/OPENAI-MATH-2026/FAMILY342_NATIVE_METRIC_ADJUDICATION.json` | `a7840bf1245546f2f1bacd0901f282ebcde6fee7` | `91795b7ca4beedfc12beb22a4b6ad8fcb5e176bf56c1dac94ff26e63c859da73` |
| `sources/OPENAI-MATH-2026/FAMILY342_PULLBACK_LOCALITY.md` | `6d5431d2bdb456ecf3e9ebe0a3f4a547e338fd6d` | `6150efca334c3c36a947ef3be1b33611843be0da6e8a7951124b27791bcfd088` |
| `sources/OPENAI-MATH-2026/FAMILY342_SEMANTIC_BRIDGE_ADJUDICATION.json` | `899c11bbff1985fd3ace685bf253b1e491c3adec` | `bbbc902d42c0e5275881ad3305f516498b6102d79dadc413c36717dfdc095fd4` |
| `sources/OPENAI-MATH-2026/FAMILY342_SEMANTIC_BRIDGE_STAGE1.md` | `b62d766042ab86802a84ac7ed1887000c944f987` | `abf21a3e02d4817b838709af7f26a33d0f75ceecf553735c6c9d741f2e2aee0e` |
| `sources/OPENAI-MATH-2026/FAMILY342_STATEMENT_CONCORDANCE.md` | `c94db5133e7cddf379f3d2eb2d4cd06bf810769f` | `a020825d97ee17f4e3ad7ea15417d9fffc2ef9fb47f9f39ab55ce0bffd834672` |
| `sources/OPENAI-MATH-2026/FORMALIZATION_CROSSWALK.json` | `5fc50adc9430a91f22f1c3913bdfec62fe75acda` | `3f91ca26bd219f69914ec57c5bd36cb25ea5cd3f087f759ec62370e28e7a5b89` |
| `sources/OPENAI-MATH-2026/MANUSCRIPT_INDEX.json` | `7a0b00eb9bfdeb59b157a98ee6522fc685580152` | `adcadc4cd5aaeff7a1bdd89167ad2b9d361e721dcc1e67fb8e695bb8d9c26af5` |
| `sources/OPENAI-MATH-2026/SOURCE_CROSSWALK_LEDGER.json` | `0a5d408bb9642968e4b7a4d70589c4f2011eac25` | `b0ae2414d305e18a72cd3a6de7a90bbed4d9e796c7738d0780e426ad8083c201` |
| `sources/OPENAI-MATH-2026/SOURCE_LOCK.json` | `e8732d71da4105aa88d63abaecfc74356853724c` | `ab64c5c0b69f0dee006bd06311564c9b7abc10103c2672aa1975dc6c532d77c2` |
| `sources/OPENAI-MATH-2026/WP01_COMPARATOR_200_PROTECTED_RECEIPT_INDEX.json` | `2766fa809aeb297c4f11dda8f90c4e5ebdc6050f` | `c53beba13292949307b2ebe0e3a27865a11d0715a4592b879a02e4dd173235ad` |
| `sources/OPENAI-MATH-2026/WP02_CANONICAL_3_14_13_RISK_REGISTER.json` | `2d43ab80ca9d6a4395566d38f0afd5a464e4395e` | `9d748bb53901c07b5bac61130def8192cc2e55d1db1fc09866a12d1a19668b6f` |
| `sources/OPENAI-MATH-2026/WP02_EDITION_BLOB_IDENTITIES_342_376.json` | `fdbb322bde4f1b5b7c92869153ff0aa043280392` | `c85619af1f8b852b91e7d2796dedf87068c44fd916600d773de7df7a1ea5b3d4` |
| `sources/OPENAI-MATH-2026/WP02_F342_LITERAL_CONE_STATEMENT_DELTA.json` | `073c5fcfa549c1f86daee8c331f55657857deb58` | `231ce4ab6063c9d7ebb1423350a2701b32b87b9340105efa8c6d6abe29d826d4` |
| `sources/OPENAI-MATH-2026/WP03_COHORT02_SEMANTIC_REVIEW.md` | `0914ad02dff93f6b473da2f9d467bfa37cd896cd` | `522a3c2147754bb7773424b8d0b2be8fe0e73440ec8ab3b6e72c1b0e1830bcf6` |
| `sources/OPENAI-MATH-2026/WP03_COHORT03_SEMANTIC_REVIEW.md` | `dc1573336477bd19fa170ab71a25af40ae22c97a` | `99f482efe776eafaa674bd62474d8fa565b77cf3ac9e7030eae464976b6bff92` |
| `sources/OPENAI-MATH-2026/WP03_COHORT04_SEMANTIC_REVIEW.md` | `298fb07eacb098366d8dec60f1d9836e4ae70df3` | `8b40708e6c2c5b84f2ae2c318cf93d045996c323fdb9c9da6253e94f00d02a11` |
| `sources/OPENAI-MATH-2026/WP03_COHORT05_SEMANTIC_REVIEW.md` | `8d58271394b68935e519b31f9ebf8a072a7abd47` | `3c7b539010296a4bbe07de0a1bb5436e114879561c9b6a82e79b75a10b7726fe` |
| `sources/OPENAI-MATH-2026/WP03_COHORT06_SEMANTIC_REVIEW.md` | `faa546f8b78df96d71b32ca52743d66f16db3743` | `e16fff1bc2c2dbd48d69e0160de176eb1bc414ba86b9ab797dd879cac106e94a` |
| `sources/OPENAI-MATH-2026/WP03_COHORT07_SEMANTIC_REVIEW.md` | `2378b33faf73152cbe0c639b3f9c03a91555d9cd` | `fc43515bd629d2898d56b9d4e0b2d9802225b504589ece64e4b555185770ec05` |
| `sources/OPENAI-MATH-2026/WP03_COHORT08_SEMANTIC_REVIEW.md` | `2f3bb9970cc0902c80a422e5a5fb6f8766fec0a9` | `0d150f10f899338869dd15bc53df15c70ac167a0c02c63396bcf73083bcab7f6` |
| `sources/OPENAI-MATH-2026/WP03_COHORT09_SEMANTIC_REVIEW.md` | `db2b4eca129e049145969cb61fc390f0aaa07249` | `1358d7bcd405e5e2a734542a4bd50c197b9f60f13841c575e9c9c31fd25a868b` |
| `sources/OPENAI-MATH-2026/WP03_COHORT10_SEMANTIC_REVIEW.md` | `b69cfab5bd19d2c60cff5bf0fe3f77d6338e8475` | `f1e2777086197262e7277436f5f5940324906061ddbff6832f3424ce740210f3` |
| `sources/OPENAI-MATH-2026/WP03_COHORT11_SEMANTIC_REVIEW.md` | `2d2e7d734ea26a96f2090d57d614b3e38365c320` | `20d8ed45d45f0991b0f8aef24fc17c1089c3c2420090c385882ea4caeb0dd038` |
| `sources/OPENAI-MATH-2026/WP03_COHORT12_SEMANTIC_REVIEW.md` | `6ed89d52cc87c5e5002247e46f1c477daedca71f` | `ea5ac49430f4d1a1325b9d5ad708556c9ef161933bcf38afeccb7ef58ce76b82` |
| `sources/OPENAI-MATH-2026/WP03_COHORT13_SEMANTIC_REVIEW.md` | `fcf85323ab20c89b3a5cfb1051b01e5ab2e42308` | `8b89437d8a7f59277fc48342a2f79b4d7c1eb0085ff6bad1300f900d3a065d35` |
| `sources/OPENAI-MATH-2026/WP03_COHORT14_SEMANTIC_REVIEW.md` | `ad8dd8524f8ebaf4ebf45b3a08b89ef362252e3f` | `3108be6fcc9078aaa6cf3546e9568bd7418bbfb212bce347bd066e044d1d98a4` |
| `sources/OPENAI-MATH-2026/WP03_COHORT15_SEMANTIC_REVIEW.md` | `003ce001ccc4ab93ad994cd575ad77a4f87708b5` | `04c9bdf8908d6277f127c659ea54d105af2266bef715b1e885a418a00550c9ad` |
| `sources/OPENAI-MATH-2026/WP03_COHORT16_SEMANTIC_REVIEW.md` | `9e6d823d18907c4d9e6a56bfa52cd1d479b287f9` | `b07a76a0e36362d672c5730c7424b87d891673004674e0a4c7719bc4f966708f` |
| `sources/OPENAI-MATH-2026/WP03_COHORT17_SEMANTIC_REVIEW.md` | `7e734c9926a734bc90d1fa8dfcfc5468e4d5ad37` | `a42726c86ceccb5c76de301cd53786e75e3cd0aa85a5385cb7d6176fb8c09510` |
| `sources/OPENAI-MATH-2026/WP03_COHORT18_SEMANTIC_REVIEW.md` | `8571628178e5ed0e79086dd4a80c2698a186b93e` | `f5e86b03241aeed6c3e12c410fac91468054b1ca73d8dc02238a548e92f6e5a9` |
| `sources/OPENAI-MATH-2026/WP03_COHORT19_SEMANTIC_REVIEW.md` | `f40ed54e650cc74cc9de1ab3d6cd9547b0e15404` | `9f9af39c4fe32cab077ecdd126ed9de15255442604210f605de17c3fadc8ed5f` |
| `sources/OPENAI-MATH-2026/WP03_PILOT_ADJUDICATION.md` | `ea81a65dfe5f1fdff205a7d94a110bc9a0d205b7` | `db1ab2629cb9ee2c14781c11f9b588f2267864e530871fa7bd3cdbec8b2f7d5f` |
| `sources/OPENAI-MATH-2026/WP05_FIRST_WAVE_372_FAMILY_VERDICT_LEDGER.json` | `0dec276b091659fa0cfc1811e2467f982c0855d9` | `51326d307432d94f8fd29f2d9fc0fadf76f8d2049a2c4890a772d119803ad3ee` |
| `sources/OPENAI-MATH-2026/lean/Family342ChartClosedForward.lean` | `1afda5485132ee08743de799383d4c1457d81e05` | `e82622405767ecfd10f1847cf12ad374d94f49181b9accfc74d1671abf3d0cf2` |
| `sources/OPENAI-MATH-2026/lean/Family342ChartInverseExtension.lean` | `8e9e3faaa7270c27b5a96e52d7c218c83ce0c28f` | `71eeb1c42a1ae7b6d0a54fa30c9bb4cdd2687b17507a1da3120bfbd2060d6bac` |
| `sources/OPENAI-MATH-2026/lean/Family342ChartSmoothForward.lean` | `061e57e668d483bd384cd3ef63c08296496dd3b3` | `abcfa1af5315f0c445949ed9e8eef3a707d9db25a93011c3958155a4da983ab7` |
| `sources/OPENAI-MATH-2026/lean/Family342CutoffChart.lean` | `fc374cbd1876551f6bcbabc2cb6a7588b9326769` | `ac5b72f682d4d0545c8312d1e9fbf5419b37093ab12e7d42a050d93de5f6fedf` |
| `sources/OPENAI-MATH-2026/lean/Family342NativeMetric.lean` | `9b5401c47f0b3f73df39edee97092b740361411c` | `a70976d4f4789a183d24213602698ba76c06f65e3f744c93fcfe22a89b1b172b` |
| `sources/OPENAI-MATH-2026/lean/Family342PullbackLocality.lean` | `595399eef451a22e0a4d65d17c88fc3ee8613e53` | `c11764403875bebc5d74cb2afe0e21eb45b45f282a1cb504f1b0aa9948559f23` |
| `sources/OPENAI-MATH-2026/lean/Family342SemanticBridge.lean` | `7ce4a236c2af2113a3361f54de86a4d123ce1c4c` | `84844916d59bac1aa525aed6606b571e5967ad3e769ae16342fc48042b63eb9f` |
| `sources/OPENAI-MATH-2026/reviews/WP04_ADVERSARIAL_WAVE16_LEDGER.json` | `747f65889cd1adfde7e4ff7170e07f6a49781bb8` | `467f8320957cfabfe149defb37fded05800f3f79d09c2123a5d5dfa683779434` |
| `sources/OPENAI-MATH-2026/reviews/WP05_CANONICAL_372_FAMILY_VERDICTS.json` | `5b38346de1360e453b4ae125d50aaf6a0c29d892` | `0949d7fb5b450c79a55b40c76833468dedcc4eb8b158c7e6bdf066c469b36bd4` |
| `sources/OPENAI-MATH-2026/reviews/WP05_TWO_WAVE_PORTFOLIO_REPORT.md` | `2b49ea2095a10fdd179d29253dbbb0bf8eda08ab` | `d6528ff46b4a2e879449bf2b3af6042e4512f75b2d47e1053b3fa3e78ff20ba4` |
| `tests/test_openai_math_342_torus.py` | `e305ef3a6305416d514d747f898d7315c564af07` | `d98a034150c361f98d4100ea412b0b31c0af6a08fcf33d149b2f328427cd3bb1` |

Pinned upstream source packet (11):

| Path | Git blob | SHA256 |
|---|---|---|
| `lean/ComparatorChallenges/TamingCompatibility.json` | `d46322e905c8a9352677dcfb190ce348a9b81f45` | `8ffca9a67983439a64f9675f881e66400167d1d0715da95cf595cc76ec6aa31e` |
| `lean/ComparatorChallenges/TamingCompatibility.lean` | `29c1972e51832260b92e9fe40714d816246c647a` | `e93c5f3c91cdedebae708f54b7ae714836fe49f4d3119e0bbd2740e2f6bfa566` |
| `lean/OAI/Geometry/TamingCompatibility/Main.lean` | `0e1765dba48224edb030f870bdd1ba8cdaeaf1df` | `c23762c262a939097c59de5fb6dd387b4e19415dbb1036af5dbf9304b43c33fb` |
| `lean/OAI/Geometry/TamingCompatibility/Model.lean` | `2cb92d7c5cde73a28c575dc089485188011d208d` | `c6c2af0982afc791430dc1f622bb4752a75fa350c4f96f0088fb72ce1afbd692` |
| `lean/docs/342.md` | `890c10b573d2d383741d727fba384d4e52c0942e` | `d01841dd6f9fa058ffa6c57b5a9b60950e5c20a7f7c99f9fa46f0dffa14ca1dc` |
| `lean/formalization.yaml` | `275eee8cfab7ce49d3a5e88f02cbb8f28fe6fee6` | `5a8a164259591208886cd018416e61552665265ec9e20cff636f9d51117c2278` |
| `preprints/Taming-implies-compatibility-on-four-manifolds-October-6-2026/build/sections/01-introduction.tex` | `d9b79cce7dd94790552a15e9d5685b24f144f917` | `214bce04a1e697417b8be7c8c9706862c7796e2c9caa3aacb596649f39e51a9d` |
| `preprints/Taming-implies-compatibility-on-four-manifolds-October-6-2026/build/sections/08-cones.tex` | `fad0e1b6763068c4059cd51765d5baea439e0a84` | `5b106258d563f938a4ac315a3f3b908698771d2e2d2a196f8449f7406e0974d6` |
| `preprints/Taming-implies-compatibility-on-four-manifolds-October-6-2026/paper.pdf` | `2a910fe734003848f110acc18ff98d7ceabbf9d4` | `cbddc627efab3dd49a69a32b270b52b6ea4528846bd3b313038a696ed3281265` |
| `preprints/Taming-implies-compatibility-on-four-manifolds-September-23-2026/build/sections/01-introduction.tex` | `797ccd700e3e15d3a0b94791f0db090361490b47` | `d55cfd6e93606acbf492acae984e38aae6181d3a0bf25935b5eea382b11ee48a` |
| `preprints/Taming-implies-compatibility-on-four-manifolds-September-23-2026/paper.pdf` | `a2dca11fef1401becbc1fe3a00eb595ba73b86c5` | `61535cc6bd7e4f457f94c7db63f1038b35da807b6898581318ea0adcc08eff32` |

Claim boundary: WP03 source-semantic review complete only following protected admission/readback. No full proof validity, independent identity or MATHCERT claim.
