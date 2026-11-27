#!/usr/bin/python3
"""Unittest for max_integer([..])
"""
import unittest
max_integer = __import__('6-max_integer').max_integer

class TestMaxInteger(unittest.TestCase):
    """Tests for max_integer function."""

    def test_ordered(self):
        """Test ordered list."""
        self.assertEqual(max_integer([1, 2, 3, 4]), 4)

    def test_unordered(self):
        """Test unordered list."""
        self.assertEqual(max_integer([1, 3, 4, 2]), 4)

    def test_max_at_beginning(self):
        """Test max at beginning."""
        self.assertEqual(max_integer([4, 3, 2, 1]), 4)

    def test_one_element(self):
        """Test one element."""
        self.assertEqual(max_integer([7]), 7)

    def test_empty(self):
        """Test empty list."""
        self.assertIsNone(max_integer([]))

    def test_no_arg(self):
        """Test no argument."""
        self.assertIsNone(max_integer())

    def test_negative(self):
        """Test negative numbers."""
        self.assertEqual(max_integer([-1, -2, -3]), -1)

    def test_mixed(self):
        """Test mixed numbers."""
        self.assertEqual(max_integer([-10, 0, 10]), 10)

    def test_floats(self):
        """Test floats."""
        self.assertEqual(max_integer([1.5, 2.5, 1.0]), 2.5)

    def test_duplicates(self):
        """Test duplicates."""
        self.assertEqual(max_integer([2, 2, 2]), 2)

    def test_strings(self):
        """Test list of strings."""
        self.assertEqual(max_integer(["a", "b", "c"]), "c")

    def test_string(self):
        """Test a string as argument."""
        self.assertEqual(max_integer("abc"), "c")

    def test_tuple(self):
        """Test a tuple as argument."""
        self.assertEqual(max_integer((1, 5, 3)), 5)

    def test_empty_string(self):
        """Test empty string."""
        self.assertIsNone(max_integer(""))

if __name__ == "__main__":
    unittest.main()
