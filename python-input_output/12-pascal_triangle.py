#!/usr/bin/python3
"""Generate Pascal triangle."""


def pascal_triangle(n):
    """Return Pascal triangle of n as list of lists.

    Args:
        n: Number of rows of the triangle.
    Returns:
        List of lists representing Pascal triangle,
        or empty list if n is less or equal to 0.
    """
    if n <= 0:
        return []
    triangle = [[1]]
    for i in range(1, n):
        row = [1]
        for j in range(1, i):
            row.append(triangle[i - 1][j - 1] + triangle[i - 1][j])
        row.append(1)
        triangle.append(row)
    return triangle
