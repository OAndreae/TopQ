"""
Unit tests for run-length encoding solution.

This test suite provides comprehensive coverage of the run-length encoding
function, including edge cases, normal cases, and error handling.
"""

import unittest
from solution import run_length_encode, run_length_encode_optimized


class TestRunLengthEncode(unittest.TestCase):
    """Test cases for the run-length encoding function."""

    def test_basic_example(self):
        """Test the primary example from the problem statement."""
        self.assertEqual(
            run_length_encode("aaabbbbbccccdaa"),
            "a3b5c4d1a2"
        )

    def test_all_same_character(self):
        """Test string with all identical characters."""
        self.assertEqual(run_length_encode("aaaaa"), "a5")
        self.assertEqual(run_length_encode("bbbbb"), "b5")

    def test_alternating_characters(self):
        """Test string with no consecutive repeating characters."""
        self.assertEqual(run_length_encode("abcdef"), "a1b1c1d1e1f1")
        self.assertEqual(run_length_encode("xyz"), "x1y1z1")

    def test_pairs(self):
        """Test string with pairs of characters."""
        self.assertEqual(run_length_encode("aabbcc"), "a2b2c2")

    def test_single_character(self):
        """Test string with a single character."""
        self.assertEqual(run_length_encode("a"), "a1")
        self.assertEqual(run_length_encode("z"), "z1")

    def test_empty_string(self):
        """Test empty string edge case."""
        self.assertEqual(run_length_encode(""), "")

    def test_mixed_lengths(self):
        """Test string with varying run lengths."""
        self.assertEqual(run_length_encode("aaaabbbbbbcccddddd"), "a4b6c3d5")

    def test_long_sequence(self):
        """Test with very long sequences of same character."""
        input_str = "a" * 100 + "b" * 50 + "c" * 25
        expected = "a100b50c25"
        self.assertEqual(run_length_encode(input_str), expected)

    def test_special_characters(self):
        """Test string with special characters."""
        self.assertEqual(run_length_encode("!!!???"), "!3?3")
        self.assertEqual(run_length_encode("   "), " 3")

    def test_digits(self):
        """Test string with numeric digits."""
        self.assertEqual(run_length_encode("111222333"), "132333")

    def test_whitespace(self):
        """Test string with whitespace characters."""
        self.assertEqual(run_length_encode("aa  bb"), "a2 2b2")

    def test_case_sensitivity(self):
        """Test that encoding is case-sensitive."""
        self.assertEqual(run_length_encode("AAAaaa"), "A3a3")
        self.assertEqual(run_length_encode("aAaA"), "a1A1a1A1")

    def test_type_error(self):
        """Test that function raises TypeError for non-string input."""
        with self.assertRaises(TypeError):
            run_length_encode(123)

        with self.assertRaises(TypeError):
            run_length_encode(None)

        with self.assertRaises(TypeError):
            run_length_encode(['a', 'b', 'c'])


class TestRunLengthEncodeOptimized(unittest.TestCase):
    """Test cases for the optimized run-length encoding function."""

    def test_equivalence_with_basic(self):
        """Test that optimized version produces same results as basic version."""
        test_cases = [
            "aaabbbbbccccdaa",
            "aabbcc",
            "a",
            "",
            "abc",
            "aaaabbbbbbcccddddd",
        ]

        for test_input in test_cases:
            with self.subTest(input=test_input):
                self.assertEqual(
                    run_length_encode(test_input),
                    run_length_encode_optimized(test_input)
                )


class TestPerformance(unittest.TestCase):
    """Performance-related tests."""

    def test_large_input(self):
        """Test performance with large input string."""
        # Create a large input with patterns
        large_input = ("a" * 1000 + "b" * 1000 + "c" * 1000) * 10
        result = run_length_encode(large_input)

        # Verify the result is correct
        self.assertEqual(result, "a1000b1000c1000" * 10)

    def test_worst_case_no_compression(self):
        """Test worst case where no compression occurs."""
        # Input with no consecutive repeating characters
        import string
        input_str = (string.ascii_lowercase + string.ascii_uppercase) * 5
        result = run_length_encode(input_str)

        # Each character should appear with '1'
        self.assertTrue(all(char.isdigit() or char.isalpha() for char in result))


def run_tests():
    """
    Run all tests and display results.
    """
    # Create a test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    # Add all test cases
    suite.addTests(loader.loadTestsFromTestCase(TestRunLengthEncode))
    suite.addTests(loader.loadTestsFromTestCase(TestRunLengthEncodeOptimized))
    suite.addTests(loader.loadTestsFromTestCase(TestPerformance))

    # Run tests with verbose output
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    return result


if __name__ == "__main__":
    run_tests()
