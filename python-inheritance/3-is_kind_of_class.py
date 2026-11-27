#!/usr/bin/python3
"""Check if an object is instance of a class or subclass."""


def is_kind_of_class(obj, a_class):
    """Return True if obj is instance of a_class or subclass.

    This returns True for the class itself and for any
    subclass that inherits from it, directly or not.
    """
    return isinstance(obj, a_class)
