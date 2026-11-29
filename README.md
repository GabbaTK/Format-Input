# Format Input

`Format Input` is a small Python library for parsing console or text-stream input
according to a compact format specification. Instead of repeatedly calling
`input()`, splitting strings, and converting values by hand, describe the shape
of each input line once and receive typed Python values.

It is useful for:

- Competitive programming problems with predictable, line-based input.
- Command-line tools that read structured text.
- Small scripts that need to convert input into integers, floats, and strings.
- Situations where input may contain a mixture of scalar values, lists, and
  values followed by free-form text.

## Requirements

- Python 3.10 or newer
- No third-party dependencies

## Installation

Clone the repository and import `format_input.py` from the project directory:

```bash
git clone https://github.com/GabbaTK/Format-Input.git
cd Format-Input
```

## License

This project is available under the [MIT License](./LICENSE).