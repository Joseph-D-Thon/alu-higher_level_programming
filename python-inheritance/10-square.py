#!/usr/bin/python3
"""This module defines a Square class that inherits from Rectangle and represents a square defined by a single size."""
Rectangle = __import__('9-rectangle').Rectangle

class Square(Rectangle):
    """This Square class inherits from Rectangle and represents a square where width and height are equal to the given size."""

    def __init__(self, size):
        """Initialize a new Square with the given size.

        The size must be a positive integer, it is validated using the integer_validator
        method and used for both width and height of the square.

        Args:
            size: The size of the square, must be a positive integer.
        """
        self.integer_validator("size", size)
        super().__init__(size, size)
        self.__size = size
