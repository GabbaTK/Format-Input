# Tests

This directory contains the `unittest` suite for `format_input`. Tests use
in-memory text streams to check parsed values, input layouts, and edge cases.
The files are grouped by feature, with mixed-format tests covering combinations
of those features.

Run the full suite from the repository root:

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## Test-file history and organization

The `test_a` through `test_d` files were written before named variables were
available. Once named variables were added, `test_e_named_dtype.py` was added
to cover named as well as unnamed results.

Going forward, each new test file should include both unnamed-variable and
named-variable cases where the feature supports them, keeping the two forms
together in the same file.

Current file groups:

- `test_a_basic_dtype.py`: scalar `int`, `float`, and `str` values.
- `test_b_basic_dtype_list.py`: lists of basic types.
- `test_c_basic_dtype_list_len.py`: fixed-length lists.
- `test_d_basic_dtype_greedy.py`: greedy string parsing.
- `test_e_named_dtype.py`: named and unnamed values, lists, and mixed formats.
- `test_f_extra.py`: the `?` operator, including remaining input after prior values and named/unnamed results.
- `test_g_groups.py`: bracket groups, nested groups, and groups spanning multiple input lines.
- `test_h_times_group.py`: repeated groups using fixed or input-derived counts, nested groups, and line-separated fields.
- `test_i_discard.py`: the `_` operator, which consumes one input token without adding it to the output, including in named-variable mode.
- `test_mix_abcd.py`: combinations of scalar, list, fixed-length, and greedy formats.
- `test_000_edgecase.py`: errors and edge cases such as missing input, invalid conversions, and line endings.
- `test_111_bug_hunting.py`: testing if bugs exist in the code. Edgecase tries weird inputs, bug tries looking at source and finding them.