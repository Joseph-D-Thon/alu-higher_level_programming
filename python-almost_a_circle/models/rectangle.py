#!/usr/bin/python3
"""Module that defines the Rectangle class.

This module defines a Rectangle that inherits from Base,
with width, height, x, y, area, display, update and
dictionary representation.
"""
from models.base import Base

class Rectangle(Base):
    """Rectangle class that inherits from Base."""

    def __init__(self, width, height, x=0, y=0, id=None):
        """Initialize a Rectangle instance.

        Args:
            width: Width of the rectangle.
            height: Height of the rectangle.
            x: X position of the rectangle.
            y: Y position of the rectangle.
            id: Id of the rectangle.
        """
        super().__init__(id)
        self.width = width
        self.height = height
        self.x = x
        self.y = y

    @staticmethod
    def _validate(name, value, gt_zero=False, ge_zero=False):
        """Validate an integer attribute.

        Args:
            name: Name of the attribute.
            value: Value to validate.
            gt_zero: True if value must be > 0.
            ge_zero: True if value must be >= 0.

        Raises:
            TypeError: If value is not an integer.
            ValueError: If value is out of range.
        """
        if type(value) is not int:
            raise TypeError("{} must be an integer".format(name))
        if gt_zero and value <= 0:
            raise ValueError("{} must be > 0".format(name))
        if ge_zero and value < 0:
            raise ValueError("{} must be >= 0".format(name))

    @property
    def width(self):
        """Get the width of the rectangle."""
        return self.__width

    @width.setter
    def width(self, value):
        """Set the width of the rectangle."""
        self._validate("width", value, gt_zero=True)
        self.__width = value

    @property
    def height(self):
        """Get the height of the rectangle."""
        return self.__height

    @height.setter
    def height(self, value):
        """Set the height of the rectangle."""
        self._validate("height", value, gt_zero=True)
        self.__height = value

    @property
    def x(self):
        """Get the x of the rectangle."""
        return self.__x

    @x.setter
    def x(self, value):
        """Set the x of the rectangle."""
        self._validate("x", value, ge_zero=True)
        self.__x = value

    @property
    def y(self):
        """Get the y of the rectangle."""
        return self.__y

    @y.setter
    def y(self, value):
        """Set the y of the rectangle."""
        self._validate("y", value, ge_zero=True)
        self.__y = value

    def area(self):
        """Return the area of the rectangle."""
        return self.width * self.height

    def display(self):
        """Print the rectangle with # taking care of x and y."""
        for _ in range(self.y):
            print()
        for _ in range(self.height):
            print(" " * self.x + "#" * self.width)

    def __str__(self):
        """Return string representation of the rectangle."""
        return "[Rectangle] ({}) {}/{} - {}/{}".format(
            self.id, self.x, self.y, self.width, self.height)

    def update(self, *args, **kwargs):
        """Update attributes of the rectangle.

        Args:
            args: No-keyword arguments in order id, width,
                height, x, y.
            kwargs: Key/value arguments for attributes.
        """
        attrs = ["id", "width", "height", "x", "y"]
        if args:
            for attr, val in zip(attrs, args):
                setattr(self, attr, val)
        else:
            for key, val in kwargs.items():
                if key in attrs:
                    setattr(self, key, val)

    def to_dictionary(self):
        """Return dictionary representation of the rectangle."""
        return {"id": self.id, "width": self.width,
                "height": self.height, "x": self.x, "y": self.y}
