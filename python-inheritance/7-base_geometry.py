#!/usr/bin/python3
"""Define BaseGeometry with area and integer validation."""


class BaseGeometry:
    """Represent the base class for geometric shapes."""

    def area(self):
        """Raise an Exception because area is not implemented.

        Subclasses must override this method and give
        their own implementation for their own shape.
        """
        raise Exception("area() is not implemented")

    def integer_validator(self, name, value):
        """Validate that value is a positive integer.

        Args:
            name: Name of the value, used in error message.
            value: Value to validate as a positive integer.
        """
        if type(value) is not int:
            raise TypeError("{} must be an integer".format(name))
        if value <= 0:
            raise ValueError("{} must be greater than 0".format(name))
