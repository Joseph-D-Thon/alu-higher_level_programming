#!/usr/bin/python3
"""Module that defines the Base class.

This module defines the base class for all other classes
in this project. It manages the id attribute and JSON
serialization and deserialization.
"""
import json

class Base:
    """Base class that manages id and JSON methods."""

    __nb_objects = 0

    def __init__(self, id=None):
        """Initialize a Base instance.

        Args:
            id: Id of the instance. If None, auto-increment.
        """
        if id is not None:
            self.id = id
        else:
            Base.__nb_objects += 1
            self.id = Base.__nb_objects

    @staticmethod
    def to_json_string(list_dictionaries):
        """Return JSON string of list_dictionaries.

        Args:
            list_dictionaries: List of dictionaries.

        Returns:
            JSON string representation, or "[]" if empty/None.
        """
        if list_dictionaries is None or len(list_dictionaries) == 0:
            return "[]"
        return json.dumps(list_dictionaries)

    @classmethod
    def save_to_file(cls, list_objs):
        """Write JSON string of list_objs to a file.

        Args:
            list_objs: List of instances inheriting from Base.
        """
        filename = "{}.json".format(cls.__name__)
        dicts = []
        if list_objs is not None:
            dicts = [obj.to_dictionary() for obj in list_objs]
        with open(filename, "w", encoding="utf-8") as f:
            f.write(cls.to_json_string(dicts))

    @staticmethod
    def from_json_string(json_string):
        """Return list from JSON string.

        Args:
            json_string: String representing a list of dictionaries.

        Returns:
            List represented by json_string, or [] if empty/None.
        """
        if json_string is None or json_string == "":
            return []
        return json.loads(json_string)

    @classmethod
    def create(cls, **dictionary):
        """Return instance with attributes already set.

        Args:
            dictionary: Dictionary of attributes.

        Returns:
            Instance with attributes from dictionary.
        """
        if cls.__name__ == "Rectangle":
            dummy = cls(1, 1)
        else:
            dummy = cls(1)
        dummy.update(**dictionary)
        return dummy

    @classmethod
    def load_from_file(cls):
        """Return list of instances from a JSON file.

        Returns:
            List of instances, or [] if file does not exist.
        """
        filename = "{}.json".format(cls.__name__)
        try:
            with open(filename, "r", encoding="utf-8") as f:
                list_dicts = cls.from_json_string(f.read())
        except FileNotFoundError:
            return []
        return [cls.create(**d) for d in list_dicts]
