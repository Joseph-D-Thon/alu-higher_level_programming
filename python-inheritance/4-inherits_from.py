#!/usr/bin/python3
"""This module provides a function that checks if an object is an instance of a class that inherited from a specified class."""

def inherits_from(obj, a_class):
    """Return True if the object is an instance of a class that inherited directly or indirectly from the specified class.

    This function returns False when the object is exactly an instance of the specified class itself,
    because in that case it did not inherit from it, it is the class itself.

    Args:
        obj: The object to check.
        a_class: The class to check inheritance from.

    Returns:
        True if the object inherits from the class, otherwise False.
    """
    return isinstance(obj, a_class) and type(obj) is not a_class
