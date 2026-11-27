#!/usr/bin/python3
"""Create an object from a JSON file."""


import json


def load_from_json_file(filename):
    """Return an object created from a JSON file.

    Args:
        filename: Name of the JSON file to read.
    Returns:
        Object created from the JSON file.
    """
    with open(filename, encoding="utf-8") as f:
        return json.load(f)
