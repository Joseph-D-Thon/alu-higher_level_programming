#!/usr/bin/python3
"""Define a Student class."""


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

    def to_json(self):
        """Return a dictionary representation of Student."""
        return self.__dict__
