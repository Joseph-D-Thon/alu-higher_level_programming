#!/usr/bin/python3
"""This module defines a BaseGeometry class with an area method and an integer validator method for validating positive integers."""

class BaseGeometry:
    """This BaseGeometry class defines the common behavior for geometric shapes, including area calculation and integer validation."""

    def area(self):
        """Raise an Exception because the area method is not implemented in this base class.

        Subclasses must override this method and provide their own implementation
        to calculate the area of the specific geometric shape.
        """
        raise Exception("area() is not implemented")

    def integer_validator(self, name, value):
        """Validate that the given value is a positive integer.

        This method checks that the value is exactly of type int and that it is
        greater than zero, raising the appropriate exception otherwise.

        Args:
            name: The name of the value, always a string, used in the error message.
            value: The value to validate as a positive integer.

        Raises:
            TypeError: If the value is not an integer.
            ValueError: If the value is less than or equal to zero.
        """
        if type(value) is not int:
            raise TypeError("{} must be an integer".format(name))
        if value <= 0:
            raise ValueError("{} must be greater than 0".format(name))
