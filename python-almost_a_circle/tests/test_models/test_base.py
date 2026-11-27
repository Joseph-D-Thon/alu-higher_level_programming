#!/usr/bin/python3
"""Unittests for models/base.py."""
import json
import os
import unittest
from models.base import Base
from models.rectangle import Rectangle
from models.square import Square

class TestBase(unittest.TestCase):
    """Tests for Base."""

    def setUp(self):
        """Reset nb_objects and clean files."""
        Base._Base__nb_objects = 0
        for f in ["Base.json", "Rectangle.json", "Square.json"]:
            try:
                os.remove(f)
            except FileNotFoundError:
                pass

    def tearDown(self):
        """Clean files."""
        for f in ["Base.json", "Rectangle.json", "Square.json"]:
            try:
                os.remove(f)
            except FileNotFoundError:
                pass

    def test_id_auto(self):
        """Test auto id."""
        b1 = Base(); b2 = Base()
        self.assertEqual(b1.id, 1); self.assertEqual(b2.id, 2)

    def test_id_given(self):
        """Test given id."""
        self.assertEqual(Base(12).id, 12)
        self.assertEqual(Base(-5).id, -5)
        self.assertEqual(Base(0).id, 0)

    def test_id_string(self):
        """Test string id."""
        self.assertEqual(Base("hello").id, "hello")

    def test_id_none_after_given(self):
        """Test auto after given does not count given."""
        Base(12); b = Base()
        self.assertEqual(b.id, 1)

    def test_private_nb_objects(self):
        """Test __nb_objects is private."""
        with self.assertRaises(AttributeError):
            _ = Base.__nb_objects

    def test_to_json_string_none(self):
        """Test to_json_string None."""
        self.assertEqual(Base.to_json_string(None), "[]")

    def test_to_json_string_empty(self):
        """Test to_json_string empty."""
        self.assertEqual(Base.to_json_string([]), "[]")

    def test_to_json_string(self):
        """Test to_json_string normal."""
        d = [{"id": 1, "width": 2}]
        self.assertEqual(Base.to_json_string(d), json.dumps(d))
        self.assertIsInstance(Base.to_json_string(d), str)

    def test_from_json_string_none(self):
        """Test from_json_string None."""
        self.assertEqual(Base.from_json_string(None), [])

    def test_from_json_string_empty(self):
        """Test from_json_string empty."""
        self.assertEqual(Base.from_json_string(""), [])
        self.assertEqual(Base.from_json_string("[]"), [])

    def test_from_json_string(self):
        """Test from_json_string normal."""
        self.assertEqual(Base.from_json_string('[{"id": 1}]'), [{"id": 1}])

    def test_save_to_file_none(self):
        """Test save_to_file None."""
        Rectangle.save_to_file(None)
        with open("Rectangle.json") as f:
            self.assertEqual(f.read(), "[]")

    def test_save_to_file_empty(self):
        """Test save_to_file empty."""
        Rectangle.save_to_file([])
        with open("Rectangle.json") as f:
            self.assertEqual(f.read(), "[]")

    def test_save_to_file_rectangle(self):
        """Test save_to_file Rectangle."""
        r = Rectangle(1, 2, 3, 4, 5)
        Rectangle.save_to_file([r])
        with open("Rectangle.json") as f:
            self.assertEqual(json.loads(f.read()), [r.to_dictionary()])

    def test_save_to_file_square(self):
        """Test save_to_file Square."""
        s = Square(5, 1, 2, 3)
        Square.save_to_file([s])
        with open("Square.json") as f:
            self.assertEqual(json.loads(f.read()), [s.to_dictionary()])

    def test_create_rectangle(self):
        """Test create Rectangle."""
        r1 = Rectangle(3, 5, 1)
        r2 = Rectangle.create(**r1.to_dictionary())
        self.assertEqual(str(r1), str(r2))
        self.assertIsNot(r1, r2)

    def test_create_square(self):
        """Test create Square."""
        s1 = Square(3, 1, 2)
        s2 = Square.create(**s1.to_dictionary())
        self.assertEqual(str(s1), str(s2))
        self.assertIsNot(s1, s2)

    def test_load_from_file_no_file(self):
        """Test load_from_file no file."""
        self.assertEqual(Rectangle.load_from_file(), [])
        self.assertEqual(Square.load_from_file(), [])

    def test_load_from_file(self):
        """Test load_from_file."""
        r1 = Rectangle(10, 7, 2, 8, 1); r2 = Rectangle(2, 4, 0, 0, 2)
        Rectangle.save_to_file([r1, r2])
        out = Rectangle.load_from_file()
        self.assertEqual(len(out), 2)
        self.assertEqual(str(out[0]), str(r1))
        self.assertEqual(str(out[1]), str(r2))
        self.assertIsInstance(out[0], Rectangle)

    def test_load_from_file_square(self):
        """Test load_from_file Square."""
        s1 = Square(5, 0, 0, 1)
        Square.save_to_file([s1])
        out = Square.load_from_file()
        self.assertEqual(len(out), 1)
        self.assertIsInstance(out[0], Square)
        self.assertEqual(str(out[0]), str(s1))

if __name__ == "__main__":
    unittest.main()
