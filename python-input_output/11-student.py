#!/usr/bin/python3
"""Define a Student class with reload from JSON."""


class Student:
    """Represent a student with name and age."""

    def __init__(self, first_name, last_name, age):
        """Initialize a Student.

        Args:
            first_name: First name of the student.
            last_name: Last name of the student.
            age: Age of the student.
        """
        self.first_name = first_name
        self.last_name = last_name
        self.age = age

    def to_json(self, attrs=None):
        """Return a dictionary representation of Student.

        Args:
            attrs: List of attribute names to retrieve.
        Returns:
            Dictionary with requested attributes, or
            all attributes if attrs is not a list.
        """
        if isinstance(attrs, list):
            result = {}
            for key in attrs:
                if isinstance(key, str) and key in self.__dict__:
                    result[key] = self.__dict__[key]
            return result
        return self.__dict__

    def reload_from_json(self, json):
        """Replace all attributes of this Student.

        Args:
            json: Dictionary with attribute names and values.
        """
        for key, value in json.items():
            setattr(self, key, value)
