#!/usr/bin/python3
"""This module defines a Rectangle class that inherits from BaseGeometry and stores private width and height attributes."""
BaseGeometry = __import__('7-base_geometry').BaseGeometry

class Rectangle(BaseGeometry):
    """This Rectangle class inherits from BaseGeometry and represents a rectangle defined by its width and height."""

    def __init__(self, width, height):
        """Initialize a new Rectangle with the given width and height.

        Both width and height must be positive integers, they are validated using
        the integer_validator method and stored as private attributes.

        Args:
            width: The width of the rectangle, must be a positive integer.
            height: The height of the rectangle, must be a positive integer.
        """
        self.integer_validator("width", width)
        self.__width = width
        self.integer_validator("height", height)
        self.__height = height
