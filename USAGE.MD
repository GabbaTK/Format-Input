# Usage

Import `format_input` and pass a format specification together with an optional
text stream:

```python
from io import StringIO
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
source = StringIO("42 bonus words")
format_input("count:int extra:?", source, named_variables=True)
# {"count": 42, "extra": "bonus words"}
```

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
