#!/usr/bin/python3
"""Append a string to a text file."""


def append_write(filename="", text=""):
    """Append text to a file and return chars added.

    Args:
        filename: Name of the file to append to.
        text: String to append to the file.
    Returns:
        Number of characters added.
    """
    with open(filename, "a", encoding="utf-8") as f:
        return f.write(text)
