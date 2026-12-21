# SPDX-License-Identifier: Apache-2.0
import unittest
import adapter


class Unsupported(unittest.TestCase):
    def test_no_claims(self):
        self.assertEqual(adapter.discover(), ())
        self.assertRaises(NotImplementedError, adapter.open_model, trained=False)
        self.assertRaises(NotImplementedError, adapter.train, "fixture", step_limit=1, check=lambda: None)
