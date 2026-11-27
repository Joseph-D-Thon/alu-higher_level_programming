#!/usr/bin/python3
"""Module that divides all elements of a matrix.

This module defines a function that returns a new matrix
with all elements divided by a given number.
"""

def matrix_divided(matrix, div):
    """Divide all elements of a matrix.

    Args:
        matrix: List of lists of integers or floats.
        div: Number to divide by.

    Raises:
        TypeError: If matrix is not a matrix of ints/floats,
            if rows are not the same size, or if div is not a number.
        ZeroDivisionError: If div is equal to 0.

    Returns:
        A new matrix with elements divided by div, rounded to 2 decimals.
    """
    if (not isinstance(matrix, list) or matrix == [] or
            not all(isinstance(row, list) for row in matrix) or
            not all(isinstance(e, (int, float))
                       for row in matrix for e in row)):
        raise TypeError("matrix must be a matrix (list of lists) "
                        "of integers/floats")
    if not all(len(row) == len(matrix[0]) for row in matrix):
        raise TypeError("Each row of the matrix must have the same size")
    if not isinstance(div, (int, float)):
        raise TypeError("div must be a number")
    if div == 0:
        raise ZeroDivisionError("division by zero")
    return [[round(e / div, 2) for e in row] for row in matrix]
