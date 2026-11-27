#!/usr/bin/python3
"""Define MyList, a list subclass with sorted print."""


class MyList(list):
    """Represent a list with extra sorted print behavior."""

    def print_sorted(self):
        """Print this list sorted in ascending order.

        The original list is not modified, only a
        sorted copy is printed to standard output.
        """
        print(sorted(self))
