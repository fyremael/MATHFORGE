import copy
import json
import unittest
from collections import Counter
from catalog.build_anthropic_math_provider import LOCK, REVISION, entries, check, CatalogError

class AnthropicCatalogTests(unittest.TestCase):
    def test_pinned_metadata_replay(self):
        check()

    def test_scope_and_attribution(self):
        data=json.loads(LOCK.read_text())
        rows=list(entries(data))
        self.assertEqual(len(rows),555)
        self.assertEqual(len({x["catalog_id"] for x in rows}),555)
        self.assertEqual(Counter(x["classification"]["facets"][0] for x in rows),
            {"project:lattices":385,"project:3sum-apsp":137,"project:zeta23":23,"project:vp-vnp":5,"project:isp-hilbert-spaces":3,"project:eth":2})
        for r in rows:
            self.assertEqual(r["assurance"]["tier"],"SOURCE_LOCKED")
            self.assertEqual(r["statement_kind"],"other")
            self.assertEqual(r["representations"]["original"],r["formal_language"]["declaration_name"])
            self.assertEqual(r["licensing"]["redistribution_class"],"metadata_only")
            self.assertFalse(r["relation_ids"])
            self.assertTrue(all(a["authority"]=="source_attributed" for a in r["proof_annotations"]))
            self.assertIn("certification",r["excluded_inferences"])
        self.assertEqual(data["commit"],REVISION)

    def test_stale_pin_rejected(self):
        data=json.loads(LOCK.read_text());data["commit"]="0"*40
        with self.assertRaises(CatalogError):list(entries(data))

    def test_duplicate_target_rejected(self):
        data=json.loads(LOCK.read_text())
        names=data["projects"][0]["comparators"][0]["config"]["theorem_names"]
        names.append(names[0])
        with self.assertRaises(CatalogError):list(entries(data))

if __name__=="__main__":
    unittest.main()
