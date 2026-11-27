#!/usr/bin/python3
"""Module that prints a name.

This module defines a function that prints
My name is <first name> <last name>.
"""

def say_my_name(first_name, last_name=""):
    """Print a name.

    Args:
        first_name: First name to print.
        last_name: Last name to print, default is empty.

    Raises:
        TypeError: If first_name or last_name is not a string.
    """
    if not isinstance(first_name, str):
        raise TypeError("first_name must be a string")
    if not isinstance(last_name, str):
        raise TypeError("last_name must be a string")
    print("My name is {} {}".format(first_name, last_name))
