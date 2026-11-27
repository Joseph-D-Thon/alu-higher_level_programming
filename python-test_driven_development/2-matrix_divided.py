#!/usr/bin/python3
"""Module that divides all elements of a matrix.

This module defines a function that divides all elements
of a matrix by a number and returns a new matrix.
"""

def matrix_divided(matrix, div):
    """Divide all elements of a matrix by div.

    Args:
        matrix: List of lists of integers or floats.
        div: Number to divide by.

    Raises:
        TypeError: If matrix is not a matrix of integers/floats,
            if rows have different sizes, or if div is not a number.
        ZeroDivisionError: If div is equal to 0.

    Returns:
        A new matrix with elements divided by div, rounded to 2 decimals.
    """
    if type(matrix) is not list or len(matrix) == 0:
        raise TypeError("matrix must be a matrix (list of lists) "
                        "of integers/floats")
    if type(div) not in (int, float):
        raise TypeError("div must be a number")
    if div == 0:
        raise ZeroDivisionError("division by zero")
    row_len = None
    new_matrix = []
    for row in matrix:
        if type(row) is not list:
            raise TypeError("matrix must be a matrix (list of lists) "
                            "of integers/floats")
        if row_len is None:
            row_len = len(row)
        if len(row) != row_len:
            raise TypeError("Each row of the matrix must have the same size")
        new_row = []
        for elem in row:
            if type(elem) not in (int, float):
                raise TypeError("matrix must be a matrix (list of lists) "
                                "of integers/floats")
            new_row.append(round(elem / div, 2))
        new_matrix.append(new_row)
    return new_matrix
