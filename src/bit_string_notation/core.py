"""Core parser for RFC 4648 bitstring literals.

RFC 4648 section 6 defines a ``bitstring`` as a sequence of ``0`` and ``1``
characters.  This module converts such a sequence into the integer values of
the bits, optionally applying an offset so that the caller can treat the
result as a slice of a larger bit field.

The parser is deliberately strict: any character other than ``0`` or ``1``
raises :class:`BitStringError`.  A leading ``0b`` prefix is *not* accepted,
because RFC 4648 does not include one and silently stripping it would hide
input mistakes.
"""

from __future__ import annotations

from typing import Iterable, List


class BitStringError(ValueError):
    """Raised when a bit string contains a character other than ``0`` or ``1``."""


def parse_bit_string(text: str, offset: int = 0) -> List[int]:
    """Parse a single RFC 4648 bitstring into a list of integers.

    Parameters
    ----------
    text:
        A string of ``0`` and ``1`` characters.  Empty strings are allowed and
        produce an empty list.
    offset:
        Added to every returned value.  This lets a caller embed a bitstring at
        a non-zero position in a larger sequence without re-indexing.

    Returns
    -------
    list of int
        ``[int(bit) + offset for bit in text]``.

    Raises
    ------
    BitStringError
        If ``text`` contains any character other than ``0`` or ``1``.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a str")
    if not isinstance(offset, int):
        raise TypeError("offset must be an int")

    result: List[int] = []
    for index, char in enumerate(text):
        if char == "0":
            result.append(offset)
        elif char == "1":
            result.append(offset + 1)
        else:
            raise BitStringError(
                "invalid bit character {!r} at position {}".format(char, index)
            )
    return result


def parse_bit_strings(strings: Iterable[str], offset: int = 0) -> List[List[int]]:
    """Parse several bitstrings, applying the same ``offset`` to each.

    This is a convenience wrapper around :func:`parse_bit_string`.  The offset
    is shared rather than advanced between strings because the common use case
    is parsing independently-offset fields, not concatenating them.
    """
    if not isinstance(offset, int):
        raise TypeError("offset must be an int")
    return [parse_bit_string(s, offset) for s in strings]
