import unittest

from bit_string_notation import BitStringError, parse_bit_string, parse_bit_strings


class ParseBitStringTests(unittest.TestCase):
    def test_empty_string_returns_empty_list(self):
        self.assertEqual(parse_bit_string(""), [])

    def test_single_zero(self):
        self.assertEqual(parse_bit_string("0"), [0])

    def test_single_one(self):
        self.assertEqual(parse_bit_string("1"), [1])

    def test_rfc_example(self):
        self.assertEqual(parse_bit_string("11010"), [1, 1, 0, 1, 0])

    def test_offset_shifts_every_value(self):
        self.assertEqual(parse_bit_string("11010", offset=10), [11, 11, 10, 11, 10])

    def test_negative_offset(self):
        self.assertEqual(parse_bit_string("10", offset=-1), [0, -1])

    def test_invalid_character_raises(self):
        with self.assertRaises(BitStringError):
            parse_bit_string("10x01")

    def test_invalid_character_reports_position(self):
        try:
            parse_bit_string("10x01")
        except BitStringError as exc:
            self.assertIn("position 2", str(exc))
        else:
            self.fail("BitStringError not raised")

    def test_0b_prefix_is_rejected(self):
        with self.assertRaises(BitStringError):
            parse_bit_string("0b101")

    def test_non_string_raises_type_error(self):
        with self.assertRaises(TypeError):
            parse_bit_string(11010)  # type: ignore[arg-type]

    def test_non_integer_offset_raises_type_error(self):
        with self.assertRaises(TypeError):
            parse_bit_string("101", offset=1.5)  # type: ignore[arg-type]


class ParseBitStringsTests(unittest.TestCase):
    def test_multiple_strings_share_offset(self):
        self.assertEqual(
            parse_bit_strings(["10", "01"], offset=5),
            [[6, 5], [5, 6]],
        )

    def test_empty_iterable(self):
        self.assertEqual(parse_bit_strings([]), [])

    def test_invalid_string_in_iterable_raises(self):
        with self.assertRaises(BitStringError):
            parse_bit_strings(["10", "12"])

    def test_non_integer_offset_raises_type_error(self):
        with self.assertRaises(TypeError):
            parse_bit_strings(["10"], offset="5")  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
