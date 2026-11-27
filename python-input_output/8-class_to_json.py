#!/usr/bin/python3
"""Return dictionary description of an object."""


def class_to_json(obj):
    """Return dict description of obj for JSON.

    Args:
        obj: Instance of a class.
    Returns:
        Dictionary of the object attributes.
    """
    return obj.__dict__
