import unittest

from app import process_command


class CommandParsingTests(unittest.TestCase):
    def test_addition_with_plus_word(self):
        self.assertEqual(process_command("12 plus 8"), "Total is: 20")

    def test_subtract_from_reverses_operands(self):
        self.assertEqual(process_command("subtract 5 from 12"), "Result is: 7")

    def test_multiplication_with_times_word(self):
        self.assertEqual(process_command("6 times 7"), "Product is: 42")

    def test_natural_division_phrasings(self):
        cases = (
            ("divide 20 by 4", "Result is: 5"),
            ("20 divided by 4", "Result is: 5"),
            ("20 over 4", "Result is: 5"),
            ("divide 5.5 by 2.2", "Result is: 2.5"),
        )
        for command, expected in cases:
            with self.subTest(command=command):
                self.assertEqual(process_command(command), expected)

    def test_existing_basic_commands_still_work(self):
        self.assertEqual(process_command("add 12 and 8"), "Total is: 20")
        self.assertEqual(process_command("12 minus 5"), "Result is: 7")
        self.assertEqual(process_command("multiply 6 and 7"), "Product is: 42")


if __name__ == "__main__":
    unittest.main()
