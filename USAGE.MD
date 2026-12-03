# Usage

Import `format_input` and pass a format specification together with an optional
text stream:

```python
from io import StringIO # Optional, if using text stream instead of standard input
from format_input import format_input
```

If `stream` is omitted, `format_input` reads from standard input.

## Integer values

Use `int` to read and convert one integer token.

```python
source = StringIO("42")
format_input("int", source)
# [42]
```

## Floating-point values

Use `float` to read and convert one floating-point token.

```python
source = StringIO("3.141")
format_input("float", source)
# [3.141]
```

## String values

Use `str` to read one token as a string.

```python
source = StringIO("Python")
format_input("str", source)
# ["Python"]
```

## Groups

Wrap a format in `[...]` to collect its parsed values into one nested list.
Groups can contain multiple types and can be nested. A semicolon inside a group
reads the next part of the group from the next physical input line.

```python
source = StringIO("42 hello\n3.5")
format_input("[int str ; float]", source)
# [[42, "hello", 3.5]]
```

If a group reads only one input line (no `;`) and leaves tokens unread, those
tokens are passed to the next part of the format or the next iteration of a
repeated group; they are not cleared automatically. To discard trailing tokens,
put a `;` at the end of the group, for example `[int ;]`. This applies to
nested and repeated groups too.

Grouping brackets are distinct from list-type brackets: `[int str]` groups two
values, while `int[2]` reads a fixed-length list of two integers and `int[]`
reads consecutive integers.
Groups can also be named via `name:[ ... ]`

## Repeated groups

Use `count * [ ... ]` to repeat a group. The count can be a fixed integer, read
from input with `int` or `N`, or taken from a previously named integer value.

```python
source = StringIO("10 20 30")
format_input("3 * [int]", source)
# [[10], [20], [30]]

source = StringIO("3 10 20 30")
format_input("int * [int]", source)
# [3, [10], [20], [30]]

source = StringIO("3 10 20 30")
format_input("N * [int]", source)
# [[10], [20], [30]]

source = StringIO("3\n10 20 30")
format_input("count:int ; count * [int]", source)
# [3, [10], [20], [30]]
```

`int` reads the repetition count and includes it in the output; `N` reads and
discards it. A named integer can be reused as the count and remains in the
output. Repeated groups can be nested.

By default, each iteration is kept as a group. Set
`shrink_output_in_times_group=True` to flatten an iteration's result when it
contains exactly one value:

```python
source = StringIO("3 10 20 30")
format_input("int * [int]", source, shrink_output_in_times_group=True)
# [3, 10, 20, 30]
```

## Integer lists

Use `int[]` to read all consecutive integer tokens on the current line.

```python
source = StringIO("10 20 30")
format_input("int[]", source)
# [[10, 20, 30]]
```

## Floating-point lists

Use `float[]` to read all consecutive floating-point tokens on the current line.

```python
source = StringIO("-1.25 0.5 2.75")
format_input("float[]", source)
# [[-1.25, 0.5, 2.75]]
```

## String lists

Use `str[]` to read all consecutive string tokens on the current line.

```python
source = StringIO("red green blue")
format_input("str[]", source)
# [["red", "green", "blue"]]
```

## Fixed-length lists

Add a positive integer in brackets to read exactly that many tokens of the
selected type.

```python
source = StringIO("1 2 3 4")
format_input("int[2]", source)
# [[1, 2]]
```

The fixed-length syntax can be used with `float[N]` and `str[N]` as well.

## Greedy strings

Use `str*` to consume the remaining string text on the current line.

```python
source = StringIO("alpha beta gamma")
format_input("str*", source)
# ["alpha beta gamma"]
```

## Remaining input

Use `?` to capture all remaining tokens on the current line as one string.
Unlike `str*`, it captures tokens regardless of their type.

```python
source = StringIO("42 bonus words")
format_input("int ?", source)
# [42, "bonus words"]
```

If there is no remaining input, `?` returns an empty string. It can also be
named with the `name:?` syntax:

```python
source = StringIO("42")
format_input("count:int extra:?", source)
# [42, ""]
```

## Discarding a token

Use `_` to consume and discard one token from the current input line. It adds
nothing to the output, so it can be used between values you want to keep:

```python
source = StringIO("Ada Ben 36")
format_input("str _ int", source)
# ["Ada", 36]
```

`_` is also allowed when `named_variables=True`; it does not need a name because
it produces no value.

## Named values

Prefix a type or list type with a variable name and a colon. Without
`named_variables=True`, named values are included in the same positional output
as unnamed values.

```python
source = StringIO("42")
format_input("answer:int", source)
# [42]
```

## Named variable dictionaries

Pass `named_variables=True` to return named values in a dictionary.

```python
source = StringIO("42")
format_input("answer:int", source, named_variables=True)
# {"answer": 42}
```

## Multiple lines

Separate format sections with `;` to read one physical input line for each
section.

```python
source = StringIO("100\n200\n300")
format_input("int ; int ; int", source)
# [100, 200, 300]
```

## Mixed example

```python
source = StringIO(
    "7 8\n"
    "red blue\n"
    "1.25 2.5"
)

format_input(
    "numbers:int[2] ; words:str[2] ; values:float[2]",
    source,
)
# [[7, 8], ["red", "blue"], [1.25, 2.5]]
```

---

## Exceptions

- **`ValueError`**: A repeated group's count is not an integer, or is negative. Counts read with `int` or `N` must contain an integer token; a named count must refer to an integer value. Repetition counts must be greater than or equal to zero.
- **`EOFError`**: A scalar `int` or `float` conversion encounters an empty token, such as when its input line is blank. The parser raises this rather than attempting to convert an empty string. Invalid, non-empty numeric tokens do not raise this exception; they produce `None`.
- **`IndexError`**: A scalar type (`int`, `float`, or `str`) tries to read a token after the current line's tokens have already been consumed. For example, `"int int"` with input `"42"` has no token for the second `int`. Numeric lists stop before non-matching tokens and may return fewer values than requested. `?` returns `""` when no tokens remain.
- **`KeyError`**: A repeated group uses a variable as its repetition count, but that variable has not been defined earlier in the format (or its name is misspelled). Define the integer first, for example `"count:int ; count * [int]"`.
- **`TypeError`**: `named_variables=True` is used with a format that includes an unnamed value. In dictionary mode, every parsed value must have a name.


## Clarifications

### What is a token?

A token is a piece of input separated by spaces. For example, the line
`42 hello` contains two tokens: `42` and `hello`. `int`, `float`, and `str`
each read one token; `str` reads it as text, even if it looks numeric.

### How is `str*` different from `?`?

`str*` reads consecutive string tokens and stops before a token that looks
numeric, so another type in the format can read that token. `?` consumes all
remaining input on the line as one string, including numeric-looking tokens.
If there is no input left, `?` returns `""`.

```python
source = StringIO("hello 42")
format_input("str* int", source)
# ["hello", 42]

source = StringIO("hello 42")
format_input("str* ?", source)
# ["hello", "42"]
```

### What happens to names when `named_variables=False`?

Names in the spec are only outputted when `named_variables=True`. By default,
the values are returned in a list in format order, just as if no names were
specified.

```python
source = StringIO("42")
format_input("answer:int", source)
# [42]
```

With `named_variables=True`, named values are returned in a dictionary. Every
value in the format must be named when using this option.
