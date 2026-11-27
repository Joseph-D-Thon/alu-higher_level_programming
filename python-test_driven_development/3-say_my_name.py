#!/usr/bin/python3
"""Module that prints a name.

This module defines a function that prints
My name is <first name> <last name>.
"""

def say_my_name(first_name, last_name=""):
    """Print My name is <first name> <last name>.

    Args:
        first_name: First name to print.
        last_name: Last name to print, default is "".

    Raises:
        TypeError: If first_name or last_name is not a string.
    """
    if type(first_name) is not str:
        raise TypeError("first_name must be a string")
    if type(last_name) is not str:
        raise TypeError("last_name must be a string")
    print("My name is {} {}".format(first_name, last_name))
