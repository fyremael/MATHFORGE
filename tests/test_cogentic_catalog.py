import unittest
from catalog.build_cogentic_provider import entries,check

class CogenticCatalogTests(unittest.TestCase):
    def test_exact_replay(self):
        check()
    def test_families_editions_and_boundaries(self):
        rows=list(entries())
        self.assertEqual(len(rows),10)
        self.assertEqual(len({r['catalog_id'] for r in rows}),10)
        self.assertEqual(sum('collection:recent' in r['classification']['facets'] for r in rows),6)
        for r in rows:
            self.assertEqual(sum(x.startswith('edition:') for x in r['classification']['facets']),2)
            self.assertEqual(sum(x.startswith('description:') for x in r['classification']['facets']),2)
            self.assertEqual(r['assurance']['tier'],'SOURCE_LOCKED')
            self.assertEqual(r['licensing']['redistribution_class'],'metadata_only')
            self.assertFalse(r['proof_annotations'] or r['relation_ids'] or r['status_assertions'])
