#!/usr/bin/python3
"""Unittests for models/rectangle.py."""
import io
import sys
import unittest
from models.base import Base
from models.rectangle import Rectangle

class TestRectangle(unittest.TestCase):
    """Tests for Rectangle."""

    def setUp(self):
        """Reset."""
        Base._Base__nb_objects = 0

    def test_init(self):
        """Test init."""
        r = Rectangle(10, 2, 3, 4, 12)
        self.assertEqual((r.width, r.height, r.x, r.y, r.id), (10, 2, 3, 4, 12))

    def test_defaults(self):
        """Test defaults."""
        r = Rectangle(10, 2)
        self.assertEqual((r.x, r.y), (0, 0))

    def test_id_auto(self):
        """Test auto id."""
        r1 = Rectangle(1, 1); r2 = Rectangle(1, 1)
        self.assertEqual(r1.id, 1); self.assertEqual(r2.id, 2)

    def test_inherits_base(self):
        """Test inheritance."""
        self.assertIsInstance(Rectangle(1, 1), Base)

    def test_private_attrs(self):
        """Test private attributes."""
        r = Rectangle(1, 1)
        with self.assertRaises(AttributeError):
            _ = r.__width

    def test_width_type(self):
        """Test width type errors."""
        for bad in ["2", 2.5, None, True, [], {}, (1,)]:
            with self.assertRaises(TypeError, msg=str(bad)):
                Rectangle(bad, 2)
            r = Rectangle(1, 1)
            with self.assertRaises(TypeError):
                r.width = bad

    def test_height_type(self):
        """Test height type errors."""
        for bad in ["2", 2.5, None, True, [], {}]:
            with self.assertRaises(TypeError):
                Rectangle(1, bad)

    def test_x_type(self):
        """Test x type errors."""
        for bad in ["1", 1.5, None, True, [], {}]:
            with self.assertRaises(TypeError):
                Rectangle(1, 1, bad)

    def test_y_type(self):
        """Test y type errors."""
        for bad in ["1", 1.5, None, True, [], {}]:
            with self.assertRaises(TypeError):
                Rectangle(1, 1, 0, bad)

    def test_width_value(self):
        """Test width value."""
        for bad in [0, -1, -100]:
            with self.assertRaises(ValueError):
                Rectangle(bad, 2)
            r = Rectangle(1, 1)
            with self.assertRaises(ValueError):
                r.width = bad

    def test_height_value(self):
        """Test height value."""
        for bad in [0, -1]:
            with self.assertRaises(ValueError):
                Rectangle(1, bad)

    def test_x_value(self):
        """Test x value."""
        with self.assertRaises(ValueError):
            Rectangle(1, 1, -1)
        r = Rectangle(1, 1)
        with self.assertRaises(ValueError):
            r.x = -1

    def test_y_value(self):
        """Test y value."""
        with self.assertRaises(ValueError):
            Rectangle(1, 1, 0, -1)

    def test_area(self):
        """Test area."""
        self.assertEqual(Rectangle(3, 2).area(), 6)
        self.assertEqual(Rectangle(2, 10).area(), 20)
        self.assertEqual(Rectangle(8, 7, 0, 0, 12).area(), 56)

    def test_str(self):
        """Test str."""
        self.assertEqual(str(Rectangle(4, 6, 2, 1, 12)), "[Rectangle] (12) 2/1 - 4/6")
        self.assertEqual(str(Rectangle(5, 5, 1)), "[Rectangle] (1) 1/0 - 5/5")

    def test_display_no_xy(self):
        """Test display without x/y."""
        out = io.StringIO(); sys.stdout = out
        Rectangle(4, 2).display(); sys.stdout = sys.__stdout__
        self.assertEqual(out.getvalue(), "####\n####\n")

    def test_display_xy(self):
        """Test display with x/y."""
        out = io.StringIO(); sys.stdout = out
        Rectangle(2, 3, 2, 2).display(); sys.stdout = sys.__stdout__
        self.assertEqual(out.getvalue(), "\n\n  ##\n  ##\n  ##\n")

    def test_display_one_arg(self):
        """Test display with extra arg fails."""
        with self.assertRaises(TypeError):
            Rectangle(1, 1).display(1)

    def test_update_args(self):
        """Test update args."""
        r = Rectangle(10, 10, 10, 10)
        r.update(89); self.assertEqual(r.id, 89)
        r.update(89, 2); self.assertEqual(r.width, 2)
        r.update(89, 2, 3); self.assertEqual(r.height, 3)
        r.update(89, 2, 3, 4); self.assertEqual(r.x, 4)
        r.update(89, 2, 3, 4, 5); self.assertEqual(r.y, 5)
        r.update(); self.assertEqual(str(r), "[Rectangle] (89) 4/5 - 2/3")

    def test_update_args_empty(self):
        """Test update with no args keeps values."""
        r = Rectangle(1, 1, 1, 1, 1)
        r.update()
        self.assertEqual(str(r), "[Rectangle] (1) 1/1 - 1/1")

    def test_update_kwargs(self):
        """Test update kwargs."""
        r = Rectangle(10, 10, 10, 10)
        r.update(height=1); self.assertEqual(r.height, 1)
        r.update(width=1, x=2); self.assertEqual((r.width, r.x), (1, 2))
        r.update(y=1, width=2, x=3, id=89)
        self.assertEqual(str(r), "[Rectangle] (89) 3/1 - 2/1")

    def test_update_args_skip_kwargs(self):
        """Test args skip kwargs."""
        r = Rectangle(10, 10, 10, 10)
        r.update(89, 2, height=99)
        self.assertEqual((r.id, r.width, r.height), (89, 2, 10))

    def test_update_kwargs_bad_key(self):
        """Test update ignores bad keys."""
        r = Rectangle(1, 1)
        r.update(foo=99)
        self.assertEqual(r.width, 1)

    def test_update_kwargs_validation(self):
        """Test update kwargs validation."""
        r = Rectangle(1, 1)
        with self.assertRaises(TypeError):
            r.update(width="bad")
        with self.assertRaises(ValueError):
            r.update(height=0)

    def test_to_dictionary(self):
        """Test to_dictionary."""
        r = Rectangle(10, 2, 1, 9, 1)
        self.assertEqual(r.to_dictionary(), {"id": 1, "width": 10, "height": 2, "x": 1, "y": 9})
        self.assertIsInstance(r.to_dictionary(), dict)

    def test_to_dictionary_update(self):
        """Test to_dictionary + update."""
        r1 = Rectangle(10, 2, 1, 9, 1)
        r2 = Rectangle(1, 1)
        r2.update(**r1.to_dictionary())
        self.assertEqual(str(r2), str(r1))
        self.assertIsNot(r1, r2)

if __name__ == "__main__":
    unittest.main()
