import io
import unittest

from format_input import format_input


class TestHTimesGroup(unittest.TestCase):
    def test_simple1(self):
        source = io.StringIO("Hello Python World")
        self.assertEqual(format_input("3 * [ str ]", source), [["Hello"], ["Python"], ["World"]])

    def test_simple2(self):
        source = io.StringIO("10 20")
        self.assertEqual(format_input("2 * [ int ]", source), [[10], [20]])

    def test_simple3(self):
        source = io.StringIO("1 apple 2 banana")
        self.assertEqual(format_input("2 * [ int str ]", source), [[1, "apple"], [2, "banana"]])

    def test_simple4(self):
        source = io.StringIO("1 red blue 2 green yellow")
        self.assertEqual(format_input("2 * [ int [ str str ] ]", source), [[1, ["red", "blue"]], [2, ["green", "yellow"]]])

    def test_simple5(self):
        source = io.StringIO("1 2 3 4")
        self.assertEqual(format_input("2 * [ int[2] ]", source), [[[1, 2]], [[3, 4]]])

    def test_simple6(self):
        source = io.StringIO("2 10 20")
        self.assertEqual(format_input("int * [ int ]", source), [2, [10], [20]])

    def test_simple7(self):
        source = io.StringIO("2 hello world")
        self.assertEqual(format_input("N * [ str ]", source), [["hello"], ["world"]])

    def test_simple8(self):
        source = io.StringIO("3 one 1 two 2 three 3")
        self.assertEqual(format_input("int * [ str int ]", source), [3, ["one", 1], ["two", 2], ["three", 3]])

    def test_simple9(self):
        source = io.StringIO("3 red blue green")
        self.assertEqual(format_input("N * [ str ]", source), [["red"], ["blue"], ["green"]])

    def test_simple10(self):
        source = io.StringIO("2 10 20 30 40")
        self.assertEqual(format_input("int * [ int[2] ]", source), [2, [[10, 20]], [[30, 40]]])

    def test_simple11(self):
        source = io.StringIO("2 3 4")
        self.assertEqual(format_input("1*[n:int] n*[int]", source), [[2], [3], [4]])

    def test_shrink1(self):
        source = io.StringIO("2 10 20")
        self.assertEqual(format_input("int * [ int ]", source, shrink_output_in_times_group=True), [2, 10, 20])

    def test_shrink2(self):
        source = io.StringIO("2 hello world")
        self.assertEqual(format_input("N * [ str ]", source, shrink_output_in_times_group=True), ["hello", "world"])

    def test_shrink3(self):
        source = io.StringIO("2 10 red 20 blue")
        self.assertEqual(format_input("int * [ int str ]", source, shrink_output_in_times_group=True), [2, [10, "red"], [20, "blue"]])

    def test_newline1(self):
        source = io.StringIO("1\napple\n2\nbanana")
        self.assertEqual(format_input("2 * [ int ; str ]", source), [[1, "apple"], [2, "banana"]])

    def test_newline2(self):
        source = io.StringIO("2\n1\napple\n2\nbanana")
        self.assertEqual(format_input("int * [ int ; str ]", source), [2, [1, "apple"], [2, "banana"]])

    def test_newline3(self):
        source = io.StringIO("2\napple\n1\nbanana\n2")
        self.assertEqual(format_input("N * [ str ; int ]", source), [["apple", 1], ["banana", 2]])

    def test_newline4(self):
        source = io.StringIO("2\nalpha\n1\nbeta\n2")
        self.assertEqual(format_input("int * [ str ; int ]", source), [2, ["alpha", 1], ["beta", 2]])

    def test_newline5(self):
        source = io.StringIO("3\nred\nblue\ngreen")
        self.assertEqual(format_input("N * [ str ]", source), [["red"], ["blue"], ["green"]])

    def test_newline6(self):
        source = io.StringIO("3 one two three\nfour five six\nseven eight nine")
        self.assertEqual(format_input("int * [ str str ; ]", source), [3, ["one", "two"], ["four", "five"], ["seven", "eight"]])

    def test_var1(self):
        source = io.StringIO("2\n10 20")
        self.assertEqual(format_input("n:int ; n * [ int ]", source), [2, [10], [20]])

    def test_var2(self):
        source = io.StringIO("2\n1\napple\n2\nbanana")
        self.assertEqual(format_input("n:int ; n * [ int ; str ]", source), [2, [1, "apple"], [2, "banana"]])

    def test_nested1(self):
        source = io.StringIO("2\n2\n10\n11\n1\n20")
        self.assertEqual(format_input("int * [ int * [ int ] ]", source), [2, [2, [10], [11]], [1, [20]]])

    def test_nested2(self):
        source = io.StringIO("2\n2\n10\n11\n1\n20")
        self.assertEqual(format_input("int * [ N * [ int ] ]", source), [2, [[10], [11]], [[20]]])

    def test_nested3(self):
        source = io.StringIO("2\n10\n11\n20\n21")
        self.assertEqual(format_input("n:int ; 2 * [ n * [ int ] ]", source), [2, [[10], [11]], [[20], [21]]])


if __name__ == "__main__":
    unittest.main()
