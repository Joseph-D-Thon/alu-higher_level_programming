#!/usr/bin/python3
"""This module provides a function that checks if an object is exactly an instance of a specified class."""

def is_same_class(obj, a_class):
    """Return True if the given object is exactly an instance of the specified class, and False otherwise.

    This function does not return True for inherited classes, it only returns True when the type
    of the object is exactly the same as the given class.

    Args:
        obj: The object to check.
        a_class: The class to compare the object type against.

    Returns:
        True if the object is exactly an instance of the class, otherwise False.
    """
    return type(obj) is a_class
