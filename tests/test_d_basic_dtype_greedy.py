import io
import unittest

from format_input import format_input


class TestDBasicDtypeList(unittest.TestCase):
    def test1(self):
        source = io.StringIO("Hello python world !")
        self.assertEqual(format_input("str[1] str*", source), [["Hello"], "python world !"])

    def test2(self):
        source = io.StringIO("alpha beta 17")
        self.assertEqual(format_input("str* int", source), ["alpha beta", 17])

    def test3(self):
        source = io.StringIO("start middle 2.5")
        self.assertEqual(format_input("str* float", source), ["start middle", 2.5])

    def test4(self):
        source = io.StringIO("red green\nblue 12")
        self.assertEqual(format_input("str* ; str* int", source), ["red green", "blue", 12])

    def test5(self):
        source = io.StringIO("all words are consumed")
        self.assertEqual(format_input("str*", source), ["all words are consumed"])

    def test6(self):
        source = io.StringIO("42")
        self.assertEqual(format_input("str* int", source), ["", 42])


if __name__ == "__main__":
    unittest.main()
