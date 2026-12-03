import io
import unittest

from format_input import format_input


class TestABasicDtype(unittest.TestCase):
    def test_discard(self):
        source = io.StringIO("ignored 42")
        self.assertEqual(format_input("_ int", source), [42])

    def test_discard_named_variables(self):
        source = io.StringIO("ignored 42")
        self.assertEqual(format_input("_ kept:int", source, named_variables=True), {"kept": 42})

    def test_single_int(self):
        source = io.StringIO("42")
        self.assertEqual(format_input("int", source), [42])

    def test_single_int1(self):
        source = io.StringIO("-17")
        self.assertEqual(format_input("int", source), [-17])

    def test_single_int2(self):
        source = io.StringIO("0")
        self.assertEqual(format_input("int", source), [0])

    def test_single_str(self):
        source = io.StringIO("Hello")
        self.assertEqual(format_input("str", source), ["Hello"])

    def test_single_str1(self):
        source = io.StringIO("D y n")
        self.assertEqual(format_input("str", source), ["D"])

    def test_single_str2(self):
        source = io.StringIO("Python")
        self.assertEqual(format_input("str", source), ["Python"])

    def test_single_float(self):
        source = io.StringIO("3.141")
        self.assertEqual(format_input("float", source), [3.141])

    def test_single_float1(self):
        source = io.StringIO("-0.25")
        self.assertEqual(format_input("float", source), [-0.25])

    def test_single_float2(self):
        source = io.StringIO("1e3")
        self.assertEqual(format_input("float", source), [1000.0])

    def test_multiline_int(self):
        source = io.StringIO("420\n69\n80085")
        self.assertEqual(format_input("int ; int ; int", source), [420, 69, 80085])

    def test_multiline_int1(self):
        source = io.StringIO("-5\n12\n999")
        self.assertEqual(format_input("int ; int ; int", source), [-5, 12, 999])

    def test_multiline_int2(self):
        source = io.StringIO("7\n0\n-100")
        self.assertEqual(format_input("int;int;int", source), [7, 0, -100])

    def test_multiline_int3(self):
        source = io.StringIO("123\n4\n465456654645")
        self.assertEqual(format_input("int ;int; int", source), [123, 4, 465456654645])

    def test_multiline_int4(self):
        source = io.StringIO("8\n16\n32")
        self.assertEqual(format_input("int ; int ;int", source), [8, 16, 32])

    def test_multiline_int5(self):
        source = io.StringIO("1001\n2002\n3003")
        self.assertEqual(format_input("int; int; int", source), [1001, 2002, 3003])

    def test_multiline_str(self):
        source = io.StringIO("Hello\nWorld\nTest")
        self.assertEqual(format_input("str ; str ; str", source), ["Hello", "World", "Test"])

    def test_multiline_str1(self):
        source = io.StringIO("Left\nMiddle\nRight")
        self.assertEqual(format_input("str ; str ; str", source), ["Left", "Middle", "Right"])

    def test_multiline_str2(self):
        source = io.StringIO("Red\nGreen\nBlue")
        self.assertEqual(format_input("str;str;str", source), ["Red", "Green", "Blue"])

    def test_multiline_str3(self):
        source = io.StringIO("Alpha\nBeta\nGamma")
        self.assertEqual(format_input("str ;str; str", source), ["Alpha", "Beta", "Gamma"])

    def test_multiline_str4(self):
        source = io.StringIO("One\nTwo\nThree")
        self.assertEqual(format_input("str ; str;str", source), ["One", "Two", "Three"])

    def test_multiline_str5(self):
        source = io.StringIO("North\nSouth\nWest")
        self.assertEqual(format_input("str; str ; str", source), ["North", "South", "West"])

    def test_multiline_float(self):
        source = io.StringIO("1.5\n2.25\n3.75")
        self.assertEqual(format_input("float ; float ; float", source), [1.5, 2.25, 3.75])

    def test_multiline_float1(self):
        source = io.StringIO("-1.5\n0.0\n2.75")
        self.assertEqual(format_input("float ; float ; float", source), [-1.5, 0.0, 2.75])

    def test_multiline_float2(self):
        source = io.StringIO("4.25\n5.5\n6.75")
        self.assertEqual(format_input("float;float;float", source), [4.25, 5.5, 6.75])

    def test_multiline_float3(self):
        source = io.StringIO("10.1\n20.2\n30.3")
        self.assertEqual(format_input("float ;float; float", source), [10.1, 20.2, 30.3])

    def test_multiline_float4(self):
        source = io.StringIO("0.01\n0.02\n0.03")
        self.assertEqual(format_input("float ; float;float", source), [0.01, 0.02, 0.03])

    def test_multiline_float5(self):
        source = io.StringIO("100.5\n200.5\n300.5")
        self.assertEqual(format_input("float; float ; float", source), [100.5, 200.5, 300.5])

    def test_singleline_int(self):
        source = io.StringIO("1 2 3")
        self.assertEqual(format_input("int int int", source), [1, 2, 3])

    def test_singleline_int1(self):
        source = io.StringIO("-1 0 1")
        self.assertEqual(format_input("int int int", source), [-1, 0, 1])

    def test_singleline_int2(self):
        source = io.StringIO("10 20 30")
        self.assertEqual(format_input("int int int", source), [10, 20, 30])

    def test_singleline_str(self):
        source = io.StringIO("Hello World Test")
        self.assertEqual(format_input("str str str", source), ["Hello", "World", "Test"])

    def test_singleline_str1(self):
        source = io.StringIO("Cat Dog Bird")
        self.assertEqual(format_input("str str str", source), ["Cat", "Dog", "Bird"])

    def test_singleline_str2(self):
        source = io.StringIO("Rock Paper Scissors")
        self.assertEqual(format_input("str str str", source), ["Rock", "Paper", "Scissors"])

    def test_singleline_float(self):
        source = io.StringIO("1.1 2.2 3.3")
        self.assertEqual(format_input("float float float", source), [1.1, 2.2, 3.3])

    def test_singleline_float1(self):
        source = io.StringIO("-2.5 0.5 7.75")
        self.assertEqual(format_input("float float float", source), [-2.5, 0.5, 7.75])

    def test_singleline_float2(self):
        source = io.StringIO("10.25 20.5 30.75")
        self.assertEqual(format_input("float float float", source), [10.25, 20.5, 30.75])

    def test_misc(self):
        source = io.StringIO("Hi\n\nHello")
        self.assertEqual(format_input("str ; str ; str", source), ["Hi", "", "Hello"])

    def test_misc1(self):
        source = io.StringIO("3\n\n7")
        with self.assertRaises(EOFError):
            format_input("int ; int ; int", source)


if __name__ == "__main__":
    unittest.main()
