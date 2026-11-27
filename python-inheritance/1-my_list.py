#!/usr/bin/python3
"""Module that defines MyList class inheriting from list."""

class MyList(list):
    """Class MyList that inherits from list."""

    def print_sorted(self):
        """Print the list, but sorted in ascending order."""
        print(sorted(self))
