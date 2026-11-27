import unittest
from customervoice.core import *

class ClusteringTests(unittest.TestCase):
    def test_duplicate_ids_retained(self):
        result = analyze([{'id':'a','text':'slow search'}, {'id':'b','text':' Slow  Search '}], 1)
        self.assertEqual(result['unique_nonempty_messages'], 1)
        self.assertEqual(result['clusters'][0]['message_ids'], ['a', 'b'])

    def test_empty(self):
        with self.assertRaises(ValueError):
            analyze([], 1)
