#!/usr/bin/python3
"""Convert a JSON string to a Python object."""


import json


def from_json_string(my_str):
    """Return an object from a JSON string.

    Args:
        my_str: JSON string to convert.
    Returns:
        Python object represented by the string.
    """
    return json.loads(my_str)
