import io
import unittest

from format_input import format_input


class TestBBasicDtypeList(unittest.TestCase):
    def test_int(self):
        source = io.StringIO("42 69 80085")
        self.assertEqual(format_input("int[]", source), [[42, 69, 80085]])

    def test_int1(self):
        source = io.StringIO("-4 0 12")
        self.assertEqual(format_input("int[]", source), [[-4, 0, 12]])

    def test_int2(self):
        source = io.StringIO("1 2 3\n4 5")
        self.assertEqual(format_input("int[] ; int[]", source), [[1, 2, 3], [4, 5]])

    def test_float(self):
        source = io.StringIO("3.141 5.926 5.358")
        self.assertEqual(format_input("float[]", source), [[3.141, 5.926, 5.358]])

    def test_float1(self):
        source = io.StringIO("-1.25 0.5 2.75")
        self.assertEqual(format_input("float[]", source), [[-1.25, 0.5, 2.75]])

    def test_float2(self):
        source = io.StringIO("1.1 2.2\n3.3 4.4 5.5")
        self.assertEqual(format_input("float[] ; float[]", source), [[1.1, 2.2], [3.3, 4.4, 5.5]])

    def test_float3(self):
        source = io.StringIO("1e3 2.5e-2 -3E+1")
        self.assertEqual(format_input("float[]", source), [[1000.0, 0.025, -30.0]])

    def test_float4(self):
        source = io.StringIO("4e-3 5E2\n6.25e1")
        self.assertEqual(format_input("float[] ; float[]", source), [[0.004, 500.0], [62.5]])

    def test_str(self):
        source = io.StringIO("Hello, World!")
        self.assertEqual(format_input("str[]", source), [["Hello,", "World!"]])

    def test_str1(self):
        source = io.StringIO("one two three four")
        self.assertEqual(format_input("str[]", source), [["one", "two", "three", "four"]])

    def test_str2(self):
        source = io.StringIO("red green\nblue yellow")
        self.assertEqual(format_input("str[] ; str[]", source), [["red", "green"], ["blue", "yellow"]])


if __name__ == "__main__":
    unittest.main()
