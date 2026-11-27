#!/usr/bin/python3
"""Write an object to a file using JSON."""


import json


def save_to_json_file(my_obj, filename):
    """Write an object to a file in JSON format.

    Args:
        my_obj: Object to save to the file.
        filename: Name of the file to write to.
    """
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(my_obj, f)
