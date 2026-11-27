#!/usr/bin/python3
"""Unittests for Square class."""
import unittest
import io
import sys
from models.square import Square
from models.rectangle import Rectangle

class TestSquare(unittest.TestCase):
    """Tests for Square."""

    def test_init(self):
        """Test init."""
        s = Square(5, 1, 2, 12)
        self.assertEqual((s.size, s.x, s.y, s.id), (5, 1, 2, 12))
        self.assertEqual((s.width, s.height), (5, 5))

    def test_defaults(self):
        """Test defaults."""
        s = Square(5)
        self.assertEqual((s.x, s.y), (0, 0))

    def test_size_type(self):
        """Test size type."""
        with self.assertRaisesRegex(TypeError, "width must be an integer"):
            Square("5")

    def test_size_value(self):
        """Test size value."""
        with self.assertRaisesRegex(ValueError, "width must be > 0"):
            Square(0)
        with self.assertRaisesRegex(ValueError, "width must be > 0"):
            Square(-1)

    def test_x_value(self):
        """Test x value."""
        with self.assertRaisesRegex(ValueError, "x must be >= 0"):
            Square(5, -1)

    def test_str(self):
        """Test str."""
        self.assertEqual(str(Square(5, 0, 0, 1)), "[Square] (1) 0/0 - 5")

    def test_area(self):
        """Test area."""
        self.assertEqual(Square(5).area(), 25)

    def test_display(self):
        """Test display."""
        s = Square(2, 2)
        out = io.StringIO()
        sys.stdout = out
        s.display()
        sys.stdout = sys.__stdout__
        self.assertEqual(out.getvalue(), "  ##\n  ##\n")

    def test_size_setter(self):
        """Test size setter."""
        s = Square(5)
        s.size = 10
        self.assertEqual((s.width, s.height, s.size), (10, 10, 10))

    def test_update_args(self):
        """Test update args."""
        s = Square(5)
        s.update(1, 2, 3, 4)
        self.assertEqual(str(s), "[Square] (1) 3/4 - 2")

    def test_update_kwargs(self):
        """Test update kwargs."""
        s = Square(5)
        s.update(size=7, y=1)
        self.assertEqual((s.size, s.y), (7, 1))

    def test_to_dictionary(self):
        """Test to_dictionary."""
        s = Square(10, 2, 1, 1)
        self.assertEqual(s.to_dictionary(),
                         {"id": 1, "size": 10, "x": 2, "y": 1})

    def test_inherits(self):
        """Test inheritance."""
        self.assertIsInstance(Square(1), Rectangle)

if __name__ == "__main__":
    unittest.main()
