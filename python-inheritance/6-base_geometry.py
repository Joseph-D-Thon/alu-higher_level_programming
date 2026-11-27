#!/usr/bin/python3
"""This module defines a BaseGeometry class with an area method that must be implemented by subclasses."""

class BaseGeometry:
    """This BaseGeometry class defines the common behavior for geometric shapes, including an area method to be overridden."""

    def area(self):
        """Raise an Exception because the area method is not implemented in this base class.

        Subclasses must override this method and provide their own implementation
        to calculate the area of the specific geometric shape.
        """
        raise Exception("area() is not implemented")
