#!/usr/bin/python3
"""Define Rectangle inheriting from BaseGeometry."""


BaseGeometry = __import__('7-base_geometry').BaseGeometry


class Rectangle(BaseGeometry):
    """Represent a rectangle defined by width and height."""

    def __init__(self, width, height):
        """Initialize Rectangle with width and height.

        Both width and height must be positive integers.
        They are validated and stored as private attributes.
        """
        self.integer_validator("width", width)
        self.__width = width
        self.integer_validator("height", height)
        self.__height = height
