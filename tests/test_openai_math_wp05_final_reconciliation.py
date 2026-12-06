"""Replay the frozen WP04/WP05 successor and reject scope inflation."""
import copy
import json
import sys
import unittest
from pathlib import Path

REV = Path(__file__).resolve().parents[1] / "sources/OPENAI-MATH-2026/reviews"
sys.path.insert(0, str(REV))
import build_wp05_final_reconciliation as b


class FinalReconciliation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.expected = b.build()
        cls.actual = json.loads(b.OUT.read_text())

    def test_byte_stable_rebuild(self):
        self.assertEqual(b.OUT.read_text(), b.encoded(self.expected))

    def test_population_and_scope(self):
        d = self.actual
        m = d["metrics"]
        self.assertEqual(len({r["family_id"] for r in d["families"]}), 372)
        self.assertEqual(sum(len(r["source_provenance"]["manuscripts"]) for r in d["families"]), 719)
        self.assertEqual(m["wp03"], {"FULL_SEMANTIC_MATCH_PROVED":70, "PROPOSITION_LEVEL_ALIGNMENT":87, "ASSUMPTION_GAP":87, "UNFORMALIZED":128})
        self.assertEqual(m["final_classes"], {"UNRESOLVED":371, "VERIFIED_WITHIN_EXPLICIT_SCOPE":1})
        self.assertEqual(m["newly_source_reviewed_previously_insufficient"],347)
        self.assertEqual(m["new_positive_family_verdicts"],0)
        self.assertEqual(m["new_certifications"],0)
        self.assertEqual([r["family_id"] for r in d["families"] if r["final_class"]!="UNRESOLVED"],["008"])
        self.assertTrue(all(r["certification"]=="NO_CERTIFICATION" for r in d["families"]))
        self.assertEqual(sum(r["wp04_reconciliation"]["wave19"] is not None for r in d["families"]),19)
        self.assertEqual(d["wp04_selection"]["seeded_baseline"],["223","095","191"])
        self.assertEqual(m["families_with_scoped_technical_refs"],119)
        self.assertEqual(m["families_with_any_source_attributed_ref"],136)
        self.assertEqual(m["scoped_join_distinct_indices"],173)
        self.assertEqual(m["scope_doc_only_candidate_indices"],27)
        self.assertEqual(m["source_attributed_candidate_indices"],200)
        self.assertEqual(m["lean_axiom_pass_distinct"],200)
        self.assertEqual(m["comparator_explicit_acceptance_index"],159)
        self.assertEqual(m["exit_zero_without_explicit_acceptance"],41)
        self.assertEqual(m["index_only_bindings"],17)
        self.assertEqual(len(m["comparator_missing_archive_digest_indices"]),14)
        self.assertEqual(m["comparator_unbound_job_indices"],[153])
        self.assertEqual(len(d["technical_declarations"]),200)
        for r in d["technical_declarations"]:
            self.assertTrue(r["historical_lean_axiom_pass_receipts"])
            self.assertEqual(r["comparator_index_receipt"]["hardened_exit"],0)
        f342=next(r for r in d["families"] if r["family_id"]=="342")
        self.assertEqual(f342["claim_level_exceptions"][0]["status"],"SEMANTIC_MISMATCH__SUPERSEDED")

    def test_hostile_changes_fail_frozen_reconciliation(self):
        def row(d,f): return next(r for r in d["families"] if r["family_id"]==f)
        mutations = {
            "stale protected head":lambda d:d.update(imported_protected_evidence_head="0"*40),
            "lost family":lambda d:d["families"].pop(),
            "lost manuscript":lambda d:row(d,"003")["source_provenance"]["manuscripts"].pop(),
            "unwarranted positive":lambda d:row(d,"003").update(final_class="VERIFIED_WITHIN_EXPLICIT_SCOPE"),
            "certification inflation":lambda d:row(d,"008").update(certification="CERTIFIED"),
            "obsolete cone reinstated":lambda d:row(d,"342")["claim_level_exceptions"][0].update(status="VERIFIED"),
            "exit-only upgraded":lambda d:next(r for r in d["technical_declarations"] if r["comparator_disposition"]=="EXIT_ZERO_WITHOUT_EXPLICIT_ACCEPTANCE").update(comparator_disposition="EXPLICIT_ACCEPTANCE"),
            "index-only upgraded":lambda d:next(r for r in d["technical_declarations"] if r["comparator_index_receipt"]["binding"]=="INDEX_ONLY")["comparator_index_receipt"].update(binding="EXPLICIT"),
            "invented job":lambda d:d["technical_declarations"][153]["comparator_run_identity"].update(job_id=123),
            "scope candidate inflated":lambda d:row(d,"179")["scope_doc_candidate_refs"][0].update(qualification="PROVED"),
            "baseline changed":lambda d:d["wp04_selection"]["seeded_baseline"].reverse(),
        }
        for label, mutate in mutations.items():
            with self.subTest(label=label):
                d=copy.deepcopy(self.actual)
                mutate(d)
                self.assertNotEqual(b.encoded(d), b.encoded(self.expected))


if __name__ == "__main__":
    unittest.main()
