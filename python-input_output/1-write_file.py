#!/usr/bin/python3
"""Write a string to a text file."""


def write_file(filename="", text=""):
    """Write text to a file and return chars written.

    Args:
        filename: Name of the file to write.
        text: String to write in the file.
    Returns:
        Number of characters written.
    """
    with open(filename, "w", encoding="utf-8") as f:
        return f.write(text)
