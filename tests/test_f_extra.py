import io
import unittest

from format_input import format_input


class TestFExtra(unittest.TestCase):
    def test1(self):
        source = io.StringIO("hello")
        self.assertEqual(format_input("?", source), ["hello"])

    def test2(self):
        source = io.StringIO("hello extra words")
        self.assertEqual(format_input("?", source), ["hello extra words"])

    def test3(self):
        source = io.StringIO("42 extra words")
        self.assertEqual(format_input("int ?", source), [42, "extra words"])

    def test4(self):
        source = io.StringIO("42 3.5 hello extra words")
        self.assertEqual(format_input("int float str ?", source), [42, 3.5, "hello", "extra words"])

    def test5(self):
        source = io.StringIO("hello extra words")
        self.assertEqual(format_input("extra:?", source), ["hello extra words"])

    def test6(self):
        source = io.StringIO("hello extra words")
        self.assertEqual(format_input("extra:?", source, named_variables=True), {"extra": "hello extra words"})

    def test7(self):
        source = io.StringIO("42 hello extra words")
        self.assertEqual(format_input("count:int extra:?", source, named_variables=True), {"count": 42, "extra": "hello extra words"})

    def test8(self):
        source = io.StringIO("42 3.5 hello extra words")
        self.assertEqual(format_input("count:int ratio:float greeting:str extra:?", source, named_variables=True), {"count": 42, "ratio": 3.5, "greeting": "hello", "extra": "extra words"})


if __name__ == "__main__":
    unittest.main()
