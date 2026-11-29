import io
import unittest

from format_input import format_input


class TestABasicDtype(unittest.TestCase):
    def test_single_int(self):
        source = io.StringIO("42")
        self.assertEqual(format_input("n:int", source), [42])

    def test_single_int_named(self):
        source = io.StringIO("42")
        self.assertEqual(format_input("n:int", source, named_variables=True), {"n": 42})


if __name__ == "__main__":
    unittest.main()
