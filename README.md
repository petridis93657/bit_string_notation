# bit_string_notation

Parses RFC 4648 bitstring literals such as `"11010"` into lists of integers, with an optional offset added to every value.

```python
from bit_string_notation import parse_bit_string, parse_bit_strings

parse_bit_string("11010")
# [1, 1, 0, 1, 0]

parse_bit_string("11010", offset=10)
# [11, 11, 10, 11, 10]

parse_bit_strings(["10", "01"], offset=5)
# [[6, 5], [5, 6]]
```

## Why this exists

RFC 4648 section 6 defines a bitstring as a sequence of `0` and `1` characters, but it says nothing about how to turn that sequence into useful values. Most code that needs this either re-implements a character loop or reaches for `int(text, 2)`, which loses the per-bit positions and silently accepts a leading `0b`.

This library keeps the per-bit positions and makes the offset explicit. The trade-off is strictness: any character other than `0` or `1` raises `BitStringError`, and a leading `0b` is rejected rather than stripped. That is deliberate. A caller who passes `"0b101"` has almost certainly confused a Python integer literal with an RFC 4648 bitstring, and quietly accepting it would hide the mistake until the bit positions were wrong much later.

The offset is a plain integer added to each bit value, not a bit-shift or a base. That means `parse_bit_string("10", offset=-1)` returns `[0, -1]`; negative values are allowed because the offset is just arithmetic.

## API

The package exports three names:

- `parse_bit_string(text, offset=0)` returns a `list[int]` with one entry per character in `text`.
- `parse_bit_strings(strings, offset=0)` returns a `list[list[int]]`, applying the same `offset` to each string. The offset is shared rather than advanced between strings.
- `BitStringError`, a subclass of `ValueError`, is raised for any character other than `0` or `1`.

Passing a non-string to `parse_bit_string` or a non-integer offset raises `TypeError`.

## Edge cases

An empty string is valid and produces an empty list. The error message for an invalid character includes the zero-based position, so `parse_bit_string("10x01")` reports `position 2`.
