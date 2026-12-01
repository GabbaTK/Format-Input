import io
import unittest

from format_input import format_input


class TestGGroups(unittest.TestCase):
    def test_simple1(self):
        source = io.StringIO("Hello World")
        self.assertEqual(format_input("[ str str ]", source), [["Hello", "World"]])

    def test_simple2(self):
        source = io.StringIO("42")
        self.assertEqual(format_input("[int]", source), [[42]])

    def test_simple3(self):
        source = io.StringIO("3.14")
        self.assertEqual(format_input("[float]", source), [[3.14]])

    def test_simple4(self):
        source = io.StringIO("hello")
        self.assertEqual(format_input("[str]", source), [["hello"]])

    def test_simple5(self):
        source = io.StringIO("42 3.14 hello")
        self.assertEqual(format_input("[int float str]", source), [[42, 3.14, "hello"]])

    def test_simple6(self):
        source = io.StringIO("10 20")
        self.assertEqual(format_input("[int int]", source), [[10, 20]])

    def test_simple7(self):
        source = io.StringIO("1 2 3")
        self.assertEqual(format_input("[int[2]]", source), [[[1, 2]]])

    def test_simple8(self):
        source = io.StringIO("1.5 2.5")
        self.assertEqual(format_input("[float[2]]", source), [[[1.5, 2.5]]])

    def test_simple9(self):
        source = io.StringIO("red blue")
        self.assertEqual(format_input("[str[2]]", source), [[["red", "blue"]]])

    def test_simple10(self):
        source = io.StringIO("1 2 3")
        self.assertEqual(format_input("[int[]]", source), [[[1, 2, 3]]])

    def test_simple11(self):
        source = io.StringIO("1.25 2.5")
        self.assertEqual(format_input("[float[]]", source), [[[1.25, 2.5]]])

    def test_simple12(self):
        source = io.StringIO("1 2 1.5 2.5")
        self.assertEqual(format_input("[int[2] float[2]]", source), [[[1, 2], [1.5, 2.5]]])

    def test_simple13(self):
        source = io.StringIO("1 2 3.5 4.5")
        self.assertEqual(format_input("[int[] float[]]", source), [[[1, 2], [3.5, 4.5]]])

    def test_simple14(self):
        source = io.StringIO("hello 42")
        self.assertEqual(format_input("[hello:str* int]", source), [["hello", 42]])

    def test_simple15(self):
        source = io.StringIO("42 hello")
        self.assertEqual(format_input("[[int str]]", source), [[[42, "hello"]]])

    def test_newline1(self):
        source = io.StringIO("42\nhello")
        self.assertEqual(format_input("[int ; str]", source), [[42, "hello"]])

    def test_newline2(self):
        source = io.StringIO("1 2\n1.5 2.5")
        self.assertEqual(format_input("[int[2] ; float[2]]", source), [[[1, 2], [1.5, 2.5]]])

    def test_newline3(self):
        source = io.StringIO("hello\n42\n3.5")
        self.assertEqual(format_input("[str ; int ; float]", source), [["hello", 42, 3.5]])

    def test_newline4(self):
        source = io.StringIO("42 3.5\nhello world")
        self.assertEqual(format_input("[int float ; str str]", source), [[42, 3.5, "hello", "world"]])

    def test_newline5(self):
        source = io.StringIO("42 hello\nworld")
        self.assertEqual(format_input("[int [str ; str]]", source), [[42, ["hello", "world"]]])

    def test_mix1(self):
        source = io.StringIO("42 hello world")
        self.assertEqual(format_input("int [str str]", source), [42, ["hello", "world"]])

    def test_mix2(self):
        source = io.StringIO("3.5 10 20")
        self.assertEqual(format_input("float [int int]", source), [3.5, [10, 20]])

    def test_mix3(self):
        source = io.StringIO("alpha 1.25 42")
        self.assertEqual(format_input("str [float int]", source), ["alpha", [1.25, 42]])

    def test_mix4(self):
        source = io.StringIO("42 3.5 hello world")
        self.assertEqual(format_input("int float [str str]", source), [42, 3.5, ["hello", "world"]])

    def test_mix5(self):
        source = io.StringIO("1 2 3.5 hello")
        self.assertEqual(format_input("int[2] [float str]", source), [[1, 2], [3.5, "hello"]])

    def test_mix6(self):
        source = io.StringIO("note words 42 3.5")
        self.assertEqual(format_input("str* int [float]", source), ["note words", 42, [3.5]])

    def test_mix7(self):
        source = io.StringIO("42 hello extra words")
        self.assertEqual(format_input("int [str*]", source), [42, ["hello extra words"]])

    def test_mix8(self):
        source = io.StringIO("0.5 1 2 3")
        self.assertEqual(format_input("float [int[2]]", source), [0.5, [[1, 2]]])

    def test_mix9(self):
        source = io.StringIO("42 hello\n3.5")
        self.assertEqual(format_input("int [str ; float]", source), [42, ["hello", 3.5]])

    def test_mix10(self):
        source = io.StringIO("1 2 hello\n3.5")
        self.assertEqual(format_input("int [int [str ; float]]", source), [1, [2, ["hello", 3.5]]])

    def test_named1(self):
        source = io.StringIO("42")
        self.assertEqual(format_input("record:[count:int]", source, named_variables=True), {"record": {"count": 42}})

    def test_named2(self):
        source = io.StringIO("Ada 36")
        self.assertEqual(format_input("person:[name:str age:int]", source, named_variables=True), {"person": {"name": "Ada", "age": 36}})

    def test_named3(self):
        source = io.StringIO("3.5")
        self.assertEqual(format_input("measurement:[ratio:float]", source, named_variables=True), {"measurement": {"ratio": 3.5}})

    def test_named4(self):
        source = io.StringIO("1 2 3")
        self.assertEqual(format_input("record:[values:int[2]]", source, named_variables=True), {"record": {"values": [1, 2]}})

    def test_named5(self):
        source = io.StringIO("red blue")
        self.assertEqual(format_input("record:[colors:str[2]]", source, named_variables=True), {"record": {"colors": ["red", "blue"]}})

    def test_named6(self):
        source = io.StringIO("1.25 2.5")
        self.assertEqual(format_input("record:[values:float[]]", source, named_variables=True), {"record": {"values": [1.25, 2.5]}})

    def test_named7(self):
        source = io.StringIO("hello extra words")
        self.assertEqual(format_input("record:[text:str*]", source, named_variables=True), {"record": {"text": "hello extra words"}})

    def test_named8(self):
        source = io.StringIO("extra words")
        self.assertEqual(format_input("record:[extra:?]", source, named_variables=True), {"record": {"extra": "extra words"}})

    def test_named9(self):
        source = io.StringIO("Ada\n36")
        self.assertEqual(format_input("person:[name:str ; age:int]", source, named_variables=True), {"person": {"name": "Ada", "age": 36}})

    def test_named10(self):
        source = io.StringIO("profile 42 3.5")
        self.assertEqual(format_input("kind:str record:[count:int ratio:float]", source, named_variables=True), {"kind": "profile", "record": {"count": 42, "ratio": 3.5}})


if __name__ == "__main__":
    unittest.main()
