import io
import unittest

from format_input import format_input


class TestENamedDtype(unittest.TestCase):
    def test_single_int(self):
        source = io.StringIO("42")
        self.assertEqual(format_input("n:int", source), [42])

    def test_single_int_named(self):
        source = io.StringIO("42")
        self.assertEqual(format_input("n:int", source, named_variables=True), {"n": 42})

    def test_single_float(self):
        source = io.StringIO("3.141")
        self.assertEqual(format_input("f:float", source), [3.141])

    def test_single_float_named(self):
        source = io.StringIO("-0.25")
        self.assertEqual(format_input("f:float", source, named_variables=True), {"f": -0.25})

    def test_single_str(self):
        source = io.StringIO("Hello")
        self.assertEqual(format_input("s:str", source), ["Hello"])

    def test_single_str_named(self):
        source = io.StringIO("Python")
        self.assertEqual(format_input("s:str", source, named_variables=True), {"s": "Python"})

    def test_single_int_list(self):
        source = io.StringIO("42 43 44 45")
        self.assertEqual(format_input("hai:int[]", source), [[42, 43, 44, 45]])

    def test_single_int_list_named(self):
        source = io.StringIO("89 100 ")
        self.assertEqual(format_input("hai:int[]", source, named_variables=True), {"hai": [89, 100]})

    def test_single_float_list(self):
        source = io.StringIO("-1.25 0.5 2.75")
        self.assertEqual(format_input("values:float[]", source), [[-1.25, 0.5, 2.75]])

    def test_single_float_list_named(self):
        source = io.StringIO("1e3 2.5e-2 -3E+1")
        self.assertEqual(format_input("values:float[]", source, named_variables=True), {"values": [1000.0, 0.025, -30.0]})

    def test_single_str_list(self):
        source = io.StringIO("one two three four")
        self.assertEqual(format_input("words:str[]", source), [["one", "two", "three", "four"]])

    def test_single_str_list_named(self):
        source = io.StringIO("red green blue")
        self.assertEqual(format_input("words:str[]", source, named_variables=True), {"words": ["red", "green", "blue"]})

    def test_single_int_len_list(self):
        source = io.StringIO("1 2 3 4")
        self.assertEqual(format_input("numbers:int[2]", source), [[1, 2]])

    def test_single_int_len_list_named(self):
        source = io.StringIO("5 6 7")
        self.assertEqual(format_input("numbers:int[3]", source, named_variables=True), {"numbers": [5, 6, 7]})

    def test_single_float_len_list(self):
        source = io.StringIO("1.25 2.5 3.75")
        self.assertEqual(format_input("values:float[2]", source), [[1.25, 2.5]])

    def test_single_float_len_list_named(self):
        source = io.StringIO("-0.5 2.5 40")
        self.assertEqual(format_input("values:float[2]", source, named_variables=True), {"values": [-0.5, 2.5]})

    def test_single_str_len_list(self):
        source = io.StringIO("Hello World Extra")
        self.assertEqual(format_input("words:str[2]", source), [["Hello", "World"]])

    def test_single_str_len_list_named(self):
        source = io.StringIO("red green blue")
        self.assertEqual(format_input("words:str[1]", source, named_variables=True), {"words": ["red"]})

    def test_single_greedy(self):
        source = io.StringIO("alpha beta gamma")
        self.assertEqual(format_input("text:str*", source), ["alpha beta gamma"])

    def test_single_greedy_named(self):
        source = io.StringIO("red green blue")
        self.assertEqual(format_input("text:str*", source, named_variables=True), {"text": "red green blue"})

    def test_mix1(self):
        source = io.StringIO("42 3.25 Hello")
        self.assertEqual(format_input("n:int f:float s:str", source), [42, 3.25, "Hello"])

    def test_mix2(self):
        source = io.StringIO("42 3.25 Hello")
        self.assertEqual(format_input("n:int f:float s:str", source, named_variables=True), {"n": 42, "f": 3.25, "s": "Hello"})

    def test_mix3(self):
        source = io.StringIO("1 2 3.5 4.5 red blue")
        self.assertEqual(format_input("ints:int[2] floats:float[2] words:str[2]", source), [[1, 2], [3.5, 4.5], ["red", "blue"]])

    def test_mix4(self):
        source = io.StringIO("1 2 3.5 4.5 red blue")
        self.assertEqual(format_input("ints:int[2] floats:float[2] words:str[2]", source, named_variables=True), {"ints": [1, 2], "floats": [3.5, 4.5], "words": ["red", "blue"]})

    def test_mix5(self):
        source = io.StringIO("10 20 one two 1.5 2.5")
        self.assertEqual(format_input("values:int[] words:str[] floats:float[]", source), [[10, 20], ["one", "two"], [1.5, 2.5]])

    def test_mix6(self):
        source = io.StringIO("10 20 one two 1.5 2.5")
        self.assertEqual(format_input("values:int[] words:str[] floats:float[]", source, named_variables=True), {"values": [10, 20], "words": ["one", "two"], "floats": [1.5, 2.5]})

    def test_mix7(self):
        source = io.StringIO("alpha beta 42 3.75 gamma delta")
        self.assertEqual(format_input("prefix:str[2] count:int ratio:float suffix:str*", source), [["alpha", "beta"], 42, 3.75, "gamma delta"])

    def test_mix8(self):
        source = io.StringIO("alpha beta 42 3.75 gamma delta")
        self.assertEqual(format_input("prefix:str[2] count:int ratio:float suffix:str*", source, named_variables=True), {"prefix": ["alpha", "beta"], "count": 42, "ratio": 3.75, "suffix": "gamma delta"})

    def test_mix9(self):
        source = io.StringIO("7 8\nred blue\n1.25 2.5")
        self.assertEqual(format_input("numbers:int[2] ; words:str[2] ; values:float[2]", source), [[7, 8], ["red", "blue"], [1.25, 2.5]])

    def test_mix10(self):
        source = io.StringIO("7 8\nred blue\n1.25 2.5")
        self.assertEqual(format_input("numbers:int[2] ; words:str[2] ; values:float[2]", source, named_variables=True), {"numbers": [7, 8], "words": ["red", "blue"], "values": [1.25, 2.5]})


if __name__ == "__main__":
    unittest.main()
