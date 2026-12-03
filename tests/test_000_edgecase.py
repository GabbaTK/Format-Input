import io
import unittest

from format_input import format_input


class Test000Edgecase(unittest.TestCase):
    def test1(self):
        source = io.StringIO("")
        with self.assertRaises(EOFError):
            format_input("int ; float[] ; int", source)

    def test2(self):
        source = io.StringIO("")
        with self.assertRaises(EOFError):
            format_input("int", source)

    def test3(self):
        source = io.StringIO("42")
        with self.assertRaises(IndexError):
            format_input("int int", source)

    def test4(self):
        source = io.StringIO("\n\n")
        with self.assertRaises(EOFError):
            format_input("int ; float ; str", source)

    def test5(self):
        source = io.StringIO("not-an-int not-a-float")
        self.assertEqual(format_input("int float", source), [None, None])

    def test6(self):
        source = io.StringIO("nan inf -inf")
        self.assertEqual(format_input("float float float", source), [None, None, None])

    def test7(self):
        source = io.StringIO("1 2 word 3")
        self.assertEqual(format_input("int[4] str[2]", source), [[1, 2], ["word"]])

    def test8(self):
        source = io.StringIO("42\n")
        self.assertEqual(format_input("str* int", source), ["", 42])

    def test9(self):
        source = io.StringIO("7")
        self.assertEqual(format_input("tail:str* count:int", source, named_variables=True), {"tail": "", "count": 7})

    def test10(self):
        source = io.StringIO("12 13.5")
        with self.assertRaises(TypeError):
            format_input("n:int float", source, named_variables=True)

    def test11(self):
        source = io.StringIO("1 unused tokens")
        self.assertEqual(format_input("int", source), [1])

    def test12(self):
        source = io.StringIO("10 20\r\nred blue\r\n")
        self.assertEqual(format_input("int[2] ; str[2]", source), [[10, 20], ["red", "blue"]])

    def test13(self):
        source = io.StringIO("42")
        self.assertEqual(format_input("int ?", source), [42, ""])

    def test14(self):
        source = io.StringIO("\n")
        self.assertEqual(format_input("?", source), [""])

    def test15(self):
        source = io.StringIO("42 left  extra ")
        self.assertEqual(format_input("int ?", source), [42, "left  extra "])

    def test16(self):
        source = io.StringIO("42")
        self.assertEqual(format_input("count:int extra:?", source, named_variables=True), {"count": 42, "extra": ""})

    def test17(self):
        source = io.StringIO("")
        with self.assertRaises(EOFError):
            format_input("[int]", source)

    def test18(self):
        source = io.StringIO("42")
        with self.assertRaises(IndexError):
            format_input("[int int]", source)

    def test19(self):
        source = io.StringIO("not-an-int")
        self.assertEqual(format_input("[int]", source), [[None]])

    def test20(self):
        source = io.StringIO("nan")
        self.assertEqual(format_input("[float]", source), [[None]])

    def test21(self):
        source = io.StringIO("1 2")
        self.assertEqual(format_input("[int[3]]", source), [[[1, 2]]])

    def test22(self):
        source = io.StringIO("1 word 2")
        self.assertEqual(format_input("[int[]]", source), [[[1]]])

    def test23(self):
        source = io.StringIO("42 extra tokens")
        self.assertEqual(format_input("[int]", source), [[42]])

    def test24(self):
        source = io.StringIO("\n")
        self.assertEqual(format_input("[str]", source), [[""]])

    def test25(self):
        source = io.StringIO("42\r\nhello\r\n")
        self.assertEqual(format_input("[int ; str]", source), [[42, "hello"]])

    def test26(self):
        source = io.StringIO("42")
        with self.assertRaises(TypeError):
            format_input("[int]", source, named_variables=True)

    def test27(self):
        source = io.StringIO("42")
        with self.assertRaises(TypeError):
            format_input("[count:int]", source, named_variables=True)

    def test28(self):
        source = io.StringIO("42")
        with self.assertRaises(EOFError):
            format_input("N*[int]", source)


if __name__ == "__main__":
    unittest.main()
