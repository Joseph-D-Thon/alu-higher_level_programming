#!/usr/bin/python3
"""Module that adds two integers.

This module defines a function that adds two integers
or floats after casting them to integers.
"""

def add_integer(a, b=98):
    """Add two integers.

    Args:
        a: First integer or float to add.
        b: Second integer or float to add, default is 98.

    Raises:
        TypeError: If a or b is not an integer or float.

    Returns:
        The addition of a and b as an integer.
    """
    if not isinstance(a, (int, float)):
        raise TypeError("a must be an integer")
    if not isinstance(b, (int, float)):
        raise TypeError("b must be an integer")
    return int(a) + int(b)
