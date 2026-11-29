import io
import unittest

from format_input import format_input


class TestCBasicDtypeList(unittest.TestCase):
    def test_int(self):
        source = io.StringIO("42 69 80085")
        self.assertEqual(format_input("int[2]", source), [[42, 69]])

    def test_int1(self):
        source = io.StringIO("-7 12")
        self.assertEqual(format_input("int[1]", source), [[-7]])

    def test_int2(self):
        source = io.StringIO("1 2 3 4")
        self.assertEqual(format_input("int[3]", source), [[1, 2, 3]])

    def test_int3(self):
        source = io.StringIO("1 2 3 4")
        self.assertEqual(format_input("int[2] int[2]", source), [[1, 2], [3, 4]])

    def test_float(self):
        source = io.StringIO("3.141 5.926 5.358")
        self.assertEqual(format_input("float[2]", source), [[3.141, 5.926]])

    def test_float1(self):
        source = io.StringIO("-0.5 2.5")
        self.assertEqual(format_input("float[1]", source), [[-0.5]])

    def test_float2(self):
        source = io.StringIO("1e-2 2.5 3E1 40")
        self.assertEqual(format_input("float[3]", source), [[0.01, 2.5, 30.0]])

    def test_str(self):
        source = io.StringIO("Hello, World!")
        self.assertEqual(format_input("str[1]", source), [["Hello,"]])

    def test_str1(self):
        source = io.StringIO("Hello, World! Extra")
        self.assertEqual(format_input("str[2]", source), [["Hello,", "World!"]])

    def test_mix(self):
        source = io.StringIO("10 20\n1.5 2.5\nred blue")
        self.assertEqual(format_input("int[2] ; float[2] ; str[2]", source), [[10, 20], [1.5, 2.5], ["red", "blue"]])

    def test_mix1(self):
        source = io.StringIO("1 2 1.5 2.5")
        self.assertEqual(format_input("int[2] float[2]", source), [[1, 2], [1.5, 2.5]])

    def test_mix2(self):
        source = io.StringIO("red blue 3 4")
        self.assertEqual(format_input("str[2] int[2]", source), [["red", "blue"], [3, 4]])

    def test_mix3(self):
        source = io.StringIO("1.25 2.5 hello world")
        self.assertEqual(format_input("float[2] str[2]", source), [[1.25, 2.5], ["hello", "world"]])

    def test_mix4(self):
        source = io.StringIO("5 6\n7.5 8.5")
        self.assertEqual(format_input("int[2] ; float[2]", source), [[5, 6], [7.5, 8.5]])

    def test_mix5(self):
        source = io.StringIO("north south\neast west")
        self.assertEqual(format_input("str[2] ; str[2]", source), [["north", "south"], ["east", "west"]])

    def test_mix6(self):
        source = io.StringIO("1.5 2.5\n3 4")
        self.assertEqual(format_input("float[2] ; int[2]", source), [[1.5, 2.5], [3, 4]])

    def test_mix7(self):
        source = io.StringIO("1 2 3.5 4.5 alpha beta")
        self.assertEqual(format_input("int[2] float[2] str[2]", source), [[1, 2], [3.5, 4.5], ["alpha", "beta"]])

    def test_mix8(self):
        source = io.StringIO("alpha beta 1 2 3.5 4.5")
        self.assertEqual(format_input("str[2] int[2] float[2]", source), [["alpha", "beta"], [1, 2], [3.5, 4.5]])

    def test_mix9(self):
        source = io.StringIO("1 2\nred blue\n3.5 4.5")
        self.assertEqual(format_input("int[2] ; str[2] ; float[2]", source), [[1, 2], ["red", "blue"], [3.5, 4.5]])

    def test_mix10(self):
        source = io.StringIO("3.5 4.5\n5 6\none two")
        self.assertEqual(format_input("float[2] ; int[2] ; str[2]", source), [[3.5, 4.5], [5, 6], ["one", "two"]])

    def test_mix11(self):
        source = io.StringIO("1 2 3.5 4.5\nx y 9 10")
        self.assertEqual(format_input("int[2] float[2] ; str[2] int[2]", source), [[1, 2], [3.5, 4.5], ["x", "y"], [9, 10]])

    def test_mix12(self):
        source = io.StringIO("a b 1.5 2.5\n3 4 c d")
        self.assertEqual(format_input("str[2] float[2] ; int[2] str[2]", source), [["a", "b"], [1.5, 2.5], [3, 4], ["c", "d"]])


if __name__ == "__main__":
    unittest.main()
