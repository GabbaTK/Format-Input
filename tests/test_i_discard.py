import io
import unittest

from format_input import format_input


class TestIDiscard(unittest.TestCase):
    def test1(self):
        source = io.StringIO("Ada ignored 36")
        self.assertEqual(format_input("str _ int", source), ["Ada", 36])

    def test2(self):
        source = io.StringIO("skip these 42")
        self.assertEqual(format_input("_ _ int", source), [42])

    def test3(self):
        source = io.StringIO("Ada ignored 36")
        self.assertEqual(format_input("name:str _ age:int", source, named_variables=True), {"name": "Ada", "age": 36})


if __name__ == "__main__":
    unittest.main()
