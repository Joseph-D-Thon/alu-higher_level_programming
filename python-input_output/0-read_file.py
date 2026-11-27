#!/usr/bin/python3
"""Read a text file and print its content."""


def read_file(filename=""):
    """Read a text file and print it to stdout.

    Args:
        filename: Name of the file to read.
    """
    with open(filename, encoding="utf-8") as f:
        print(f.read(), end="")
