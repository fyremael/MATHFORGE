import copy
import sys
import unittest
from pathlib import Path

REV=Path(__file__).resolve().parents[1]/"sources/OPENAI-MATH-2026/reviews"
sys.path.insert(0,str(REV))
import build_wp00_final_counting as w0
import build_wp01_final_replay as w1
import build_wp05_programme_closure as w5

class ProgrammeClosure(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inv=w0.read(w0.OUT)
        cls.replay=w1.build()
        cls.closure=w5.build()

    def test_source_inventory(self):
        w0.validate(self.inv)
        self.assertEqual(len(self.inv["indexed_scope_edges"]),200)
        self.assertFalse(self.inv["counts"]["publisher_count_reconciled"])
        self.assertEqual(self.inv["counts"]["all_configs"],416)
        self.assertEqual(self.inv["counts"]["unique_theorem_names"],536)

    def test_deterministic_registers(self):
        self.assertEqual(w1.OUT.read_text(),w0.encoded(self.replay))
        self.assertEqual(w5.OUT.read_text(),w0.encoded(self.closure))
        self.assertEqual(self.replay["noncoverage_indices"],list(range(153,176))+list(range(179,194)))
        self.assertEqual(self.replay["counts"]["direct_acceptances"],162)
        self.assertEqual(self.replay["counts"]["exact_historical_dispatch_bindings"],17)
        self.assertEqual(self.replay["rows"][153]["comparator"]["attempt"],2)
        self.assertEqual(self.replay["rows"][153]["comparator"]["job_id"],126426298725)
        self.assertEqual(self.closure["family_verdicts"],{"UNRESOLVED":371,"VERIFIED_WITHIN_EXPLICIT_SCOPE":1})
        self.assertEqual(self.closure["new_certifications"],0)

    def test_inventory_hostile_mutations(self):
        mutations=[
            lambda d:d["configs"].pop(),
            lambda d:d["scope_documents"][0]["config_paths"].append(d["configs"][0]["path"]),
            lambda d:d["counts"].update(publisher_count_reconciled=True),
            lambda d:d["source"].update(commit="0"*40),
            lambda d:d["indexed_scope_edges"][0].update(family_id="999"),
            lambda d:d["protected_inputs"].update({"MANUSCRIPT_INDEX.json":"0"*40}),
        ]
        for mutate in mutations:
            d=copy.deepcopy(self.inv);mutate(d)
            with self.assertRaises(ValueError):w0.validate(d)

    def test_archive_hostile_mutations(self):
        x=w0.read(w1.INPUT)["recovered_original_archives"][0]
        old=w0.read(REV/"WP05_FINAL_RECONCILED_372_FAMILY_VERDICTS.json")["technical_declarations"][176]
        cfg=next(c["config"] for c in self.inv["configs"] if c["path"]==old["comparator_config"])
        self.assertEqual(w1.verify_archive(x,old,cfg)["verified_members"],11)
        for field,value in [("archive_sha256","0"*64),("receipt_sha256","0"*64),("artifact_id",0),("acceptance_markers",[])]:
            y=dict(x);y[field]=value
            with self.assertRaises(ValueError):w1.verify_archive(y,old,cfg)
        y=dict(old);y["declaration"]="OAI.nonexistent"
        with self.assertRaises(ValueError):w1.verify_archive(x,y,cfg)

    def test_no_promotion_or_stale_replay(self):
        for i,field,value in [(153,"explicit_acceptance",True),(176,"job_id",0),(176,"archive_sha256","0"*64)]:
            d=copy.deepcopy(self.replay)
            d["rows"][i]["comparator"][field]=value
            self.assertNotEqual(w0.encoded(d),w1.OUT.read_text())
        d=copy.deepcopy(self.replay);d["rows"][0]["lean_axiom_pass_receipts"][0]["observed_axioms"].append("sorryAx")
        self.assertNotEqual(w0.encoded(d),w1.OUT.read_text())
        d=copy.deepcopy(self.closure);d["new_certifications"]=1
        self.assertNotEqual(w0.encoded(d),w5.OUT.read_text())

if __name__=="__main__":
    unittest.main()
