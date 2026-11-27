#!/usr/bin/python3
"""Convert an object to its JSON representation."""


import json


def to_json_string(my_obj):
    """Return the JSON representation of an object.

    Args:
        my_obj: Object to convert to JSON string.
    Returns:
        JSON string representation of the object.
    """
    return json.dumps(my_obj)
