#!/usr/bin/python3
"""Define Square with its own string representation."""


Rectangle = __import__('9-rectangle').Rectangle


class Square(Rectangle):
    """Represent a square where width equals height."""

    def __init__(self, size):
        """Initialize Square with size.

        Size must be a positive integer. It is used
        for both width and height of the square.
        """
        self.integer_validator("size", size)
        super().__init__(size, size)
        self.__size = size

    def __str__(self):
        """Return [Square] <width>/<height> description."""
        return "[Square] {}/{}".format(self.__size, self.__size)
