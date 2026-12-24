import unittest
from scanner.scope import validate_target
class ScopeTests(unittest.TestCase):
    def test_reject_empty(self):
        with self.assertRaises(ValueError): validate_target("")
    def test_reject_bad_scheme(self):
        with self.assertRaises(ValueError): validate_target("ftp://example.com")
if __name__=="__main__": unittest.main()
