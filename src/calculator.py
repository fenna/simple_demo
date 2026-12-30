
"""
A simple calculator module.

This module contains basic mathematical operations.
"""


def add(a, b):
    """
    Add two numbers.

    Args:
        a (float): First number.
        b (float): Second number.

    Returns:
        float: The sum of both numbers.
    """
    return a + b


def subtract(a, b):
    """
    Subtract the second number from the first.

    Args:
        a (float): First number.
        b (float): Second number.

    Returns:
        float: The difference.
    """
    return a - b


def multiply(a, b):
    """
    Multiply two numbers.

    Args:
        a (float): First number.
        b (float): Second number.

    Returns:
        float: The product.
    """
    return a * b


def divide(a, b):
    """
    Divide the first number by the second.

    Args:
        a (float): First number.
        b (float): Second number.

    Returns:
        float: The division result.

    Raises:
        ValueError: If the second number is zero.
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")

    return a / b





