#!/usr/bin/python3
"""This module provides a function that checks if an object is an instance of a class or of a class that inherited from it."""

def is_kind_of_class(obj, a_class):
    """Return True if the object is an instance of the specified class or of a class that inherited from it.

    This function uses isinstance, so it returns True for the class itself and for any subclass
    that inherits directly or indirectly from the specified class.

    Args:
        obj: The object to check.
        a_class: The class to check against.

    Returns:
        True if the object is an instance of the class or its subclasses, otherwise False.
    """
    return isinstance(obj, a_class)
