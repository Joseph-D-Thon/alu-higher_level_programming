#!/usr/bin/python3
"""Return the list of attributes and methods of an object."""


def lookup(obj):
    """Return a list of attributes and methods of obj.

    This uses dir to list every attribute and method
    that can be accessed from the object, including
    inherited ones.
    """
    return dir(obj)
