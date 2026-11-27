#!/usr/bin/python3
"""Check if an object inherits from a given class."""


def inherits_from(obj, a_class):
    """Return True if obj inherits from a_class.

    This returns False when obj is exactly an instance
    of a_class itself, because then it did not inherit
    from it, it is the class itself.
    """
    return isinstance(obj, a_class) and type(obj) is not a_class
