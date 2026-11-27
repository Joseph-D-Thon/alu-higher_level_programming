#!/usr/bin/python3
"""This module defines a class MyList that inherits from the built-in list class and adds a method to print the list sorted."""

class MyList(list):
    """This class represents a list that inherits all the behavior of the built-in list class and adds extra functionality."""

    def print_sorted(self):
        """Print the elements of this list in ascending sorted order without modifying the original list.

        The original list remains unchanged after calling this method, only a sorted copy is printed to the standard output.
        """
        print(sorted(self))
