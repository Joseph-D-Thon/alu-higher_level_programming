#!/usr/bin/python3
"""Define BaseGeometry with an area method to override."""


class BaseGeometry:
    """Represent the base class for geometric shapes."""

    def area(self):
        """Raise an Exception because area is not implemented.

        Subclasses must override this method and give
        their own implementation for their own shape.
        """
        raise Exception("area() is not implemented")
