#!/usr/bin/python3
"""Unittests for models/square.py."""
import io
import sys
import unittest
from models.base import Base
from models.rectangle import Rectangle
from models.square import Square

class TestSquare(unittest.TestCase):
    """Tests for Square."""

    def setUp(self):
        """Reset."""
        Base._Base__nb_objects = 0

    def test_init(self):
        """Test init."""
        s = Square(5, 2, 3, 12)
        self.assertEqual((s.size, s.width, s.height, s.x, s.y, s.id), (5, 5, 5, 2, 3, 12))

    def test_defaults(self):
        """Test defaults."""
        s = Square(5)
        self.assertEqual((s.x, s.y), (0, 0))

    def test_inherits(self):
        """Test inheritance."""
        s = Square(5)
        self.assertIsInstance(s, Rectangle)
        self.assertIsInstance(s, Base)

    def test_size_type(self):
        """Test size type."""
        for bad in ["5", 5.5, None, True, [], {}]:
            with self.assertRaises(TypeError):
                Square(bad)

    def test_size_value(self):
        """Test size value."""
        for bad in [0, -1]:
            with self.assertRaises(ValueError):
                Square(bad)

    def test_x_type(self):
        """Test x type."""
        with self.assertRaises(TypeError):
            Square(5, "1")

    def test_x_value(self):
        """Test x value."""
        with self.assertRaises(ValueError):
            Square(5, -1)

    def test_y_type_value(self):
        """Test y type and value."""
        with self.assertRaises(TypeError):
            Square(5, 0, "1")
        with self.assertRaises(ValueError):
            Square(5, 0, -1)

    def test_size_getter_setter(self):
        """Test size setter."""
        s = Square(5)
        self.assertEqual(s.size, 5)
        s.size = 10
        self.assertEqual((s.size, s.width, s.height), (10, 10, 10))
        with self.assertRaises(TypeError):
            s.size = "9"
        with self.assertRaises(ValueError):
            s.size = 0

    def test_area(self):
        """Test area."""
        self.assertEqual(Square(5).area(), 25)
        self.assertEqual(Square(2, 2).area(), 4)

    def test_str(self):
        """Test str."""
        self.assertEqual(str(Square(5)), "[Square] (1) 0/0 - 5")
        self.assertEqual(str(Square(3, 1, 3, 12)), "[Square] (12) 1/3 - 3")

    def test_display(self):
        """Test display."""
        out = io.StringIO(); sys.stdout = out
        Square(2, 2).display(); sys.stdout = sys.__stdout__
        self.assertEqual(out.getvalue(), "  ##\n  ##\n")

    def test_update_args(self):
        """Test update args."""
        s = Square(5)
        s.update(10); self.assertEqual(s.id, 10)
        s.update(1, 2); self.assertEqual(s.size, 2)
        s.update(1, 2, 3); self.assertEqual(s.x, 3)
        s.update(1, 2, 3, 4); self.assertEqual(s.y, 4)

    def test_update_kwargs(self):
        """Test update kwargs."""
        s = Square(5)
        s.update(x=12); self.assertEqual(s.x, 12)
        s.update(size=7, y=1); self.assertEqual((s.size, s.y), (7, 1))
        s.update(size=7, id=89, y=1); self.assertEqual(s.id, 89)

    def test_update_args_skip_kwargs(self):
        """Test args skip kwargs."""
        s = Square(5)
        s.update(1, 2, size=99)
        self.assertEqual(s.size, 2)

    def test_update_validation(self):
        """Test update validation."""
        s = Square(5)
        with self.assertRaises(TypeError):
            s.update(1, "bad")
        with self.assertRaises(ValueError):
            s.update(1, 0)

    def test_to_dictionary(self):
        """Test to_dictionary."""
        s = Square(10, 2, 1, 1)
        self.assertEqual(s.to_dictionary(), {"id": 1, "size": 10, "x": 2, "y": 1})

    def test_to_dictionary_update(self):
        """Test to_dictionary + update."""
        s1 = Square(10, 2, 1, 1)
        s2 = Square(1, 1)
        s2.update(**s1.to_dictionary())
        self.assertEqual(str(s2), str(s1))
        self.assertIsNot(s1, s2)

if __name__ == "__main__":
    unittest.main()
