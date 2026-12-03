# ================================================================
#                             NOTICE
#
# AI was used in the making of this file. It was given the task of
# looking at the source code of format_input and finding bugs. It
# did not propose or make any of the fixes needed for the bugs, it
# only wrote these tests after looking at the source code.
#
# ================================================================

import io
import unittest

from format_input import format_input


class Test111BugHunting(unittest.TestCase):
    def test1(self):
        source = io.StringIO("not-an-integer")
        with self.assertRaises(ValueError):
            format_input("N * [ int ]", source)

    def test2(self):
        source = io.StringIO("-1\n10")
        with self.assertRaises(ValueError):
            format_input("n:int ; n * [ int ]", source)

    def test3(self):
        source = io.StringIO("2.5\n10 20")
        with self.assertRaises(ValueError):
            format_input("n:float ; n * [ int ]", source)

    def test4(self):
        source = io.StringIO("10 11 20 21")
        self.assertEqual(format_input("2 * [ 2 * [ int ] ]", source, shrink_output_in_times_group=True), [[10, 11], [20, 21]])

    def test5(self):
        source = io.StringIO("10")
        with self.assertRaises(EOFError):
            format_input("N * [ int ]", source)

    def test6(self):
        source = io.StringIO("bad\n10 20")
        with self.assertRaises(ValueError):
            format_input("n:float ; n * [ int ]", source)

    def test7(self):
        source = io.StringIO("10")
        with self.assertRaises(ValueError):
            format_input("-1 * [ int ]", source)

    def test8(self):
        source = io.StringIO("10 20")
        with self.assertRaises(TypeError):
            format_input("2 * [ x:int ]", source, named_variables=True)

    def test9(self):
        source = io.StringIO("10 20")
        self.assertEqual(format_input("data:2 * [ x:int ]", source, named_variables=True), {"data": [{"x": 10}, {"x": 20}]})

    def test10(self):
        source = io.StringIO("9007199254740993 7")
        with self.assertRaises(IndexError):
            format_input("int[] int", source)

if __name__ == "__main__":
    unittest.main()
