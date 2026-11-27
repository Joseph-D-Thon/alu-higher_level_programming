#!/usr/bin/python3
"""This module defines a Rectangle class that inherits from BaseGeometry and implements area calculation and string representation."""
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

    def area(self):
        """Return the area of this rectangle by multiplying its width by its height."""
        return self.__width * self.__height

    def __str__(self):
        """Return a string describing this rectangle in the format [Rectangle] <width>/<height>."""
        return "[Rectangle] {}/{}".format(self.__width, self.__height)
