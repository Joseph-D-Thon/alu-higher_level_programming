#!/usr/bin/python3
"""Unittests for Base class."""
import unittest
import os
from models.base import Base
from models.rectangle import Rectangle
from models.square import Square

class TestBase(unittest.TestCase):
    """Tests for Base."""

    def test_id_auto(self):
        """Test auto id increments."""
        b1 = Base()
        b2 = Base()
        self.assertEqual(b2.id, b1.id + 1)

    def test_id_given(self):
        """Test given id."""
        self.assertEqual(Base(12).id, 12)

    def test_id_none(self):
        """Test id None assigns auto."""
        b = Base(None)
        self.assertIsInstance(b.id, int)

    def test_to_json_string_none(self):
        """Test to_json_string None."""
        self.assertEqual(Base.to_json_string(None), "[]")

    def test_to_json_string_empty(self):
        """Test to_json_string empty."""
        self.assertEqual(Base.to_json_string([]), "[]")

    def test_to_json_string(self):
        """Test to_json_string normal."""
        self.assertEqual(Base.to_json_string([{"id": 1}]), '[{"id": 1}]')
        self.assertIsInstance(Base.to_json_string([{"id": 1}]), str)

    def test_from_json_string_none(self):
        """Test from_json_string None."""
        self.assertEqual(Base.from_json_string(None), [])

    def test_from_json_string_empty(self):
        """Test from_json_string empty."""
        self.assertEqual(Base.from_json_string(""), [])

    def test_from_json_string(self):
        """Test from_json_string normal."""
        self.assertEqual(Base.from_json_string('[{"id": 1}]'), [{"id": 1}])

    def test_save_to_file_none(self):
        """Test save_to_file None."""
        Rectangle.save_to_file(None)
        with open("Rectangle.json") as f:
            self.assertEqual(f.read(), "[]")

    def test_save_to_file(self):
        """Test save_to_file Rectangle."""
        r = Rectangle(1, 2, 0, 0, 99)
        Rectangle.save_to_file([r])
        with open("Rectangle.json") as f:
            self.assertIn("99", f.read())

    def test_create_rectangle(self):
        """Test create Rectangle."""
        r1 = Rectangle(3, 5, 1)
        r2 = Rectangle.create(**r1.to_dictionary())
        self.assertEqual(str(r1), str(r2))
        self.assertIsNot(r1, r2)

    def test_create_square(self):
        """Test create Square."""
        s1 = Square(5, 1, 2, 77)
        s2 = Square.create(**s1.to_dictionary())
        self.assertEqual(str(s1), str(s2))

    def test_load_from_file_no_file(self):
        """Test load_from_file missing file."""
        try:
            os.remove("Square.json")
        except FileNotFoundError:
            pass
        self.assertEqual(Square.load_from_file(), [])

    def test_load_from_file(self):
        """Test load_from_file."""
        s = Square(5, 0, 0, 55)
        Square.save_to_file([s])
        out = Square.load_from_file()
        self.assertEqual(len(out), 1)
        self.assertEqual(str(out[0]), str(s))

    def tearDown(self):
        """Clean json files."""
        for name in ["Rectangle.json", "Square.json", "Base.json"]:
            try:
                os.remove(name)
            except FileNotFoundError:
                pass

if __name__ == "__main__":
    unittest.main()
