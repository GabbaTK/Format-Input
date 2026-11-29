import io
import unittest

from format_input import format_input


class TestMixABCD(unittest.TestCase):
    def test_mix1(self):
        source = io.StringIO(
            "opening words for greedy input\n"
            "1.25 2.5 3.75 4.5 5.25 6 7\n"
            "10 11 middle words 12\n"
            "one two three four five 0.1 0.2 0.3\n"
            "99\n"
            "more greedy words here\n"
            "last scalar ending words\n"
            "final ending words"
        )
        spec = (
            "str* ; float float float[3] int[2] ; "
            "int[2] str* int ; str[5] float[3] ; "
            "int ; str* ; str ; str[3]"
        )
        expected = [
            "opening words for greedy input",
            1.25,
            2.5,
            [3.75, 4.5, 5.25],
            [6, 7],
            [10, 11],
            "middle words",
            12,
            ["one", "two", "three", "four", "five"],
            [0.1, 0.2, 0.3],
            99,
            "more greedy words here",
            "last",
            ["final", "ending", "words"],
        ]
        self.assertEqual(format_input(spec, source), expected)

    def test_mix2(self):
        source = io.StringIO(
            "2 4 6 8 10\n"
            "1e-2 2.5E1 -3.75 4.125 stop 42\n"
            "alpha beta gamma 100 200\n"
            "301 302 303 5.5 6.5 7.5\n"
            "tail words before 8"
        )
        spec = (
            "int[] ; float[4] str int ; "
            "str[3] int[2] ; int[3] float[] ; str* int"
        )
        expected = [
            [2, 4, 6, 8, 10],
            [0.01, 25.0, -3.75, 4.125],
            "stop",
            42,
            ["alpha", "beta", "gamma"],
            [100, 200],
            [301, 302, 303],
            [5.5, 6.5, 7.5],
            "tail words before",
            8,
        ]
        self.assertEqual(format_input(spec, source), expected)

    def test_mix3(self):
        source = io.StringIO(
            "discard these words 11 12.5\n"
            "13 14 15 16 17\n"
            "red green blue 0.5 1.5\n"
            "2.5 3.5 4.5 21 22\n"
            "final row text 23 24 25"
        )
        spec = (
            "str* int float ; int[2] int[3] ; "
            "str[3] float[2] ; float[3] int[2] ; "
            "str* int[3]"
        )
        expected = [
            "discard these words",
            11,
            12.5,
            [13, 14],
            [15, 16, 17],
            ["red", "green", "blue"],
            [0.5, 1.5],
            [2.5, 3.5, 4.5],
            [21, 22],
            "final row text",
            [23, 24, 25],
        ]
        self.assertEqual(format_input(spec, source), expected)

    def test_mix4(self):
        source = io.StringIO(
            "1.5 2.5 3.5 words between 7 8\n"
            "first second third fourth fifth 9.5 10.5\n"
            "11 12.25 13 14.25 15 16\n"
            "left right 17 18 19.5 20.5 21.5 22.5\n"
            "last line has several words 23"
        )
        spec = (
            "float[3] str* int[2] ; str[5] float[2] ; "
            "int float int float int[2] ; "
            "str[2] int[2] float[4] ; str* int"
        )
        expected = [
            [1.5, 2.5, 3.5],
            "words between",
            [7, 8],
            ["first", "second", "third", "fourth", "fifth"],
            [9.5, 10.5],
            11,
            12.25,
            13,
            14.25,
            [15, 16],
            ["left", "right"],
            [17, 18],
            [19.5, 20.5, 21.5, 22.5],
            "last line has several words",
            23,
        ]
        self.assertEqual(format_input(spec, source), expected)

    def test_mix5(self):
        source = io.StringIO(
            "north south east west 31 32\n"
            "33 34.5 35 36 37 38 39.5 40.5\n"
            "41.5 42.5 43.5 note after floats\n"
            "red orange yellow green blue 44 45 46\n"
            "47 48 49 words at the end"
        )
        spec = (
            "str[4] int[2] ; int float int[3] float[2] ; "
            "float[3] str* ; str[5] int[3] ; "
            "int[3] str*"
        )
        expected = [
            ["north", "south", "east", "west"],
            [31, 32],
            33,
            34.5,
            [35, 36, 37],
            [38.0, 39.5],
            [41.5, 42.5, 43.5],
            "note after floats",
            ["red", "orange", "yellow", "green", "blue"],
            [44, 45, 46],
            [47, 48, 49],
            "words at the end",
        ]
        self.assertEqual(format_input(spec, source), expected)


if __name__ == "__main__":
    unittest.main()
