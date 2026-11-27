#!/usr/bin/python3
"""This module provides a function that returns the list of all available attributes and methods of any given object in Python."""

def lookup(obj):
    """Return a list containing all the available attributes and methods of the given object.

    This function uses the built-in dir function to list every attribute and method
    that can be accessed from the object, including inherited ones.

    Args:
        obj: The object for which the attributes and methods must be listed.

    Returns:
        A list object containing the names of all attributes and methods.
    """
    return dir(obj)
