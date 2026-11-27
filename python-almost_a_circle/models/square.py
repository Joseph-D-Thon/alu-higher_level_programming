#!/usr/bin/python3
"""Module that defines the Square class.

This module defines a Square that inherits from Rectangle,
with size, update and dictionary representation.
"""
from models.rectangle import Rectangle

class Square(Rectangle):
    """Square class that inherits from Rectangle."""

    def __init__(self, size, x=0, y=0, id=None):
        """Initialize a Square instance.

        Args:
            size: Size of the square.
            x: X position of the square.
            y: Y position of the square.
            id: Id of the square.
        """
        super().__init__(size, size, x, y, id)

    @property
    def size(self):
        """Get the size of the square."""
        return self.width

    @size.setter
    def size(self, value):
        """Set the size of the square."""
        self.width = value
        self.height = value

    def __str__(self):
        """Return string representation of the square."""
        return "[Square] ({}) {}/{} - {}".format(
            self.id, self.x, self.y, self.width)

    def update(self, *args, **kwargs):
        """Update attributes of the square.

        Args:
            args: No-keyword arguments in order id, size, x, y.
            kwargs: Key/value arguments for attributes.
        """
        attrs = ["id", "size", "x", "y"]
        if args:
            for attr, val in zip(attrs, args):
                setattr(self, attr, val)
        else:
            for key, val in kwargs.items():
                if key in attrs:
                    setattr(self, key, val)

    def to_dictionary(self):
        """Return dictionary representation of the square."""
        return {"id": self.id, "size": self.size, "x": self.x, "y": self.y}
