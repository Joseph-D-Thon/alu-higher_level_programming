#!/usr/bin/python3
"""Unittests for Rectangle class."""
import unittest
import io
import sys
from models.rectangle import Rectangle
from models.base import Base

class TestRectangle(unittest.TestCase):
    """Tests for Rectangle."""

    def test_init(self):
        """Test init values."""
        r = Rectangle(10, 2, 1, 2, 12)
        self.assertEqual((r.width, r.height, r.x, r.y, r.id), (10, 2, 1, 2, 12))

    def test_defaults(self):
        """Test default x y."""
        r = Rectangle(10, 2)
        self.assertEqual((r.x, r.y), (0, 0))

    def test_width_type(self):
        """Test width type error."""
        with self.assertRaisesRegex(TypeError, "width must be an integer"):
            Rectangle("10", 2)

    def test_height_type(self):
        """Test height type error."""
        with self.assertRaisesRegex(TypeError, "height must be an integer"):
            Rectangle(10, "2")

    def test_x_type(self):
        """Test x type error."""
        with self.assertRaisesRegex(TypeError, "x must be an integer"):
            Rectangle(10, 2, "0")

    def test_y_type(self):
        """Test y type error."""
        with self.assertRaisesRegex(TypeError, "y must be an integer"):
            Rectangle(10, 2, 0, "0")

    def test_width_value(self):
        """Test width value error."""
        with self.assertRaisesRegex(ValueError, "width must be > 0"):
            Rectangle(0, 2)
        with self.assertRaisesRegex(ValueError, "width must be > 0"):
            Rectangle(-1, 2)

    def test_height_value(self):
        """Test height value error."""
        with self.assertRaisesRegex(ValueError, "height must be > 0"):
            Rectangle(10, 0)

    def test_x_value(self):
        """Test x value error."""
        with self.assertRaisesRegex(ValueError, "x must be >= 0"):
            Rectangle(10, 2, -1)

    def test_y_value(self):
        """Test y value error."""
        with self.assertRaisesRegex(ValueError, "y must be >= 0"):
            Rectangle(10, 2, 0, -1)

    def test_bool_rejected(self):
        """Test bool is rejected as int."""
        with self.assertRaises(TypeError):
            Rectangle(True, 2)

    def test_area(self):
        """Test area."""
        self.assertEqual(Rectangle(3, 2).area(), 6)
        self.assertEqual(Rectangle(2, 10).area(), 20)

    def test_str(self):
        """Test str."""
        self.assertEqual(str(Rectangle(4, 6, 2, 1, 12)),
                         "[Rectangle] (12) 2/1 - 4/6")

    def test_display(self):
        """Test display no x y."""
        r = Rectangle(2, 2)
        out = io.StringIO()
        sys.stdout = out
        r.display()
        sys.stdout = sys.__stdout__
        self.assertEqual(out.getvalue(), "##\n##\n")

    def test_display_xy(self):
        """Test display with x y."""
        r = Rectangle(2, 3, 2, 2)
        out = io.StringIO()
        sys.stdout = out
        r.display()
        sys.stdout = sys.__stdout__
        self.assertEqual(out.getvalue(), "\n\n  ##\n  ##\n  ##\n")

    def test_update_args(self):
        """Test update args."""
        r = Rectangle(10, 10, 10, 10)
        r.update(89, 2, 3, 4, 5)
        self.assertEqual(str(r), "[Rectangle] (89) 4/5 - 2/3")

    def test_update_kwargs(self):
        """Test update kwargs."""
        r = Rectangle(10, 10, 10, 10)
        r.update(height=1)
        self.assertEqual(r.height, 1)
        r.update(width=1, x=2)
        self.assertEqual((r.width, r.x), (1, 2))

    def test_update_args_priority(self):
        """Test args skip kwargs."""
        r = Rectangle(10, 10, 10, 10)
        r.update(89, 2, 3, 4, 5, width=99)
        self.assertEqual(r.width, 2)

    def test_to_dictionary(self):
        """Test to_dictionary."""
        r = Rectangle(10, 2, 1, 9, 1)
        self.assertEqual(r.to_dictionary(),
                         {"id": 1, "width": 10, "height": 2, "x": 1, "y": 9})

    def test_inherits_base(self):
        """Test inheritance."""
        self.assertIsInstance(Rectangle(1, 1), Base)

if __name__ == "__main__":
    unittest.main()
